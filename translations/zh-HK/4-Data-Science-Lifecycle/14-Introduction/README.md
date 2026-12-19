# 數據科學入門 Lifecycle

|![ Sketchnot繪製者 [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-HK/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| 數據科學生命週期簡介 - _繪圖者 [@nitya](https://twitter.com/nitya)_ |

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## 學習目標和先備知識

承接第 1 至 8 課的內容：分辨資料擷取、處理和維護方面的決策；
提出可衡量的持份者問題；並評估資料集是否能夠支援這些
問題。本作業會使用隨附的的士 CSV 檔案，以及第 7 課介紹的基本 pandas
(或試算表檢視器)。你不需要雲端帳戶。

到目前為止，你大概已經明白數據科學是一個流程。這個流程可以分為 5 個階段：

- 擷取
- 處理
- 分析
- 溝通
- 維護


本課會聚焦於生命週期的 3 個部分：擷取、處理和維護。

![數據科學生命週期示意圖](../../../../translated_images/zh-HK/data-science-lifecycle.a1e362637503c4fb.webp)
> 相片由 [柏克萊資訊學院提供](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## 擷取

開始作業前，請使用課程的 Python 環境，並以本課的目錄作為工作目錄開啟
`notebook.ipynb` 。本課程不需要 Azure
帳戶：的士範例已包含在儲存庫中。

生命週期的第一個階段非常重要，因為後續階段都會依賴它。實際上，這個階段結合了兩個部分：取得資料，以及界定需要處理的目的和問題。 
界定專案目標需要深入了解問題或疑問的背景。首先，我們需要找出並接觸那些需要解決問題的人。他們可能是企業的持份者或專案贊助者，能協助找出哪些人或事物會受惠於這個專案，以及他們需要甚麼和為甚麼需要。明確界定的目標應該可以衡量和量化，以便訂明可接受的結果。 

數據科學家可能會問的問題：

-	以前有人處理過這個問題嗎？有甚麼發現？
-	所有相關人士是否都理解目的和目標？
-	是否存在含糊之處？如何減少這些含糊之處？
-	有哪些限制？
-	最終結果可能會是甚麼樣子？
-	有多少資源 (（時間、人手、運算資源）) 可供使用？

接下來要找出、收集，最後探索實現這些既定目標所需的資料。在這個資料擷取階段，數據科學家亦必須評估資料的數量和質素。這需要進行一些資料探索，以確認已取得的資料能否協助達成預期結果。  

數據科學家可能會問的資料相關問題：

-	我目前有哪些可用資料？
-	這些資料由誰擁有？
-	有哪些私隱方面的疑慮？ 
-	我有足夠資料解決這個問題嗎？
-	這些資料的質素是否足以應付這個問題？
-	如果我從這些資料中發現更多資訊，我們是否應考慮更改或重新界定目標？

## 處理

生命週期的處理階段着重在資料中找出模式，以及建立模型。處理階段使用的一些技術會運用統計方法來揭示模式。對人類而言，處理大型資料集通常是繁瑣的工作，因此會依靠電腦代勞，以加快流程。數據科學和機器學習亦會在這個階段交匯。正如你在第一課所學，機器學習是建立模型以理解資料的流程。模型代表資料中變數之間的關係，有助預測結果。

本階段常用的技術會在 ML for Beginners 課程中介紹。請按連結了解更多：

- [分類](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification)：將資料整理成不同類別，以便更有效地使用。
- [分群](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering)：將資料分成相似的群組。
- [迴歸](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression)：確定變數之間的關係，以預測或推算數值。

## 維護

在生命週期示意圖中，你可能留意到維護位於擷取和處理之間。維護是持續管理、儲存和保護資料的流程，貫穿整個專案，因此應在整個專案過程中加以考慮。 

### 儲存資料

資料儲存方式和位置的考量，會影響儲存成本，以及存取資料的速度和效能。數據科學家不太可能獨自作出這類決策，但可能需要根據資料的儲存方式，決定如何處理資料。

以下是現代資料儲存系統中一些會影響這些選擇的方面： 

**內部部署、外部部署、公有雲或私有雲**

<strong>內部部署</strong> 是指在你所屬機構的地點，使用基礎設施託管和管理資料； <strong>外部部署</strong> 是指在其他地方託管資料。公有雲供應商會讓不同客戶共用底層基礎設施，同時在邏輯上分隔各自的資源。你仍須選擇合適的區域、存取控制、保留設定和資料保護措施；使用雲端並不代表可以免除這些責任。私有雲只供一個機構使用，可在內部或外部部署。你會在 [雲端課程](../../5-Data-Science-In-Cloud/README.md).

**中探索這些選擇。冷資料與熱資料**

訓練模型時，你可能需要更多訓練資料。如果你對模型感到滿意，之後仍會有更多資料到來，供模型發揮作用。無論如何，隨着資料不斷累積，儲存和存取資料的成本都會增加。把較少使用的資料（稱為冷資料）與經常存取的資料（稱為熱資料）分開存放，可透過硬件或軟件服務降低儲存成本。如果需要存取冷資料，與熱資料相比，擷取時間可能會稍長。

### 管理資料

處理資料時，你可能會發現有些資料需要清理，可使用資料準備課程中介紹的一些技術，該課程會講解如何 [準備資料](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) 以建立準確的模型。新資料到來時，也需要使用部分相同的工具，維持一致的質素。有些專案會使用自動化工具，在資料移至最終位置前進行清理、彙總和壓縮。Azure Data Factory 就是這類工具的其中一個例子。

### 保護資料

保護資料的主要目標之一，是確保處理資料的人員能掌控收集哪些資料，以及資料會在甚麼情境下使用。保障資料安全包括限制存取權，只允許有需要的人存取；遵守當地法律和規例；以及維持道德標準，正如 [道德課程](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

中所述。以下是團隊可能採取的一些安全措施：

- 確認所有資料都已加密
- 向客戶說明其資料的用途
- 取消已離開專案的人員的資料存取權 
- 只允許指定的專案成員修改資料


## 🚀 挑戰

數據科學生命週期有許多不同版本，各步驟的名稱和階段數目可能不同，但都包含本課提及的相同流程。

探索 [團隊數據科學流程生命週期](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) 以及 [跨行業資料探勘標準流程](https://www.datascience-pm.com/crisp-dm-2/)。列出兩者 3 個相同之處和不同之處。

|團隊數據科學流程 (TDSP)|跨行業資料探勘標準流程 (CRISP-DM)|
|--|--|
|![數據科學生命週期](../../../../translated_images/zh-HK/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![數據科學流程聯盟圖片](../../../../translated_images/zh-HK/CRISP-DM.8bad2b4c66e62aa7.webp) |
| 圖片由 [Microsoft 提供](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | 圖片由 [數據科學流程聯盟提供](https://www.datascience-pm.com/crisp-dm-2/) |

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## 複習與自學

應用數據科學生命週期涉及多種角色和任務，有些人可能會專注於各階段的特定部分。團隊數據科學流程提供一些資源，說明專案中可能涉及的角色和任務類型。

* [團隊數據科學流程的角色和任務](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [執行數據科學任務：探索、建模和部署](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## 作業

[評估資料集](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->