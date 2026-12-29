"""Make a self-contained crop editor from verified local inference pixels."""
import base64
import io
import json
from datetime import datetime, timezone

from .common import LOCAL, ROOT
from .details import comparison_images, detail_crops
from .revisions import resolve_edit, reusable_inference


def _pixels(image):
    # Render RGB pixels only. Do not expose archived filenames, EXIF or logs.
    data = io.BytesIO()
    image.info.clear()
    image.save(data, format='PNG')
    return base64.b64encode(data.getvalue()).decode('ascii')


def export_comparison(run, storyboard=None):
    run, _, story = resolve_edit(run, storyboard)
    if run.parent != (LOCAL / 'runs').resolve():
        raise ValueError('Select a saved run directly under pc_demo/.local/runs for comparison.')
    manifest = reusable_inference(run)
    crops = detail_crops(story, manifest)
    before, after = comparison_images(run, manifest)
    if reusable_inference(run) != manifest:
        raise ValueError('The source changed while opening the comparison. Check the run and try again.')
    story['detail_crops'] = {**crops, 'source_run_id': run.name, 'input_sha256': manifest['input_sha256'],
                             'output_sha256': manifest['output_sha256']}
    name = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    data = {'story': story, 'run': run.name, 'width': after.width, 'height': after.height,
            'filename': f'detail-{name}.local.json'}
    template = (ROOT / 'compare-template.html').read_text(encoding='utf-8')
    player = (ROOT / 'compare-player.js').read_text(encoding='utf-8')
    page = template.replace('__PLAYER__', player).replace('__BEFORE__', _pixels(before))
    page = page.replace('__AFTER__', _pixels(after))
    # Insert untrusted text last so that it cannot become markup or template tokens.
    page = page.replace('__DATA__', json.dumps(data, ensure_ascii=True).replace('<', '\\u003c'))
    directory = LOCAL / 'comparisons'
    directory.mkdir(exist_ok=True, parents=True)
    destination = directory / f'{name}.html'
    with destination.open('x', encoding='utf-8') as stream:
        stream.write(page)
    return {'comparison_page': str(destination), 'source_run': str(run), 'output_size': list(after.size),
            'storyboard_download': data['filename'], 'detail_crops': story['detail_crops']}
