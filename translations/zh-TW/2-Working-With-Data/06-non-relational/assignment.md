# 汽水利潤

## 說明

這份 [可口可樂公司試算表](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) 缺少部分計算結果。首先，請在 Excel 或 LibreOffice Calc 中開啟另一份副本。兩者都支援基本的減法和 `AVERAGE` ，但格式可能不同。請保持巨集停用；本練習不需要使用巨集。

你的任務是：

1. 計算 FY '15、'16、'17 和 '18 的毛利
    - 毛利 = 營業淨收入 - 銷貨成本
1. 計算所有毛利的平均值。試著使用函數來計算。
    - 平均值 = 毛利總和除以財政年度數 (10)
    - 關於 [AVERAGE 函數的說明](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[資料來源：Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## 評分標準

優異 | 符合要求 | 需要改進
--- | --- | -- |
四筆缺漏的利潤皆使用公式，十年平均值引用十筆數值利潤，且其中一個結果經過獨立驗算 | 利潤和平均值正確，但缺少公式或獨立驗算 | 缺少年份、減法計算錯誤，或平均值使用了錯誤的範圍 |

## 參考方法

針對每個財政年度欄位，輸入 `=<revenue cell>-<cost cell>` 於其毛利列中，接著填入四個缺漏年度。摘要請使用 `=AVERAGE(<ten gross-profit cells>)` ，並確認範圍包含十個數字，而非標籤或空白儲存格。選取已填入的儲存格，確認參照指向 <strong>同一年度</strong>. `SUM` 這十筆利潤的總和除以 10，應與 `AVERAGE`.

在隨附的活頁簿中，輸入 `=I4-I5` 於 `I6` 並填入至 `L6`。預期利潤 (百萬美元) 分別為 **26,812**, **25,398**, **22,155**, 以及 **20,086**. 在 `C8`, `=AVERAGE(C6:L6)` 會得到 **25,061.2 百萬美元**. 請獨立核對 `=SUM(C6:L6)/10` 。這些數值代表 FY 2009–2018 的財務狀況，並非公司目前的財務狀況。

請另存一份完成的活頁簿，並提交四筆利潤、十年平均值、公式參照，以及螢幕截圖或可讀取的文字匯出檔。成功開啟 ZIP 容器並不能證明公式已重新計算。

若要進行可重複的維護者檢查，請從 `python 2-Working-With-Data/tests/validate_spreadsheets.py` 存放庫根目錄執行，並使用 LibreOffice Calc 和 Poppler (`pdftotext` ，且 `pdftoppm`) 皆已安裝。此程序會完成並重新計算暫存副本、變更一項收入輸入以檢查相依結果是否更新，並另外驗證第 16 課的圖表範例。報告和轉換後的成品會存放於 `2-Working-With-Data/tests/artifacts/spreadsheets-*`。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->