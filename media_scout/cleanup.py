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
    return [info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns]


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


def _remove_candidate(path, entry):
    """Check the opened file after slower provenance and attribute checks."""
    directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        index = entry["kind"] == "redundant-query-index"
        flags = os.O_RDWR if index else os.O_RDONLY
        fd = os.open(path.name, flags | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=directory)
        with os.fdopen(fd, "rb") as stream:
            if index:
                # SQLite clients do not take Scout's lock. Hold a non-blocking
                # POSIX write lock through unlink without writing to the index.
                fcntl.lockf(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
            opened = os.fstat(fd)
            if (not stat.S_ISREG(opened.st_mode) or opened.st_nlink != 1
                    or _identity(opened) != entry["identity"]
                    or (entry["kind"] == "mac-python-bytecode" and opened.st_uid != os.getuid())
                    or hashlib.sha256(stream.read()).hexdigest() != entry["sha256"]):
                raise RuntimeError("Kept a changed candidate")
            if index and not cleanup_index.standalone(path):
                raise RuntimeError("Kept a query index with a new sidecar")
            # Recheck the name relative to the same directory handle. A change
            # during hashing, including a same-size edit, invalidates the proof.
            current = os.stat(path.name, dir_fd=directory, follow_symlinks=False)
            if _identity(current) != entry["identity"] or current.st_nlink != 1:
                raise RuntimeError("Kept a changed candidate")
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


def _unique_keys(pairs):
    """Default JSON decoding would silently discard earlier annotations."""
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return result


def _sealed_query(root, rel, expected):
    path = root / rel
    if not _regular(root, path, single_link=False):
        raise ValueError("Sealed query changed; cleanup refused")
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError("Sealed query changed; cleanup refused")
    return json.loads(raw)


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


def _counted(items, phase, on_progress, interval):
    """Count completed work, including skipped files, without logging paths."""
    if not on_progress:
        yield from items
        return
    total = len(items)
    on_progress(phase, 0, total)
    for count, item in enumerate(items, 1):
        yield item
        if count % interval == 0 or count == total:
            on_progress(phase, count, total)


def _source_records(root, day, hashes, on_progress=None):
    records, sources = set(), {}
    prefix = f"research/{day}/queries/"
    queries = [(rel, digest) for rel, digest in hashes.items()
               if rel.startswith(prefix) and rel.endswith(".json")]
    for rel, expected in _counted(queries, "Metadata queries", on_progress, 250):
        value = _sealed_query(root, rel, expected)
        if isinstance(value, dict) and isinstance(value.get("items"), list):
            for item in value["items"]:
                if isinstance(item, dict) and isinstance(item.get("full_name"), str):
                    records.add(_record_digest(item))
            sources[rel] = expected
    return records, sources


def _index_proof(root, folder, hashes, on_progress=None):
    prefix = folder.relative_to(root).as_posix() + "/queries/"
    pages = {key[len(prefix):] for key in hashes
             if key.startswith(prefix) and cleanup_index.PAGE.fullmatch(key[len(prefix):])}
    loaded = 0

    def load_page(name):
        nonlocal loaded
        rel = prefix + name
        if on_progress and not loaded:
            on_progress("Index pages read", 0, len(pages))
        page = _sealed_query(root, rel, hashes[rel])
        loaded += 1
        if on_progress and (loaded % 250 == 0 or loaded == len(pages)):
            on_progress("Index pages read", loaded, len(pages))
        return page

    order = cleanup_index.verified_page_order(folder / cleanup_index.INDEX, pages, load_page)
    if order:
        return order, {prefix + name: hashes[prefix + name] for name in order}
    return None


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


def _plan(root, day, stamp, on_progress=None):
    if on_progress:
        on_progress("Cleanup inventory", 0, 1)
    protected, editions, manifests = _sealed(root)
    tracked = _tracked(root)
    protected.update({p: None for p in tracked})
    mirror = _mac_cache(root)
    _require_completed_work(root, editions)
    if on_progress:
        on_progress("Cleanup inventory", 1, 1)
    cache_path = root / "state/cleanup/kept-metadata.json"
    try:
        cached = read_json(cache_path, {}) if _regular(root, cache_path) else {}
    except (ValueError, UnicodeError):
        cached = {}
    kept = cached.get("files", {}) if isinstance(cached, dict) and cached.get("version") == 1 else {}
    kept = kept if isinstance(kept, dict) else {}
    entries, proofs, skipped = [], {}, 0

    def add(path, kind, minimum_age, *, expected=None, header=None, **extra):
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
        elif header is not None:
            raw = path.read_bytes()
            if not raw.startswith(header):
                return False
            digest = hashlib.sha256(raw).hexdigest()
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
        add(base / ".DS_Store", "finder-metadata", TEMP_DAYS, header=b"\x00\x00\x00\x01Bud1")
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
                        raw = path.read_bytes()
                        entry = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_keys)
                        url = entry.get("url")
                        if (entry.get("version") == 1 and isinstance(url, str)
                                and set(entry) == {"version", "url", "etag", "sha256", "body"}
                                and path.stem == repository_cache_key(url)):
                            add(path, "unused-http-cache", CACHE_DAYS, expected=hashlib.sha256(raw).hexdigest())
                    except (ValueError, AttributeError, UnicodeError):
                        pass
    for base in [root / "state", cache]:
        if not base.is_symlink():
            for path in base.glob(".scout-*"):
                if re.fullmatch(r"\.scout-[a-z0-9_]{8}", path.name):
                    add(path, "abandoned-atomic-write", TEMP_DAYS)

    for edition, (manifest, hashes) in _counted(sorted(editions.items()), "Editions scanned", on_progress, 10):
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
            proof = None if kept.get(index_rel) == signature else _index_proof(root, folder, hashes, on_progress)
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
            raw = path.read_bytes()
            signature = {"sha256": hashlib.sha256(raw).hexdigest(), "manifest_sha256": manifests[manifest]}
            # This cache can only retain a file. A stale or forged entry can
            # never authorize deletion or replace a source-provenance check.
            if kept.get(rel) == signature:
                skipped += 1
                del raw
                continue
            try:
                rows = _records(json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_keys))
            except (ValueError, UnicodeError):
                rows = None
            del raw
            if not rows:
                skipped += 1
                kept[rel] = signature
                continue
            if records is None:
                records, sources = _source_records(root, edition, hashes, on_progress)
            if not all(_record_digest(row) in records for row in rows):
                skipped += 1
                kept[rel] = signature
                continue
            kept.pop(rel, None)
            if add(path, "redundant-query-metadata", TEMP_DAYS, expected=signature["sha256"],
                   edition=edition, records=len(rows)):
                proofs.setdefault(manifest, {"manifest_sha256": manifests[manifest],
                                              "source_queries": {}})["source_queries"].update(sources)
            else:
                skipped += 1
    return entries, proofs, manifests, skipped, kept


def cleanup(day=None, root=ROOT, *, apply=False, stamp=None, on_progress=None):
    """Preview by default; apply recomputes the plan under Scout's idle lock."""
    root = Path(root).resolve()
    day = report_date(day)
    stamp = time.time() if stamp is None else stamp
    if (root / "state").is_symlink() or (root / "state/cleanup").is_symlink():
        raise ValueError("Unsafe cleanup state directory; cleanup refused")
    with locked(root):
        entries, proofs, manifests, skipped, kept = _plan(root, day, stamp, on_progress)
        by_kind = {}
        for entry in entries:
            counts = by_kind.setdefault(entry["kind"], {"candidate_files": 0, "candidate_bytes": 0,
                                                        "deleted_files": 0, "deleted_bytes": 0})
            counts["candidate_files"] += 1
            counts["candidate_bytes"] += entry["bytes"]
        output = {"status": "applied" if apply else "preview", "as_of": day,
                  "retention_days": {"metadata": METADATA_DAYS, "unused_cache": CACHE_DAYS,
                                     "temporary": TEMP_DAYS},
                  "candidate_files": len(entries), "candidate_bytes": sum(p["bytes"] for p in entries),
                  "unproven_metadata_kept": skipped, "deleted_files": 0, "deleted_bytes": 0,
                  "by_kind": by_kind, "candidates": entries, "proofs": proofs, "errors": []}
        if not apply:
            return output
        # Recheck provenance before any removal. An interrupted or uncertain
        # delivery is never a reason to change recovery files or retry a send.
        for rel, digest in _counted(manifests.items(), "Manifest rechecks", on_progress, 10):
            if not _regular(root, root / rel, single_link=False) or sha256(root / rel) != digest:
                raise ValueError("Sealed manifest changed during cleanup planning")
        for proof in proofs.values():
            for rel, digest in _counted(proof["source_queries"].items(), "Query rechecks", on_progress, 250):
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
        for number, entry in enumerate(_counted(entries, "Candidates processed", on_progress, 25), 1):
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
                if info is None or _identity(info) != entry["identity"]:
                    raise RuntimeError("Kept a changed candidate")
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
                _remove_candidate(path, entry)
                entry["deleted"] = True
                output["deleted_files"] += 1
                output["deleted_bytes"] += entry["bytes"]
                by_kind[entry["kind"]]["deleted_files"] += 1
                by_kind[entry["kind"]]["deleted_bytes"] += entry["bytes"]
            except (OSError, RuntimeError) as error:
                output["errors"].append({"path": entry["path"], "reason": str(error)})
            if number % 25 == 0 or output["errors"]:
                write_json(journal, output)
        output["status"] = "partial" if output["errors"] else "applied"
        write_json(journal, output)
        write_json(root / "state/cleanup/kept-metadata.json", {"version": 1, "files": kept})
        return output
