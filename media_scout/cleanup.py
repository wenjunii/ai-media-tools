"""Local housekeeping: remove disposable files, never the research archive."""

from datetime import date, datetime, timezone
import fcntl
import hashlib
from importlib.util import MAGIC_NUMBER, source_hash
import json
import marshal
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
import time
import uuid

from . import cleanup_index
from .client import repository_cache_key
from .storage import ROOT, locked, read_json, report_date, sha256, write_json

DAY = 86_400
METADATA_DAYS = 7
CACHE_DAYS = 60
TEMP_DAYS = 1
COUNTERS = {"unique_metadata", "observed", "unpublished", "observed_count",
            "observed_unique", "matched", "count", "total", "total_count"}
COLLECTIONS = {"records", "candidates", "matches", "items", "repos", "repositories"}
MANIFEST_ACTIONS = {"build", "built", "integrity", "seal", "sealed", "verification", "verified", "verify"}
MANIFEST_WORDS = MANIFEST_ACTIONS | set(
    "after before cleanup curation delivered delivery edition email export final gmail library local mail "
    "manifest output post postcleanup postdelivery postmerge postsend pre predelivery prepublication "
    "presend proof publication published report result send sent sync".split()
)


def _relative(value):
    if not isinstance(value, str):
        raise ValueError("Unsafe path in a sealed manifest; cleanup refused")
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts or not path.parts:
        raise ValueError("Unsafe path in a sealed manifest; cleanup refused")
    return path.as_posix()


def _regular(root, path, *, single_link=True):
    """Never follow a symlink or remove a multiply linked file."""
    try:
        rel = path.relative_to(root)
        if any((root / Path(*rel.parts[:i])).is_symlink() for i in range(1, len(rel.parts) + 1)):
            return None
        info = path.lstat()
        return info if stat.S_ISREG(info.st_mode) and (not single_link or info.st_nlink == 1) else None
    except FileNotFoundError:
        return None


def _identity(info):
    return [info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns]


def _mac_cache(root):
    """The only external scope is this checkout's macOS CPython mirror."""
    if sys.platform != "darwin" or root != ROOT or not root.is_relative_to(Path.home()):
        return None
    return Path.home() / "Library/Caches/com.apple.python" / root.relative_to("/")


def _has_annotations(path):
    """Keep Finder tags, comments, resource forks and unknown metadata."""
    if sys.platform != "darwin":
        return False
    try:
        result = subprocess.run(["/usr/bin/xattr", "-s", str(path)], capture_output=True, timeout=10)
    except (OSError, subprocess.TimeoutExpired):
        return True
    allowed = {b"com.apple.provenance"}
    if path.name == ".DS_Store":
        allowed.add(b"com.apple.FinderInfo")
    return result.returncode != 0 or bool(set(result.stdout.splitlines()) - allowed)


def _remove_mirrored_cache(path, entry):
    """Pin the cache directory so a swapped ancestor cannot redirect unlink."""
    directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        info = os.stat(path.name, dir_fd=directory, follow_symlinks=False)
        if (_identity(info) != entry["identity"] or info.st_uid != os.getuid()
                or info.st_nlink != 1 or not stat.S_ISREG(info.st_mode)):
            raise RuntimeError("Mac cache changed; kept")
        os.unlink(path.name, dir_fd=directory)
    finally:
        os.close(directory)


def _bytecode_proof(root, path, cache_info, *, mirror=False):
    """Match a recognizable CPython cache to a retained, regular source file."""
    name = re.fullmatch(r"([^.]+)\.(cpython-[0-9]+)(?:\.opt-[12])?\.pyc", path.name)
    if not name or name[2] != sys.implementation.cache_tag:
        return None
    folder = root / path.parent.name if mirror else path.parent.parent
    source = folder / (name[1] + ".py")
    info = _regular(root, source, single_link=False)
    if info is None:
        return None
    try:
        bytecode = path.read_bytes()
        if len(bytecode) <= 16 or bytecode[:4] != MAGIC_NUMBER:
            return None
        source_bytes = source.read_bytes()
    except OSError:
        return None
    current = _regular(root, source, single_link=False)
    if current is None or _identity(current) != _identity(info) or len(source_bytes) != info.st_size:
        return None
    flags = int.from_bytes(bytecode[4:8], "little")
    if flags in {1, 3}:
        expected = source_hash(source_bytes)
    elif flags == 0 and info.st_mtime_ns <= cache_info.st_mtime_ns:
        timestamp = int(info.st_mtime) & 0xffffffff
        size = info.st_size & 0xffffffff
        expected = timestamp.to_bytes(4, "little") + size.to_bytes(4, "little")
    else:
        return None
    if bytecode[8:16] != expected:
        return None
    if mirror:
        # Never load a cache as code. Compare its entire payload to fresh
        # compiler output for this absolute source path, without executing it.
        opt = re.search(r"\.opt-([12])\.pyc$", path.name)
        try:
            code = compile(source_bytes, str(source), "exec", dont_inherit=True,
                           optimize=int(opt[1]) if opt else 0)
            if marshal.dumps(code) != bytecode[16:]:
                return None
        except (SyntaxError, ValueError, OverflowError):
            return None
    return hashlib.sha256(bytecode).hexdigest(), {
        "path": source.relative_to(root).as_posix(),
        "sha256": hashlib.sha256(source_bytes).hexdigest(),
    }


def _sealed(root):
    protected, editions, manifests = {}, {}, {}
    reports = root / "reports"
    if reports.is_symlink():
        raise ValueError("Symlinked report archive; cleanup refused")
    for folder, dirs, names in os.walk(reports, followlinks=False):
        if any((Path(folder) / d).is_symlink() for d in dirs):
            raise ValueError("Symlinked report archive; cleanup refused")
        if "manifest.json" not in names:
            continue
        path = Path(folder) / "manifest.json"
        if not _regular(root, path, single_link=False):
            raise ValueError("Unsafe sealed manifest; cleanup refused")
        raw = path.read_bytes()
        value = json.loads(raw)
        hashes = value.get("sha256")
        if not isinstance(hashes, dict) or not hashes:
            raise ValueError("Incomplete sealed manifest; cleanup refused")
        rel = path.relative_to(root).as_posix()
        manifests[rel] = hashlib.sha256(raw).hexdigest()
        protected[rel] = manifests[rel]
        for name, digest in hashes.items():
            name = _relative(name)
            if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
                raise ValueError("Invalid sealed hash; cleanup refused")
            if name in protected and protected[name] != digest:
                raise ValueError("Conflicting sealed hashes; cleanup refused")
            protected[name] = digest
        day = value.get("report_date")
        if path == root / "reports" / str(day) / "manifest.json":
            report_date(day)
            editions[day] = (rel, hashes)
    return protected, editions, manifests


def _tracked(root):
    if not (root / ".git").exists():
        return set()
    result = subprocess.run(["git", "ls-files", "-z"], cwd=root, capture_output=True, timeout=30)
    if result.returncode:
        raise RuntimeError("Cannot inspect the Git index; cleanup refused")
    return set(result.stdout.decode("utf-8").split("\0")) - {""}


def _record_digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                    separators=(",", ":")).encode()).hexdigest()


def _records(value):
    """Recognize raw metadata copies, rejecting annotations and unknown wrappers."""
    if isinstance(value, list):
        rows = value
    elif isinstance(value, dict):
        keys = set(value) & COLLECTIONS
        if len(keys) == 1 and set(value) - keys <= COUNTERS:
            if not all(isinstance(value[k], int) and not isinstance(value[k], bool)
                       and value[k] >= 0 for k in set(value) - keys):
                return None
            rows = value[next(iter(keys))]
            if isinstance(rows, dict) and rows and all(
                    isinstance(v, dict) and isinstance(v.get("full_name"), str)
                    and k.casefold() == v["full_name"].casefold() for k, v in rows.items()):
                rows = list(rows.values())
        elif value and all(isinstance(v, dict) and isinstance(v.get("full_name"), str)
                           and k.casefold() == v["full_name"].casefold() for k, v in value.items()):
            rows = list(value.values())
        else:
            return None
    else:
        return None
    if not isinstance(rows, list) or not rows or not all(
            isinstance(v, dict) and isinstance(v.get("full_name"), str) for v in rows):
        return None
    return rows


def _source_records(root, day, hashes):
    records, sources = set(), {}
    prefix = f"research/{day}/queries/"
    for rel, expected in hashes.items():
        if not rel.startswith(prefix) or not rel.endswith(".json"):
            continue
        path = root / rel
        info = _regular(root, path, single_link=False)
        if info is None or sha256(path) != expected:
            raise ValueError("Sealed query changed; cleanup refused")
        value = read_json(path)
        if isinstance(value, dict) and isinstance(value.get("items"), list):
            for item in value["items"]:
                if isinstance(item, dict) and isinstance(item.get("full_name"), str):
                    records.add(_record_digest(item))
            sources[rel] = expected
    return records, sources


def _index_proof(root, folder, hashes):
    prefix = folder.relative_to(root).as_posix() + "/queries/"
    pages = {key[len(prefix):] for key in hashes
             if key.startswith(prefix) and cleanup_index.PAGE.fullmatch(key[len(prefix):])}

    def load_page(name):
        rel = prefix + name
        path = root / rel
        if not _regular(root, path, single_link=False):
            raise ValueError("Sealed query changed; cleanup refused")
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != hashes[rel]:
            raise ValueError("Sealed query changed; cleanup refused")
        return json.loads(raw)

    order = cleanup_index.verified_page_order(folder / cleanup_index.INDEX, pages, load_page)
    if order:
        return order, {prefix + name: hashes[prefix + name] for name in order}
    return None


def _remove_index(path, entry):
    # A SQLite client can start independently of Scout. Hold a non-blocking
    # POSIX write lock across the final checks and unlink, without writing.
    fd = os.open(path, os.O_RDWR | os.O_NOFOLLOW)
    with os.fdopen(fd, "rb") as stream:
        fcntl.lockf(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if (_identity(os.fstat(fd)) != entry["identity"]
                or hashlib.sha256(stream.read()).hexdigest() != entry["sha256"]
                or not cleanup_index.standalone(path) or path.lstat().st_nlink != 1
                or _identity(path.lstat()) != entry["identity"]):
            raise RuntimeError("Query index changed or acquired a sidecar; kept")
        path.unlink()


def _require_completed_work(root, editions):
    """Recovery state can change outside Scout's lock; check again before apply."""
    deliveries = root / "state/deliveries"
    if deliveries.is_symlink():
        raise ValueError("Unsafe delivery directory; cleanup refused")
    for receipt in deliveries.glob("*.json"):
        if not _regular(root, receipt, single_link=False):
            raise ValueError("Unsafe delivery receipt; cleanup refused")
        if read_json(receipt).get("status") in {"reserved", "uncertain"}:
            raise RuntimeError("Pending delivery reconciliation; cleanup refused")
    for edition in editions:
        receipt = root / "state/deliveries" / (edition + ".json")
        publication = root / "state/publications" / (edition + ".json")
        if (not _regular(root, receipt, single_link=False) or not _regular(root, publication, single_link=False)
                or read_json(receipt).get("status") != "sent"
                or read_json(publication).get("status") != "synced"):
            raise RuntimeError("Unfinished sealed edition/publication; cleanup refused")
    research = root / "research"
    if research.is_symlink():
        raise ValueError("Symlinked research archive; cleanup refused")
    for folder in research.glob("????-??-??"):
        if folder.is_symlink():
            raise ValueError("Symlinked research observation; cleanup refused")
        if folder.is_dir() and folder.name not in editions and any(folder.iterdir()):
            raise RuntimeError("Unfinished dated research; cleanup refused")


def _plan(root, day, stamp):
    protected, editions, manifests = _sealed(root)
    tracked = _tracked(root)
    protected.update({p: None for p in tracked})
    mirror = _mac_cache(root)
    _require_completed_work(root, editions)
    cache_path = root / "state/cleanup/kept-metadata.json"
    try:
        cached = read_json(cache_path, {}) if _regular(root, cache_path) else {}
    except (ValueError, UnicodeError):
        cached = {}
    kept = cached.get("files", {}) if isinstance(cached, dict) and cached.get("version") == 1 else {}
    kept = kept if isinstance(kept, dict) else {}
    entries, proofs, skipped = [], {}, 0

    def add(path, kind, minimum_age, *, expected=None, **extra):
        external = kind == "mac-python-bytecode"
        rel = path.relative_to(mirror if external else root).as_posix()
        info = _regular(Path("/") if external else root, path)
        if rel in protected or info is None or stamp - info.st_mtime < minimum_age * DAY:
            return False
        if kind == "research-python-bytecode" or external:
            if external and info.st_uid != os.getuid():
                return False
            proof = _bytecode_proof(root, path, info, mirror=external)
            if proof is None:
                return False
            digest, extra["retained_source"] = proof
            if external and extra["retained_source"]["path"] not in tracked:
                return False
        else:
            digest = sha256(path)
        if expected is not None and digest != expected:
            return False
        if _has_annotations(path):
            return False
        entries.append(dict(path=rel, kind=kind, bytes=info.st_size,
                            identity=_identity(info), sha256=digest, **extra))
        return True

    # These trees contain generated caches only. Never scan PC runtimes,
    # virtual environments, archived evidence, report updates or Git storage.
    for base in [root / "media_scout", root / "tests", root / "pc_demo"]:
        if base.is_symlink():
            continue
        for folder, dirs, files in os.walk(base, followlinks=False):
            dirs[:] = [d for d in dirs if d not in {".local", ".venv", "node_modules"}
                       and not (Path(folder) / d).is_symlink()]
            for name in files:
                path = Path(folder) / name
                if path.parent.name == "__pycache__" and path.suffix == ".pyc":
                    add(path, "python-bytecode", TEMP_DAYS)
                elif name == ".DS_Store":
                    add(path, "finder-metadata", TEMP_DAYS)
    add(root / ".DS_Store", "finder-metadata", TEMP_DAYS)
    for base in (root / "research", root / "state", root / "state/quality_research"):
        path = base / ".DS_Store"
        if _regular(root, path):
            with path.open("rb") as stream:
                if stream.read(8) == b"\x00\x00\x00\x01Bud1":
                    add(path, "finder-metadata", TEMP_DAYS)
    if mirror is not None:
        for folder in ("media_scout", "tests"):
            base = mirror / folder
            if any(p.is_symlink() for p in (base, *base.parents)):
                continue
            for path in sorted(base.glob("*.pyc")):
                add(path, "mac-python-bytecode", TEMP_DAYS)
    cache = root / "state/http-cache"
    if not cache.is_symlink():
        for path in cache.glob("*.json"):
            if re.fullmatch(r"[0-9a-f]{64}\.json", path.name):
                info = _regular(root, path)
                if info and info.st_size <= 3_000_000 and stamp - info.st_mtime >= CACHE_DAYS * DAY:
                    try:
                        entry = read_json(path)
                        url = entry.get("url")
                        if (entry.get("version") == 1 and isinstance(url, str)
                                and set(entry) == {"version", "url", "etag", "sha256", "body"}
                                and path.stem == repository_cache_key(url)):
                            add(path, "unused-http-cache", CACHE_DAYS)
                    except (ValueError, AttributeError, UnicodeError):
                        pass
    for base in [root / "state", cache]:
        if not base.is_symlink():
            for path in base.glob(".scout-*"):
                if re.fullmatch(r"\.scout-[a-z0-9_]{8}", path.name):
                    add(path, "abandoned-atomic-write", TEMP_DAYS)

    for edition, (manifest, hashes) in sorted(editions.items()):
        folder = root / "research" / edition
        if folder.is_symlink():
            continue
        working_cache = folder / "__pycache__"
        if not working_cache.is_symlink():
            for path in sorted(working_cache.glob("*.pyc")):
                add(path, "research-python-bytecode", TEMP_DAYS, edition=edition)

        # Metadata requires a complete record match in the sealed queries.
        if (date.fromisoformat(day) - date.fromisoformat(edition)).days < METADATA_DAYS:
            continue
        receipt = root / "state/deliveries" / (edition + ".json")
        publication = root / "state/publications" / (edition + ".json")
        if (not _regular(root, receipt, single_link=False) or not _regular(root, publication, single_link=False)
                or read_json(receipt).get("status") != "sent"
                or read_json(publication).get("status") != "synced"):
            continue
        manifest_size = (root / manifest).stat().st_size
        for path in sorted(folder.iterdir()) if folder.is_dir() else ():
            words = set(path.stem.split("-"))
            if (path.suffix in {".json", ".log"} and words & MANIFEST_ACTIONS and words <= MANIFEST_WORDS
                    and (info := _regular(root, path)) and info.st_size == manifest_size):
                add(path, "duplicate-manifest-output", TEMP_DAYS, expected=manifests[manifest],
                    edition=edition, retained_manifest=manifest)

        index = folder / cleanup_index.INDEX
        index_rel = index.relative_to(root).as_posix()
        info = _regular(root, index)
        if (info and index_rel not in protected and stamp - info.st_mtime >= TEMP_DAYS * DAY
                and cleanup_index.standalone(index)):
            signature = {"sha256": sha256(index), "manifest_sha256": manifests[manifest]}
            proof = None if kept.get(index_rel) == signature else _index_proof(root, folder, hashes)
            if proof is None:
                skipped += 1
                kept[index_rel] = signature
            else:
                order, queries = proof
                kept.pop(index_rel, None)
                if add(index, "redundant-query-index", TEMP_DAYS, expected=signature["sha256"],
                       edition=edition, page_order=order):
                    proofs[manifest] = {"manifest_sha256": manifests[manifest], "source_queries": queries}
        candidates = [p for p in folder.glob("*metadata*.json")
                      if p.relative_to(root).as_posix() not in protected
                      and _regular(root, p) and stamp - p.stat().st_mtime >= TEMP_DAYS * DAY]
        if not candidates:
            continue
        records, sources = None, None
        for path in candidates:
            rel = path.relative_to(root).as_posix()
            signature = {"sha256": sha256(path), "manifest_sha256": manifests[manifest]}
            # This cache can only retain a file. A stale or forged entry can
            # never authorize deletion or replace a source-provenance check.
            if kept.get(rel) == signature:
                skipped += 1
                continue
            try:
                rows = _records(read_json(path))
            except (ValueError, UnicodeError):
                rows = None
            if not rows:
                skipped += 1
                kept[rel] = signature
                continue
            if records is None:
                records, sources = _source_records(root, edition, hashes)
            if not all(_record_digest(row) in records for row in rows):
                skipped += 1
                kept[rel] = signature
                continue
            kept.pop(rel, None)
            if add(path, "redundant-query-metadata", TEMP_DAYS, edition=edition, records=len(rows)):
                proofs.setdefault(manifest, {"manifest_sha256": manifests[manifest],
                                              "source_queries": {}})["source_queries"].update(sources)
    return entries, proofs, manifests, skipped, kept


def cleanup(day=None, root=ROOT, *, apply=False, stamp=None):
    """Preview by default; apply recomputes the plan under Scout's idle lock."""
    root = Path(root).resolve()
    day = report_date(day)
    stamp = time.time() if stamp is None else stamp
    if (root / "state").is_symlink() or (root / "state/cleanup").is_symlink():
        raise ValueError("Unsafe cleanup state directory; cleanup refused")
    with locked(root):
        entries, proofs, manifests, skipped, kept = _plan(root, day, stamp)
        output = {"status": "applied" if apply else "preview", "as_of": day,
                  "retention_days": {"metadata": METADATA_DAYS, "unused_cache": CACHE_DAYS,
                                     "temporary": TEMP_DAYS},
                  "candidate_files": len(entries), "candidate_bytes": sum(p["bytes"] for p in entries),
                  "unproven_metadata_kept": skipped, "deleted_files": 0, "deleted_bytes": 0,
                  "candidates": entries, "proofs": proofs, "errors": []}
        if not apply:
            return output
        # Recheck provenance before any removal. An interrupted or uncertain
        # delivery is never a reason to change recovery files or retry a send.
        for rel, digest in manifests.items():
            if not _regular(root, root / rel, single_link=False) or sha256(root / rel) != digest:
                raise ValueError("Sealed manifest changed during cleanup planning")
        for proof in proofs.values():
            for rel, digest in proof["source_queries"].items():
                if not _regular(root, root / rel, single_link=False) or sha256(root / rel) != digest:
                    raise ValueError("Sealed query changed during cleanup planning")
        # The idle lock coordinates Scout commands, but external Git/editor
        # operations do not take it. Recheck the complete manifest inventory,
        # recovery guards and current index before opening a deletion journal.
        current_protected, current_editions, current_manifests = _sealed(root)
        if current_manifests != manifests:
            raise ValueError("Sealed archive changed during cleanup planning")
        _require_completed_work(root, current_editions)
        current_tracked = _tracked(root)
        current_protected.update({p: None for p in current_tracked})
        if any(entry["path"] in current_protected for entry in entries):
            raise RuntimeError("Cleanup candidate became protected during planning; cleanup refused")
        journal = root / "state/cleanup" / (
            datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:12] + ".json")
        output["receipt"] = journal.relative_to(root).as_posix()
        output["status"] = "in-progress"
        write_json(journal, output)
        for number, entry in enumerate(entries, 1):
            try:
                external = entry["kind"] == "mac-python-bytecode"
                base = _mac_cache(root) if external else root
                if base is None:
                    raise RuntimeError("Mac cache scope unavailable; kept")
                path = base / entry["path"]
                info = _regular(Path("/") if external else root, path)
                if external and (not info or info.st_uid != os.getuid()
                                 or entry["retained_source"]["path"] not in current_tracked):
                    raise RuntimeError("Mac cache ownership or tracked source changed; kept")
                if info is None or _identity(info) != entry["identity"] or sha256(path) != entry["sha256"]:
                    raise RuntimeError("Candidate changed; kept")
                if _has_annotations(path):
                    raise RuntimeError("File metadata changed or unavailable; kept")
                if "retained_manifest" in entry:
                    source = root / entry["retained_manifest"]
                    if not _regular(root, source, single_link=False) or sha256(source) != entry["sha256"]:
                        raise RuntimeError("Retained manifest changed; kept")
                retained = entry.get("retained_source")
                if retained:
                    source = root / retained["path"]
                    if not _regular(root, source, single_link=False) or sha256(source) != retained["sha256"]:
                        raise RuntimeError("Retained Python source changed; kept")
                if entry["kind"] == "redundant-query-index":
                    _remove_index(path, entry)
                elif external:
                    _remove_mirrored_cache(path, entry)
                else:
                    path.unlink()
                entry["deleted"] = True
                output["deleted_files"] += 1
                output["deleted_bytes"] += entry["bytes"]
            except (OSError, RuntimeError) as error:
                output["errors"].append({"path": entry["path"], "reason": str(error)})
            if number % 25 == 0 or output["errors"]:
                write_json(journal, output)
        output["status"] = "partial" if output["errors"] else "applied"
        write_json(journal, output)
        write_json(root / "state/cleanup/kept-metadata.json", {"version": 1, "files": kept})
        return output
