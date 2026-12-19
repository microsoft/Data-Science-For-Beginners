# Assignment for Data Processing in Python

In this assignment, we will ask you to elaborate on the code we have started developing in our challenges. The assignment consists of two parts:

## COVID-19 Spread Modelling

 - [ ] Plot the notebook's four-day reported-case growth ratio for 5-6 countries over matching dates; label it as a proxy, not a validated Rₜ estimate
 - [ ] See how the number of deaths and recoveries correlate with the number of infected cases.
 - [ ] Compare shifted case/death curves and discuss reporting delays and anomalies. Explain why aggregate curves cannot determine an individual's illness duration.
 - [ ] Compute a descriptive reported-death/reported-case ratio with explicit zero/missing handling. Explain why it is not an infection fatality rate and how incomplete case detection and follow-up affect it.

## COVID-19 Papers Analysis

- [ ] Build a co-occurrence matrix of different medications, and see which medications often occur together (i.e. mentioned in one abstract). You can modify the code for building a co-occurrence matrix for medications and diagnoses.
- [ ] Visualize this matrix using a heatmap.
- [ ] As a stretch goal, visualize the co-occurrence of medications using [chord diagram](https://en.wikipedia.org/wiki/Chord_diagram). [This library](https://pypi.org/project/chord/) may help you draw a chord diagram.
- [ ] As another stretch goal, extract dosages of different medications (such as **400mg** in *take 400mg of chloroquine daily*) using regular expressions, and build a dataframe that shows different dosages for different medications. **Note**: consider numeric values that are in close textual vicinity of the medicine name.

## Rubric

Exemplary | Adequate | Needs Improvement
--- | --- | -- |
Completes the four time-series tasks and medication co-occurrence/heatmap, reports input provenance and limitations, and checks meaningful invariants | Completes at least four core tasks with readable plots and some limitations | Fewer than four core tasks or medical/causal conclusions unsupported by these data |

Stretch goals are optional and are not needed for full credit. Work with the default synthetic abstracts or an explicitly identified real CORD-19 release; never present synthetic results as biomedical findings.

## Reference checks

For medication/medication co-occurrence, form a binary presence matrix `present = df[medications].gt(0).to_numpy(dtype=int)` and calculate `present.T @ present`. The result is 11 × 11, symmetric, nonnegative, and its diagonal equals the number of abstracts mentioning each medication. Repeated mentions in one abstract count only once.

For COVID, each country/date aggregate must equal the sum of its province rows. Keep missing growth-ratio windows missing when denominators are zero or reporting corrections are negative. State the actual snapshot dates and distinguish historical reported counts from present conditions. A good explanation of uncertainty is more important than a visually smooth curve.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->