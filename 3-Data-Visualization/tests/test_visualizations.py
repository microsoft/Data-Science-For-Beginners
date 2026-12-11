"""Execute English reference notebooks and lesson examples without installing packages."""

import contextlib
import json
import os
from pathlib import Path
import re
import unittest
from unittest.mock import patch

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


MODULE = Path(__file__).resolve().parents[1]
ARTIFACTS = MODULE / "artifacts" / "python"
LESSONS = (
    "09-visualization-quantities",
    "10-visualization-distributions",
    "11-visualization-proportions",
    "12-visualization-relationships",
)


@contextlib.contextmanager
def working_directory(path):
    previous = Path.cwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(previous)


class VisualizationTests(unittest.TestCase):
    def execute(self, path, cells):
        namespace = {"__name__": "__main__", "_rendered_figures": []}
        destination = ARTIFACTS / path.relative_to(MODULE).parent / path.stem
        destination.mkdir(parents=True, exist_ok=True)
        plot_count = 0
        with working_directory(path.parent), plt.rc_context(), patch.object(plt, "show"):
            try:
                for index, source in enumerate(cells):
                    self.assertNotRegex(source, r"(?m)^\s*(?:!|%pip|pip install)")
                    exec(compile(source, f"{path.name}:cell-{index}", "exec"), namespace)
                    for number in plt.get_fignums():
                        figure = plt.figure(number)
                        self.assertTrue(figure.axes, f"No axes in {path}, cell {index}")
                        self.assertTrue(any(ax.lines or ax.patches or ax.collections for ax in figure.axes))
                        target = destination / f"cell-{index:02d}-{number}.png"
                        figure.savefig(target, dpi=80, bbox_inches="tight")
                        self.assertGreater(target.stat().st_size, 1000)
                        namespace["_rendered_figures"].append(figure)
                        plot_count += 1
                    plt.close("all")
            finally:
                plt.close("all")
        self.assertGreater(plot_count, 0, path)
        return namespace

    def check_results(self, lesson, scope):
        if lesson.startswith("09"):
            birds = scope["birds"]
            self.assertEqual(birds.shape, (443, 13))
            self.assertEqual(scope["category_count"].sum(), 443)
            self.assertEqual(scope["category_count"]["Ducks/Geese/Waterfowl"], 45)
            self.assertEqual(birds.loc[birds.MaxWingspan.idxmax(), "Name"], "Bald eagle")
        elif lesson.startswith("10"):
            birds = scope["birds"]
            subset = scope["filteredBirds"]
            self.assertEqual(len(birds), 443)
            self.assertEqual(len(subset), 193)
            self.assertEqual(subset.ConservationStatus.value_counts().to_dict(),
                             {"LC": 179, "NT": 10, "VU": 3, "EN": 1})
            histograms = [figure.axes[0] for figure in scope["_rendered_figures"]
                          if figure.axes[0].get_xlabel() == "Maximum body mass (g)"
                          and figure.axes[0].get_ylabel() == "Number of species"]
            self.assertEqual([len(ax.patches) for ax in histograms], [10, 30, 40])
            self.assertEqual([sum(bar.get_height() for bar in ax.patches) for ax in histograms],
                             [443, 443, 193])
            self.assertEqual(scope["hist"][0].sum(), 193)
            self.assertTrue(np.isfinite(scope["hist"][0]).all())
            self.assertEqual(len(scope["edges"]), 21)
            self.assertEqual(scope["counts"][-1].sum(), 193)  # Matplotlib returns cumulative stacked counts.
            self.assertEqual(scope["patches"][0][0].axes.get_ylabel(), "Number of species")
            self.assertEqual(set(scope["kde_birds"].ConservationStatus), {"LC", "NT"})
        elif lesson.startswith("11"):
            self.assertEqual(scope["mushrooms"].shape, (8124, 23))
            self.assertEqual(scope["edibleclass"]["population"].to_dict(),
                             {"Edible": 4208, "Poisonous": 3916})
            self.assertEqual(scope["habitat"]["class"].sum(), 8124)
            self.assertEqual(scope["capcolor"]["class"].sum(), 8124)
            self.assertEqual(scope["waffle_counts"].sum(), 1000)
            self.assertTrue((abs(scope["waffle_counts"] - scope["quotas"]) < 1).all())
            self.assertEqual(list(scope["waffle_counts"].index), list(scope["capcolor"].index))
            pie_wedges = scope["_rendered_figures"][0].axes[0].patches
            self.assertEqual([wedge.get_label() for wedge in pie_wedges], ["Edible", "Poisonous"])
        elif lesson.startswith("12"):
            honey, annual = scope["honey"], scope["annual"]
            self.assertEqual(honey.shape, (626, 8))
            self.assertEqual(honey.state.nunique(), 44)
            self.assertFalse(honey.duplicated(["state", "year"]).any())
            self.assertEqual(annual.year.tolist(), list(range(1998, 2013)))
            self.assertEqual(annual.totalprod.sum(), honey.totalprod.sum())
            first = annual.set_index("year").loc[1998]
            self.assertEqual(first.totalprod, 219519000)
            self.assertEqual(first.numcol, 2621000)
            self.assertAlmostEqual(first.mean_price, honey.loc[honey.year == 1998, "priceperlb"].mean())
            np.testing.assert_allclose(annual.yieldpercol, annual.totalprod / annual.numcol)
            ax = scope["ax"]
            np.testing.assert_allclose(ax.lines[0].get_ydata(), annual.numcol)
            np.testing.assert_allclose(scope["ax2"].lines[0].get_ydata(), annual.yieldpercol)
            self.assertEqual(len(ax.collections), 0)  # No implicit confidence interval.
            self.assertEqual(len(scope["ax2"].collections), 0)

    def test_reference_notebooks(self):
        for lesson in LESSONS:
            with self.subTest(lesson=lesson):
                path = MODULE / lesson / "solution" / "notebook.ipynb"
                notebook = json.loads(path.read_text(encoding="utf-8"))
                cells = ["".join(cell["source"]) for cell in notebook["cells"] if cell["cell_type"] == "code"]
                self.check_results(lesson, self.execute(path, cells))

    def test_python_readme_examples(self):
        for lesson in LESSONS:
            with self.subTest(lesson=lesson):
                path = MODULE / lesson / "README.md"
                cells = re.findall(r"```python\s*\n(.*?)```", path.read_text(encoding="utf-8"), re.S)
                self.check_results(lesson, self.execute(path, cells))

    def test_correlation_heatmap(self):
        path = MODULE / "13-meaningful-visualizations" / "correlation-analysis.ipynb"
        notebook = json.loads(path.read_text(encoding="utf-8"))
        cells = ["".join(cell["source"]) for cell in notebook["cells"] if cell["cell_type"] == "code"]
        scope = self.execute(path, cells)
        correlation = scope["corr"]
        self.assertEqual(correlation.shape, (4, 4))
        self.assertEqual(list(correlation.columns), ["Math", "Physics", "Chemistry", "Biology"])
        self.assertTrue(np.isfinite(correlation).all().all())
        np.testing.assert_allclose(correlation, correlation.T)
        np.testing.assert_allclose(np.diag(correlation), 1)
        self.assertTrue((abs(correlation) <= 1).all().all())
        heatmap = scope["_rendered_figures"][0].axes[0]
        self.assertEqual([label.get_text() for label in heatmap.get_xticklabels()],
                         list(correlation.columns))

    def test_starters_remain_exercises(self):
        for lesson in LESSONS:
            notebook = json.loads((MODULE / lesson / "notebook.ipynb").read_text(encoding="utf-8"))
            self.assertFalse(any(cell["cell_type"] == "code" for cell in notebook["cells"]))


if __name__ == "__main__":
    unittest.main()
