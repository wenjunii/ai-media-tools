"""Supplemental search fixtures use public API shapes and no network."""

from pathlib import Path
import tempfile
import unittest
from urllib.parse import parse_qs, urlparse

from media_scout.client import SourceError
from media_scout.coverage import review_backlog, verify_search
from media_scout.discovery import collect
from media_scout.search_retry import retry_search
from media_scout.storage import read_json, write_json


def repository(name):
    return {"full_name": "example/" + name, "html_url": "https://github.com/example/" + name,
            "license": {"spdx_id": "MIT"}}


class FixtureSources:
    def __init__(self, *, primary=False, interrupt_model=False):
        self.primary = primary
        self.interrupt_model = interrupt_model
        self.calls = []

    def close(self):
        pass

    def get(self, url, **kwargs):
        self.calls.append(url)
        parsed = urlparse(url)
        params = parse_qs(parsed.query)
        if parsed.path == "/search/repositories":
            query, page = params["q"][0], int(params["page"][0])
            if "created:" in query:
                if self.primary:
                    raise SourceError("Could not read the repository query")
                return {"total_count": 1, "items": [repository("new-tool")]}
            if "pushed:" in query:
                if self.primary and page == 2:
                    raise SourceError("Could not read the second page")
                names = ["art", "mask"] if page == 1 else ["ink", "sculpt"]
                return {"total_count": 5, "items": [repository(name) for name in names]}
            names = ["art", "canvas"] if page == 1 else ["grade", "type"]
            return {"total_count": 7, "items": [repository(name) for name in names]}
        if parsed.hostname == "huggingface.co":
            if params["pipeline_tag"] == ["text-to-image"]:
                if self.primary:
                    raise SourceError("Could not read the model task")
                if self.interrupt_model:
                    raise KeyboardInterrupt
            return [{"id": "example/model", "lastModified": "2026-10-01T00:00:00Z"}]
        if parsed.path.endswith("/readme"):
            return {"download_url": "https://raw.githubusercontent.com/example/art/main/README.md",
                    "html_url": "https://github.com/example/art/blob/main/README.md", "sha": "readme"}
        if parsed.hostname == "raw.githubusercontent.com":
            return "Official documentation for AI art tools."
        return []


class SearchRetryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.day = "2026-10-02"
        self.folder = self.root / "research" / self.day
        self.archive = self.folder / "evidence/search-retry"
        write_json(self.root / "config/scout.json", {
            "timezone": "America/New_York", "lookback_days": 30, "items_per_query": 2,
            "pages_per_query": 2, "model_items_per_pipeline": 4,
            "categories": [{"id": "images", "name": "Images", "queries": ["AI art"], "seeds": []}],
            "huggingface_pipelines": ["text-to-image", "image-to-image"],
        })
        collect(self.day, self.root, FixtureSources(primary=True))

    def primary_files(self):
        return {file.name: file.read_bytes()
                for file in [self.folder / "discovery.json", *(self.folder / "queries").glob("*.json")]}

    def test_recovers_only_incomplete_tasks_and_retains_primary_coverage(self):
        original = self.primary_files()
        coverage = verify_search(self.day, self.root)
        source = FixtureSources()
        result = retry_search(self.day, self.root, source)
        self.assertEqual(result["providers"], {
            "github": {"attempted": 2, "successful": 2, "partial": 0, "failed": 0, "bounded": 1},
            "huggingface": {"attempted": 1, "successful": 1, "partial": 0, "failed": 0, "bounded": 0},
        })
        self.assertEqual(result["repository_candidates"], 5)
        self.assertEqual(result["model_cards"], 1)
        self.assertEqual(len(source.calls), 4)
        self.assertEqual(self.primary_files(), original)
        self.assertEqual(verify_search(self.day, self.root), coverage)
        model_url = next(url for url in source.calls if "huggingface.co" in url)
        self.assertEqual(parse_qs(urlparse(model_url).query)["limit"], ["4"])
        self.assertEqual(read_json(self.root / result["receipt"]), result)

        # Replay the primary observation through the normal entry point.
        collect(self.day, self.root, source)
        self.assertEqual(len(source.calls), 4)
        candidates = read_json(self.root / "state/discovery_catalog.json")
        self.assertIn("readme_path", candidates["github:example/art"]["candidate"])
        self.assertTrue(any(source.startswith("Search retry:") for source in
                            candidates["github:example/art"]["candidate"]["discovered_by"]))
        self.assertIn("github:example/new-tool", [row["id"] for row in review_backlog(self.root)["items"]])
        replay = FixtureSources()
        self.assertEqual(retry_search(self.day, self.root, replay), result)
        self.assertFalse(replay.calls)

    def test_legacy_model_retry_reuses_full_response_request(self):
        observation = self.folder / "discovery.json"
        discovery = read_json(observation)
        primary = next(row for row in discovery["coverage"] if row["provider"] == "huggingface"
                       and row["status"] == "failed")
        legacy_url = ("https://huggingface.co/api/models?pipeline_tag=text-to-image"
                      "&sort=lastModified&direction=-1&limit=4&full=true&cardData=true")
        primary["url"] = legacy_url
        write_json(observation, discovery)

        source = FixtureSources()
        result = retry_search(self.day, self.root, source)
        self.assertIn(legacy_url, source.calls)
        self.assertEqual(result["providers"]["huggingface"]["successful"], 1)
        receipt = read_json(self.archive / "huggingface-0000/result.json")
        self.assertEqual(receipt["observation"]["url"], legacy_url)
        self.assertEqual(read_json(observation), discovery)

    def test_resume_reuses_completed_queries_and_preserves_interrupted_attempt(self):
        source = FixtureSources(interrupt_model=True)
        with self.assertRaises(KeyboardInterrupt):
            retry_search(self.day, self.root, source)
        old_receipts = {path: path.read_bytes() for path in self.archive.glob("github-*/result.json")}
        self.assertEqual(len(old_receipts), 2)
        model_directory = self.archive / "huggingface-0000"
        interrupted = next(model_directory.glob("attempt-*"))
        resumed = FixtureSources()
        result = retry_search(self.day, self.root, resumed)
        self.assertEqual(result["providers"]["github"]["attempted"], 2)
        self.assertEqual(len(resumed.calls), 1)
        self.assertIn("huggingface.co", resumed.calls[0])
        self.assertTrue(interrupted.is_dir())
        self.assertEqual(len(list(model_directory.glob("attempt-*"))), 2)
        self.assertEqual({path: path.read_bytes() for path in old_receipts}, old_receipts)

    def test_changed_snapshot_blocks_reuse(self):
        retry_search(self.day, self.root, FixtureSources())
        page = next(self.archive.glob("github-*/attempt-*/queries/*.json"))
        page.write_text("{}")
        source = FixtureSources()
        with self.assertRaisesRegex(ValueError, "retry response has changed"):
            retry_search(self.day, self.root, source)
        self.assertFalse(source.calls)

    def test_bound_changes_block_retry_before_network_requests(self):
        config = self.folder / "queries/config-snapshot.json"
        original = read_json(config)
        write_json(config, dict(original, items_per_query=3))
        source = FixtureSources()
        with self.assertRaisesRegex(ValueError, "limits differ"):
            retry_search(self.day, self.root, source)
        self.assertFalse(source.calls)
        self.assertFalse(self.archive.exists())

    def test_seal_or_delivery_blocks_retry_before_any_source_requests(self):
        for path in (self.root / "reports" / self.day / "manifest.json",
                     self.root / "state/deliveries" / (self.day + ".json")):
            write_json(path, {})
            source = FixtureSources()
            with self.assertRaisesRegex(ValueError, "unsealed"):
                retry_search(self.day, self.root, source)
            self.assertFalse(source.calls)
            self.assertFalse(self.archive.exists())
            path.unlink()
