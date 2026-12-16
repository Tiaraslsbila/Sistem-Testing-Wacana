"""Unit tests for Kamra UI-language catalog and fallback logic."""

from __future__ import annotations

import importlib.util
import os
import sys
import tempfile
import unittest
from pathlib import Path


def _find_kamra_source() -> Path:
    configured = os.environ.get("KAMRA_PMS_PATH")
    candidates = [
        Path(configured).expanduser() if configured else None,
        Path(__file__).resolve().parents[2] / "kamra-pms",
    ]
    candidates.extend(Path.home().glob(".copilot/session-state/*/files/kamra-pms"))

    for candidate in candidates:
        if candidate and (candidate / "kamra" / "ui_languages.py").is_file():
            return candidate
    raise RuntimeError(
        "Kamra PMS source not found. Set KAMRA_PMS_PATH to the repository root "
        "or place it beside this test repository."
    )


SOURCE_ROOT = _find_kamra_source()
SPEC = importlib.util.spec_from_file_location(
    "kamra_ui_languages", SOURCE_ROOT / "kamra" / "ui_languages.py"
)
ui_languages = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(ui_languages)


class UiLanguageCatalogTest(unittest.TestCase):
    def test_catalog_loads_and_starts_with_english(self):
        rows = ui_languages.load_catalog()

        self.assertEqual(rows[0]["code"], "en")
        self.assertIn("ar", [row["code"] for row in rows])
        self.assertTrue(all(row["dir"] in {"ltr", "rtl"} for row in rows))

    def test_catalog_rejects_empty_duplicate_and_malformed_rows(self):
        cases = [
            [],
            [{"code": "en", "nativeLabel": "English", "englishLabel": "English", "dir": "ltr"},
             {"code": "EN", "nativeLabel": "English", "englishLabel": "English", "dir": "ltr"}],
            [{"code": "bad!", "nativeLabel": "Bad", "englishLabel": "Bad", "dir": "ltr"}],
            [{"code": "en", "nativeLabel": "", "englishLabel": "English", "dir": "ltr"}],
            [{"code": "en", "nativeLabel": "English", "englishLabel": "English", "dir": "sideways"}],
        ]

        for case in cases:
            with self.subTest(case=case), tempfile.TemporaryDirectory() as temp_dir:
                path = Path(temp_dir) / "languages.json"
                path.write_text(__import__("json").dumps(case), encoding="utf-8")
                with self.assertRaises(ValueError):
                    ui_languages.load_catalog(path)

    def test_catalog_must_contain_english(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "languages.json"
            path.write_text(
                '[{"code":"es","nativeLabel":"EspaÃ±ol","englishLabel":"Spanish","dir":"ltr"}]',
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                ui_languages.load_catalog(path)


class UiLanguageSelectionTest(unittest.TestCase):
    def test_parse_disabled_drops_unknown_english_duplicates_and_blanks(self):
        known = ["en", "es", "pt", "ar"]

        self.assertEqual(
            ui_languages.parse_stored_disabled(["en", "ES", "zz", "", "es"], known),
            ["es"],
        )
        self.assertEqual(ui_languages.parse_stored_disabled('["pt", "fil"]', known), ["pt"])
        self.assertEqual(ui_languages.parse_stored_disabled("not-json", known), [])
        self.assertEqual(ui_languages.parse_stored_disabled(None, known), [])

    def test_clean_requested_disabled_preserves_catalog_order(self):
        known = ["en", "es", "pt", "ar"]

        self.assertEqual(
            ui_languages.clean_requested_disabled(["ar", "ES", "en", "ar"], known),
            ["es", "ar"],
        )
        self.assertEqual(ui_languages.clean_requested_disabled(None, known), [])
        self.assertEqual(ui_languages.clean_requested_disabled([], known), [])

    def test_clean_requested_disabled_rejects_unknown_or_invalid_shape(self):
        known = ["en", "es", "pt"]

        with self.assertRaises(ui_languages.UnknownLanguage) as caught:
            ui_languages.clean_requested_disabled(["zz"], known)
        self.assertEqual(caught.exception.code, "zz")

        with self.assertRaises(ui_languages.UnknownLanguage):
            ui_languages.clean_requested_disabled({"es": True}, known)

    def test_enabled_list_keeps_english_and_new_languages(self):
        known = ["en", "es", "pt", "ar"]

        self.assertEqual(
            ui_languages.enabled_list(known, ["es"]),
            ["en", "pt", "ar"],
        )
        self.assertEqual(
            ui_languages.enabled_list(["en", "es", "id"], ["es"]),
            ["en", "id"],
        )

    def test_resolve_language_uses_saved_then_fallback_then_english(self):
        enabled = ["en", "pt"]

        self.assertEqual(ui_languages.resolve_language("pt", enabled, "en"), "pt")
        self.assertEqual(ui_languages.resolve_language("es", enabled, "pt"), "pt")
        self.assertEqual(ui_languages.resolve_language("es", enabled, "ar"), "en")
        self.assertEqual(ui_languages.resolve_language(None, enabled), "en")

    def test_language_label_returns_english_name_or_unknown_code(self):
        rows = [
            {"code": "en", "englishLabel": "English"},
            {"code": "es", "englishLabel": "Spanish"},
        ]

        self.assertEqual(ui_languages.language_label("ES", rows), "Spanish")
        self.assertEqual(ui_languages.language_label("zz", rows), "zz")


if __name__ == "__main__":
    unittest.main()