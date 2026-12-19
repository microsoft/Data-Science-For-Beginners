# Soda Profits

## Instructions

The [Coca Cola Co spreadsheet](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) is missing some calculations. First, open a separate copy in Excel or LibreOffice Calc. Basic subtraction and `AVERAGE` are supported in both, although formatting can differ. Keep macros disabled; this exercise needs none.

Your task is to:

1. Calculate the Gross profits of FY '15, '16, '17, and '18
    - Gross Profit = Net Operating revenues - Cost of goods sold
1. Calculate the average of all the gross profits. Try to do this with a function.
    - Average = Sum of gross profits divided by the number of fiscal years (10)
    - Documentation on the [AVERAGE function](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Data source credit to Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Rubric

Exemplary | Adequate | Needs Improvement
--- | --- | -- |
All four missing profits use formulas, the ten-year average references ten numeric profits, and one result is independently checked | Correct profits and average, but formulas or an independent check are missing | Missing years, incorrect subtraction, or an average over the wrong range |

## Reference method

For each fiscal-year column, enter `=<revenue cell>-<cost cell>` in its Gross Profit row, then fill across the four missing years. Use `=AVERAGE(<ten gross-profit cells>)` for the summary, checking that the range contains ten numbers rather than labels or blank cells. Select a filled cell to verify that references point to **the same year**. `SUM` of those ten profits divided by 10 should match `AVERAGE`.

In the bundled workbook, enter `=I4-I5` in `I6` and fill through `L6`. Expected profits (million USD) are **26,812**, **25,398**, **22,155**, and **20,086**. In `C8`, `=AVERAGE(C6:L6)` gives **25,061.2 million USD**. Check `=SUM(C6:L6)/10` independently. These values describe FY 2009–2018, not current company finances.

Save a separate completed workbook and submit the four profits, ten-year mean, formula references, and a screenshot or accessible text export. Opening the ZIP container successfully does not validate recalculated formulas.

For repeatable maintainer checks, run `python 2-Working-With-Data/tests/validate_spreadsheets.py` from the repository root with LibreOffice Calc and Poppler (`pdftotext` and `pdftoppm`) installed. It completes and recalculates disposable copies, changes one revenue input to check that dependent results update, and verifies the lesson 16 chart example separately. Reports and rendered artifacts go under `2-Working-With-Data/tests/artifacts/spreadsheets-*`. This headless Calc check does not claim Excel UI compatibility or fill in the learner's original workbook.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->