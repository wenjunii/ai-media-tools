"""Archive local research references without contacting GitHub or other hosts."""
import base64
import json
import hashlib
import pathlib
import zlib
from .common import ROOT, select_profile, sha256, stamp, write_json

MAX_LIBRARY_MIB = 128
MAX_LIBRARY_BYTES = MAX_LIBRARY_MIB * 1024 * 1024
DATA_TAG = b'<script id="library-data" type="application/octet-stream">'


def _embedded_snapshot(index, checksum):
    """Read data only. Never render HTML, run JavaScript or fetch a fallback."""
    if index.is_symlink() or checksum.is_symlink():
        raise ValueError('Local library files must not be symbolic links')
    with index.open('rb') as stream:
        page = stream.read(MAX_LIBRARY_BYTES + 1)
    if len(page) > MAX_LIBRARY_BYTES:
        raise ValueError(f'Local library exceeds the {MAX_LIBRARY_MIB} MiB snapshot limit')
    if page.count(DATA_TAG) != 1:
        raise ValueError('Missing or ambiguous local library data')
    start = page.index(DATA_TAG) + len(DATA_TAG)
    end = page.find(b'</script>', start)
    if end < start:
        raise ValueError('Unterminated local library data')
    try:
        compressed = base64.b64decode(page[start:end], validate=True)
        decoder = zlib.decompressobj(wbits=31)
        raw = decoder.decompress(compressed, MAX_LIBRARY_BYTES + 1)
    except (ValueError, zlib.error) as error:
        raise ValueError('Invalid compressed local library') from error
    if len(raw) > MAX_LIBRARY_BYTES:
        raise ValueError(f'Local library exceeds the {MAX_LIBRARY_MIB} MiB snapshot limit')
    expected = hashlib.sha256(raw).hexdigest().encode('ascii') + b'  library.json\n'
    with checksum.open('rb') as stream:
        if not decoder.eof or decoder.unused_data or stream.read(len(expected) + 1) != expected:
            raise ValueError('Local library does not match its published checksum')
    return raw


def read_library_source(source=None):
    """Bounded local read shared by preflight and the immutable run archive."""
    path = pathlib.Path(source).resolve() if source is not None else ROOT.parent / 'public/library.json'
    try:
        if source is None:
            index = path.with_name('index.html')
            checksum = path.with_name('library.sha256')
            if index.exists() or checksum.exists() or index.is_symlink() or checksum.is_symlink():
                return index, _embedded_snapshot(index, checksum)
        with path.open('rb') as stream:
            raw = stream.read(MAX_LIBRARY_BYTES + 1)
    except OSError as error:
        raise ValueError('Cannot read the local library snapshot. Sync it when needed or pass '
                         '-LibraryFile with a local JSON file; demos do not download the library.') from error
    if len(raw) > MAX_LIBRARY_BYTES:
        raise ValueError(f'Local library exceeds the {MAX_LIBRARY_MIB} MiB snapshot limit')
    return path, raw


def parse_profile(raw, tool_id):
    try:
        library = json.loads(raw.decode('utf-8-sig'))
        if not isinstance(library, dict) or not isinstance(library.get('tools'), list):
            raise ValueError('Local library must contain a tools array')
        version = select_profile(library, tool_id)
        edition = version.get('edition_id') or version['date']
        if not isinstance(edition, str) or not edition:
            raise ValueError('Selected profile must identify its edition')
    except (KeyError, TypeError, AttributeError, UnicodeError) as error:
        raise ValueError('Local library has an invalid profile structure or encoding') from error
    return version, edition


def inspect_library(tool_id, source=None):
    """Read and validate a snapshot without creating an archive or run."""
    path, raw = read_library_source(source)
    _, edition = parse_profile(raw, tool_id)
    return {'path': str(path), 'sha256': hashlib.sha256(raw).hexdigest(),
            'bytes': len(raw), 'profile_edition': edition,
            'freshness': 'Saved local snapshot; no live freshness check was performed'}


def archive_library(run, tool_id, source=None):
    path, raw = read_library_source(source)
    evidence = run / 'evidence'
    evidence.mkdir(parents=True, exist_ok=True)
    # Preserve supplied bytes, including an invalid JSON file, in this new run.
    snapshot = evidence / 'library.json'
    with snapshot.open('xb') as stream:
        stream.write(raw)
    origin = {'mode': 'local_snapshot', 'source': str(path), 'captured_utc': stamp(),
              'sha256': sha256(snapshot), 'bytes': len(raw), 'network_requests': 0,
              'freshness': 'Saved local snapshot; no live freshness check was performed'}
    write_json(evidence / 'library-origin.json', origin)
    version, edition = parse_profile(raw, tool_id)
    write_json(evidence / 'selected-profile.json', version)
    return {'library_source': str(path), 'library_sha256': origin['sha256'],
            'library_access': origin, 'profile_edition': edition}
