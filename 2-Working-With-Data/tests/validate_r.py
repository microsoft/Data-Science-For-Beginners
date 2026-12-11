"""Install-free execution gate for the English lesson 07 R notebook."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import uuid


GROUP = Path(__file__).resolve().parents[1]
NOTEBOOK = GROUP / "07-python" / "R" / "notebook.ipynb"
PACKAGES = ("dplyr", "ggplot2", "lubridate", "xts", "stringr", "repr")
PLOT_CELLS = (11, 15, 18, 47, 48)
DATE_INDEX_CHECK = """
# Date storage can be integer or double: base R explicitly warns against
# identical() on Date objects (library/base/html/Dates.html).
same_date_index <- function(actual, expected) {
    inherits(actual, "Date") && inherits(expected, "Date") &&
        length(actual) == length(expected) &&
        !anyNA(actual) && !anyNA(expected) &&
        all(as.numeric(actual) == as.numeric(expected))
}
integer_dates <- structure(1:3, class="Date")
double_dates <- structure(as.double(1:3), class="Date")
stopifnot(
    same_date_index(integer_dates, double_dates),
    !same_date_index(integer_dates, double_dates + 1),
    !same_date_index(integer_dates, double_dates + 0.5),
    !same_date_index(integer_dates, rev(double_dates)),
    !same_date_index(integer_dates, double_dates[-1]),
    !same_date_index(integer_dates, double_dates[c(1, 1, 3)]),
    !same_date_index(integer_dates, structure(c(1, NA_real_, 3), class="Date")),
    !same_date_index(as.numeric(integer_dates), double_dates)
)
"""
CHECKS = {
    13: """
stopifnot(length(idx) == 366L, nrow(additional_items) == 52L,
          all(as.integer(format(additional_items$date, "%u")) == 7L),
          sum(is.na(total$total)) == 314L)
""",
    14: """
expected_dates <- seq(base::as.Date("2020-01-01"), base::as.Date("2020-12-31"), by="day")
row_dates <- base::as.Date(rownames(total))
cat("Date storage modes: row_dates=", typeof(row_dates), ", idx=", typeof(idx), "\\n", sep="")
stopifnot(nrow(total) == 366L, !anyNA(total),
          same_date_index(idx, expected_dates),
          same_date_index(row_dates, expected_dates),
          isTRUE(all.equal(sum(total$total - sales), 520)))
""",
    18: """
expected_monthly <- as.numeric(tapply(total$total, format(idx, "%Y-%m"), mean))
stopifnot(nrow(monthly_df) == 12L, all(is.finite(monthly_df$total)),
          isTRUE(all.equal(monthly_df$total, expected_monthly)))
""",
    42: """
stopifnot(nrow(df) == 9L, identical(df$A, 1:9),
          identical(as.integer(df1$LenB), c(1L, 2L, 3L, 4L, 6L)),
          isTRUE(all.equal(df1$a, c(1, 3, 5, 19/3, 6))),
          identical(as.integer(df2$count), c(1L, 1L, 2L, 3L, 2L)),
          sum(df2$count) == nrow(df), abs(sum(df$DivA)) < 1e-10)
""",
}


def build_script(output_dir):
    """Keep notebook cells unchanged; add bounded checks between cells."""
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    if notebook["metadata"]["kernelspec"]["language"].lower() != "r":
        raise ValueError("The reviewed notebook must use R.")
    lines = [
        "options(warn = 1)",
        DATE_INDEX_CHECK,
        "required <- c(" + ", ".join(json.dumps(p) for p in PACKAGES) + ")",
        'missing <- required[!vapply(required, requireNamespace, logical(1), quietly = TRUE)]',
        'if (length(missing)) { message("BLOCKED: missing R packages: ", paste(missing, collapse=", ")); quit(status=2L) }',
        "lesson <- new.env(parent = globalenv())",
        "ggplot_count <- 0L",
    ]
    for index, cell in enumerate(notebook["cells"]):
        if cell["cell_type"] != "code":
            continue
        code = "".join(cell["source"])
        if re.search(r"\b(?:install\.packages|download\.file|system2?)\s*\(", code):
            raise ValueError(f"Unreviewed installation/network/shell operation in cell {index}")
        lines.append(f"# Notebook cell {index} (zero-based)")
        if index in PLOT_CELLS:
            target = output_dir / f"cell-{index}.pdf"
            lines.append(f"pdf({json.dumps(str(target))}, width=10, height=6)")
        lines.extend([
            f"expressions <- parse(text={json.dumps(code, ensure_ascii=False)})",
            "for (expression in expressions) {",
            "  result <- withVisible(eval(expression, envir=lesson))",
            '  if (result$visible && inherits(result$value, "ggplot")) {',
            "    built <- ggplot2::ggplot_build(result$value)",
            "    stopifnot(length(built$data) > 0L, nrow(built$data[[1]]) > 0L, all(is.finite(built$data[[1]]$y)))",
            f"    expected_y <- switch({json.dumps(str(index))}, `11`=lesson$sales, `15`=lesson$total$total, `18`=lesson$monthly_df$total)",
            "    stopifnot(!is.null(expected_y), isTRUE(all.equal(as.numeric(built$data[[1]]$y), as.numeric(expected_y))))",
            "    print(result$value)",
            "    ggplot_count <- ggplot_count + 1L",
            "  }",
            "}",
        ])
        if index in PLOT_CELLS:
            lines.append("invisible(dev.off())")
        if index in CHECKS:
            lines.append(f"eval(parse(text={json.dumps(CHECKS[index])}), envir=lesson)")
    lines.extend(["stopifnot(ggplot_count == 3L)", 'cat("PASSED: lesson07 R data and plot assertions\\n")'])
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=GROUP / "tests" / "artifacts")
    args = parser.parse_args(argv)
    rscript = shutil.which("Rscript")
    if not rscript:
        print("BLOCKED: Rscript is unavailable; no R code or package installation was attempted.", file=sys.stderr)
        return 2
    output = args.output_dir.resolve() / f"lesson07-r-{uuid.uuid4().hex}"
    output.mkdir(parents=True)
    script = output / "lesson07.R"
    script.write_text(build_script(output), encoding="utf-8")
    try:
        result = subprocess.run(
            [rscript, "--vanilla", str(script)],
            cwd=NOTEBOOK.parent,
            timeout=180,
            check=False,
        )
    except subprocess.TimeoutExpired:
        print("FAILED: lesson07 R exceeded 180 seconds.", file=sys.stderr)
        return 1
    if result.returncode:
        print(f"R execution returned {result.returncode}; evidence: {output}", file=sys.stderr)
        return result.returncode if result.returncode > 0 else 1
    for index in PLOT_CELLS:
        path = output / f"cell-{index}.pdf"
        data = path.read_bytes() if path.exists() else b""
        if not data.startswith(b"%PDF-") or len(data) < 1000 or len(re.findall(rb"/Type\s*/Page\b", data)) != 1:
            print(f"FAILED: expected one nonempty PDF page for cell {index}: {path}", file=sys.stderr)
            return 1
    print(f"PASSED: lesson07 R, five rendered PDFs; evidence: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
