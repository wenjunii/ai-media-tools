"""Create a new edit from preserved inference; never download or rerun the app."""
import copy
import hashlib
import json
import shutil
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from .common import ROOT, LOCAL, find_saved_run, read_json, resolve_run, sha256, stamp, write_json
from .storyboard import load_storyboard, validate_storyboard
from .details import detail_crops
from .inputs import input_relative, provenance_hashes, source_relative, validate_size


def reusable_inference(run):
    manifest = read_json(run / 'manifest.json')
    lock = read_json(ROOT / 'runtime.lock.json')
    if not isinstance(manifest, dict):
        raise ValueError('Source run has no valid manifest')
    app, settings = manifest.get('app', {}), manifest.get('settings', {})
    if (not isinstance(app, dict) or not isinstance(settings, dict)
            or app.get('library_id') != lock['app']['library_id']
            or app.get('sha256') != lock['app']['sha256']
            or settings.get('model') != lock['app']['model'] or settings.get('scale') != 4):
        raise ValueError('Source is not a supported reviewed Real-ESRGAN illustration run')
    validate_size(settings.get('input_size'))
    command = read_json(run / 'logs/inference.command.json')
    recorded = manifest.get('inference', {})
    if (not isinstance(command, dict) or not isinstance(recorded, dict)
            or command.get('returncode') != 0 or recorded.get('returncode') != 0
            or not command.get('argv') or command.get('argv') != recorded.get('argv')):
        raise ValueError('Source run has no matching successful inference record')
    for relative, digest in provenance_hashes(manifest).items():
        if sha256(run / relative) != digest:
            raise ValueError(f'Source integrity failure: {relative}')
    for name in ('inference.stdout.log', 'inference.stderr.log'):
        if not (run / 'logs' / name).is_file():
            raise ValueError(f'Source inference log is missing: {name}')
    return manifest


def _revision_setup(source, original):
    inference_evidence = source / ('evidence/inference' if original.get('reused_inference') else 'evidence')
    inference_setup = inference_evidence / 'setup.json'
    current_setup = LOCAL / 'setup.json'
    parent_setup = source / 'evidence/setup.json'
    render_setup = next((path for path in (current_setup, parent_setup) if path.is_file()), inference_setup)
    if render_setup != inference_setup:
        read_json(inference_setup)  # The original inference receipt still belongs with the source evidence.
    receipt_bytes = render_setup.read_bytes()
    receipt = json.loads(receipt_bytes.decode('utf-8-sig'))
    origin = 'local setup' if render_setup == current_setup else 'source run'
    return inference_evidence, receipt_bytes, receipt, origin


def resolve_edit(source, storyboard):
    """Only an explicitly supplied storyboard can select a different run."""
    if storyboard is None:
        source = resolve_run(source)
        path = source / 'storyboard.json'
        story = load_storyboard(path)
    else:
        path = Path(storyboard).resolve()
        story = load_storyboard(path)
        crops = story.get('detail_crops')
        if isinstance(crops, dict) and 'source_run_id' in crops:
            recorded = find_saved_run(crops['source_run_id'])
            if recorded is None:
                raise ValueError('The comparison source run is unavailable. Use history to locate the saved run.')
            if source is not None and resolve_run(source) != recorded:
                raise ValueError('This storyboard names a different run. Omit -RunDirectory to use its saved source.')
            source = recorded
        else:
            source = resolve_run(source)
    return source, path, story


def _revision_source(source, storyboard, preview_directory):
    if preview_directory is None:
        source, path, story = resolve_edit(source, storyboard)
        original = reusable_inference(source)
        detail_crops(story, original)
        return source, original, path, story

    if source is not None or storyboard is not None:
        raise ValueError('A preview already selects its source run and storyboard. Omit --run and --storyboard.')
    directory = Path(preview_directory).resolve()
    if directory.parent != (LOCAL / 'previews').resolve() or not directory.is_dir():
        raise ValueError('Choose a saved preview directory under pc_demo/.local/previews')
    receipt = directory / 'preview.json'
    path = directory / 'storyboard.json'
    if (directory / 'failure.json').exists() or receipt.is_symlink() or path.is_symlink():
        raise ValueError('Preview failed or its files are linked. Make a new preview.')
    record = read_json(receipt)
    if (not isinstance(record, dict) or type(record.get('schema_version')) is not int
            or record['schema_version'] != 1 or record.get('status') != 'ready'
            or record.get('timing_error') is not None):
        raise ValueError('A ready preview is required. Fix any timing errors and preview again.')
    # Use the neighboring file, never an arbitrary storyboard path from the receipt.
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != record.get('storyboard_sha256'):
        raise ValueError('Storyboard changed after preview. Preview the edited file again.')
    story = validate_storyboard(json.loads(raw.decode('utf-8-sig')))
    timings = record.get('timings')
    if (not isinstance(timings, list) or len(timings) != len(story['segments'])
            or any(not isinstance(t, dict) or t.get('fits') is not True or t.get('index') != i
                   or t.get('kind') != story['segments'][i]['kind'] for i, t in enumerate(timings))):
        raise ValueError('Preview lacks passing timings for every scene. Make a new preview.')
    saved = record.get('source_run')
    if not isinstance(saved, str) or Path(saved).parent != (LOCAL / 'runs').resolve():
        raise ValueError('Preview has no valid local source run')
    source = resolve_run(saved)
    original = reusable_inference(source)
    if (record.get('inference_origin_run') != original.get('inference_origin_run', source.name)
            or any(record.get(key) != original[key] for key in ('input_sha256', 'output_sha256'))):
        raise ValueError('Saved inference differs from this preview. Verify the source and preview again.')
    detail_crops(story, original)
    return source, original, path, story


@dataclass(frozen=True)
class RevisionInputs:
    source: Path
    manifest: dict
    story: dict
    receipt: dict
    check: dict


def checked_revision_inputs(source, storyboard=None, *, preview_directory=None):
    """Bind the check and preview to the same source, edit and media receipt."""
    from .preflight import production_checks, report

    source, original, story_path, story = _revision_source(source, storyboard, preview_directory)
    _, _, receipt, origin = _revision_setup(source, original)
    result = report(production_checks(story, receipt))
    if preview_directory is not None:
        result['preview_directory'] = str(story_path.parent)
    result.update(source_run=str(source), inference_origin_run=original.get('inference_origin_run', source.name),
                  storyboard=str(story_path), render_setup_origin=origin,
                  not_tested=['Speech synthesis, spoken timing and listening quality',
                              'Media-tool execution, video verification and creator approval'])
    return RevisionInputs(source, original, story, receipt, result)


def inspect_revision(source, storyboard=None, *, preview_directory=None):
    """Check the files and local dependencies a revision will use."""
    return checked_revision_inputs(source, storyboard, preview_directory=preview_directory).check


def prepare_revision(source, storyboard=None, *, preview_directory=None):
    """Copy verified inputs/evidence to a distinct run; old drafts stay untouched."""
    source, original, story_path, story = _revision_source(source, storyboard, preview_directory)
    inference_evidence, receipt_bytes, receipt, setup_origin = _revision_setup(source, original)
    run = LOCAL / 'runs' / datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ-realesrgan-revision')
    run.mkdir(parents=True, exist_ok=False)
    for name in ('inputs', 'outputs', 'logs', 'audio', 'qa', 'evidence'):
        (run / name).mkdir()
    manifest = copy.deepcopy(original)
    for field in ('video_sha256', 'finished_utc', 'human_review', 'preview_id'):
        manifest.pop(field, None)
    if preview_directory is not None:
        manifest['preview_id'] = story_path.parent.name
    manifest.update(created_utc=stamp(), status='running', operation='revision', reused_inference=True,
                    parent_run=source.name, inference_origin_run=original.get('inference_origin_run', source.name),
                    inherited_failures=original.get('inherited_failures', []) + original.get('failures', []),
                    render_setup_origin=setup_origin,
                    failures=[], social_publishing_enabled=False, schedule_enabled=False)
    write_json(run / 'manifest.json', manifest)
    from .pipeline import record_failure, snapshot_source
    try:
        shutil.copyfile(source / 'manifest.json', run / 'evidence/parent-manifest.json')
        manifest['parent_manifest_sha256'] = sha256(run / 'evidence/parent-manifest.json')
        # Flatten the original inference evidence across repeated revisions.
        shutil.copytree(inference_evidence, run / 'evidence/inference')
        (run / 'evidence/setup.json').write_bytes(receipt_bytes)
        for relative in (input_relative(original), 'outputs/actual-output.png',
                         'logs/inference.command.json', 'logs/inference.stdout.log', 'logs/inference.stderr.log'):
            shutil.copyfile(source / relative, run / relative)
        original_file = source_relative(original)
        if original_file:
            shutil.copyfile(source / original_file, run / original_file)
        if (source / 'inputs/source-artwork.png').is_file():
            shutil.copyfile(source / 'inputs/source-artwork.png', run / 'inputs/source-artwork.png')
        write_json(run / 'storyboard.json', story)
        manifest['source_git_commit'] = snapshot_source(run)
        manifest['source_snapshot'] = 'evidence/source/pc_demo (current edit); evidence/inference/source (original app run)'
        write_json(run / 'manifest.json', manifest)
        reusable_inference(run)  # Recheck copied bytes, including a concurrent source edit.
    except Exception as error:
        record_failure(run, manifest, error, 'revision-copy')
        raise
    return run, manifest, receipt


def revise_demo(source, storyboard=None, *, preview_directory=None):
    from .pipeline import finish_draft, record_failure
    run, manifest, receipt = prepare_revision(source, storyboard, preview_directory=preview_directory)
    try:
        print(f'Reusing preserved app output from {manifest["inference_origin_run"]}', flush=True)
        finish_draft(run, manifest, receipt)
    except Exception as error:
        record_failure(run, manifest, error, 'revision-render')
        raise
    return run
