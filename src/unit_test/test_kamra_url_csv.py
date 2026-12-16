"""Unit tests for Kamra public slugs and spreadsheet-safe CSV cells."""

from __future__ import annotations

import importlib.util
import os
import sys
import types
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
        if candidate and (candidate / "kamra" / "booking_slugs.py").is_file():
            return candidate
    raise RuntimeError(
        "Kamra PMS source not found. Set KAMRA_PMS_PATH to the repository root "
        "or place it beside this test repository."
    )


SOURCE_ROOT = _find_kamra_source()


def _load_module(name: str, relative_path: str):
    spec = importlib.util.spec_from_file_location(name, SOURCE_ROOT / relative_path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


# booking_slugs imports Frappe at module load time. Its slugify function is pure,
# so use a minimal module stub and keep the framework dependency out of these tests.
fake_frappe = types.ModuleType("frappe")
fake_frappe.DoesNotExistError = type("DoesNotExistError", (Exception,), {})
fake_frappe.ValidationError = type("ValidationError", (Exception,), {})
fake_frappe.generate_hash = lambda length=6: "X" * length
fake_frappe.get_all = lambda *args, **kwargs: []
fake_frappe.throw = lambda *args, **kwargs: (_ for _ in ()).throw(RuntimeError(args[0]))
sys.modules.setdefault("frappe", fake_frappe)

booking_slugs = _load_module("kamra_booking_slugs", "kamra/booking_slugs.py")
csv_cells = _load_module("kamra_csv_cells", "kamra/csv_cells.py")


class SlugifyTest(unittest.TestCase):
    def test_slugify_normalizes_spacing_case_punctuation_and_duplicates(self):
        cases = {
            " Lakeside Villa ": "lakeside-villa",
            "Spa & Resort": "spa-resort",
            "Beach  /  Pool": "beach-pool",
            "A___B": "a-b",
            "---Deluxe---": "deluxe",
        }
        for value, expected in cases.items():
            with self.subTest(value=value):
                self.assertEqual(booking_slugs.slugify(value), expected)

    def test_slugify_handles_empty_or_symbol_only_text(self):
        for value in (None, "", "   ", "@@@", "---"):
            with self.subTest(value=value):
                self.assertEqual(booking_slugs.slugify(value), "listing")

    def test_slugify_preserves_unicode_word_characters(self):
        self.assertEqual(booking_slugs.slugify("Kamra Pérola"), "kamra-pérola")


class CsvCellTest(unittest.TestCase):
    def test_formula_like_text_is_prefixed(self):
        values = [
            "=SUM(A1:A2)",
            "+123",
            "-123+SUM(A1)",
            "@name",
            "  =cmd",
            "\tSUM(A1)",
            "\nHYPERLINK",
            "＝100",
        ]
        for value in values:
            with self.subTest(value=value):
                self.assertTrue(csv_cells.safe_cell(value).startswith("'"))

    def test_negative_numbers_and_regular_text_are_unchanged(self):
        for value in (-5000, -5000.25, "-5000", "-5000.25", "normal text", None, 42):
            with self.subTest(value=value):
                self.assertEqual(csv_cells.safe_cell(value), value)


if __name__ == "__main__":
    unittest.main()