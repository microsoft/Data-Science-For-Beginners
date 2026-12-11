"""Execute the lesson's own SQL and selected data-processing cells."""
import contextlib
import io
import json
import os
from pathlib import Path
import re
import sqlite3
import unittest
from unittest.mock import patch
import zipfile
import xml.etree.ElementTree as ET

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[2]
GROUP = ROOT / "2-Working-With-Data"


def notebook(name):
    return json.loads((GROUP / name).read_text(encoding="utf-8"))["cells"]


def run_cells(cells, indices, scope):
    with contextlib.redirect_stdout(io.StringIO()):
        for index in indices:
            exec("".join(cells[index]["source"]), scope)
    return scope


class SqlTests(unittest.TestCase):
    def test_readme_joins(self):
        text = (GROUP / "05-relational-databases" / "README.md").read_text(encoding="utf-8")
        queries = re.findall(r"```sql\n(.*?)```", text, re.S)
        with sqlite3.connect(":memory:") as connection:
            connection.executescript("""
                CREATE TABLE cities (city_id INTEGER PRIMARY KEY, city TEXT, country TEXT);
                CREATE TABLE rainfall (city_id INTEGER, year INTEGER, amount INTEGER);
                INSERT INTO cities VALUES (1,'Tokyo','Japan'),(2,'Atlanta','USA'),(3,'Auckland','New Zealand');
                INSERT INTO rainfall VALUES (1,2019,1874),(2,2019,1111),(3,2019,942),(1,2018,1);
            """)
            joined = [q for q in queries if "INNER JOIN" in q]
            self.assertEqual(len(joined), 2)
            self.assertEqual(len(connection.execute(joined[0]).fetchall()), 4)
            self.assertEqual(set(connection.execute(joined[1]).fetchall()),
                             {("Tokyo", 1874), ("Atlanta", 1111), ("Auckland", 942)})

    def test_airport_reference_queries(self):
        lesson = GROUP / "05-relational-databases"
        queries = re.findall(r"```sql\n(.*?)```", (lesson / "assignment.md").read_text(encoding="utf-8"), re.S)[0]
        uri = (lesson / "airports.db").as_uri() + "?mode=ro"
        with sqlite3.connect(uri, uri=True) as connection:
            self.assertEqual(connection.execute("PRAGMA integrity_check").fetchone()[0], "ok")
            results = [len(connection.execute(q).fetchall()) for q in queries.split(";") if q.strip()]
        self.assertEqual(results, [170, 16, 180, 6])


class PandasTests(unittest.TestCase):
    def test_group_mean_excludes_text(self):
        cells = notebook("07-python/notebook.ipynb")
        scope = run_cells(cells, (3, 13, 23, 26), {"pd": pd})
        result = eval("".join(cells[30]["source"]), scope)
        self.assertEqual(list(result.columns), ["A", "DivA"])
        self.assertAlmostEqual(result.loc[4, "A"], 19 / 3)
        self.assertEqual(scope["df"].groupby("LenB").size().sum(), 9)

    def test_copy_on_write_fills(self):
        cells = notebook("08-data-preparation/notebook.ipynb")
        with pd.option_context("mode.copy_on_write", True):
            scope = run_cells(cells, (68, 72, 76, 80, 83, 87), {"pd": pd, "np": np})
        self.assertEqual(scope["fill_with_mode"].iloc[1, 2], "True")
        self.assertEqual(scope["fill_with_mean"].iloc[2, 0], 0)
        self.assertEqual(scope["fill_with_median"].iloc[2, 1], 4)

    def test_normalization_flags_without_losing_people(self):
        cells = notebook("08-data-preparation/notebook.ipynb")
        scope = run_cells(cells, (133, 149, 155), {"pd": pd, "np": np})
        clean = scope["final_cleaned_data"]
        self.assertEqual(len(clean), 12)
        self.assertEqual(clean.customer_id.nunique(), 12)
        self.assertEqual((clean.name_normalized == "john smith").sum(), 3)
        self.assertEqual(clean.possible_duplicate_name.sum(), 7)
        self.assertEqual(clean.age.isna().sum(), 2)
        self.assertIn("# TODO:", "".join(cells[157]["source"]))

    def test_explicit_expected_error(self):
        cells = notebook("08-data-preparation/notebook.ipynb")
        scope = run_cells(cells, (24,), {"np": np})
        with self.assertRaises(TypeError):
            run_cells(cells, (26,), scope)
        self.assertEqual(cells[26]["metadata"]["tags"], ["raises-exception"])

    def test_synthetic_papers_boundaries_and_cooccurrences(self):
        cells = notebook("07-python/notebook-papers.ipynb")
        with patch.dict(os.environ, {}, clear=False):
            os.environ.pop("CORD19_METADATA", None)
            scope = run_cells(cells, (3, 8, 23), {"pd": pd, "np": np})
        frame, matrix = scope["df"], scope["m"]
        self.assertEqual(frame.shape[0], 8)
        self.assertEqual(frame.loc[0, "hydroxychloroquine"], 1)
        self.assertEqual(frame.loc[0, "chloroquine"], 0)
        self.assertEqual(frame.loc[1, "chloroquine"], 1)
        self.assertEqual(frame.loc[7, scope["medications"]].sum(), 0)
        self.assertEqual(matrix.shape, (11, 7))
        self.assertEqual(matrix.sum(), 20)
        self.assertTrue((matrix >= 0).all())

    def test_covid_local_aggregation_and_zero_window(self):
        cells = notebook("07-python/notebook-covidspread.ipynb")
        old = Path.cwd()
        try:
            os.chdir(GROUP / "07-python")
            scope = run_cells(cells, (3, 5, 7, 13, 19, 28, 30), {"pd": pd, "np": np})
        finally:
            os.chdir(old)
        frame = scope["df"]
        self.assertTrue(frame.index.is_monotonic_increasing)
        self.assertEqual(frame.shape[1], 3)
        self.assertFalse({"Lat", "Long"} & set(scope["infected"].columns))
        definition = "def four_day_ratio" + "".join(cells[33]["source"]).split("def four_day_ratio", 1)[1].split("\ndf['growth_ratio']", 1)[0]
        exec(definition, scope)
        ratio = scope["four_day_ratio"]
        self.assertTrue(np.isnan(ratio(np.zeros(8))))
        self.assertTrue(np.isnan(ratio(np.array([1, 1, 1, 1, -1, 2, 2, 2]))))
        self.assertEqual(ratio(np.array([1, 1, 1, 1, 2, 2, 2, 2])), 2)


class LocalAssetTests(unittest.TestCase):
    def test_document_fixtures_and_workbooks(self):
        lesson = GROUP / "06-non-relational"
        people = json.loads((lesson / "PersonsData.json").read_text(encoding="utf-8"))
        tweets = json.loads((lesson / "TwitterData.json").read_text(encoding="utf-8"))
        self.assertEqual(len(people), 6)
        self.assertEqual(sum(p["age"] < 40 for p in people), 4)
        self.assertEqual(len(tweets), 10)
        self.assertEqual(sum("Microsoft" in t["text"] for t in tweets), 6)
        for name in ("InventoryExample.xltm", "CocaColaCo.xlsx"):
            with zipfile.ZipFile(lesson / name) as archive:
                self.assertIsNone(archive.testzip())
        self.assertEqual(pd.read_csv(ROOT / "data" / "form.csv").shape, (10, 3))

    def test_spreadsheet_reference_arithmetic(self):
        ns = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
        path = GROUP / "06-non-relational" / "CocaColaCo.xlsx"
        with zipfile.ZipFile(path) as archive:
            sheet = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))
        values = {}
        for cell in sheet.findall(".//s:c", ns):
            value = cell.find("s:v", ns)
            if value is not None and cell.get("t") != "s":
                values[cell.attrib["r"]] = float(value.text)
        profits = [values[f"{column}4"] - values[f"{column}5"] for column in "CDEFGHIJKL"]
        self.assertEqual(profits[-4:], [26812, 25398, 22155, 20086])
        self.assertAlmostEqual(sum(profits) / 10, 25061.2)


if __name__ == "__main__":
    unittest.main()
