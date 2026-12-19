# 資料倫理導論

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-TW/02-Ethics.728d166895302ab0.webp)|
|:---:|
| 資料科學倫理－ _手繪筆記作者 [@nitya](https://twitter.com/nitya)_ |

---

我們都是生活在資料化世界中的資料公民。

資料市集讓組織能交換資料集。身為 <strong>應用程式開發人員</strong>, 我們可以將資料驅動的洞見與演算法自動化整合至使用者體驗中，但資料可供使用，不代表我們有權使用，也不代表資料的品質或適用性沒有問題。我們也必須考量演算法大規模應用時可能造成的傷害。

對於 <strong>資料科學家</strong>, 大量個人資料與行為資料可用來建立詳細的個人剖析。這類剖析可能影響決策，而人們卻不了解背後的運作方式。這引發了隱私、自主權、知情同意，以及收集資料是否確有必要等問題。此處的原則並不取決於對全球資料量的特定預測。

資料倫理是 _必要的防護措施_ 有助於資料科學與工程領域，協助我們盡量減少潛在傷害與意外後果。以下 Gartner 於 2020 年發布的圖表，是業界關注這些議題的歷史範例，並非目前的預測。

![Gartner 2020 年 AI 技術炒作週期](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

在本課程中，我們將探索資料倫理這個引人入勝的領域，從核心概念與挑戰，到案例研究及治理等 AI 應用概念，了解這些內容如何協助資料與 AI 團隊及組織建立倫理文化。




## 學習目標與先備條件

以第 01 課的資料科學流程為基礎，辨識受影響的人、區分倫理疑慮與法律判定，並提出實用的防護措施。不需要程式設計或帳戶。歷史範例用來說明原則，並非現行法律建議。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## 基本定義

讓我們先了解基本術語。

「倫理」一詞源自 [希臘文「ethikos」](https://en.wikipedia.org/wiki/Ethics) (以及其字根「ethos」) 意指 _品格或道德本質_. 

<strong>倫理</strong> 探討的是社會中規範我們行為的共同價值觀與道德原則。倫理並非以法律為基礎，而是以
普遍認可的「對與錯」準則為依據。然而，倫理考量可能影響企業治理措施與政府法規，進而提高遵循規範的誘因。

<strong>資料倫理</strong> 是 [新興的倫理學分支](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) 「研究並評估與下列事項相關的道德問題： _資料、演算法及相關實務_". 在此， **"資料"** 著重於資料的產生、記錄、整理、處理、散布、分享與使用等相關行為， **"演算法"** 著重於 AI、代理程式、機器學習與機器人，而 **"實務"** 則著重於負責任的創新、程式設計、駭客行為與倫理守則等議題。

<strong>應用倫理</strong> 是將 [道德考量實際應用](https://en.wikipedia.org/wiki/Applied_ethics)的過程。這個過程會探討倫理議題在 _現實世界的行動、產品與流程_, 中的呈現，再採取矯正措施，使其符合我們的倫理價值觀。

<strong>倫理文化</strong> 著重於將 [_落實_ 應用倫理](https://hbr.org/2019/05/how-to-design-an-ethical-organization) 確保我們的倫理原則與實務能在整個組織中，以一致且可擴展的方式落實。成功的倫理文化會訂定全組織適用的倫理原則、提供具實質意義的遵循誘因，並在組織各個層級鼓勵及擴大推行期望的行為，以強化倫理規範。


## 倫理概念

本節將討論以下概念： <strong>共同價值觀</strong> (原則) 與 <strong>倫理挑戰</strong> (問題) 這些是資料倫理相關的議題，我們也會探討 <strong>案例研究</strong> 協助你在真實情境中理解這些概念。

### 1. 倫理原則

每項資料倫理策略都始於界定 _倫理原則_ 這些「共同價值觀」用來描述可接受的行為，並引導我們在資料與 AI 專案中採取合規行動。你可以在個人或團隊層級制定這些原則。然而，多數大型組織會在 _倫理 AI_ 使命宣言或架構中闡述這些原則，並由公司層級訂定，再於所有團隊中一致執行。

**範例:** Microsoft 的 [負責任 AI](https://www.microsoft.com/en-us/ai/responsible-ai) 使命宣言如下： _"我們致力於推動以人為本、遵循倫理原則的 AI 發展"_ －並在下方的架構中列出 6 項倫理原則：

![Microsoft 的負責任 AI](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

讓我們簡要了解這些原則。 _透明度_ 與 _問責_ 是其他原則所仰賴的基礎價值，因此我們先從這兩項開始：

* [<strong>問責</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) 使實務工作者對其資料與 AI 作業，以及遵循這些倫理原則的情況 _負起責任_ 。
* [<strong>透明度</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) 確保資料與 AI 的行動 _易於理解_ (且可解釋) ，並向使用者說明決策的內容與原因。
* [<strong>公平性</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) －著重於確保 AI 能公平對待 _所有人_ ，並處理資料與系統中任何系統性或隱性的社會技術偏見。
* [<strong>可靠性與安全性</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) －確保 AI 的行為 _一致_ 符合既定價值觀，並盡量減少潛在傷害或意外後果。
* [<strong>隱私與安全性</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) －著重於了解資料脈絡，並向使用者提供 _資料隱私及相關保護措施_ 。
* [<strong>包容性</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) －著重於有意識地設計 AI 解決方案，並調整方案以符合 _各種不同的人類需求_ 與能力。

> 🚨 想一想你的資料倫理使命宣言可以如何撰寫。參考其他組織的倫理 AI 架構，以下是一些範例： [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles)，以及 [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/)。它們有哪些共同價值觀？這些原則與其 AI 產品或所屬產業有何關聯？

### 2. 倫理挑戰

定義倫理原則後，下一步是評估我們在資料與 AI 方面的行動，看看是否符合這些共同價值觀。請從以下兩個類別思考你的行動： _資料收集_ 與 _演算法設計_. 

在資料收集方面，行動可能涉及 <strong>個人資料</strong> 或可識別個人身分的資訊 (PII) 這些資料與可識別身分的在世個人有關。其中包括 [各種非個人資料](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) 這些資料 _合併後_ 可能識別出個人。相關倫理挑戰包括 _資料隱私_, _資料所有權_, 以及知情同意等相關議題，像是 _知情同意_ 與 _智慧財產權_ 等使用者權益。

在演算法設計方面，行動會涉及蒐集與整理 <strong>資料集</strong>, 再運用這些資料來訓練與部署 <strong>資料模型</strong> 以便在真實情境中預測結果或自動化決策。倫理挑戰可能來自 _資料集偏差_, _資料品質_ 問題、 _不公平_ 與 _失實呈現_ 等演算法問題，其中有些問題具有系統性。

在這兩種情況下，倫理挑戰都能凸顯我們的行動可能與共同價值觀產生衝突之處。若要偵測、減輕、盡量降低或消除這些疑慮，我們就需要針對自己的行動提出道德上的「是/否」問題，並視需要採取矯正措施。讓我們來看看一些倫理挑戰及其引發的道德問題：


#### 2.1 資料所有權

資料收集通常涉及可識別資料主體身分的個人資料。 [資料所有權](https://permission.io/blog/data-ownership) 關乎 _控制權_ 與 [_使用者權利_](https://permission.io/blog/data-ownership) 包括資料的建立、處理與散布等相關權利。 

我們需要思考的道德問題包括： 

 * 資料歸誰所有？ (使用者或組織)
 * 資料主體擁有哪些權利？ (例如：存取、更正、刪除、可攜)
 * 組織擁有哪些權利？ (例如：更正惡意使用者評論)

#### 2.2 知情同意

[知情同意](https://legaldictionary.net/informed-consent/) 指使用者在了解相關資訊後同意某項行動 (例如資料收集) 並且 _充分了解_ 相關事實，包括目的、潛在風險及其他選擇。 

可進一步探討的問題包括：

 * 使用者（ (資料主體）) 是否同意資料的蒐集與使用？
 * 使用者是否了解蒐集資料的目的？
 * 使用者是否了解參與可能帶來的風險？

#### 2.3 智慧財產

[智慧財產](https://en.wikipedia.org/wiki/Intellectual_property) 指人類創作所產生的無形成果，可能 _具有經濟價值_ ，並歸個人或企業所有。 

可進一步探討的問題包括：

 * 所收集的資料對使用者或企業是否具有經濟價值？
 * 使用者 <strong>是否</strong> 擁有此處的智慧財產權？
 * 組織 <strong>是否</strong> 擁有此處的智慧財產權？
 * 如果這些權利存在，我們要如何加以保護？

#### 2.4 資料隱私

[資料隱私](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) 或資訊隱私，指維護使用者隱私，並保護使用者的身分資訊，尤其是可識別個人身分的資訊。 

可進一步探討的問題包括：

 * 使用者的 (個人) 資料是否受到保護，避免遭駭客入侵或外洩？
 * 使用者的資料是否僅供獲授權的使用者在獲授權的情境下存取？
 * 分享或散布資料時，是否能維持使用者的匿名性？
 * 有人能否將此資料集與其他資訊連結，重新識別出資料主體？


#### 2.5 被遺忘權

「 [被遺忘權](https://en.wikipedia.org/wiki/Right_to_be_forgotten) 」或 [刪除權](https://www.gdpreu.org/right-to-be-forgotten/) 為使用者提供額外的個人資料保護。具體而言，使用者有權在特定情況下要求從網路搜尋結果及其他位置刪除或移除個人資料， _在特定情況下_ ，讓他們能在線上重新開始，不再因過去的行為而受到不利影響。

可進一步探討的問題包括：

 * 系統是否允許資料主體要求刪除資料？
 * 撤回使用者同意時，是否應自動觸發資料刪除？
 * 資料是否在未經同意或以非法方式收集？
 * 我們是否遵守政府的資料隱私法規？


#### 2.6 資料集偏差

資料集或 [收集偏差](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) 指挑選 _不具代表性_ 的資料子集來開發演算法，可能導致不同群體的結果不公平。偏差類型包括選擇或抽樣偏差、自願者偏差及工具偏差。 

可進一步探討的問題包括：

 * 我們招募的資料主體是否具代表性？
 * 我們是否針對蒐集或整理的資料集測試各種偏差？
 * 我們能否減輕或消除發現的偏差？

#### 2.7 資料品質

[資料品質](https://lakefs.io/data-quality-testing/) 檢視用於開發演算法的整理後資料集是否有效，確認特徵與紀錄是否符合 AI 用途所需的準確度及一致性要求。

可進一步探討的問題包括：

 * 我們是否蒐集了有效的 _特徵_ 以符合使用情境？
 * 資料蒐集是否 _一致_ 涵蓋各種不同的資料來源？
 * 資料集是否足夠 _完整_ 涵蓋各種不同的條件或情境？
 * 蒐集的資訊是否 _準確_ 反映現實？

#### 2.8 演算法公平性

[演算法公平性](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) 檢視演算法設計是否對特定資料主體子群體造成系統性歧視，進而導致 [潛在傷害](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) ，包括 _資源分配_ (時拒絕或扣留該群體的資源) ，以及 _服務品質_ (方面，AI 對某些子群體的準確度不如對其他群體。). 

可進一步探討的問題包括：

 * 我們是否評估模型在不同子群體與條件下的準確度？
 * 我們是否仔細檢視系統可能造成的傷害， (例如刻板印象)?
 * 我們能否修改資料或重新訓練模型，以減輕已發現的傷害？

參考以下資源， [AI 公平性檢查清單](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) 深入了解相關資訊。

#### 2.9 失實呈現

[資料失實呈現](https://www.sciencedirect.com/topics/computer-science/misrepresentation) 探討我們是否以欺騙的方式傳達真實回報資料所呈現的洞見，以支持預期的論述。 

可進一步探討的問題包括：

 * 我們是否回報不完整或不準確的資料？
 * 我們是否以會導致誤導性結論的方式呈現資料？
 * 我們是否選用特定統計方法來操縱結果？
 * 是否存在可能得出不同結論的其他解釋？

#### 2.10 自由選擇

「 [自由選擇的假象](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) 」發生於系統的「選擇架構」運用決策演算法，引導人們選擇偏好的結果，同時看似讓他們擁有選擇權與控制權。這些 [暗黑模式](https://www.darkpatterns.org/) 可能對使用者造成社會與經濟傷害。由於使用者的決策會影響行為剖析，這些行動可能進一步左右未來的選擇，擴大或加深傷害的影響。

可進一步探討的問題包括：

 * 使用者是否了解做出該選擇的影響？
 * 使用者是否知道還有 (其他) 選擇，以及各選擇的優缺點？
 * 使用者之後能否撤銷自動化或受影響的選擇？

### 3. 案例研究

為了將這些倫理挑戰置於真實情境中，參考突顯個人與社會可能遭受傷害及其後果的案例研究，會很有幫助；這些傷害與後果可能發生在此類倫理違規遭到忽視時。 

以下是幾個例子：

| 倫理挑戰 | 案例研究  | 
|--- |--- |
| <strong>知情同意</strong> | 1972 - [塔斯基吉梅毒研究](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) 參與研究的非裔美國男性獲承諾可獲得免費醫療照護 _但卻遭到欺騙_ 研究人員未告知受試者其診斷結果或是否有治療方式。許多受試者死亡，其伴侶或子女也受到影響；這項研究持續了 40 年。 | 
| <strong>資料隱私</strong> |  2007 年－ [Netflix 資料競賽](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) 提供研究人員 _來自 5 萬名顧客的 1,000 萬筆匿名化電影評分_ 以協助改善推薦演算法。然而，研究人員能將匿名化資料與 _外部資料集_ (例如 IMDb 評論) 中的個人識別資料進行比對，實際上「去匿名化」了部分 Netflix 訂閱者。|
| <strong>蒐集偏誤</strong>  | 2013 年－波士頓市 [開發了 Street Bump](https://www.boston.gov/transportation/street-bump)這款應用程式讓市民回報路面坑洞，使市府能取得更完善的道路資料，以找出並修復問題。然而， [低收入族群較難取得汽車和手機](https://hbr.org/2013/04/the-hidden-biases-in-big-data)，導致他們遇到的道路問題無法在這款應用程式中呈現。開發人員與學者合作，處理 _公平取得服務及數位落差_ 等公平性問題。 |
| <strong>演算法公平性</strong> | 2018 年－ [Gender Shades 研究](http://gendershades.org/overview.html) 衡量商業分類器在不同膚色與二元性別群體間的錯誤率差異。2019 年另有針對 Apple Card 的投訴，引發公平性疑慮； [紐約監管機關於 2021 年展開的調查](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) 並 <strong>未</strong> 發現違法歧視的證據，但指出透明度及客戶服務方面的缺失。應區分指控、測得的差異與法律裁定。 |
| <strong>資料不實呈現</strong> | 2020 年－ [喬治亞州公共衛生部發布了 COVID-19 圖表](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) 其 x 軸未依時間順序排列，看起來可能誤導民眾對確診病例趨勢的判斷。這說明如何透過視覺化手法造成不實呈現。 |
| <strong>自由選擇的假象</strong> | 2020 年－學習應用程式 [ABCmouse 支付 $1,000 萬美元以和解 FTC 的申訴](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) 家長因此被迫付費訂閱，卻無法取消。這說明選擇架構中的黑暗模式如何引導使用者做出可能有害的選擇。 |
| <strong>資料隱私與使用者權利</strong> | 2021 年，媒體報導 [超過 5 億 3,000 萬名使用者的 Facebook 資料遭曝光](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) 引發了對通知及透明度的疑問。這並非另一項 [2019 $50 億美元 FTC 隱私和解案](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook)的起因。請區分有文件佐證的事件、法律裁定與你自己的倫理評估。 |

想進一步探索其他案例研究嗎？請參考以下資源：

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) －涵蓋不同產業的倫理兩難。 
* [資料科學倫理課程](https://www.coursera.org/learn/data-science-ethics#syllabus) －探討具代表性的案例研究。
* [出問題的案例](https://deon.drivendata.org/examples/) －附有案例的 deon 檢查清單

> 🚨 想想你看過的案例研究：你是否曾在生活中遇過或受到類似倫理挑戰的影響？你能否再舉出至少一個案例研究，說明本節討論過的某項倫理挑戰？

## 應用倫理

我們已在真實情境中討論過倫理概念、挑戰與案例研究。但我們該如何開始 _將倫理原則與實務_ 應用於專案？又該如何 _將這些實務制度化_ 以促進更完善的治理？讓我們來看看一些真實世界中的解決方案： 

### 1. 專業守則

專業守則是組織鼓勵成員支持其倫理原則與使命宣言的一種方式。守則是 _道德準則_ 可引導專業行為，協助員工或成員做出符合組織原則的決策。然而，守則的成效取決於成員是否自願遵守；許多組織也會提供額外獎勵與懲處，以促使成員遵守。

例如：

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) 倫理守則
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) 行為守則 (成立於 2013 年)
 * [ACM 倫理與專業行為守則](https://www.acm.org/code-of-ethics) (自 1993 年起)

> 🚨 你是否隸屬於專業工程或資料科學組織？瀏覽其網站，看看是否有訂定專業倫理守則。這反映了哪些倫理原則？組織如何「鼓勵」成員遵守守則？

### 2. 倫理檢查清單

專業守則會界定從業人員應有的 _倫理行為_ ，但在執行方面 [有其已知限制](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) ，尤其是在大型專案中。因此，許多資料科學專家 [提倡使用檢查清單](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md)，藉此以 <strong>更明確且可執行的方式連結原則與實務</strong> 。 

檢查清單會將問題轉化為「是/否」的任務，讓這些任務得以制度化，並納入標準產品發布流程進行追蹤。 

例如：

 * [Deon](https://deon.drivendata.org/) －一份通用資料倫理檢查清單，依據 [業界建議](https://deon.drivendata.org/#checklist-citations) 編製，並提供命令列工具，方便整合。
 * [隱私稽核檢查清單](https://cyber.harvard.edu/ecommerce/privacyaudit.html) －從法律與社會風險的角度，提供資訊處理實務的一般指引。
 * [AI 公平性檢查清單](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) －由 AI 從業人員編製，協助在 AI 開發週期中採用並整合公平性檢查。
 * [資料與 AI 倫理的 22 個問題](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) －較開放式的架構，旨在初步探索設計、實作及組織情境中的倫理議題。

### 3. 倫理規範

倫理關乎界定共同價值觀，並 _自願_. <strong>合規</strong> 則是指 _遵守法律_ （若有相關法律規定）。 <strong>治理</strong> 廣泛涵蓋組織為落實倫理原則及遵守既定法律所採行的一切方式。

如今，組織內的治理有兩種形式。第一，是界定 **AI 倫理** 原則，並建立相關實務，將其落實於組織所有 AI 相關專案中。第二，是遵守營運所在地政府所規定的所有 <strong>資料保護規範</strong> 。

資料保護與隱私規範的例子：

 * `1974`, [美國《隱私法》](https://www.justice.gov/opcl/privacy-act-1974) －規範 _聯邦政府._ 對個人資訊的蒐集、使用與揭露。
 * `1996`, [美國《健康保險可攜性與責任法案》 (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) －保護個人健康資料。
 * `1998`, [美國《兒童網路隱私保護法》 (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) －保護未滿 13 歲兒童的資料隱私。
 * `2018`, [《一般資料保護規則》 (GDPR)](https://gdpr-info.eu/) －保障使用者權利、資料保護與隱私。
 * `2018`, [《加州消費者隱私法》 (CCPA)](https://www.oag.ca.gov/privacy/ccpa) 賦予消費者更多 _權利_ ，以管理其 (個人) 資料。
 * `2021`，中國的 [《個人資訊保護法》](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) 於 2021 年 11 月 1 日通過並生效。這是歷史上的重要里程碑，並非對所有現行義務的完整摘要。請查閱適用於你所在司法管轄區及日期的法律與監管機關指引。

> 🚨 歐盟制定的 GDPR (《一般資料保護規則》) 至今仍是最具影響力的資料隱私規範之一。你知道它也訂定了 [8 項使用者權利](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) 以保護公民的數位隱私與個人資料嗎？了解這些權利的內容及其重要性。


### 4. 倫理文化

請注意， _合規_ (（做到足以符合「法律條文」的要求）) 與處理 [系統性問題](https://www.coursera.org/learn/data-science-ethics/home/week/4) (（例如制度僵化、資訊不對稱及分配不公）) 之間仍存在難以捉摸的落差，而這些問題可能加速 AI 被武器化。 

後者需要採取 [協作方式來建立倫理文化](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) ，培養情感連結與一致的共同價值觀， _並在組織_ 與業界中推動更多 [正式化的資料倫理文化](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) ，讓 _任何人_ 都能 [拉下安燈繩](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (，及早提出倫理疑慮，) 並使 _倫理評估_ (（例如招聘時的評估）) 成為 AI 專案團隊組成的核心標準。

---

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## 複習與自學 

課程與書籍有助於理解倫理的核心概念與挑戰，而案例研究與工具則有助於將倫理實務應用於真實情境。以下是一些可供入門的資源。

* [初學者的機器學習](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) －Microsoft 提供的公平性課程。
* [負責任 AI 的原則](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) －Microsoft Learn 提供的免費學習路徑。
* [倫理與資料科學](https://resources.oreilly.com/examples/0636920203964) －O'Reilly 電子書 (M. Loukides、H. Mason 等人)
* [資料科學倫理](https://www.coursera.org/learn/data-science-ethics#syllabus) －密西根大學提供的線上課程。
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) －德州大學的案例研究。

## 作業

[撰寫一份資料倫理案例研究](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->