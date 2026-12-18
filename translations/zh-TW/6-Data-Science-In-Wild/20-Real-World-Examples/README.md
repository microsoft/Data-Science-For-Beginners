# 現實世界中的資料科學

| ![ 圖解筆記作者： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-TW/20-DataScience-RealWorld.976976229ee11342.webp) |
| :--------------------------------------------------------------------------------------------------------------: |
|               現實世界中的資料科學－ _圖解筆記作者： [@nitya](https://twitter.com/nitya)_               |

我們的學習旅程即將進入尾聲!

我們從資料科學與倫理的定義出發，探索了各種資料分析與視覺化工具和技術，回顧資料科學生命週期，也了解如何透過雲端運算服務擴展並自動化資料科學工作流程。因此，你可能會想知道： _"我究竟該如何將所學應用到真實世界的情境中?"_

在本課程中，我們將探索資料科學在各行各業的實際應用，並深入了解研究、數位人文與永續發展領域的具體案例。我們也會介紹學生專案機會，最後提供實用資源，協助你繼續這段學習旅程!

## 課前測驗

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/38)

## 資料科學＋產業

拜 AI 普及化之賜，開發人員現在更容易將 AI 驅動的決策與資料導向的洞察，設計並整合至使用者體驗和開發工作流程中。以下是資料科學如何「應用」於各行各業實際情境的幾個例子：

 * [Google Flu Trends](https://www.wired.com/2015/10/can-learn-epic-failure-google-flu-trends/) 運用資料科學將搜尋字詞與流感趨勢關聯起來。雖然這種方法有其缺陷，但它讓人們注意到資料導向的醫療預測所帶來的可能性 (與挑戰) 。

 * [UPS 路線預測](https://www.technologyreview.com/2018/11/21/139000/how-ups-uses-ai-to-outsmart-bad-weather/) －說明 UPS 如何運用資料科學與機器學習，考量天氣狀況、交通模式、配送期限等因素，預測最佳配送路線。

 * [紐約市計程車路線視覺化](http://chriswhong.github.io/nyctaxi/) －利用根據 [資訊自由法](https://chriswhong.com/open-data/foil_nyc_taxi/) 取得的資料，呈現紐約市計程車一天的營運情況，幫助我們了解它們如何穿梭於繁忙的城市、賺取多少收入，以及每段行程在每個 24 小時期間內的持續時間。

 <em> [Uber 資料科學工作台](https://eng.uber.com/dsw/) －運用來自數百萬趟 Uber 行程的資料 (包括上車與下車地點、行程時間、偏好路線等) 來自數百萬趟 Uber 行程的資料 </em>每日* 建立資料分析工具，協助做出定價、安全、詐欺偵測與導航決策。

 * [體育分析](https://towardsdatascience.com/scope-of-analytics-in-sports-world-37ed09c39860) －著重於 _預測分析_ (球隊與球員分析——想想 [《魔球》](https://datasciencedegree.wisconsin.edu/blog/moneyball-proves-importance-big-data-big-ideas/) ——以及球迷管理) 和 _資料視覺化_ (球隊與球迷儀表板、比賽等) 並應用於人才發掘、運動博彩與庫存/場館管理。

 * [銀行業的資料科學](https://data-flair.training/blogs/data-science-in-banking/) －突顯資料科學在金融業的價值，應用範圍從風險建模與詐欺偵測，到客戶區隔、即時預測與推薦系統。預測分析也能推動重要措施，例如 [信用評分](https://dzone.com/articles/using-big-data-and-predictive-analytics-for-credit).

 * [醫療保健領域的資料科學](https://data-flair.training/blogs/data-science-in-healthcare/) －介紹醫學影像等應用 (例如 MRI、X 光、CT 掃描)、基因體學 (DNA 定序)、藥物開發 (風險評估、成功率預測)、預測分析 (病患照護與物資供應物流)、疾病追蹤與預防等。

![資料科學在現實世界中的應用](../../../../translated_images/zh-TW/data-science-applications.4e5019cd8790ebac.webp) 圖片來源： [Data Flair：6 個令人驚豔的資料科學應用 ](https://data-flair.training/blogs/data-science-applications/)

圖中展示了其他可應用資料科學技術的領域與案例。想探索其他應用嗎？請參閱下方的 [複習與自學](?id=review-amp-self-study) 單元。

## 資料科學＋研究

| ![ 圖解筆記作者： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-TW/20-DataScience-Research.da434814c51b4ef8.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              資料科學與研究－ _圖解筆記作者： [@nitya](https://twitter.com/nitya)_              |

真實世界的應用通常著重於大規模的產業案例， _研究_ 應用和專案則能從兩個角度帶來助益：

* _創新機會_ －探索先進概念的快速原型製作，並測試新一代應用程式的使用者體驗。
* _部署挑戰_ －探討資料科學技術在真實世界情境中可能造成的傷害或意料之外的後果。

對學生而言，這些研究專案能提供學習與合作機會，增進你對主題的理解，也能拓展你對相關人士或團隊的認識，並促進與感興趣領域中相關人士或團隊的交流。那麼，研究專案有哪些形式，又能帶來什麼影響？

讓我們來看看一個例子—— [MIT Gender Shades 研究](http://gendershades.org/overview.html) 由 Joy Buolamwini 發起 (MIT 媒體實驗室) 並發表了一篇 [具代表性的研究論文](http://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf) 由她與當時任職於 Microsoft Research 的 Timnit Gebru 合著 (當時任職於 Microsoft Research) 研究聚焦於 

 * **研究內容:** 這項研究專案的目標是 _評估自動臉部分析演算法和資料集在性別與膚色方面存在的偏差_ 。 
 * **研究原因:** 臉部分析應用於執法、機場安檢、招聘系統等領域——在這些情境中，不準確的分類 (例如因偏差而造成的分類錯誤) 可能對受影響的個人或群體造成經濟與社會傷害。了解 (並消除或減輕) 偏差，是確保公平使用的關鍵。
 * **研究方法:** 研究人員發現，現有基準資料大多以淺膚色受試者為主，因此整理出一組新的資料集 (超過 1,000 張影像) 並使其 _更加均衡_ 兼顧性別與膚色。研究人員使用這組資料集，評估三種性別分類產品的準確度 (分別來自 Microsoft、IBM 和 Face++). 

結果顯示，雖然整體分類準確度良好，但不同子群體的錯誤率有明顯差異，其中 <strong>錯誤判定性別</strong> 在女性或膚色較深的人身上較常發生，顯示系統存在偏差。

**主要成果:** 提升了人們的認知：資料科學需要更多 _具代表性的資料集_ (以及均衡的子群體) 和更多 _多元共融的團隊_ (具備多元背景) 以便及早發現並消除或減輕 AI 解決方案中的偏差。這類研究也對許多組織制定相關原則與實務做法具有重要作用，協助推動 _負責任的 AI_ 以提升 AI 產品與流程的公平性。


**想了解 Microsoft 的相關研究計畫嗎?** 

* 請參閱 [Microsoft Research 專案](https://www.microsoft.com/research/research-area/artificial-intelligence/?facet%5Btax%5D%5Bmsr-research-area%5D%5B%5D=13556&facet%5Btax%5D%5Bmsr-content-type%5D%5B%5D=msr-project) 中的人工智慧專案。
* 探索以下單位的學生專案： [Microsoft Research 資料科學暑期學校](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/).
* 請參閱 [Fairlearn](https://fairlearn.org/) 專案以及 [Responsible AI](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) 倡議。



## 資料科學＋人文學科

| ![ 圖解筆記作者： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-TW/20-DataScience-Humanities.1d1a155f4d12a667.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              資料科學與數位人文－ _圖解筆記作者： [@nitya](https://twitter.com/nitya)_              |


數位人文 [被定義為](https://digitalhumanities.stanford.edu/about-dh-stanford) 「結合計算方法與人文探究的一系列實務與方法」。 [史丹佛的專案](https://digitalhumanities.stanford.edu/projects) 例如 _"重啟歷史"_ 和 _"詩性思維"_ 展現了 [數位人文與資料科學之間的連結](https://digitalhumanities.stanford.edu/digital-humanities-and-data-science) －強調網路分析、資訊視覺化、空間分析與文字分析等技術，協助我們重新檢視歷史與文學資料集，發掘新的洞見與觀點。

*想探索並拓展這個領域中的專案嗎?*

請參閱 [〈Emily Dickinson 與情緒韻律〉](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671)這是一篇歷史脈絡導覽，由 [Jen Looper](https://twitter.com/jenlooper)撰寫。本文探討文字分析如何幫助我們對熟悉的詩作提出新問題，例如與不同季節相關的詩作，其情緒分數是否有所不同。情緒分數描述的是模型對文字的解讀；它不能證明作者的心理狀態，也不能顯示季節造成了語氣變化。

請利用這份導覽討論資料科學生命週期的各個階段，而不要將其中較舊的服務設定視為目前的部署指示：

 * [`Data Acquisition`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#acquiring-the-dataset) －用來收集適合分析的資料集。可考慮使用 API ( 例如 [Poetry DB API](https://poetrydb.org/index.html)) 或擷取網頁資料  (例如 [Project Gutenberg](https://www.gutenberg.org/files/12242/12242-h/12242-h.htm)) 使用 [Scrapy](https://scrapy.org/).
 * [`Data Cleaning`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#clean-the-data) －說明如何使用 Visual Studio Code 和 Microsoft Excel 等基本工具，格式化、清理並簡化文字。
 * [`Data Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#working-with-the-data-in-a-notebook) －說明如何使用 Python 套件將資料集匯入「筆記本」進行分析 (例如 pandas、numpy 和 matplotlib) 以整理並視覺化資料。
 * [`Sentiment Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#sentiment-analysis-using-cognitive-services) －呈現歷史上的文字分析整合方式。請將其輸出與人類對詩作的解讀進行比較，並思考修辭語言、歷史脈絡與選取偏差會如何影響詮釋。

Azure Language 的情緒分析與意見探勘功能 [預定於 2029 年 3 月 31 日退役](https://learn.microsoft.com/azure/ai-services/language-service/sentiment-opinion-mining/overview)。服務指引建議新專案改用 Microsoft Foundry。若想選擇性地了解這個不同主題，請參閱 [生成式 AI 初學者](https://github.com/microsoft/generative-ai-for-beginners)；本課程的雲端課程仍使用傳統的 Azure Machine Learning。

運用先前課程所學的本機分析與視覺化技巧，比較文字模式、記錄不確定性，並提出另一個問題。這項討論不需要部署至雲端。

> 你可以使用 [數位人文工具組](https://github.com/Digital-Humanities-Toolkit) 中的部分工具，深入探究這些方向


## 資料科學＋永續發展

在此活動中，運用生命週期與視覺化課程所學，評估
一個公開的地理空間案例。你將記錄範圍明確的查詢、解讀一項
視覺化結果並說明其限制。只要使用瀏覽器即可；若無法使用公開
服務，也可以改為進行離線評論。

| ![ 圖解筆記作者： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-TW/20-DataScience-Sustainability.d4097bc684431da6.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              資料科學與永續發展－ _圖解筆記作者： [@nitya](https://twitter.com/nitya)_              |

《 [2030 年永續發展議程](https://sdgs.un.org/2030agenda) 》於 2015 年獲所有聯合國會員國通過，列出 17 項目標，其中包括著重於 <strong>保護地球</strong> 免於退化與氣候變遷的影響。 [Microsoft 永續發展](https://www.microsoft.com/en-us/sustainability) 倡議透過探索科技解決方案的可行方式，支持這些目標並建構更永續的未來，並 [聚焦於 4 項目標](https://dev.to/azure/a-visual-guide-to-sustainable-software-engineering-53hh) ——在 2030 年前實現碳負排、水資源正效益、零廢棄與生物多樣性。

要應對這些挑戰，必須謹慎考量規模與證據。
先從公開的 [Planetary Computer Catalog](https://planetarycomputer.microsoft.com/catalog)
和 [Explorer](https://planetarycomputer.microsoft.com/explore)開始，而非付費運算
環境。 [STAC API](https://planetarycomputer.microsoft.com/docs/reference/stac/)
可讓你依地點與日期搜尋中繼資料。STAC 是 SpatioTemporal Asset
Catalog（時空資產目錄）的縮寫：這是一種描述地理空間觀測資料所在位置與時間的標準方式。

舉例來說，請檢視
[Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2),
選取西雅圖附近的一小塊區域與 2023 年 7 月的日期範圍，並呈現一個
場景。記錄資料集/項目 ID、區域、日期、波段與呈現設定。
雲量、感測器解析度、季節與所選色彩比例尺都會影響
你能從中推論的內容。單一影像無法證明氣候趨勢。

這份 [作業](assignment.md) 包含一個公開的單筆項目中繼資料查詢，以及
本機示意替代方案。兩者都不需要 Azure 訂用帳戶或 Hub
帳戶。複製素材前，請先閱讀各資料集的授權條款與提供者署名要求；
可公開存取不代表每個資料集都適用相同的再利用條款。
大型光柵資料的下載、處理與輸出仍可能產生費用。

2026 年 12 月 11 日，公開目錄 API 傳回了這個範圍明確案例的
中繼資料，並且 `rendered_preview` 已擷取 PNG 並以視覺方式檢視。
這證實了單一場景的公開 API/預覽流程，但不代表所有資料集或
互動式 Explorer 使用者介面都可行。Catalog/Explorer 頁面只傳回了 JavaScript
應用程式外框；單憑這點並不能 <strong>證明</strong> 瀏覽器互動有效。
[Planetary Computer Hub 已於 2024 年 6 月 6 日退役](https://github.com/microsoft/PlanetaryComputer/discussions/347);
；退役公告說明，該託管運算服務與公開的
資料和 API 是不同的服務。歷史版 Hub 操作指引並非本課程的先修要求。
  
思考如何運用資料視覺化，揭露或強化氣候變遷、森林砍伐等領域中的相關洞見。或者思考如何運用這些洞見，打造能促使人們改變行為、以更永續方式生活的新使用者體驗。 

## 資料科學＋學生

我們談過業界與研究中的實際應用，也探討了數位人文與永續發展領域的資料科學應用案例。那麼，身為資料科學初學者，你要如何培養技能並分享專業知識呢？

以下是一些資料科學學生專題範例，希望能帶給你靈感。

 * [MSR 資料科學暑期學校](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/#!projects) 與 GitHub 合作的 [專題](https://github.com/msr-ds3) 探索的主題包括：
    - [警察使用武力中的種族偏見](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2019-replicating-an-empirical-analysis-of-racial-differences-in-police-use-of-force/) | [Github](https://github.com/msr-ds3/stop-question-frisk)
    - [紐約市地鐵系統的可靠性](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2018-exploring-the-reliability-of-the-nyc-subway-system/) | [Github](https://github.com/msr-ds3/nyctransit)
 * [數位化物質文化：探索西爾卡普的社會經濟分布](https://claremont.maps.arcgis.com/apps/Cascade/index.html?appid=bdf2aef0f45a4674ba41cd373fa23afc)— 由 [Ornella Altunyan](https://twitter.com/ornelladotcom) 與克萊蒙特團隊合作，使用 [ArcGIS StoryMaps](https://storymaps.arcgis.com/).

## 🚀 挑戰

搜尋推薦新手友善資料科學專題的文章，例如 [這 50 個主題領域](https://www.upgrad.com/blog/data-science-project-ideas-topics-beginners/) 或 [這 21 個專題構想](https://www.intellspot.com/data-science-project-ideas) 或 [這 16 個附有原始碼的專題](https://data-flair.training/blogs/data-science-project-ideas/) 你可以拆解並重新組合這些專題。別忘了記錄你的學習歷程，並與大家分享你的見解。

## 課後測驗

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/39)

## 複習與自主學習

想探索更多應用案例嗎？以下是幾篇相關文章：

 * [資料科學的 17 種應用與案例](https://builtin.com/data-science/data-science-applications-examples) — 2021 年 7 月
 * [現實世界中 11 個令人驚豔的資料科學應用](https://myblindbird.com/data-science-applications-real-world/) — 2021 年 5 月
 * [真實世界中的資料科學](https://towardsdatascience.com/data-science-in-the-real-world/home) — 文章集
 * [12 個真實世界的資料科學應用案例](https://www.scaler.com/blog/data-science-applications/) — 2024 年 5 月
 * 資料科學應用於： [教育](https://data-flair.training/blogs/data-science-in-education/), [農業](https://data-flair.training/blogs/data-science-in-agriculture/), [金融](https://data-flair.training/blogs/data-science-in-finance/), [電影](https://data-flair.training/blogs/data-science-at-movies/), [醫療保健](https://onlinedegrees.sandiego.edu/data-science-health-care/) 以及更多領域。

## 作業

[探索 Planetary Computer 資料集](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->