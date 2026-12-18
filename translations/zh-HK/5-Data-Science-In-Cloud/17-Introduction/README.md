# 資料科學導論 the Cloud

|![ Sketchnote 作者 [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-HK/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| 雲端資料科學：簡介 - _手繪筆記由 [@nitya](https://twitter.com/nitya)_ |


在本課堂中，你會學習雲端的基本原則，然後了解使用雲端服務執行資料科學專案有何好處，並會看看一些在雲端執行的資料科學專案例子。 


## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## 甚麼是雲端？

雲端或雲端運算，是指透過互聯網提供各種按使用量付費的運算服務，並由基建託管。服務包括儲存、資料庫、網絡、軟件、分析及智能服務等方案。 

我們通常會將雲端分為公有雲、私有雲及混合雲，分別如下： 

* 公有雲：公有雲由第三方雲端服務供應商擁有和營運，並透過互聯網向公眾提供運算資源。 
* 私有雲：指由單一企業或機構專用的雲端運算資源，服務和基建由私人網絡維護。 
* 混合雲：連接私有雲或內部部署基建與公有雲服務，讓機構可選擇不同工作負載和資料的存放位置。

大部分雲端運算服務分為三類：基礎設施即服務 (IaaS)、平台即服務 (PaaS) 和軟件即服務 (SaaS).

* 基礎設施即服務 (IaaS)：使用者租用伺服器和虛擬機器等 IT 基礎設施 (VM)、儲存空間、網絡和作業系統 
* 平台即服務 (PaaS)：使用者租用開發、測試、交付及管理軟件應用程式的環境。使用者無須擔心設定或管理開發所需的底層伺服器、儲存空間、網絡和資料庫基建。 
* 軟件即服務 (SaaS)：使用者可按需要透過互聯網使用軟件應用程式，通常以訂閱方式付費。使用者無須擔心託管和管理軟件應用程式、底層基建或維護工作，例如軟件升級和安全修補。 

一些最大的雲端供應商包括 Amazon Web Services、Google Cloud Platform 和 Microsoft Azure。

責任由雙方分擔：即使供應商負責管理伺服器和軟件更新
，你仍須妥善處理資料權限、存取控制、
設定和保留期限等決定。按使用量付費並不代表設有開支上限。
即使沒有執行任何訓練工作
，儲存空間和已配置的推論端點仍可能持續產生費用。

## 為甚麼選擇雲端進行資料科學？ 

開發人員和 IT 專業人士選擇使用雲端有很多原因，包括：

* 創新：你可以將雲端供應商提供的創新服務整合至應用程式，為應用程式注入新功能。
* 靈活性：你只需為所需服務付費，並可從眾多服務中選擇。通常你可按使用量付費，並根據不斷變化的需求調整服務。 
* 預算：你無須預先投資購買硬件和軟件、設置及營運本地資料中心，只需為實際使用的服務付費。 
* 可擴展性：資源可按專案需求擴展，讓應用程式在任何時候都能因應外在因素調整所需的運算能力、儲存空間和頻寬。 
* 生產力：你可以專注業務，無須花時間處理可交由他人管理的工作，例如管理資料中心。 
* 可靠性：雲端運算提供多種持續備份資料的方法，你亦可制定災難復原計劃，確保業務和服務在危機期間仍能持續運作。
* 安全性：你可以運用各種政策、技術和控制措施，提升專案的安全性。 

 以上是人們選擇使用雲端服務的一些常見原因。現在我們更了解雲端是甚麼及其主要優點，接下來會深入探討資料科學家和資料開發人員的工作，以及雲端如何協助他們應對各種挑戰： 

* 儲存大量資料：你無須購買、管理和保護大型伺服器，可以使用 Azure Cosmos DB、Azure SQL Database 和 Azure Data Lake Storage 等方案，直接將資料儲存在雲端。
* 進行資料整合：資料整合是資料科學的重要一環，讓你由收集資料過渡至採取行動。使用雲端提供的資料整合服務，你可以透過 Data Factory 收集、轉換和整合不同來源的資料，並存入單一資料倉庫。 
* 處理資料：處理大量資料需要強大的運算能力，而並非人人都能使用效能足夠的電腦，因此很多人會直接利用雲端強大的運算能力來執行和部署解決方案。 
* 使用資料分析服務：Azure Synapse Analytics、Azure Stream Analytics 和 Azure Databricks 等雲端服務可協助你將資料轉化為可付諸行動的見解。 
* 使用機器學習和資料智能服務：你無須從頭開始，可以使用雲端供應商提供的機器學習演算法，例如 AzureML 等服務。你亦可以使用認知服務，例如語音轉文字、文字轉語音、電腦視覺等。

## 學習目標及先備知識

運用資料生命週期，說明何時適合使用遠端運算/和儲存空間，
比較雲端服務的責任分工和成本，並判斷何時只需本機
分析。這是一堂閱讀及/研究課，不需要帳戶、部署
或付費資源。接下來兩堂課會繼續介紹 Azure Machine
Learning 中的傳統表格機器學習。

## 雲端資料科學例子 

我們來看看幾個情境，讓這些概念更具體。 
 
### 即時社交媒體情緒分析

這是過往的架構示例，並非可執行的練習。截至
本課程審核日期 (2026年12月11日)，即時 X/Twitter 資料需要另行申請並取得
已核實的 API 存取權，並處理服務條款、私隱/同意決定及定價。Azure 串流
資源亦可能產生費用。請勿為本課的研究
作業配置這些資源；請使用適當授權的靜態範例來討論設計。

我們先從一個機器學習初學者常會研究的情境開始：即時社交媒體情緒分析。 

假設你營運一個新聞媒體網站，並想利用即時資料了解讀者可能感興趣的內容。為了深入了解，你可以建立一個程式，針對與讀者相關的主題，對 Twitter 貼文資料進行即時情緒分析。 

你會查看的關鍵指標包括特定主題的推文數量 (主題標籤) 和情緒，而情緒是透過分析工具對指定主題進行情緒分析後得出的。 

建立此專案所需的步驟如下： 

* 建立用於串流輸入的事件中樞，以收集 Twitter 資料 
* 設定並啟動 Twitter 用戶端應用程式，以呼叫 Twitter Streaming APIs 
* 建立 Stream Analytics 工作 
* 指定工作輸入和查詢 
* 建立輸出接收端並指定工作輸出 
* 啟動工作 

如要查看完整流程，請參閱 [說明文件](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### 科學論文分析

再看看由本課程其中一位作者 [Dmitry Soshnikov](http://soshnikov.com)建立的另一個專案。 

Dmitry 建立了一個分析 COVID 論文的工具。透過查看這個專案，你會了解如何建立一個工具，從科學論文中提取知識、得出見解，並協助研究人員有效地瀏覽大量論文。

以下是所用的各個步驟： 

* 使用 [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* 將資料處理工作平行化，方法是使用 [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) 來平行處理
* 使用 [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* 建立互動式儀表板，利用 Power BI 探索和視覺化資料

如要查看完整流程，請瀏覽 [Dmitry 的網誌](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
正如你所見，我們可以透過多種方式利用雲端服務進行資料科學。 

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
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->