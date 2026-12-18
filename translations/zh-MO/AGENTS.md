# AGENTS.md

## 專案概覽

Data Science for Beginners 是由 Microsoft Azure Cloud Advocates 編寫的全面課程，為期 10 週，共 20 節課。本儲存庫是學習資源，透過以專案為本的課程教授資料科學基礎概念，內容包括 Jupyter 筆記本、互動測驗及實作作業。

請參閱 [study_guide.md](study_guide.md) 以了解學習者的學習歷程；
[INSTALLATION.md](INSTALLATION.md) 以了解支援的環境；
[VALIDATION.md](VALIDATION.md) 以了解驗收檢查；以及
[CHANGELOG.md](CHANGELOG.md) 以了解英文版本更新記錄。

**主要技術:**

- **Jupyter 筆記本**: 以 Python 3 作為主要學習媒介
- **Python 程式庫**: 使用 pandas、numpy、matplotlib 進行資料分析及視覺化
- **Vue.js 3 和 Vite**: 測驗應用程式 (quiz-app 資料夾)
- **Docsify**: 本機文件託管；CDN 資產仍須連線至網絡
- **Node.js/npm**: JavaScript 元件的套件管理
- **Markdown**: 所有課程內容及文件
- **R 和 SQL**: 獨立的 R 範例及本機關聯式資料練習
- **Azure Machine Learning SDK v2**: 傳統表格機器學習；需要獨立的 Python 環境及即時服務驗證

**架構:**

- 包含多種語言的大型教育資源儲存庫，並提供大量翻譯
- 按課程模組編排 (由 1-Introduction 至 6-Data-Science-In-Wild)
- 每節課均包含 README、筆記本、作業及測驗
- 獨立的 Vue.js 測驗應用程式，用於課前/及課後評估
- 完成文件所述設定後可使用 GitHub Codespaces；儲存庫中沒有已提交的 Dev Container 設定

## 範圍及安全

處理英文課程時，請修改撰寫來源，而非已產生的
翻譯。 `scripts/english-manifest.json` 定義來源清單。
其中包括 `quiz-app/src/assets/translations/en` 作為明確例外，不受
翻譯目錄排除規則限制。

- 保留所有其他翻譯目錄、已本地化的筆記本，以及根目錄文件中已產生的
  CO-OP TRANSLATOR 區塊。
- 保留 20 節課的順序、測驗識別碼及刻意保留給學習者的 TODO。
  切勿為了讓測試通過而把練習改成已完成的解答。
- 在第 18 至 19 節課中保留傳統 Azure Machine Learning。相關的 Foundry 或
  生成式 AI 課程屬於可選延伸內容，並非替代平台。
- 不要將憑證、帳戶專屬設定、測試產生的資料集、
  模型下載及已執行的筆記本輸出提交至版本控制。
- 只使用明確獲授權的 Azure 資源。進行即時測試前，先選定帳戶、
  訂用帳戶、區域及資源擁有權；切勿為了讓測試通過而
  放寬驗證、原則或共用資源設定。

## 設定指令

### 儲存庫設定

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Python 環境設定

本機教學設定檔支援 Python 3.12 和 3.13。CI 亦會檢查
確切的 CPython 3.13.5 基準版本；這是較舊的可重現性目標，並非
建議避免安裝較新安全修補程式。請勿混用本機和 Azure
ML 相依性設定檔。

在 PowerShell 中，可在不變更啟用原則的情況下使用環境：

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

如使用其他 Shell，請依照 `INSTALLATION.md`.
中的啟用指示。以下指令假設已啟用預期的環境；否則請使用該環境的
完整直譯器路徑。將 `requirements.in` 視為直接相依性
規格，並將 `requirements.txt` 視為已解析的設定檔。測試相依性
變更，而非以無限制的 `latest` 安裝取代已固定版本。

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

請使用符合專案 `engines` 欄位要求的 Node.js 版本。Vite
開發 URL 通常是 `http://localhost:5173`；如果連接埠已被佔用，請使用
伺服器列印的位址。

### Docsify 文件伺服器

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### 視覺化專案設定

如 meaningful-visualizations 等視覺化專案 (第 13 節課):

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

第 13 節課刻意使用 Vue 的相容性組建，以支援現有的圖表
元件。請確保 `vue` 和 `@vue/compat` 版本相配，並在相依性或元件變更後執行圖表行為
測試。

## 開發工作流程

### 使用 Jupyter 筆記本

1. 在儲存庫根目錄啟動 Jupyter： `jupyter notebook`
2. 前往所需的課程資料夾
3. 開啟 `.ipynb` 檔案以完成練習
4. 遵循筆記本所指定的工作目錄及支援資料路徑
5. 大多數筆記本使用 pandas、numpy 和 matplotlib——請確保已安裝這些程式庫

### 課程結構

每節課通常包含：

- `README.md` - 具備理論及範例的主要課程內容
- `notebook.ipynb` - Jupyter 筆記本實作練習
- `assignment.ipynb` 或 `assignment.md` - 練習作業
- `solution/` 資料夾——解答筆記本及程式碼
- `images/` 資料夾——支援用的視覺素材

### 測驗應用程式開發

- 採用 Vue.js 3 的應用程式，開發期間使用 Vite 熱重載
- 測驗儲存於 `quiz-app/src/assets/translations/`
- 每種語言均有自己的翻譯資料夾 (en、fr、es 等)
- 測驗編號由 0 開始，最高至 39 (共 40 個測驗)

### 新增翻譯

- 翻譯檔案放在儲存庫根目錄的 `translations/` 資料夾內
- 每種語言的課程結構均完整仿照英文版本
- 已提交至儲存庫的 Co-op Translator 設定位於
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`，而非啟用中的工作流程。
  重新產生內容前，請確認維護者採用的翻譯流程。
- 翻譯變更屬於獨立工作：請閱讀該語言的 `AGENTS.md`
  並保留已產生的結構。請勿將翻譯變更納入僅限英文版本的
  更新。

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

- 從儲存庫根目錄執行 `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` ；輸出目錄必須位於儲存庫目錄之外
- 保留英文資產清單的 `scripts/python-assets.json` 現狀
- 保留刻意設定的學習者 TODO 及明確列出的教學例外
- 確認資料檔案可供存取，且輸出內容正確產生
- 檢查視覺化是否正確呈現
- 執行 `python -m unittest discover -s scripts -p "test_*.py"` 以測試入門範例及執行器防護措施
- 分別驗證 R、試算表、瀏覽器及 Azure 即時服務路徑；請參閱 `VALIDATION.md`
- 本機筆記本執行器會將獨立設定檔的資產標示為受阻，而不會
  執行付費服務。一般本機範圍測試成功，並不代表已通過
  整個課程。只有在所有必要設定檔均 `--require-all` 可用時，才使用
  。

### 試算表及資料庫測試

在儲存庫根目錄執行本機資料庫及試算表輔助工具的迴歸測試：
：

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

第二個指令需要 LibreOffice Calc 和 Poppler。它會重新計算
暫存活頁簿副本並轉換圖表；缺少所需引擎時會標示為受阻，
而非通過。英文工作流程會在單一 Linux 設定檔中執行此檢查，並
保留相關證據。Excel 介面操作示範則是另一項檢查。

Cosmos 驗證為自選項目，並與本機 Python 設定檔分開。其輔助工具
不會佈建 Azure 帳戶。請先確認所選身分及
專用測試目標，使用範圍最小的存取權限，並明確指定
清理工作的負責人。請勿從一般提取要求工作中執行付費雲端測試或
入口網站登入流程。

離線 SDK 工作會安裝並檢查 ML 和 Cosmos 兩種設定檔，然後
在沒有驗證的情況下執行其合約及隔離測試。即時 ML 服務
會在經審核且版本受控的遠端環境中使用課程的評分配接器；
本機 SDK 設定檔並非該服務執行環境。清理前，請記錄實際有效及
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

這些檢查會使用英文清單、保留已產生的翻譯區塊，
並檢查本機目標及錨點。Markdown 檢查亦涵蓋根目錄
`AGENTS.md`。這些檢查不能證明所有外部 URL 或託管服務均
可使用。大幅修改版面或內容後，請檢查呈現給學習者的文件。
。

使用 `npm run test:browser` 以測試實際網站的/測驗流程，而非只檢查空白
瀏覽器頁面。第 13 節課另有圖表瀏覽器測試。適當情況下，
請使用 `PUPPETEER_EXECUTABLE_PATH` 或
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` 選擇已安裝且受支援的瀏覽器。
保留沙盒啟用狀態，並只停止由測試建立的處理程序。

### 提取要求自動化

`.github/workflows/english-curriculum-validation.yml` 是主要的
跨執行環境驗收工作流程。 `.github/workflows/curriculum-build-validation.yml`
和 `.github/workflows/codeql.yml` 則提供補充的組建/及安全檢查。
可行情況下，請擴充現有工作，而非重複執行昂貴的檢查。

- 確保一般提取要求檢查可重現、不需特權，且不使用
  Azure 憑證或付費資源佈建。
- 按照儲存庫現行做法固定第三方動作的版本。
  切勿以具特權的 `pull_request_target`
  權杖執行提取要求程式碼。
- 上載有用的失敗診斷資訊，但不得包含憑證或私人設定
  詳細資料。略過或受阻的執行環境並不代表測試通過。
- 修正行為時，請新增直接相關的迴歸測試。報告
  實際測試的修訂版本、環境及指令結果。

### 程式碼品質檢查

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## 程式碼風格指引

### Python (Jupyter 筆記本)

- Python 程式碼遵循 PEP 8 風格指引
- 使用清晰的變數名稱，說明所分析的資料
- 在程式碼儲存格前加入 Markdown 儲存格作解釋
- 讓每個程式碼儲存格專注於單一概念或操作
- 使用 pandas 處理資料，並使用 matplotlib 進行視覺化
- 常見匯入模式：
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- 遵循現有的 Vue.js 3 元件模式及最佳做法
- ESLint 設定位於 `quiz-app/eslint.config.js`
- 使用 Vue 單檔元件 (.vue 檔案)
- 維持以元件為基礎的架構
- 執行 `npm run lint` 然後再提交變更

### Markdown 文件

- 使用清晰的標題層級 (# ## ### 等。)
- 加入標明語言的程式碼區塊
- 為圖片加入替代文字
- 連結至相關課程及資源
- 保持合理的行長，以便閱讀
- 定義新的技術術語，解釋範例的重要性，並將其連繫
  至前述概念。使用清晰且鼓勵性的語言，避免承諾
  結果或準確度必定有保證。
- 撰寫新的學習指南時，先介紹各節內容，再列出清單或程式碼。程式碼範例應
  由簡單基礎開始，逐步加入一個新概念，再示範可重複使用的
  操作；並解釋輸出結果及可能出現的錯誤。
- 保留有用的標題錨點。清楚標示偽程式碼及歷史資料，
  並確保表格列與欄定義對齊。
- 如果變更影響學習者的 `study_guide.md` 學習路徑或 `CHANGELOG.md` 支援的學習體驗，請更新
  。

### 檔案組織

- 課程內容放在編號資料夾內 (例如 01-defining-data-science 等)
- 解答放在專用的 `solution/` 子資料夾內
- 翻譯資料夾中的結構與英文版本一致，位於 `translations/` 資料夾內
- 資料檔案放在 `data/` 或課程專用資料夾內

## 組建及部署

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
2. 連接至 GitHub 儲存庫
3. 設定組建設定：
   - 應用程式位置： `quiz-app`
   - 輸出位置： `dist`
4. 另行設定託管工作流程，並驗證部署後的深層連結

驗證工作流程本身不會設定正式環境託管。
使用 `public/staticwebapp.config.json`；已棄用的 `routes.json` 並非
支援的設定。現有已追蹤的 `quiz-app/dist` 是刻意保留的
例外，不受產生輸出規則限制：請根據最終來源變更重新組建，
切勿從其他分支複製帶有雜湊值的組建檔案。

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
- 請遵循 `INSTALLATION.md` 在可用的 Codespaces 環境中進行設定
- 透過 GitHub 介面在 Codespace 中開啟儲存庫
- 明確安裝已固定版本的 Python 及 JavaScript 相依套件

## 提取要求指引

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

- 使用清晰且具描述性的標題
- 格式： `[Component] Brief description`
- 範例：
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### 必要檢查

- 確保所有程式碼均可正常執行
- 確認參考筆記本及指定的練習設定儲存格均可執行；
  保留刻意設計的練習及明確列出的教學例外
- 確認 Vue.js 應用程式可成功組建
- 檢查文件連結是否正常
- 如有修改，請測試測驗應用程式
- 確認無關的/已產生翻譯維持不變
- 分別檢查相關的 R、資料庫、試算表、瀏覽器及雲端檢查項目；
  若無法執行某些檢查，請記錄此情況，不要聲稱本機測試通過
  便能證明整個課程正常運作

### 貢獻指引

- 遵循現有程式碼風格及模式
- 為複雜邏輯加入說明註解
- 更新相關文件
- 如適用，請在不同課程模組中測試變更
- 閱讀 CONTRIBUTING.md 檔案

## 其他備註

### 常用程式庫

- **pandas**: 資料處理及分析
- **numpy**: 數值運算
- **matplotlib**: 資料視覺化及繪圖
- **seaborn**: 統計資料視覺化 (部分課程)
- **scikit-learn**: 機器學習 (進階課程)

### 使用資料檔案

- 位於 `data/` 資料夾或課程專屬目錄中的資料檔案
- 大部分筆記本都預期會在相對路徑中找到資料檔案
- CSV 檔案是主要的資料格式
- 部分課程會使用 JSON 作為非關聯式資料範例

### 多語言支援

- 提供 40 多種語言翻譯，並附有存放庫中的 Co-op Translator 指引
- Co-op Translator YAML 是一個範本/請參閱
  `.github/PULL_REQUEST_TEMPLATE/`；它不會從該目錄執行
- 翻譯位於 `translations/` 包含語言代碼的資料夾中
- 測驗翻譯位於 `quiz-app/src/assets/translations/`

### 開發環境選項

1. <strong>本機開發</strong>: 在本機安裝 Python、Jupyter、Node.js
2. **GitHub Codespaces**: 透過明確的課程設定在瀏覽器中開發
3. <strong>自訂容器</strong>: 由貢獻者管理的環境；沒有提供 Dev Container 設定
4. <strong>其他筆記本代管平台</strong>: 可選用的環境，須自行檢查相依項目及執行方式

### 課程內容指引

- 每節課均可獨立學習，但會建基於之前的概念
- 課前測驗會測試先備知識
- 課後測驗會鞏固所學
- 作業提供實踐機會
- Sketchnotes 提供視覺化摘要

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
- 本機課程設定檔請使用 Python 3.12 或 3.13；Azure ML 使用獨立的相依項目設定檔
- 確保已啟用虛擬環境

**Docsify 無法載入:**

- 確認你是在存放庫根目錄中提供服務
- 檢查 `index.html` 是否存在
- 確保網絡連線正常 (連接埠 3000)

### 效能考量

- 在筆記本中載入大型資料集可能需要時間
- 複雜圖表的視覺化呈現可能較慢
- Vue.js 開發伺服器支援熱重載，方便快速反覆修改
- 正式版本組建經過最佳化及縮小處理

### 安全注意事項

- 不應提交任何敏感資料或認證資料
- 優先採用文件所述的 Azure 無金鑰驗證方式。不要將
  帳戶身分、認證資料、私人套件來源或連線
  字串放入範例、螢幕截圖、筆記本輸出或公開報告中。
- Azure 相關課程可能需要 Azure 帳戶認證資料
- 保持相依項目更新，以安裝安全修補程式

## 參與翻譯工作

- 遵循維護人員的翻譯流程；請勿在僅更新英文內容時啟用或更改
  翻譯自動化
- 歡迎手動修正，以提升翻譯準確度
- 遵循現有的翻譯資料夾結構
- 更新測驗連結，加入語言參數： `?loc=fr`
- 測試翻譯後的課程，確保正確顯示

## 相關資源

- 主要課程： https://aka.ms/datascience-beginners
- Microsoft Learn： https://learn.microsoft.com/training/
- 學生中心： https://learn.microsoft.com/training/student-hub/
- 專屬 Discord 頻道： https://aka.ms/foundry/discord
- 其他 Microsoft 課程：ML for Beginners、AI for Beginners、Web Dev for Beginners

## 專案維護

- 定期更新，確保內容與時並進
- 歡迎社群作出貢獻
- 在 GitHub 上追蹤問題
- 由課程維護人員審核 PR
- 每月檢視及更新內容

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->