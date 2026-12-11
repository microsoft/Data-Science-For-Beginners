"""Recalculate disposable workbook copies with LibreOffice, then render charts.

Python stdlib only. Requires LibreOffice Calc and Poppler (pdftotext/pdftoppm).
This is a headless Calc compatibility test, not an Excel UI test.
"""

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import uuid
import xml.etree.ElementTree as ET
import zipfile


ROOT = Path(__file__).resolve().parents[2]
SODA = ROOT / "2-Working-With-Data/06-non-relational/CocaColaCo.xlsx"
CHARTS = ROOT / (
    "4-Data-Science-Lifecycle/16-communication/"
    "data-communication-emerson-presentation-graphic.xlsx"
)
S = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
C = "http://schemas.openxmlformats.org/drawingml/2006/chart"
NS = {"s": S, "c": C}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def update_cell(sheet, address, *, formula=None, value=None):
    cell = sheet.find(f".//s:c[@r='{address}']", NS)
    if cell is None:
        row_number = "".join(filter(str.isdigit, address))
        data = sheet.find("s:sheetData", NS)
        row = data.find(f"s:row[@r='{row_number}']", NS)
        if row is None:
            row = ET.SubElement(data, f"{{{S}}}row", r=row_number)
        cell = ET.SubElement(row, f"{{{S}}}c", r=address)
    cell.attrib.pop("t", None)
    for child in list(cell):
        cell.remove(child)
    if formula is not None:
        ET.SubElement(cell, f"{{{S}}}f").text = formula
    elif value is not None:
        ET.SubElement(cell, f"{{{S}}}v").text = str(value)


def prepare(source, destination, kind, perturbed=False):
    """Write formulas without cached answers; the external engine must solve them."""
    with zipfile.ZipFile(source) as incoming, zipfile.ZipFile(
        destination, "w", zipfile.ZIP_DEFLATED
    ) as outgoing:
        for entry in incoming.infolist():
            contents = incoming.read(entry.filename)
            if entry.filename == "xl/worksheets/sheet1.xml":
                sheet = ET.fromstring(contents)
                if kind == "soda":
                    for column in "IJKL":
                        update_cell(sheet, f"{column}6", formula=f"{column}4-{column}5")
                    update_cell(sheet, "C8", formula="AVERAGE(C6:L6)")
                    update_cell(sheet, "C9", formula="SUM(C6:L6)/10")
                    if perturbed:
                        update_cell(sheet, "I4", value=45294)
                elif perturbed:
                    update_cell(sheet, "D11", value=200)
                    update_cell(sheet, "P12", value=160)
                for cell in sheet.findall(".//s:c[s:f]", NS):
                    for cached in cell.findall("s:v", NS):
                        cell.remove(cached)
                contents = ET.tostring(sheet, encoding="utf-8", xml_declaration=True)
            elif entry.filename == "xl/workbook.xml":
                book = ET.fromstring(contents)
                calc = book.find("s:calcPr", NS)
                if calc is None:
                    calc = ET.SubElement(book, f"{{{S}}}calcPr")
                calc.attrib.update(
                    calcMode="auto", fullCalcOnLoad="1", forceFullCalc="1"
                )
                contents = ET.tostring(book, encoding="utf-8", xml_declaration=True)
            elif entry.filename.startswith("xl/charts/chart") and entry.filename.endswith(".xml"):
                chart = ET.fromstring(contents)
                for reference in chart.findall(".//c:numRef", NS):
                    for cached in reference.findall("c:numCache", NS):
                        reference.remove(cached)
                contents = ET.tostring(chart, encoding="utf-8", xml_declaration=True)
            outgoing.writestr(entry, contents)


def verify_soda(path, perturbed=False):
    with zipfile.ZipFile(path) as workbook:
        sheet = ET.fromstring(workbook.read("xl/worksheets/sheet1.xml"))
    expected = dict(zip(("I6", "J6", "K6", "L6"), (26812, 25398, 22155, 20086)))
    expected.update(C8=25061.2, C9=25061.2)
    if perturbed:
        expected["I6"] += 1000
        expected["C8"] += 100
        expected["C9"] += 100
    for address, answer in expected.items():
        cell = sheet.find(f".//s:c[@r='{address}']", NS)
        if cell is None or cell.find("s:f", NS) is None:
            raise AssertionError(f"{path.name}: {address} must retain its formula")
        cached = cell.find("s:v", NS)
        if cached is None or cached.text is None or cell.get("t") == "e":
            raise AssertionError(f"{path.name}: {address} has no recalculated numeric result")
        if not math.isclose(float(cached.text), answer, rel_tol=0, abs_tol=1e-8):
            raise AssertionError(f"{path.name}: {address} != {answer}")
    return expected


def verify_charts(path, perturbed=False):
    expected = {
        "Sheet1!$D$11:$D$12": [200 if perturbed else 142, 100],
        "Sheet1!$P$12:$P$15": [160 if perturbed else 132, 100, 50, 25],
        "Sheet1!$Q$12:$Q$15": [25, 50, 75, 100],
    }
    found = {}
    with zipfile.ZipFile(path) as workbook:
        parts = [
            name for name in workbook.namelist()
            if name.startswith("xl/charts/chart") and name.endswith(".xml")
        ]
        if len(parts) != 2:
            raise AssertionError("The communication workbook must retain both charts")
        for part in parts:
            chart = ET.fromstring(workbook.read(part))
            for reference in chart.findall(".//c:numRef", NS):
                formula = reference.findtext("c:f", default="", namespaces=NS).replace("'", "")
                points = reference.findall("c:numCache/c:pt", NS)
                points.sort(key=lambda point: int(point.get("idx")))
                found[formula] = [float(point.findtext("c:v", namespaces=NS)) for point in points]
    for reference, values in expected.items():
        if found.get(reference) != values:
            raise AssertionError(f"{path.name}: stale/missing chart series {reference}")
    return expected


def run(command, environment, timeout=120):
    result = subprocess.run(
        command, check=True, capture_output=True, text=True,
        encoding="utf-8", errors="replace", timeout=timeout, env=environment,
    )
    return result.stdout.strip()


def verify_rendered_charts(pdf, text_tool, image_tool, environment):
    # Layout extraction interleaves chart titles with worksheet cells covered by
    # the charts. Content-stream order keeps the visible chart labels together.
    text = run([text_tool, "-raw", str(pdf), "-"], environment)
    pdf.with_suffix(".txt").write_text(text, encoding="utf-8")
    run([image_tool, "-f", "1", "-singlefile", "-scale-to", "1600", "-png",
         str(pdf), str(pdf.with_suffix(""))], environment)
    normalized = " ".join(text.split())
    for label in (
        "Complaints over the Weekend",
        "Ratings Based on Response Time to Complaints",
        "1-2 Stars", "3+ Stars",
    ):
        if label not in normalized:
            raise AssertionError(f"Rendered chart PDF is missing {label!r}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--artifacts", type=Path, default=Path(__file__).parent / "artifacts")
    parser.add_argument("--soffice", help="Path to an existing LibreOffice executable")
    args = parser.parse_args(argv)
    office = args.soffice or shutil.which("libreoffice") or shutil.which("soffice")
    text_tool, image_tool = shutil.which("pdftotext"), shutil.which("pdftoppm")
    if not office or not text_tool or not image_tool:
        print("BLOCKED: install LibreOffice Calc and Poppler (pdftotext, pdftoppm).")
        return 2

    directory = args.artifacts.resolve() / f"spreadsheets-{uuid.uuid4().hex[:12]}"
    inputs, outputs, profile = (directory / name for name in ("input", "output", "profile"))
    for path in (inputs, outputs, profile, directory / "tmp"):
        path.mkdir(parents=True)
    environment = dict(os.environ, TMPDIR=str(directory / "tmp"),
                       TMP=str(directory / "tmp"), TEMP=str(directory / "tmp"))
    sources = {source: digest(source) for source in (SODA, CHARTS)}
    report = {"engine": "LibreOffice Calc (headless; not Excel UI)", "status": "failed"}
    command = [office, f"-env:UserInstallation={profile.as_uri()}", "--headless"]
    try:
        report["version"] = run([office, "--version"], environment)
        cases = {}
        for kind, source, check in (
            ("soda", SODA, verify_soda), ("communication", CHARTS, verify_charts)
        ):
            for perturbed in (False, True):
                name = f"{kind}-{'changed' if perturbed else 'baseline'}.xlsx"
                prepare(source, inputs / name, kind, perturbed)
                run(command + [
                    "--convert-to", "xlsx:Calc MS Excel 2007 XML",
                    "--outdir", str(outputs), str(inputs / name),
                ], environment)
                if not (outputs / name).is_file():
                    raise AssertionError(f"LibreOffice did not produce {name}")
                cases[name] = check(outputs / name, perturbed)
        report["recalculation_and_chart_series"] = cases
        workbook = outputs / "communication-baseline.xlsx"
        run(command + [
            "--convert-to", 'pdf:calc_pdf_Export:{"SinglePageSheets":{"type":"boolean","value":"true"}}',
            "--outdir", str(outputs), str(workbook),
        ], environment)
        pdf = workbook.with_suffix(".pdf")
        if not pdf.is_file() or pdf.stat().st_size < 1000:
            raise AssertionError("LibreOffice did not render the chart workbook PDF")
        verify_rendered_charts(pdf, text_tool, image_tool, environment)
        report["rendered_chart_pdf"] = pdf.name
        report["status"] = "passed"
    except (AssertionError, OSError, subprocess.SubprocessError, ValueError) as error:
        report["error"] = str(error)
    finally:
        report["sources_unchanged"] = all(digest(path) == old for path, old in sources.items())
        if not report["sources_unchanged"]:
            report["status"] = "failed"
        (directory / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    print(f"Artifacts: {directory}")
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
