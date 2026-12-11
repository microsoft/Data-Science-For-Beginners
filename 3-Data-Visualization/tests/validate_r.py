"""Extract and execute English R lessons; never install packages or run localized assets."""

import json
from pathlib import Path
import re
import shutil
import subprocess
import sys


MODULE = Path(__file__).resolve().parents[1]
ASSERTIONS = {
    "09-visualization-quantities": """
stopifnot(nrow(birds) == 443, sum(birds_count$n) == 443,
          birds_count$n[birds_count$Category == "Ducks/Geese/Waterfowl"] == 45)
""",
    "10-visualization-distributions": """
stopifnot(nrow(birds) == 443, nrow(birds_filtered_1) == 193,
          sum(table(birds_filtered_1$ConservationStatus)) == 193,
          table(birds_filtered_1$ConservationStatus)[["LC"]] == 179,
          length(bin_edges) == 21)
stacked <- ggplot(birds_filtered_1, aes(MinWingspan, fill=ConservationStatus)) +
  geom_histogram(breaks=bin_edges, position="stack")
built <- get_layer_data(stacked, i=1L)
stopifnot(sum(built$count) == 193, all(is.finite(built$count)))
""",
    "11-visualization-proportions": """
stopifnot(nrow(mushrooms) == 8124, ncol(mushrooms) == 23,
          grouped$count[grouped$class == "Edible"] == 4208,
          grouped$count[grouped$class == "Poisonous"] == 3916,
          sum(habitat$count) == 8124, sum(cap_color$count) == 8124,
          sum(tile_counts) == 1000, all(abs(tile_counts - quotas) < 1),
          nrow(tiles) == 1000, all(unique(tiles$color) %in% names(palette)))
""",
    "12-visualization-relationships": """
stopifnot(nrow(honey) == 626, length(unique(honey$state)) == 44,
          !anyDuplicated(honey[c("state", "year")]),
          identical(annual$year, 1998:2012),
          sum(annual$totalprod) == sum(honey$totalprod),
          annual$totalprod[annual$year == 1998] == 219519000,
          annual$numcol[annual$year == 1998] == 2621000,
          isTRUE(all.equal(annual$yieldpercol, annual$totalprod / annual$numcol)),
          isTRUE(all.equal(annual$priceperlb[annual$year == 1998],
                          mean(honey$priceperlb[honey$year == 1998]))))
""",
}
EXPECTED_GGPLOTS = {
    "09-visualization-quantities": 8,
    "10-visualization-distributions": 10,
    "11-visualization-proportions": 2,
    "12-visualization-relationships": 6,
}


def main():
    output = MODULE / "artifacts" / "r"
    output.mkdir(parents=True, exist_ok=True)
    scripts = []
    for lesson, assertions in ASSERTIONS.items():
        path = MODULE / "R" / lesson / "README.md"
        blocks = re.findall(r"```r\s*\n(.*?)```", path.read_text(encoding="utf-8"), re.S)
        if not blocks or any("install.packages" in block for block in blocks):
            raise ValueError(f"{path}: missing examples or unexpected installation")
        script = output / f"{lesson}.R"
        pdf = output / f"{lesson}.pdf"
        # R strings and JSON strings share the escaping used by these source blocks.
        source = "\n".join([
            'stopifnot(requireNamespace("ggplot2", quietly=TRUE), requireNamespace("dplyr", quietly=TRUE))',
            'stopifnot(packageVersion("ggplot2") >= "4.0.0", packageVersion("dplyr") >= "1.1.0")',
            f"pdf({json.dumps(pdf.as_posix())}, width=12, height=10)",
            "plot_count <- 0L",
            *[
                f"for (expr in parse(text={json.dumps(block, ensure_ascii=False)})) {{\n"
                "  result <- withVisible(eval(expr, envir=.GlobalEnv))\n"
                '  if (result$visible && inherits(result$value, "ggplot")) {\n'
                "    print(result$value)\n"
                "    plot_count <- plot_count + 1L\n"
                "  }\n}"
                for block in blocks
            ],
            assertions, f"stopifnot(plot_count == {EXPECTED_GGPLOTS[lesson]})",
            "dev.off()", "sessionInfo()",
        ])
        script.write_text(source, encoding="utf-8")
        scripts.append((path.parent, script, pdf))
    runtime = shutil.which("Rscript")
    if not runtime:
        print(f"BLOCKED: Rscript is unavailable. Four scripts extracted to {output}; no R code or charts were validated.", file=sys.stderr)
        return 2
    failed = False
    for directory, script, pdf in scripts:
        result = subprocess.run([runtime, "--vanilla", str(script)], cwd=directory,
                                capture_output=True, text=True, timeout=180, encoding="utf-8", errors="replace")
        script.with_suffix(".log").write_text(result.stdout + result.stderr, encoding="utf-8")
        passed = result.returncode == 0 and pdf.exists() and pdf.stat().st_size > 1000
        print(f"{'PASS' if passed else 'FAIL'}: {script.name}")
        failed |= not passed
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
