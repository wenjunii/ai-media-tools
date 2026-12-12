"""Create a new edit from preserved inference; never download or rerun the app."""
import copy
import json
import shutil
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from .common import ROOT, LOCAL, checked_run_path, read_json, sha256, stamp, write_json
from .storyboard import load_storyboard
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


@dataclass(frozen=True)
class RevisionInputs:
    source: Path
    manifest: dict
    story: dict
    receipt: dict
    check: dict


def checked_revision_inputs(source, storyboard=None):
    """Bind the check and preview to the same source, edit and media receipt."""
    from .preflight import production_checks, report

    source = checked_run_path(source)
    original = reusable_inference(source)
    story_path = Path(storyboard).resolve() if storyboard else source / 'storyboard.json'
    story = load_storyboard(story_path)
    _, _, receipt, origin = _revision_setup(source, original)
    result = report(production_checks(story, receipt))
    result.update(source_run=str(source), inference_origin_run=original.get('inference_origin_run', source.name),
                  storyboard=str(story_path), render_setup_origin=origin,
                  not_tested=['Speech synthesis, spoken timing and listening quality',
                              'Media-tool execution, video verification and creator approval'])
    return RevisionInputs(source, original, story, receipt, result)


def inspect_revision(source, storyboard=None):
    """Check the files and local dependencies a revision will use."""
    return checked_revision_inputs(source, storyboard).check


def prepare_revision(source, storyboard=None):
    """Copy verified inputs/evidence to a distinct run; old drafts stay untouched."""
    source = checked_run_path(source)
    original = reusable_inference(source)
    story = load_storyboard(storyboard or source / 'storyboard.json')
    inference_evidence, receipt_bytes, receipt, setup_origin = _revision_setup(source, original)
    run = LOCAL / 'runs' / datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ-realesrgan-revision')
    run.mkdir(parents=True, exist_ok=False)
    for name in ('inputs', 'outputs', 'logs', 'audio', 'qa', 'evidence'):
        (run / name).mkdir()
    manifest = copy.deepcopy(original)
    for field in ('video_sha256', 'finished_utc', 'human_review'):
        manifest.pop(field, None)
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


def revise_demo(source, storyboard=None):
    from .pipeline import finish_draft, record_failure
    run, manifest, receipt = prepare_revision(source, storyboard)
    try:
        print(f'Reusing preserved app output from {manifest["inference_origin_run"]}', flush=True)
        finish_draft(run, manifest, receipt)
    except Exception as error:
        record_failure(run, manifest, error, 'revision-render')
        raise
    return run
