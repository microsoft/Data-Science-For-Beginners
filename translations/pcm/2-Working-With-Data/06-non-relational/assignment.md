# Soda Profits

## Instructions

Di [Coca Cola Co spreadsheet](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) dey miss some calculations. First, open one separate copy for Excel or LibreOffice Calc. Basic subtraction and `AVERAGE` dey supported for both, though formatting fit differ. Keep macros disabled; this exercise no need am.

Wetin you need do na:

1. Calculate di Gross profit dem for FY '15, '16, '17, and '18
    - Gross Profit = Net Operating revenue dem - Cost of goods wey dem sell
1. Calculate di average of all di gross profit dem. Try use function do am.
    - Average = Sum of gross profit dem divide by di number of fiscal years (10)
    - Dokumenteshon about di [AVERAGE function](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Data source credit to Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Rubric

Wey stand out | E reach | E need improvement
--- | --- | -- |
All four profit values wey dey miss use formulas, the ten-year average dey refer to ten numeric profit values, and dem check one result independently | Profits and average correct, but formulas or an independent check no dey | Years wey miss, subtraction wey no correct, or average for wrong range |

## Reference method

For every fiscal-year column, put `=<revenue cell>-<cost cell>` inside the Gross Profit row for am, then fill am across the four missing years. Use `=AVERAGE(<ten gross-profit cells>)` for the summary, make sure say the range get ten numbers, no be labels or blank cells. Select one filled cell to check say the references point to **that same year**. `SUM` of those ten profits wey dem divide by 10 suppose match `AVERAGE`.

For di bundled workbook, enter `=I4-I5` inside `I6` then fill reach `L6`. Profit wey dem expect (million USD) na **26,812**, **25,398**, **22,155**, and **20,086**. For `C8`, `=AVERAGE(C6:L6)` dey give **25,061.2 million USD**. Check `=SUM(C6:L6)/10` on your own. Dis values describe FY 2009–2018, no be di company finances as dem be now.

Save one separate workbook wey don complete, then submit the four profits, ten-year mean, formula references, and screenshot or text export wey people fit access. To open ZIP container successfully no mean say recalculated formulas don validate.

For checks wey maintainer fit repeat, run `python 2-Working-With-Data/tests/validate_spreadsheets.py` from di repository root wit LibreOffice Calc and Poppler (`pdftotext` and `pdftoppm`) wey don install. E complete and recalculate disposable copies, change one revenue input to check say dependent results update, and verify di lesson 16 chart example separately. Reports and rendered artifacts go under `2-Working-With-Data/tests/artifacts/spreadsheets-*`. Dis headless Calc check no dey claim say e compatible wit Excel UI or fill di learner original workbook.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->