"""Offline guardrails for the external spreadsheet-engine acceptance test."""

from pathlib import Path
import tempfile
import unittest
import zipfile
import xml.etree.ElementTree as ET

from validate_spreadsheets import (
    CHARTS, NS, SODA, digest, prepare, verify_charts, verify_soda,
)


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


if __name__ == "__main__":
    unittest.main()
