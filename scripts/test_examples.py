import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parent.parent


class ExamplePathTests(unittest.TestCase):
    def test_tabular_examples_do_not_depend_on_the_working_directory(self):
        environment = dict(os.environ, PYTHONIOENCODING="utf-8")
        with tempfile.TemporaryDirectory() as unrelated_directory:
            for name in ("02_loading_data.py", "03_simple_analysis.py"):
                outputs = []
                for directory in (ROOT / "examples", ROOT, unrelated_directory):
                    with self.subTest(script=name, working_directory=str(directory)):
                        result = subprocess.run(
                            [sys.executable, str(ROOT / "examples" / name)],
                            cwd=directory,
                            env=environment,
                            capture_output=True,
                            text=True,
                            encoding="utf-8",
                            timeout=30,
                        )
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertTrue(result.stdout.strip())
                        outputs.append(result.stdout)
                self.assertEqual(outputs[0], outputs[1])
                self.assertEqual(outputs[0], outputs[2])


if __name__ == "__main__":
    unittest.main()
