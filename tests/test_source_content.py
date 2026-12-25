"""Synthetic public-source examples. No network, model or account access."""

import unittest

from media_scout.source_content import has_credential_material, redact_source_json, redact_source_text


class SourceContentTests(unittest.TestCase):
    def test_labeled_download_codes_are_removed_once(self):
        code = "x7Q" + "2"
        for template in (
            "Weights (extraction code: {})",
            "Download code：`{}`",
            "File share code: '{}'",
            "(Access code: {})",
            "提取码：{}，模型",
            "訪問密碼 {}。",
            "密码：{}",
            "Baidu Netdisk (password: {})",
            "[百度网盘](https://pan.baidu.com/s/model) · `{}`",
            "[weights](https://pan.baidu.com/s/model):{}",
        ):
            with self.subTest(template=template):
                raw = template.format(code)
                self.assertTrue(has_credential_material(raw))
                safe, count = redact_source_text(raw)
                self.assertEqual(count, 1)
                self.assertEqual(safe, template.format("[redacted credential-shaped value]"))
                self.assertFalse(has_credential_material(safe))
                self.assertEqual(redact_source_text(safe), (safe, 0))

    def test_provider_context_does_not_hide_an_earlier_code(self):
        text = "Baidu (extraction code: x7Q2) (passcode: y7Q2)"
        safe, count = redact_source_text(text)
        self.assertEqual(count, 2)
        self.assertNotIn("7Q2", safe)
        self.assertFalse(has_credential_material(safe))

    def test_signed_links_keep_the_source_and_strip_the_whole_query(self):
        for base, query in (
            ("https://pan.baidu.com/s/model", "?view=1&pwd=fixture"),
            ("https://example.org/article", "?ref=readme&amp;CAsA_token=fixture"),
        ):
            with self.subTest(base=base):
                link = f"[source]({base}{query})"
                self.assertTrue(has_credential_material(link))
                self.assertEqual(redact_source_text(link), (f"[source]({base})", 1))

    def test_inline_demo_logins_in_nested_source_data(self):
        notes = "Demo: `reader@example.org` / `fixture-only`\nOTP: `123456`"
        raw = [{"body": notes}, {"mirror": "MinIO Console | `reader` / `fixture-only`"},
               {"table": "| MinIO Console | https://example.org | `reader` / `fixture-only` |"}]
        safe, count = redact_source_json(raw)
        self.assertEqual(count, 4)
        self.assertNotIn("fixture-only", str(safe))
        self.assertNotIn("123456", str(safe))
        self.assertEqual(raw[0]["body"], notes)
        self.assertEqual(redact_source_json(safe), (safe, 0))

    def test_normal_instructions_and_public_links_are_unchanged(self):
        text = ("Download code: https://example.org/repo?view=source&lang=en\n"
                "Access code: example\nDownload code:\npython demo.py\n"
                "See the password manager. Use `pwd` to display the directory.\n"
                "https://example.org/guide?topic=casa_token&chapter=4")
        self.assertFalse(has_credential_material(text))
        self.assertEqual(redact_source_text(text), (text, 0))
