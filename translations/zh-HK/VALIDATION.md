# 驗證英文課程

課程包含可執行的參考範例、有意保留未完成部分的學生
練習，以及需要瀏覽器、試算表、R 或 Azure 帳戶的活動。
這些內容需要不同的檢查。成功匯入 Python 模組或建置 JavaScript，並
不能證明每一課都能正常運作。

請先按照 [INSTALLATION.md](INSTALLATION.md) 的指示操作。請使用隔離的 Python 環境
以及已檢入的依賴項設定檔。本機設定檔與
[Azure Machine Learning SDK 設定檔](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
雲端課程仍然是 Azure ML Studio 和 SDK v2 中的傳統表格式機器學習，
並非遷移至其他 AI 平台。

## 僅限英文範圍

`scripts/english-manifest.json` 用來識別英文課程及其交付
來源。 `scripts/python-assets.json` 會按用途及執行
要求為筆記本分類。請將編寫的英文測驗目錄納入
`quiz-app/src/assets/translations/en`；排除所有非英文目錄、
根目錄/巢狀翻譯樹，以及 `translated_images`.
已產生的 `artifacts` 目錄，避免本機驗證輸出被
計入課程來源。

不要為了讓執行通過而填寫學生 TODO。不要把準備作業中有意設計為錯誤的
HTML 表單當作參考解答來修正。不要修改根目錄檔案中已產生的翻譯區段。
新增英文資源時，請更新其清單和驗收檢查。
新增英文資源時，請更新其清單和驗收檢查。

## 本機 Python 範例

在儲存庫根目錄執行：

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

範例測試會從儲存庫根目錄、其所在目錄
及另一個不相關目錄啟動指令碼；測試會檢查有意義的結果和六個實際的 PNG
檔案。測試亦涵蓋重新導向的 Windows 輸出，以及鳥類工作流程的
互動/和非互動模式。產生的檔案會留在暫存目錄中。

固定版本的設定檔是在 Windows 上解析，/使用 Python 3.13；僅限 Windows 的依賴項
會相應標示。CI 會在全新 Linux 和 Windows 環境中安裝此設定檔，
以符合指定的 CPython 3.13.5 教學基準，以及目前的 3.12/和 3.13 維護
版本。較舊的基準並非安全更新建議；詳情請參閱
[INSTALLATION.md](INSTALLATION.md)。請記錄每項工作的實際直譯器版本和
結果，不要根據其他本機執行結果推斷相容性。
`requirements.in` 記錄直接依賴項的版本範圍；維護者應謹慎解析並測試
變更，而不是為了解決單一套件問題而取消整個環境的版本固定。
此教學設定檔固定使用 pandas 2.3。另設一個獨立的 Linux/CPython 3.13.5
相容性工作，只會將 pandas 升級至目前的 3.x 版本，並執行相同檢查，
而不會更改教學用鎖定檔。請另外報告該工作實際使用的
pandas 版本及結果。

## 全新核心的筆記本

首先驗證結構，並報告每項資產的用途：

```console
python scripts/validate_notebooks.py
```

執行已審核的本機 Python 參考筆記本：

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

使用 `--only <path-fragment>` 進行針對性重跑。執行器會使用此直譯器的
核心，而非任意由使用者安裝的 Jupyter 核心。它會將支援資產複製到暫存
目錄，從每個筆記本指定的位置執行，限制儲存格執行時間，並將已執行的筆記本及
寫入結帳目錄以外的位置。執行器不會將執行輸出寫入課程來源檔案。 `notebook-results.json`
寫入結帳目錄以外的位置。執行器不會將執行輸出寫入課程來源檔案。

意外錯誤會令執行失敗。資料準備課程中有意安排的教學例外，會按儲存格和
例外類型識別；這不代表可以容許所有錯誤。
安裝用/Shell 儲存格會在本機執行
路徑中被拒絕。執行分析前請先安裝依賴項。

請準確報告 <strong>通過</strong>, <strong>失敗</strong>, <strong>受阻</strong>, <strong>有意安排的練習</strong>, 或
<strong>結構檢查通過</strong> 。結構檢查通過並非執行證據。
在完成各自的獨立檢查前，雲端和 R 筆記本項目在 Python 執行器中仍會
維持受阻狀態。 `--require-all` 若參考項目仍處於受阻狀態，會回傳失敗；一般本機指令只會測試其
聲明的本機範圍。
若參考項目仍處於受阻狀態，會回傳失敗；一般本機指令只會測試其

## 圖表、R、資料庫及作業

執行繪圖筆記本後，除了檢查結束狀態，也要檢查圖表：
單位、標籤、彙總、圖例、稀疏群組警告和結論都必須
符合資料。單憑圖片非空，無法證明圖表正確。

請按照 [英文 R 指南](3-Data-Visualization/R/README.md) 在真實的 R
環境中操作。Python 結果和歷史圖片不能驗證 R 程式碼。請執行
無需安裝的範例，並使用 `Rscript --vanilla`，然後檢查產生的圖表。

請使用全新的本機測試資料及提供的機場資料庫驗證 SQL 範例，
包括預期的聯結筆數。試算表練習需要使用真正的試算表應用程式或相容的
計算引擎；ZIP 完整性不能證明公式或圖表正確。不要只為了
檢查公式課程而啟用活頁簿巨集。開放式分析應按照各項作業的評分準則
評核，而不是要求學習者得出完全相同的結論。
開放式分析應按照各項作業的評分準則評核，而不是要求學習者得出完全相同的結論。

### 試算表重新計算及轉換

可重複執行的試算表檢查需要安裝 LibreOffice Calc 和
Poppler 工具 (`pdftotext` 以及 `pdftoppm`)。檢查會使用課程第 6 課的財務活頁簿及第 16 課的溝通活頁簿副本，並在完成後丟棄：
。檢查會使用課程第 6 課的財務活頁簿及第 16 課的溝通活頁簿副本，並在完成後丟棄：

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

執行器會移除公式答案的快取，要求 Calc 重新計算，並檢查毛利和平均值計算。
它會在不同副本中更改輸入值，以驗證公式和圖表系列會隨之更新。
它亦會將溝通圖表轉換成 PDF 和 PNG，並檢查預期的圖表標籤。
報告和暫存活頁簿會放在
之下；原始活頁簿
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`；原始活頁簿
的雜湊值必須保持不變。

缺少引擎時會回傳結束代碼 2，並標示為 <strong>受阻</strong>, 而非通過。無頭模式下的
Calc 通過檢查，只能證明計算和轉換相容，不能證明 Microsoft
Excel 介面中的行為。請另行記錄在 Excel 中輸入公式、
更改圖表資料，以及查看結果數值和標籤的操作流程。

### Cosmos DB for NoSQL

選用的 Cosmos 設定檔與本機 Python 環境分開：

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

這些單元測試會檢查測試資料、端點限制、清理責任和錯誤處理，
不會連線至服務。它們無法證明
模擬器或 Azure 帳戶可正常運作。

若要使用現有的本機模擬器，請私下設定 `COSMOS_KEY` ，並在需要時透過
信任其憑證。請勿停用 TLS `COSMOS_CA_BUNDLE` 驗證。預設端點為
。預設端點為 `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

進行 Azure 線上測試，還需要明確授權的專用帳戶、
`dsbeg-validate-*` 一個 `dsbeg-validation-*` 資料庫，以及 `Persons` 和
`Tweets` 分割索引鍵為 `/id`的容器。請透過管理 API 建立這些資源，
使用範圍最小的資料平面權限，並私下將 `COSMOS_ENDPOINT`
設定為該帳戶的 HTTPS 端點。請將以下佔位值
替換為已驗證的測試訂用帳戶和資料庫：

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

執行器會檢查六個人物、四個未滿 40 歲的人物、十則推文，以及六個
大小寫敏感的 Microsoft 配對結果。它會要求重複項目回傳 HTTP 409，
格式錯誤的查詢回傳 HTTP 400，並驗證測試資料檔案
沒有變更。報告不會包含憑證或提供者的原始錯誤文字。

雲端輔助程式不會建立或刪除已準備好的帳戶/資料庫：
獲授權的資源群組擁有人必須移除這些測試資源，並驗證
清理工作，即使測試失敗亦然。本機模擬器路徑只會移除其自身的
暫存資料庫。缺少依賴項或未啟用選用旗標會標示為 <strong>受阻</strong>, 而非
通過。NoSQL SDK 的線上測試證據不等同模擬器介面的證據。

## 英文測驗、網站及 PDF

請分別根據根目錄和測驗目錄的鎖定檔安裝依賴項：

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

使用根目錄中列出的英文驗證指令 `package.json` 以檢查
目錄、有效本機連結及瀏覽器。請在第 13 課的初始範例/和圖表
解決方案目錄中執行 lint 建置及行為/檢查。練習完成前，初始範例沒有邊是有意安排的；參考解答把
邊指派給錯誤角色則不是。
邊指派給錯誤角色則不是。

修改 Markdown 後，請執行：

```console
npm run test:markdown
npm run validate:markdown
```

品質檢查會使用英文清單，亦會包含根目錄中的
`AGENTS.md`。它會檢查標題結構、有標籤且已閉合的程式碼圍欄、
表格欄數、維持區塊易讀所需的間距、空連結及本機
目標/和錨點。系統會排除已產生的翻譯區塊，但不會改動
報告中的來源行號。仍需人工審閱說明內容的含義、圖表描述是否易於理解，或科學
主張是否合理；檢查工具無法證明事實準確性。
主張是否合理；檢查工具無法證明事實準確性。

入門 Python 測試套件亦會獨立執行三個已審核範例，
並 `study_guide.md` 檢查其計算結果及空輸入時的
行為。它不會執行從 Markdown 複製的任意 Shell 指令。

瀏覽器驗收會涵蓋第一和最後一個英文測驗、無效 ID、
評分/完成狀態、直接重新載入，以及文件記載的部署基底路徑。網站
檢查包括導覽及具代表性的本機圖片。保留非英文內容的
行為，不要修改其已產生的內容。

PDF 驗收必須檢查全部 20 章、具代表性的文字和
圖片，以及連結目的地，而不只是檔案 `%PDF-` 簽章。發佈的 PDF 中的連結
不得暴露開發者本機結帳目錄的路徑。已產生的 PDF 和隔離的
測試建置並非來源變更；不要將它們提交。現有已追蹤的
`quiz-app/dist` 檔案是有意保留的例外：請從最終來源重新產生，
使用 `npm --prefix quiz-app run build`，切勿從其他分支複製已打包的檔案。

## Azure Machine Learning 線上檢查

請執行 [第 19 課的離線測試](5-Data-Science-In-Cloud/19-Azure/README.md)
後再申請雲端工作。測試會在沒有網絡存取的情況下建立真正的 SDK 實體，並驗證來源結構、確定性分割及評分承載資料。
後再申請雲端工作。測試會在沒有網絡存取的情況下建立真正的 SDK 實體，並驗證來源結構、確定性分割及評分承載資料。
它們 <strong>不能</strong> 證明 Azure 權限、訓練、模型註冊或推論可正常運作。

進行線上驗收時，請明確選擇訂用帳戶、工作區、/資源
群組和區域，然後確認權限、配額、SKU 可用性及預算。
使用唯一且已加上標籤的測試執行；訓練節點數下限為零、上限為一；限制
AutoML 試驗次數和執行時間；如有需要，使用短期有效並經驗證的 HTTPS 推論。
切勿重用他人的端點，或放寬機構政策以令測試通過。
切勿重用他人的端點，或放寬機構政策以令測試通過。

記錄來源和衍生檔案的雜湊值、資料/模型/環境版本、父項/子項
工作 ID、有限的評估指標、評分回應格式，以及預期的格式錯誤
輸入行為。預測不保證是標籤或臨床建議。請將目前的 Studio 流程
與 SDK 編排分開測試。

課程的評分介面卡會在經審核且具版本控制的遠端環境中執行，
而非本機 SDK 環境。請使用實際部署的介面卡，驗證有效預測及格式錯誤的
請求。預期拒絕狀態為 HTTP 400，或帶有指出 400/422,
422 的模型錯誤標頭的 HTTP 424。驗證/失敗、SDK 剖析例外，或拆除後出現 HTTP 404，均不能證明
輸入合約正常運作。請在清理前擷取回應，並記錄
準確的評分來源雜湊值，以免日後的本機修正被誤當成線上測試通過。
準確的評分來源雜湊值，以免日後的本機修正被誤當成線上測試通過。

取消未完成的工作，只移除已獲授權的測試資源，
並驗證清理工作。即使運算停止後，儲存空間、映像和日誌仍可能繼續收費。
只有在整個資源群組專為本次執行而設，且已批准刪除時，才可刪除整個群組。
支出目標並非 Azure 強制執行的
帳單上限。

## Pull request 自動化

英文課程工作流程會在英文課程、支援資料、範例、交付程式碼及其自身檢查
有變更時執行。翻譯專用路徑會排除，但會明確納入編寫的英文測驗目錄。
翻譯專用路徑會排除，但會明確納入編寫的英文測驗目錄。

工作流程會檢查 Markdown 和本機連結、測驗、瀏覽器行為、圖表
互動、PDF 交付、Python 範例和全新核心的筆記本。另設獨立工作
測試 R 和離線 Azure SDK 合約。SDK 工作會安裝並
檢查獨立的 ML 和 Cosmos 設定檔，並在無需驗證的情況下執行 Cosmos 測試資料及
隔離測試。一項鎖定的 Linux/Python 3.13
工作會安裝真正的試算表引擎，並保留重新計算和
轉換證據，包括失敗執行的報告。

工作流程合約測試及以校驗和固定版本的 actionlint 會檢查自動化
本身。Actions 使用不可變的修訂版本，checkout 不會持久保存憑證，
而 PR 權限僅限讀取。一般 PR 執行不會取得 Azure
憑證，亦不會建立需要付費的雲端資源。線上 Azure 測試及經驗證的
入口網站操作流程仍是須另行授權的驗收檢查。

## 完成證據

記錄直譯器、/Node、/R、/瀏覽器、/SDK 版本、準確指令、結果、有意義的
斷言，以及尚未解決的阻礙，並記錄在 pull request 或驗證報告中。
不要提交憑證、私人套件 URL、訂用帳戶專用設定、
執行筆記本產生的雜訊，或已產生的資料集/和模型。

全部 20 課都必須有經審核的練習結果及明確的驗證狀態。
無法執行的 R、試算表、Studio 或雲端即時檢查，仍須明確列為
課程整體「完全正常運作」聲稱的阻礙，即使本機 CI 已通過亦然。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->