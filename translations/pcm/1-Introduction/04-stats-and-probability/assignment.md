# Small Diabetes Study

For dis assignment, we go work wit one small dataset of diabetes patients wey dem collect from [here](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Instructions

* Open [di assignment notebook](assignment.ipynb) inside Jupyter Notebook environment
* Complete all di tasks wey dey listed for di notebook, namely:
   * [ ] Calculate mean values and variance for all di values
   * [ ] Draw boxplots for BMI, BP and Y according to di recorded SEX category; no assume person gender identity from dis code
   * [ ] Wetin be di distribution of Age, Sex, BMI and Y variables?
   * [ ] Test di correlation between different variables and disease progression (Y)
   * [ ] Use two-sided Welch test to compare mean Y across di two recorded SEX categories; report di statistic, p-value and limitations

Run am from dis lesson directory, use the root Python environment. The dataset wey come with am get **442 rows and 11 columns**. Y na quantitative measure of how disease don progress after one year. SEX na categorical even though dem code am with numbers, so e no get meaningful physical quantity as arithmetic mean. S5 na log of serum triglycerides, and S6 na blood sugar.

## Asara wetin happen

Di [notebook wey get solution](solution/assignment.ipynb) dey run from im `solution` folder. BMI and S5 get di strongest positive correlations wit Y among di features. Di Welch test return around `p = 0.3674`: for di 0.05 threshold wey dem choose before, dis no be enough evidence say di mean Y dey different; e no prove say di means equal or show anything about cause. Histograms by demself no prove any distribution family. Dis historical observational exercise no be clinical advice.
   
## Rubric

Exemplary | Adequate | Needs Improvement
--- | --- | -- |
All di required tasks don complete, e get graphical illustration and explanation | Most of di tasks don complete, explanation or wetin we learn from di graphs and/or di values wey we get dey miss | Na only basic tasks like calculation of mean/variance and basic plots don complete, no conclusion dey from di data

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->