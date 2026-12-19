# AGENTS.md

## 專案概覽

Data Science for Beginners 是由 Microsoft Azure Cloud Advocates 推出的完整課程，為期 10 週，共 20 堂課。此儲存庫是學習資源，透過以專案為基礎的課程教授資料科學基礎概念，內容包括 Jupyter 筆記本、互動式測驗和實作作業。

使用 [study_guide.md](study_guide.md) 了解學習者的學習歷程，
[INSTALLATION.md](INSTALLATION.md) 了解支援的環境，
[VALIDATION.md](VALIDATION.md) 了解驗收檢查，並參閱
[CHANGELOG.md](CHANGELOG.md) 了解英文版更新歷程。

**主要技術:**

- **Jupyter 筆記本**: 以 Python 3 為主要學習媒介
- **Python 程式庫**: 使用 pandas、numpy、matplotlib 進行資料分析和視覺化
- **Vue.js 3 和 Vite**: 測驗應用程式 (quiz-app 資料夾)
- **Docsify**: 本機文件網站託管；CDN 資產仍需網路連線
- **Node.js/npm**: JavaScript 元件的套件管理
- **Markdown**: 所有課程內容和文件
- **R 和 SQL**: 獨立的 R 範例和本機關聯式資料練習
- **Azure Machine Learning SDK v2**: 傳統表格型機器學習；需要獨立的 Python 環境和即時服務驗證

**架構:**

- 具備大量翻譯內容的多語言教育資源庫
- 依課程模組編排 (從 1-Introduction 到 6-Data-Science-In-Wild)
- 每堂課都包含 README、筆記本、作業和測驗
- 獨立的 Vue.js 測驗應用程式，用於課前/和課後評量
- 完成文件所述設定後即可使用 GitHub Codespaces；儲存庫中沒有簽入 Dev Container 設定

## 範圍與安全

處理英文課程內容時，請修改撰寫來源，而非產生的
翻譯內容。 `scripts/english-manifest.json` 定義來源清單。
其中將 `quiz-app/src/assets/translations/en` 明確列為
翻譯目錄排除項目的例外。

- 保留所有其他翻譯樹、本地化筆記本，以及根目錄文件中的產生式
  CO-OP TRANSLATOR 區塊。
- 保留 20 堂課的順序、測驗識別碼，以及刻意保留給學習者的 TODO。
  不要為了讓測試通過而將練習改成已完成的解答。
- 在第 18 至 19 堂課中保留傳統 Azure Machine Learning。相關的 Foundry 或
  生成式 AI 課程是選用延伸內容，不可取代原有平台。
- 不要將認證資訊、帳戶專屬設定、測試產生的資料集、
  模型下載內容或執行後的筆記本輸出納入提交。
- 僅使用明確授權的 Azure 資源。進行即時測試前，請選定帳戶、
  訂用帳戶、區域和資源負責人；不要為了讓測試通過而
  放寬驗證、原則或共用資源設定。

## 設定指令

### 儲存庫設定

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Python 環境設定

本機教學設定檔支援 Python 3.12 和 3.13。CI 也會檢查
CPython 3.13.5 的確切基準版本；這是較舊的重現性目標，並非
建議避免安裝後續安全修補程式。請勿混用本機和 Azure
ML 相依性設定檔。

使用 PowerShell 時，可在不變更啟用原則的情況下使用環境：

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

使用其他 Shell 時，請依照 `INSTALLATION.md`.
中的啟用指示操作。以下指令假設已啟用預期環境；否則請使用該環境的
完整直譯器路徑。請將 `requirements.in` 視為直接相依性
規格，並將 `requirements.txt` 視為解析後的設定檔。測試相依性
變更，而不要以無版本限制的 `latest` 安裝取代固定版本。

### 測驗應用程式設定

```bash
# Navigate to quiz app
cd quiz-app

# Restore the checked-in dependency versions
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Run automated quiz checks
npm test

# Run lint checks
npm run lint
```

使用符合專案 `engines` 欄位要求的 Node.js 版本。Vite
開發網址通常是 `http://localhost:5173`；若連接埠已被占用，請使用
伺服器顯示的位址。

### Docsify 文件伺服器

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### 視覺化專案設定

對於 meaningful-visualizations 等視覺化專案 (第 13 堂課):

```powershell
# Navigate to starter or solution folder
cd 3-Data-Visualization\13-meaningful-visualizations\starter

# Restore dependencies
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Lint files
npm run lint
```

第 13 堂課刻意使用 Vue 的相容性組建來搭配現有的圖表
元件。請確保 `vue` 和 `@vue/compat` 版本相符，並在相依性或元件變更後執行圖表行為
測試。

## 開發工作流程

### 使用 Jupyter 筆記本

1. 在儲存庫根目錄啟動 Jupyter： `jupyter notebook`
2. 前往所需的課程資料夾
3. 開啟 `.ipynb` 檔案以進行練習
4. 遵循筆記本中宣告的工作目錄和輔助資料路徑
5. 大多數筆記本會使用 pandas、numpy 和 matplotlib；請確認已安裝這些套件

### 課程結構

每堂課通常包含：

- `README.md` - 含有理論和範例的主要課程內容
- `notebook.ipynb` - Jupyter 筆記本實作練習
- `assignment.ipynb` 或 `assignment.md` - 練習作業
- `solution/` 資料夾 - 解答筆記本和程式碼
- `images/` 資料夾 - 輔助視覺素材

### 測驗應用程式開發

- 採用 Vue.js 3 的應用程式，開發期間使用 Vite 熱重新載入
- 測驗儲存於 `quiz-app/src/assets/translations/`
- 每種語言都有自己的翻譯資料夾 (en、fr、es 等)
- 測驗編號從 0 開始，依序至 39 (共 40 個測驗)

### 新增翻譯

- 翻譯內容放在 `translations/` 儲存庫根目錄的資料夾中
- 每種語言都有與英文版對應的完整課程結構
- 已簽入的 Co-op Translator 設定位於
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`，並非使用中的工作流程。
  重新產生內容前，請先確認維護者的翻譯流程。
- 翻譯變更是獨立的工作：請閱讀該語言的 `AGENTS.md`
  並保留產生的結構。僅更新英文版時，請勿將翻譯變更
  納入其中。

## 測試指示

### 測驗應用程式測試

```bash
cd quiz-app

# Run lint checks
npm run lint

# Check quiz catalog, scoring and routing behavior
npm test

# Test build process
npm run build

# Manual testing: Start dev server and verify quiz functionality
npm run serve
```

### 筆記本測試

- 從儲存庫根目錄執行 `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` ；輸出目錄必須位於簽出目錄之外
- 將英文資產清單保持在 `scripts/python-assets.json` 最新狀態
- 保留刻意留給學習者的 TODO 和明確宣告的教學例外
- 確認資料檔案可供存取，且輸出能正確產生
- 確認視覺化內容能正確呈現
- 執行 `python -m unittest discover -s scripts -p "test_*.py"` 以測試入門範例和執行器保護機制
- 分別驗證 R、試算表、瀏覽器和 Azure 即時服務流程；請參閱 `VALIDATION.md`
- 本機筆記本執行器會將獨立設定檔的資產標示為受阻，
  而非執行付費服務。一般本機範圍的成功並不代表
  整門課程都通過。只有在所有必要設定檔 `--require-all` 皆可用時，才使用
  。

### 試算表和資料庫測試

從儲存庫根目錄執行本機資料庫和試算表輔助工具的迴歸測試：
：

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

第二個指令需要 LibreOffice Calc 和 Poppler。它會重新計算
暫存的活頁簿副本並繪製圖表；缺少引擎時會標示為受阻，
而非通過。英文版工作流程會在單一 Linux 設定檔中執行此檢查，
並保留其佐證資料。使用 Excel UI 進行操作則是另一項檢查。

Cosmos 驗證是選擇性項目，且與本機 Python 設定檔分開。其
輔助工具不會佈建 Azure 帳戶。請先確認選定的身分和
專用測試目標，使用最低限度的範圍存取權，並明確指定
清理責任人。不要在一般的提取要求工作中執行付費雲端測試或
入口網站登入流程。

離線 SDK 工作會安裝並檢查 ML 和 Cosmos 設定檔，接著
在未驗證的情況下執行其合約和隔離測試。ML 即時服務
會在經審核且具版本管理的遠端環境中使用課程的評分介面卡；
本機 SDK 設定檔並非該服務執行環境。清理前請記錄實際有效和
格式錯誤的 HTTP 回應，而不只是用戶端例外。

### 文件測試

從儲存庫根目錄執行：

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

這些檢查會使用英文清單、保留產生的翻譯區塊，
並檢查本機目標和錨點。Markdown 檢查也涵蓋根目錄
`AGENTS.md`。這些檢查無法證明所有外部 URL 或託管服務
皆可使用。大幅變更版面配置或內容後，請檢查呈現後的
學習者文件。

使用 `npm run test:browser` 測試實際網站的/測驗流程，而不只是空白的
瀏覽器頁面。第 13 堂課另有圖表瀏覽器測試。適用時，
使用 `PUPPETEER_EXECUTABLE_PATH` 或
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` 選取已安裝且受支援的瀏覽器。
保持沙箱啟用，且只停止由測試建立的處理程序。

### 提取要求自動化

`.github/workflows/english-curriculum-validation.yml` 是主要的
跨執行環境驗收工作流程。 `.github/workflows/curriculum-build-validation.yml`
和 `.github/workflows/codeql.yml` 提供互補的組建/安全性檢查。
實務可行時，請擴充現有工作，而非重複執行耗費資源的檢查。

- 確保一般提取要求檢查可重現、沒有特殊權限，且不需要
  Azure 認證資訊或付費佈建。
- 依照儲存庫現行作法，固定第三方動作的版本。
  不要使用具特殊權限的 `pull_request_target`
  權杖執行提取要求程式碼。
- 上傳有助於診斷失敗的資訊，但不得包含認證資訊或私人設定
  細節。略過或受阻的執行環境不代表測試通過。
- 修正行為時，請新增直接相關的迴歸測試。回報
  實際測試的修訂版本、環境和指令結果。

### 程式碼品質檢查

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## 程式碼風格指南

### Python (Jupyter 筆記本)

- Python 程式碼請遵循 PEP 8 風格指南
- 使用能清楚說明所分析資料的變數名稱
- 在程式碼儲存格之前加入說明用的 Markdown 儲存格
- 讓每個程式碼儲存格專注於單一概念或操作
- 使用 pandas 操作資料，並使用 matplotlib 進行視覺化
- 常見的匯入模式：
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- 遵循現有的 Vue.js 3 元件模式和最佳做法
- ESLint 設定位於 `quiz-app/eslint.config.js`
- 使用 Vue 單一檔案元件 (.vue 檔案)
- 維持元件式架構
- 提交變更前執行 `npm run lint` 。

### Markdown 文件

- 使用清楚的標題層級 (# ## ### 等。)
- 加入含有語言標示的程式碼區塊
- 為圖片加入替代文字
- 連結至相關課程和資源
- 合理控制行長，以利閱讀
- 定義新的技術詞彙、說明範例的重要性，並將其連結
  至前述概念。使用清楚且鼓勵性的語言，避免承諾
  結果或準確性一定有保證。
- 在新學習指南中，請先介紹各節，再列出清單或程式碼。逐步擴充程式碼
  範例：先建立小型基礎，再加入一個概念，最後形成可重複使用的
  操作；並說明輸出內容和可能發生的錯誤。
- 保留實用的標題錨點。清楚標示偽程式碼和歷史資料，
  並確保表格列與欄定義一致。
- 變更影響學習者 `study_guide.md` 學習路徑或支援的學習體驗時，請更新 `CHANGELOG.md` 和
  。

### 檔案組織

- 課程內容放在編號資料夾中 (例如 01-defining-data-science 等)
- 解答放在專用的 `solution/` 子資料夾中
- 翻譯內容在 `translations/` 資料夾中依照英文版結構排列
- 資料檔案放在 `data/` 或課程專屬資料夾中

## 組建與部署

### 測驗應用程式部署

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Azure Static Web Apps 部署

quiz-app 可部署至 Azure Static Web Apps：

1. 建立 Azure Static Web App 資源
2. 連結至 GitHub 儲存庫
3. 設定組建設定：
   - 應用程式位置： `quiz-app`
   - 輸出位置： `dist`
4. 另外設定託管工作流程，並確認部署後的深層連結

驗證工作流程本身不會設定正式環境託管。
使用 `public/staticwebapp.config.json`；已棄用的 `routes.json` 並非
支援的設定。現有已追蹤的 `quiz-app/dist` 是產生輸出規則中刻意保留的
例外：請根據最終來源變更重新組建，絕不可從其他分支
複製帶有雜湊值的組建檔案。

### 文件網站

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- 此儲存庫不包含開發容器設定
- 請參閱 `INSTALLATION.md` 了解可用的 Codespaces 環境
- 透過 GitHub UI 在 Codespace 中開啟儲存庫
- 明確安裝固定版本的 Python 和 JavaScript 相依套件

## 提取要求指南

### 提交前

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### PR 標題格式

- 使用清楚且具描述性的標題
- 格式： `[Component] Brief description`
- 範例：
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### 必要檢查

- 確保所有程式碼皆可無錯誤執行
- 確認參考筆記本和宣告的練習設定儲存格可執行；
  保留刻意設計的練習和明確宣告的教學例外
- 確認 Vue.js 應用程式可成功組建
- 確認文件連結正常
- 若有修改測驗應用程式，請進行測試
- 確認無關的/產生式翻譯內容維持不變
- 分別檢查相關的 R、資料庫、試算表、瀏覽器和雲端檢查項目；
  若無法執行檢查，請記錄此情況，不要宣稱本機測試通過
  即可證明整門課程正常運作

### 貢獻指南

- 遵循現有程式碼風格和模式
- 為複雜邏輯新增說明性註解
- 更新相關文件
- 若適用，請在不同課程模組中測試變更
- 檢閱 CONTRIBUTING.md 檔案

## 其他說明

### 常用程式庫

- **pandas**: 資料操作與分析
- **numpy**: 數值運算
- **matplotlib**: 資料視覺化與繪圖
- **seaborn**: 統計資料視覺化 (部分課程)
- **scikit-learn**: 機器學習 (進階課程)

### 使用資料檔案

- 資料檔案位於 `data/` 資料夾或課程專屬目錄中
- 大多數筆記本預期資料檔案位於相對路徑
- CSV 檔案是主要的資料格式
- 部分課程會使用 JSON 作為非關聯式資料範例

### 多語言支援

- 提供 40 多種語言的翻譯，並在存放庫中提供 Co-op Translator 指引
- Co-op Translator YAML 是範本/參考資料位於
  `.github/PULL_REQUEST_TEMPLATE/`；它不會從該目錄執行
- 翻譯位於 `translations/` 含有語言代碼的資料夾中
- 測驗翻譯位於 `quiz-app/src/assets/translations/`

### 開發環境選項

1. <strong>本機開發</strong>: 在本機安裝 Python、Jupyter、Node.js
2. **GitHub Codespaces**: 在瀏覽器中託管的開發環境，並明確設定課程環境
3. <strong>自訂容器</strong>: 由貢獻者管理的環境；未提供 Dev Container 設定
4. <strong>其他筆記本託管平台</strong>: 可選用的環境，需自行檢查相依性與執行狀況

### 課程內容指引

- 每堂課皆可獨立學習，但會以先前的概念為基礎
- 課前測驗會檢視先備知識
- 課後測驗可加深學習
- 作業提供實作練習
- 圖像筆記提供視覺化摘要

### 常見問題疑難排解

**Jupyter 核心問題:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**npm 安裝失敗:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**筆記本中的匯入錯誤:**

- 確認已安裝所有必要的程式庫
- 本機課程設定檔請使用 Python 3.12 或 3.13；Azure ML 使用獨立的相依性設定檔
- 確認已啟用虛擬環境

**Docsify 無法載入:**

- 確認您是從存放庫根目錄提供服務
- 確認 `index.html` 存在
- 確認網路存取正常 (連接埠 3000)

### 效能考量

- 大型資料集可能需要一些時間才能在筆記本中載入
- 複雜圖表的視覺化呈現可能較慢
- Vue.js 開發伺服器支援熱重新載入，可快速反覆調整
- 正式環境建置會經過最佳化與縮減

### 安全性注意事項

- 不得提交敏感資料或認證資訊
- 優先採用文件所述的 Azure 無金鑰驗證方式。請勿放入
  帳戶身分、認證資訊、私人套件來源或連線
  字串至範例、螢幕擷取畫面、筆記本輸出或公開報告中。
- 與 Azure 相關的課程可能需要 Azure 帳戶認證資訊
- 更新相依性以取得安全性修補程式

## 參與翻譯

- 遵循維護者的翻譯流程；請勿啟用或變更
  僅限英文內容更新所使用的翻譯自動化
- 歡迎手動修正，以提升翻譯準確度
- 遵循現有的翻譯資料夾結構
- 更新測驗連結，加入語言參數： `?loc=fr`
- 測試翻譯後的課程，確認呈現正常

## 相關資源

- 主要課程： https://aka.ms/datascience-beginners
- Microsoft Learn： https://learn.microsoft.com/training/
- 學生中心： https://learn.microsoft.com/training/student-hub/
- 專屬 Discord 頻道： https://aka.ms/foundry/discord
- 其他 Microsoft 課程：ML for Beginners、AI for Beginners、Web Dev for Beginners

## 專案維護

- 定期更新以確保內容與時俱進
- 歡迎社群貢獻
- 在 GitHub 上追蹤問題
- 由課程維護者審查 PR
- 每月檢視並更新內容

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->