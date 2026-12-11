"""Cumulative library history, safe data export and clone portability."""

from base64 import b64decode, b64encode
import copy
import gzip
import json
import unittest

import test_workflow
from media_scout.library import SEARCH_COUNTS, library_files, make_library

DATA_TAG = b'<script id="library-data" type="application/octet-stream">'


def embedded_payload(index):
    return index.split(DATA_TAG, 1)[1].split(b"</script>", 1)[0]


class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.fixture = test_workflow.WorkflowTests()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.config = self.fixture.config
        self.report = copy.deepcopy(self.fixture.editorial)

    def later(self, day="2026-10-02"):
        report = copy.deepcopy(self.report)
        report["report_date"] = day
        for tool in report["tools"]:
            tool["checked_on"] = day
        return report

    def lead(self, day):
        tool = self.report["tools"][0]
        return {"id": tool["id"], "name": tool["name"], "categories": tool["categories"],
                "checked_on": day, "good_for": "Interactive creative AI workflows",
                "code_license": "MIT", "review_status": "Full profile pending",
                "sources": tool["sources"], "ai_relevance": {"text": "An AI-assisted creative workflow",
                                                            "source_urls": [tool["sources"][0]["url"]]}}

    def test_every_dated_review_is_kept_with_one_entry_per_tool(self):
        later = self.later()
        later["tools"][0]["requirements"]["hardware"] = "A newly documented 8 GB GPU"
        data = make_library([later, self.report], self.config)
        self.assertEqual(data["counts"], {"tools": 1, "profiles": 1, "screened": 0, "editions": 2})
        entry = data["tools"][0]
        self.assertEqual(entry["first_seen"], "2026-10-01")
        self.assertEqual(entry["profile_date"], "2026-10-02")
        self.assertEqual([v["date"] for v in entry["versions"]], ["2026-10-02", "2026-10-01"])
        self.assertEqual(entry["versions"][1]["profile"]["requirements"]["hardware"], "Not documented")

    def test_a_screened_discovery_becomes_a_complete_profile_without_duplication(self):
        earlier = dict(self.report, tools=[], leads=[self.lead("2026-10-01")])
        data = make_library([earlier, self.later()], self.config)
        self.assertEqual(data["counts"]["tools"], 1)
        self.assertEqual(data["tools"][0]["review"], "profile")
        self.assertEqual(data["tools"][0]["versions"][1]["kind"], "screened")

    def test_a_later_brief_mention_does_not_replace_a_complete_guide(self):
        later = dict(self.later(), tools=[], leads=[self.lead("2026-10-02")])
        entry = make_library([self.report, later], self.config)["tools"][0]
        self.assertEqual(entry["review"], "profile")
        self.assertEqual(entry["profile_date"], "2026-10-01")
        self.assertEqual(entry["last_seen"], "2026-10-02")
        self.assertIn("installation", entry["versions"][1]["profile"])

    def test_future_creative_fields_keep_their_published_names(self):
        self.report["tools"][0]["categories"] = ["tactile"]
        self.report["category_labels"] = {"tactile": "Tactile AI media"}
        data = make_library([self.report], self.config)
        self.assertEqual(data["categories"], [{"id": "tactile", "name": "Tactile AI media"}])

    def test_operational_or_unrecognized_profile_fields_are_not_copied(self):
        self.report["recipient"] = "private@example.com"
        self.report["tools"][0]["private_notes"] = "private@example.com"
        self.report["tools"][0]["installation"]["private_notes"] = "private@example.com"
        data = make_library([self.report], self.config)
        self.assertNotIn("private@example.com", json.dumps(data))

    def test_weekly_schedule_exports_only_public_fields_without_dating_the_build(self):
        public = {**self.config, "daily_time": "08:00",
                  "weekly_quality_review": {"enabled": True, "starts_on": "2026-10-26"}}
        local = {**public, "timezone": "Asia/Tokyo", "daily_time": "19:30", "recipient": "private@example.com"}
        first = make_library([self.report], local, schedule_config=public)
        second = make_library([self.report], public)
        self.assertEqual(first, second)
        self.assertEqual(first["weekly_review"], {"enabled": True, "starts_on": "2026-10-26",
                                               "timezone": "America/New_York", "daily_run_time": "08:00"})
        self.assertNotIn("private@example.com", json.dumps(first))
        self.assertNotIn("as_of", first["weekly_review"])
        self.assertFalse(make_library([], self.config)["weekly_review"]["enabled"])

    def test_report_search_counts_are_preserved_without_private_research_metadata(self):
        self.report["search_coverage"] = {name: 0 for name in SEARCH_COUNTS}
        self.report["search_coverage"].update(source_candidates=540, full_profiles=1,
                                            private_notes="private@example.com")
        data = make_library([self.report], self.config)
        self.assertEqual(data["editions"][0]["search_coverage"]["source_candidates"], 540)
        self.assertNotIn("private@example.com", json.dumps(data))
        self.report["search_coverage"]["source_candidates"] = "private@example.com"
        with self.assertRaisesRegex(ValueError, "nonnegative counts"):
            make_library([self.report], self.config)

    def test_inline_source_text_cannot_break_out_of_the_data_script(self):
        data = make_library([self.report], self.config)
        data["tools"][0]["name"] = ('</script><script>alert("untrusted")</script> & <tag> 中文 🎨 '
                                    '{{REPORT_PREFIX}} {{REPORT_LINKS}} {{LIBRARY_DATA}}')
        html = library_files(data)["index.html"]
        embedded = embedded_payload(html)
        self.assertNotIn(b"alert(", html)
        self.assertEqual(json.loads(gzip.decompress(b64decode(embedded, validate=True))), data)
        self.assertIn(b'src="assets/library.js?v=2"', html)

    def test_compact_library_download_and_browser_data_preserve_every_field(self):
        data = make_library([self.report, self.later()], self.config)
        files = library_files(data)
        browser_data = gzip.decompress(b64decode(embedded_payload(files["index.html"]), validate=True))
        self.assertEqual(browser_data, files["library.json"])
        self.assertEqual(json.loads(files["library.json"]), data)
        pretty_bytes = json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")
        self.assertLess(len(files["library.json"]), len(pretty_bytes))
        self.assertEqual(len(json.loads(browser_data)["tools"][0]["versions"]), 2)

    def test_saved_page_verifies_the_template_and_lossless_gzip_data(self):
        data = make_library([self.report], self.config)
        files = library_files(data)
        index, serialized = files["index.html"], files["library.json"]
        embedded = embedded_payload(index)
        alternative = gzip.compress(serialized, compresslevel=1, mtime=0)
        portable_index = index.replace(embedded, b64encode(alternative))
        self.assertNotEqual(portable_index, index)
        self.assertEqual(library_files(data, existing_index=portable_index)["index.html"], portable_index)
        for payload in (b"bad base64!", b64encode(alternative[:-1]), b64encode(alternative + b"trailing"),
                        b64encode(gzip.compress(b"{}", mtime=0))):
            with self.subTest(payload=payload[:25]), self.assertRaisesRegex(ValueError, "Published library differs"):
                library_files(data, existing_index=index.replace(embedded, payload))
        with self.assertRaisesRegex(ValueError, "Published library differs"):
            library_files(data, existing_index=index + b"<!-- Extra markup -->")

    def test_repeated_generation_is_deterministic_and_keeps_relative_links(self):
        data = make_library([self.report], self.config)
        self.assertEqual(library_files(data), library_files(data))
        local = library_files(data, "../reports/")["index.html"].decode()
        self.assertIn('data-report-prefix="../reports/"', local)
        self.assertIn('href="../reports/2026-10-01/report.html"', local)

    def test_duplicate_tool_or_edition_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unique dates"):
            make_library([self.report, self.report], self.config)
        self.report["tools"].append(copy.deepcopy(self.report["tools"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate tool"):
            make_library([self.report], self.config)


if __name__ == "__main__":
    unittest.main()
