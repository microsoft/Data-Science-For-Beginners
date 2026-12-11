"""Regression gates for the English PR workflow's validation and privilege boundaries."""

import json
from pathlib import Path
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = ROOT / ".github" / "workflows" / "english-curriculum-validation.yml"


class EnglishWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # BaseLoader keeps GitHub's "on" key a string instead of YAML 1.1's boolean.
        cls.workflow = yaml.load(WORKFLOW.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)

    def test_pull_requests_have_read_only_permissions_and_no_credentials(self):
        self.assertEqual(set(self.workflow["on"]), {"pull_request"})
        self.assertEqual(self.workflow["permissions"], {"contents": "read"})
        serialized = json.dumps(self.workflow)
        self.assertNotRegex(serialized, r"\$\{\{\s*secrets\.")
        for job in self.workflow["jobs"].values():
            self.assertNotIn("environment", job, "Ordinary PRs must not enter a credentialed deployment environment")
            for value in job.get("permissions", {}).values():
                self.assertIn(value, {"read", "none"})
            for step in job["steps"]:
                self.assertNotRegex(step.get("uses", ""), r"(?i)(?:azure/login|azure/.*deploy)")
                self.assertNotRegex(step.get("run", ""), r"(?m)^\s*(?:az|azd|terraform)\s")

    def test_actions_are_immutable_and_checkouts_do_not_persist_tokens(self):
        for job in self.workflow["jobs"].values():
            for step in job["steps"]:
                if "uses" not in step:
                    continue
                self.assertRegex(step["uses"], r"^[^@\s]+@[0-9a-f]{40}$")
                if step["uses"].startswith("actions/checkout@"):
                    self.assertEqual(step.get("with", {}).get("persist-credentials"), "false")

    def test_added_markdown_and_browser_gates_run_in_existing_delivery_job(self):
        commands = [step.get("run", "") for step in self.workflow["jobs"]["delivery"]["steps"]]
        for command in [
            "npm run test:markdown", "npm run validate:markdown",
            "npm run test:browser-harness", "npm run test:browser",
            "npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser",
        ]:
            self.assertIn(command, commands)
        scripts = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["scripts"]
        self.assertEqual(scripts["validate:markdown"], "node scripts/markdown-quality.js")
        self.assertEqual(
            scripts["test:markdown"],
            "node --test scripts/markdown-quality.test.js .github/tests/markdown-math.test.js",
        )
        for command in commands:
            self.assertNotIn("--no-sandbox", command)
            self.assertNotIn("--disable-setuid-sandbox", command)
            if "lint" in command:
                self.assertNotIn("--fix", command)

    def test_workflow_syntax_tool_is_verified_before_execution(self):
        steps = self.workflow["jobs"]["delivery"]["steps"]
        syntax = next(step for step in steps if "sha256sum --check" in step.get("run", ""))
        command = syntax["run"]
        self.assertRegex(command, r"https://github\.com/rhysd/actionlint/releases/download/v\d+\.\d+\.\d+/")
        self.assertRegex(command, r"'[0-9a-f]{64}'")
        self.assertLess(command.index("sha256sum --check"), command.index("artifacts/actionlint/actionlint -color"))
        self.assertIn(".github/workflows/english-curriculum-validation.yml", command)
        self.assertNotIn("continue-on-error", syntax)
        self.assertNotRegex(command, r"\|\s*(?:sh|bash)\b")

    def test_english_catalog_exception_follows_translation_exclusion(self):
        paths = self.workflow["on"]["pull_request"]["paths"]
        self.assertGreater(
            paths.index("quiz-app/src/assets/translations/en/**"),
            paths.index("!**/translations/**"),
        )
        self.assertIn("!**/translated_images/**", paths)
        self.assertIn("scripts/**", paths)
        self.assertIn("*.md", paths)
        self.assertIn(".github/tests/**", paths)

    def test_optional_cosmos_profile_is_checked_without_running_live_validation(self):
        steps = self.workflow["jobs"]["azure-contract"]["steps"]
        commands = [step.get("run", "") for step in steps]
        installation = next(command for command in commands if "requirements-cosmos.txt" in command)
        self.assertIn("-r 5-Data-Science-In-Cloud/19-Azure/requirements.txt", installation)
        self.assertIn("-r 2-Working-With-Data/tests/requirements-cosmos.txt", installation)
        self.assertIn("python -m pip check", installation)
        self.assertIn(
            "python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v",
            commands,
        )
        self.assertNotIn("validate_cosmos.py", "\n".join(commands))
        self.assertNotIn("--allow-cloud", "\n".join(commands))

    def test_python_artifacts_remain_outside_the_checkout(self):
        steps = self.workflow["jobs"]["python"]["steps"]
        checkout = next(step for step in steps if step.get("uses", "").startswith("actions/checkout@"))
        self.assertEqual(checkout["with"]["path"], "curriculum")
        execution = next(step["run"] for step in steps if "validate_notebooks.py --execute" in step.get("run", ""))
        self.assertIn("--output-dir artifacts/notebooks", execution)
        self.assertIn("curriculum/scripts/validate_notebooks.py", execution)

    def test_real_spreadsheet_gate_is_required_in_one_locked_linux_profile(self):
        steps = self.workflow["jobs"]["python"]["steps"]
        spreadsheet = next(step for step in steps if "validate_spreadsheets.py" in step.get("run", ""))
        condition = "matrix.os == 'ubuntu-24.04' && matrix.python == '3.13' && matrix.pandas == 'locked'"
        self.assertEqual(spreadsheet.get("if"), condition)
        self.assertNotIn("continue-on-error", spreadsheet)
        self.assertNotIn("||", spreadsheet["run"])
        preparation = next(step for step in steps if "apt-get install" in step.get("run", ""))
        self.assertEqual(preparation.get("if"), condition)
        self.assertIn("libreoffice-calc poppler-utils", preparation["run"])
        evidence = next(step for step in steps if step.get("with", {}).get("name") == "spreadsheets-libreoffice")
        self.assertEqual(evidence.get("if"), f"always() && {condition}")
        self.assertEqual(evidence["with"]["path"], "curriculum/2-Working-With-Data/tests/artifacts/spreadsheets-*")


if __name__ == "__main__":
    unittest.main()
