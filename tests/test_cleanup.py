"""Deletion boundaries, recovery provenance and concurrent-work protection."""

from contextlib import redirect_stderr, redirect_stdout
import hashlib
from importlib.util import cache_from_source
from io import StringIO
import json
import os
from pathlib import Path
import py_compile
import sqlite3
import subprocess
import tempfile
import time
import unittest
from unittest.mock import patch

from media_scout import cli
from media_scout import cleanup as housekeeping
from media_scout import cleanup_index
from media_scout.storage import locked, sha256, write_json, write_text


class CleanupTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.day, self.edition = "2026-11-06", "2026-10-20"
        self.stamp = time.time()
        self.row = {"id": 1, "full_name": "owner/art", "description": "Creative AI tool",
                    "license": {"spdx_id": "MIT"}, "stargazers_count": 8}
        self.query = self.root / "research" / self.edition / "queries/images-0-page-1.json"
        write_json(self.query, {"items": [self.row]})
        self.manifest = self.root / "reports" / self.edition / "manifest.json"
        self.hashes = {self.query.relative_to(self.root).as_posix(): sha256(self.query)}
        self.seal()
        write_json(self.root / f"state/deliveries/{self.edition}.json", {"status": "sent"})
        write_json(self.root / f"state/publications/{self.edition}.json", {"status": "synced"})

    def seal(self):
        write_json(self.manifest, {"report_date": self.edition, "sha256": self.hashes})

    def old(self, rel, data="temporary"):
        path = self.root / rel
        write_text(path, data)
        os.utime(path, (self.stamp - 70 * housekeeping.DAY,) * 2)
        return path

    def metadata(self, value=None, name="query-metadata-union.json"):
        return self.old(f"research/{self.edition}/{name}",
                        json.dumps([self.row] if value is None else value))

    def run_cleanup(self, apply=False):
        return housekeeping.cleanup(self.day, self.root, apply=apply, stamp=self.stamp)

    def research_cache(self, name, mode=py_compile.PycInvalidationMode.TIMESTAMP):
        source = self.old(f"research/{self.edition}/{name}.py", "value = 1\n")
        bytecode = Path(py_compile.compile(str(source), doraise=True, invalidation_mode=mode))
        os.utime(bytecode, (self.stamp - 2 * housekeeping.DAY,) * 2)
        return source, bytecode

    def test_matching_old_research_bytecode_is_reclaimed_with_source_proof(self):
        paths = [
            self.research_cache("timestamped"),
            self.research_cache("hashed", py_compile.PycInvalidationMode.CHECKED_HASH),
        ]
        preview = self.run_cleanup()
        self.assertEqual(preview["candidate_files"], 2)
        entries = {entry["path"]: entry for entry in preview["candidates"]}
        for source, bytecode in paths:
            self.assertTrue(bytecode.exists())
            entry = entries[bytecode.relative_to(self.root).as_posix()]
            self.assertEqual(entry["kind"], "research-python-bytecode")
            self.assertEqual(entry["retained_source"]["sha256"], sha256(source))
        result = self.run_cleanup(apply=True)
        self.assertEqual(result["deleted_files"], 2)
        for source, bytecode in paths:
            self.assertFalse(bytecode.exists())
            self.assertEqual(source.read_text(), "value = 1\n")
        self.assertEqual(sha256(self.query), self.hashes[self.query.relative_to(self.root).as_posix()])

    def test_mac_mirror_requires_tracked_source_and_reproducible_payload(self):
        with tempfile.TemporaryDirectory() as home:
            mirror = Path(home).resolve() / "Library/Caches/com.apple.python" / self.root.resolve().relative_to("/")
            tracked, caches = set(), {}
            for name in ("proof", "untracked", "modified", "fresh", "other"):
                module = "tests" if name == "other" else "media_scout"
                rel = f"{module}/{name}.py"
                source = self.old(rel, "value = 1\n").resolve()
                if name != "untracked":
                    tracked.add(rel)
                dest = (mirror if name != "other" else mirror.parent / "other") / module
                dest.mkdir(parents=True, exist_ok=True)
                cache = dest / Path(cache_from_source(str(source))).name
                py_compile.compile(str(source), cfile=str(cache), doraise=True)
                if name == "modified":
                    cache.write_bytes(cache.read_bytes() + b"annotation")
                if name != "fresh":
                    os.utime(cache, (self.stamp - 2 * housekeeping.DAY,) * 2)
                caches[name] = cache
            with patch.object(housekeeping, "_mac_cache", return_value=mirror), \
                    patch.object(housekeeping, "_tracked", return_value=tracked):
                preview = self.run_cleanup()
                self.assertEqual(preview["candidate_files"], 1)
                self.assertEqual(preview["candidates"][0]["kind"], "mac-python-bytecode")
                self.assertTrue(caches["proof"].exists())
                result = self.run_cleanup(apply=True)
            self.assertEqual(result["deleted_files"], 1)
            for name, cache in caches.items():
                self.assertEqual(cache.exists(), name != "proof")

    def test_mac_mirror_is_scoped_to_local_checkout_without_symlinks(self):
        with patch.object(housekeeping.sys, "platform", "darwin"), \
                patch.object(Path, "home", return_value=self.root.resolve().parent), \
                patch.object(housekeeping, "ROOT", self.root.resolve()):
            self.assertIsNone(housekeeping._mac_cache(self.root.resolve() / "other"))
            mirror = housekeeping._mac_cache(self.root.resolve())
            self.assertEqual(mirror, Path.home() / "Library/Caches/com.apple.python"
                             / self.root.resolve().relative_to("/"))
        outside = self.old("outside/cache.pyc")
        (self.root / "cache").symlink_to(outside.parent, target_is_directory=True)
        with patch.object(housekeeping, "_mac_cache", return_value=self.root / "cache"):
            self.assertEqual(self.run_cleanup(apply=True)["deleted_files"], 0)
        self.assertTrue(outside.exists())

    def test_finder_metadata_is_limited_to_known_directories_and_header(self):
        good = self.old("state/quality_research/.DS_Store", "\x00\x00\x00\x01Bud1" + "x" * 512)
        unknown = self.old("research/.DS_Store", "unrecognized")
        nested = self.old(f"research/{self.edition}/queries/.DS_Store", good.read_text())
        self.assertEqual(self.run_cleanup(apply=True)["deleted_files"], 1)
        self.assertFalse(good.exists())
        self.assertTrue(unknown.exists() and nested.exists())

    def test_only_old_exact_manifest_command_output_is_redundant(self):
        prefix = f"research/{self.edition}/"
        raw = self.manifest.read_text()
        matches = [self.old(prefix + name, raw) for name in ("final-verify.json", "build.log")]
        kept = [self.old(prefix + name, raw) for name in ("build-receipt.json", "backup.json",
                                                        "evidence/verify.json", "verify-final-preserve.json")]
        kept.append(self.old(prefix + "verified-after-build.json", raw[:-1] + " "))
        kept.append(self.old(prefix + "verify.json", raw))
        os.utime(kept[-1], (self.stamp,) * 2)
        self.assertEqual(housekeeping.cleanup("2026-10-26", self.root, stamp=self.stamp)["candidate_files"], 0)
        result = self.run_cleanup(apply=True)
        self.assertEqual(result["deleted_files"], 2)
        self.assertEqual(self.manifest.read_text(), raw)
        self.assertTrue(all(path.exists() for path in kept))
        self.assertFalse(any(path.exists() for path in matches))
        for item in result["candidates"]:
            self.assertEqual(item["sha256"], sha256(self.root / item["retained_manifest"]))

    def test_mac_extended_metadata_fails_closed(self):
        with patch.object(housekeeping.sys, "platform", "darwin"), \
                patch.object(housekeeping.subprocess, "run") as run:
            for status, names, keep in [(0, b"com.apple.provenance\n", False),
                                        (0, b"com.apple.metadata:_kMDItemUserTags\n", True),
                                        (0, b"com.apple.ResourceFork\n", True), (1, b"", True)]:
                run.return_value = subprocess.CompletedProcess([], status, stdout=names)
                self.assertEqual(housekeeping._has_annotations(self.manifest), keep)

    def test_new_annotation_during_apply_preserves_candidate(self):
        copy = self.old(f"research/{self.edition}/verify.json", self.manifest.read_text())
        with patch.object(housekeeping, "_has_annotations", side_effect=[False, True]):
            result = self.run_cleanup(apply=True)
        self.assertEqual(result["status"], "partial")
        self.assertTrue(copy.exists())

    def query_index(self, extra=None):
        path = self.query.parent.parent / cleanup_index.INDEX
        db = sqlite3.connect(path)
        try:
            with db:
                for sql in cleanup_index.SCHEMA.values():
                    db.execute(sql)
                db.execute("INSERT INTO files VALUES (?,?,?)", (self.query.name, 0, 1))
                db.execute("INSERT INTO repositories VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                           (1, "owner/art", self.row["description"], "MIT", None, None, 8, None, "", 0, 0))
                db.execute("INSERT INTO matches VALUES (1,'images')")
                db.execute("INSERT INTO names VALUES (1,'owner/art')")
                if extra:
                    db.execute(extra)
        finally:
            db.close()
        os.utime(path, (self.stamp - 2 * housekeeping.DAY,) * 2)
        return path

    def test_query_index_requires_every_row_and_retains_rebuild_proof(self):
        path = self.query_index()
        metadata = self.metadata()
        result = self.run_cleanup(apply=True)
        self.assertEqual(result["deleted_files"], 2)
        self.assertFalse(path.exists() or metadata.exists())
        entry = next(e for e in result["candidates"] if e["kind"] == "redundant-query-index")
        self.assertEqual(entry["page_order"], [self.query.name])
        self.assertEqual(next(iter(result["proofs"].values()))["source_queries"], self.hashes)
        self.assertEqual(sha256(self.query), next(iter(self.hashes.values())))

    def test_index_annotations_incomplete_pages_and_unknown_schema_survive(self):
        for change in ("UPDATE repositories SET description='annotation'", "DELETE FROM matches",
                       "INSERT INTO names VALUES (2,'extra/name')", "UPDATE files SET page=2",
                       "CREATE TABLE private_notes(note TEXT)", "PRAGMA user_version=2"):
            with self.subTest(change=change):
                path = self.query_index(change)
                self.assertEqual(self.run_cleanup()["candidate_files"], 0)
                self.assertTrue(path.exists())
                path.unlink()

    def test_index_with_new_sidecar_after_planning_is_preserved(self):
        path = self.query_index()
        original = housekeeping._plan

        def changed(*args):
            plan = original(*args)
            Path(str(path) + "-wal").touch()
            return plan

        with patch.object(housekeeping, "_plan", side_effect=changed):
            self.assertEqual(self.run_cleanup(apply=True)["status"], "partial")
        self.assertTrue(path.exists())
        self.assertEqual(self.run_cleanup()["candidate_files"], 0)

    def test_index_source_tampering_stops_apply(self):
        path = self.query_index()
        self.query.write_text("{}")
        with self.assertRaisesRegex(ValueError, "Sealed query changed"):
            self.run_cleanup(apply=True)
        self.assertTrue(path.exists())

    def test_unproven_and_recent_research_bytecode_is_retained(self):
        stale, stale_cache = self.research_cache("stale")
        write_text(stale, "value = 2\n")
        missing, orphan = self.research_cache("missing")
        missing.unlink()
        _, fresh = self.research_cache("fresh")
        os.utime(fresh, (self.stamp,) * 2)
        unfamiliar = self.old(f"research/{self.edition}/__pycache__/unknown.pyc")
        nested_source = self.old(f"research/{self.edition}/evidence/example.py", "value = 1\n")
        nested = Path(py_compile.compile(str(nested_source), doraise=True))
        os.utime(nested, (self.stamp - 2 * housekeeping.DAY,) * 2)
        self.assertEqual(self.run_cleanup(apply=True)["deleted_files"], 0)
        self.assertTrue(all(path.exists() for path in (stale_cache, orphan, fresh, unfamiliar, nested)))

    def test_research_cache_is_kept_if_retained_source_changes_after_planning(self):
        source, bytecode = self.research_cache("working")
        original = housekeeping._plan

        def changed(*args):
            plan = original(*args)
            info = source.stat()
            write_text(source, "value = 2\n")
            os.utime(source, ns=(info.st_atime_ns, info.st_mtime_ns))
            return plan

        with patch.object(housekeeping, "_plan", side_effect=changed):
            result = self.run_cleanup(apply=True)
        self.assertEqual(result["status"], "partial")
        self.assertEqual(result["errors"][0]["reason"], "Retained Python source changed; kept")
        self.assertTrue(bytecode.exists())

    def test_preview_then_apply_removes_only_proven_copy_and_journals_recovery(self):
        path = self.metadata()
        before = self.query.read_bytes()
        plan = self.run_cleanup()
        self.assertEqual(plan["candidate_files"], 1)
        self.assertTrue(path.exists())
        self.assertFalse((self.root / "state/cleanup").exists())
        result = self.run_cleanup(apply=True)
        self.assertEqual(result["deleted_files"], 1)
        self.assertFalse(path.exists())
        self.assertEqual(self.query.read_bytes(), before)
        journal = json.loads((self.root / result["receipt"]).read_text())
        self.assertEqual(journal["status"], "applied")
        self.assertIn(self.query.relative_to(self.root).as_posix(),
                      next(iter(journal["proofs"].values()))["source_queries"])
        self.assertEqual(self.run_cleanup()["candidate_files"], 0)

    def test_cli_progress_is_opt_in_count_only_and_preserves_json(self):
        def invoke(*options):
            stdout, stderr = StringIO(), StringIO()
            with patch.object(cli, "ROOT", self.root), \
                    patch.object(cli, "load_config", return_value={"timezone": "America/New_York"}), \
                    patch("sys.argv", ["media-scout", "cleanup", "--date", self.day, *options]), \
                    redirect_stdout(stdout), redirect_stderr(stderr):
                self.assertEqual(cli.main(), 0, stderr.getvalue())
            for line in stderr.getvalue().splitlines():
                self.assertRegex(line, r"^[A-Za-z ]+ [0-9]+/[0-9]+$")
            return json.loads(stdout.getvalue()), stderr.getvalue()

        metadata = self.metadata()
        index = self.query_index()
        size = index.stat().st_size
        quiet, stderr = invoke()
        self.assertEqual(stderr, "")
        preview, progress = invoke("--progress")
        self.assertEqual(preview, quiet)
        self.assertNotIn("candidates", preview)
        self.assertNotIn("proofs", preview)
        self.assertIn("Index pages read 1/1", progress)
        self.assertIn("Metadata queries 1/1", progress)
        self.assertIn("Editions scanned 1/1", progress)
        self.assertNotIn("Candidates processed", progress)
        self.assertFalse((self.root / "state/cleanup").exists())
        self.assertEqual(preview["by_kind"]["redundant-query-index"],
                         {"candidate_files": 1, "candidate_bytes": size, "deleted_files": 0, "deleted_bytes": 0})
        applied, progress = invoke("--progress", "--apply", "--full")
        self.assertIn("Manifest rechecks 1/1", progress)
        self.assertIn("Query rechecks 1/1", progress)
        self.assertIn("Candidates processed 2/2", progress)
        self.assertEqual(applied["by_kind"]["redundant-query-index"]["deleted_bytes"], size)
        self.assertEqual(sum(v["deleted_bytes"] for v in applied["by_kind"].values()), applied["deleted_bytes"])
        self.assertEqual(json.loads((self.root / applied["receipt"]).read_bytes()), applied)
        self.assertFalse(metadata.exists() or index.exists())
        self.assertEqual(invoke()[0]["by_kind"], {})

    def test_progress_counts_kept_candidates_without_claiming_they_were_deleted(self):
        path = self.metadata()
        self.old("tests/__pycache__/old.pyc")
        events = []

        def progress(phase, count, total):
            events.append((phase, count, total))
            if phase == "Candidates processed" and count == 0:
                path.write_text("in use")

        result = housekeeping.cleanup(self.day, self.root, apply=True, stamp=self.stamp, on_progress=progress)
        self.assertEqual(result["status"], "partial")
        self.assertEqual(events[-1], ("Candidates processed", 2, 2))
        self.assertEqual(result["by_kind"]["redundant-query-metadata"]["deleted_files"], 0)
        self.assertEqual(result["by_kind"]["python-bytecode"]["deleted_files"], 1)
        self.assertEqual(result["deleted_files"], 1)
        self.assertEqual(path.read_text(), "in use")

    def test_raw_map_and_counter_wrappers_are_recoverable_but_annotations_are_kept(self):
        for value in [{"owner/art": self.row}, {"unique_metadata": 1, "records": [self.row]},
                      {"observed": 4, "unpublished": 1, "candidates": [self.row]},
                      {"unique_metadata": 1, "records": {"owner/art": self.row}}]:
            path = self.metadata(value)
            self.assertEqual(self.run_cleanup(apply=True)["deleted_files"], 1)
            self.assertFalse(path.exists())
        for value in [{"candidates": [self.row], "note": "Unique research judgment"},
                      [dict(self.row, research_note="Keep this assessment")],
                      [{"full_name": "owner/other"}], {"records": [self.row], "count": "annotated"}]:
            path = self.metadata(value)
            self.assertEqual(self.run_cleanup(apply=True)["deleted_files"], 0)
            self.assertTrue(path.exists())

    def test_protected_and_tracked_files_are_never_candidates(self):
        path = self.metadata()
        self.hashes[path.relative_to(self.root).as_posix()] = sha256(path)
        bytecode = self.old("media_scout/__pycache__/proof.pyc")
        self.hashes[bytecode.relative_to(self.root).as_posix()] = sha256(bytecode)
        _, research_cache = self.research_cache("sealed")
        self.hashes[research_cache.relative_to(self.root).as_posix()] = sha256(research_cache)
        self.seal()
        tracked = self.old("tests/__pycache__/tracked.pyc")
        with patch.object(housekeeping, "_tracked", return_value={tracked.relative_to(self.root).as_posix()}):
            self.assertEqual(self.run_cleanup(apply=True)["deleted_files"], 0)
        self.assertTrue(all(p.exists() for p in [path, bytecode, research_cache, tracked]))

    def test_active_unsealed_recent_and_pc_runtime_work_are_kept(self):
        path = self.metadata()
        os.utime(path, (self.stamp,) * 2)
        runtime = self.old("pc_demo/.local/runtime/__pycache__/model.pyc")
        self.assertEqual(self.run_cleanup(apply=True)["deleted_files"], 0)
        self.assertTrue(all(p.exists() for p in [path, runtime]))

    def test_unfinished_research_preserves_atomic_recovery_files(self):
        atomic = self.old("state/.scout-abcdefgh")
        self.old("research/2026-11-05/queries/in-progress.json", "{}")
        with self.assertRaisesRegex(RuntimeError, "Unfinished dated research"):
            self.run_cleanup(apply=True)
        self.assertTrue(atomic.exists())

    def test_pending_send_or_unfinished_publication_blocks_all_deletions(self):
        path = self.old("media_scout/__pycache__/old.pyc")
        receipt = self.root / f"state/deliveries/{self.edition}.json"
        for status in ["reserved", "uncertain"]:
            write_json(receipt, {"status": status})
            with self.assertRaisesRegex(RuntimeError, "reconciliation"):
                self.run_cleanup(apply=True)
            self.assertTrue(path.exists())
        write_json(receipt, {"status": "sent"})
        (self.root / f"state/publications/{self.edition}.json").unlink()
        with self.assertRaisesRegex(RuntimeError, "Unfinished"):
            self.run_cleanup(apply=True)
        self.assertTrue(path.exists())

    def test_tampered_provenance_blocks_before_any_deletion(self):
        metadata = self.metadata()
        bytecode = self.old("tests/__pycache__/old.pyc")
        self.query.write_text('{"items": []}')
        with self.assertRaisesRegex(ValueError, "Sealed query changed"):
            self.run_cleanup(apply=True)
        self.assertTrue(metadata.exists())
        self.assertTrue(bytecode.exists())

    def test_changed_candidate_is_kept_and_partial_status_is_recorded(self):
        path = self.metadata()
        original = housekeeping._plan
        def changed(*args):
            plan = original(*args)
            path.write_text("new work after planning")
            return plan
        with patch.object(housekeeping, "_plan", side_effect=changed):
            result = self.run_cleanup(apply=True)
        self.assertEqual(result["status"], "partial")
        self.assertEqual(path.read_text(), "new work after planning")

    def test_source_changed_after_plan_also_blocks_deletion(self):
        path = self.metadata()
        original = housekeeping._plan
        def changed(*args):
            plan = original(*args)
            self.query.write_text("changed source")
            return plan
        with patch.object(housekeeping, "_plan", side_effect=changed), \
                self.assertRaisesRegex(ValueError, "Sealed query changed"):
            self.run_cleanup(apply=True)
        self.assertTrue(path.exists())

    def test_metadata_replaced_during_query_scan_needs_its_own_proof(self):
        path = self.metadata()
        original = housekeeping._source_records
        replacement = [dict(self.row, notes="Keep this edited review")]

        def replace(*args, **kwargs):
            result = original(*args, **kwargs)
            self.metadata(replacement)  # An editor restored an older, annotated copy.
            return result

        with patch.object(housekeeping, "_source_records", side_effect=replace):
            result = self.run_cleanup(apply=True)
        self.assertEqual(result["deleted_files"], 0)
        self.assertEqual(result["unproven_metadata_kept"], 1)
        self.assertEqual(json.loads(path.read_bytes()), replacement)

    def test_metadata_with_duplicate_json_keys_is_kept(self):
        # A normal JSON decoder would silently discard the first description.
        raw = json.dumps([self.row]).replace('"description":', '"description":"notes","description":')
        path = self.old(f"research/{self.edition}/metadata.json", raw)
        self.assertEqual(self.run_cleanup(apply=True)["deleted_files"], 0)
        self.assertEqual(path.read_text(), raw)

    def test_cache_replaced_during_recognition_is_kept(self):
        url = "https://api.github.com/repos/owner/art"
        key = housekeeping.repository_cache_key(url)
        rel = f"state/http-cache/{key}.json"
        original = self.old(rel, json.dumps({"version": 1, "url": url, "etag": '"v1"',
                                             "sha256": "hash", "body": "data"}))

        def replace(value):
            self.assertEqual(value, url)
            self.old(rel, "unique notes")
            return key

        with patch.object(housekeeping, "repository_cache_key", side_effect=replace):
            result = self.run_cleanup(apply=True)
        self.assertEqual(result["deleted_files"], 0)
        self.assertEqual(original.read_text(), "unique notes")

    def test_same_size_edit_during_last_attribute_check_is_preserved(self):
        path = self.metadata()
        before = path.stat()
        edited = path.read_bytes().replace(b"owner/art", b"owner/new")
        calls = []

        def annotate(candidate):
            calls.append(candidate)
            if len(calls) == 2:
                path.write_bytes(edited)
                os.utime(path, ns=(before.st_atime_ns, before.st_mtime_ns))
            return False

        with patch.object(housekeeping, "_has_annotations", side_effect=annotate):
            result = self.run_cleanup(apply=True)
        self.assertEqual(result["status"], "partial")
        self.assertEqual(result["deleted_files"], 0)
        self.assertEqual(path.read_bytes(), edited)

    def test_recovery_state_changes_after_planning_block_every_deletion(self):
        path = self.old("tests/__pycache__/old.pyc")
        receipt = self.root / f"state/deliveries/{self.edition}.json"
        publication = self.root / f"state/publications/{self.edition}.json"
        unfinished = self.root / "research/2026-11-05/queries/in-progress.json"
        original = housekeeping._plan
        changes = [
            ("reserved", lambda: write_json(receipt, {"status": "reserved"})),
            ("uncertain", lambda: write_json(receipt, {"status": "uncertain"})),
            ("publication", publication.unlink),
            ("research", lambda: write_json(unfinished, {})),
        ]
        for name, mutate in changes:
            with self.subTest(name=name):
                write_json(receipt, {"status": "sent"})
                write_json(publication, {"status": "synced"})

                def changed(*args):
                    plan = original(*args)
                    mutate()
                    return plan

                with patch.object(housekeeping, "_plan", side_effect=changed), \
                        self.assertRaises(RuntimeError):
                    self.run_cleanup(apply=True)
                self.assertTrue(path.exists())
                self.assertFalse((self.root / "state/cleanup").exists())

    def test_new_sealed_manifest_after_planning_blocks_every_deletion(self):
        path = self.old("tests/__pycache__/old.pyc")
        original = housekeeping._plan

        def changed(*args):
            plan = original(*args)
            write_json(self.root / f"reports/{self.edition}/updates/r2/manifest.json",
                       {"report_date": self.edition,
                        "sha256": {path.relative_to(self.root).as_posix(): sha256(path)}})
            return plan

        with patch.object(housekeeping, "_plan", side_effect=changed), \
                self.assertRaisesRegex(ValueError, "Sealed archive changed"):
            self.run_cleanup(apply=True)
        self.assertTrue(path.exists())
        self.assertFalse((self.root / "state/cleanup").exists())

    def test_candidate_staged_after_planning_is_preserved(self):
        path = self.old("tests/__pycache__/old.pyc")
        with patch.object(housekeeping, "_tracked", side_effect=[set(), {path.relative_to(self.root).as_posix()}]), \
                self.assertRaisesRegex(RuntimeError, "became protected"):
            self.run_cleanup(apply=True)
        self.assertTrue(path.exists())
        self.assertFalse((self.root / "state/cleanup").exists())

    def test_unreadable_index_after_planning_blocks_every_deletion(self):
        path = self.old("tests/__pycache__/old.pyc")
        with patch.object(housekeeping, "_tracked", side_effect=[set(), RuntimeError("Cannot inspect the Git index")]), \
                self.assertRaisesRegex(RuntimeError, "Git index"):
            self.run_cleanup(apply=True)
        self.assertTrue(path.exists())
        self.assertFalse((self.root / "state/cleanup").exists())

    def test_keep_cache_skips_repeat_analysis_but_never_authorizes_deletion(self):
        path = self.metadata([dict(self.row, unique_note="Retain this research")])
        self.assertEqual(self.run_cleanup(apply=True)["deleted_files"], 0)
        with patch.object(housekeeping, "_source_records", side_effect=AssertionError("repeat source scan")):
            self.assertEqual(self.run_cleanup(apply=True)["deleted_files"], 0)
        self.assertTrue(path.exists())
        self.metadata()  # Changed bytes invalidate the keep decision.
        self.assertEqual(self.run_cleanup(apply=True)["deleted_files"], 1)

    def test_symlinked_journal_directory_blocks_all_removals(self):
        path = self.old("tests/__pycache__/old.pyc")
        (self.root / "elsewhere").mkdir()
        (self.root / "state/cleanup").symlink_to(self.root / "elsewhere", target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "Unsafe cleanup state"):
            self.run_cleanup(apply=True)
        self.assertTrue(path.exists())

    def test_symlinks_hardlinks_and_unknown_temporary_names_are_kept(self):
        outside = self.old("keep.txt")
        link = self.root / "media_scout/__pycache__/link.pyc"
        link.parent.mkdir(parents=True)
        link.symlink_to(outside)
        hardlink = link.parent / "hard.pyc"
        os.link(outside, hardlink)
        temp = self.old("state/.scout-important-backup")
        self.assertEqual(self.run_cleanup(apply=True)["deleted_files"], 0)
        self.assertTrue(outside.exists() and link.is_symlink() and hardlink.exists() and temp.exists())

    def test_hardlinked_archives_are_valid_provenance_but_are_never_removed(self):
        path = self.metadata()
        os.link(self.manifest, self.root / "manifest-backup.json")
        os.link(self.query, self.root / "query-backup.json")
        self.assertEqual(self.run_cleanup(apply=True)["deleted_files"], 1)
        self.assertFalse(path.exists())
        self.assertEqual(sha256(self.query), self.hashes[self.query.relative_to(self.root).as_posix()])

    def test_only_unused_recognized_cache_and_old_atomic_temps_are_removed(self):
        url = "https://api.github.com/repos/owner/art/readme"
        name = hashlib.sha256(url.encode()).hexdigest() + ".json"
        cached = self.old("state/http-cache/" + name, json.dumps(
            {"version": 1, "url": url, "etag": '"v1"', "sha256": "hash", "body": "data"}))
        atomic = self.old("state/.scout-abcdefgh")
        current = self.old("state/http-cache/" + "a" * 64 + ".json", "{}")
        self.assertEqual(self.run_cleanup(apply=True)["deleted_files"], 2)
        self.assertFalse(cached.exists() or atomic.exists())
        self.assertTrue(current.exists())

    def test_only_exact_commit_readme_cache_urls_are_eligible_for_cleanup(self):
        base = "https://api.github.com/repos/owner/art/readme?ref="
        paths = []
        for url in (base + "a" * 40, base + "main", base + "b" * 40 + "&other=value"):
            name = hashlib.sha256(url.encode()).hexdigest() + ".json"
            paths.append(self.old("state/http-cache/" + name, json.dumps(
                {"version": 1, "url": url, "etag": '"v1"', "sha256": "hash", "body": "data"})))
        self.assertEqual(self.run_cleanup(apply=True)["deleted_files"], 1)
        self.assertFalse(paths[0].exists())
        self.assertTrue(paths[1].exists() and paths[2].exists())

    def test_reused_cache_and_recently_completed_metadata_are_retained(self):
        url = "https://api.github.com/repos/owner/art/readme"
        name = hashlib.sha256(url.encode()).hexdigest() + ".json"
        cached = self.old("state/http-cache/" + name, json.dumps(
            {"version": 1, "url": url, "etag": '"v1"', "sha256": "hash", "body": "data"}))
        os.utime(cached, (self.stamp - housekeeping.DAY,) * 2)
        self.assertEqual(self.run_cleanup(apply=True)["deleted_files"], 0)
        self.assertTrue(cached.exists())
        # A complete new edition remains within the seven-day working window.
        path = self.metadata()
        result = housekeeping.cleanup("2026-10-21", self.root, apply=True, stamp=self.stamp)
        self.assertEqual(result["deleted_files"], 0)
        self.assertTrue(path.exists())

    def test_lock_and_invalid_manifest_refuse_cleanup(self):
        path = self.old("tests/__pycache__/old.pyc")
        with locked(self.root), self.assertRaisesRegex(RuntimeError, "active"):
            self.run_cleanup(apply=True)
        self.hashes["../outside"] = "0" * 64
        self.seal()
        with self.assertRaisesRegex(ValueError, "Unsafe path"):
            self.run_cleanup(apply=True)
        self.assertTrue(path.exists())

    def test_symlinked_report_directory_cannot_hide_a_manifest(self):
        path = self.old("tests/__pycache__/old.pyc")
        (self.root / "reports/alias").symlink_to(self.manifest.parent, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "Symlinked report"):
            self.run_cleanup(apply=True)
        self.assertTrue(path.exists())


if __name__ == "__main__":
    unittest.main()
