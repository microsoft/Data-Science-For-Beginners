# Visualization wit R

Di English R alternatives cover lessons 09–12 wit di same bundled datasets as di Python track. Lesson 13 dey use di [JavaScript network project wey dem share](../13-meaningful-visualizations/README.md), no be separate R application.

Prepare one R installation wey dem still support, wey get **ggplot2 4.0 or newer** plus **dplyr 1.1 or newer** bifor you start. Use di CRAN mirror wey una organization approve/package process; di analysis examples no dey install packages or download data. You no need tidyverse, lubridate, colorspace, webr, or waffle for these examples.

## Run one lesson

Set di R working directory to di directory wey contain dat lesson README (for example `3-Data-Visualization/R/09-visualization-quantities`). Run am `r` code blocks one after di oda inside fresh R session. Data paths like `../../../data/birds.csv` dey relative to dat directory. Di illustration images wey dey there don old; di code dey define current labels, aggregation and chart semantics.

You fit check di required packages without installing anything:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Validate di English examples

From di repository root, wit Python and `Rscript` for PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Di runner dey extract only di R fences from di four English lesson READMEs, run each sequence inside one **fresh** `Rscript --vanilla` process, print ggplot objects to PDF, and check dataset totals and aggregation. E no dey run shell/install fences or localized content. Dem dey write scripts, PDFs and logs under di ignored `3-Data-Visualization/artifacts/r`; no source notebook or illustration dey get overwritten.

If R runtime no dey available or package dey miss, na **failed validation gate**, e no be pass. Run dis command for machine wey get R to check ya changes; Python notebook or JavaScript tests no dey validate R. See di repository [validation record](../../VALIDATION.md) to understand di difference between local runtime availability and completed R CI runs.

## Practice and wetin to expect

- [09: Quantities](09-visualization-quantities/README.md): 443 bird-species records; di category counts add up to 443. Keep suspicious wingspan observations for di source.
- [10: Distributions](10-visualization-distributions/README.md): 193 species records for di 1–60 g subset; shared bins and correct count labels.
- [11: Proportions](11-visualization-proportions/README.md): 8,124 mushroom observations; 4,208 edible and 3,916 poisonous. Di 1,000-tile waffle dey use explicit rounding.
- [12: Relationships](12-visualization-relationships/README.md): 626 state-/year honey observations; totals and colony-weighted yield no be di same as unweighted mean state price.
- [13: Meaningful visualizations](13-meaningful-vizualizations/README.md): shared graph exercise and assignment.

Assignments still be learner work. Di Excel activity na manual chart-review exercise; to run these checks no mean say you don complete am.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->