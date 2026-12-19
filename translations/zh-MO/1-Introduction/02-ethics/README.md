# 數據倫理簡介

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-MO/02-Ethics.728d166895302ab0.webp)|
|:---:|
| 數據科學倫理 - _Sketchnote 由 [@nitya 繪製](https://twitter.com/nitya)_ |

---

我們都是生活在數據化世界中的數據公民。

數據市場讓機構可以交換數據集。作為 <strong>應用程式開發人員</strong>, 我們可以在使用者體驗中整合數據驅動的洞見和演算法自動化，但數據可用並不代表獲得許可、數據質素良好或適合使用。我們亦必須考慮演算法大規模使用時可能造成的傷害。

對於 <strong>數據科學家</strong>, 大量個人及行為數據讓詳細的個人分析成為可能。這些分析結果可能在當事人不知情的情況下影響決策。這帶來了有關私隱、自主權、知情同意，以及收集數據是否必要等問題。本文所述原則並不取決於對全球數據量的特定預測。

數據倫理是 _必要的防護措施_ 有助我們在數據科學和工程中盡量減少潛在傷害及意外後果。以下 Gartner 2020 年插圖是業界關注這些議題的歷史例子，並非目前的預測。

![Gartner 的人工智能炒作週期 - 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

本課堂將探討令人着迷的數據倫理領域——從核心概念和挑戰，到案例研究，以及治理等應用人工智能概念——協助與數據及人工智能打交道的團隊和機構建立倫理文化。




## 學習目標及先備知識

以第 01 課的數據科學流程為基礎，識別受影響人士、區分倫理疑慮與法律裁定，並提出實際的保障措施。毋須編程或帳戶。歷史案例用以說明原則，並非最新的法律建議。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## 基本定義

首先了解基本術語。

「倫理」一詞源自 [希臘詞語「ethikos」](https://en.wikipedia.org/wiki/Ethics) (及其詞根「ethos」) 意指 _品格或道德本質_. 

<strong>倫理</strong> 關乎規範我們在社會中行為的共同價值觀和道德原則。倫理並非建基於法律，而是建基於
廣受認同的「是非」準則。然而，倫理考量可以影響企業管治措施和政府規例，從而提高遵規誘因。

<strong>數據倫理</strong> 是 [倫理學的新分支](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) 「研究和評估與以下事項相關的道德問題： _數據、演算法及相關實踐_". 在此， **"數據"** 着重與生成、記錄、整理、處理、傳播、分享及使用相關的行為， **"演算法"** 着重人工智能、代理、機器學習及機械人，而 **"實踐"** 則着重負責任創新、編程、駭客行為及倫理守則等議題。」

<strong>應用倫理</strong> 是 [道德考量的實際應用](https://en.wikipedia.org/wiki/Applied_ethics)。這是調查倫理問題的過程，涉及 _現實世界中的行為、產品及流程_, 然後採取糾正措施，使其符合我們的倫理價值觀。

<strong>倫理文化</strong> 關乎 [_將應用倫理付諸實踐_ 應用倫理](https://hbr.org/2019/05/how-to-design-an-ethical-organization) 以確保我們的倫理原則和實踐在整個機構內以一致且可擴展的方式獲得採納。成功的倫理文化會訂立全機構適用的倫理原則，提供切實的遵規誘因，並透過鼓勵和推廣機構各層級所期望的行為來鞏固倫理規範。


## 倫理概念

本節將討論以下概念： <strong>共同價值觀</strong> (原則) 和 <strong>倫理挑戰</strong> (問題) 與數據倫理相關的內容，並探討 <strong>案例研究</strong> 協助你在現實情境中理解這些概念。

### 1. 倫理原則

每項數據倫理策略都始於訂立 _倫理原則_ ——描述可接受行為並指引我們在數據及人工智能專案中採取合規行動的「共同價值觀」。你可以在個人或團隊層面訂立這些原則。不過，大多數大型機構會在 _人工智能倫理_ 使命宣言或框架中列明這些原則，並在企業層面訂立，要求所有團隊一致執行。

**例子:** Microsoft 的 [負責任人工智能](https://www.microsoft.com/en-us/ai/responsible-ai) 使命宣言如下： _"我們致力推動以人為本、由倫理原則引領的人工智能發展"_ ——下方的框架列出 6 項倫理原則：

![Microsoft 的負責任人工智能](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

讓我們簡要了解這些原則。 _透明度_ 和 _問責_ 是其他原則所建基的根本價值觀——讓我們由此開始：

* [<strong>問責</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) 令從業人員對其數據及人工智能營運 _負責_ 並確保遵守這些倫理原則。
* [<strong>透明度</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) 確保數據及人工智能相關行動 _易於理解_ (可供詮釋) 讓使用者明白決策的內容及原因。
* [<strong>公平</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) 着重確保人工智能公平對待 _所有人_ 並處理數據及系統中任何系統性或隱性的社會技術偏見。
* [<strong>可靠性及安全</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) 確保人工智能的行為 _一致_ 符合既定價值觀，盡量減少潛在傷害或意外後果。
* [<strong>私隱及安全</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) 關乎了解數據來源脈絡，並向使用者提供 _數據私隱及相關保障_ 。
* [<strong>包容性</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) 關乎有意識地設計人工智能方案，並調整方案以滿足 _廣泛的人類需求_ 及能力。

> 🚨 想一想你的數據倫理使命宣言可以是怎樣。參考其他機構的人工智能倫理框架——以下是一些例子： [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles)和 [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/)。它們有哪些共同價值觀？這些原則與它們所從事的人工智能產品或行業有何關係？

### 2. 倫理挑戰

訂立倫理原則後，下一步是評估我們在數據及人工智能方面的行為，看看是否符合這些共同價值觀。請從以下兩類行為思考： _數據收集_ 和 _演算法設計_. 

在數據收集方面，相關行為很可能涉及 <strong>個人數據</strong> 或個人身份識別資料 (PII) 這些資料可識別在世人士。其中包括 [各種非個人數據項目](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) 而這些項目 _合起來_ 可以識別個人。倫理挑戰可能涉及 _數據私隱_, _數據擁有權_, 以及知情同意等相關議題 _知情同意_ 和 _知識產權_ 。

在演算法設計方面，相關行為包括收集和整理 <strong>數據集</strong>, 再用來訓練和部署 <strong>數據模型</strong> 以在現實情境中預測結果或自動化決策。倫理挑戰可能源於 _數據集偏差_, _數據質素_ 問題、 _不公平_ 以及 _失實陳述_ 等演算法問題，其中一些問題具有系統性。

在這兩種情況下，倫理挑戰都會指出我們的行為可能與共同價值觀產生衝突之處。要偵測、緩解、減少或消除這些疑慮，我們需要就自身行為提出道德上的「是/否」問題，然後按需要採取糾正措施。讓我們看看一些倫理挑戰及其引發的道德問題：


#### 2.1 數據擁有權

數據收集通常涉及可以識別數據主體的個人數據。 [數據擁有權](https://permission.io/blog/data-ownership) 關乎 _對數據的控制_ 及 [_使用者權利_](https://permission.io/blog/data-ownership) 以及與數據的建立、處理和傳播相關的權利。 

我們需要思考的道德問題包括： 

 * 誰擁有數據？ (使用者還是機構)
 * 數據主體有哪些權利？ (例如：查閱、更正、刪除、可攜性)
 * 機構有哪些權利？ (例如：更正惡意使用者評論)

#### 2.2 知情同意

[知情同意](https://legaldictionary.net/informed-consent/) 是指使用者同意某項行為 (例如收集數據) 並且 _充分了解_ 相關事實，包括目的、潛在風險及替代方案。 

可探討的問題包括：

 * 使用者／ (數據主體) 有否同意收集及使用數據？
 * 使用者是否了解收集該數據的目的？
 * 使用者是否了解參與可能帶來的風險？

#### 2.3 知識產權

[知識產權](https://en.wikipedia.org/wiki/Intellectual_property) 是人類創作所產生的無形成果，可能 _具有經濟價值_ ，並歸屬個人或企業。 

可探討的問題包括：

 * 所收集的數據對使用者或企業是否具有經濟價值？
 * 使用者是否 <strong>使用者</strong> 在此擁有知識產權？
 * 機構是否 <strong>機構</strong> 在此擁有知識產權？
 * 如果這些權利存在，我們如何保障它們？

#### 2.4 數據私隱

[數據私隱](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) 或資訊私隱，是指保障使用者私隱及其身份，尤其是涉及個人身份識別資料時。 

可探討的問題包括：

 * 使用者的 (個人) 數據是否受到保障，免遭黑客攻擊和外洩？
 * 使用者的數據是否只可由獲授權的使用者在獲准情境下存取？
 * 分享或傳播數據時，使用者的匿名性是否得到保障？
 * 有人能否將此數據集與其他資訊連結，重新識別個人？


#### 2.5 被遺忘權

「 [被遺忘權](https://en.wikipedia.org/wiki/Right_to_be_forgotten) 」或 [刪除權](https://www.gdpreu.org/right-to-be-forgotten/) 為使用者提供額外的個人數據保障。具體而言，使用者有權在特定情況下要求從網絡搜尋結果及其他位置刪除或移除個人數據， _在特定情況下_ 讓他們可以在網上重新開始，而不再因過往行為受到負面影響。

可探討的問題包括：

 * 系統是否允許數據主體要求刪除數據？
 * 撤回使用者同意是否應觸發自動刪除？
 * 數據是否在未經同意或以不合法手段收集？
 * 我們是否符合政府有關數據私隱的規例？


#### 2.6 數據集偏差

數據集或 [收集偏差](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) 是指挑選 _不具代表性_ 的數據子集來開發演算法，可能令不同群體的結果有失公平。偏差類型包括選擇或抽樣偏差、志願者偏差及工具偏差。 

可探討的問題包括：

 * 我們招募的數據主體是否具代表性？
 * 我們有否測試所收集或整理的數據集，檢查各種偏差？
 * 我們能否緩解或移除所發現的偏差？

#### 2.7 數據質素

[數據質素](https://lakefs.io/data-quality-testing/) 着眼於用來開發演算法的整理後數據集是否有效，並檢查特徵和記錄是否符合人工智能用途所需的準確度及一致性要求。

可探討的問題包括：

 * 我們是否收集了有效的 _特徵_ 以配合使用情境？
 * 不同數據來源所收集的數據是否 _一致_ ？
 * 數據集是否足夠 _完整_ 以涵蓋不同條件或情境？
 * 所收集的資訊是否 _準確地_ 反映現實？

#### 2.8 演算法公平性

[演算法公平性](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) 會檢查演算法設計是否系統性地歧視特定數據主體子群，從而導致 [潛在傷害](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) ，例如在 _資源分配_ (方面，令該群體被拒絕取得或被扣起資源；) 以及 _服務質素_ (方面，人工智能對某些子群的準確度不及其他子群。). 

可探討的問題包括：

 * 我們有否評估模型在不同子群及條件下的準確度？
 * 我們有否仔細審視系統是否可能造成傷害， (例如刻板印象)?
 * 我們能否修改數據或重新訓練模型，以緩解已識別的傷害？

參考以下資源，例如 [人工智能公平性檢查清單](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) 以了解更多。

#### 2.9 失實陳述

[數據失實陳述](https://www.sciencedirect.com/topics/computer-science/misrepresentation) 關乎思考我們是否以欺騙方式傳達根據如實報告的數據所得出的洞見，以支持期望的論述。 

可探討的問題包括：

 * 我們有否報告不完整或不準確的數據？
 * 我們展示數據的方式會否導致誤導性的結論？
 * 我們有否選擇性地運用統計方法操控結果？
 * 是否存在可能得出不同結論的其他解釋？

#### 2.10 自由選擇

「 [自由選擇的假象](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) 」是指系統的「選擇架構」運用決策演算法，引導人們選擇偏好的結果，同時看似讓他們有選擇和控制權。這些 [暗黑模式](https://www.darkpatterns.org/) 可能對使用者造成社會和經濟傷害。由於使用者的決定會影響行為檔案，這些行為可能進一步影響未來的選擇，擴大或延長相關傷害。

可探討的問題包括：

 * 使用者是否明白作出該選擇的影響？
 * 使用者是否知道還有 (其他) 選擇，以及各選擇的利弊？
 * 使用者日後能否撤回自動作出或受影響的選擇？

### 3. 案例研究

要將這些倫理挑戰置於現實情境中，參考突顯個人及社會可能遭受的傷害和後果的案例研究會有所幫助，尤其是當這類倫理違規行為被忽視時。 

以下是幾個例子：

| 倫理挑戰 | 案例研究  | 
|--- |--- |
| <strong>知情同意</strong> | 1972 - [塔斯基吉梅毒研究](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) 參與研究的非裔美國男性獲承諾可獲免費醫療護理 _但研究人員欺騙了他們，_ 沒有告知受試者他們的診斷結果或治療是否可用。許多受試者死亡，其伴侶或子女亦受到影響；研究持續了40年。 | 
| <strong>數據私隱</strong> |  2007年—— [Netflix數據獎項](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) 向研究人員提供了 _來自5萬名客戶的1,000萬條匿名電影評分_ 以協助改進推薦演算法。然而，研究人員能將匿名數據與 _外部數據集_ (例如 IMDb 評論) 中的個人身份識別數據關聯起來，實際上令部分 Netflix 訂戶「去匿名化」。|
| <strong>收集偏差</strong>  | 2013年——波士頓市 [開發了 Street Bump](https://www.boston.gov/transportation/street-bump)，這是一款讓市民報告路面坑洞的應用程式，讓市政府取得更完善的道路數據，以找出並修復問題。然而， [低收入群體較少有機會使用汽車和電話](https://hbr.org/2013/04/the-hidden-biases-in-big-data)，因此他們遇到的道路問題在這款應用程式中無法被發現。開發人員與學者合作，處理 _公平使用機會及數碼鴻溝_ 等公平性問題。 |
| <strong>演算法公平性</strong> | 2018年—— [Gender Shades 研究](http://gendershades.org/overview.html) 量度商業分類器在不同膚色及二元性別群體之間的錯誤率差異。2019年另有關於 Apple Card 的投訴引起公平性疑慮； [紐約監管機構於2021年展開的調查](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) 並 <strong>沒有</strong> 發現違法歧視的證據，但指出透明度及客戶服務方面存在不足。應區分指控、已量度的差異與法律裁定。 |
| <strong>數據失實呈現</strong> | 2020年—— [佐治亞州公共衛生部發布了 COVID-19 圖表](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) 其橫軸上的日期排序並非按時間先後，令圖表看來可能誤導市民對確診病例趨勢的理解。這說明如何透過圖表呈現技巧造成失實呈現。 |
| <strong>選擇自由的假象</strong> | 2020年——學習應用程式 [ABCmouse 支付 $1,000萬美元，以和解 FTC 的投訴](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) 投訴指家長被迫繼續支付訂閱費，無法取消。這說明選擇架構中的暗黑模式如何引導使用者作出可能有害的選擇。 |
| <strong>數據私隱及使用者權利</strong> | 2021年，有報道指 [Facebook 有超過5.3億名使用者的數據外洩](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) 引發了有關通知和透明度的疑問。這並非另一宗獨立事件的起因，該事件涉及 [2019 $50億美元 FTC 私隱和解金](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook)。應區分有記錄的事件、法律裁定及個人的倫理評估。 |

想了解更多案例研究？不妨看看以下資源：

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) ——探討不同產業的倫理困境。 
* [數據科學倫理課程](https://www.coursera.org/learn/data-science-ethics#syllabus) ——深入探討具代表性的案例研究。
* [問題如何發生](https://deon.drivendata.org/examples/) ——附有例子的 deon 檢查清單

> 🚨 想想你看過的案例研究——你在生活中有否遇過或受到類似倫理挑戰的影響？你能否想出至少另一個例子，說明本節討論過的其中一種倫理挑戰？

## 應用倫理

我們已在現實情境中探討倫理概念、挑戰及案例研究。但我們該如何開始 _應用_ 倫理原則和實踐於我們的專案中？又該如何 _將這些實踐落實_ 以加強管治？讓我們看看一些現實可行的方案： 

### 1. 專業守則

專業守則是組織鼓勵成員支持其倫理原則及使命宣言的一種方式。守則是 _道德指引，_ 用於規範專業行為，協助員工或成員作出符合組織原則的決定。然而，守則成效取決於成員是否自願遵守；不少組織亦會提供額外獎勵及懲罰，以鼓勵成員遵守。

例子包括：

 * [牛津慕尼黑](http://www.code-of-ethics.org/code-of-conduct/) 倫理守則
 * [數據科學協會](http://datascienceassn.org/code-of-conduct.html) 行為守則 (於2013年制定)
 * [ACM 倫理與專業行為守則](https://www.acm.org/code-of-ethics) (自1993年起)

> 🚨 你是否屬於專業工程或數據科學組織？不妨瀏覽其網站，看看有否訂立專業倫理守則。這反映了哪些倫理原則？組織如何「鼓勵」成員遵守守則？

### 2. 倫理檢查清單

專業守則界定從業人員必須遵守的 _倫理行為，_ 但在大型專案中， [其執行成效有已知限制。](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) 因此，許多數據科學專家 [提倡使用檢查清單](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md)，以便 **以更明確、可操作的方式將原則與實踐連繫起來，** 尤其適用於大型專案。 

檢查清單會將問題轉化為「是或/否」的任務，讓這些任務得以落實，並納入標準產品發布工作流程中追蹤。 

例子包括：

 * [Deon](https://deon.drivendata.org/) ——通用數據倫理檢查清單，根據 [業界建議](https://deon.drivendata.org/#checklist-citations) 制定，並附有命令列工具，方便整合。
 * [私隱審核檢查清單](https://cyber.harvard.edu/ecommerce/privacyaudit.html) ——從法律及社會風險角度，為資訊處理實踐提供一般指引。
 * [人工智能公平性檢查清單](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) ——由人工智能從業人員制定，協助在人工智能開發週期中採用及整合公平性檢查。
 * [數據與人工智能倫理的22個問題](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) ——較為開放的框架，按設計、實施及組織情境中的倫理問題初步探索而編排。

### 3. 倫理規例

倫理關乎界定共同價值觀及自願地 _做正確的事。_. <strong>合規</strong> 則關乎 _遵守法律，_ 但只限於有相關法律規定的情況。 <strong>管治</strong> 廣泛涵蓋組織為執行倫理原則及遵守既定法律而採取的各種運作方式。

現時，組織內的管治有兩種形式。首先，這涉及界定 <strong>人工智能倫理</strong> 原則，並建立相關實踐，將其落實於組織所有人工智能相關專案中。其次，這涉及遵守營運所在地政府規定的所有 **數據保護規例，** 涵蓋組織營運的各個地區。

數據保護及私隱規例的例子：

 * `1974`, [美國《私隱法》](https://www.justice.gov/opcl/privacy-act-1974) ——規管 _聯邦政府._ 收集、使用及披露個人資料的行為。
 * `1996`, [美國《健康保險流通與責任法案》 (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) ——保障個人健康資料。
 * `1998`, [美國《兒童網上私隱保護法》 (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) ——保障未滿13歲兒童的數據私隱。
 * `2018`, [《一般數據保護規例》 (GDPR)](https://gdpr-info.eu/) ——保障使用者權利、數據保護及私隱。
 * `2018`, [《加州消費者私隱法》 (CCPA)](https://www.oag.ca.gov/privacy/ccpa) 賦予消費者更多 _權利，_ 以管控其 (個人) 數據。
 * `2021`；中國的 [《個人信息保護法》](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) 於2021年11月1日通過並生效。這是歷史上的重要里程碑，並非對所有現行義務的概述。請查閱適用於你所在司法管轄區及相關日期的法律和監管指引。

> 🚨 歐盟制定的 GDPR (《一般數據保護規例》) 至今仍是最具影響力的數據私隱規例之一。你知道它還列明了 [8項使用者權利，](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) 以保障公民的數碼私隱及個人資料嗎？了解這些權利及其重要性。


### 4. 倫理文化

請注意，在 _合規_ (——做到符合法律「字面要求」——) 與處理 [系統性問題](https://www.coursera.org/learn/data-science-ethics/home/week/4) (（例如制度僵化、資訊不對稱及分配不公）) 之間，仍存在一段難以量化的差距，而這些問題可能加速人工智能被武器化。 

要處理這些問題， [必須以協作方式建立倫理文化，](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) 培養情感連結及持續共享的價值觀， _並涵蓋整個組織及行業。_ 因此，行業需要更 [制度化的組織數據倫理文化，](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) 讓 _任何人_ 都能 [拉響 Andon 警示繩，](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (及早提出倫理疑慮，) 並將 _倫理評估_ (（例如招聘時的評估）) 列為人工智能專案團隊組建的核心準則。

---

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## 複習及自學 

課程和書籍有助理解核心倫理概念與挑戰，而案例研究和工具則有助在現實情境中實踐應用倫理。以下是一些可供入門的資源。

* [初學者機器學習](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) ——Microsoft 提供的公平性課程。
* [負責任人工智能原則](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) ——Microsoft Learn 提供的免費學習路徑。
* [倫理與數據科學](https://resources.oreilly.com/examples/0636920203964) ——O'Reilly 電子書 (M. Loukides、H. Mason 等人)
* [數據科學倫理](https://www.coursera.org/learn/data-science-ethics#syllabus) ——密歇根大學的網上課程。
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) ——德克薩斯大學的案例研究。

## 作業

[撰寫一份數據倫理案例研究](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->