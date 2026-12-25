"""Broad discovery tests use fake public APIs, without credentials or mail sends."""

import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock
from urllib.parse import parse_qs, urlparse

from media_scout.client import SourceError
from media_scout.discovery import add_repository, collect, fingerprint, model_search, repository_search, review_license
from media_scout.external import add_project
from media_scout.planning import search_plan
from media_scout.report import build
from media_scout.storage import read_json, write_json, write_text


class FakeSearch:
    def __init__(self, pages):
        self.pages, self.calls = pages, []

    def get(self, url):
        self.calls.append(url)
        value = self.pages[int(parse_qs(urlparse(url).query)["page"][0]) - 1]
        if isinstance(value, Exception):
            raise value
        return value


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.spec = {"category": "frontier", "terms": "creative AI", "window": "created",
                     "sort": "updated", "pages": 2}

    def test_pagination_reaches_low_star_projects_on_later_pages(self):
        api = FakeSearch([
            {"total_count": 3, "items": [{"full_name": "a/one", "stargazers_count": 1},
                                        {"full_name": "b/two", "stargazers_count": 0}]},
            {"total_count": 3, "items": [{"full_name": "c/three", "stargazers_count": 0}]}])
        coverage, repos = repository_search(api, self.spec, "2026-09-01", self.root, 0, 2)
        self.assertEqual(len(repos), 3)
        self.assertEqual(coverage["pages_collected"], 2)
        self.assertFalse(coverage["truncated"])
        self.assertNotIn("stars:>", coverage["query"])
        self.assertIn("is:public", coverage["query"])
        self.assertEqual(len(list((self.root / "queries").glob("*.json"))), 2)

    def test_a_later_page_failure_keeps_first_page_and_reports_partial_coverage(self):
        api = FakeSearch([{"total_count": 4, "items": [{"full_name": "a/one"}, {"full_name": "b/two"}]},
                          SourceError("HTTP 403; source not collected")])
        coverage, repos = repository_search(api, self.spec, "2026-09-01", self.root, 0, 2)
        self.assertEqual(len(repos), 2)
        self.assertEqual(coverage["status"], "partial")
        self.assertTrue(coverage["truncated"])
        self.assertIn("403", coverage["error"])

    def test_search_stops_when_results_are_exhausted_and_omits_private_repositories(self):
        api = FakeSearch([{"total_count": 2, "items": [{"full_name": "a/public"},
                                                      {"full_name": "b/private", "private": True}]}])
        coverage, repos = repository_search(api, self.spec, "2026-09-01", self.root, 0, 100)
        self.assertEqual(len(api.calls), 1)
        self.assertEqual(len(repos), 1)

    def test_query_archives_keep_coverage_and_strip_credential_shaped_source_values(self):
        fake_token = "ghp_" + "f" * 40
        repo = {"full_name": "a/public", "description": "Edition docs " + fake_token,
                "homepage": "https://example.org/art?mode=preview&X-Goog-Signature=fixture",
                "extra": {"access_token": "fixture-value", fake_token: "sensitive key"},
                "stargazers_count": 2}
        api = FakeSearch([{"total_count": 1, "incomplete_results": False, "items": [repo]}])
        coverage, [candidate] = repository_search(api, self.spec, "2026-09-01", self.root, 0, 100)
        self.assertEqual(coverage["status"], "ok")
        self.assertEqual(coverage["source_redactions"], 4)
        self.assertEqual(coverage["sampled"], 1)
        page = self.root / "queries/frontier-0-page-1.json"
        self.assertEqual(read_json(page)["items"], [candidate])
        self.assertEqual(candidate["full_name"], repo["full_name"])
        self.assertEqual(candidate["stargazers_count"], 2)
        self.assertEqual(candidate["homepage"], "https://example.org/art")
        self.assertNotIn(fake_token, page.read_text())
        self.assertNotIn("fixture-value", page.read_text())

    def test_model_search_requests_card_metadata_without_file_inventories(self):
        current = {"id": "example/video", "lastModified": "2026-10-01T00:00:00Z",
                   "pipeline_tag": "image-to-video", "gated": "auto", "downloads": 18, "likes": 3,
                   "cardData": {"license": "apache-2.0", "base_model": "example/base"}}
        older = {"id": "example/older", "lastModified": "2026-08-15T00:00:00Z"}
        client = Mock()
        client.get.return_value = [current, older]
        coverage, [lead] = model_search(client, "image-to-video", "2026-09-01", self.root, 2)

        client.get.assert_called_once_with(coverage["url"])
        params = parse_qs(urlparse(coverage["url"]).query)
        self.assertEqual(params["pipeline_tag"], ["image-to-video"])
        self.assertEqual(params["limit"], ["2"])
        self.assertEqual(params["sort"], ["lastModified"])
        self.assertEqual(params["direction"], ["-1"])
        self.assertNotIn("full", params)
        self.assertNotIn("cardData", params)
        self.assertNotIn("siblings", params["expand"])
        self.assertTrue({"cardData", "lastModified", "pipeline_tag", "gated", "tags", "sha"} <= set(params["expand"]))
        self.assertEqual(coverage["sampled"], 2)
        self.assertEqual(coverage["status"], "ok")
        self.assertEqual(lead["id"], current["id"])
        self.assertEqual(lead["license"], "apache-2.0")
        self.assertEqual(lead["gated"], "auto")
        self.assertEqual(read_json(self.root / "queries/hf-image-to-video.json"), [current, older])

    def test_daily_plan_can_add_a_field_outside_the_starter_taxonomy(self):
        config = {"categories": [{"id": "images", "name": "Images", "queries": ["AI image"], "seeds": []}],
                  "pages_per_query": 2}
        extra = {"report_date": "2026-10-01",
                 "additional_categories": [{"id": "haptics", "name": "Tactile AI media",
                                             "queries": ["AI haptic art"]}],
                 "queries": [{"category": "haptics", "terms": "generative tactile media", "pages": 3}]}
        plan = search_plan(config, "2026-10-01", extra)
        self.assertEqual(len(plan["categories"]), 2)
        self.assertEqual(len(plan["queries"]), 7)
        self.assertEqual(plan["queries"][-1]["pages"], 3)
        self.assertEqual(len(config["categories"]), 1)

    def test_malformed_or_mismatched_daily_plan_is_rejected(self):
        config = {"categories": [{"id": "frontier", "name": "Frontier", "queries": []}]}
        with self.assertRaisesRegex(ValueError, "date"):
            search_plan(config, "2026-10-01", {"report_date": "2026-10-02"})
        with self.assertRaisesRegex(ValueError, "unique safe"):
            search_plan(config, "2026-10-01", {"additional_categories": [{"id": "../private", "name": "Bad"}]})

    def test_malformed_plan_structures_raise_safe_validation_errors(self):
        config = {"categories": [{"id": "frontier", "name": "Frontier", "queries": []}]}
        query = {"category": "frontier", "terms": "creative AI"}
        category = {"id": "haptics", "name": "Tactile AI"}
        malformed = [42, False, [], "Private_Value",
            {"additional_categories": None}, {"additional_categories": [42]},
            {"additional_categories": [dict(category, id=[])]},
            {"additional_categories": [dict(category, name={})]},
            {"additional_categories": [dict(category, queries="Private_Value")]},
            {"additional_categories": [dict(category, queries=[{}])]},
            {"additional_categories": [dict(category, seeds="Private_Value")]},
            {"additional_categories": [dict(category, seeds=[{}])]},
            {"additional_categories": [dict(category, seeds=["Private_Value"])]},
            {"queries": None}, {"queries": query}, {"queries": [42]},
            {"queries": [dict(query, category=[])]},
            {"queries": [dict(query, window=[])]},
            {"queries": [dict(query, sort={})]},
            {"queries": [dict(query, terms="creative AI\rPrivate_Value")]},
            {"queries": [dict(query, pages=True)]},
            {"additional_pipelines": [None]}]
        for index, extra in enumerate(malformed):
            with self.subTest(case=index), self.assertRaises(ValueError) as raised:
                search_plan(config, "2026-10-01", extra)
            self.assertNotIn("Private_Value", str(raised.exception))

    def test_malformed_config_categories_raise_validation_errors(self):
        malformed = [None, {}, [42], [{"id": [], "name": "Frontier"}],
                     [{"id": "frontier", "name": "Frontier", "queries": "AI art"}],
                     [{"id": "frontier", "name": "Frontier", "seeds": [False]}]]
        for categories in malformed:
            with self.subTest(categories=categories), self.assertRaises(ValueError):
                search_plan({"categories": categories}, "2026-10-01")

    def test_effective_plan_is_collected_deduplicated_archived_and_resumable(self):
        repo = {"full_name": "test/creative-ai", "html_url": "https://github.com/test/creative-ai",
                "name": "Creative AI", "license": {"spdx_id": "MIT"}, "stargazers_count": 0,
                "created_at": "2026-09-20T00:00:00Z"}
        class Source:
            def __init__(self):
                self.calls = []
            def get(self, url, **kwargs):
                self.calls.append(url)
                if "/search/repositories?" in url:
                    return {"total_count": 1, "items": [repo]}
                if url.endswith("/readme"):
                    return {"download_url": "https://raw.githubusercontent.com/test/creative-ai/main/README.md",
                            "html_url": "https://github.com/test/creative-ai/blob/main/README.md", "sha": "readme001"}
                if urlparse(url).hostname == "raw.githubusercontent.com":
                    return "Official documentation of local creative AI inference."
                if "/commits?" in url:
                    return [{"sha": "head001", "html_url": "https://github.com/test/creative-ai/commit/head001"}]
                return []
        source = Source()
        config = {"timezone": "America/New_York", "recipient": "example@example.com", "lookback_days": 30,
                  "items_per_query": 100, "pages_per_query": 2, "max_profiles": None,
                  "categories": [{"id": "frontier", "name": "Creative AI", "queries": ["creative AI"], "seeds": []}],
                  "huggingface_pipelines": []}
        write_json(self.root / "config/scout.json", config)
        plan_path = self.root / "search-plan.json"
        write_json(plan_path, {"report_date": "2026-10-01",
            "additional_categories": [{"id": "haptics", "name": "Tactile AI", "queries": ["AI haptic"]}]})
        progress = []
        observation = collect("2026-10-01", self.root, source, plan_path,
                              on_progress=lambda *event: progress.append(event))
        self.assertEqual(len(observation["candidates"]), 1)
        self.assertEqual(set(observation["candidates"][0]["categories"]), {"frontier", "haptics"})
        self.assertEqual(len(read_json(self.root / "state/discovery_catalog.json")), 1)
        self.assertEqual(progress[0], ("GitHub queries", 0, 6))
        self.assertIn(("GitHub queries", 6, 6), progress)
        self.assertIn(("Repository evidence", 1, 1), progress)
        self.assertEqual(progress[-1], ("Saving the observation and catalog", 1, 1))
        calls = len(source.calls)
        self.assertEqual(collect("2026-10-01", self.root, source, plan_path), observation)
        self.assertEqual(len(source.calls), calls)
        editorial_path = self.root / "editorial.json"
        write_json(editorial_path, {"report_date": "2026-10-01", "summary": "No fully reviewed tools today.",
                    "tools": [], "category_notes": [{"category": c["id"], "text": "Research lead pending.",
                         "source_urls": ["https://github.com/test/creative-ai"]} for c in observation["categories"]]})
        self.assertEqual(build(editorial_path, self.root)["profile_count"], 0)


class DailyComparisonTests(unittest.TestCase):
    """Exercise collection and fresh license review against an existing profile."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.day = "2026-10-02"
        self.repository = "test/creative-ai"
        self.key = "github:" + self.repository
        self.readme = "Official documentation of local creative AI inference."
        self.license = "Complete license fixture already reviewed for the previous edition."
        self.failed_commit = False
        self.head = "head001"
        self.draft_release = False
        write_json(self.root / "config/scout.json", {
            "timezone": "America/New_York", "lookback_days": 30, "items_per_query": 100,
            "categories": [{"id": "images", "name": "Images", "queries": ["AI image"], "seeds": []}],
            "huggingface_pipelines": []})
        previous = {"readme_sha256": hashlib.sha256(self.readme.encode()).hexdigest(),
                    "head_sha": "head001", "code_license": "MIT",
                    "license_review": {"sha256": hashlib.sha256(self.license.encode()).hexdigest()}}
        write_json(self.root / "state/catalog.json", {self.key: {
            "last_featured": "2026-10-01", "source_fingerprint": fingerprint(previous),
            "head_sha": "head001", "release_tag": None, "profile": {"categories": ["images"]}}})
        self.catalog_before = (self.root / "state/catalog.json").read_bytes()

    def get(self, url, **kwargs):
        repo = {"full_name": self.repository, "name": "Creative AI",
                "html_url": "https://github.com/" + self.repository, "license": {"spdx_id": "MIT"}}
        if "/search/repositories?" in url:
            return {"total_count": 1, "items": [repo]}
        if url.endswith("/" + self.repository):
            return repo
        parsed = urlparse(url)
        if parsed.path.endswith(("/readme", "/license")):
            filename = "README.md" if parsed.path.endswith("/readme") else "LICENSE"
            ref = parse_qs(parsed.query).get("ref", ["main"])[0]
            return {"download_url": f"https://raw.githubusercontent.com/test/creative-ai/{ref}/{filename}",
                    "html_url": f"https://github.com/test/creative-ai/blob/{ref}/{filename}", "sha": "blob"}
        if urlparse(url).hostname == "raw.githubusercontent.com":
            return self.readme if url.endswith("README.md") else self.license
        if "/commits?" in url:
            if self.failed_commit:
                raise SourceError("HTTP 503 from commit endpoint")
            return [{"sha": self.head, "html_url": "https://github.com/test/creative-ai/commit/" + self.head}]
        if "/releases?" in url:
            return ([{"tag_name": "v2-draft", "draft": True,
                      "html_url": "https://github.com/test/creative-ai/releases/tag/v2-draft"}]
                    if self.draft_release else [])
        raise AssertionError("Unexpected fixture URL: " + url)

    def candidate(self):
        return read_json(self.root / "research" / self.day / "discovery.json")["candidates"][0]

    def test_raw_document_fixture_rejects_hostnames_embedded_elsewhere_in_url(self):
        self.assertEqual(self.get("https://raw.githubusercontent.com/test/creative-ai/main/README.md"), self.readme)
        for url in (
            "https://raw.githubusercontent.com.attacker.example/test/creative-ai/main/README.md",
            "https://attacker.example/raw.githubusercontent.com/test/creative-ai/main/README.md",
            "https://attacker.example/README.md?host=raw.githubusercontent.com",
        ):
            with self.subTest(url=url), self.assertRaises(AssertionError):
                self.get(url)

    def review(self):
        review_license(self.repository, "MIT", "Reviewed all complete license terms in the fixture.",
                       self.day, self.root, self)
        return self.candidate()

    def test_daily_collection_resolves_pending_to_unchanged_after_fresh_license_review(self):
        discovery = collect(self.day, self.root, self)
        self.assertEqual(discovery["candidates"][0]["novelty"], "source-comparison-pending")
        self.assertNotIn("license_review", discovery["candidates"][0])
        reviewed = self.review()
        self.assertEqual(reviewed["novelty"], "unchanged")
        self.assertTrue((self.root / reviewed["license_review"]["path"]).is_file())
        self.assertEqual((self.root / "state/catalog.json").read_bytes(), self.catalog_before)
        pooled = read_json(self.root / "state/discovery_catalog.json")[self.key]["candidate"]
        self.assertEqual(pooled["novelty"], "unchanged")

    def test_failed_collection_stays_pending_until_evidence_is_collected_successfully(self):
        self.failed_commit = True
        discovery = collect(self.day, self.root, self)
        self.assertEqual(discovery["candidates"][0]["novelty"], "source-comparison-pending")
        self.assertEqual(self.review()["novelty"], "source-comparison-pending")
        self.failed_commit = False
        add_repository(self.repository, ["images"], self.day, self.root, self)
        reviewed = self.review()
        self.assertNotIn("collection_warning", reviewed)
        self.assertEqual(reviewed["novelty"], "unchanged")
        self.assertEqual((self.root / "state/catalog.json").read_bytes(), self.catalog_before)

    def test_daily_readme_is_pinned_only_after_a_current_commit_lookup(self):
        self.head = "a" * 40
        client = Mock(spec=["get"], wraps=self)
        base = "https://api.github.com/repos/" + self.repository
        item = collect(self.day, self.root, client)["candidates"][0]
        self.assertEqual(item["head_sha"], self.head)
        self.assertIn("/blob/" + self.head + "/", item["evidence"][0]["url"])
        urls = [request.args[0] for request in client.get.call_args_list]
        self.assertLess(urls.index(base + "/commits?per_page=1"),
                        urls.index(base + "/readme?ref=" + self.head))
        self.assertIn(base + "/releases?per_page=1", urls)

        client.reset_mock()
        self.failed_commit = True
        item = collect("2026-10-03", self.root, client)["candidates"][0]
        self.assertNotIn("head_sha", item)
        self.assertIn("HTTP 503", item["collection_warning"])
        self.assertIn("/blob/main/", item["evidence"][0]["url"])
        urls = [request.args[0] for request in client.get.call_args_list]
        self.assertIn(base + "/readme", urls)
        self.assertFalse(any("readme?ref=" in url for url in urls))

    def test_readme_or_license_change_survives_full_review(self):
        for changed_source in ("readme", "license"):
            with self.subTest(changed_source=changed_source):
                self.day = "2026-10-03" if changed_source == "readme" else "2026-10-04"
                original = getattr(self, changed_source)
                setattr(self, changed_source, original + " A documented change.")
                discovery = collect(self.day, self.root, self)
                self.assertEqual(discovery["candidates"][0]["novelty"], "source-comparison-pending")
                self.assertEqual(self.review()["novelty"], "source-changed-review-required")
                setattr(self, changed_source, original)

    def test_redacted_readme_stays_verifiable_in_daily_and_supplementary_collection(self):
        placeholder = "fixture" + "-provider-value"
        self.readme += f'\nPROVIDER_API_KEY="{placeholder}"\n提取码：x7Q2\n'
        raw_hash = hashlib.sha256(self.readme.encode()).hexdigest()
        published = read_json(self.root / "state/catalog.json")
        published[self.key]["source_fingerprint"] = fingerprint({
            "readme_sha256": raw_hash, "head_sha": "head001", "code_license": "MIT",
            "license_review": {"sha256": hashlib.sha256(self.license.encode()).hexdigest()},
        })
        write_json(self.root / "state/catalog.json", published)
        daily = collect(self.day, self.root, self)["candidates"][0]
        added = add_repository(self.repository, ["images"], self.day, self.root, self)
        for item in (daily, added):
            self.assertEqual(item["readme_redaction"], {"source_sha256": raw_hash, "replacements": 2})
            snapshot = (self.root / item["readme_path"]).read_bytes()
            self.assertEqual(item["readme_sha256"], hashlib.sha256(snapshot).hexdigest())
            self.assertNotIn(placeholder.encode(), snapshot)
            self.assertNotIn(b"x7Q2", snapshot)
            self.assertIn(b"Official documentation", snapshot)
            self.assertEqual(item["evidence"][0]["blob_sha"], "blob")
        self.assertEqual(self.review()["novelty"], "unchanged")

    def test_release_notes_are_screened_before_truncation_and_catalog_updates(self):
        notes = "z" * 15980 + " (download code: x7Q2)\nMore details"

        def get(url, **kwargs):
            if "/releases?" in url:
                return [{"tag_name": "v2", "body": notes, "html_url": "https://example.org/v2"}]
            return self.get(url, **kwargs)

        client = Mock(get=get, usage={})
        daily = collect(self.day, self.root, client)["candidates"][0]
        added = add_repository(self.repository, ["images"], self.day, self.root, client)
        retained = read_json(self.root / "state/discovery_catalog.json")[self.key]["candidate"]
        for item in (daily, added, self.candidate(), retained):
            release = item["latest_release"]
            self.assertNotIn("x7Q", release["notes"])
            self.assertEqual(len(release["notes"]), 16000)
            self.assertEqual(release["notes_redaction"], {
                "source_sha256": hashlib.sha256(notes.encode()).hexdigest(), "replacements": 1})

    def test_credential_shaped_license_text_blocks_review_without_altering_existing_evidence(self):
        collect(self.day, self.root, self)
        reviewed = self.review()
        path = self.root / reviewed["license_review"]["path"]
        original = path.read_bytes()
        for suffix in ("ghp_" + "l" * 40, "[redacted credential-shaped value]"):
            self.license = original.decode() + "\n" + suffix
            with self.assertRaisesRegex(ValueError, "credential-shaped"):
                self.review()
            self.assertEqual(path.read_bytes(), original)
            self.assertEqual(self.candidate(), reviewed)

    def test_draft_release_is_not_an_update_in_either_collection_path(self):
        self.draft_release = True
        collect(self.day, self.root, self)
        self.assertNotIn("latest_release", self.candidate())
        self.assertEqual(self.review()["novelty"], "unchanged")
        added = add_repository(self.repository, ["images"], self.day, self.root, self)
        self.assertNotIn("latest_release", added)
        self.assertEqual(self.review()["novelty"], "unchanged")


class ExternalProjectTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.day = "2026-10-01"
        write_json(self.root / "config/scout.json", {"timezone": "America/New_York",
                    "categories": [{"id": "frontier", "name": "Emerging media"}]})
        write_json(self.root / "research" / self.day / "discovery.json",
                   {"report_date": self.day, "window_start": "2026-09-01", "candidates": []})
        overview = f"research/{self.day}/evidence/project.md"
        license_path = f"research/{self.day}/evidence/license.txt"
        write_text(self.root / overview, "Official model-based creative image application documentation.")
        write_text(self.root / license_path, "Fixture for a complete MIT license reviewed by the researcher.")
        self.meta = {"name": "External creative model tool", "project_url": "https://gitlab.com/example/art",
                     "categories": ["frontier"], "code_license": "MIT",
                     "ai_relevance": "Uses local image-model inference to create editable digital artwork.",
                     "overview": {"path": overview, "url": "https://gitlab.com/example/art"},
                     "license": {"path": license_path, "url": "https://gitlab.com/example/art/-/blob/main/LICENSE",
                                 "reviewed": True, "note": "Reviewed the complete MIT terms; no extra non-commercial restriction."}}
        self.path = self.root / "metadata.json"

    def add(self):
        write_json(self.path, self.meta)
        return add_project(self.path, self.day, self.root)

    def test_non_github_project_retains_canonical_identity_and_license_evidence(self):
        item = self.add()
        self.assertEqual(item["id"], "external:https://gitlab.com/example/art")
        self.assertEqual(item["code_license"], "MIT")
        self.assertTrue((self.root / item["license_review"]["path"]).exists())
        self.assertEqual(len(read_json(self.root / "research" / self.day / "discovery.json")["candidates"]), 1)

    def test_external_evidence_cannot_escape_daily_evidence_folder(self):
        write_text(self.root / "private.txt", "Private unrelated file")
        self.meta["overview"]["path"] = "private.txt"
        with self.assertRaisesRegex(ValueError, "daily evidence"):
            self.add()

    def test_external_import_refuses_unsafe_metadata_and_snapshots_without_rewriting_them(self):
        folder = self.root / "research" / self.day
        original = (folder / "discovery.json").read_bytes()
        for field in ("overview", "license", "metadata"):
            with self.subTest(field=field):
                if field == "metadata":
                    self.meta["description"] = "https://example.org/model?casa_token=fixture"
                    path = self.path
                    write_json(path, self.meta)
                else:
                    path = self.root / self.meta[field]["path"]
                    previous = path.read_bytes()
                    write_text(path, "Download code: fixture")
                before = path.read_bytes()
                with self.assertRaisesRegex(ValueError, "credential-shaped") as error:
                    self.add()
                self.assertNotIn("fixture", str(error.exception))
                self.assertEqual(path.read_bytes(), before)
                self.assertEqual((folder / "discovery.json").read_bytes(), original)
                self.assertFalse(list((folder / "evidence").glob("external-*.json")))
                self.assertFalse((self.root / "state/discovery_catalog.json").exists())
                if field != "metadata":
                    path.write_bytes(previous)

    def test_external_import_requires_an_unmasked_license(self):
        write_text(self.root / self.meta["license"]["path"], "Terms [redacted credential-shaped value]")
        with self.assertRaisesRegex(ValueError, "redacted"):
            self.add()

    def test_noncommercial_software_cannot_be_registered_as_open_source(self):
        self.meta["code_license"] = "CC-BY-NC-SA-4.0"
        with self.assertRaisesRegex(ValueError, "open-source SPDX"):
            self.add()


if __name__ == "__main__":
    unittest.main()
