# 評估資料集

一位客戶向你的團隊尋求協助，調查紐約市的士乘客的季節性消費習慣。

他們想知道： **紐約市的黃色的士乘客在冬季還是夏季給司機的小費較多?**

你的團隊正處於 [擷取](README.md#capturing) 階段，而你負責處理資料集。你獲提供了一個筆記簿以及 [數據](../../../../data/taxi.csv) 供探索。

此目錄中有一個 [筆記簿](notebook.ipynb) 使用 Python 從 [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
載入黃色的士行程數據。你亦可以使用文字編輯器或 Excel 等試算表軟件開啟的士數據檔案。

## 指示

- 評估此資料集中的數據是否有助於回答問題。
- 探索 [NYC Open Data 資料目錄](https://data.cityofnewyork.us/browse)。找出另一個可能有助於回答客戶問題的資料集。
- 寫出三個你會向客戶提出、以釐清問題的問題。

請參閱 [數據字典](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) 及 [使用者指南](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) 以了解更多資訊。

## 評分準則

| 準則 | 優秀 | 合格 | 有待改進 |
| --- | --- | --- | --- |
| 數據適用性 | 檢查日期、單位、缺失值及 200 行樣本；指出此樣本並不代表紐約市所有行程。說明記錄的小費不包括現金小費。 | 檢查日期及相關欄位；指出至少一項限制。 | 未經檢查便假設此樣本代表所有行程。 |
| 額外證據 | 引用另一個資料集，並說明其連接鍵、涵蓋範圍，以及它如何有助於回答問題。 | 指出一個相關資料集及其用途。 | 沒有提供資料來源，或未說明其與問題的關聯。 |
| 持份者問題 | 提出三個不同的問題，涵蓋「更多」的含義 (金額或百分比)、對象群體/、時間範圍及預期作出的決策。 | 提出三個相關問題，但部分內容重疊。 | 提出少於三個相關問題。 |
| 結論 | 在不聲稱存在季節性因果效應的情況下，論證是否需要更多證據。 | 得出結論，並指出一項限制。 | 在缺乏依據的情況下，斷言哪個季節較多。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->