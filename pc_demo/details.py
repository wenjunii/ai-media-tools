"""Matching square crops in output pixels, shared by the editor and video."""
from .inputs import input_relative, validate_size

DETAIL_SCENES = ('compare', 'limitation')


def detail_crops(story, manifest):
    width, height = (n * 4 for n in validate_size(manifest['settings']['input_size']))
    if 'detail_crops' not in story:
        # Preserve the original compositor's edge rounding for historical drafts.
        if manifest.get('source_asset'):
            radius = min(width, height) * .3
            x, y = round(width / 2 - radius), round(height / 2 - radius)
            side = round(width / 2 + radius) - x
        else:
            x, y = round(width * .12), round(height * .33)
            side = round(width * .60) - x
        return {kind: [x, y, side] for kind in DETAIL_SCENES}

    selection = story['detail_crops']
    if not isinstance(selection, dict) or any(
            not manifest.get(key) or selection.get(key) != manifest[key]
            for key in ('input_sha256', 'output_sha256')):
        raise ValueError('Detail crops do not match this input and output. Select the saved run used in compare.')
    for kind in DETAIL_SCENES:
        crop = selection.get(kind)
        if not isinstance(crop, list) or len(crop) != 3 or any(type(v) is not int for v in crop):
            raise ValueError(f'{kind} needs a detail crop of three integer pixels [x, y, size]')
        x, y, side = crop
        if min(x, y) < 0 or side < 1 or x + side > width or y + side > height:
            raise ValueError(f'{kind} detail crop must fit inside the {width} x {height} output')
    return {kind: selection[kind] for kind in DETAIL_SCENES}


def comparison_images(run, manifest):
    from PIL import Image

    size = validate_size(manifest['settings']['input_size'])
    with Image.open(run / input_relative(manifest)) as original, Image.open(run / 'outputs/actual-output.png') as output:
        if original.size != size or output.size != tuple(n * 4 for n in size):
            raise ValueError('Image dimensions do not match the recorded 4x inference')
        before = original.convert('RGB').resize(output.size, Image.Resampling.BICUBIC)
        return before, output.convert('RGB')
