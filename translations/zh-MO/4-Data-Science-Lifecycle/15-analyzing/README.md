# 數據科學生命週期：分析yzing

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-MO/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| 數據科學生命週期：分析 - _手繪筆記由 [@nitya](https://twitter.com/nitya)_ |

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## 學習目標和先備知識

使用課程的 Python 環境，並啟動本課程的筆記本
目錄。承接第 7 課和第 14 課，您將總結、抽樣並
查詢數據；識別不一致之處；並解釋為何模式本身並不能證明因果關係或代表性。
本身並不能證明因果關係或代表性。

數據生命週期中的分析階段，旨在探究現有數據能否支持某個問題的答案。分析可能會揭示我們需要更多或不同的證據。此階段亦可評估模型是否解決了預期問題。本課程聚焦於探索性數據分析 (EDA)：在建模前用來發掘特徵、關係和局限的技巧。

 我們會使用一個來自 [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) 的範例數據集，示範如何使用 Python 和 Pandas 程式庫進行分析。此數據集記錄了電郵中一些常見詞語的出現次數，這些電郵的來源不詳。請使用 [筆記本](notebook.ipynb) 來自這個目錄的筆記本跟着操作。

## 探索性數據分析

在生命週期的數據收集階段，我們會取得數據，並了解當前的問題和疑問；但我們如何知道這些數據能否支持最終成果？ 
請回想數據科學家取得數據時可能會提出以下問題：

-   我有足夠的數據來解決這個問題嗎？
-   數據的質素是否足以應付這個問題？
-   如果我從這些數據中發現額外資訊，我們是否應考慮更改或重新界定目標？
探索性數據分析是了解數據的過程，可用來回答這些問題，並識別處理該數據集時會遇到的挑戰。讓我們看看其中一些常用技巧。

## 數據分析、描述性統計和 Pandas

我們如何評估是否有足夠的數據來解決這個問題？數據分析可透過描述性統計技巧，概括並收集數據集的一些整體概況。數據分析有助我們了解有哪些數據可用，而描述性統計則有助我們了解各項數據的數量。 

在之前的課程中，我們使用了 pandas 的 [`describe()` 方法](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) 來概括數值欄。它會提供非缺失值的數量、最小值和最大值、平均值、標準差及分位數。這些摘要有助您檢視數據涵蓋範圍和異常值，但單憑這些資料並不能證明數據足夠或具代表性。

## 抽樣和查詢

探索大型數據集中的所有資料可能相當耗時。樣本是較小的一部分數據，有助我們檢視資料。規模較大且設計妥善的樣本可以減少隨機不確定性，但單靠樣本大小無法消除選擇偏差。要將結果推廣至整個群體，就必須了解觀察資料的選取方式。筆記本使用 `random_state=42` ，以確保檢視的十行資料可重複取得；但這並不代表原始電郵來源具有代表性。
Pandas 程式庫中有一個 [`sample()` 函數](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) 可讓您傳入想要取得的隨機樣本數量。 

一般數據查詢有助您回答一些一般問題和驗證想法。與抽樣不同，查詢可讓您控制並聚焦於您想了解的特定數據部分。 
這個 [`query()` 方法](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) 會篩選 <strong>資料列</strong> ，並套用條件。在筆記本中， `email_df.query("the < to")` 會選取「to」出現次數多於「the」的電郵。選取欄位則是另一項操作，例如 `email_df[["the", "to"]]`.

## 透過視覺化進行探索

您不必等到數據徹底清理和分析完畢才開始建立視覺化圖表。事實上，在探索期間以視覺方式呈現數據，有助識別其中的模式、關係和問題。此外，視覺化亦能讓沒有參與數據管理的人了解情況，並提供機會分享和釐清在數據收集階段未有處理的其他問題。請參閱 [視覺化一節](../../3-Data-Visualization/README.md) 了解一些常見的視覺化探索方法。

## 探索並識別不一致之處

本課程涵蓋的所有主題都有助識別缺失值或不一致的值，而 pandas 亦提供一些函數來檢查這些情況。 [isna() 或 isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) 可用來檢查缺失值。探索數據中的這些值時，一個重要環節是查明它們最初為何會變成這樣。這有助您決定應採取哪些 [措施來解決這些問題](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## 作業

[探索並尋找答案](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->