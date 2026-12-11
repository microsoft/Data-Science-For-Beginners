"""Focused regression checks for the English introductory notebook examples."""
import contextlib
import io
import json
import os
from pathlib import Path
import unittest

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[2]
LESSON = ROOT / "1-Introduction" / "04-stats-and-probability"


def cells(path):
    return json.loads(path.read_text(encoding="utf-8"))["cells"]


class StatisticsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        source = cells(LESSON / "notebook.ipynb")
        cls.scope = {"pd": pd, "np": np}
        previous = Path.cwd()
        try:
            os.chdir(LESSON)
            for index in (7, 26, 32, 50):
                with contextlib.redirect_stdout(io.StringIO()):
                    exec("".join(source[index]["source"]), cls.scope)
        finally:
            os.chdir(previous)

    def test_column_mapping_and_missing_weight(self):
        frame = self.scope["df"]
        self.assertAlmostEqual(frame.Height.mean(), 73.697292, places=5)
        self.assertAlmostEqual(frame.Weight.mean(), 201.689255, places=5)
        self.assertEqual(frame.Weight.isna().sum(), 1)
        self.assertEqual(len(self.scope["complete"]), 1033)
        self.assertAlmostEqual(frame[["Height", "Weight"]].corr().iloc[0, 1], 0.531886, places=5)

    def test_welch_groups_and_interval(self):
        self.assertAlmostEqual(float(self.scope["tval"][0]), 7.6539, places=4)
        self.assertAlmostEqual(float(self.scope["pval"][0]) / 9.137321189738925e-12, 1, places=6)
        mean, margin = self.scope["mean_confidence_interval"](self.scope["df"].Weight.dropna())
        self.assertAlmostEqual(mean, 201.689255, places=5)
        self.assertAlmostEqual(margin, 1.281595, places=5)

    def test_diabetes_reference_and_student_blanks(self):
        frame = pd.read_csv(ROOT / "data" / "diabetes.tsv", sep="\t")
        self.assertEqual(frame.shape, (442, 11))
        self.assertTrue(np.isfinite(frame.corr()).all().all())
        reference = cells(LESSON / "solution" / "assignment.ipynb")
        scope = {"df": frame}
        with contextlib.redirect_stdout(io.StringIO()):
            exec("".join(reference[16]["source"]), scope)
        self.assertAlmostEqual(float(scope["pval"][0]), 0.3674449793, places=8)
        student = cells(LESSON / "assignment.ipynb")
        for index in (3, 5, 7):
            self.assertEqual("".join(student[index]["source"]).strip(), "")


if __name__ == "__main__":
    unittest.main()
