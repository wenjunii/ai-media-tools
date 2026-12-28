"""Read-only Git index guard for PC source handoff; never pushes or publishes."""
import pathlib
import subprocess
from .common import ROOT

SOURCE_SUFFIXES = {'.py', '.ps1', '.md', '.json', '.txt', '.html', '.css', '.js'}
PRIVATE_DIRS = {'.local', '.venv', '.codex', '__pycache__', 'node_modules'}


def validate_index_entry(name, size):
    path = pathlib.PurePosixPath(name.casefold())
    if path == pathlib.PurePosixPath('.codex/config.toml'):
        raise ValueError('Local Codex project settings are staged. Unstage .codex/config.toml.')
    if not path.parts or path.parts[0] != 'pc_demo':
        return
    if PRIVATE_DIRS.intersection(path.parts):
        raise ValueError(f'Private PC runtime path in Git index: {name}')
    if path.suffix not in SOURCE_SUFFIXES or path.name.endswith('.local.json'):
        raise ValueError(f'Only reviewed PC source and documentation belong in Git: {name}')
    if size > 1024 * 1024:
        raise ValueError(f'Unexpected large PC file in Git index: {name}')


def audit_git():
    # Inspect staged object metadata in one call, even for oversized files.
    result = subprocess.run(
        ['git', '--no-replace-objects', 'ls-files', '-z',
         '--format=%(objectmode) %(stage) %(objectsize) %(path)', '--',
         ':(icase)pc_demo', ':(icase).codex/config.toml'],
        cwd=ROOT.parent, check=True, capture_output=True)
    count = 0
    for entry in result.stdout.split(b'\0'):
        if not entry:
            continue
        mode, stage, size, name = entry.decode('utf-8').split(' ', 3)
        if stage != '0' or mode not in ('100644', '100755'):
            raise ValueError(f'Expected a regular file without merge conflicts: {name}')
        validate_index_entry(name, int(size))
        count += 1
    return {'passed': True, 'pc_source_files_checked': count,
            'mode': 'read-only staged index; no publication'}
