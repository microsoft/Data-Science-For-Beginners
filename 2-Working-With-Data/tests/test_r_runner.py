"""Offline structural checks; these do not substitute for executing R."""
import contextlib
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch

import validate_r


class RRunnerTests(unittest.TestCase):
    def test_extracts_every_code_cell_in_order_without_rewriting(self):
        notebook = json.loads(validate_r.NOTEBOOK.read_text(encoding="utf-8"))
        script = validate_r.build_script(Path("review-artifacts"))
        positions = []
        for index, cell in enumerate(notebook["cells"]):
            if cell["cell_type"] == "code":
                marker = f"# Notebook cell {index} (zero-based)"
                positions.append(script.index(marker))
                self.assertIn(
                    f"expressions <- parse(text={json.dumps(''.join(cell['source']), ensure_ascii=False)})",
                    script,
                )
        self.assertEqual(positions, sorted(positions))
        self.assertEqual(script.count("invisible(dev.off())"), 5)
        self.assertIn("print(result$value)", script)
        self.assertNotIn("install.packages(", script)
        self.assertIn("sum(is.na(total$total)) == 314L", script)

    def test_missing_r_is_blocked_nonzero_without_creating_artifacts(self):
        with patch("validate_r.shutil.which", return_value=None), \
                patch("validate_r.subprocess.run") as run, \
                patch.object(Path, "mkdir") as mkdir, \
                contextlib.redirect_stderr(io.StringIO()) as stderr:
            self.assertEqual(validate_r.main([]), 2)
        self.assertIn("BLOCKED", stderr.getvalue())
        run.assert_not_called()
        mkdir.assert_not_called()

    def test_date_gate_checks_calendar_values_not_storage_identity(self):
        script = validate_r.build_script(Path("review-artifacts"))
        self.assertIn(validate_r.DATE_INDEX_CHECK, script)
        self.assertIn("all(as.numeric(actual) == as.numeric(expected))", script)
        self.assertIn("length(actual) == length(expected)", script)
        self.assertIn("!anyNA(actual) && !anyNA(expected)", script)
        for altered in (
            "double_dates + 1",
            "double_dates + 0.5",
            "rev(double_dates)",
            "double_dates[-1]",
            "double_dates[c(1, 1, 3)]",
            'structure(c(1, NA_real_, 3), class="Date")',
        ):
            self.assertIn(f"!same_date_index(integer_dates, {altered})", script)
        self.assertIn("same_date_index(idx, expected_dates)", validate_r.CHECKS[14])
        self.assertIn("same_date_index(row_dates, expected_dates)", validate_r.CHECKS[14])
        self.assertNotIn("identical(", validate_r.CHECKS[14])


if __name__ == "__main__":
    unittest.main()
