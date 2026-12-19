# 資料科學生命週期：分析yzing

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-TW/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| 資料科學生命週期：分析 - _插畫筆記由 [@nitya](https://twitter.com/nitya)_ |

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## 學習目標與先備知識

使用課程的 Python 環境，並在本課程的
目錄中啟動筆記本。接續第 7 課和第 14 課的內容，你將摘要、抽樣及
查詢資料、找出不一致之處，並說明為什麼模式本身不能證明因果關係，
也不能證明資料具有代表性。

資料生命週期中的分析階段，會探討現有資料是否足以回答某個問題。分析可能會顯示還需要更多或不同的證據。這個步驟也能評估模型是否解決了預期的問題。本課著重於探索式資料分析 (EDA)：在建模之前，用來發掘特徵、關係與限制的技術。

 我們將使用來自 [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) 的範例資料集，示範如何使用 Python 和 Pandas 套件進行分析。此資料集包含電子郵件中一些常見字詞的出現次數，電子郵件來源不具名。請使用此目錄中的 [筆記本](notebook.ipynb) 跟著操作。

## 探索式資料分析

在生命週期的資料擷取階段，會取得資料並確認目前的問題與疑問；但我們如何知道這些資料是否能協助達成最終目標？ 
回想一下，資料科學家取得資料時可能會提出以下問題：

-   我是否有足夠的資料來解決這個問題？
-   資料品質是否足以用於解決這個問題？
-   如果我透過這些資料發現了其他資訊，我們是否應考慮修改或重新定義目標？
探索式資料分析是認識資料的過程，可用來回答這些問題，也能找出使用資料集時會遇到的挑戰。讓我們來看看其中一些常用技術。

## 資料剖析、描述性統計與 Pandas

我們如何評估是否有足夠的資料來解決這個問題？資料剖析可以透過描述性統計技術，摘要並彙整資料集的一些整體概況。資料剖析能幫助我們了解有哪些資料可用，而描述性統計則能幫助我們了解各項資料的數量。 

在先前的課程中，我們使用 pandas 的 [`describe()` 方法](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) 來摘要數值欄位。它會回報非缺失值的數量、最小值與最大值、平均值、標準差及分位數。這些摘要有助於檢視資料涵蓋範圍及異常值，但光憑這些資訊，無法證明資料足夠或具代表性。

## 抽樣與查詢

探索大型資料集中的所有資料可能很耗時。樣本是從資料中選取的一小部分，可用來檢視資料。規劃得當且規模較大的樣本可以降低隨機不確定性，但光是增加樣本數量並不能消除選擇偏誤。若要將結果推廣至母體，就必須了解觀測資料的選取方式。筆記本使用 `random_state=42` 設定，讓十列資料的檢視結果可重複；但這不代表原始電子郵件來源具有代表性。
Pandas 在其套件中提供了 [`sample()` 函式](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) 可傳入想要取得的隨機樣本數量，並使用這些樣本。 

一般而言，查詢資料有助於回答一些常見問題及你可能提出的假設。與抽樣不同，查詢讓你能掌控資料，並聚焦於你有疑問的特定部分。 
此 [`query()` 方法](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) 會依條件篩選 <strong>列</strong> 。在筆記本中， `email_df.query("the < to")` 會選出「to」出現次數多於「the」的電子郵件。選取欄位則是另一種操作，例如 `email_df[["the", "to"]]`.

## 使用視覺化進行探索

不必等到資料徹底清理並分析完成後，才開始建立視覺化圖表。事實上，在探索資料時以視覺方式呈現資料，有助於找出其中的模式、關係與問題。此外，視覺化也能讓未參與資料管理的人了解資料，並提供分享及釐清擷取階段尚未解答之問題的機會。請參閱 [視覺化章節](../../3-Data-Visualization/README.md) 進一步了解一些常見的視覺化探索方式。

## 探索並找出不一致之處

本課程中的所有主題都有助於找出缺失值或不一致的值，而 pandas 也提供一些函式來檢查這些情況。 [isna() 或 isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) 可以檢查缺失值。探索資料中的這些值時，有一個重要環節是查明它們最初為何會如此。這有助於你決定應採取哪些 [措施來解決這些問題](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## 作業

[探索並尋找答案](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->