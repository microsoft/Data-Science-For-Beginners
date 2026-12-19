# 驗證英文課程

課程包括可執行的參考範例、刻意未完成的學生
練習，以及需要瀏覽器、試算表、R 或 Azure 帳戶的活動。
這些內容需要不同的檢查。成功匯入 Python 套件或建置 JavaScript，並
不能證明每一課都能正常運作。

先按照 [INSTALLATION.md](INSTALLATION.md) 的指示操作。請使用獨立的 Python 環境
及已納入版本控制的相依套件設定檔。本機設定檔與
[Azure Machine Learning SDK 設定檔](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
雲端課程仍然是在 Azure ML Studio 和 SDK v2 中進行傳統表格機器學習，
而非遷移至其他 AI 平台。

## 僅限英文的範圍

`scripts/english-manifest.json` 用來識別英文課程及其交付
來源。 `scripts/python-assets.json` 按用途及執行
需求對筆記本分類。請將編寫的英文測驗目錄納入
`quiz-app/src/assets/translations/en`；排除所有非英文目錄、
根目錄/巢狀翻譯目錄，以及 `translated_images`.
產生的 `artifacts` 目錄，以免將本機驗證輸出
計入課程來源。

切勿只為了取得通過的執行結果而填寫學生的 TODO。切勿把準備作業中
刻意設計有缺陷的 HTML 表單，當作參考解答來修正。切勿修改根目錄檔案中
已產生的翻譯部分。
新增英文資產時，請更新其清單及驗收檢查。

## 本機 Python 範例

在儲存庫根目錄執行：

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

範例測試會從儲存庫根目錄、測試所在目錄
及無關目錄啟動指令碼；測試有意義的結果及六個實際的 PNG
檔案。測試亦涵蓋重新導向的 Windows 輸出，以及 bird 工作流程的
互動式/和非互動模式。產生的檔案會保留在臨時目錄中。

已在 Windows 上解析固定版本的設定檔，/Python 3.13；僅限 Windows 的相依套件
會依相應條件標示。CI 會在全新的 Linux 和 Windows 環境中安裝該設定檔，
以準確符合教學基準 CPython 3.13.5，以及現行 3.12/和 3.13 維護
版本。較舊的基準版本並非安全更新建議；詳情請參閱
[INSTALLATION.md](INSTALLATION.md)。請記錄每項工作實際使用的直譯器版本及
結果，而不要根據不同的本機執行結果推斷相容性。
`requirements.in` 列明直接相依套件的版本範圍；維護者應審慎解析
及測試變更，而非為了解決單一套件問題而取消整個環境的版本固定。
此教學設定檔固定使用 pandas 2.3。另有一項 Linux/CPython 3.13.5
相容性工作只會將 pandas 升級至目前的 3.x 版本，並在不更改教學鎖定檔的情況下執行
相同檢查。請另外報告該工作的實際 pandas 版本及
結果。

## 全新核心的筆記本

首先驗證結構，並報告每項資產的用途：

```console
python scripts/validate_notebooks.py
```

執行經審核的本機 Python 參考筆記本：

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

使用 `--only <path-fragment>` 進行針對性重新執行。執行器使用此直譯器的
核心，而非任意由使用者安裝的 Jupyter 核心。它會將支援資產複製到臨時目錄，從
各筆記本指定的位置執行，限制儲存格執行時間，並將已執行的筆記本及
寫到檢出目錄之外。它絕不會將執行輸出寫入課程來源。 `notebook-results.json`
之外。它絕不會將執行輸出寫入課程來源。

意外錯誤會令執行失敗。資料準備課程中刻意安排的教學例外會按儲存格及例外類型識別；這並不代表
可以放任所有錯誤。
安裝用的/shell 儲存格會在本機執行
流程中被拒絕。執行分析前請先安裝相依套件。

請準確報告 <strong>通過</strong>, <strong>失敗</strong>, <strong>受阻</strong>, <strong>刻意安排的練習</strong>, 或
<strong>結構檢查通過</strong> 。結構檢查通過並不代表有執行證據。
在完成各自的檢查關卡之前，雲端及 R 筆記本項目在 Python 執行器中仍會
。 `--require-all` 若有參考項目仍處於受阻狀態，便會傳回失敗結果；一般本機指令刻意只測試其
指定的本機範圍。
指定的本機範圍。

## 圖表、R、資料庫及作業

執行繪圖筆記本後，除了退出狀態，也要檢查圖表：
單位、標籤、彙總方式、圖例、稀疏群組警告及結論都必須與資料相符。
僅有非空的圖像並不足以證明圖表正確。

請按照 [英文 R 指引](3-Data-Visualization/R/README.md) 在真正的 R
環境中操作。Python 結果及過往圖像不能驗證 R 程式碼。請執行
無須安裝套件的範例，使用 `Rscript --vanilla`，然後檢查產生的圖表。

請使用全新的本機測試資料及提供的機場資料庫驗證 SQL 範例，
包括預期的聯結筆數。試算表練習需要真正的試算表應用程式或相容的計算引擎；ZIP 完整性
不能證明公式或圖表正確。切勿只為檢查公式課程而啟用活頁簿巨集。
請按照各項作業的評分準則評估開放式
分析，而非要求學習者得出完全相同的結論。
分析，而非要求學習者得出完全相同的結論。

### 試算表重新計算及轉換

可重複執行的試算表檢查要求已安裝 LibreOffice Calc 及
Poppler 工具 (`pdftotext` 和 `pdftoppm`)。檢查會使用課程第 6 課財務活頁簿及第 16 課通訊活頁簿的
可丟棄副本：

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

執行器會移除公式的快取答案，要求 Calc 重新計算，並檢查
毛利及平均值計算。它會在不同副本中更改輸入值，以驗證公式及圖表數列會否更新。它亦會將
通訊圖表轉換成 PDF 和 PNG，並檢查預期的圖表標籤。
通訊圖表轉換成 PDF 和 PNG，並檢查預期的圖表標籤。
報告及可丟棄活頁簿會放在
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`；來源活頁簿
的雜湊值必須保持不變。

若缺少引擎，會傳回退出代碼 2，並標示為 <strong>受阻</strong>, 而非通過。無介面的
Calc 通過表示計算及轉換功能相容，並不代表 Microsoft
Excel 使用者介面的行為相同。請另行記錄在 Excel 中輸入公式、
更改圖表資料，以及查看所得數值和標籤的操作流程。

### Cosmos DB for NoSQL

可選用的 Cosmos 設定檔與本機 Python 環境分開：

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

這些單元測試會檢查測試資料、端點限制、清理責任及
錯誤處理，不會連接服務。這些測試不能證明
模擬器或 Azure 帳戶能正常運作。

如要使用現有的本機模擬器，請私下設定 `COSMOS_KEY` ，並在有需要時透過
信任其憑證 `COSMOS_CA_BUNDLE` 。切勿停用 TLS
驗證。預設端點為 `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

此外，Azure 線上測試需要明確授權的專用
`dsbeg-validate-*` 帳戶、一個 `dsbeg-validation-*` 資料庫，以及 `Persons` 和
`Tweets` 個以分區鍵 `/id`建立的容器。請透過管理 API 建立這些資源，
使用範圍最小的資料平面權限，並私下將 `COSMOS_ENDPOINT`
設為該帳戶的 HTTPS 端點。請將以下佔位內容
替換為已核實的測試訂用帳戶及資料庫：

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

執行器會檢查六個人、四個未滿 40 歲的人、十則推文及六個
區分大小寫的 Microsoft 比對結果。它要求重複項目傳回 HTTP 409，
格式錯誤的查詢傳回 HTTP 400，並確認測試資料檔沒有
變更。報告不會包含憑證或提供者原始錯誤文字。

雲端輔助工具不會建立或刪除已準備好的帳戶/資料庫：
獲授權的資源群組擁有人必須移除這些測試資源並核實
清理情況，即使測試失敗亦然。本機模擬器流程只會移除其自行建立的
臨時資料庫。若缺少相依套件或未啟用選項，會標示為 <strong>受阻</strong>, 而非
通過。NoSQL SDK 的線上測試證據不等同模擬器使用者介面的證據。

## 英文測驗、網站及 PDF

請使用各自的鎖定檔安裝根目錄及測驗相依套件：

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

使用根目錄中列出的英文驗證指令 `package.json` 以檢查
目錄、site 本機連結及瀏覽器。請在第 13 課的起始範例/及圖表
解答目錄中執行 lint 建置和行為檢查。起始範例/在完成練習前沒有邊是刻意設計的；
參考解答將邊指派給錯誤角色則不是。
參考解答將邊指派給錯誤角色則不是。

如有 Markdown 變更，請執行：

```console
npm run test:markdown
npm run validate:markdown
```

品質檢查會使用英文清單，亦會納入根目錄的
`AGENTS.md`。它會檢查標題結構、有標籤且閉合的程式碼圍欄、
表格欄數、確保區塊易讀所需的間距、空連結及本機
目標/和錨點。已產生的翻譯區塊會排除在外，且不會令
所報告的來源行號偏移。解說內容的含義、圖表描述是否易於理解，或科學
主張是否正確，仍需人工審閱；語法檢查工具無法確認事實準確性。
主張是否正確，仍需人工審閱；語法檢查工具無法確認事實準確性。

Python 入門測試套件亦會獨立執行三個經審閱的範例
， `study_guide.md` 並檢查其計算結果及空輸入時的
行為。它不會執行從 Markdown 複製的任意 shell 指令。

瀏覽器驗收包括首個及最後一個英文測驗、無效 ID、
計分/完成狀態、直接重新載入，以及文件記載的部署基底。網站
檢查包括導覽及具代表性的本機圖像。請保留非英文內容
的行為，不要編輯其已產生內容。

PDF 驗收必須檢查完整的 20 章、具代表性的文字和
圖像，以及連結目的地，而不只是檢查 `%PDF-` 檔案簽章。發佈的
PDF 中的連結不得洩露開發人員本機檢出目錄的路徑。產生的 PDF 及隔離
測試建置不屬於來源變更；切勿提交。現有已納入版本控制的
`quiz-app/dist` 是刻意保留的例外：請從最終來源重新產生，並使用
， `npm --prefix quiz-app run build`切勿複製其他分支的建置套件。

## Azure Machine Learning 線上檢查關卡

先執行 [第 19 課的離線測試](5-Data-Science-In-Cloud/19-Azure/README.md)
再要求執行雲端工作。這些測試會在沒有網絡存取的情況下建立真實 SDK 實體，並驗證來源結構描述、確定性分割及評分資料內容。
它們
並 <strong>不能</strong> 證明 Azure 權限、訓練、模型註冊或推論有效。

進行線上驗收時，請明確選擇訂用帳戶、工作區/資源
群組及區域，然後核實權限、配額、SKU 可用情況及預算。
使用具唯一標籤的測試執行；訓練節點最少為零、最多為一；限制
AutoML 試驗次數及執行時間；可選擇短期、經驗證的 HTTPS 推論。
切勿重用他人的端點，亦不要放寬機構政策來令測試通過。
切勿重用他人的端點，亦不要放寬機構政策來令測試通過。

記錄來源及衍生項目的雜湊值、資料、/模型、/環境版本、父項/子項
工作 ID、有限的評估指標、評分回應格式，以及對格式錯誤
輸入的預期處理行為。預測結果不保證是標籤，亦不構成臨床建議。請
將目前的 Studio 流程與 SDK 協調流程分開測試。

課程的評分介接器會在經審閱及版本管理的遠端環境中執行，
而非本機 SDK 環境。請針對實際部署的介接器，驗證有效預測及格式錯誤的
請求。預期的拒絕回應為 HTTP 400/422,
或 HTTP 424，並由模型錯誤標頭指出 400/或 422。驗證
失敗、SDK 剖析例外，或拆除後的 HTTP 404，均不能證明
輸入合約有效。請在清理前擷取回應，並記錄確切的評分來源雜湊值，
以免日後的本機修正被誤當作線上測試通過。

取消未完成的工作，只移除已獲授權的測試資源，
並核實清理情況。即使運算停止，儲存空間、映像及記錄仍可能繼續收費。
只有在整個資源群組明確專供本次執行使用，且已批准刪除時，才可刪除整個資源群組。
支出目標並非 Azure
帳單上限。

## 提取要求自動化

英文課程工作流程會在英文課程、支援資料、範例、交付程式碼及其自身檢查有變更時執行。
翻譯專用路徑會排除在外，並明確納入編寫的英文測驗目錄。
翻譯專用路徑會排除在外，並明確納入編寫的英文測驗目錄。

工作流程會檢查 Markdown 及本機連結、測驗、瀏覽器行為、圖表
互動、PDF 交付、Python 範例及全新核心的筆記本。另設
工作會測試 R 及離線 Azure SDK 合約。SDK 工作會安裝並
檢查獨立的 ML 及 Cosmos 設定檔，並在無須驗證的情況下執行 Cosmos 測試資料及
隔離測試。一項鎖定版本的 Linux/Python 3.13
工作會安裝真正的試算表引擎，並保留其重新計算及
轉換證據，包括失敗執行的報告。

工作流程合約測試及以校驗碼固定版本的 actionlint 會檢查自動化
本身。Actions 使用不可變修訂版本，checkout 不會保留憑證，
提取要求的權限亦為唯讀。一般的提取要求執行不會取得 Azure
憑證，也不會建立付費雲端資源。線上 Azure 及經驗證的
入口網站操作流程仍是需要另行授權的驗收關卡。

## 完成證據

記錄直譯器、/Node、/R、/瀏覽器、/SDK 版本、確切指令、結果、有意義的
斷言，以及仍待解決的阻礙，並在提取要求或驗證報告中列明。
切勿提交憑證、私人套件 URL、特定訂用帳戶的設定、
已執行筆記本產生的雜項輸出，或已產生的資料集、/模型。

全部 20 課都必須有經審閱的練習結果及明確的驗證狀態。
無法進行的 R、試算表、Studio 或線上雲端檢查，仍須列為明確的
阻礙，即使本機 CI 通過，也不能因此宣稱整個課程「完全正常運作」。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->