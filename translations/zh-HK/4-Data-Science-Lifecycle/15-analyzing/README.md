# 數據科學生命週期：分析yzing

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-HK/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| 數據科學生命週期：分析 - _繪圖筆記由 [@nitya](https://twitter.com/nitya)_ |

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## 學習目標及先備知識

使用課程的 Python 環境，並在本課的
目錄中啟動筆記本。承接第 7 課和第 14 課，你會摘要、抽樣及
查詢數據；找出不一致之處；並解釋為何模式本身並不能證明因果關係，亦不能證明數據具
代表性。

數據生命週期中的分析，旨在探討現有數據能否支持問題的答案。分析過程可能會顯示需要更多或不同的證據。這個步驟亦可評估模型是否解決了預期的問題。本課聚焦於探索性數據分析 (EDA)：在建模之前，用來發掘特徵、關係及限制的技巧。

 我們會使用來自 [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) 的示例數據集，展示如何運用 Python 和 Pandas 程式庫進行分析。這個數據集統計了一些常見字詞在電郵中出現的次數，而這些電郵的來源不詳。請使用此目錄中的 [筆記本](notebook.ipynb) 跟着操作。

## 探索性數據分析

在生命週期的數據擷取階段，數據會被收集，當中的問題和疑問亦會被提出；但我們如何知道這些數據能否支持最終成果？ 
請回想數據科學家取得數據時可能會提出以下問題：

-   我有足夠的數據解決這個問題嗎？
-   數據質素是否足以應付這個問題？
-   如果我透過這些數據發現更多資訊，我們是否應考慮更改或重新界定目標？
探索性數據分析是了解數據的過程，可用來回答這些問題，亦可找出處理該數據集時會遇到的挑戰。讓我們看看其中一些相關技巧。

## 數據剖析、描述性統計及 Pandas

我們如何評估是否有足夠的數據解決這個問題？數據剖析可透過描述性統計技巧，摘要及收集數據集的一些整體概況。數據剖析有助我們了解有哪些數據可用，而描述性統計則有助我們了解可用數據的數量。 

在之前的課堂中，我們使用了 pandas 的 [`describe()` 方法](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) 來摘要數值欄。它會列出非缺失值的數量、最小值和最大值、平均值、標準差及分位數。這些摘要有助你檢視數據涵蓋範圍和異常值，但單靠它們並不能證明數據充足或具代表性。

## 抽樣及查詢

探索大型數據集中的所有數據可能會耗費不少時間。樣本是從中抽取的較小部分，有助我們檢視數據。規劃妥當且規模較大的樣本可減少隨機不確定性，但單靠樣本規模並不能消除選擇偏差。要將結果推廣至整個群體，就必須了解觀察值是如何選取的。筆記本使用 `random_state=42` ，令這次檢視 10 行數據的操作可以重複進行；但這並不代表底層電郵來源具代表性。
Pandas 程式庫提供了 [`sample()` 函數](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) ，你可以傳入想要取得的隨機樣本數量，並使用這些樣本。 

一般而言，查詢數據有助你解答一些一般問題及驗證想法。與抽樣不同，查詢讓你可以掌控並聚焦於數據中你有疑問的特定部分。 
「 [`query()` 方法](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) 會按條件 <strong>篩選列</strong> 。在筆記本中， `email_df.query("the < to")` 會選取「to」出現次數多於「the」的電郵。選取欄是另一項獨立操作，例如 `email_df[["the", "to"]]`.

## 使用視覺化探索

你不必等到數據徹底清理和分析完畢，才開始建立視覺化圖表。事實上，在探索期間以視覺方式呈現數據，有助找出數據中的模式、關係和問題。此外，視覺化圖表亦方便與沒有參與數據管理的人溝通，並可藉此提出和釐清在數據擷取階段未有處理的其他問題。請參閱 [視覺化一節](../../3-Data-Visualization/README.md) 了解更多常見的視覺化探索方法。

## 探索數據以找出不一致之處

本課的所有主題都有助找出缺失或不一致的值，而 pandas 亦提供函數來檢查其中一些情況。 [isna() 或 isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) 可用來檢查缺失值。探索數據中的這些值時，一個重要步驟是查明它們最初為何會變成這樣。這有助你決定應採取哪些 [措施來解決問題](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## 作業

[探索答案](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->