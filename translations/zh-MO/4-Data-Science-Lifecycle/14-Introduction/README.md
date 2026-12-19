# 資料科學導論 Lifecycle

|![ Sketchnot由 [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-MO/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| 資料科學生命週期導論－ _手繪筆記由 [@nitya](https://twitter.com/nitya)_ |

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## 學習目標與先備知識

以第 1 至 8 課的內容為基礎：區分資料擷取、處理及維護方面的決策；
提出可衡量的持份者問題；並評估資料集是否能夠支援
這些問題。作業會使用隨附的的士 CSV 檔，以及第 7 課介紹的基本 pandas
(或試算表檢視器)。你不需要雲端帳戶。

到目前為止，你大概已經意識到資料科學是一個流程。這個流程可以分為 5 個階段：

- 擷取
- 處理
- 分析
- 傳達
- 維護


本課重點介紹生命週期的 3 個部分：擷取、處理和維護。

![資料科學生命週期示意圖](../../../../translated_images/zh-MO/data-science-lifecycle.a1e362637503c4fb.webp)
> 照片由 [加州大學柏克萊分校資訊學院提供](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## 擷取

開始作業前，請使用課程的 Python 環境，並開啟
`notebook.ipynb` 此課程目錄作為工作目錄。無需 Azure
帳戶：的士範例已包含在儲存庫中。

生命週期的第一個階段非常重要，因為後續階段都依賴它。這個階段實際上結合了兩個階段：取得資料，以及界定需要處理的目的和問題。 
界定專案目標需要深入了解相關問題或疑問。首先，我們需要找出並聯絡有待解決問題的人士。他們可能是企業的持份者或專案的資助者，能協助確定哪些人或事會從專案中受益，以及他們需要甚麼、為甚麼需要。明確界定的目標應可衡量和量化，以便界定可接受的成果。 

資料科學家可能會提出的問題：

-	以往有人處理過這個問題嗎？有甚麼發現？
-	所有相關人士都理解這個目的和目標嗎？
-	有沒有含糊之處？如何減少？
-	有哪些限制？
-	最終成果可能會是甚麼樣子？
-	有多少資源 (（時間、人手、運算資源）) 可供使用？

接下來是找出、收集，最後探索達成上述目標所需的資料。在這個擷取階段，資料科學家亦必須評估資料的數量和質素。這需要進行一些資料探索，以確認已取得的資料能否支援達成預期成果。  

資料科學家可能會就資料提出的問題：

-	我目前有哪些可用資料？
-	誰擁有這些資料？
-	有哪些私隱方面的疑慮？ 
-	我是否有足夠資料解決這個問題？
-	資料質素是否符合處理這個問題的要求？
-	如果我從這些資料中發現其他資訊，我們是否應考慮更改或重新界定目標？

## 處理

生命週期的處理階段着重發掘資料中的模式，以及建立模型。處理階段採用的一些技術需要運用統計方法來找出模式。通常，人手處理大型資料集會十分費時，因此會依靠電腦加快流程，承擔繁重工作。本階段亦是資料科學與機器學習交會之處。正如你在第一課所學，機器學習是建立模型以理解資料的過程。模型呈現資料中變數之間的關係，有助預測結果。

本階段常用的技術會在 ML for Beginners 課程中介紹。請瀏覽以下連結，了解更多：

- [分類](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification)：將資料整理成不同類別，以便更有效地使用。
- [分群](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering)：將資料分組，形成相似的群組。
- [迴歸](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression)：確定變數之間的關係，以預測或推算數值。

## 維護

在生命週期示意圖中，你可能留意到維護位於擷取和處理之間。維護是持續管理、儲存和保護資料的過程，貫穿整個專案，應在專案的每個階段都納入考量。 

### 儲存資料

資料儲存方式和位置方面的考量，會影響儲存成本，以及存取資料的速度和效能。這類決策未必會由資料科學家單獨作出，但資料科學家可能需要根據資料的儲存方式，選擇如何處理資料。

以下是現代資料儲存系統中可能影響這些選擇的一些方面： 

**內部部署、外部託管、公有雲或私有雲**

<strong>內部部署</strong> 是指在機構所在地的基礎架構上託管和管理資料； <strong>外部託管</strong> 是指在其他地方託管資料。公有雲供應商會讓不同客戶共用底層基礎架構，同時以邏輯方式隔離各自的資源。你仍須選擇合適的區域、存取控制、資料保留設定和資料保護措施；使用雲端服務並不代表可以免除這些責任。私有雲只供單一機構使用，可設於內部或外部。你將在 [雲端課程](../../5-Data-Science-In-Cloud/README.md).

<strong>冷資料與熱資料</strong>

訓練模型時，你可能需要更多訓練資料。如果你對模型感到滿意，之後仍會有更多資料加入，讓模型繼續發揮作用。無論如何，隨着資料量增加，儲存和存取資料的成本亦會上升。將較少使用的冷資料與經常存取的熱資料分開，透過硬件或軟件服務儲存資料，可能會更便宜。與熱資料相比，存取冷資料時可能需要較長時間才能擷取。

### 管理資料

處理資料時，你可能會發現部分資料需要清理，可採用專門課程中介紹的一些技巧，該課程聚焦於 [資料準備](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) 以建立準確的模型。新資料到達時，亦需要採用一些相同的方法，以維持一致的質素。部分專案會使用自動化工具，在資料移至最終位置前進行清理、彙總和壓縮。Azure Data Factory 就是這類工具的一個例子。

### 保護資料

資料保護的主要目標之一，是確保處理資料的人員能夠控制收集哪些資料，以及資料在甚麼情境下使用。保障資料安全包括限制存取權限，只讓有需要的人員存取；遵守當地法律和規例；以及維持道德標準，正如 [道德課程](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

所介紹。以下是團隊可能採取的一些安全措施：

- 確認所有資料均已加密
- 向客戶說明其資料的使用方式
- 撤銷已離開專案的人員的資料存取權限 
- 只讓特定專案成員修改資料


## 🚀 挑戰

資料科學生命週期有許多不同版本，每個階段的名稱和階段數目可能不同，但都包含本課提及的相同流程。

探索 [Team Data Science Process 生命週期](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) 和 [跨行業資料探勘標準流程](https://www.datascience-pm.com/crisp-dm-2/)。列出兩者的 3 項相同之處和不同之處。

|Team Data Science Process (TDSP)|跨行業資料探勘標準流程 (CRISP-DM)|
|--|--|
|![Team Data Science 生命週期](../../../../translated_images/zh-MO/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Data Science Process Alliance 圖片](../../../../translated_images/zh-MO/CRISP-DM.8bad2b4c66e62aa7.webp) |
| 圖片由 [Microsoft 提供](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | 圖片由 [Data Science Process Alliance 提供](https://www.datascience-pm.com/crisp-dm-2/) |

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## 複習與自學

應用資料科學生命週期涉及多種角色和任務，其中有些人可能專注於某個階段的特定部分。Team Data Science Process 提供了一些資源，說明專案中可能涉及的角色和任務。

* [Team Data Science Process 的角色和任務](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [執行資料科學任務：探索、建模和部署](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## 作業

[評估資料集](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->