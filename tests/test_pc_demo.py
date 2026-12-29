"""PC guardrails only: no app downloads, inference, credentials or media in CI."""
import hashlib
import copy
import io
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest
import wave
from unittest.mock import patch
from pc_demo.audit import audit_git, validate_index_entry
from pc_demo.library import read_library_source
from pc_demo.common import download, execute, read_json, resolve_run, select_profile, sha256, write_json
from pc_demo.setup_runtime import verified_runtime
from pc_demo.status import VERIFIED_ARTIFACTS, draft_status, local_status, review_state, verified_artifacts
from pc_demo.inputs import input_relative, source_relative, validate_size
from pc_demo.storyboard import validate_storyboard
from pc_demo.revisions import inspect_revision, prepare_revision, revise_demo
from pc_demo.preview import preview_revision
from pc_demo.history import local_history, format_history
from pc_demo.verify import verify_run


class ProfileSelectionTests(unittest.TestCase):
    def test_only_complete_profiles_are_executable_candidates(self):
        library={'tools':[{'id':'github:a/b','versions':[{'kind':'screened','profile':{}}]}]}
        with self.assertRaisesRegex(ValueError,'no complete profile'):
            select_profile(library,'github:a/b')

    def test_incomplete_profile_is_rejected(self):
        library={'tools':[{'id':'github:a/b','versions':[{'kind':'profile','profile':{'name':'B'}}]}]}
        with self.assertRaisesRegex(ValueError,'required sections'):
            select_profile(library,'github:a/b')

    def test_real_library_profile_and_safe_defaults(self):
        root=pathlib.Path(__file__).resolve().parents[1]
        version=select_profile(json.loads(read_library_source()[1]),'github:xinntao/real-esrgan')
        self.assertEqual(version['kind'],'profile')
        settings=read_json(root/'pc_demo/runtime.lock.json')
        self.assertIs(settings['social_publishing_enabled'],False)
        self.assertIs(settings['daily_schedule_enabled'],False)
        self.assertFalse(any('input' in name or name.endswith('.mp4') for name in settings['app']['extract']))


class DownloadAndEvidenceTests(unittest.TestCase):
    def test_rejects_insecure_download(self):
        with self.assertRaisesRegex(ValueError,'HTTPS'):
            download('http://example.invalid/x',pathlib.Path('unused'))

    def test_hash_mismatch_preserves_previous_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            target=pathlib.Path(tmp)/'app.zip'
            target.write_bytes(b'previous')
            response=io.BytesIO(b'changed')
            response.url='https://example.invalid/app.zip'
            with patch('urllib.request.urlopen',return_value=response):
                with self.assertRaisesRegex(ValueError,'Checksum mismatch'):
                    download(response.url,target,hashlib.sha256(b'expected').hexdigest())
            self.assertEqual(target.read_bytes(),b'previous')
            self.assertEqual(target.with_suffix('.zip.partial').read_bytes(),b'changed')

    def test_matching_cache_needs_no_network(self):
        with tempfile.TemporaryDirectory() as tmp:
            target=pathlib.Path(tmp)/'app.zip'
            target.write_bytes(b'pinned')
            with patch('urllib.request.urlopen',side_effect=AssertionError('Network should not be used')):
                download('https://example.invalid/app.zip',target,hashlib.sha256(b'pinned').hexdigest())

    def test_failed_execution_keeps_exit_code_and_logs(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=pathlib.Path(tmp)
            with self.assertRaisesRegex(RuntimeError,'exit code 7'):
                execute([sys.executable,'-c','import sys; print("failure evidence"); sys.exit(7)'],path,'test')
            record=read_json(path/'test.command.json')
            self.assertEqual(record['returncode'],7)
            self.assertIn('failure evidence',(path/'test.stdout.log').read_text())
            self.assertIn('elapsed_seconds',record)

    def test_missing_executable_is_an_explicit_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(OSError):
                execute([str(pathlib.Path(tmp)/'absent-program')],tmp,'missing')
            record=read_json(pathlib.Path(tmp)/'missing.command.json')
            self.assertIn('error',record)
            self.assertNotIn('returncode',record)


class LocalStatusTests(unittest.TestCase):
    def test_latest_run_requires_a_valid_local_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            local = pathlib.Path(tmp) / '.local'
            with patch('pc_demo.common.LOCAL', local):
                with self.assertRaisesRegex(ValueError, 'No completed local draft'):
                    resolve_run()
                for record in ([], {}, {'run': ''}, {'run': tmp}):
                    write_json(local / 'latest-run.json', record)
                    with self.subTest(record=record), self.assertRaises(ValueError):
                        resolve_run()
                run = local / 'runs/first'
                run.mkdir(parents=True)
                write_json(local / 'latest-run.json', {'run': str(run)})
                self.assertEqual(resolve_run(), run.resolve())

    def test_fresh_checkout_status_needs_no_downloads_or_writes(self):
        with tempfile.TemporaryDirectory() as tmp:
            local = pathlib.Path(tmp) / '.local'
            with patch('pc_demo.status.LOCAL', local), patch(
                    'urllib.request.urlopen', side_effect=AssertionError('Unexpected network')):
                result = local_status()
            self.assertFalse(result['installed'])
            self.assertFalse(result['draft_environment_exists'])
            self.assertIsNone(result['latest_run'])
            self.assertFalse(local.exists())

    def test_saved_review_only_applies_to_exact_video_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = pathlib.Path(tmp)
            record = {'video_sha256': 'reviewed', 'browser': {'ended': True},
                      'visual_review': 'passed: captions and output inspected'}
            write_json(run / 'qa/manual-review.json', record)
            original = (run / 'qa/manual-review.json').read_bytes()
            current = review_state(run, 'reviewed')
            self.assertIn('passed', current['browser_playback'])
            self.assertEqual(current['manual_review'], record)
            stale = review_state(run, 'changed')
            self.assertEqual(stale['browser_playback'], 'pending')
            self.assertEqual(stale['visual_review'], 'pending')
            self.assertIn('stale', stale['saved_review_status'])
            self.assertEqual((run / 'qa/manual-review.json').read_bytes(), original)

    def test_missing_or_malformed_review_is_not_a_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = pathlib.Path(tmp)
            self.assertEqual(review_state(run, 'video')['saved_review_status'], 'absent')
            for record in ([], {'video_sha256': 'video', 'browser': {'ended': False}}):
                write_json(run / 'qa/manual-review.json', record)
                self.assertEqual(review_state(run, 'video')['browser_playback'], 'pending')

    def test_modified_video_invalidates_previous_automated_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            local = pathlib.Path(tmp)
            run = local / 'runs/first'
            write_json(local / 'latest-run.json', {'run': str(run)})
            write_json(run / 'manifest.json', {'status': 'draft_verified', 'video_sha256': 'old'})
            write_json(run / 'qa/verification.json', {'automated_pass': True, 'video_sha256': 'old'})
            (run / 'draft.mp4').write_bytes(b'new video')
            with patch('pc_demo.status.LOCAL', local), patch('pc_demo.common.LOCAL', local):
                result = local_status()['latest_run']
            self.assertFalse(result['video_matches_manifest'])
            self.assertFalse(result['automated_checks_passed'])

    def test_incomplete_or_modified_runtime_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            local = root / '.local'
            app = local / 'apps/realesrgan-20220424'
            app.mkdir(parents=True)
            (app / 'tool.exe').write_bytes(b'pinned executable')
            (app / 'model.bin').write_bytes(b'pinned model')
            write_json(root / 'runtime.lock.json', {'app': {'extract': ['tool.exe', 'model.bin']}})
            receipt = {'runtime_lock_sha256': sha256(root / 'runtime.lock.json'), 'files': {}}
            write_json(local / 'setup.json', receipt)
            with patch('pc_demo.setup_runtime.ROOT', root), patch('pc_demo.setup_runtime.LOCAL', local):
                with self.assertRaisesRegex(RuntimeError, 'missing required'):
                    verified_runtime()
                receipt['files'] = {name: sha256(app / name) for name in ('tool.exe', 'model.bin')}
                write_json(local / 'setup.json', receipt)
                self.assertEqual(verified_runtime()[0], app)
                (app / 'model.bin').write_bytes(b'modified model')
                with self.assertRaisesRegex(RuntimeError, 'integrity failure'):
                    verified_runtime()


class StoryboardTests(unittest.TestCase):
    def setUp(self):
        self.story = read_json(pathlib.Path(__file__).resolve().parents[1] / 'pc_demo/storyboard.json')

    def test_valid_narration_and_caption_edits_are_supported(self):
        self.story['segments'][0]['narration'] = 'A revised opening line.'
        self.story['segments'][0]['caption'] = ['Actual preserved app output.']
        self.assertEqual(validate_storyboard(self.story), self.story)

    def test_custom_artwork_template_makes_no_controlled_test_claim(self):
        story = read_json(pathlib.Path(__file__).resolve().parents[1] / 'pc_demo/storyboard-artwork.json')
        validate_storyboard(story)
        self.assertNotIn('256', str(story))
        self.assertNotIn('deliberately reduced', str(story))

    def test_unsupported_timing_layout_and_missing_limitation_are_rejected(self):
        changes = [lambda s: s.update(duration_seconds=60),
                   lambda s: s.update(fps=30.0),
                   lambda s: s['segments'][2].update(start=16),
                   lambda s: s['segments'][5].update(kind='result'),
                   lambda s: s['segments'][0].update(title=['one', 'two', 'three']),
                   lambda s: s['segments'][0].update(caption=['line\nbreak']),
                   lambda s: s['segments'][0].update(narration='')]
        for change in changes:
            story = copy.deepcopy(self.story)
            change(story)
            with self.subTest(story=story), self.assertRaises(ValueError):
                validate_storyboard(story)


class RevisionTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.local = pathlib.Path(self.temporary.name) / '.local'
        self.source = self.local / 'runs/20261003-source'
        for name in ('inputs', 'outputs', 'logs', 'evidence', 'qa'):
            (self.source / name).mkdir(parents=True)
        root = pathlib.Path(__file__).resolve().parents[1]
        self.lock = read_json(root / 'pc_demo/runtime.lock.json')
        self.story = read_json(root / 'pc_demo/storyboard.json')
        write_json(self.source / 'storyboard.json', self.story)
        (self.source / 'inputs/input.jpg').write_bytes(b'original input')
        (self.source / 'outputs/actual-output.png').write_bytes(b'actual app output')
        self.command = {'returncode': 0, 'elapsed_seconds': 2.0,
                        'argv': ['reviewed-app.exe', '-i', 'input.jpg', '-o', 'actual-output.png']}
        write_json(self.source / 'logs/inference.command.json', self.command)
        for name in ('stdout', 'stderr'):
            (self.source / f'logs/inference.{name}.log').write_bytes(b'original log')
        write_json(self.source / 'evidence/setup.json', {'hardware': {}})
        write_json(self.source / 'evidence/library.json', {'original': True})
        self.manifest = {'status': 'failed', 'app': self.lock['app'], 'inference': self.command,
                         'settings': {'model': self.lock['app']['model'], 'scale': 4, 'input_size': [256, 256]},
                         'input_sha256': sha256(self.source / 'inputs/input.jpg'),
                         'output_sha256': sha256(self.source / 'outputs/actual-output.png'),
                         'failures': [{'stage': 'narration', 'error': 'too long'}]}
        write_json(self.source / 'manifest.json', self.manifest)
        write_json(self.source / 'qa/manual-review.json', {'visual_review': 'old review'})
        write_json(self.local / 'latest-run.json', {'run': str(self.source)})
        for target in ('pc_demo.common.LOCAL', 'pc_demo.revisions.LOCAL', 'pc_demo.preview.LOCAL',
                       'pc_demo.pipeline.LOCAL', 'pc_demo.history.LOCAL'):
            patcher = patch(target, self.local)
            patcher.start()
            self.addCleanup(patcher.stop)
        patcher = patch('pc_demo.pipeline.snapshot_source', return_value='test-commit')
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_detail_storyboard_requires_its_matching_saved_inference(self):
        from pc_demo.storyboard import load_inference_storyboard
        selection = {key: self.manifest[key] for key in ('input_sha256', 'output_sha256')}
        selection.update(compare=[0, 0, 1024], limitation=[824, 800, 200])
        path = self.local / 'detail.local.json'
        write_json(path, {**self.story, 'detail_crops': selection})
        with self.assertRaisesRegex(ValueError, 'preview or revise'):
            load_inference_storyboard(path)
        for invalid in (None, {}, {**selection, 'input_sha256': 'unrelated'},
                        {**selection, 'output_sha256': 'unrelated'},
                        {**selection, 'compare': [2, 3]}, {**selection, 'limitation': [1, 1, True]},
                        {**selection, 'compare': [0, 0, 0]}, {**selection, 'compare': [-1, 0, 50]},
                        {**selection, 'compare': [825, 10, 200]}, {**selection, 'limitation': [0, 825, 200]}):
            write_json(path, {**self.story, 'detail_crops': invalid})
            for operation in (inspect_revision, prepare_revision, preview_revision):
                with self.subTest(invalid=invalid, operation=operation), self.assertRaisesRegex(ValueError, 'detail|Detail'):
                    operation(self.source, path)
        self.assertEqual(list((self.local / 'runs').iterdir()), [self.source])
        self.assertFalse((self.local / 'previews').exists())
        write_json(path, {**self.story, 'detail_crops': selection})
        run, _, _ = prepare_revision(self.source, path)
        self.assertEqual(read_json(run / 'storyboard.json')['detail_crops'], selection)

    def comparison_file(self, run_id):
        crops = {key: self.manifest[key] for key in ('input_sha256', 'output_sha256')}
        crops.update(source_run_id=run_id, compare=[0, 0, 256], limitation=[824, 800, 200])
        path = self.local / 'detail.local.json'
        write_json(path, {**self.story, 'detail_crops': crops})
        return path

    def test_comparison_download_selects_its_source_even_when_latest_has_identical_images(self):
        from pc_demo.__main__ import main
        from pc_demo.compare import export_comparison

        self.fixture_preview([5] * 6)
        edit = self.comparison_file(self.source.name)
        newer = self.source.with_name('newer')
        shutil.copytree(self.source, newer)
        write_json(self.local / 'latest-run.json', {'run': str(newer)})
        for operation in (inspect_revision, prepare_revision, preview_revision, export_comparison):
            with self.subTest(operation=operation), self.assertRaisesRegex(ValueError, 'different run'):
                operation(newer, edit)
        with patch('pc_demo.preview._preview_frames'), patch.object(
                sys, 'argv', ['pc_demo', 'preview', '--storyboard', str(edit)]), patch(
                'sys.stdout', new_callable=io.StringIO) as output:
            main()
            self.assertEqual(json.loads(output.getvalue())['source_run'], str(self.source.resolve()))
        self.assertEqual(inspect_revision(self.source, edit)['source_run'], str(self.source.resolve()))
        run, manifest, _ = prepare_revision(None, edit)
        self.assertEqual(manifest['parent_run'], self.source.name)
        # The revision inherits the storyboard but is itself a valid source for a future edit.
        self.assertEqual(inspect_revision(run)['source_run'], str(run.resolve()))
        self.assertEqual(resolve_run(), newer.resolve())

    def test_comparison_never_uses_a_path_or_latest_in_place_of_an_unknown_id(self):
        from pc_demo.compare import export_comparison

        for run_id in (None, [], '', 'missing', str(self.source), '../' + self.source.name):
            edit = self.comparison_file(run_id)
            for operation in (inspect_revision, prepare_revision, preview_revision, export_comparison):
                with self.subTest(run_id=run_id, operation=operation), self.assertRaisesRegex(ValueError, 'unavailable'):
                    operation(None, edit)
        self.assertEqual(list((self.local / 'runs').iterdir()), [self.source])
        self.assertFalse((self.local / 'previews').exists())

    def test_comparison_refuses_changed_output_before_creating_a_page(self):
        from pc_demo.compare import export_comparison
        (self.source / 'outputs/actual-output.png').write_bytes(b'changed')
        with patch('pc_demo.compare.LOCAL', self.local), self.assertRaisesRegex(ValueError, 'integrity'):
            export_comparison(self.source)
        self.assertFalse((self.local / 'comparisons').exists())

    def test_revision_preserves_source_and_reuses_successful_inference_after_edit_failure(self):
        original = {str(p.relative_to(self.source)): p.read_bytes() for p in self.source.rglob('*') if p.is_file()}
        self.story['segments'][0]['narration'] = 'New narration for the preserved app output.'
        custom = self.local / 'storyboard.local.json'
        write_json(custom, self.story)
        with patch('urllib.request.urlopen', side_effect=AssertionError('Unexpected download')), patch(
                'pc_demo.pipeline.execute', side_effect=AssertionError('Unexpected app execution')):
            run, manifest, _ = prepare_revision(self.source, custom)
        self.assertNotEqual(run, self.source)
        self.assertEqual(manifest['parent_run'], self.source.name)
        self.assertTrue(manifest['reused_inference'])
        self.assertEqual(manifest['inherited_failures'], self.manifest['failures'])
        self.assertEqual(manifest['failures'], [])
        self.assertFalse((run / 'qa/manual-review.json').exists())
        self.assertFalse((run / 'draft.mp4').exists())
        self.assertEqual(read_json(run / 'storyboard.json'), self.story)
        self.assertEqual(read_json(run / 'logs/inference.command.json'), self.command)
        self.assertEqual(read_json(run / 'evidence/inference/library.json'), {'original': True})
        for name, content in original.items():
            self.assertEqual((self.source / name).read_bytes(), content)

    def test_changed_app_output_is_rejected_without_creating_a_revision(self):
        (self.source / 'outputs/actual-output.png').write_bytes(b'substitute')
        with self.assertRaisesRegex(ValueError, 'Source integrity failure'):
            prepare_revision(self.source)
        with self.assertRaisesRegex(ValueError, 'Source integrity failure'):
            inspect_revision(self.source)
        self.assertEqual(list((self.local / 'runs').iterdir()), [self.source])

    def test_revision_check_uses_the_selected_storyboard_and_current_setup_without_writes(self):
        edit = self.local / 'new captions.json'
        self.story['segments'][0]['caption'] = ['Edited caption']
        write_json(edit, self.story)
        receipt = {'hardware': {'media_tools': {'ffmpeg': {'path': 'current-ffmpeg.exe'}}}}
        write_json(self.local / 'setup.json', receipt)
        before = {path.relative_to(self.local): path.read_bytes() for path in self.local.rglob('*') if path.is_file()}

        with patch('pc_demo.preflight.production_checks', return_value=[{'name': 'ffmpeg', 'passed': True}]) as checks, patch(
                'pc_demo.revisions.prepare_revision', side_effect=AssertionError('Readiness must not create a revision')):
            result = inspect_revision(self.source, edit)

        checks.assert_called_once_with(self.story, receipt)
        self.assertTrue(result['passed'])
        self.assertEqual(result['source_run'], str(self.source.resolve()))
        self.assertEqual(result['inference_origin_run'], self.source.name)
        self.assertEqual(result['storyboard'], str(edit.resolve()))
        self.assertEqual(result['render_setup_origin'], 'local setup')
        self.assertEqual(list((self.local / 'runs').iterdir()), [self.source])
        self.assertEqual({path.relative_to(self.local): path.read_bytes()
                          for path in self.local.rglob('*') if path.is_file()}, before)

    def test_revision_check_exit_code_reports_blocked_dependencies_for_the_latest_run(self):
        from pc_demo.__main__ import main

        blocker = {'name': 'ffprobe', 'passed': False, 'error': 'FFprobe is missing'}
        with patch.object(sys, 'argv', ['pc_demo', 'revise', '--check']), patch(
                'pc_demo.preflight.production_checks', return_value=[blocker]), patch(
                'sys.stdout', new_callable=io.StringIO) as output, self.assertRaises(SystemExit) as error:
            main()

        self.assertEqual(error.exception.code, 2)
        result = json.loads(output.getvalue())
        self.assertFalse(result['passed'])
        self.assertEqual(result['source_run'], str(self.source.resolve()))
        self.assertEqual(result['render_setup_origin'], 'source run')
        self.assertEqual(result['checks'], [blocker])
        self.assertEqual(list((self.local / 'runs').iterdir()), [self.source])

    def test_revision_uses_current_render_setup_and_preserves_original_receipt(self):
        original_setup = self.source / 'evidence/setup.json'
        archived_bytes = original_setup.read_bytes()
        setup = self.local / 'setup.json'
        current = {'hardware': {'media_tools': {'ffmpeg': {'path': 'current-ffmpeg.exe'}}}}
        write_json(setup, current)

        with patch('pc_demo.pipeline.finish_draft') as finish:
            run = revise_demo(self.source)

        self.assertEqual(finish.call_args.args[2], current)
        self.assertEqual((run / 'evidence/setup.json').read_bytes(), setup.read_bytes())
        self.assertEqual((run / 'evidence/inference/setup.json').read_bytes(), archived_bytes)
        self.assertEqual(original_setup.read_bytes(), archived_bytes)
        self.assertEqual(read_json(run / 'manifest.json')['render_setup_origin'], 'local setup')

    def fixture_preview(self, seconds):
        """Use real timing checks with synthetic WAVs and no external processes."""
        write_json(self.local / 'setup.json', {'hardware': {'media_tools': {'ffmpeg': {'path': 'current.exe'}}}})

        def execute(args, directory, label):
            audio = directory.parent / 'audio'
            if label == 'narration':
                write_json(audio / 'voice.json', {'voice': 'Fixture voice'})
                for index, duration in enumerate(seconds):
                    with wave.open(str(audio / f'voice-{index:02d}.wav'), 'wb') as clip:
                        clip.setparams((1, 2, 8000, 0, 'NONE', 'not compressed'))
                        clip.writeframes(b'\0\0' * round(duration * 8000))
            else:
                self.assertEqual(label, 'audio-master')
                self.assertEqual(args[0], 'current.exe')
                with wave.open(str(args[-1]), 'wb') as master:
                    master.setparams((2, 2, 48000, 0, 'NONE', 'not compressed'))
                    master.writeframes(b'\0' * (4 * 48000 * 45))

        for mock in (patch('pc_demo.preflight.production_checks', return_value=[{'passed': True}]),
                     patch('pc_demo.narration.shutil.which', return_value='powershell.exe'),
                     patch('pc_demo.narration.execute', side_effect=execute),
                     patch('pc_demo.pipeline.execute', side_effect=AssertionError('No inference')),
                     patch('urllib.request.urlopen', side_effect=AssertionError('No network'))):
            mock.start()
            self.addCleanup(mock.stop)

    def test_preview_uses_edited_story_and_preserves_source_pointers_and_prior_previews(self):
        from pc_demo.__main__ import main

        self.fixture_preview([7.15] * 6)
        edit = self.local / 'local edit.json'
        self.story['title'] = 'Illustration </script><script>untrusted()</script> __PREVIEW_PLAYER__'
        self.story['segments'][1]['narration'] = 'Edited narration & <literal> text.'
        write_json(edit, self.story)
        write_json(self.local / 'latest-package.json', {'directory': 'existing'})
        before = {p: p.read_bytes() for p in self.local.rglob('*') if p.is_file()}
        with patch('pc_demo.preview._preview_frames') as compose, patch.object(
                sys, 'argv', ['pc_demo', 'preview', '--storyboard', str(edit)]), patch(
                'sys.stdout', new_callable=io.StringIO) as output:
            main()
            result = json.loads(output.getvalue())
            self.assertEqual(compose.call_args.args[0].story, self.story)
            other = preview_revision(self.source)

        self.assertNotEqual(result['preview_page'], other['preview_page'])
        self.assertEqual(result['status'], 'ready')
        self.assertEqual(result['source_run'], str(self.source.resolve()))
        self.assertEqual(result['output_sha256'], self.manifest['output_sha256'])
        self.assertEqual(read_json(result['storyboard']), self.story)
        self.assertEqual(result['storyboard_sha256'], sha256(result['storyboard']))
        page = pathlib.Path(result['preview_page'])
        self.assertEqual(read_json(page.parent / 'preview.json'), result)
        self.assertTrue((page.parent / 'audio/narration.wav').is_file())
        self.assertTrue(all(t['fits'] for t in result['timings']))
        html = page.read_text(encoding='utf-8')
        self.assertNotIn('<script>untrusted()', html)
        player = pathlib.Path(__file__).resolve().parents[1] / 'pc_demo/preview-player.js'
        self.assertEqual(html.count(player.read_text(encoding='utf-8')), 1)
        self.assertIn('initializePreview(document);', html)
        data = json.loads(html.split('type="application/json">')[1].split('</script>')[0])
        self.assertEqual(data['title'], self.story['title'])
        self.assertEqual(data['timings'][0]['speech_label'], '7.15')
        self.assertEqual(data['scenes'][1]['narration'], self.story['segments'][1]['narration'])
        self.assertEqual({p: p.read_bytes() for p in self.local.rglob('*')
                          if p.is_file() and self.local / 'previews' not in p.parents}, before)
        self.assertFalse(list((self.local / 'previews').rglob('*.mp4')))

    def test_preview_reports_all_timing_blockers_and_keeps_raw_audio_without_master(self):
        from pc_demo.__main__ import main

        self.fixture_preview([8, 5, 5, 5, 7.151, 5])
        with patch('pc_demo.preview._preview_frames'), patch.object(
                sys, 'argv', ['pc_demo', 'preview', '--run', str(self.source)]), patch(
                'sys.stdout', new_callable=io.StringIO) as output, patch(
                'sys.stderr', new_callable=io.StringIO) as errors, self.assertRaises(SystemExit) as error:
            main()
        self.assertEqual(error.exception.code, 2)
        result = json.loads(output.getvalue())
        self.assertEqual(result['status'], 'timing_blocked')
        self.assertEqual([t['index'] for t in result['timings'] if not t['fits']], [0, 4])
        self.assertRegex(errors.getvalue(), r'scene 1 .*scene 5 .* >7\.15s')
        self.assertIn(result['preview_page'], errors.getvalue())
        page = pathlib.Path(result['preview_page'])
        self.assertTrue(page.is_file())
        self.assertEqual(len(list((page.parent / 'audio').glob('voice-*.wav'))), 6)
        self.assertFalse((page.parent / 'audio/narration.wav').exists())
        self.assertFalse((page.parent / 'failure.json').exists())
        with self.assertRaisesRegex(ValueError, 'ready preview'):
            prepare_revision(None, preview_directory=page.parent)
        self.assertEqual(list((self.local / 'runs').iterdir()), [self.source])

    def test_revision_from_preview_uses_saved_edit_even_when_latest_changes(self):
        from pc_demo.__main__ import main

        self.fixture_preview([5] * 6)
        edited = self.local / 'new storyboard.json'
        self.story['segments'][1]['title'] = ['The saved edit']
        write_json(edited, self.story)
        with patch('pc_demo.preview._preview_frames'):
            result = preview_revision(self.source, edited)
        folder = pathlib.Path(result['preview_page']).parent
        edited.unlink()
        write_json(self.local / 'latest-run.json', {'run': 'newer unavailable run'})
        args = ['pc_demo', 'revise', '--preview-directory', str(folder)]
        before = {p: p.read_bytes() for p in self.local.rglob('*') if p.is_file()}
        with patch.object(sys, 'argv', [*args, '--check']), patch('sys.stdout', new_callable=io.StringIO) as output:
            main()
        check = json.loads(output.getvalue())
        self.assertTrue(check['passed'])
        self.assertEqual(check['preview_directory'], str(folder.resolve()))
        self.assertEqual(check['source_run'], str(self.source.resolve()))
        self.assertEqual(before, {p: p.read_bytes() for p in self.local.rglob('*') if p.is_file()})
        with patch.object(sys, 'argv', args), patch('sys.stdout', new_callable=io.StringIO), patch(
                'pc_demo.pipeline.finish_draft') as finish:
            main()
        run, manifest, _ = finish.call_args.args
        self.assertEqual(manifest['preview_id'], folder.name)
        self.assertEqual(manifest['parent_run'], self.source.name)
        self.assertEqual(read_json(run / 'storyboard.json'), self.story)
        _, next_manifest, _ = prepare_revision(run)
        self.assertNotIn('preview_id', next_manifest)

    def test_revision_from_preview_rejects_drift_and_conflicting_inputs_before_creating_runs(self):
        self.fixture_preview([5] * 6)
        with patch('pc_demo.preview._preview_frames'):
            result = preview_revision(self.source)
        folder = pathlib.Path(result['preview_page']).parent
        for source, story in ((self.source, None), (None, folder / 'storyboard.json')):
            with self.assertRaisesRegex(ValueError, 'already selects'):
                prepare_revision(source, story, preview_directory=folder)
        with self.assertRaisesRegex(ValueError, 'saved preview directory'):
            inspect_revision(None, preview_directory=self.source)
        for changes, message in [({'source_run': None}, 'valid local source'),
                                 ({'timings': []}, 'passing timings'),
                                 ({'input_sha256': 'a' * 64}, 'differs from this preview'),
                                 ({'output_sha256': 'b' * 64}, 'differs from this preview'),
                                 ({'inference_origin_run': 'wrong'}, 'differs from this preview')]:
            write_json(folder / 'preview.json', {**result, **changes})
            with self.subTest(changes=changes), self.assertRaisesRegex(ValueError, message):
                prepare_revision(None, preview_directory=folder)
        write_json(folder / 'preview.json', result)
        write_json(folder / 'storyboard.json', {**self.story, 'title': 'Edited after preview'})
        for operation in (inspect_revision, prepare_revision):
            with self.assertRaisesRegex(ValueError, 'Storyboard changed after preview'):
                operation(None, preview_directory=folder)
        self.assertEqual(list((self.local / 'runs').iterdir()), [self.source])

    def test_preview_rejects_dependency_or_inference_failure_before_writing(self):
        failed = {'name': 'ffmpeg', 'passed': False, 'error': 'missing', 'fix': 'restore it'}
        with patch('pc_demo.preflight.production_checks', return_value=[failed]):
            with self.assertRaisesRegex(ValueError, 'ffmpeg'):
                preview_revision(self.source)
        (self.source / 'outputs/actual-output.png').write_bytes(b'changed')
        with self.assertRaisesRegex(ValueError, 'Source integrity failure'):
            preview_revision(self.source)
        self.assertFalse((self.local / 'previews').exists())

    def test_preview_preserves_unexpected_synthesis_failure_without_a_ready_page(self):
        self.fixture_preview([5] * 6)
        with patch('pc_demo.preview._preview_frames'), patch('pc_demo.preview.prepare_narration',
                side_effect=RuntimeError('voice unavailable')), self.assertRaisesRegex(RuntimeError, 'voice unavailable'):
            preview_revision(self.source)
        directory, = (self.local / 'previews').iterdir()
        self.assertIn('voice unavailable', read_json(directory / 'failure.json')['error'])
        self.assertFalse((directory / 'preview.html').exists())
        self.assertFalse((directory / 'preview.json').exists())
        self.assertEqual(list((self.local / 'runs').iterdir()), [self.source])

    def test_preview_detects_a_source_change_during_composition_before_speech(self):
        self.fixture_preview([5] * 6)

        def change_output(edit, directory):
            (edit.source / 'outputs/actual-output.png').write_bytes(b'changed')

        with patch('pc_demo.preview._preview_frames', side_effect=change_output), patch(
                'pc_demo.preview.prepare_narration') as narration, self.assertRaisesRegex(RuntimeError, 'integrity failure'):
            preview_revision(self.source)
        narration.assert_not_called()
        directory, = (self.local / 'previews').iterdir()
        self.assertTrue((directory / 'failure.json').is_file())
        self.assertFalse((directory / 'preview.html').exists())

    def test_custom_artwork_revision_preserves_original_and_normalized_input(self):
        (self.source / 'inputs/input.png').write_bytes(b'normalized artwork')
        (self.source / 'inputs/source.jpg').write_bytes(b'original artwork with metadata')
        self.manifest.update(input_file='inputs/input.png',
                             input_sha256=sha256(self.source / 'inputs/input.png'),
                             source_asset={'file': 'inputs/source.jpg', 'sha256': sha256(self.source / 'inputs/source.jpg')})
        self.manifest['settings']['input_size'] = [320, 192]
        write_json(self.source / 'manifest.json', self.manifest)
        run, manifest, _ = prepare_revision(self.source)
        self.assertEqual((run / 'inputs/source.jpg').read_bytes(), b'original artwork with metadata')
        self.assertEqual((run / 'inputs/input.png').read_bytes(), b'normalized artwork')
        self.assertFalse((run / 'inputs/input.jpg').exists())
        self.assertEqual(manifest['settings']['input_size'], [320, 192])
        (self.source / 'inputs/source.jpg').write_bytes(b'changed original')
        with self.assertRaisesRegex(ValueError, 'Source integrity failure'):
            prepare_revision(self.source)

    def test_failed_inference_cannot_be_reused(self):
        self.command['returncode'] = 7
        write_json(self.source / 'logs/inference.command.json', self.command)
        with self.assertRaisesRegex(ValueError, 'successful inference'):
            prepare_revision(self.source)

    def test_invalid_storyboard_is_rejected_before_new_run(self):
        self.story['segments'][0]['start'] = 1
        path = self.local / 'bad-story.json'
        write_json(path, self.story)
        with self.assertRaisesRegex(ValueError, 'timing'):
            prepare_revision(self.source, path)
        self.assertEqual(list((self.local / 'runs').iterdir()), [self.source])

    def test_revision_of_revision_keeps_flat_original_evidence(self):
        setup = self.local / 'setup.json'
        write_json(setup, {'hardware': {}, 'created_utc': 'current'})
        first, _, _ = prepare_revision(self.source)
        setup.unlink()
        second, manifest, _ = prepare_revision(first)
        self.assertEqual(manifest['parent_run'], first.name)
        self.assertEqual(manifest['inference_origin_run'], self.source.name)
        self.assertTrue((second / 'evidence/inference/library.json').is_file())
        self.assertFalse((second / 'evidence/inference/inference').exists())
        self.assertEqual((second / 'evidence/setup.json').read_bytes(), (first / 'evidence/setup.json').read_bytes())
        self.assertEqual((second / 'evidence/inference/setup.json').read_bytes(),
                         (self.source / 'evidence/setup.json').read_bytes())
        self.assertEqual(manifest['render_setup_origin'], 'source run')

    def test_render_failure_is_saved_without_moving_latest_pointer(self):
        pointer = (self.local / 'latest-run.json').read_bytes()
        with patch('pc_demo.pipeline.finish_draft', side_effect=RuntimeError('speech is too long')):
            with self.assertRaisesRegex(RuntimeError, 'speech is too long'):
                revise_demo(self.source)
        runs = [p for p in (self.local / 'runs').iterdir() if p != self.source]
        self.assertEqual(len(runs), 1)
        self.assertEqual(read_json(runs[0] / 'manifest.json')['status'], 'failed')
        self.assertIn('speech is too long', (runs[0] / 'logs/failure.txt').read_text())
        self.assertEqual((self.local / 'latest-run.json').read_bytes(), pointer)

    def test_history_shows_failures_and_survives_a_malformed_run(self):
        broken = self.local / 'runs/20261004-broken'
        broken.mkdir()
        write_json(broken / 'manifest.json', [])
        history = local_history()
        self.assertEqual(history['total_runs'], 2)
        self.assertEqual(history['runs'][0]['status'], 'unavailable or invalid')
        self.assertEqual(history['runs'][1]['status'], 'failed')
        self.assertIn('too long', format_history(history))
        self.assertEqual(local_history(limit=1)['shown'], 1)


class VerificationStateTests(unittest.TestCase):
    def test_a_failed_recheck_invalidates_old_pass_and_preserves_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = pathlib.Path(tmp)
            old = {'automated_pass': True, 'video_sha256': 'old'}
            write_json(run / 'qa/verification.json', old)
            with patch('pc_demo.verify._verify_run', side_effect=ValueError('changed input')):
                with self.assertRaisesRegex(ValueError, 'changed input'):
                    verify_run(run)
            record = read_json(run / 'qa/verification.json')
            self.assertFalse(record['automated_pass'])
            self.assertEqual(record['status'], 'failed')
            history = list((run / 'qa/verification-history').glob('*.json'))
            self.assertEqual(len(history), 1)
            self.assertEqual(read_json(history[0]), old)

    def test_changed_storyboard_invalidates_pass_even_when_video_is_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = pathlib.Path(tmp)
            for relative in VERIFIED_ARTIFACTS:
                path = run / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(relative.encode())
            video_hash = sha256(run / 'draft.mp4')
            write_json(run / 'manifest.json', {'status': 'automated_checks_passed',
                       'video_sha256': video_hash, 'input_sha256': sha256(run / 'inputs/input.jpg'),
                       'output_sha256': sha256(run / 'outputs/actual-output.png')})
            write_json(run / 'qa/verification.json', {'automated_pass': True, 'video_sha256': video_hash,
                       'checked_artifact_sha256': {name: sha256(run / name) for name in VERIFIED_ARTIFACTS}})
            self.assertTrue(draft_status(run)['automated_checks_passed'])
            (run / 'storyboard.json').write_bytes(b'changed narration')
            self.assertFalse(draft_status(run)['automated_checks_passed'])

    def test_empty_history_creates_no_local_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            local = pathlib.Path(tmp) / 'absent'
            with patch('pc_demo.history.LOCAL', local):
                self.assertEqual(local_history(), {'total_runs': 0, 'shown': 0, 'runs': []})
                with self.assertRaises(ValueError):
                    local_history(0)
            self.assertFalse(local.exists())

    def test_custom_original_and_dimensions_are_bound_to_verification(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = pathlib.Path(tmp)
            manifest = {'status': 'automated_checks_passed', 'input_file': 'inputs/input.png',
                        'settings': {'input_size': [320, 192]}, 'source_asset': {'file': 'inputs/source.png'}}
            for name in verified_artifacts(manifest):
                path = run / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(name.encode())
            manifest.update(video_sha256=sha256(run / 'draft.mp4'), input_sha256=sha256(run / 'inputs/input.png'),
                            output_sha256=sha256(run / 'outputs/actual-output.png'))
            manifest['source_asset']['sha256'] = sha256(run / 'inputs/source.png')
            write_json(run / 'manifest.json', manifest)
            write_json(run / 'qa/verification.json', {'automated_pass': True, 'input_size': [320, 192],
                       'video_sha256': manifest['video_sha256'],
                       'checked_artifact_sha256': {name: sha256(run / name) for name in verified_artifacts(manifest)}})
            self.assertTrue(draft_status(run)['automated_checks_passed'])
            manifest['settings']['input_size'] = [192, 320]
            write_json(run / 'manifest.json', manifest)
            self.assertFalse(draft_status(run)['automated_checks_passed'])
            manifest['settings']['input_size'] = [320, 192]
            write_json(run / 'manifest.json', manifest)
            (run / 'inputs/source.png').write_bytes(b'substitute')
            self.assertFalse(draft_status(run)['automated_checks_passed'])


class ArtworkContractTests(unittest.TestCase):
    def test_manifest_cannot_select_arbitrary_asset_paths(self):
        self.assertEqual(input_relative({}), 'inputs/input.jpg')
        self.assertIsNone(source_relative({}))
        for path in ('../secret.png', '/tmp/image.png', 'inputs/../../outside.png', ''):
            with self.subTest(path=path), self.assertRaises(ValueError):
                input_relative({'input_file': path})
            with self.subTest(path=path), self.assertRaises(ValueError):
                source_relative({'source_asset': {'file': path}})

    def test_dimension_budget_is_explicit(self):
        self.assertEqual(validate_size([64, 1024]), (64, 1024))
        for size in ([63, 256], [256, 1025], [True, 256], [256.0, 256], None, [256]):
            with self.subTest(size=size), self.assertRaises(ValueError):
                validate_size(size)


class PcGitBoundaryTests(unittest.TestCase):
    def test_windows_checkout_preserves_runtime_lock_checksum(self):
        root = pathlib.Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            repo = pathlib.Path(tmp) / 'source'
            (repo / 'pc_demo').mkdir(parents=True)
            (repo / '.gitattributes').write_bytes((root / '.gitattributes').read_bytes())
            original = b'{"reviewed_release": "pinned"}\n'
            (repo / 'pc_demo/runtime.lock.json').write_bytes(original)
            destination = pathlib.Path(tmp) / 'checkout'
            for args in (['init', '-q'], ['add', '.gitattributes', 'pc_demo/runtime.lock.json'],
                         ['checkout-index', '--all', '--prefix=' + destination.as_posix() + '/']):
                subprocess.run(['git', '-c', 'core.autocrlf=true', *args], cwd=repo,
                               capture_output=True, check=True)
            self.assertEqual((destination / 'pc_demo/runtime.lock.json').read_bytes(), original)

    def test_models_and_media_cannot_be_staged_as_pc_source(self):
        for name in ('pc_demo/.local/model.bin','pc_demo/model.safetensors','pc_demo/draft.mp4',
                     'PC_DEMO/.LOCAL/settings.json','pc_demo/private.LOCAL.JSON',
                     '.CODEX/config.toml','pc_demo/.codex/settings.json',
                     'pc_demo/token.local.json','pc_demo/.venv/pyvenv.cfg','pc_demo/tool.exe'):
            with self.subTest(name=name),self.assertRaises(ValueError):
                validate_index_entry(name,100)

    def test_git_audit_checks_staged_bytes_and_rejects_forced_local_settings(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = pathlib.Path(tmp)
            source = repo / 'pc_demo/source with spaces.py'
            source.parent.mkdir()
            settings = repo / '.codex/config.toml'
            settings.parent.mkdir()
            settings.write_text('model = "fixture"', encoding='utf-8')
            (repo / '.gitignore').write_bytes((pathlib.Path(__file__).resolve().parents[1] / '.gitignore').read_bytes())

            def git(*args):
                return subprocess.run(['git', *args], cwd=repo, capture_output=True, check=True).stdout

            git('init', '-q')
            for path in ('.codex/config.toml', 'pc_demo/.codex/config.toml'):
                git('check-ignore', path)
            source.write_bytes(b'x' * (1024 * 1024 + 1))
            git('add', 'pc_demo')
            source.write_bytes(b'# small working copy')
            with patch('pc_demo.audit.ROOT', source.parent):
                with self.assertRaisesRegex(ValueError, 'large'):
                    audit_git()
                git('add', 'pc_demo')
                self.assertEqual(audit_git()['pc_source_files_checked'], 1)
                git('add', '-f', '.codex/config.toml')
                before = git('ls-files', '--stage')
                with self.assertRaisesRegex(ValueError, 'Codex'):
                    audit_git()
                self.assertEqual(git('ls-files', '--stage'), before)
                git('update-index', '--force-remove', '.codex/config.toml')
                oid = git('rev-parse', ':pc_demo/source with spaces.py').decode().strip()
                git('update-index', '--add', '--cacheinfo', f'120000,{oid},pc_demo/link.py')
                with self.assertRaisesRegex(ValueError, 'regular file'):
                    audit_git()

    def test_reviewed_small_source_is_allowed_and_large_json_is_not(self):
        validate_index_entry('pc_demo/runtime.lock.json',1024)
        with self.assertRaisesRegex(ValueError,'large'):
            validate_index_entry('pc_demo/blob.json',2*1024*1024)


if __name__=='__main__':
    unittest.main()
