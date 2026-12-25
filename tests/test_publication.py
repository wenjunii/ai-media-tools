"""Publication integrity and GitHub-before-email checks using real local Git."""

import copy
from contextlib import redirect_stderr, redirect_stdout
from io import BytesIO, StringIO
import json
from pathlib import Path
import subprocess
import shutil
import tempfile
import unittest
from unittest.mock import patch

import test_workflow
from media_scout import cli, delivery, publication
from media_scout.storage import read_json, sha256, write_json, write_text


def report_fixture(test):
    fixture = test_workflow.WorkflowTests()
    fixture.setUp()
    test.addCleanup(fixture.doCleanups)
    fixture.config["recipient"] = None
    fixture.config["github_sync"] = {"repository": "example/scout", "branch": "main",
                                     "ci_workflow": "ci.yml", "required_before_email": True}
    write_json(fixture.root / "config/scout.json", fixture.config)
    write_json(fixture.root / "config/scout.local.json", {"recipient": "recipient@example.com"})
    return fixture


class PublicationExportTests(unittest.TestCase):
    def setUp(self):
        self.fixture = report_fixture(self)
        self.root, self.day = self.fixture.root, self.fixture.day

    def test_export_keeps_finished_files_exact_and_excludes_private_manifest(self):
        manifest = self.fixture.build()
        before = {name: sha256(self.root / name) for name in manifest["sha256"]}
        manifest_hash = sha256(self.root / "reports" / self.day / "manifest.json")
        result = publication.export_report(self.day, self.root)
        for name in publication.REPORT_FILES:
            self.assertEqual((self.root / "reports" / self.day / name).read_bytes(),
                             (self.root / "public/reports" / self.day / name).read_bytes())
        for name in result["files"]:
            self.assertNotIn("recipient@example.com", (self.root / name).read_text())
        self.assertFalse((self.root / "public/reports" / self.day / "manifest.json").exists())
        self.assertNotIn("../reports/", (self.root / "public/index.html").read_text())
        self.assertIn(f"reports/{self.day}/report.md", (self.root / "public/README.md").read_text())
        self.assertEqual(before, {name: sha256(self.root / name) for name in before})
        self.assertEqual(manifest_hash, sha256(self.root / "reports" / self.day / "manifest.json"))

    def test_existing_public_edition_is_never_overwritten(self):
        self.fixture.build()
        publication.export_report(self.day, self.root)
        target = self.root / "public/reports" / self.day / "report.md"
        write_text(target, "Unexpected edit")
        with self.assertRaisesRegex(ValueError, "preserve"):
            publication.export_report(self.day, self.root)
        self.assertEqual(target.read_text(), "Unexpected edit")

    def test_private_recipient_in_report_blocks_export_before_writing(self):
        self.fixture.editorial["summary"] = "Do not publish recipient@example.com"
        write_json(self.fixture.editorial_path, self.fixture.editorial)
        self.fixture.build()
        with self.assertRaisesRegex(ValueError, "private"):
            publication.export_report(self.day, self.root)
        self.assertFalse((self.root / "public").exists())

    def test_credential_blocks_build_and_legacy_export_without_echoing_it(self):
        token = "ghp_" + "a" * 40
        self.fixture.editorial["summary"] = token
        write_json(self.fixture.editorial_path, self.fixture.editorial)
        with self.assertRaisesRegex(ValueError, "credential") as raised:
            self.fixture.build()
        self.assertNotIn(token, str(raised.exception))
        self.assertFalse((self.root / "reports" / self.day / "manifest.json").exists())

        # Simulate a legacy fixture sealed before the editorial check existed.
        # Export must independently reject it with the same privacy guarantees.
        with patch("media_scout.report.redact_source_json", return_value=(self.fixture.editorial, 0)):
            self.fixture.build()
        with self.assertRaisesRegex(ValueError, "credential") as raised:
            publication.export_report(self.day, self.root)
        self.assertNotIn(token, str(raised.exception))
        self.assertFalse((self.root / "public").exists())

    def test_token_like_fragment_inside_a_repository_slug_can_export(self):
        url = "https://github.com/example/multi-task-defocus-deblurring-dual-pixel"
        self.fixture.editorial["summary"] = f"Read the source at {url}."
        write_json(self.fixture.editorial_path, self.fixture.editorial)
        self.fixture.build()

        publication.export_report(self.day, self.root)

        sealed = self.root / "reports" / self.day / "report.md"
        exported = self.root / "public/reports" / self.day / "report.md"
        self.assertIn(url, sealed.read_text())
        self.assertEqual(sealed.read_bytes(), exported.read_bytes())

    def test_key_at_a_token_boundary_still_blocks_public_content(self):
        token = "sk-" + "a" * 24
        for content in (f"Bearer {token}", f"https://example.com/?key={token}", f"key_{token}"):
            with self.subTest(prefix=content.split(token)[0]):
                with self.assertRaisesRegex(ValueError, "credential") as raised:
                    publication._check_public_content(content.encode(), self.root, self.fixture.config)
                self.assertNotIn(token, str(raised.exception))

    def test_symlinked_export_directory_is_rejected(self):
        self.fixture.build()
        target = self.root / "unrelated"
        target.mkdir()
        (self.root / "public").symlink_to(target, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "symlinks"):
            publication.export_report(self.day, self.root)
        self.assertEqual(list(target.iterdir()), [])


class PublicArchiveTests(unittest.TestCase):
    def setUp(self):
        self.fixture = report_fixture(self)
        self.root, self.day = self.fixture.root, self.fixture.day
        self.fixture.build()
        publication.export_report(self.day, self.root)
        self.folder = self.root / "public/reports" / self.day

    def test_public_weekly_schedule_is_portable_without_private_clock_preferences(self):
        config = read_json(self.root / "config/scout.json")
        config["weekly_quality_review"] = {"enabled": True, "starts_on": "2026-10-26"}
        write_json(self.root / "config/scout.json", config)
        publication.rebuild_library(self.root)
        before = {str(p): p.read_bytes() for p in (self.root / "public").rglob("*") if p.is_file()}
        write_json(self.root / "config/scout.local.json", {"recipient": "recipient@example.com",
                                                          "timezone": "Asia/Tokyo", "daily_time": "19:30"})
        publication.rebuild_library(self.root)
        self.assertEqual(before, {str(p): p.read_bytes() for p in (self.root / "public").rglob("*") if p.is_file()})
        (self.root / "config/scout.local.json").unlink()
        self.assertEqual(publication.verify_public_archive(self.root)["status"], "passed")
        schedule = read_json(self.root / "public/library.json")["weekly_review"]
        self.assertEqual(schedule["timezone"], "America/New_York")
        self.assertEqual(schedule["daily_run_time"], "08:00")

    def test_public_archive_verification_needs_no_private_artifacts_and_does_not_write(self):
        before = {str(path): sha256(path) for path in (self.root / "public").rglob("*") if path.is_file()}
        for name in ("reports", "research", "state", "site"):
            shutil.rmtree(self.root / name)
        (self.root / "config/scout.local.json").unlink()
        self.assertEqual(publication.verify_public_archive(self.root),
                         {"status": "passed", "editions": 1, "report_files_checked": 3, "library_tools": 1})
        self.assertEqual(before, {str(path): sha256(path) for path in (self.root / "public").rglob("*") if path.is_file()})

    def test_changed_published_content_fails_its_hash_check(self):
        write_text(self.folder / "report.html", "Incomplete report")
        with self.assertRaisesRegex(ValueError, "publication hash"):
            publication.verify_public_archive(self.root)

    def test_missing_public_file_fails_verification(self):
        (self.folder / "report.md").unlink()
        with self.assertRaisesRegex(ValueError, "missing required files"):
            publication.verify_public_archive(self.root)

    def test_invalid_metadata_does_not_authorize_an_archive(self):
        path = self.folder / "publication.json"
        original = read_json(path)
        changes = ({"report_date": "2026-09-30"}, {"recipient": "private@example.com"},
                   {"profile_count": True}, {"profile_count": -1}, {"profile_count": 50},
                   {"sealed_at": None}, {"sealed_at": "2026-10-01T08:00:00"},
                   {"sha256": {"report.md": "../outside"}})
        for change in changes:
            with self.subTest(field=next(iter(change))):
                write_json(path, dict(copy.deepcopy(original), **change))
                with self.assertRaises(ValueError):
                    publication.verify_public_archive(self.root)

    def test_report_json_cannot_change_its_date_by_updating_a_public_hash(self):
        path = self.folder / "report.json"
        report = read_json(path)
        report["report_date"] = "2026-09-30"
        write_json(path, report)
        metadata = read_json(self.folder / "publication.json")
        metadata["sha256"]["report.json"] = sha256(path)
        write_json(self.folder / "publication.json", metadata)
        with self.assertRaisesRegex(ValueError, "disagree"):
            publication.verify_public_archive(self.root)

    def test_index_cannot_link_to_an_unpublished_edition(self):
        path = self.root / "public/index.html"
        write_text(path, path.read_text() + '<a href="reports/1999-01-01/report.html">Missing edition</a>')
        with self.assertRaisesRegex(ValueError, "unpublished or invalid"):
            publication.verify_public_archive(self.root)

    def test_index_cannot_link_back_into_the_private_report_directory(self):
        path = self.root / "public/index.html"
        write_text(path, path.read_text().replace("reports/", "../reports/"))
        with self.assertRaisesRegex(ValueError, "unpublished or invalid"):
            publication.verify_public_archive(self.root)

    def test_readme_cannot_silently_drop_an_edition(self):
        write_text(self.root / "public/README.md", "Empty archive")
        with self.assertRaisesRegex(ValueError, "README"):
            publication.verify_public_archive(self.root)

    def test_library_data_cannot_drop_a_previously_published_tool(self):
        path = self.root / "public/library.json"
        data = read_json(path)
        data["tools"] = []
        write_json(path, data)
        with self.assertRaisesRegex(ValueError, "Published library differs"):
            publication.verify_public_archive(self.root)

    def test_a_missing_browser_asset_blocks_publication(self):
        (self.root / "public/assets/library.js").unlink()
        with self.assertRaisesRegex(ValueError, "Published library differs"):
            publication.verify_public_archive(self.root)

    def test_unexpected_pages_files_block_archive_verification_without_git(self):
        write_text(self.root / "public/.DS_Store", "Finder metadata")
        self.assertEqual(publication.verify_public_archive(self.root)["status"], "passed")
        for name in ("public/draft.txt", "public/assets/library.js.bak"):
            with self.subTest(name=name):
                write_text(self.root / name, "Draft")
                with self.assertRaisesRegex(ValueError, "Unexpected file"):
                    publication.verify_public_archive(self.root)
                (self.root / name).unlink()

    def test_library_can_be_rebuilt_in_a_clone_without_private_research(self):
        before = {name: sha256(self.folder / name) for name in publication.REPORT_FILES}
        for name in ("reports", "research", "state", "site"):
            shutil.rmtree(self.root / name)
        (self.root / "config/scout.local.json").unlink()
        result = publication.rebuild_library(self.root)
        self.assertEqual(result["tools"], 1)
        self.assertTrue((self.root / "site/assets/library.js").is_file())
        self.assertEqual(before, {name: sha256(self.folder / name) for name in publication.REPORT_FILES})
        publication.verify_public_archive(self.root)


class PublicationCheckpointTests(unittest.TestCase):
    def setUp(self):
        self.fixture = report_fixture(self)
        self.root, self.day = self.fixture.root, self.fixture.day
        self.manifest = self.fixture.build()
        publication.export_report(self.day, self.root)
        write_text(self.root / ".gitignore", "/state/\n/research/\n/reports/\n/site/\n/editorial.json\n"
                   "config/*.local.json\n/public/library.json\n")
        self.git("init", "-b", "main")
        self.git("config", "user.name", "Test Publisher")
        self.git("config", "user.email", "publisher@users.noreply.github.com")
        self.git("add", ".gitignore", "config/scout.json", "public")
        self.git("commit", "-m", "Publish fixture")
        self.remote_temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.remote_temp.cleanup)
        self.bare = Path(self.remote_temp.name) / "remote.git"
        subprocess.run(["git", "init", "--bare", str(self.bare)], capture_output=True, check=True)
        self.git("remote", "add", "origin", str(self.bare))
        self.git("push", "-u", "origin", "main")
        self.remote_url = "https://github.com/example/scout.git"
        self.ci_status, self.ci_conclusion = "completed", "success"
        self.list_attempt = self.view_attempt = 1
        self.pages_conclusion = "success"
        self.include_older_success = False
        self.commit_index_delayed = False
        self.push_visible = True
        actual_run = publication._run

        def local_git_and_ci(args, root, **kwargs):
            if args[:4] == ["git", "remote", "get-url", "origin"]:
                return self.remote_url.encode()
            if args[:3] == ["gh", "run", "list"]:
                self.assertIn("attempt", args[args.index("--json") + 1].split(","))
                if "--commit" in args and self.commit_index_delayed:
                    return b"[]"
                head = self.git("rev-parse", "HEAD").decode().strip()
                push = {"headSha": head, "headBranch": "main", "event": "push",
                        "databaseId": 10, "number": 10, "attempt": self.list_attempt, "status": self.ci_status,
                        "conclusion": self.ci_conclusion, "url": "https://github.com/example/scout/actions/runs/10"}
                result = [push] if self.push_visible else []
                if self.include_older_success:
                    old = dict(push, databaseId=9, number=9, status="completed", conclusion="success")
                    result.insert(0, old)
                if "--commit" not in args:
                    self.assertTrue(self.commit_index_delayed)
                    result[:0] = [
                        dict(push, databaseId=14, number=14, headSha="0" * 40),
                        dict(push, databaseId=13, number=13, headBranch="other"),
                        dict(push, databaseId=12, number=12, event="pull_request"),
                        dict(push, databaseId=11, number=11, event="workflow_dispatch"),
                    ]
                return json.dumps(result).encode()
            if args[:3] == ["gh", "run", "view"]:
                self.assertEqual(args[3], "10")
                self.assertIn("attempt", args[args.index("--json") + 1].split(","))
                return json.dumps({"headSha": self.git("rev-parse", "HEAD").decode().strip(),
                    "headBranch": "main", "event": "push", "databaseId": 10, "attempt": self.view_attempt,
                    "status": self.ci_status, "conclusion": self.ci_conclusion,
                    "jobs": [{"name": "deploy-pages", "status": "completed",
                              "conclusion": self.pages_conclusion}]}).encode()
            return actual_run(args, root, **kwargs)

        runner_patch = patch("media_scout.publication._run", side_effect=local_git_and_ci)
        self.addCleanup(runner_patch.stop)
        runner_patch.start()
        self.page_overrides = {}

        def live_pages(request, *, timeout):
            prefix = "https://example.github.io/scout/"
            self.assertTrue(request.full_url.startswith(prefix))
            name = request.full_url.removeprefix(prefix)
            content = self.page_overrides.get(name)
            if content is None:
                content = (self.root / "public" / name).read_bytes()
            response = BytesIO(content)
            response.status = 200
            response.geturl = lambda: request.full_url
            return response

        pages_patch = patch("media_scout.publication.urlopen", side_effect=live_pages)
        self.addCleanup(pages_patch.stop)
        self.pages_requests = pages_patch.start()

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.root, capture_output=True, check=True).stdout

    def assert_unreserved(self):
        self.assertFalse((self.root / "state/deliveries" / (self.day + ".json")).exists())
        self.assertFalse((self.root / "state/outbox" / (self.day + ".json")).exists())

    def test_fresh_clone_restores_checked_download_without_tracking_it(self):
        download = self.root / publication.DOWNLOAD
        expected = download.read_bytes()
        self.assertNotIn(publication.DOWNLOAD.encode(), self.git("ls-files").splitlines())
        download.unlink()
        publication.verify_public_archive(self.root)
        publication.audit_publication(self.root)
        self.assertFalse(download.exists())
        publication.verify_public_archive(self.root, write_download=True)
        self.assertEqual(download.read_bytes(), expected)
        self.assertEqual(self.git("status", "--porcelain"), b"")
        self.git("add", "-f", publication.DOWNLOAD)
        with self.assertRaisesRegex(ValueError, "unexpected"):
            publication.audit_publication(self.root)

    def test_invalid_digest_or_divergent_copy_blocks_download_and_sync(self):
        download = self.root / publication.DOWNLOAD
        download.write_bytes(b'{}')
        with self.assertRaisesRegex(ValueError, "Published library differs"):
            publication.verify_public_archive(self.root, write_download=True)
        self.assertEqual(download.read_bytes(), b'{}')
        download.unlink()
        write_text(self.root / "public/library.sha256", "unverified")
        with self.assertRaisesRegex(ValueError, "Published library differs"):
            publication.verify_public_archive(self.root, write_download=True)
        self.assertFalse(download.exists())
        self.assert_unreserved()

    def test_missing_sync_checkpoint_blocks_email_before_reservation(self):
        with self.assertRaisesRegex(ValueError, "sync checkpoint"):
            delivery.prepare(self.day, self.root)
        self.assert_unreserved()

    def test_verified_remote_and_ci_allow_exactly_one_email_reservation(self):
        receipt = publication.record_sync(self.day, self.root)
        self.assertEqual(receipt["pages_url"], "https://example.github.io/scout/")
        self.assertTrue(receipt["pages_verified_at"])
        self.assertEqual({c.args[0].full_url.removeprefix(receipt["pages_url"])
                          for c in self.pages_requests.call_args_list}, {
            "index.html", "library.json", "library.sha256", "assets/library.css", "assets/library.js",
            *(f"reports/{self.day}/{name}" for name in publication.REPORT_FILES + ("publication.json",)),
        })
        self.pages_requests.reset_mock()
        self.assertEqual(receipt, publication.verify_sync(self.day, self.root))
        self.assertEqual(delivery.prepare(self.day, self.root)["status"], "reserved")
        self.pages_requests.assert_not_called()
        delivery_receipt = read_json(self.root / "state/deliveries" / (self.day + ".json"))
        self.assertEqual(delivery_receipt["github_commit"], receipt["commit"])
        self.assertEqual(delivery_receipt["github_report_url"], receipt["report_url"])
        with self.assertRaisesRegex(RuntimeError, "Reconcile"):
            delivery.prepare(self.day, self.root)

    def test_delayed_commit_index_uses_the_exact_recent_push_run(self):
        self.commit_index_delayed = True
        receipt = publication.record_sync(self.day, self.root)
        self.assertEqual(receipt["ci_run_id"], 10)
        self.assertTrue(receipt["pages_verified_at"])
        self.assertEqual(publication.verify_sync(self.day, self.root), receipt)
        self.commit_index_delayed = False
        self.assertEqual(publication.verify_sync(self.day, self.root), receipt)

    def test_new_attempt_needs_fresh_live_proof_and_preserves_previous_receipt(self):
        receipt = publication.record_sync(self.day, self.root)
        self.assertEqual(receipt["ci_run_attempt"], 1)
        path = self.root / "state/publications" / (self.day + ".json")
        original = path.read_bytes()
        self.list_attempt = self.view_attempt = 2
        self.pages_requests.reset_mock()
        with self.assertRaisesRegex(ValueError, "record-sync"):
            delivery.prepare(self.day, self.root)
        self.assert_unreserved()
        self.pages_requests.assert_not_called()
        self.assertEqual(path.read_bytes(), original)
        refreshed = publication.record_sync(self.day, self.root)
        self.assertEqual(refreshed["ci_run_id"], receipt["ci_run_id"])
        self.assertEqual(refreshed["ci_run_attempt"], 2)
        self.assertTrue(self.pages_requests.called)
        history = list((self.root / "state/publication_history" / self.day).glob("*.json"))
        self.assertEqual([p.read_bytes() for p in history], [original])
        self.assertEqual(publication.verify_sync(self.day, self.root), refreshed)

    def test_rerun_during_live_checks_cannot_replace_a_checkpoint(self):
        publication.record_sync(self.day, self.root)
        path = self.root / "state/publications" / (self.day + ".json")
        original = path.read_bytes()

        def rerun(phase, completed, total):
            if phase == "Live Pages files" and completed == total:
                self.list_attempt = self.view_attempt = 2

        with self.assertRaisesRegex(RuntimeError, "deployment changed"):
            publication.record_sync(self.day, self.root, on_progress=rerun)
        self.assertEqual(path.read_bytes(), original)
        self.assert_unreserved()

    def test_invalid_attempt_or_conflicting_actions_views_block_sync(self):
        head = self.git("rev-parse", "HEAD").decode().strip()
        for listed, viewed in [(1, 2), (None, None), (0, 0), (True, 1), (1, True), ("1", "1")]:
            self.list_attempt, self.view_attempt = listed, viewed
            with self.subTest(listed=listed, viewed=viewed), self.assertRaisesRegex(RuntimeError, "attempt"):
                publication._verified_push_run("example/scout", "main", "ci.yml", head, self.root)
        self.pages_requests.assert_not_called()

    def test_legacy_or_invalid_saved_attempt_cannot_authorize_delivery(self):
        path = self.root / "state/publications" / (self.day + ".json")
        receipt = publication.record_sync(self.day, self.root)
        del receipt["ci_run_attempt"]
        for fields in ({}, {"ci_run_attempt": True}):
            write_json(path, dict(receipt, **fields))
            with self.subTest(fields=fields), self.assertRaisesRegex(ValueError, "record-sync"):
                delivery.prepare(self.day, self.root)
            self.assert_unreserved()

    def test_changed_seal_during_verification_blocks_checkpoint(self):
        path = self.root / "reports" / self.day / "manifest.json"

        def change_seal(phase, completed, total):
            if phase == "Live Pages files" and completed == total:
                write_json(path, dict(read_json(path), profile_count=99))

        with self.assertRaisesRegex(ValueError, "seal changed"):
            publication.record_sync(self.day, self.root, on_progress=change_seal)
        self.assertFalse((self.root / "state/publications" / (self.day + ".json")).exists())

    def test_cli_progress_is_optional_count_only_and_preserves_json(self):
        def invoke(*args):
            output, errors = StringIO(), StringIO()
            with patch.object(cli, "ROOT", self.root), patch("sys.argv", ["media-scout", *args]), \
                    redirect_stdout(output), redirect_stderr(errors):
                self.assertEqual(cli.main(), 0, errors.getvalue())
            for line in errors.getvalue().splitlines():
                self.assertRegex(line, r"^[A-Za-z ]+ [0-9]+/[0-9]+$")
            return json.loads(output.getvalue()), errors.getvalue()

        quiet, stderr = invoke("verify", "--date", self.day)
        self.assertEqual(stderr, "")
        verified, progress = invoke("verify", "--date", self.day, "--progress")
        self.assertEqual(verified, quiet)
        total = len(verified["sha256"])
        self.assertIn(f"Sealed files {total}/{total}", progress)
        audit, progress = invoke("audit-publication", "--progress")
        self.assertIn(f"Tracked files 0/{audit['tracked_files_checked']}", progress)
        receipt, progress = invoke("record-sync", "--date", self.day, "--progress")
        self.assertIn("Public archive 1/1", progress)
        self.assertIn("Live Pages files 9/9", progress)
        self.assertEqual(progress.count(f"Sealed files {total}/{total}"), 2)
        self.pages_requests.reset_mock()
        checked, progress = invoke("verify-sync", "--date", self.day, "--progress")
        self.assertEqual(checked, receipt)
        self.assertNotIn("Live Pages files", progress)
        self.pages_requests.assert_not_called()
        self.assert_unreserved()

    def test_recent_runs_without_the_exact_push_cannot_authorize_a_checkpoint(self):
        self.commit_index_delayed = True
        self.push_visible = False
        with self.assertRaisesRegex(RuntimeError, "no visible CI push run"):
            publication.record_sync(self.day, self.root)
        self.assertFalse((self.root / "state/publications" / (self.day + ".json")).exists())
        self.pages_requests.assert_not_called()
        self.assert_unreserved()

    def test_failed_latest_ci_cannot_use_an_older_success(self):
        publication.record_sync(self.day, self.root)
        self.ci_conclusion, self.include_older_success = "failure", True
        for delayed in (False, True):
            self.commit_index_delayed = delayed
            with self.subTest(commit_index_delayed=delayed), self.assertRaisesRegex(RuntimeError, "CI run 10"):
                delivery.prepare(self.day, self.root)
            self.assert_unreserved()

    def test_pending_ci_blocks_a_sync_checkpoint(self):
        self.ci_status, self.ci_conclusion = "in_progress", ""
        with self.assertRaisesRegex(RuntimeError, "CI"):
            publication.record_sync(self.day, self.root)
        self.assertFalse((self.root / "state/publications" / (self.day + ".json")).exists())

    def test_stale_live_pages_blocks_checkpoint_even_with_successful_ci(self):
        path = self.root / "state/publications" / (self.day + ".json")
        data = (self.root / "public/library.json").read_bytes()
        # Stale content may have the correct size and a successful HTTP status.
        self.page_overrides["library.json"] = b"?" + data[1:]
        with self.assertRaisesRegex(RuntimeError, "Live GitHub Pages differs.*library.json"):
            publication.record_sync(self.day, self.root)
        self.assertFalse(path.exists())
        self.assert_unreserved()

    def test_legacy_checkpoint_requires_live_verification_before_reserving_email(self):
        path = self.root / "state/publications" / (self.day + ".json")
        receipt = publication.record_sync(self.day, self.root)
        del receipt["pages_verified_at"]
        write_json(path, receipt)
        with self.assertRaisesRegex(ValueError, "lacks current live Pages verification"):
            delivery.prepare(self.day, self.root)
        self.assert_unreserved()

    def test_successful_workflow_with_skipped_or_failed_pages_cannot_authorize_email(self):
        publication.record_sync(self.day, self.root)
        for conclusion in ("skipped", "failure", "cancelled"):
            self.pages_conclusion = conclusion
            with self.subTest(conclusion=conclusion), self.assertRaisesRegex(RuntimeError, "Pages"):
                delivery.prepare(self.day, self.root)
            self.assert_unreserved()

    def test_wrong_repository_does_not_authorize_delivery(self):
        publication.record_sync(self.day, self.root)
        self.remote_url = "https://github.com/other/scout.git"
        with self.assertRaisesRegex(ValueError, "origin"):
            delivery.prepare(self.day, self.root)
        self.assert_unreserved()

    def test_changed_commit_needs_a_fresh_checkpoint(self):
        original = publication.record_sync(self.day, self.root)
        original_bytes = (self.root / "state/publications" / (self.day + ".json")).read_bytes()
        write_text(self.root / "README.md", "A reviewed project improvement\n")
        self.git("add", "README.md")
        self.git("commit", "-m", "Improve project")
        self.git("push", "origin", "main")
        with self.assertRaisesRegex(ValueError, "stale"):
            delivery.prepare(self.day, self.root)
        self.assert_unreserved()
        refreshed = publication.record_sync(self.day, self.root)
        self.assertNotEqual(original["commit"], refreshed["commit"])
        history = list((self.root / "state/publication_history" / self.day).glob("*.json"))
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0].read_bytes(), original_bytes)
        self.assertEqual(delivery.prepare(self.day, self.root)["status"], "reserved")

    def test_sync_checkpoint_covers_same_day_update_files(self):
        from media_scout.report import build
        from media_scout.updates import export_update, prepare_update
        original = publication.record_sync(self.day, self.root)
        workspace = prepare_update(self.day, 2, self.root)
        write_json(workspace / "research" / self.day / "discovery.json", self.fixture.discovery)
        write_text(workspace / self.fixture.candidate["readme_path"], "Updated source example")
        editorial = copy.deepcopy(self.fixture.editorial)
        editorial["tools"][0]["requirements"]["hardware"] = "Updated documented requirement"
        path = workspace / "research" / self.day / "editorial.json"
        write_json(path, editorial)
        build(path, workspace)
        export_update(self.day, 2, self.root)
        self.git("add", "public")
        self.git("commit", "-m", "Publish requested update")
        self.git("push", "origin", "main")
        refreshed = publication.record_sync(self.day, self.root)
        prefix = f"public/reports/{self.day}/updates/r2/"
        self.assertEqual({name for name in refreshed["public_files_sha256"] if name.startswith(prefix)},
                         {prefix + name for name in publication.REPORT_FILES + ("publication.json",)})
        self.assertNotEqual(original["commit"], refreshed["commit"])
        self.assertEqual(publication.verify_sync(self.day, self.root), refreshed)
        self.assert_unreserved()

    def test_uncommitted_project_change_blocks_email(self):
        publication.record_sync(self.day, self.root)
        write_text(self.root / "README.md", "Not synchronized\n")
        with self.assertRaisesRegex(ValueError, "not fully committed"):
            delivery.prepare(self.day, self.root)
        self.assert_unreserved()

    def test_committed_report_tampering_is_detected_despite_matching_git_refs(self):
        target = self.root / "public/reports" / self.day / "report.md"
        write_text(target, "Incomplete edition\n")
        self.git("add", "public")
        self.git("commit", "-m", "Unexpected publication change")
        self.git("push", "origin", "main")
        with self.assertRaisesRegex(ValueError, "publication hash"):
            publication.record_sync(self.day, self.root)

    def test_a_staged_private_settings_file_is_blocked_before_push(self):
        self.git("add", "-f", "config/scout.local.json")
        with self.assertRaisesRegex(ValueError, "Private operational"):
            publication.audit_publication(self.root)

    def test_staged_browser_page_must_match_the_verified_library(self):
        index = self.root / "public/index.html"
        original = index.read_bytes()
        index.write_bytes(original + b"<!-- staged modification -->")
        self.git("add", "public/index.html")
        index.write_bytes(original)
        self.assertEqual(publication.verify_public_archive(self.root)["status"], "passed")
        with self.assertRaisesRegex(ValueError, "Stage the verified searchable index"):
            publication.audit_publication(self.root)

    def test_staged_old_browser_script_cannot_ship_with_a_new_page(self):
        script = self.root / "public/assets/library.js"
        original = script.read_bytes()
        write_text(script, "const data = JSON.parse(document.getElementById('library-data').textContent);")
        self.git("add", "public/assets/library.js")
        script.write_bytes(original)
        self.assertEqual(publication.verify_public_archive(self.root)["status"], "passed")
        with self.assertRaisesRegex(ValueError, "browser assets.*0 missing, 0 unexpected, 1 different"):
            publication.audit_publication(self.root)

    def test_missing_or_extra_staged_public_files_are_rejected(self):
        self.git("rm", "--cached", "public/.nojekyll")
        with self.assertRaisesRegex(ValueError, "1 missing, 0 unexpected, 0 different"):
            publication.audit_publication(self.root)
        self.git("add", "public/.nojekyll")
        extra = self.root / "public/draft.txt"
        write_text(extra, "Unpublished draft")
        self.git("add", "public/draft.txt")
        extra.unlink()
        with self.assertRaisesRegex(ValueError, "0 missing, 1 unexpected, 0 different") as raised:
            publication.audit_publication(self.root)
        self.assertNotIn(extra.name, str(raised.exception))

    def test_intent_to_add_cannot_stand_in_for_the_empty_pages_marker(self):
        self.git("rm", "--cached", "public/.nojekyll")
        self.git("add", "--intent-to-add", "public/.nojekyll")
        with self.assertRaisesRegex(ValueError, "intent-to-add"):
            publication.audit_publication(self.root)

    def test_new_edition_must_include_the_verified_report_and_manifest(self):
        self.git("rm", "-r", "--cached", "public/reports")
        self.git("commit", "-m", "Start without dated reports")
        self.git("add", "public/reports")
        result = publication.audit_publication(self.root)
        self.assertEqual(result["public_editions_checked"], 1)
        self.assertEqual(result["public_files_checked"], len(self.git("ls-files", "-z", "public").split(b"\0")) - 1)
        for filename in ("report.md", "publication.json"):
            with self.subTest(filename=filename):
                path = self.root / "public/reports" / self.day / filename
                original = path.read_bytes()
                path.write_bytes(original + b" ")
                self.git("add", str(path))
                path.write_bytes(original)
                with self.assertRaisesRegex(ValueError, "complete public archive"):
                    publication.audit_publication(self.root)
                self.git("add", str(path))

    def test_size_warnings_and_limit_use_the_index_with_inclusive_boundaries(self):
        path = self.root / "guide.md"
        with patch.object(publication, "GITHUB_WARNING_BYTES", 100_000), \
                patch.object(publication, "GITHUB_LIMIT_BYTES", 200_000):
            for size in (100_000, 100_001, 200_000):
                with self.subTest(size=size):
                    path.write_bytes(b"x" * size)
                    self.git("add", "guide.md")
                    write_text(path, "small working copy")
                    result = publication.audit_publication(self.root)
                    expected = [] if size == 100_000 else [
                        {"path": "guide.md", "size_bytes": size, "bytes_until_limit": 200_000 - size}]
                    self.assertEqual(result["large_files"], expected)
            path.write_bytes(b"x" * 200_001)
            self.git("add", "guide.md")
            write_text(path, "small working copy")
            with self.assertRaisesRegex(ValueError, "GitHub's 100 MiB file limit"):
                publication.audit_publication(self.root)

    def test_batch_reads_handle_unusual_names_and_preserve_exact_file_boundaries(self):
        names = ["notes\tpart\n2.txt", "空 白.txt", "empty.txt"]
        values = [b"line one\nline two", "music 🎵\n".encode(), b""]
        for name, value in zip(names, values):
            (self.root / name).write_bytes(value)
        self.git("add", "--", *names)
        root = self.root.resolve()
        entries = publication._index_entries(root)
        with patch.object(publication, "GIT_BATCH_BYTES", 12):
            blobs = dict(publication._staged_blobs(root, {name: entries[name] for name in names}))
        self.assertEqual({name: blobs[name] for name in names}, dict(zip(names, values)))

    def test_incomplete_git_batch_fails_closed(self):
        run = publication._run

        def truncate(args, root, **kwargs):
            result = run(args, root, **kwargs)
            return result[:-1] if args[-1] == "--batch" else result

        with patch.object(publication, "_run", side_effect=truncate):
            with self.assertRaisesRegex(ValueError, "incomplete staged blob"):
                publication.audit_publication(self.root)

    def test_changed_index_during_audit_requires_a_fresh_scan(self):
        original = publication._verified_archive

        def change_index(root):
            result = original(root)
            write_text(self.root / "README.md", "Added during verification")
            self.git("add", "README.md")
            return result

        with patch.object(publication, "_verified_archive", side_effect=change_index):
            with self.assertRaisesRegex(ValueError, "index changed"):
                publication.audit_publication(self.root)

    def test_staged_link_is_rejected_even_when_the_checkout_has_a_regular_file(self):
        oid = self.git("rev-parse", "HEAD:public/assets/library.js").decode().strip()
        self.git("update-index", "--cacheinfo", "120000", oid, "public/assets/library.js")
        with self.assertRaisesRegex(ValueError, "regular files"):
            publication.audit_publication(self.root)

    def test_staging_a_resealed_old_edition_is_blocked_before_push(self):
        path = self.root / "public/reports" / self.day / "report.md"
        write_text(path, "Changed historical content")
        metadata_path = path.parent / "publication.json"
        metadata = read_json(metadata_path)
        metadata["sha256"]["report.md"] = sha256(path)
        write_json(metadata_path, metadata)
        self.git("add", "public")
        with self.assertRaisesRegex(ValueError, "immutable"):
            publication.audit_publication(self.root)

    def test_a_staged_source_leak_is_blocked_without_echoing_the_value(self):
        secret = "github_pat_" + "a" * 50
        write_text(self.root / "README.md", secret)
        self.git("add", "README.md")
        with self.assertRaisesRegex(ValueError, "credential") as raised:
            publication.audit_publication(self.root)
        self.assertNotIn(secret, str(raised.exception))

    def test_size_diagnostics_never_echo_a_private_filename(self):
        name = "recipient@example.com.txt"
        write_text(self.root / name, "Example")
        self.git("add", name)
        with patch.object(publication, "GITHUB_LIMIT_BYTES", 1):
            with self.assertRaisesRegex(ValueError, "private") as raised:
                publication.audit_publication(self.root)
        self.assertNotIn(name, str(raised.exception))

    def test_local_git_replacements_cannot_hide_staged_content(self):
        write_text(self.root / "README.md", "recipient@example.com")
        self.git("add", "README.md")
        private = self.git("rev-parse", ":README.md").decode().strip()
        clean = self.git("rev-parse", "HEAD:public/README.md").decode().strip()
        self.git("replace", private, clean)
        with self.assertRaisesRegex(ValueError, "private"):
            publication.audit_publication(self.root)

    def test_already_sent_receipt_survives_new_sync_requirements(self):
        original = {"status": "sent", "message_id": "existing-message"}
        path = self.root / "state/deliveries" / (self.day + ".json")
        write_json(path, original)
        self.assertEqual(delivery.prepare(self.day, self.root),
                         {"status": "already-sent", "message_id": "existing-message"})
        self.assertEqual(read_json(path), original)


if __name__ == "__main__":
    unittest.main()
