"""Real image ingestion checks, using the already reviewed Pillow dependency."""
import base64
import io
import json
import os
import pathlib
import tempfile
import unittest
from unittest.mock import patch
from pc_demo.common import ROOT, read_json, write_json
from pc_demo.inputs import load_custom_input, save_custom_input, verify_custom_input

try:
    from PIL import Image, ImageCms
except ImportError:
    Image = None


@unittest.skipIf(Image is None, 'Run with the PC venv; Windows CI installs the pinned Pillow wheel')
class ArtworkInputTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = pathlib.Path(self.temporary.name)
        self.source = self.root / 'my artwork.png'

    def test_original_bytes_and_non_square_pixels_are_preserved(self):
        original = Image.new('RGB', (320, 192), '#347a56')
        original.putpixel((40, 40), (255, 0, 0))
        original.save(self.source)
        raw = self.source.read_bytes()
        prepared = load_custom_input(self.source)
        run = self.root / 'run'
        (run / 'inputs').mkdir(parents=True)
        manifest = save_custom_input(run, prepared)
        self.assertEqual(self.source.read_bytes(), raw)
        self.assertEqual((run / 'inputs/source.png').read_bytes(), raw)
        with Image.open(run / 'inputs/input.png') as image:
            self.assertEqual(image.size, (320, 192))
            self.assertEqual(image.tobytes(), original.tobytes())
        verify_custom_input(run, manifest)
        Image.new('RGB', (320, 192), 'red').save(run / 'inputs/input.png')
        with self.assertRaisesRegex(ValueError, 'archived original'):
            verify_custom_input(run, manifest)

    def test_jpeg_orientation_is_applied_once_and_metadata_is_removed(self):
        self.source = self.root / 'camera export.jpg'
        original = Image.new('RGB', (96, 64), 'red')
        original.paste('blue', (0, 0, 48, 64))
        exif = Image.Exif()
        exif[274] = 6
        original.save(self.source, exif=exif)
        _, result, details = load_custom_input(self.source)
        self.assertEqual(details['original_size'], [96, 64])
        self.assertEqual(details['input_size'], [64, 96])
        self.assertEqual(result.size, (64, 96))
        self.assertEqual(result.info, {})
        self.assertEqual(details['exif_orientation'], 6)
        self.assertGreater(result.getpixel((30, 10))[2], 200)
        self.assertGreater(result.getpixel((30, 80))[0], 200)

    def test_embedded_srgb_profile_is_converted_and_recorded(self):
        profile = ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
        Image.new('RGB', (64, 64), '#238f42').save(self.source, icc_profile=profile)
        _, image, details = load_custom_input(self.source)
        self.assertEqual(image.getpixel((10, 10)), (35, 143, 66))
        self.assertEqual(details['color'], 'converted embedded profile to sRGB')
        self.assertEqual(image.info, {})

    def test_invalid_profile_is_not_silently_discarded(self):
        Image.new('RGB', (64, 64)).save(self.source, icc_profile=b'not a profile')
        with self.assertRaisesRegex(ValueError, 'color profile'):
            load_custom_input(self.source)

    def test_transparency_is_rejected_but_opaque_rgba_is_supported(self):
        Image.new('RGBA', (64, 64), (1, 2, 3, 0)).save(self.source)
        with self.assertRaisesRegex(ValueError, 'Transparent'):
            load_custom_input(self.source)
        Image.new('RGBA', (64, 64), (1, 2, 3, 255)).save(self.source)
        self.assertEqual(load_custom_input(self.source)[1].mode, 'RGB')

    def test_animated_and_unsupported_formats_are_rejected(self):
        one, two = Image.new('RGB', (64, 64), 'red'), Image.new('RGB', (64, 64), 'blue')
        one.save(self.source, save_all=True, append_images=[two], duration=100, loop=0)
        with self.assertRaisesRegex(ValueError, 'Animated'):
            load_custom_input(self.source)
        one.save(self.source, format='BMP')
        with self.assertRaisesRegex(ValueError, 'PNG or JPEG'):
            load_custom_input(self.source)

    def test_large_dimensions_and_high_bit_depth_are_rejected(self):
        Image.new('RGB', (1025, 64)).save(self.source)
        with self.assertRaisesRegex(ValueError, '64 to 1024'):
            load_custom_input(self.source)
        Image.new('I;16', (64, 64)).save(self.source)
        with self.assertRaisesRegex(ValueError, '8-bit'):
            load_custom_input(self.source)

    def test_bounded_file_read_and_corrupt_input_do_not_start_a_run(self):
        self.source.write_bytes(b'x' * 41)
        with patch('pc_demo.inputs.MAX_BYTES', 40), self.assertRaisesRegex(ValueError, '20 MiB'):
            load_custom_input(self.source)
        with patch('pc_demo.pipeline.verified_runtime', side_effect=AssertionError('must validate first')):
            from pc_demo.pipeline import run_demo
            with self.assertRaises(OSError):
                run_demo(input_image=self.source)

    def test_contain_keeps_portrait_and_landscape_aspect_ratios(self):
        from pc_demo.render import contain
        for size in ((64, 128), (128, 64)):
            with self.subTest(size=size):
                result = contain(Image.new('RGB', size, 'red'), (256, 256), 'black')
                box = result.getbbox()
                self.assertEqual((box[2]-box[0])/(box[3]-box[1]), size[0]/size[1])
                self.assertEqual(result.getpixel((128, 128)), (255, 0, 0))

    def test_comparison_embeds_bicubic_and_actual_pixels_without_mutating_the_source(self):
        from pc_demo.compare import export_comparison
        from pc_demo.details import detail_crops

        run = self.root / 'runs' / 'run'
        (run / 'inputs').mkdir(parents=True)
        (run / 'outputs').mkdir()
        source = Image.new('RGB', (96, 64), 'red')
        source.putpixel((40, 20), (0, 0, 255))
        source.save(run / 'inputs/input.png')
        actual = Image.new('RGB', (384, 256), 'purple')
        actual.putpixel((80, 100), (0, 255, 0))
        actual.save(run / 'outputs/actual-output.png')
        manifest = {'source_asset': {'kind': 'custom'}, 'input_file': 'inputs/input.png',
                    'input_sha256': 'a' * 64, 'output_sha256': 'b' * 64, 'settings': {'input_size': [96, 64]}}
        story = read_json(ROOT / 'storyboard-artwork.json')
        story['title'] = '</script><script>bad()</script>__BEFORE__'
        write_json(run / 'storyboard.json', story)
        original = {p: p.read_bytes() for p in run.rglob('*') if p.is_file()}
        with (patch('pc_demo.common.LOCAL', self.root), patch('pc_demo.compare.LOCAL', self.root),
              patch('pc_demo.compare.reusable_inference', return_value=manifest),
              patch('subprocess.run', side_effect=AssertionError('unexpected command')),
              patch('urllib.request.urlopen', side_effect=AssertionError('unexpected download'))):
            result = export_comparison(run)
            page = pathlib.Path(result['comparison_page'])
            html = page.read_text(encoding='utf-8')
            data = json.loads(html.split('id="data">')[1].split('</script>')[0])
            edit = self.root / 'download.local.json'
            write_json(edit, data['story'])
            reopened = export_comparison(None, edit)
            self.assertEqual(reopened['source_run'], str(run.resolve()))
            self.assertNotEqual(reopened['comparison_page'], str(page))
        self.assertNotIn(str(self.root), html)
        self.assertNotIn('<script>bad()', html)
        self.assertEqual(data['story']['detail_crops']['source_run_id'], run.name)
        self.assertEqual(data['story']['title'], story['title'])
        self.assertEqual(detail_crops(data['story'], manifest)['compare'], [115, 51, 154])
        for name, expected in (('before', source.resize(actual.size, Image.Resampling.BICUBIC)), ('after', actual)):
            encoded = html.split(f'id="{name}" src="data:image/png;base64,')[1].split('"')[0]
            with Image.open(io.BytesIO(base64.b64decode(encoded, validate=True))) as image:
                self.assertEqual(image.size, expected.size)
                self.assertEqual(image.tobytes(), expected.tobytes())
        self.assertEqual(original, {p: p.read_bytes() for p in run.rglob('*') if p.is_file()})

    @unittest.skipUnless(os.name == 'nt', 'Production frames require Windows fonts')
    def test_each_scene_uses_its_own_matching_pixel_box(self):
        from pc_demo.render import Composer
        run = self.root / 'run'
        (run / 'inputs').mkdir(parents=True)
        (run / 'outputs').mkdir()
        for file, scale, colors in [('inputs/input.png', 1, ('red', 'blue')),
                                    ('outputs/actual-output.png', 4, ('yellow', 'green'))]:
            image = Image.new('RGB', (128 * scale, 64 * scale), colors[0])
            image.paste(colors[1], (64 * scale, 0, 128 * scale, 64 * scale))
            image.save(run / file)
        manifest = {'input_file': 'inputs/input.png', 'source_asset': {'kind': 'custom'},
                    'input_sha256': 'a', 'output_sha256': 'b', 'settings': {'input_size': [128, 64]}}
        story = read_json(ROOT / 'storyboard-artwork.json')
        story['detail_crops'] = {'input_sha256': 'a', 'output_sha256': 'b',
                                 'compare': [0, 0, 256], 'limitation': [256, 0, 256]}
        composer = Composer(run, story=story, manifest=manifest)
        for t, left, right in [(18, (255, 0, 0), (255, 255, 0)), (40.5, (0, 0, 255), (0, 128, 0))]:
            frame = composer.frame(t)
            self.assertEqual(frame.getpixel((200, 800)), left)
            self.assertEqual(frame.getpixel((700, 800)), right)

    @unittest.skipUnless(os.name == 'nt', 'Production frames require Windows fonts')
    def test_preview_images_match_a_saved_revision_including_its_process_card(self):
        from pc_demo.preview import _preview_frames
        from pc_demo.render import Composer
        from pc_demo.revisions import RevisionInputs

        run = self.root / 'run'
        (run / 'inputs').mkdir(parents=True)
        (run / 'outputs').mkdir()
        Image.new('RGB', (96, 64), '#347a56').save(run / 'inputs/input.png')
        Image.new('RGB', (384, 256), '#7a3456').save(run / 'outputs/actual-output.png')
        manifest = {'input_file': 'inputs/input.png', 'source_asset': {'kind': 'custom'},
                    'settings': {'input_size': [96, 64], 'gpu_id': -1}, 'inference': {'elapsed_seconds': 1.2}}
        story = read_json(ROOT / 'storyboard-artwork.json')
        story['segments'][0]['title'] = ['New hook']
        _preview_frames(RevisionInputs(run, manifest, story, {}, {}), self.root)
        self.assertNotIn('reused_inference', manifest)
        self.assertFalse((run / 'storyboard.json').exists())
        write_json(run / 'manifest.json', {**manifest, 'reused_inference': True})
        write_json(run / 'storyboard.json', story)
        revision = Composer(run)
        for index, segment in enumerate(story['segments'], 1):
            with Image.open(self.root / f'frames/scene-{index:02d}.png') as image:
                self.assertEqual(image.size, (1080, 1920))
                self.assertEqual(image.tobytes(), revision.frame(segment['start'] + 3).tobytes())
        with Image.open(self.root / 'frames/contact-sheet.jpg') as sheet:
            self.assertEqual(sheet.size, (1080, 1280))
