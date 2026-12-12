"""Audition an edit with saved app output, without creating a production run."""
import json
from datetime import datetime, timezone

from .common import LOCAL, ROOT, read_json, sha256, stamp, write_json
from .narration import NarrationTimingError, prepare_narration, speech_label
from .preflight import require_pass
from .revisions import checked_revision_inputs, reusable_inference


def write_preview_page(directory, story, timings, voice, source_id):
    data = {'title': story['title'], 'voice': voice, 'source': source_id,
            'scenes': [{key: segment[key] for key in ('kind', 'title', 'start', 'end', 'narration')}
                       for segment in story['segments']],
            'timings': [{**item, 'speech_label': speech_label(item)} for item in timings]}
    # Keep storyboard text inside the JSON element, even for literal </script>.
    encoded = json.dumps(data, ensure_ascii=True).replace('<', '\\u003c')
    template = (ROOT / 'preview-template.html').read_text(encoding='utf-8')
    # Embed the local player first so user text is never treated as a template.
    player = (ROOT / 'preview-player.js').read_text(encoding='utf-8')
    page = template.replace('__PREVIEW_PLAYER__', player).replace('__PREVIEW_DATA__', encoded)
    (directory / 'preview.html').write_text(page, encoding='utf-8')


def _preview_frames(edit, directory):
    from .render import Composer, save_scene_frames

    # Compose the revision's process card even when previewing a first edit.
    composer = Composer(edit.source, story=edit.story, manifest={**edit.manifest, 'reused_inference': True})
    save_scene_frames(composer, directory / 'frames')


def preview_revision(source, storyboard=None):
    edit = checked_revision_inputs(source, storyboard)
    require_pass(edit.check)
    directory = LOCAL / 'previews' / datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    directory.mkdir(parents=True, exist_ok=False)
    try:
        write_json(directory / 'preflight.json', edit.check)
        story_path = directory / 'storyboard.json'
        write_json(story_path, edit.story)
        story_hash = sha256(story_path)
        _preview_frames(edit, directory)
        if reusable_inference(edit.source) != edit.manifest:
            raise ValueError('Source run changed during preview. Check the saved run and try again.')

        (directory / 'audio').mkdir()
        issue = None
        try:
            prepare_narration(directory, edit.receipt['hardware']['media_tools']['ffmpeg']['path'])
        except NarrationTimingError as error:
            # Preserve all six uncut clips so the creator can hear what needs editing.
            issue = str(error)
        if sha256(story_path) != story_hash:
            raise ValueError('Storyboard changed during preview. Try again with the edited copy.')
        timings = read_json(directory / 'audio/timings.json')
        voice = read_json(directory / 'audio/voice.json')['voice']
        result = {'schema_version': 1, 'created_utc': stamp(), 'source_run': str(edit.source),
                  'inference_origin_run': edit.check['inference_origin_run'],
                  'input_sha256': edit.manifest['input_sha256'], 'output_sha256': edit.manifest['output_sha256'],
                  'storyboard': str(story_path), 'storyboard_sha256': story_hash,
                  'preview_page': str(directory / 'preview.html'), 'voice': voice,
                  'status': 'timing_blocked' if issue else 'ready', 'timing_error': issue,
                  'timings': timings, 'social_publishing_enabled': False, 'schedule_enabled': False}
        write_preview_page(directory, edit.story, timings, voice, edit.source.name)
        write_json(directory / 'preview.json', result)
        return result
    except Exception as error:
        write_json(directory / 'failure.json', {'created_utc': stamp(), 'error': str(error)})
        raise RuntimeError(f'{error} Preview files saved in {directory}') from error
