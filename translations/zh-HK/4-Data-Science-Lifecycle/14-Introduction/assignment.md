# 評估資料集

有客戶向你的團隊求助，希望調查紐約市乘客搭乘的士時的季節性消費習慣。

他們想知道： **紐約市的黃色的士乘客在冬季還是夏季會給司機更多小費?**

你的團隊正處於 [擷取](README.md#capturing) 階段，而你負責處理資料集。你獲提供一個筆記本及 [數據](../../../../data/taxi.csv) 供你探索。

此目錄中有一個 [筆記本](notebook.ipynb) 使用 Python 從 [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
載入黃色的士行程數據。你亦可以使用文字編輯器或 Excel 等試算表軟件開啟的士數據檔案。

## 指示

- 評估此資料集中的數據能否協助回答該問題。
- 瀏覽 [NYC Open Data 目錄](https://data.cityofnewyork.us/browse)。找出另一個可能有助回答客戶問題的資料集。
- 提出三個你會向客戶詢問、以釐清問題的問題。

參閱 [數據字典](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) 及 [使用者指南](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) 以了解更多資訊。

## 評分準則

| 評核準則 | 優秀 | 尚可 | 有待改善 |
| --- | --- | --- | --- |
| 數據適用性 | 檢查日期、單位、缺失值及 200 行樣本；指出此樣本並不代表紐約市的所有行程。說明記錄的小費不包括現金小費。 | 檢查日期及相關欄位；指出至少一項限制。 | 未作檢查便假設此樣本代表所有行程。 |
| 額外證據 | 引用另一個資料集，並說明其連接鍵、涵蓋範圍，以及如何有助回答問題。 | 指出一個相關資料集及其用途。 | 沒有提供資料來源，或沒有說明其與問題的關聯。 |
| 持份者問題 | 提出三個不同的問題，涵蓋「更多」的意思 (金額或百分比)、目標群體/時段及預期作出的決策。 | 提出三個相關問題，但部分內容重疊。 | 提出少於三個相關問題。 |
| 結論 | 論證是否需要更多證據，但不聲稱季節造成影響。 | 提出結論，並指出一項限制。 | 在缺乏支持下斷定哪個季節較多。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->