# 資料科學導論 Lifecycle

|![ Sketchnot週期，由 [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-TW/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| 資料科學生命週期導論－ _繪圖筆記由 [@nitya](https://twitter.com/nitya)_ |

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## 學習目標與先備知識

以第 1 至 8 課的內容為基礎：區分資料擷取、處理與維護方面的決策；
提出可衡量的利害關係人問題；並評估資料集是否能支援
這些問題。作業會使用隨附的計程車 CSV 檔，以及第 7 課介紹的基本 pandas
(或試算表檢視器)。你不需要雲端帳戶。

到目前為止，你可能已經發現資料科學是一個流程。這個流程可以分為 5 個階段：

- 擷取
- 處理
- 分析
- 溝通
- 維護


本課著重於生命週期的 3 個部分：擷取、處理與維護。

![資料科學生命週期圖](../../../../translated_images/zh-TW/data-science-lifecycle.a1e362637503c4fb.webp)
> 照片提供者： [柏克萊資訊學院](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## 擷取

開始作業前，請使用課程的 Python 環境，並在本課目錄作為工作目錄的情況下開啟
`notebook.ipynb` 。不需要 Azure
帳戶：計程車範例資料已包含在儲存庫中。

生命週期的第一個階段非常重要，因為後續階段都仰賴這個階段。它實際上是將兩個階段合而為一：取得資料，以及定義需要處理的目的與問題。 
定義專案目標需要深入了解問題或提問的背景。首先，我們需要找出有待解決問題的人，並與他們接洽。他們可能是企業中的利害關係人或專案贊助者，可以協助確認哪些人或事物會從專案中受益，以及他們需要什麼、為什麼需要。明確定義的目標應該可衡量、可量化，才能界定可接受的成果。 

資料科學家可能會提出的問題：

-	這個問題以前有人處理過嗎？有什麼發現？
-	所有相關人員都了解目的與目標嗎？
-	是否有模糊之處？要如何降低模糊性？
-	有哪些限制？
-	最終成果可能會是什麼樣子？
-	有多少資源 (（時間、人力、運算資源）) 可供使用？

接下來要找出、收集，最後探索達成這些既定目標所需的資料。在這個資料取得階段，資料科學家也必須評估資料的數量與品質。這需要進行一些資料探索，以確認取得的資料能否支援預期成果。  

資料科學家可能會提出的資料相關問題：

-	我目前有哪些可用資料？
-	這些資料的擁有者是誰？
-	有哪些隱私疑慮？ 
-	我有足夠的資料來解決這個問題嗎？
-	資料品質是否符合此問題的需求？
-	如果我透過這些資料發現其他資訊，我們是否應考慮變更或重新定義目標？

## 處理

生命週期的處理階段著重於發掘資料中的模式，以及建立模型。處理階段使用的一些技術需要運用統計方法來找出模式。對人類而言，使用大型資料集完成這項工作通常十分繁瑣，因此會仰賴電腦承擔繁重的運算工作，以加快流程。資料科學與機器學習也會在這個階段交會。如同你在第一課所學，機器學習是建立模型以了解資料的過程。模型是資料中變數間關係的呈現，有助於預測結果。

本階段常用的技術會在「ML for Beginners」課程中介紹。請透過以下連結深入了解：

- [分類](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification)：將資料整理成不同類別，以便更有效地使用。
- [分群](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering)：將資料分組歸入相似的群集。
- [迴歸](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression)：判定變數之間的關係，以預測或推估數值。

## 維護

在生命週期圖中，你可能已注意到維護位於擷取與處理之間。維護是持續進行的流程，負責在整個專案期間管理、儲存及保護資料，因此應納入專案的全程考量。 

### 儲存資料

資料儲存方式與位置的考量，會影響儲存成本以及資料存取速度等效能。這類決策不太可能只由資料科學家做出，但他們可能需要根據資料的儲存方式，選擇如何處理資料。

以下是現代資料儲存系統中，可能影響這些選擇的一些面向： 

**內部部署與外部部署，以及公有雲或私有雲**

<strong>內部部署</strong> 是指在組織所在地的基礎架構上代管並管理資料； <strong>外部部署</strong> 則是指在其他地方代管資料。公有雲服務供應商會讓不同客戶共用底層基礎架構，同時以邏輯方式隔離各自的資源。你仍需選擇合適的區域、存取控制、資料保留設定及資料保護措施；使用雲端並不代表可以免除這些責任。私有雲僅服務單一組織，可以採內部或外部部署。你將在 [雲端課程](../../5-Data-Science-In-Cloud/README.md).

**中進一步了解這些選擇。冷資料與熱資料**

訓練模型時，你可能需要更多訓練資料。如果你對模型感到滿意，仍會有更多資料進來，供模型發揮用途。無論如何，隨著資料累積，儲存和存取資料的成本都會增加。將較少使用的資料（稱為冷資料）與經常存取的資料（稱為熱資料）分開，並透過硬體或軟體服務儲存，可能是較經濟的選擇。若需存取冷資料，與熱資料相比，擷取時間可能會稍長。

### 管理資料

處理資料時，你可能會發現部分資料需要清理，可使用 [資料準備](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) 課程中介紹的一些技術來建立準確的模型。新資料到達時，也需要使用一些相同的應用程式來維持品質一致。有些專案會使用自動化工具，在資料移至最終位置前進行清理、彙總和壓縮。Azure Data Factory 就是這類工具的其中一個例子。

### 保護資料

資料安全的主要目標之一，是確保處理資料的人員能掌控收集哪些資料，以及資料的使用情境。維護資料安全包括限制存取權，僅授予有需要的人員；遵守當地法律與法規；並維持倫理標準，詳情請參閱 [倫理課程](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

。團隊可能會採取以下措施來維護安全：

- 確認所有資料都已加密
- 向客戶說明其資料的使用方式
- 移除已離開專案的人員的資料存取權 
- 只允許特定專案成員修改資料


## 🚀 挑戰

資料科學生命週期有許多版本，各步驟的名稱和階段數量可能不同，但都包含本課提到的相同流程。

探索 [Team Data Science Process 生命週期](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) 以及 [跨產業資料探勘標準流程](https://www.datascience-pm.com/crisp-dm-2/)。請列出兩者的 3 個相似處與差異。

|Team Data Science Process (TDSP)|跨產業資料探勘標準流程 (CRISP-DM)|
|--|--|
|![Team Data Science 生命週期](../../../../translated_images/zh-TW/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Data Science Process Alliance 圖片](../../../../translated_images/zh-TW/CRISP-DM.8bad2b4c66e62aa7.webp) |
| 圖片提供者： [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | 圖片提供者： [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## 複習與自學

應用資料科學生命週期涉及多種角色與工作，其中有些可能專注於各階段的特定部分。Team Data Science Process 提供了一些資源，說明專案中可能涉及的角色與工作類型。

* [Team Data Science Process 的角色與工作](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [執行資料科學工作：探索、建模與部署](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## 作業

[評估資料集](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->