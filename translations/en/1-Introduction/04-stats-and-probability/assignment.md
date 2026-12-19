# Small Diabetes Study

In this assignment, we will work with a small dataset of diabetes patients taken from [here](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Instructions

* Open the [assignment notebook](assignment.ipynb) in a jupyter notebook environment
* Complete all tasks listed in the notebook, namely:
   * [ ] Compute mean values and variance for all values
   * [ ] Plot boxplots for BMI, BP and Y by the recorded SEX category; do not infer gender identity from this code
   * [ ] What is the the distribution of Age, Sex, BMI and Y variables?
   * [ ] Test the correlation between different variables and disease progression (Y)
   * [ ] Use a two-sided Welch test to compare mean Y across the two recorded SEX categories; report the statistic, p-value and limitations

Run from this lesson directory using the root Python environment. The bundled dataset has **442 rows and 11 columns**. Y is a quantitative disease-progression measure after one year. SEX is categorical despite its numeric coding, so its arithmetic mean is not a meaningful physical quantity. S5 is log serum triglycerides and S6 is blood sugar.

## Reference outcome

The [solution notebook](solution/assignment.ipynb) runs from its `solution` directory. BMI and S5 have the largest positive correlations with Y among the features. The Welch test returns approximately `p = 0.3674`: at a preselected 0.05 threshold this is insufficient evidence of different mean Y, not proof of equal means or evidence about causation. Histograms alone do not prove a distribution family. This historical observational exercise is not clinical advice.
   
## Rubric

Exemplary | Adequate | Needs Improvement
--- | --- | -- |
All required tasks are complete, graphically illustrated and explained | Most of the tasks are complete, explanations or takeaways from graphs and/or obtained values are missing | Only basic tasks such as computation of mean/variance and basic plots are complete, no conclusions are made from the data

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->