# Assignment for Data Processing for Python

For dis assignment, we go ask you make you explain di code wey we don start to dey develop for our challenges. Di assignment get two parts:

## COVID-19 Spread Modelling

 - [ ] Plot the notebook four-day ratio of reported cases growth for 5-6 countries across dates wey match; label am as proxy, no be validated Rₜ estimate
 - [ ] See how number of deaths and recoveries dey correlate with number of infected cases.
 - [ ] Compare case curves wey shift/death curves and discuss delays and odd things for reporting. Explain why curves wey combine everybody no fit determine how long one person go dey sick.
 - [ ] Calculate one descriptive ratio of reported deaths/to reported cases, and handle zero/and missing values clearly. Explain why e no be infection fatality rate and how cases wey no detect complete follow-up dey affect am.

## COVID-19 Papers Analysis

- [ ] Build co-occurrence matrix of different medications, and check which medications dey show together (like dem mention am for one abstract). You fit adjust di code for building co-occurrence matrix for medications and diagnoses.
- [ ] Show dis matrix as heatmap.
- [ ] If you wan try extra, show di co-occurrence of medications using [chord diagram](https://en.wikipedia.org/wiki/Chord_diagram). [Dis library](https://pypi.org/project/chord/) fit help you draw chord diagram.
- [ ] If you wan try another extra, extract di dosages of different medications (like **400mg** for *take 400mg of chloroquine daily*) using regular expressions, and build dataframe wey go show different dosages for different medications. **Note**: make you consider numbers wey dey near di medicine name for text.

## Rubric

Top-notch | E dey okay | E need improvement
--- | --- | -- |
E complete the four time-series tasks and medication co-occurrence/heatmap, report where the input come from and wetin e no fit show, and check meaningful invariants | E complete at least four main tasks, with plots wey person fit read and some limitations | E do less than four main tasks or make medical/causal conclusions wey these data no support |

Stretch goals no be compulsory, and dem no dey needed to get full mark. Use the default synthetic abstracts or one real CORD-19 release wey dem clearly identify; no ever present synthetic results as biomedical findings.

## Reference checks

For medicine/medicine co-occurrence, make a binary presence matrix `present = df[medications].gt(0).to_numpy(dtype=int)` and calculate `present.T @ present`. The result na 11 × 11, e symmetrical and no value dey below zero, and e diagonal equal the number of abstracts wey mention each medicine. If medicine show more than once for one abstract, count am only once.

For COVID, every kontri/aggregate for each date must equal the sum of im province rows. Leave growth-ratio windows wey no get data as missing when denominators na zero or reporting corrections dey negative. State the actual snapshot dates and separate historical reported counts from wetin dey happen now. Good explanation of uncertainty dey more important pass curve wey just look smooth.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->