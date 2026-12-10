# 初學者資料科學課程大綱

[![在 GitHub Codespaces 中開啟](https://github.com/codespaces/badge.svg)](https://github.com/codespaces/new?hide_repo_select=true&ref=main&repo=344191198)

[![GitHub 授權條款](https://img.shields.io/github/license/microsoft/Data-Science-For-Beginners.svg)](https://github.com/microsoft/Data-Science-For-Beginners/blob/master/LICENSE)
[![GitHub 貢獻者](https://img.shields.io/github/contributors/microsoft/Data-Science-For-Beginners.svg)](https://GitHub.com/microsoft/Data-Science-For-Beginners/graphs/contributors/)
[![GitHub 問題](https://img.shields.io/github/issues/microsoft/Data-Science-For-Beginners.svg)](https://GitHub.com/microsoft/Data-Science-For-Beginners/issues/)
[![GitHub 提取要求](https://img.shields.io/github/issues-pr/microsoft/Data-Science-For-Beginners.svg)](https://GitHub.com/microsoft/Data-Science-For-Beginners/pulls/)
[![歡迎提交 PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHub 監察者](https://img.shields.io/github/watchers/microsoft/Data-Science-For-Beginners.svg?style=social&label=Watch)](https://GitHub.com/microsoft/Data-Science-For-Beginners/watchers/)
[![GitHub 分支](https://img.shields.io/github/forks/microsoft/Data-Science-For-Beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/Data-Science-For-Beginners/network/)
[![GitHub 星標](https://img.shields.io/github/stars/microsoft/Data-Science-For-Beginners.svg?style=social&label=Star)](https://GitHub.com/microsoft/Data-Science-For-Beginners/stargazers/)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry 開發人員論壇](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

Microsoft 的 Azure Cloud Advocates 很高興為大家提供一套為期 10 週、共 20 堂課的資料科學課程。每堂課都包括課前和課後小測驗、完成課堂的書面指引、解答及作業。我們以專案為本的教學法，讓你在動手製作的同時學習；這是讓新技能「紮根」的有效方法。

**衷心感謝我們的作者:** [Jasmine Greenaway](https://www.twitter.com/paladique), [Dmitry Soshnikov](http://soshnikov.com), [Nitya Narasimhan](https://twitter.com/nitya), [Jalen McGee](https://twitter.com/JalenMcG), [Jen Looper](https://twitter.com/jenlooper), [Maud Levy](https://twitter.com/maudstweets), [Tiffany Souterre](https://twitter.com/TiffanySouterre), [Christopher Harrison](https://www.twitter.com/geektrainer).

**🙏 特別感謝我們的 [Microsoft 學生大使](https://studentambassadors.microsoft.com/) 作者、審閱者及內容貢獻者,** 特別鳴謝 Aaryan Arora、 [Aditya Garg](https://github.com/AdityaGarg00), [Alondra Sanchez](https://www.linkedin.com/in/alondra-sanchez-molina/), [Ankita Singh](https://www.linkedin.com/in/ankitasingh007), [Anupam Mishra](https://www.linkedin.com/in/anupam--mishra/), [Arpita Das](https://www.linkedin.com/in/arpitadas01/)、ChhailBihari Dubey、 [Dibri Nsofor](https://www.linkedin.com/in/dibrinsofor), [Dishita Bhasin](https://www.linkedin.com/in/dishita-bhasin-7065281bb), [Majd Safi](https://www.linkedin.com/in/majd-s/), [Max Blum](https://www.linkedin.com/in/max-blum-6036a1186/), [Miguel Correa](https://www.linkedin.com/in/miguelmque/), [Mohamma Iftekher (Iftu) Ebne Jalal](https://twitter.com/iftu119), [Nawrin Tabassum](https://www.linkedin.com/in/nawrin-tabassum), [Raymond Wangsa Putra](https://www.linkedin.com/in/raymond-wp/), [Rohit Yadav](https://www.linkedin.com/in/rty2423)、Samridhi Sharma、 [Sanya Sinha](https://www.linkedin.com/mwlite/in/sanya-sinha-13aab1200),
[Sheena Narula](https://www.linkedin.com/in/sheena-narua-n/), [Tauqeer Ahmad](https://www.linkedin.com/in/tauqeerahmad5201/)、Yogendrasingh Pawar、 [Vidushi Gupta](https://www.linkedin.com/in/vidushi-gupta07/), [Jasleen Sondhi](https://www.linkedin.com/in/jasleen-sondhi/)

|![@sketchthedocs 繪製的速寫筆記 https://sketchthedocs.dev](./sketchnotes/00-Title.png)|
|:---:|
| 初學者資料科學課程 - _速寫筆記由 [@nitya 繪製](https://twitter.com/nitya)_ |

### 🌐 多語言支援

#### 翻譯由以下團隊維護： [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[阿拉伯文](../ar/README.md) | [孟加拉文](../bn/README.md) | [保加利亞文](../bg/README.md) | [緬甸文 (緬甸)](../my/README.md) | [中文 (簡體)](../zh-CN/README.md) | [中文 (繁體，香港)](./README.md) | [中文 (繁體，澳門)](../zh-MO/README.md) | [中文 (繁體，台灣)](../zh-TW/README.md) | [克羅地亞文](../hr/README.md) | [捷克文](../cs/README.md) | [丹麥文](../da/README.md) | [荷蘭文](../nl/README.md) | [愛沙尼亞文](../et/README.md) | [芬蘭文](../fi/README.md) | [法文](../fr/README.md) | [德文](../de/README.md) | [希臘文](../el/README.md) | [希伯來文](../he/README.md) | [印度文](../hi/README.md) | [匈牙利文](../hu/README.md) | [印尼文](../id/README.md) | [意大利文](../it/README.md) | [日文](../ja/README.md) | [卡納達文](../kn/README.md) | [高棉文](../km/README.md) | [韓文](../ko/README.md) | [立陶宛文](../lt/README.md) | [馬來文](../ms/README.md) | [馬拉雅拉姆文](../ml/README.md) | [馬拉地文](../mr/README.md) | [尼泊爾文](../ne/README.md) | [尼日利亞皮欽語](../pcm/README.md) | [挪威文](../no/README.md) | [波斯文 (波斯語)](../fa/README.md) | [波蘭文](../pl/README.md) | [葡萄牙文 (巴西)](../pt-BR/README.md) | [葡萄牙文 (葡萄牙)](../pt-PT/README.md) | [旁遮普文 (古木基文)](../pa/README.md) | [羅馬尼亞文](../ro/README.md) | [俄文](../ru/README.md) | [塞爾維亞文 (西里爾字母)](../sr/README.md) | [斯洛伐克文](../sk/README.md) | [斯洛文尼亞文](../sl/README.md) | [西班牙文](../es/README.md) | [斯瓦希里文](../sw/README.md) | [瑞典文](../sv/README.md) | [他加祿文 (菲律賓文)](../tl/README.md) | [泰米爾文](../ta/README.md) | [泰盧固文](../te/README.md) | [泰文](../th/README.md) | [土耳其文](../tr/README.md) | [烏克蘭文](../uk/README.md) | [烏爾都文](../ur/README.md) | [越南文](../vi/README.md)

> **偏好在本機複製儲存庫？?**
>
> 此儲存庫包含 50 多種語言的翻譯，大幅增加了下載大小。如要在複製時略過翻譯，請使用稀疏檢出：
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/Data-Science-For-Beginners.git
> cd Data-Science-For-Beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/Data-Science-For-Beginners.git
> cd Data-Science-For-Beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> 這樣你就能取得完成課程所需的一切，而且下載速度會快得多。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**如需其他翻譯，支援的語言請參閱 [此處](https://github.com/Azure/co-op-translator/blob/main/getting_started/supported-languages.md)**

#### 加入我們的社群 
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

我們正在舉辦 Discord「與 AI 一起學習」系列活動，了解更多並加入我們： [與 AI 一起學習系列](https://aka.ms/learnwithai/discord) 活動日期為 2025 年 9 月 18 日至 30 日。你將學到使用 GitHub Copilot 進行資料科學的技巧和訣竅。

![與 AI 一起學習系列](../../translated_images/zh-HK/1.2b28cdc6205e26fe.webp)

# 你是學生嗎？

從以下資源開始：

- [Student Hub 頁面](https://docs.microsoft.com/en-gb/learn/student-hub?WT.mc_id=academic-77958-bethanycheum) 在此頁面，你會找到適合初學者的資源、學生套裝，甚至有方法取得免費的證書兌換券。這個頁面值得你加入書籤並不時查看，因為我們至少每月都會更新內容。
- [Microsoft Learn 學生大使](https://studentambassadors.microsoft.com?WT.mc_id=academic-77958-bethanycheum) 加入全球學生大使社群，這或許能成為你加入 Microsoft 的途徑。

# 開始使用

## 📚 說明文件

- **[安裝指南](INSTALLATION.md)** - 為初學者提供逐步設定指示
- **[使用指南](USAGE.md)** - 範例及常見工作流程
- **[疑難排解](TROUBLESHOOTING.md)** - 常見問題的解決方案
- **[貢獻指南](CONTRIBUTING.md)** - 如何為此專案作出貢獻
- **[教師專區](for-teachers.md)** - 教學指引及課堂資源

## 👨‍🎓 學生專區
> <strong>完全初學者</strong>: 剛開始接觸資料科學？不妨從我們的 [適合初學者的範例](examples/README.md)! 這些簡單且附有詳盡註解的範例，能助你在深入學習完整課程前了解基本概念。
> **[學生](https://aka.ms/student-page)**: 如要自行使用此課程，請複製整個儲存庫，並從課前小測驗開始，獨立完成練習。然後閱讀課程內容並完成其餘活動。嘗試透過理解課程來完成專案，而不是直接複製解答程式碼；不過，該程式碼可在 /每個以專案為本的課堂的 solutions 資料夾中找到。你也可以和朋友組成學習小組，一起學習課程內容。如要進一步學習，我們建議參閱 [Microsoft Learn](https://docs.microsoft.com/en-us/users/jenlooper-2911/collections/qprpajyoy3x0g7?WT.mc_id=academic-77958-bethanycheum).

**快速入門:**
1. 查看 [安裝指南](INSTALLATION.md) 以設定你的環境
2. 閱讀 [使用指南](USAGE.md) 以了解如何使用此課程
3. 從第 1 課開始，按順序學習
4. 加入我們的 [Discord 社群](https://aka.ms/ds4beginners/discord) 以取得支援

## 👩‍🏫 教師專區

> <strong>教師</strong>: 我們 [提供了一些建議](for-teachers.md) 說明如何使用此課程。我們期待收到你的意見 [到我們的討論論壇](https://github.com/microsoft/Data-Science-For-Beginners/discussions)!

## 認識團隊

[![宣傳影片](../../ds-for-beginners.gif)](https://youtu.be/8mzavjQSMM4 "Promo video")

**GIF 由** [Mohit Jaisal 製作](https://www.linkedin.com/in/mohitjaisal)

> 🎥 按一下上方圖片，觀看介紹此專案及其創作者的影片！!

## 教學理念

編寫此課程時，我們選定了兩項教學原則：以專案為本，以及加入頻密的小測驗。完成此系列課程後，學生將學會資料科學的基本原則，包括倫理概念、資料準備、不同的資料處理方法、資料視覺化、資料分析、資料科學在現實世界中的應用等。

此外，課前的低風險小測驗能讓學生專注於學習相關主題，而課後的第二次小測驗則有助鞏固所學。此課程旨在提供靈活又有趣的學習體驗，可以完整修讀，亦可以選讀部分內容。專案由簡入手，並會在 10 週課程結束前逐漸變得更複雜。

> 查閱我們的 [行為守則](CODE_OF_CONDUCT.md), [貢獻](CONTRIBUTING.md), [翻譯](CONTRIBUTING.md#for-translations) 指引。我們歡迎你提出具建設性的意見!

## 每堂課包括：

- 可選的速寫筆記
- 可選的補充影片
- 課前熱身小測驗
- 書面課程內容
- 對於以專案為本的課堂，提供逐步建立專案的指南
- 知識測驗
- 挑戰
- 補充閱讀
- 作業
- [課後測驗](https://ff-quizzes.netlify.app/en/)

> <strong>關於測驗的備註</strong>: 所有測驗都放在 Quiz-App 資料夾內，總共有 40 個測驗，每個測驗有三條問題。課堂中有相關連結，你亦可以在本機執行測驗應用程式，或部署到 Azure；請按照 `quiz-app` 資料夾中的指示操作。這些內容正逐步本地化。

## 🎓 適合初學者的範例

**初學數據科學？?** 我們特別建立了 [範例目錄](examples/README.md) 內有簡單而註解詳盡的程式碼，助你入門：

- 🌟 **Hello World** - 你的第一個數據科學程式
- 📂 <strong>載入數據</strong> - 學習讀取及探索數據集
- 📊 <strong>簡單分析</strong> - 計算統計數據並找出規律
- 📈 <strong>基本視覺化</strong> - 製作圖表
- 🔬 <strong>真實世界專案</strong> - 從頭到尾完成整個工作流程

每個範例都附有詳盡註解，逐步解釋每個步驟，非常適合完全沒有經驗的初學者!

👉 **[從範例開始](examples/README.md)** 👈

## 課堂


|![ Sketchnote 由 @sketchthedocs 繪製 https://sketchthedocs.dev](./sketchnotes/00-Roadmap.png)|
|:---:|
| 初學者數據科學：路線圖 - _Sketchnote 由 [@nitya 繪製](https://twitter.com/nitya)_ |


| 課堂編號 | 主題 | 課堂分類 | 學習目標 | 相關課堂 | 作者 |
| :-----------: | :----------------------------------------: | :--------------------------------------------------: | :-----------------------------------------------------------------------------------------------------------------------------------------------------------------------: | :---------------------------------------------------------------------: | :----: |
| 01 | 定義數據科學 | [簡介](1-Introduction/README.md) | 了解數據科學背後的基本概念，以及它與人工智能、機器學習和大數據的關係。 | [課堂](1-Introduction/01-defining-data-science/README.md) [影片](https://youtu.be/beZ7Mb_oz9I) | [Dmitry](http://soshnikov.com) |
| 02 | 數據科學倫理 | [簡介](1-Introduction/README.md) | 數據倫理的概念、挑戰及框架。 | [課堂](1-Introduction/02-ethics/README.md) | [Nitya](https://twitter.com/nitya) |
| 03 | 定義數據 | [簡介](1-Introduction/README.md) | 數據的分類方式及常見來源。 | [課堂](1-Introduction/03-defining-data/README.md) | [Jasmine](https://www.twitter.com/paladique) |
| 04 | 統計與概率簡介 | [簡介](1-Introduction/README.md) | 運用概率及統計的數學技巧理解數據。 | [課堂](1-Introduction/04-stats-and-probability/README.md) [影片](https://youtu.be/Z5Zy85g4Yjw) | [Dmitry](http://soshnikov.com) |
| 05 | 使用關聯式數據 | [使用數據](2-Working-With-Data/README.md) | 介紹關聯式數據，以及使用結構化查詢語言（亦稱 SQL）探索和分析關聯式數據的基礎 (讀音為「see-quell」). | [課堂](2-Working-With-Data/05-relational-databases/README.md) | [Christopher](https://www.twitter.com/geektrainer) | | |
| 06 | 使用 NoSQL 數據 | [使用數據](2-Working-With-Data/README.md) | 介紹非關聯式數據、其不同類型，以及探索和分析文件資料庫的基礎。 | [課堂](2-Working-With-Data/06-non-relational/README.md) | [Jasmine](https://twitter.com/paladique)|
| 07 | 使用 Python | [使用數據](2-Working-With-Data/README.md) | 介紹使用 Python 及 Pandas 等程式庫探索數據的基礎。建議先具備 Python 程式設計的基礎知識。 | [課堂](2-Working-With-Data/07-python/README.md) [影片](https://youtu.be/dZjWOGbsN4Y) | [Dmitry](http://soshnikov.com) |
| 08 | 數據準備 | [使用數據](2-Working-With-Data/README.md) | 介紹清理及轉換數據的技巧，以應對數據缺失、不準確或不完整等問題。 | [課堂](2-Working-With-Data/08-data-preparation/README.md) | [Jasmine](https://www.twitter.com/paladique) |
| 09 | 將數量視覺化 | [數據視覺化](3-Data-Visualization/README.md) | 學習使用 Matplotlib 將鳥類數據視覺化 🦆 | [課堂](3-Data-Visualization/09-visualization-quantities/README.md) | [Jen](https://twitter.com/jenlooper) |
| 10 | 將數據分佈視覺化 | [數據視覺化](3-Data-Visualization/README.md) | 將某個區間內的觀察結果及趨勢視覺化。 | [課堂](3-Data-Visualization/10-visualization-distributions/README.md) | [Jen](https://twitter.com/jenlooper) |
| 11 | 將比例視覺化 | [數據視覺化](3-Data-Visualization/README.md) | 將離散及分組百分比視覺化。 | [課堂](3-Data-Visualization/11-visualization-proportions/README.md) | [Jen](https://twitter.com/jenlooper) |
| 12 | 將關係視覺化 | [數據視覺化](3-Data-Visualization/README.md) | 將不同數據集及其變數之間的關聯和相關性視覺化。 | [課堂](3-Data-Visualization/12-visualization-relationships/README.md) | [Jen](https://twitter.com/jenlooper) |
| 13 | 有意義的視覺化 | [數據視覺化](3-Data-Visualization/README.md) | 提供技巧及指引，助你製作有助有效解決問題及發掘洞見的視覺化內容。 | [課堂](3-Data-Visualization/13-meaningful-visualizations/README.md) | [Jen](https://twitter.com/jenlooper) |
| 14 | 數據科學生命週期簡介 | [生命週期](4-Data-Science-Lifecycle/README.md) | 介紹數據科學生命週期，以及第一步：取得和擷取數據。 | [課堂](4-Data-Science-Lifecycle/14-Introduction/README.md) | [Jasmine](https://twitter.com/paladique) |
| 15 | 分析 | [生命週期](4-Data-Science-Lifecycle/README.md) | 數據科學生命週期的這個階段，重點介紹分析數據的技巧。 | [課堂](4-Data-Science-Lifecycle/15-analyzing/README.md) | [Jasmine](https://twitter.com/paladique) | | |
| 16 | 溝通 | [生命週期](4-Data-Science-Lifecycle/README.md) | 數據科學生命週期的這個階段，重點介紹如何呈現從數據中得出的洞見，讓決策者更容易理解。 | [課堂](4-Data-Science-Lifecycle/16-communication/README.md) | [Jalen](https://twitter.com/JalenMcG) | | |
| 17 | 雲端數據科學 | [雲端數據](5-Data-Science-In-Cloud/README.md) | 這系列課堂介紹雲端數據科學及其優點。 | [課堂](5-Data-Science-In-Cloud/17-Introduction/README.md) | [Tiffany](https://twitter.com/TiffanySouterre) 和 [Maud](https://twitter.com/maudstweets) |
| 18 | 雲端數據科學 | [雲端數據](5-Data-Science-In-Cloud/README.md) | 使用低程式碼工具訓練模型。 |[課堂](5-Data-Science-In-Cloud/18-Low-Code/README.md) | [Tiffany](https://twitter.com/TiffanySouterre) 和 [Maud](https://twitter.com/maudstweets) |
| 19 | 雲端數據科學 | [雲端數據](5-Data-Science-In-Cloud/README.md) | 使用 Azure Machine Learning Studio 部署模型。 | [課堂](5-Data-Science-In-Cloud/19-Azure/README.md)| [Tiffany](https://twitter.com/TiffanySouterre) 和 [Maud](https://twitter.com/maudstweets) |
| 20 | 真實世界中的數據科學 | [實際應用](6-Data-Science-In-Wild/README.md) | 由數據科學推動的真實世界專案。 | [課堂](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | [Nitya](https://twitter.com/nitya) |

## GitHub Codespaces

按照以下步驟，在 Codespace 中開啟此範例：
1. 按一下「Code」下拉式選單，然後選擇「Open with Codespaces」。
2. 在窗格底部選擇「+ New codespace」。
如要了解更多資訊，請參閱 [GitHub 文件](https://docs.github.com/en/codespaces/developing-in-codespaces/creating-a-codespace-for-a-repository#creating-a-codespace).

## VSCode Remote - Containers
按照以下步驟，使用本機電腦及 VSCode 的 VS Code Remote - Containers 擴充功能，在容器中開啟此儲存庫：

1. 如果你是首次使用開發容器，請確保系統符合先決條件， (即已安裝 Docker) （詳情請參閱） [入門文件](https://code.visualstudio.com/docs/devcontainers/containers#_getting-started).

如要使用此儲存庫，你可以在隔離的 Docker 磁碟區中開啟它：

<strong>注意</strong>: 此操作在幕後會使用 Remote-Containers： **Clone Repository in Container Volume...** 指令，在 Docker 磁碟區中複製原始程式碼，而非複製到本機檔案系統。 [磁碟區](https://docs.docker.com/storage/volumes/) 是保存容器數據的首選方式。

你也可以開啟已複製或下載到本機的儲存庫版本：

- 將此儲存庫複製到本機檔案系統。
- 按 F1，然後選擇 **Remote-Containers: Open Folder in Container...** 指令。
- 選取此資料夾的複本，等待容器啟動，然後試用看看。

## 離線存取

你可以使用 [Docsify](https://docsify.js.org/#/)離線瀏覽此文件。請先 Fork 此儲存庫， [安裝 Docsify](https://docsify.js.org/#/quickstart) 到本機電腦，然後在此儲存庫的根目錄輸入 `docsify serve`。網站會在 localhost 的 3000 連接埠上提供服務： `localhost:3000`.

> 請注意，Docsify 不會顯示筆記本，因此如要執行筆記本，請另外在執行 Python kernel 的 VS Code 中操作。

## 其他課程

我們的團隊亦製作了其他課程，! 歡迎參閱：

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j 初學者課程](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js 初學者課程](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain 初學者課程](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![AZD 初學者課程](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI 初學者課程](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP 初學者課程](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI Agents 初學者課程](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 生成式 AI 系列
[![生成式 AI 初學者課程](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### 核心學習
[![機器學習初學者課程](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![數據科學初學者課程](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![人工智能初學者課程](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![網絡安全初學者課程](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![網頁開發初學者課程](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![物聯網初學者課程](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR 開發初學者課程](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot 系列
[![Copilot AI 配對程式設計](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot for C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot 探索之旅](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## 取得協助

**遇到問題？?** 請參閱我們的 [疑難排解指南](TROUBLESHOOTING.md) ，尋找常見問題的解決方法。

如果你在開發 AI 應用程式時遇到困難或有任何疑問，歡迎加入社群，與其他學習者和經驗豐富的開發人員交流 MCP。這是一個互相支持的社群，歡迎大家提問，並樂於分享知識。

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

如果你在開發時有產品意見或遇到錯誤，請前往：

[![Microsoft Foundry 開發人員論壇](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->