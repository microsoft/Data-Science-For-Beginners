# 數據倫理簡介

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-HK/02-Ethics.728d166895302ab0.webp)|
|:---:|
| 數據科學倫理 - _Sketchnote，由 [@nitya](https://twitter.com/nitya)_ |

---

我們都是生活在數據化世界中的數據公民。

數據市場讓機構可以交換數據集。作為 <strong>應用程式開發人員</strong>, 我們可以將數據驅動的見解和演算法自動化整合到使用者體驗中，但數據可供使用並不代表已獲得許可，也不代表數據質素良好或適合使用。我們亦必須考慮大規模使用演算法可能造成的傷害。

對於 <strong>數據科學家</strong>, 大量個人及行為數據令詳細分析個人特徵成為可能。這些個人檔案可能影響決策，但當事人未必明白箇中原委。這引發了有關私隱、自主權、知情同意，以及收集數據是否有必要等問題。此處的原則並不取決於對全球數據量的任何特定預測。

數據倫理是 _不可或缺的防護措施_ 有助數據科學與工程減少潛在傷害及意料之外的後果。以下 Gartner 於 2020 年的插圖，是業界對這些議題感興趣的歷史例子，並非目前的預測。

![Gartner 的 AI 技術成熟度曲線 - 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

在本課堂中，我們會探索數據倫理這個引人入勝的領域——從核心概念和挑戰，到案例研究及治理等應用 AI 概念——這些都有助在使用數據和 AI 的團隊及機構中建立倫理文化。




## 學習目標及先修要求

以第 01 課的數據科學流程為基礎，辨識受影響的人士、區分倫理疑慮與法律裁定，並提出實際的防護措施。無須編寫程式或建立帳戶。歷史案例用於說明原則，並非目前的法律建議。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## 基本定義

首先，讓我們了解基本術語。

「倫理」一詞源自 [希臘語「ethikos」](https://en.wikipedia.org/wiki/Ethics) (以及其詞根「ethos」) 意思是 _品格或道德本質_. 

<strong>倫理</strong> 關乎支配我們社會行為的共同價值觀和道德原則。倫理並非建基於法律，而是建基於
廣受認同的「對與錯」規範。然而，倫理考量可以影響企業管治措施和政府規例，從而提高遵從規定的誘因。

<strong>數據倫理</strong> 是 [一個新的倫理學分支](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) 「研究和評估與以下範疇相關的道德問題： _數據、演算法及相關實務_". 在此， **"數據"** 著重與生成、記錄、整理、處理、傳播、共享和使用相關的行動， **"演算法"** 著重 AI、智能代理、機器學習和機械人，而 **"實務"** 則著重負責任的創新、編程、黑客行為和倫理守則等議題。」

<strong>應用倫理</strong> 是 [道德考量的實際應用](https://en.wikipedia.org/wiki/Applied_ethics)。這是調查倫理問題的過程，涉及 _現實世界中的行動、產品和流程_, 然後採取糾正措施，令其符合我們的倫理價值觀。

<strong>倫理文化</strong> 關乎如何 [_將_ 應用倫理付諸實行](https://hbr.org/2019/05/how-to-design-an-ethical-organization) 以確保整個機構以一致且可擴展的方式採納倫理原則和實務。成功的倫理文化會訂立全機構適用的倫理原則，提供有意義的遵從誘因，並透過鼓勵和推廣機構各層級的理想行為，鞏固倫理規範。


## 倫理概念

本節會討論一些概念，例如 <strong>共同價值觀</strong> (原則) 和 <strong>倫理挑戰</strong> (問題) 以及數據倫理中的相關議題，並探討 <strong>案例研究</strong> 助你了解這些概念在現實情境中的應用。

### 1. 倫理原則

每項數據倫理策略都始於訂立 _倫理原則_ ——用來描述可接受行為並指引數據及 AI 專案中合規行動的「共同價值觀」。你可以在個人或團隊層面訂立這些原則。不過，大型機構通常會在 _道德 AI_ 使命宣言或框架中列出這些原則，並在企業層面訂立、於各團隊一致執行。

**例子:** Microsoft 的 [負責任 AI](https://www.microsoft.com/en-us/ai/responsible-ai) 使命宣言如下： _"我們致力推動以倫理原則為本的 AI 發展，並以人為先"_ ——以下框架列出了 6 項倫理原則：

![Microsoft 的負責任 AI](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

讓我們簡單探討這些原則。 _透明度_ 和 _問責_ 是其他原則的基礎價值觀——就讓我們由此開始：

* [<strong>問責</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) 令從業人員 _為其數據及 AI 營運負責_ ，並遵守這些倫理原則。
* [<strong>透明度</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) 確保數據和 AI 行動 _易於理解_ (可供詮釋) 向使用者解釋決策的內容和原因。
* [<strong>公平</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) ——著重確保 AI 公平對待 _所有人_ ，並處理數據和系統中任何系統性或隱含的社會技術偏見。
* [<strong>可靠性與安全</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) ——確保 AI 的行為 _一致_ 並符合既定價值觀，盡量減少潛在傷害或意料之外的後果。
* [<strong>私隱與保安</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) ——關乎了解數據沿革，並向使用者提供 _數據私隱及相關保障_ 。
* [<strong>包容性</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) ——關乎有意識地設計 AI 解決方案，並加以調整以滿足 _廣泛的人類需要_ 及能力。

> 🚨 想一想你的數據倫理使命宣言可以是甚麼。參考其他機構的道德 AI 框架，以下是一些例子： [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles)，以及 [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/)。它們有哪些共同價值觀？這些原則與它們所從事的 AI 產品或行業有何關係？

### 2. 倫理挑戰

訂立倫理原則後，下一步是評估我們的數據和 AI 行動，看看是否符合這些共同價值觀。請從以下兩個範疇思考你的行動： _數據收集_ 和 _演算法設計_. 

在數據收集方面，相關行動可能涉及 <strong>個人數據</strong> 或個人身份識別資料 (PII) 這些資料可識別在世人士。其中包括 [各類非個人數據](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) 而這些資料 _合在一起_ 可識別某個人。倫理挑戰可能涉及 _數據私隱_, _數據擁有權_, 以及知情同意等相關議題，還有 _知情同意_ 和 _知識產權_ 等使用者相關議題。

在演算法設計方面，相關行動會涉及收集及整理 <strong>數據集</strong>, 再用來訓練及部署 <strong>數據模型</strong> 以便在現實情境中預測結果或自動化決策。倫理挑戰可能源自 _數據集偏差_, _數據質素_ 問題、 _不公平_ 以及 _失實陳述_ 等演算法問題，其中有些問題具有系統性。

在這兩種情況下，倫理挑戰都突顯出我們的行動可能與共同價值觀產生衝突之處。要偵測、減輕、盡量減少或消除這些疑慮，我們需要就自己的行動提出道德上的「是/否」問題，然後按需要採取糾正措施。讓我們看看一些倫理挑戰及其引發的道德問題：


#### 2.1 數據擁有權

數據收集通常涉及可識別數據當事人的個人數據。 [數據擁有權](https://permission.io/blog/data-ownership) 關乎 _控制權_ 和 [_使用者權利_](https://permission.io/blog/data-ownership) 涉及數據的建立、處理和傳播。 

我們需要思考以下道德問題： 

 * 誰擁有這些數據？ (使用者或機構)
 * 數據當事人享有哪些權利？ (例如：查閱、刪除、資料可攜)
 * 機構享有哪些權利？ (例如：更正惡意使用者評論)

#### 2.2 知情同意

[知情同意](https://legaldictionary.net/informed-consent/) 指使用者同意某項行動 (例如收集數據) 時，已 _充分了解_ 相關事實，包括目的、潛在風險和其他選擇。 

可探討以下問題：

 * 使用者（ (數據當事人）) 是否同意擷取和使用數據？
 * 使用者是否了解擷取該數據的目的？
 * 使用者是否了解參與其中可能帶來的風險？

#### 2.3 知識產權

[知識產權](https://en.wikipedia.org/wiki/Intellectual_property) 指人類創意活動所產生、可能 _具有經濟價值_ 的無形創作，歸個人或企業所有。 

可探討以下問題：

 * 收集的數據對使用者或企業是否具有經濟價值？
 * 使用者 <strong>是否</strong> 擁有這方面的知識產權？
 * 機構 <strong>是否</strong> 擁有這方面的知識產權？
 * 如果存在這些權利，我們如何保障它們？

#### 2.4 數據私隱

[數據私隱](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) 或資訊私隱，是指保障使用者私隱及其身份，尤其是涉及個人身份識別資料時。 

可探討以下問題：

 * 使用者的 (個人) 數據是否受到保護，免遭黑客攻擊和外洩？
 * 使用者的數據是否只有獲授權的使用者在獲授權的情境下才能存取？
 * 分享或傳播數據時，使用者的匿名身份是否得到保障？
 * 有人能否將這個數據集與其他資料連結，重新識別個人身份？


#### 2.5 被遺忘權

「 [被遺忘權](https://en.wikipedia.org/wiki/Right_to_be_forgotten) 」或 [刪除權](https://www.gdpreu.org/right-to-be-forgotten/) 為使用者提供額外的個人數據保障。具體而言，使用者有權在特定情況下，要求從網絡搜尋結果及其他地方刪除或移除個人數據， _在特定情況下_ 讓他們可以在網上重新開始，不再因過往行為而受到追究。

可探討以下問題：

 * 系統是否容許數據當事人要求刪除數據？
 * 撤回使用者同意是否應觸發自動刪除？
 * 數據是否在未經同意或以非法方式收集？
 * 我們是否符合政府的數據私隱規例？


#### 2.6 數據集偏差

數據集或 [收集偏差](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) 是指選取一個 _不具代表性_ 的數據子集來開發演算法，可能導致不同群體的結果不公平。偏差類型包括選擇或抽樣偏差、自願者偏差和測量工具偏差。 

可探討以下問題：

 * 我們是否招募了具代表性的數據當事人？
 * 我們是否測試收集或整理後的數據集，檢查當中的各種偏差？
 * 我們能否減輕或消除已發現的偏差？

#### 2.7 數據質素

[數據質素](https://lakefs.io/data-quality-testing/) 檢視用於開發演算法的整理後數據集是否有效，並檢查其特徵和記錄是否符合 AI 用途所需的準確度和一致性要求。

可探討以下問題：

 * 我們是否擷取了適用於個案的有效 _特徵_ ？
 * 不同數據來源的數據擷取方式是否 _一致_ ？
 * 數據集是否 _完整_ 涵蓋不同條件或情境？
 * 所擷取的資訊是否能 _準確地_ 反映現實？

#### 2.8 演算法公平性

[演算法公平性](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) 檢查演算法設計是否對特定數據當事人子群體造成系統性歧視，進而導致 [潛在傷害](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) ，例如在 _資源分配_ (方面，該群體遭拒或被剝奪資源；) 以及 _服務質素_ (方面，AI 對某些子群體的準確度不及其他群體。). 

可探討以下問題：

 * 我們是否評估了模型在不同子群體及條件下的準確度？
 * 我們是否仔細檢查系統有否造成潛在傷害， (例如刻板印象)?
 * ？我們能否修改數據或重新訓練模型，以減輕已識別的傷害？

參考以下資源， [例如 AI 公平性檢查清單](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) ，了解更多。

#### 2.9 失實陳述

[數據失實陳述](https://www.sciencedirect.com/topics/computer-science/misrepresentation) 關乎檢視我們是否以欺騙方式傳達根據如實呈報的數據所得的見解，以支持某個期望的論述。 

可探討以下問題：

 * 我們是否呈報不完整或不準確的數據？
 * 我們是否以會導致誤導性結論的方式呈現數據？
 * 我們是否使用選擇性的統計方法來操縱結果？
 * 是否有其他解釋可能得出不同結論？

#### 2.10 自由選擇

「 [自由選擇的假象](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) 」是指系統的「選擇架構」運用決策演算法，引導人們選擇某個偏好的結果，同時看似讓他們擁有選擇和控制權。這些 [暗黑模式](https://www.darkpatterns.org/) 可能對使用者造成社會和經濟傷害。由於使用者的決定會影響行為檔案，這些行動可能左右未來的選擇，進而加劇或擴大傷害。

可探討以下問題：

 * 使用者是否了解作出該選擇的影響？
 * 使用者是否知道有 (其他) 選擇，以及各選擇的利弊？
 * 使用者日後能否撤銷自動化或受他人影響而作出的選擇？

### 3. 案例研究

要將這些倫理挑戰放在真實情境中理解，不妨看看一些案例研究，了解當這類倫理違規行為被忽視時，可能對個人及社會造成的傷害和後果。 

以下是幾個例子：

| 倫理挑戰 | 案例研究  | 
|--- |--- |
| <strong>知情同意</strong> | 1972 - [塔斯基吉梅毒研究](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) 參與研究的非裔美國男性獲承諾可獲免費醫療護理 _但遭到欺騙_ 研究人員沒有告知受試者他們的診斷結果，亦沒有告知他們有治療可用。許多受試者死亡，其伴侶或子女亦受到影響；研究歷時 40 年。 | 
| <strong>資料私隱</strong> |  2007 年—— [Netflix 資料獎勵計劃](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) 向研究人員提供 _來自 50,000 名客戶的 1,000 萬筆匿名電影評分_ 以協助改良推薦演算法。然而，研究人員能將匿名資料與 _外部資料集_ (（例如 IMDb 評論）) 中的個人識別資料互相對照，實際上令部分 Netflix 訂戶「去匿名化」。|
| <strong>收集偏差</strong>  | 2013 年——波士頓市 [開發了 Street Bump](https://www.boston.gov/transportation/street-bump)這款應用程式讓市民通報路面坑洞，協助市政府取得更完善的道路資料，以找出並修復問題。然而， [低收入群體較少有機會使用汽車和電話](https://hbr.org/2013/04/the-hidden-biases-in-big-data)，令他們遇到的道路問題無法在這款應用程式中反映。開發者與學者合作，處理 _公平使用機會和數碼鴻溝_ 等公平問題。 |
| <strong>演算法公平性</strong> | 2018 年—— [Gender Shades 研究](http://gendershades.org/overview.html) 評估商業分類器在不同膚色及二元性別群組之間的錯誤率差異。2019 年另有 Apple Card 投訴提出公平性疑慮； [紐約監管機構於 2021 年展開的調查](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) 並 <strong>沒有</strong> 發現違法歧視的證據，但指出透明度及客戶服務方面存在不足。應區分指控、量度所得的差異與法律裁定。 |
| <strong>資料失實陳述</strong> | 2020 年—— [佐治亞州公共衛生部發布了 COVID-19 圖表](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) 其 x 軸採用非時間順序排列，令圖表看來可能誤導市民對確診病例趨勢的理解。這說明如何透過圖表呈現手法造成失實陳述。 |
| <strong>選擇自由的假象</strong> | 2020 年——學習應用程式 [ABCmouse 支付 $1,000 萬美元，以和解 FTC 投訴](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) 投訴指家長被困於無法取消的訂閱付款。這說明選擇架構中的暗黑模式如何引導使用者作出可能有害的選擇。 |
| <strong>資料私隱與使用者權利</strong> | 2021 年，有報道指 [Facebook 有超過 5.3 億名使用者的資料外洩](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) 引發了對通知及透明度的疑問。這與另一宗獨立事件 [2019 $50 億美元 FTC 私隱和解案](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook)並無因果關係。應區分有文件記錄的事件、法律裁定和你對倫理問題的評估。 |

想了解更多案例研究？請參閱以下資源：

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) ——探討不同產業的倫理困境。 
* [Data Science Ethics 課程](https://www.coursera.org/learn/data-science-ethics#syllabus) ——深入探討具代表性的案例研究。
* [問題出現的案例](https://deon.drivendata.org/examples/) ——附有例子的 deon 檢查清單

> 🚨 想想你看過的案例研究——你在生活中有沒有遇過或受過類似的倫理挑戰影響？你能否想出至少一個其他案例研究，說明本節討論過的其中一項倫理挑戰？

## 應用倫理

我們已談過倫理概念、挑戰，以及真實情境中的案例研究。但我們該如何開始 _應用_ 倫理原則和實務到項目中？又該如何 _將_ 這些實務落實，以改善管治？讓我們探討一些實際解決方案： 

### 1. 專業守則

專業守則是組織鼓勵成員支持其倫理原則及使命宣言的一種方法。守則是 _道德指引_ 用以規範專業行為，協助僱員或成員作出符合所屬組織原則的決定。不過，守則的成效取決於成員是否自願遵守；許多組織亦會提供額外獎勵和懲罰，以推動成員遵守。

例子包括：

 * [牛津慕尼黑](http://www.code-of-ethics.org/code-of-conduct/) 倫理守則
 * [數據科學協會](http://datascienceassn.org/code-of-conduct.html) 行為守則 (於 2013 年制定)
 * [ACM 倫理及專業行為守則](https://www.acm.org/code-of-ethics) (自 1993 年起)

> 🚨 你是否屬於專業工程或數據科學組織？瀏覽其網站，看看是否有訂立專業倫理守則。這反映了哪些倫理原則？組織如何鼓勵成員遵守守則？

### 2. 倫理檢查清單

專業守則列明從業人員應有的 _倫理行為_ ，但在大型項目中，這些守則 [有其已知限制](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) ，尤其在執行方面。因此，許多數據科學專家 [提倡使用檢查清單](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md)，以便 <strong>更具體地將原則連結至實務</strong> ，並讓落實方式更明確、可執行。 

檢查清單會把問題轉化為「是/或否」的任務，以便落實執行，並納入標準產品發布流程中追蹤。 

例子包括：

 * [Deon](https://deon.drivendata.org/) ——一份通用數據倫理檢查清單，參考了 [業界建議](https://deon.drivendata.org/#checklist-citations) 編製，並提供命令列工具，方便整合。
 * [私隱審核檢查清單](https://cyber.harvard.edu/ecommerce/privacyaudit.html) ——從法律和社會風險角度，為資訊處理實務提供一般指引。
 * [AI 公平性檢查清單](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) ——由 AI 從業人員編製，協助在 AI 開發周期中採用及整合公平性檢查。
 * [數據與 AI 倫理的 22 個問題](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) ——較開放式的框架，旨在初步探討設計、實施及組織情境中的倫理問題。

### 3. 倫理規例

倫理關乎界定共同價值觀，並 _自願地_. <strong>遵規</strong> 則關乎 _遵守法律_ （若法律有相關規定）。 <strong>管治</strong> 廣義而言，涵蓋組織為執行倫理原則及遵守既定法律而採取的各種運作方式。

現今，組織內的管治有兩種形式。首先，這關乎界定 **合乎倫理的 AI** 原則，並建立實務做法，將其落實於組織所有 AI 相關項目中。其次，這關乎遵守所在區域政府訂立的所有 <strong>資料保障規例</strong> 。

資料保障及私隱規例的例子：

 * `1974`, [美國《私隱法》](https://www.justice.gov/opcl/privacy-act-1974) ——規管 _聯邦政府._ 收集、使用及披露個人資料的行為。
 * `1996`, [美國《健康保險流通與責任法案》 (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) ——保障個人健康資料。
 * `1998`, [美國《兒童網上私隱保障法》 (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) ——保障 13 歲以下兒童的資料私隱。
 * `2018`, [《一般資料保障規例》 (GDPR)](https://gdpr-info.eu/) ——訂明使用者權利、資料保障及私隱。
 * `2018`, [《加州消費者私隱法》 (CCPA)](https://www.oag.ca.gov/privacy/ccpa) 賦予消費者更多 _權利_ 以管理其 (個人) 資料。
 * `2021`此外，中國的 [《個人資訊保護法》](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) 於 2021 年 11 月 1 日通過並生效。這是重要的歷史里程碑，並非對所有現行義務的概述。請查閱適用於你所在司法管轄區及相關日期的法律和監管指引。

> 🚨 歐盟訂立的 GDPR (《一般資料保障規例》) 至今仍是最具影響力的資料私隱規例之一。你知道它亦訂明了 [8 項使用者權利](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) 以保障市民的數碼私隱和個人資料嗎？了解這些權利的內容及其重要性。


### 4. 倫理文化

請注意，兩者之間仍存在難以言喻的落差： _遵規_ (只是做到「符合法律條文的字面要求」) ，而處理 [系統性問題](https://www.coursera.org/learn/data-science-ethics/home/week/4) (（例如制度僵化、資訊不對稱及分配不公）) 則有助防止 AI 加速被武器化。 

後者需要 [協作方式來建立倫理文化](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) 藉此建立情感連繫和一致的共同價值觀， _並貫徹至各個組織_ 及整個業界。這需要組織建立更多 [正式的數據倫理文化](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) ，讓 _任何人_ 都能 [拉響安燈繩](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (及早提出倫理疑慮，) 並將 _倫理評估_ (（例如招聘時的評估）) 列為組建 AI 項目團隊的核心準則。

---

## [課堂後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## 複習與自學 

課程和書籍有助理解核心倫理概念及挑戰，而案例研究和工具則有助在真實情境中實踐應用倫理。以下是一些可供入門的資源。

* [Machine Learning For Beginners](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) ——Microsoft 提供的公平性課程。
* [負責任 AI 原則](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) ——Microsoft Learn 提供的免費學習路徑。
* [倫理與數據科學](https://resources.oreilly.com/examples/0636920203964) ——O'Reilly 電子書 (M. Loukides、H. Mason 等人)
* [數據科學倫理](https://www.coursera.org/learn/data-science-ethics#syllabus) ——密歇根大學的網上課程。
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) ——德克薩斯大學提供的案例研究。

## 作業

[撰寫一份數據倫理案例研究](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->