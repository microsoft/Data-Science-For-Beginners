# 汽水利潤

## 指示

這份 [Coca Cola Co 試算表](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) 缺少一些計算。首先，請在 Excel 或 LibreOffice Calc 中開啟另一份副本。兩者都支援基本減法及 `AVERAGE` ，但格式可能有所不同。請保持停用巨集；本練習不需要使用巨集。

你的任務是：

1. 計算 2015、2016、2017 和 2018 財政年度的毛利
    - 毛利 = 營業淨收入 - 銷貨成本
1. 計算所有毛利的平均值。試着使用函數完成。
    - 平均值 = 毛利總和除以財政年度數目 (10)
    - 有關 [AVERAGE 函數](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[資料來源鳴謝 Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## 評分標準

優秀 | 合格 | 有待改善
--- | --- | -- |
四個缺漏的毛利均使用公式計算；十年平均值引用十個數值毛利；並獨立核對其中一項結果 | 毛利及平均值正確，但缺少公式或獨立核對 | 年份缺漏、減法錯誤，或平均值使用了錯誤的範圍 |

## 參考方法

在每個財政年度欄中，輸入 `=<revenue cell>-<cost cell>` 至其毛利列，然後填入四個缺漏年份的儲存格。摘要計算請使用 `=AVERAGE(<ten gross-profit cells>)` ，並確認範圍包含十個數值，而不是標籤或空白儲存格。選取已填入的儲存格，核實參照指向 <strong>同一年份</strong>. `SUM` 這十項毛利的總和除以 10，應得出 `AVERAGE`.

在隨附的活頁簿中，輸入 `=I4-I5` 於 `I6` 並填入至 `L6`。預期毛利 (百萬美元) 分別為 **26,812**, **25,398**, **22,155**, 及 **20,086**. 在 `C8`, `=AVERAGE(C6:L6)` 得出 **25,061.2 百萬美元**. 請獨立 `=SUM(C6:L6)/10` 核對。這些數值反映 2009 至 2018 財政年度的情況，並非公司的現時財務狀況。

請另存一份已完成的活頁簿，並提交四項毛利、十年平均值、公式參照，以及螢幕截圖或可讀取的文字匯出檔。成功開啟 ZIP 容器並不代表公式已重新計算。

如需重複執行維護人員檢查，請在儲存庫根目錄執行 `python 2-Working-With-Data/tests/validate_spreadsheets.py` ；須安裝 LibreOffice Calc 和 Poppler (`pdftotext` 及 `pdftoppm`) 。此程序會完成並重新計算一次性副本，變更一項收入輸入以檢查相依結果是否更新，並另行核實第 16 課的圖表範例。報告及轉換產生的檔案會儲存在 `2-Working-With-Data/tests/artifacts/spreadsheets-*`。這項無頭模式的 Calc 檢查不保證與 Excel 使用者介面相容，也不會填寫學員的原始活頁簿。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->