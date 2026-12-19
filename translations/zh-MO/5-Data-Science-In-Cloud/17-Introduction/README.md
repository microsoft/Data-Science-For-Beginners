# 雲端數據科學導論 the Cloud

|![ Sketchnote 作者 [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-MO/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| 雲端數據科學：導論 - _繪圖筆記由 [@nitya](https://twitter.com/nitya)_ |


在本課程中，你將學習雲端的基本原則，並了解為甚麼使用雲端服務來執行數據科學專案可能對你有幫助。我們亦會看看一些在雲端執行的數據科學專案例子。 


## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## 甚麼是雲端？

雲端（或雲端運算）是指透過互聯網，按使用量付費使用一系列託管於基礎設施上的運算服務。服務包括儲存、資料庫、網絡、軟件、分析及智能服務等解決方案。 

我們通常將雲端分為公有雲、私有雲和混合雲，分別如下： 

* 公有雲：公有雲由第三方雲端服務供應商擁有及營運，並透過互聯網向公眾提供運算資源。 
* 私有雲：指由單一企業或機構專用的雲端運算資源，其服務和基礎設施由私人網絡維護。 
* 混合雲：將私有雲或內部部署的基礎設施連接至公有雲服務，讓機構選擇不同工作負載和數據的存放位置。

大部分雲端運算服務可分為三類：基礎設施即服務 (IaaS)、平台即服務 (PaaS) 和軟件即服務 (SaaS).

* 基礎設施即服務 (IaaS)：使用者租用伺服器和虛擬機器等 IT 基礎設施 (VM)、儲存空間、網絡和作業系統 
* 平台即服務 (PaaS)：使用者租用用於開發、測試、交付和管理軟件應用程式的環境。使用者無須擔心設定或管理開發所需的底層伺服器、儲存空間、網絡和資料庫基礎設施。 
* 軟件即服務 (SaaS)：使用者可按需求透過互聯網使用軟件應用程式，通常以訂閱方式付費。使用者無須擔心託管和管理軟件應用程式、底層基礎設施或維護工作，例如軟件升級和安全修補。 

Amazon Web Services、Google Cloud Platform 和 Microsoft Azure 是規模最大的雲端供應商之一。

責任由雙方共同承擔：即使供應商負責管理伺服器和軟件
更新，你仍須妥善管理數據權限、存取控制、
設定和保留期限。按使用量付費並不代表設有支出上限。
即使沒有訓練工作正在執行，儲存空間和已佈建的推論端點
仍可能持續產生費用。

## 為甚麼要為數據科學選擇雲端？ 

開發人員和 IT 專業人員選擇使用雲端的原因有很多，包括以下各項：

* 創新：你可以將雲端供應商提供的創新服務整合至應用程式，藉此提升應用程式的能力。
* 靈活性：你只需為所需服務付費，並可從各種服務中作出選擇。通常你可以按使用量付費，並根據不斷變化的需要調整服務。 
* 預算：你無須預先投資購買硬件和軟件，也無須設置和營運本地數據中心，只需為實際使用的服務付費。 
* 可擴展性：資源可按專案需要擴展，應用程式亦可隨時因應外在因素調整運算能力、儲存空間和頻寬。 
* 生產力：你可以專注於業務，而不是花時間處理可由他人管理的工作，例如管理數據中心。 
* 可靠性：雲端運算提供多種持續備份數據的方法，你亦可制定災難復原計劃，確保業務和服務在危機期間仍能持續運作。
* 安全性：你可以運用能加強專案安全性的政策、技術和控制措施。 

 以上是人們選用雲端服務的一些常見原因。現在我們對雲端及其主要優點有了更深入的了解，接下來讓我們仔細看看數據科學家和數據開發人員的工作，以及雲端如何協助他們應對各種挑戰： 

* 儲存大量數據：你無須購買、管理和保護大型伺服器，可直接將數據存放在雲端，並使用 Azure Cosmos DB、Azure SQL Database 和 Azure Data Lake Storage 等解決方案。
* 執行數據整合：數據整合是數據科學的重要環節，能讓你從收集數據轉向採取行動。透過雲端提供的數據整合服務，你可以使用 Data Factory 從不同來源收集、轉換和整合數據，並將其存入單一數據倉庫。 
* 處理數據：處理大量數據需要強大的運算能力，而並非人人都能使用足夠強大的電腦，因此很多人選擇直接利用雲端強大的運算能力來執行和部署解決方案。 
* 使用數據分析服務：Azure Synapse Analytics、Azure Stream Analytics 和 Azure Databricks 等雲端服務可協助你將數據轉化為可採取行動的見解。 
* 使用機器學習和數據智能服務：你無須從頭開始，可以使用雲端供應商提供的機器學習演算法和 AzureML 等服務。你亦可使用語音轉文字、文字轉語音、電腦視覺等認知服務。

## 學習目標及先備知識

以數據生命週期為基礎，說明何時適合使用遠端運算/和儲存，
比較雲端服務的責任分工和成本，並判斷本機
分析是否已足夠。這是一堂閱讀和/研究課程：無須帳戶、部署
或付費資源。接下來兩課將繼續學習 Azure Machine
Learning 中的傳統表格機器學習。

## 雲端數據科學案例 

讓我們看看幾個情境，令這些概念更具體。 
 
### 即時社交媒體情緒分析

這是歷史架構示意圖，並非可執行的練習。截至
本課程檢視日期 (2026 年 12 月 11 日)，即時 X/Twitter 數據須另外取得
經核實的 API 存取權限，並考慮服務條款、私隱、/同意及定價。Azure 串流
資源亦可能產生費用。請勿為本課程的研究
作業佈建這些資源；請使用已取得適當授權的靜態樣本討論設計。

我們先從一個機器學習初學者常會研究的情境開始：即時社交媒體情緒分析。 

假設你經營一個新聞媒體網站，並希望利用即時數據了解讀者可能感興趣的內容。為了了解這一點，你可以建立一個程式，針對與讀者相關的主題，即時分析 Twitter 貼文的情緒。 

你會查看的關鍵指標包括特定主題的推文數量 (標籤) 和情緒；情緒是使用分析工具，針對指定主題進行情緒分析後得出的結果。 

建立此專案所需的步驟如下： 

* 建立事件中樞以串流輸入，收集來自 Twitter 的數據 
* 設定並啟動 Twitter 用戶端應用程式，以呼叫 Twitter Streaming APIs 
* 建立 Stream Analytics 工作 
* 指定工作輸入和查詢 
* 建立輸出接收端並指定工作輸出 
* 啟動工作 

如要查看完整流程，請參閱 [說明文件](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### 科學論文分析

再看看由本課程其中一位作者 [Dmitry Soshnikov](http://soshnikov.com)建立的另一個專案。 

Dmitry 建立了一個分析 COVID 論文的工具。透過檢視這個專案，你將了解如何建立一個從科學論文中擷取知識、獲取見解，並協助研究人員有效瀏覽大量論文的工具。

以下是其中使用的步驟： 

* 使用以下工具擷取及預先處理資訊： [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* 使用 [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) 平行處理
* 使用以下工具儲存和查詢資訊： [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* 使用 Power BI 建立互動式儀表板，以探索和視覺化數據

如要查看完整流程，請瀏覽 [Dmitry 的網誌](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
正如你所見，我們可以透過多種方式利用雲端服務進行數據科學。 

## 註腳

資料來源：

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
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->