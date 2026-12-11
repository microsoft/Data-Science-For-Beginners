from pathlib import Path
import tempfile
import unittest

import nbformat
from nbclient.exceptions import CellExecutionError

from validate_notebooks import check_errors, execute, source_path


class NotebookSafetyTests(unittest.TestCase):
    def test_rejects_translation_and_traversal_sources(self):
        for path in ["translations/fr/notebook.ipynb", "../outside.ipynb",
                     "1-Introduction/translations/es/notebook.ipynb"]:
            with self.subTest(path=path), self.assertRaises(ValueError):
                source_path(path)

    def test_only_the_declared_teaching_error_is_accepted(self):
        notebook = nbformat.v4.new_notebook(cells=[
            nbformat.v4.new_code_cell(outputs=[
                nbformat.v4.new_output("error", ename="TypeError", evalue="example", traceback=[])
            ])
        ])
        check_errors(notebook, {"0": "TypeError"})
        with self.assertRaises(AssertionError):
            check_errors(notebook, {})
        with self.assertRaises(AssertionError):
            check_errors(notebook, {"0": "ValueError"})
        notebook.cells[0].outputs = []
        with self.assertRaises(AssertionError):
            check_errors(notebook, {"0": "TypeError"})

    def test_kernel_renders_inline_and_releases_working_directory(self):
        entry = {"path": "lesson/notebook.ipynb", "requires_plot": True}
        notebook = nbformat.v4.new_notebook(cells=[
            nbformat.v4.new_code_cell(
                "import matplotlib.pyplot as plt\nplt.plot([1, 2], [3, 4])\nplt.show()"
            )
        ])
        with tempfile.TemporaryDirectory() as directory:
            execute(notebook, entry, Path(directory))
        self.assertTrue(any(
            "image/png" in output.get("data", {})
            for output in notebook.cells[0].outputs
        ))

        notebook = nbformat.v4.new_notebook(cells=[
            nbformat.v4.new_code_cell("raise RuntimeError('deliberate test failure')")
        ])
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(CellExecutionError):
                execute(notebook, entry, Path(directory))


if __name__ == "__main__":
    unittest.main()
