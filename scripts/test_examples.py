"""Run the introductory scripts as a learner would, including redirected output."""

import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ExampleTests(unittest.TestCase):
    def test_study_guide_calculations_and_empty_input(self):
        guide = (ROOT / "study_guide.md").read_text(encoding="utf-8")
        snippets = re.findall(r"^```python\n(.*?)^```$", guide, re.MULTILINE | re.DOTALL)
        self.assertEqual(len(snippets), 3)
        expected = ["3", "Mean mass: 33.3 g", "Mean mass: 33.3 g"]
        checks = (
            "\nimport unittest\n"
            "check = unittest.TestCase()\n"
            "check.assertEqual(mean_mass([20, 35, 45, 100]), 50)\n"
            "check.assertEqual(mean_mass([0]), 0)\n"
            "check.assertAlmostEqual(mean_mass([45, 20, 35]), 100 / 3)\n"
            "with check.assertRaisesRegex(ValueError, 'at least one mass'):\n"
            "    mean_mass([])\n"
        )
        with tempfile.TemporaryDirectory() as temporary:
            for index, (snippet, output) in enumerate(zip(snippets, expected)):
                with self.subTest(step=index + 1):
                    result = subprocess.run(
                        [sys.executable, "-c", snippet + (checks if index == 2 else "")],
                        cwd=temporary,
                        capture_output=True,
                        encoding="utf-8",
                        timeout=15,
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(result.stdout.strip(), output)

    def run_example(self, name, cwd, *arguments, input_text=None):
        env = dict(os.environ, MPLBACKEND="Agg")
        env.pop("PYTHONIOENCODING", None)
        env.pop("PYTHONUTF8", None)
        result = subprocess.run(
            [sys.executable, str(ROOT / "examples" / name), *map(str, arguments)],
            cwd=cwd,
            env=env,
            input=input_text,
            capture_output=True,
            encoding="utf-8",
            timeout=90,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_analysis_from_root_and_unrelated_directory(self):
        with tempfile.TemporaryDirectory() as temporary:
            for cwd in [ROOT, ROOT / "examples", Path(temporary)]:
                with self.subTest(cwd=cwd):
                    hello = self.run_example("01_hello_world_data_science.py", cwd)
                    self.assertIn("Average score: 87.60", hello)
                    self.assertIn("Diana with a score of 95", hello)
                    loading = self.run_example("02_loading_data.py", cwd)
                    self.assertIn("443 rows", loading)
                    self.assertIn("13 columns", loading)
                    analysis = self.run_example("03_simple_analysis.py", cwd)
                    self.assertIn("Answer: ND", analysis)
                    self.assertIn("33,120,000 pounds", analysis)

    def test_plots_and_interactive_workflow(self):
        from PIL import Image

        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "charts"
            self.run_example(
                "04_basic_visualization.py", ROOT, "--output-dir", output
            )
            birds = self.run_example(
                "05_real_world_example.py", temporary,
                "--no-pause", "--output-dir", output,
            )
            self.assertIn("Mute swan (14,300.0 g)", birds)
            self.assertIn("Bald eagle (2,300.0 mm)", birds)
            self.assertIn("threatened species (VU, EN, CR)", birds)
            self.assertIn("Near Threatened (NT) is a separate category", birds)
            expected = {
                "bar_chart_example.png", "line_plot_example.png",
                "pie_chart_example.png", "comparison_plot_example.png",
                "birds_top_categories.png", "birds_wingspan_distribution.png",
            }
            self.assertEqual({p.name for p in output.iterdir()}, expected)
            for name in expected:
                with self.subTest(image=name), Image.open(output / name) as image:
                    image.verify()
                with Image.open(output / name) as image:
                    self.assertGreater(image.width, 100)
                    self.assertGreater(image.height, 100)
                    self.assertIsNotNone(image.convert("RGB").getbbox())
            interactive = self.run_example(
                "05_real_world_example.py", ROOT / "examples",
                "--output-dir", output, input_text="\n",
            )
            self.assertIn("Press Enter to continue...", interactive)


if __name__ == "__main__":
    unittest.main()
