"""Validate reviewed English notebooks without modifying the learner's checkout."""

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {"translations", "translated_images", "node_modules", ".git", "dist"}
SUPPORT_SUFFIXES = {
    ".csv", ".tsv", ".json", ".txt", ".html", ".png", ".jpg", ".jpeg",
    ".svg", ".xlsx", ".db", ".py", ".yml", ".yaml",
}


def source_path(relative):
    path = Path(relative)
    if path.is_absolute() or ".." in path.parts or EXCLUDED.intersection(path.parts):
        raise ValueError(f"Not an allowed English source path: {relative}")
    resolved = (ROOT / path).resolve()
    if not resolved.is_relative_to(ROOT):
        raise ValueError(f"Source escapes the repository: {relative}")
    return resolved


def copy_support(destination, notebooks):
    prefixes = sorted({Path(entry["path"]).parts[0] for entry in notebooks} | {"data"})
    tracked = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "--", *prefixes],
        cwd=ROOT, check=True, capture_output=True, encoding="utf-8",
    ).stdout.splitlines()
    for relative in dict.fromkeys(tracked):
        path = Path(relative)
        if EXCLUDED.intersection(path.parts) or path.suffix.lower() not in SUPPORT_SUFFIXES:
            continue
        source = source_path(relative)
        target = destination / path
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)


def check_errors(notebook, expected):
    observed = {}
    for index, cell in enumerate(notebook.cells):
        for output in cell.get("outputs", []):
            if output.output_type == "error":
                observed[str(index)] = output.ename
    if observed != expected:
        raise AssertionError(f"Expected teaching errors {expected}, observed {observed}")


def execute(notebook, entry, workspace):
    from jupyter_client import KernelManager
    from jupyter_client.kernelspec import KernelSpec, KernelSpecManager
    from nbclient import NotebookClient

    class CourseKernel(KernelSpecManager):
        def get_kernel_spec(self, kernel_name):
            if kernel_name != "python3":
                raise ValueError(f"Only the local Python kernel may run: {kernel_name}")
            return KernelSpec(
                argv=[sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"],
                display_name="Course validation", language="python",
                env={
                    "MPLBACKEND": "module://matplotlib_inline.backend_inline",
                    "PYTHONIOENCODING": "utf-8",
                    "COURSE_OUTPUT_DIR": str(cwd / "artifacts"),
                },
            )

    expected = entry.get("expected_errors", {})
    for index, cell in enumerate(notebook.cells):
        if cell.cell_type != "code":
            continue
        if re.search(r"(?m)^\s*(?:!|%pip\b|%conda\b|pip\s+install\b)", cell.source):
            raise ValueError(f"Unreviewed shell/install cell {index} in {entry['path']}")
        tags = cell.metadata.setdefault("tags", [])
        if "raises-exception" in tags and str(index) not in expected:
            raise ValueError(f"Unclassified error-tolerant cell {index} in {entry['path']}")
        if str(index) in expected and "raises-exception" not in tags:
            tags.append("raises-exception")
        cell.outputs = []
        cell.execution_count = None
    cwd = workspace / Path(entry["path"]).parent
    cwd.mkdir(parents=True, exist_ok=True)
    manager = KernelManager(kernel_name="python3", kernel_spec_manager=CourseKernel())
    client = NotebookClient(
        notebook, km=manager, timeout=entry.get("timeout", 180),
        resources={"metadata": {"path": str(cwd)}}, allow_errors=False,
    )
    try:
        client.execute()
    finally:
        if client.kc is not None:
            client.kc.stop_channels()
        if manager.has_kernel:
            manager.shutdown_kernel(now=True)
        manager.cleanup_resources()
    check_errors(notebook, expected)
    if entry.get("requires_plot"):
        has_plot = any(
            "image/png" in output.get("data", {})
            or "application/vnd.plotly.v1+json" in output.get("data", {})
            for cell in notebook.cells for output in cell.get("outputs", [])
        )
        if not has_plot:
            raise AssertionError(f"No rendered chart in {entry['path']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--execute", action="store_true", help="Run reviewed local Python assets.")
    parser.add_argument("--output-dir", type=Path, default=Path(tempfile.gettempdir()) / "dsfb-validation")
    parser.add_argument("--only", help="Limit to entries whose path contains this string.")
    parser.add_argument("--require-all", action="store_true", help="Fail if any reference remains blocked.")
    args = parser.parse_args()
    import nbformat

    manifest = json.loads((ROOT / "scripts" / "python-assets.json").read_text(encoding="utf-8"))
    entries = manifest["notebooks"]
    paths = [entry["path"] for entry in entries]
    if len(paths) != len(set(paths)):
        raise ValueError("Duplicate notebook in inventory")
    if args.only:
        entries = [entry for entry in entries if args.only in entry["path"]]
        if not entries:
            raise ValueError(f"No notebook matches {args.only!r}")
    output = args.output_dir.resolve()
    if output.is_relative_to(ROOT):
        raise ValueError("Choose an output directory outside the repository")
    output.mkdir(parents=True, exist_ok=True)
    results = []
    with tempfile.TemporaryDirectory(prefix="dsfb-notebooks-") as directory:
        workspace = Path(directory)
        copy_support(workspace, entries)
        for entry in entries:
            result = {"path": entry["path"], "role": entry["role"]}
            try:
                notebook = nbformat.read(source_path(entry["path"]), as_version=4)
                nbformat.validate(notebook)
                if entry["role"] in {"exercise", "starter"}:
                    if args.execute and entry.get("execute", False):
                        execute(notebook, entry, workspace)
                        target = output / entry["path"]
                        target.parent.mkdir(parents=True, exist_ok=True)
                        nbformat.write(notebook, target)
                    result.update(status="intentional exercise", detail=entry["reason"])
                    result["setup_executed"] = bool(args.execute and entry.get("execute", False))
                elif not entry.get("execute", False):
                    result.update(status="blocked", detail=entry["reason"])
                elif not args.execute:
                    result.update(status="structural pass", detail="Execution not requested.")
                else:
                    execute(notebook, entry, workspace)
                    target = output / entry["path"]
                    target.parent.mkdir(parents=True, exist_ok=True)
                    nbformat.write(notebook, target)
                    result.update(status="passed", detail="Fresh-kernel local execution completed.")
            except Exception as error:
                result.update(status="failed", detail=f"{type(error).__name__}: {error}")
                print(f"FAILED {entry['path']}: {error}", file=sys.stderr)
            results.append(result)
            print(f"{result['status']}: {entry['path']}")
    (output / "notebook-results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    failed = any(result["status"] == "failed" for result in results)
    blocked = any(result["status"] == "blocked" for result in results)
    return int(failed or (args.require_all and blocked))


if __name__ == "__main__":
    raise SystemExit(main())
