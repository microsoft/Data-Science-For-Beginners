# Visualizations with R

The English R alternatives cover lessons 09–12 with the same bundled datasets as the Python track. Lesson 13 uses the [shared JavaScript network project](../13-meaningful-visualizations/README.md), not a separate R application.

Prepare a currently supported R installation with **ggplot2 4.0 or newer** and **dplyr 1.1 or newer** before starting. Use your organization's approved CRAN mirror/package process; analysis examples never install packages or download data. You do not need tidyverse, lubridate, colorspace, webr, or waffle for these examples.

## Run a lesson

Set the R working directory to the directory containing that lesson's README (for example `3-Data-Visualization/R/09-visualization-quantities`). Run its `r` code blocks in order in a fresh R session. Data paths such as `../../../data/birds.csv` are relative to that directory. Existing illustration images are historical; the code defines current labels, aggregation and chart semantics.

The required packages can be checked without installing anything:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Validate the English examples

From the repository root, with Python and `Rscript` on PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

The runner extracts only the four English lesson READMEs' R fences, executes each sequence in a **fresh** `Rscript --vanilla` process, prints ggplot objects to a PDF, and checks dataset totals and aggregation. It never executes shell/install fences or localized content. Scripts, PDFs and logs are written under ignored `3-Data-Visualization/artifacts/r`; no source notebook or illustration is overwritten.

A missing R runtime or missing package is a **failed validation gate**, not a pass. Run this command on an R-equipped machine to check your changes; Python notebook or JavaScript tests do not validate R. See the repository's [validation record](../../VALIDATION.md) for the distinction between local runtime availability and completed R CI runs.

## Practice and expected outcomes

- [09: Quantities](09-visualization-quantities/README.md): 443 bird-species records; category counts sum to 443. Preserve suspicious wingspan observations in the source.
- [10: Distributions](10-visualization-distributions/README.md): 193 species records in the 1–60 g subset; shared bins and honest count labels.
- [11: Proportions](11-visualization-proportions/README.md): 8,124 mushroom observations; 4,208 edible and 3,916 poisonous. A 1,000-tile waffle uses explicit rounding.
- [12: Relationships](12-visualization-relationships/README.md): 626 state/year honey observations; totals and colony-weighted yield are distinct from an unweighted mean state price.
- [13: Meaningful visualizations](13-meaningful-vizualizations/README.md): shared graph exercise and assignment.

Assignments remain learner work. The Excel activity is a manual chart-review exercise; running these checks does not complete it.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->