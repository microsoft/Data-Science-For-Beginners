# AGENTS.md

## 專案概覽

Data Science for Beginners 是由 Microsoft Azure Cloud Advocates 編製的全面課程，為期 10 週，共 20 節課。此存放庫是學習資源，透過以專案為本的課程教授資料科學基礎概念，內容包括 Jupyter 筆記本、互動測驗及實踐作業。

使用 [study_guide.md](study_guide.md) 作為學習者旅程指南，
[INSTALLATION.md](INSTALLATION.md) 了解支援的環境，
[VALIDATION.md](VALIDATION.md) 了解驗收檢查，以及
[CHANGELOG.md](CHANGELOG.md) 了解英文版更新記錄。

**主要技術:**

- **Jupyter 筆記本**: 以 Python 3 為主要學習媒介
- **Python 程式庫**: pandas、numpy、matplotlib，用於資料分析及視覺化
- **Vue.js 3 和 Vite**: 測驗應用程式 (quiz-app 資料夾)
- **Docsify**: 本機文件託管；CDN 資產仍需要網絡連線
- **Node.js/npm**: JavaScript 元件的套件管理
- **Markdown**: 所有課程內容及文件
- **R 和 SQL**: 獨立的 R 範例及本機關聯式資料練習
- **Azure Machine Learning SDK v2**: 傳統表格式機器學習；需要獨立的 Python 環境及即時服務驗證

**架構:**

- 包含大量翻譯的多語言教學存放庫
- 分成課程模組 (從 1-Introduction 到 6-Data-Science-In-Wild)
- 每節課均包括 README、筆記本、作業及測驗
- 獨立的 Vue.js 測驗應用程式，用於課前/及課後評估
- 完成文件所述設定後，可使用 GitHub Codespaces；存放庫沒有已簽入的 Dev Container 設定

## 範圍及安全注意事項

處理英文課程內容時，請修改撰寫用的原始檔，而非已產生的
翻譯。 `scripts/english-manifest.json` 定義原始檔清單。
其中包括 `quiz-app/src/assets/translations/en` 作為明確例外，不受
翻譯目錄排除規則限制。

- 保留所有其他翻譯樹、已本地化的筆記本，以及根目錄文件中的已產生
  CO-OP TRANSLATOR 區塊。
- 保留 20 節課的次序、測驗識別碼及刻意保留的學習者 TODO。
  不要為了令測試通過而把練習改成已完成的解答。
- 在第 18 至 19 節課中保留傳統 Azure Machine Learning。相關的 Foundry 或
  生成式 AI 課程屬於可選延伸內容，不可取代原有平台。
- 不要將憑證、帳戶專屬設定、測試產生的資料集、
  模型下載內容及已執行的筆記本輸出加入提交。
- 只使用明確獲授權的 Azure 資源。進行即時測試前，先選定帳戶、
  訂用帳戶、區域及資源擁有權；切勿為了令測試通過而
  削弱驗證、原則或共用資源設定。

## 設定指令

### 存放庫設定

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Python 環境設定

本機教學設定檔支援 Python 3.12 和 3.13。CI 亦會檢查
精確的 CPython 3.13.5 基準；這是較舊的重現目標，並非
建議避免安裝較新的安全修補程式。請勿混用本機及 Azure
ML 依賴項設定檔。

在 PowerShell 中，無須更改啟用原則即可使用環境：

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

使用其他 Shell 時，請按照 `INSTALLATION.md`.
中的啟用指示操作。以下指令假設已啟用指定環境；否則請使用其
完整直譯器路徑。將 `requirements.in` 視為直接依賴項
規格，並將 `requirements.txt` 視為已解析的設定檔。請測試依賴項
變更，而不要以沒有版本上限的 `latest` 安裝取代已鎖定的版本。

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
開發網址一般為 `http://localhost:5173`；如連接埠已被佔用，請使用
伺服器列印的網址。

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

第 13 節課刻意使用 Vue 的相容性建置版本，以支援現有圖表
元件。請確保 `vue` 和 `@vue/compat` 版本相符，並在依賴項或元件變更後執行圖表行為
測試。

## 開發工作流程

### 使用 Jupyter 筆記本

1. 在存放庫根目錄啟動 Jupyter： `jupyter notebook`
2. 前往所需的課程資料夾
3. 開啟 `.ipynb` 檔案以完成練習
4. 按照筆記本所指定的工作目錄及支援資料路徑操作
5. 大部分筆記本會使用 pandas、numpy 和 matplotlib，請確保已安裝這些套件

### 課程結構

每節課通常包含：

- `README.md` - 主要課程內容，包括理論及範例
- `notebook.ipynb` - Jupyter 筆記本實作練習
- `assignment.ipynb` 或 `assignment.md` - 練習作業
- `solution/` 資料夾 — 解答筆記本及程式碼
- `images/` 資料夾 — 輔助視覺素材

### 測驗應用程式開發

- 使用 Vue.js 3 建構應用程式，開發期間由 Vite 提供熱重載
- 測驗儲存在 `quiz-app/src/assets/translations/`
- 每種語言都有自己的翻譯資料夾 (en、fr、es 等)
- 測驗編號由 0 開始，直到 39 (共 40 個測驗)

### 新增翻譯

- 翻譯放在存放庫根目錄的 `translations/` 資料夾內
- 每種語言的課程結構均完整對應英文版
- 已簽入的 Co-op Translator 設定位於
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`，並非目前啟用的工作流程。
  重新產生內容前，請先確認維護者的翻譯流程。
- 翻譯變更屬於獨立工作：請閱讀該語言的 `AGENTS.md`
  並保留已產生的結構。英文版專用更新
  不應包含這些變更。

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

- 在存放庫根目錄執行 `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` ；輸出目錄必須位於存放庫外
- 確保英文資產清單保持 `scripts/python-assets.json` 最新
- 保留刻意設定的學習者 TODO 及明確界定的教學例外
- 確認資料檔案可存取，且輸出已正確產生
- 檢查視覺化內容能否正常顯示
- 執行 `python -m unittest discover -s scripts -p "test_*.py"` 以測試入門範例及執行器防護機制
- 分開驗證 R、試算表、瀏覽器及 Azure 即時路徑；請參閱 `VALIDATION.md`
- 本機筆記本執行器會將不同設定檔所需的資產標記為受阻，而不會
  執行付費服務。一般本機範圍測試成功，並不代表整個課程測試通過。只有在
  所有必要設定檔均 `--require-all` 可用時才使用
  。

### 試算表及資料庫測試

在存放庫根目錄執行本機資料庫及試算表輔助工具的回歸測試：
：

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

第二個指令需要 LibreOffice Calc 及 Poppler。它會重新計算
暫存活頁簿副本並轉換圖表；缺少引擎時會標記為受阻，
而非通過。英文工作流程會在單一 Linux 設定檔中執行此檢查，並
保留相關證據。Excel 使用者介面操作是另一項獨立檢查。

Cosmos 驗證為選擇性項目，並與本機 Python 設定檔分開。其
輔助工具不會佈建 Azure 帳戶。請先確認所選身分及
專用測試目標，使用最低限度的範圍存取權，並明確指定
清理責任人。請勿在一般提取要求工作中執行付費雲端測試或入口網站登入流程。
。

離線 SDK 工作會安裝並檢查 ML 及 Cosmos 兩種設定檔，然後
在無須驗證的情況下執行其合約及隔離測試。即時 ML 服務
會在經審核且具版本管理的遠端環境中，使用課程的評分配接器；
本機 SDK 設定檔並非該服務執行環境。清理前請記錄實際有效及
格式錯誤的 HTTP 回應，而不只是用戶端例外。

### 文件測試

在存放庫根目錄執行：

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

這些檢查會使用英文清單、保留已產生的翻譯區塊，
並檢查本機目標及錨點。Markdown 檢查亦會涵蓋根目錄
`AGENTS.md`。這些檢查不能證明所有外部 URL 或託管服務
均可用。進行重大版面或內容變更後，請檢視面向學習者的文件
呈現效果。

請使用 `npm run test:browser` 檢查實際網站/測驗流程，而不只是空白的
瀏覽器頁面。第 13 節課另有圖表瀏覽器測試。在適當情況下，
請使用 `PUPPETEER_EXECUTABLE_PATH` 或
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` 選取已安裝且受支援的瀏覽器。
請保持沙箱啟用，只停止由測試建立的程序。

### 提取要求自動化

`.github/workflows/english-curriculum-validation.yml` 是主要的
跨執行環境驗收工作流程。 `.github/workflows/curriculum-build-validation.yml`
和 `.github/workflows/codeql.yml` 則提供補充性的建置及/安全檢查。
在可行情況下擴充現有工作，而非重複執行耗費資源的檢查。

- 確保一般提取要求檢查可重現、無特權，並且不使用
  Azure 憑證或付費資源佈建。
- 按照存放庫現有做法，鎖定第三方動作的版本。
  不要使用具特權的 `pull_request_target`
  權杖執行提取要求程式碼。
- 上載有用的失敗診斷資料，但不可包含憑證或私人設定
  細節。略過或受阻的執行環境不代表測試通過。
- 修正行為時，請新增直接相關的回歸測試。報告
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

- Python 程式碼請遵循 PEP 8 風格指引
- 使用清晰的變數名稱，說明正在分析的資料
- 在程式碼儲存格前加入 Markdown 儲存格作解釋
- 讓每個程式碼儲存格專注於單一概念或操作
- 使用 pandas 處理資料，使用 matplotlib 進行視覺化
- 常見的匯入模式：
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- 遵循現有 Vue.js 3 元件模式及最佳做法
- ESLint 設定位於 `quiz-app/eslint.config.js`
- 使用 Vue 單檔元件 (.vue 檔案)
- 維持以元件為本的架構
- 提交變更前執行 `npm run lint` 。

### Markdown 文件

- 使用清晰的標題層級 (# ## ### 等。)
- 加入標明語言的程式碼區塊
- 為圖片加入替代文字
- 連結至相關課程及資源
- 合理控制行長，方便閱讀
- 定義新的技術術語，解釋範例的重要性，並連結
  至前一個概念。與其承諾準確度或結果必定有保證，不如採用清晰、鼓勵性的
  語言。
- 在新學習指南中，先介紹章節內容，再列出清單或程式碼。逐步擴展程式碼
  範例：先從簡單的基礎開始，再加入一個新概念，最後示範可重用的
  操作；並解釋輸出及常見錯誤。
- 保留實用的標題錨點。清楚標示偽程式碼及歷史資料，
  並確保表格各列與欄位定義對齊。
- 如有變更影響學習者 `study_guide.md` 路徑或 `CHANGELOG.md` 支援的學習體驗，請更新
  。

### 檔案組織

- 課程內容放在以數字編號的資料夾中 (例如 01-defining-data-science 等)
- 解答放在專用的 `solution/` 子資料夾
- 翻譯會在 `translations/` 資料夾中對應英文版結構
- 資料檔案放在 `data/` 或課程專用資料夾中

## 建置及部署

### 測驗應用程式部署

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### 部署至 Azure Static Web Apps

quiz-app 可部署至 Azure Static Web Apps：

1. 建立 Azure Static Web App 資源
2. 連接至 GitHub 存放庫
3. 設定建置設定：
   - 應用程式位置： `quiz-app`
   - 輸出位置： `dist`
4. 另外設定託管工作流程，並驗證已部署的深層連結

驗證工作流程本身不會設定正式環境託管。
請使用 `public/staticwebapp.config.json`；已棄用的 `routes.json` 並非
受支援的設定。現有已追蹤的 `quiz-app/dist` 是刻意保留的
產生輸出規則例外：請根據最終原始檔變更重新建置，
切勿從其他分支複製帶雜湊的套件。

### 文件網站

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- 此存放庫不包含開發容器設定
- 請遵循 `INSTALLATION.md` 在可用的 Codespaces 環境中操作
- 透過 GitHub 使用者介面在 Codespace 中開啟存放庫
- 明確安裝已鎖定版本的 Python 及 JavaScript 依賴項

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

- 確保所有程式碼均可順利執行
- 確認參考筆記本及指定的練習設定儲存格可執行；
  保留刻意設計的練習及明確界定的教學例外
- 確認 Vue.js 應用程式可成功建置
- 檢查文件連結是否有效
- 如有修改，請測試測驗應用程式
- 確認無關的/已產生翻譯維持不變
- 分別檢查相關的 R、資料庫、試算表、瀏覽器及雲端測試關卡；
  記錄無法進行的檢查，不要聲稱本機測試通過
  便代表整個課程均可正常運作

### 貢獻指引

- 遵循現有程式碼風格及模式
- 為複雜邏輯加入說明性註解
- 更新相關文件
- 如適用，請在不同課程模組中測試變更
- 檢閱 CONTRIBUTING.md 檔案

## 其他備註

### 常用程式庫

- **pandas**: 資料處理及分析
- **numpy**: 數值運算
- **matplotlib**: 資料視覺化與繪圖
- **seaborn**: 統計資料視覺化 (部分課程)
- **scikit-learn**: 機器學習 (進階課程)

### 使用資料檔案

- 位於以下位置的資料檔案 `data/` 資料夾或課程專用目錄
- 大部分筆記本都預期資料檔案位於相對路徑
- CSV 檔案是主要資料格式
- 部分課程會使用 JSON 作為非關聯式資料範例

### 多語言支援

- 提供 40 多種語言翻譯，並附有存放庫中的 Co-op Translator 指引
- Co-op Translator YAML 是範本/參考資料位於
  `.github/PULL_REQUEST_TEMPLATE/`；它不會在該目錄中執行
- 翻譯存放於 `translations/` 以語言代碼命名的資料夾
- 測驗翻譯存放於 `quiz-app/src/assets/translations/`

### 開發環境選項

1. <strong>本機開發</strong>: 在本機安裝 Python、Jupyter、Node.js
2. **GitHub Codespaces**: 在瀏覽器中開發，並採用明確列出的課程設定
3. <strong>自訂容器</strong>: 由貢獻者管理的環境；未有提供 Dev Container 設定
4. <strong>其他筆記本託管平台</strong>: 可選用的環境，須自行檢查相依套件及執行設定

### 課程內容指引

- 每節課均可獨立學習，但會逐步建基於先前的概念
- 課前測驗用於測試已有知識
- 課後測驗用於鞏固所學內容
- 作業提供實踐練習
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
- 本機課程設定檔請使用 Python 3.12 或 3.13；Azure ML 使用獨立的相依套件設定檔
- 確保已啟用虛擬環境

**Docsify 無法載入:**

- 確認你是在存放庫根目錄中提供服務
- 檢查 `index.html` 是否存在
- 確保網絡連線正常 (連接埠 3000)

### 效能注意事項

- 筆記本載入大型資料集可能需要一段時間
- 複雜圖表的視覺化呈現可能較慢
- Vue.js 開發伺服器支援熱重載，方便快速反覆修改
- 正式版本建置經過最佳化及壓縮

### 安全注意事項

- 不得提交敏感資料或認證資料
- 請優先採用文件所述的 Azure 無金鑰驗證方式。請勿放入
  帳戶身分資料、認證資料、私有套件來源或連線
  字串到範例、螢幕截圖、筆記本輸出或公開報告中。
- Azure 相關課程可能需要 Azure 帳戶認證資料
- 保持相依套件更新，以取得安全性修補程式

## 參與翻譯工作

- 遵循維護者的翻譯流程；請勿在僅更新英文內容時
  啟用或更改翻譯自動化設定
- 歡迎提交修正以提升翻譯準確度
- 遵循現有的翻譯資料夾結構
- 更新測驗連結，加入語言參數： `?loc=fr`
- 測試翻譯後的課程，確保顯示正常

## 相關資源

- 主要課程： https://aka.ms/datascience-beginners
- Microsoft Learn： https://learn.microsoft.com/training/
- 學生中心： https://learn.microsoft.com/training/student-hub/
- 專屬 Discord 頻道： https://aka.ms/foundry/discord
- 其他 Microsoft 課程：ML for Beginners、AI for Beginners、Web Dev for Beginners

## 專案維護

- 定期更新以確保內容符合最新情況
- 歡迎社群作出貢獻
- 在 GitHub 上追蹤問題
- 課程維護者會審核 PR
- 每月檢視及更新內容

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->