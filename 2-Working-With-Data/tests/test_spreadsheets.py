"""Offline guardrails for the external spreadsheet-engine acceptance test."""

from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile
import xml.etree.ElementTree as ET

from validate_spreadsheets import (
    CHARTS, NS, SODA, digest, prepare, verify_charts, verify_rendered_charts,
    verify_soda,
)


# Poppler 24.02 output from the LibreOffice 24.2 CI PDF. The underlying cells
# are hidden by the chart backgrounds, but layout extraction mixes their text.
RAW_CHART_TEXT = """Complaints 142 Column1 1-2 Stars 3+ Stars
Complimen 100 +48 hours 132 25
24-48 hours 100 50
10-24 hours 50 75
-10 hours 25 100
59%
41%
Complaints over the Weekend
Complaints
Compliments
+48 hours
24-48 hours
10-24 hours
-10 hours
0 20 40 60 80 100 120 140
Ratings Based on Response Time to
Complaints
3+ Stars 1-2 Stars
"""
LAYOUT_CHART_TITLE = """         Complaints
Complaints  142     over the Weekend"""


class SpreadsheetInputs(unittest.TestCase):
    def test_soda_has_formulas_but_no_precomputed_answers(self):
        before = digest(SODA)
        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as folder:
            copy = Path(folder) / "soda.xlsx"
            prepare(SODA, copy, "soda", perturbed=True)
            with zipfile.ZipFile(copy) as workbook:
                sheet = ET.fromstring(workbook.read("xl/worksheets/sheet1.xml"))
            self.assertEqual(sheet.findtext(".//s:c[@r='I4']/s:v", namespaces=NS), "45294")
            self.assertEqual(sheet.findtext(".//s:c[@r='C8']/s:f", namespaces=NS), "AVERAGE(C6:L6)")
            with self.assertRaisesRegex(AssertionError, "no recalculated numeric result"):
                verify_soda(copy, perturbed=True)
        self.assertEqual(digest(SODA), before)

    def test_chart_cache_is_not_accepted_as_engine_evidence(self):
        before = digest(CHARTS)
        # Original cached values are internally consistent, but must not pass a
        # changed-input case. Prepared inputs have no cache at all.
        with self.assertRaisesRegex(AssertionError, "stale/missing chart series"):
            verify_charts(CHARTS, perturbed=True)
        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as folder:
            copy = Path(folder) / "communication.xlsx"
            prepare(CHARTS, copy, "communication", perturbed=True)
            with self.assertRaisesRegex(AssertionError, "stale/missing chart series"):
                verify_charts(copy, perturbed=True)
        self.assertEqual(digest(CHARTS), before)


class RenderedCharts(unittest.TestCase):
    def test_extracts_chart_labels_without_interleaving_covered_cells(self):
        def extracted(command, environment):
            if command[0] == "pdftotext":
                return RAW_CHART_TEXT if "-raw" in command else LAYOUT_CHART_TITLE
            return ""

        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as folder:
            pdf = Path(folder) / "communication-baseline.pdf"
            with patch("validate_spreadsheets.run", side_effect=extracted) as run:
                verify_rendered_charts(pdf, "pdftotext", "pdftoppm", {})
            self.assertEqual(pdf.with_suffix(".txt").read_text(encoding="utf-8"),
                             RAW_CHART_TEXT)
            self.assertEqual(run.call_args_list[1].args[0][0], "pdftoppm")

    def test_missing_titles_or_legends_fail_with_diagnostics_retained(self):
        for label in (
            "Complaints over the Weekend",
            "Ratings Based on Response Time to\nComplaints",
            "1-2 Stars", "3+ Stars",
        ):
            with self.subTest(label=label):
                text = RAW_CHART_TEXT.replace(label, "")
                with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as folder:
                    pdf = Path(folder) / "communication-baseline.pdf"
                    with patch("validate_spreadsheets.run",
                               side_effect=[text, ""]) as run:
                        with self.assertRaisesRegex(AssertionError, "missing"):
                            verify_rendered_charts(pdf, "pdftotext", "pdftoppm", {})
                    self.assertEqual(pdf.with_suffix(".txt").read_text(encoding="utf-8"),
                                     text)
                    self.assertEqual(run.call_args_list[1].args[0][0], "pdftoppm")


if __name__ == "__main__":
    unittest.main()
