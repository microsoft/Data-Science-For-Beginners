# 汽水利潤

## 指示

這份 [可口可樂公司試算表](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) 缺少部分計算。首先，請在 Excel 或 LibreOffice Calc 中開啟另一份副本。兩者都支援基本減法和 `AVERAGE` ，但格式可能有所不同。請保持巨集停用；本練習不需要巨集。

你的任務是：

1. 計算 2015、2016、2017 和 2018 財政年度的毛利
    - 毛利 = 營業收入淨額 - 銷貨成本
1. 計算所有毛利的平均值。請嘗試使用函數計算。
    - 平均值 = 毛利總和除以財政年度數目 (10)
    - 有關 [AVERAGE 函數的說明](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[資料來源：Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## 評分準則

優秀 | 達標 | 有待改進
--- | --- | -- |
四個缺漏的毛利都使用公式計算，十年平均值引用十個數值毛利，並且有一個結果經獨立核對 | 毛利和平均值正確，但缺少公式或獨立核對 | 遺漏年度、減法錯誤，或平均值使用了錯誤的範圍 |

## 參考方法

在每個財政年度欄位的毛利列中輸入 `=<revenue cell>-<cost cell>` ，然後向右填滿四個缺漏年度。摘要請使用 `=AVERAGE(<ten gross-profit cells>)` ，並確認範圍包含十個數值，而非標籤或空白儲存格。選取一個已填入資料的儲存格，確認參照指向 <strong>同一年度</strong>. `SUM` 這十個毛利的總和除以 10，應與 `AVERAGE`.

在隨附的活頁簿中，請輸入 `=I4-I5` 儲存格 `I6` 並向下填滿至 `L6`。預期毛利 (百萬美元) 分別為 **26,812**, **25,398**, **22,155**, 以及 **20,086**. 在 `C8`, `=AVERAGE(C6:L6)` 會得出 **25,061.2 百萬美元**. 請 `=SUM(C6:L6)/10` 獨立核對。這些數值反映 2009 至 2018 財政年度的情況，並非公司目前的財務狀況。

請另存一份已完成的活頁簿，並提交四個毛利、十年平均值、公式參照，以及螢幕截圖或可存取的文字匯出檔。成功開啟 ZIP 容器並不能證明公式已重新計算。

如要執行可重複的維護者檢查，請在存放庫根目錄執行 `python 2-Working-With-Data/tests/validate_spreadsheets.py` ，並使用 LibreOffice Calc 和 Poppler (`pdftotext` 以及 `pdftoppm`) 已安裝的環境。此程序會建立臨時副本並重新計算，修改一項收入輸入以確認相依結果有更新，並另外驗證第 16 課的圖表範例。報告和輸出成品會存放於 `2-Working-With-Data/tests/artifacts/spreadsheets-*`。這項無介面 Calc 檢查不代表與 Excel 使用者介面相容，也不會填寫學員原本的活頁簿。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->