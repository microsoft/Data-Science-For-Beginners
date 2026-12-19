# 雲端資料科學導論 the Cloud

|![ Sketchnote 作者： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-TW/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| 雲端資料科學：導論 - _圖解筆記由 [@nitya](https://twitter.com/nitya)_ |


在本課程中，你將學習雲端的基本原則，接著了解使用雲端服務執行資料科學專案的好處，並看看一些在雲端執行的資料科學專案範例。 


## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## 什麼是雲端？

雲端或雲端運算，是透過網際網路提供各式各樣的隨用隨付運算服務，這些服務由基礎架構託管。服務包括儲存空間、資料庫、網路、軟體、分析和智慧型服務等解決方案。 

我們通常將雲端區分為公用、私人和混合雲，定義如下： 

* 公用雲：公用雲由第三方雲端服務提供者擁有並營運，並透過網際網路向大眾提供運算資源。 
* 私人雲：指由單一企業或組織專用的雲端運算資源，其服務和基礎架構維護於私人網路上。 
* 混合雲：將私人雲端或內部部署基礎架構與公用雲端服務連結，讓組織能選擇不同工作負載和資料的存放位置。

大多數雲端運算服務可分為三種類別：基礎架構即服務 (IaaS)、平台即服務 (PaaS) 和軟體即服務 (SaaS).

* 基礎架構即服務 (IaaS)：使用者租用伺服器和虛擬機器等 IT 基礎架構 (VM)、儲存空間、網路、作業系統 
* 平台即服務 (PaaS)：使用者租用用於開發、測試、交付和管理軟體應用程式的環境。使用者不必擔心設定或管理開發所需的底層伺服器、儲存空間、網路和資料庫基礎架構。 
* 軟體即服務 (SaaS)：使用者可透過網際網路依需求存取軟體應用程式，通常採用訂閱制。使用者不必擔心託管和管理軟體應用程式、底層基礎架構或維護工作，例如軟體升級和安全性修補。 

規模最大的雲端服務提供者包括 Amazon Web Services、Google Cloud Platform 和 Microsoft Azure。

責任由雙方共同承擔：即使服務提供者負責管理伺服器和軟體
更新，您仍須妥善設定資料權限、存取控制、
組態和資料保留方式。隨用隨付並不代表設有支出上限。
即使沒有執行訓練
工作，儲存空間和已佈建的推論端點仍可能持續產生費用。

## 為什麼要為資料科學選擇雲端？ 

開發人員和 IT 專業人員選擇使用雲端有許多原因，包括：

* 創新：您可以將雲端服務提供者打造的創新服務整合至應用程式，為應用程式注入強大功能。
* 彈性：您只需為所需的服務付費，並可從各式各樣的服務中進行選擇。通常採用隨用隨付模式，並依照不斷變化的需求調整服務。 
* 預算：您無須預先投資購買硬體和軟體，也不必設定和營運內部資料中心，只需為實際使用的資源付費。 
* 可擴充性：資源可依專案需求調整規模，讓應用程式隨時根據外部因素增加或減少運算能力、儲存空間和頻寬。 
* 生產力：您可以專注於業務，而不必花時間處理可交由他人管理的工作，例如管理資料中心。 
* 可靠性：雲端運算提供多種方式，可持續備份資料；您也可以設定災害復原計畫，讓業務和服務即使在危機時期也能持續運作。
* 安全性：您可以運用各種原則、技術和控制措施，強化專案的安全性。 

 以上是人們選擇使用雲端服務的一些常見原因。現在我們對雲端及其主要優點有了更深入的了解，接著更具體地看看資料科學家和資料開發人員的工作，以及雲端如何協助他們克服可能遇到的各種挑戰： 

* 儲存大量資料：您不必購買、管理和保護大型伺服器，而是可以直接將資料儲存在雲端，並使用 Azure Cosmos DB、Azure SQL Database 和 Azure Data Lake Storage 等解決方案。
* 執行資料整合：資料整合是資料科學不可或缺的一環，可協助您從收集資料進一步採取行動。利用雲端提供的資料整合服務，您可以透過 Data Factory 從各種來源收集、轉換和整合資料，並存入單一資料倉儲。 
* 處理資料：處理大量資料需要強大的運算能力，而不是每個人都能使用足夠強大的電腦，因此許多人選擇直接運用雲端龐大的運算能力來執行和部署解決方案。 
* 使用資料分析服務：Azure Synapse Analytics、Azure Stream Analytics 和 Azure Databricks 等雲端服務，可協助您將資料轉化為可付諸行動的深入解析。 
* 使用機器學習和資料智慧服務：您不必從頭開始，可以使用雲端服務提供者提供的機器學習演算法，例如 AzureML。您也可以使用語音轉文字、文字轉語音、電腦視覺等認知服務。

## 學習目標與先備知識

以資料生命週期為基礎，說明何時適合使用遠端運算/與儲存空間，
比較雲端服務的責任與成本，並判斷何時本機
分析已足夠。這是一堂閱讀/與研究課程：不需要帳戶、部署
或付費資源。接下來兩堂課將繼續使用 Azure Machine
Learning 探討傳統表格式機器學習。

## 雲端資料科學範例 

讓我們看看幾個情境，讓這些概念更具體。 
 
### 即時社群媒體情緒分析

這是歷史架構示意圖，並非可執行的練習。截至
本課程審查日期 (2026 年 12 月 11 日)，即時 X/Twitter 資料需要另行取得經
核准的 API 存取權、遵守服務條款，並作出隱私權、/同意和定價方面的決策。Azure 串流
資源也可能產生費用。請勿為本課程的研究
作業佈建這些資源；請使用授權適當的靜態範例來討論此設計。

我們先從一個機器學習初學者常研究的情境開始：即時分析社群媒體情緒。 

假設您經營一個新聞媒體網站，想運用即時資料了解讀者可能感興趣的內容。您可以建立一個程式，針對與讀者相關的主題，對 Twitter 貼文資料執行即時情緒分析。 

您會查看的關鍵指標包括特定主題的推文數量 (主題標籤) 和情緒；情緒是透過針對指定主題執行情緒分析的分析工具判定。 

建立此專案所需的步驟如下： 

* 建立事件中樞以串流輸入，收集來自 Twitter 的資料 
* 設定並啟動 Twitter 用戶端應用程式，以呼叫 Twitter Streaming API 
* 建立 Stream Analytics 作業 
* 指定作業輸入和查詢 
* 建立輸出接收端並指定作業輸出 
* 啟動作業 

若要查看完整流程，請參閱 [文件](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### 科學論文分析

再來看看由本課程作者之一 [Dmitry Soshnikov](http://soshnikov.com)建立的另一個專案。 

Dmitry 建立了一項分析 COVID 論文的工具。透過檢視此專案，您將了解如何建立工具，從科學論文中擷取知識、獲得深入解析，並協助研究人員有效瀏覽大量論文。

以下是使用的各個步驟： 

* 使用 [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* 擷取並預先處理資訊 [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) 以平行處理方式加速處理
* 使用 [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* 建立互動式儀表板，使用 Power BI 探索和視覺化資料

若要查看完整流程，請造訪 [Dmitry 的部落格](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
如您所見，我們可以運用雲端服務，以多種方式執行資料科學。 

## 註腳

來源：

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## 課後測驗

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## 作業

[市場研究](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->