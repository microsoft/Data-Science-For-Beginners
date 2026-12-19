# 驗證英文課程

課程包含可執行的參考範例、刻意不完整的學生
練習，以及需要瀏覽器、試算表、R 或 Azure 帳戶的活動。
這些需要不同的檢查。成功匯入 Python 模組或建置 JavaScript 並
不代表每一課都能正常運作。

請先參閱 [INSTALLATION.md](INSTALLATION.md) 。使用隔離的 Python 環境
以及已簽入的相依性設定檔。本機設定檔與
[Azure Machine Learning SDK 設定檔](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
雲端課程仍是 Azure ML Studio 和 SDK v2 中的傳統表格機器學習，
而非遷移至其他 AI 平台。

## 僅限英文範圍

`scripts/english-manifest.json` 用來識別英文課程和交付
來源。 `scripts/python-assets.json` 依角色和執行需求
分類筆記本。將編寫完成的英文測驗目錄納入
`quiz-app/src/assets/translations/en`；排除所有非英文目錄、
根目錄/巢狀翻譯目錄，以及 `translated_images`.
產生的 `artifacts` 目錄，以免本機驗證輸出
被計入課程來源。

不要只為了讓執行通過而填寫學生 TODO。不要把準備作業中
刻意設計有缺陷的 HTML 表單修成像參考解答一樣。不要修改根目錄檔案中的
產生式翻譯區段。
新增英文資產時，請更新其清單和驗收檢查。

## 本機 Python 範例

在存放庫根目錄執行：

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

範例測試會從存放庫根目錄、測試所在目錄
和無關目錄啟動指令碼；檢查有意義的結果和六個實際的 PNG
檔案。測試也涵蓋重新導向的 Windows 輸出，以及鳥類工作流程的
互動式/和非互動模式。產生的檔案會留在暫存目錄中。

釘選的設定檔是在 Windows 上以/Python 3.13 解決相依性；僅限 Windows 的相依套件
會依此標示。CI 會在全新的 Linux 和 Windows 環境中安裝此設定檔，
以符合 CPython 3.13.5 教學基準以及目前的 3.12/和 3.13 維護
版本。較舊的基準並非安全性更新建議；請參閱
[INSTALLATION.md](INSTALLATION.md)。請記錄每個工作實際使用的直譯器版本和
結果，而不是根據不同的本機執行推斷相容性。
`requirements.in` 記錄直接相依套件的版本範圍；維護者應謹慎地解決
並測試變更，而不是為了解決單一套件的問題就取消整個環境的版本釘選。
此教學設定檔釘選 pandas 2.3。另有一個獨立的 Linux/CPython 3.13.5
相容性工作只會將 pandas 升級至目前的 3.x 版本，並執行相同檢查，
不會變更教學用鎖定檔。請另外回報該工作實際使用的
pandas 版本和結果。

## 全新核心的筆記本

請先驗證結構，並回報每項資產的角色：

```console
python scripts/validate_notebooks.py
```

執行經審查的本機 Python 參考筆記本：

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

使用 `--only <path-fragment>` 進行指定範圍的重新執行。執行器使用此直譯器的
核心，而非任意安裝的 Jupyter 核心。它會將支援資產複製到暫存目錄，
從各筆記本宣告的位置執行、限制儲存格執行時間，並將執行後的筆記本
及報告寫入 `notebook-results.json`
以外的位置。它絕不會將執行輸出寫入課程來源。

未預期的錯誤會導致執行失敗。資料準備課程刻意安排的
教學例外會依儲存格和例外類型識別；這不代表
允許所有錯誤。安裝/shell 儲存格會在本機執行
路徑中遭到拒絕。分析前請先安裝相依套件。

請準確回報 <strong>通過</strong>, <strong>失敗</strong>, <strong>受阻</strong>, <strong>刻意設計的練習</strong>, 或
<strong>結構檢查通過</strong> 。結構檢查通過不代表有執行證據。
在完成各自的檢查關卡前，雲端和 R 筆記本項目在 Python 執行器中仍會
處於受阻狀態。 `--require-all` 如果參考項目
仍處於受阻狀態，會回傳失敗；一般本機指令刻意只測試其
宣告的本機範圍。

## 圖表、R、資料庫與作業

執行繪圖筆記本後，除了檢查結束狀態，也要檢視圖表：
單位、標籤、彙總、圖例、稀疏群組警告和結論都必須
符合資料。僅有非空白圖片不足以證明圖表正確。

請依照 [英文 R 指南](3-Data-Visualization/R/README.md) 在實際的 R
環境中操作。Python 結果和歷史圖片無法驗證 R 程式碼。執行
不需安裝套件的範例 `Rscript --vanilla`，然後檢視產生的圖表。

請使用全新的本機測試資料和提供的機場
資料庫驗證 SQL 範例，包括預期的聯結筆數。試算表練習需要實際的
試算表應用程式或相容的計算引擎；ZIP 完整性
無法證明公式或圖表正確。檢視公式課程時，不要啟用活頁簿巨集。
開放式分析應依各作業的評分規準評估，
而非要求學習者得出完全相同的結論。

### 試算表重新計算與呈現

可重複執行的試算表檢查需要安裝 LibreOffice Calc 和
Poppler 工具 (`pdftotext` 以及 `pdftoppm`)。它會使用可丟棄的副本，處理
第 6 課財務活頁簿和第 16 課溝通活頁簿：

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

執行器會移除快取的公式答案，要求 Calc 重新計算，並檢查
毛利和平均值計算。它會在不同副本中變更輸入值，以確認公式和圖表數列
會更新。它也會將溝通圖表轉譯為 PDF 和 PNG，並檢查預期的圖表標籤。
報告和可丟棄的活頁簿會放在
之下；來源活頁簿
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`的雜湊值
必須保持不變。

缺少引擎時會回傳結束代碼 2，並標記為 <strong>受阻</strong>, ，而非通過。無介面
Calc 通過只表示計算和呈現相容，不代表 Microsoft
Excel 使用者介面的行為。請另行記錄 Excel 操作流程，涵蓋輸入公式、
變更圖表資料，以及觀察產生的數值和標籤。

### Cosmos DB for NoSQL

選用的 Cosmos 設定檔與本機 Python 環境分開：

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

這些單元測試會檢查測試資料、端點限制、清理權責和
錯誤處理，但不會連線至服務。它們無法證明
模擬器或 Azure 帳戶可正常運作。

若要使用現有的本機模擬器，請私下設定 `COSMOS_KEY` ，並在必要時透過
信任其憑證。不要停用 TLS `COSMOS_CA_BUNDLE` 驗證。預設端點為
。 `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

即時 Azure 測試還需要明確授權的專用
`dsbeg-validate-*` 帳戶、一個 `dsbeg-validation-*` 資料庫，以及 `Persons` 和
`Tweets` 具有分割區索引鍵的容器 `/id`。請透過管理
API 建立這些資源，使用範圍最小的資料平面權限，並私下將 `COSMOS_ENDPOINT`
設為該帳戶的 HTTPS 端點。請將下方的預留位置
替換為已驗證的測試訂用帳戶和資料庫：

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

執行器會檢查六個人、四個未滿 40 歲的人、十則推文，以及六筆
區分大小寫的 Microsoft 比對結果。它要求重複項目回傳 HTTP 409，
格式錯誤的查詢回傳 HTTP 400，並確認測試資料檔案
未變更。報告會排除憑證和提供者的原始錯誤文字。

雲端輔助程式不會佈建或刪除已準備好的帳戶/資料庫：
授權的資源群組擁有者必須移除這些測試資源並確認
清理完成，即使測試失敗也一樣。本機模擬器路徑只會移除自己的
暫存資料庫。缺少相依套件或選擇加入旗標時，狀態為 <strong>受阻</strong>, ，而非
通過。即時 NoSQL SDK 的證據不等於模擬器 UI 的證據。

## 英文測驗、網站與 PDF

請從各自的鎖定檔安裝根目錄和測驗的相依套件：

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

使用根目錄中列出的英文驗證指令 `package.json` 來
檢查目錄、本機連結和瀏覽器。執行第 13 課的 lint/建置和圖形
行為檢查，並在其入門範例/解答目錄中執行。練習完成前沒有邊是刻意設計的；參考解答中
將邊指派給錯誤字元則不是。
如果變更 Markdown，請執行：

Markdown 變更請執行：

```console
npm run test:markdown
npm run validate:markdown
```

品質檢查使用英文清單，也會納入根目錄的
`AGENTS.md`。它會檢查標題結構、具標籤且有關閉標記的程式碼區塊、
表格欄數、維持區塊易讀所需的間距、空連結和本機
目標/錨點。產生的翻譯區塊會排除在外，而且不會改變
回報的來源行號。仍須由人工審查說明的
含義、圖表的無障礙描述或科學
主張；檢查工具無法確認事實準確性。

入門 Python 測試套件也會獨立執行三個經審查的範例
， `study_guide.md` 並檢查其計算結果和空輸入
行為。它不會執行從 Markdown 複製的任意 shell 指令。

瀏覽器驗收涵蓋第一個和最後一個英文測驗、無效 ID、
計分/完成狀態、直接重新載入，以及文件所述的部署基底。網站
檢查涵蓋導覽和具代表性的本機圖片。保留非英文內容的
行為，不要編輯其產生內容。

PDF 驗收必須檢查全部 20 章、具代表性的文字和
圖片，以及連結目的地，不能只檢查 `%PDF-` 簽章。散發的 PDF 中的連結
不得暴露開發者本機檢出目錄的路徑。產生的 PDF 和隔離的
測試建置不屬於來源變更；不要提交。現有已追蹤的
`quiz-app/dist` 是刻意保留的例外：請從最終來源重新產生
，使用 `npm --prefix quiz-app run build`；絕不要從其他分支複製建置套件。

## Azure Machine Learning 即時檢查關卡

請先執行 [第 19 課離線測試](5-Data-Science-In-Cloud/19-Azure/README.md)
再提出雲端作業要求。這些測試會在不存取網路的情況下建立真正的 SDK 實體，
並驗證來源結構描述、確定性分割和評分負載。
這些測試 <strong>無法</strong> 證明 Azure 權限、訓練、模型註冊或推論可正常運作。

進行即時驗收時，請明確選擇訂用帳戶、工作區/資源
群組和區域，然後確認權限、配額、SKU 可用性和預算。
使用唯一且已加上標籤的測試執行；訓練節點最少為零、最多為一；限制
AutoML 試驗次數和執行時間；可選擇短期有效且經驗證的 HTTPS 推論。
絕不重用他人的端點，也不要為了讓測試通過而放寬組織政策。
記錄來源與衍生資料的雜湊值、資料

模型/環境版本、父項/子項/作業 ID、有限的評估指標、評分回應結構，以及預期的格式錯誤
輸入行為。預測結果不保證是標籤或臨床建議。請將目前 Studio 流程
與 SDK 協調流程分開測試。
課程的評分配接器會在經審查且有版本控管的遠端環境中執行，

而非本機 SDK 環境。請針對實際部署的配接器，驗證有效預測和格式錯誤的
要求。預期拒絕狀態為 HTTP 400
或 HTTP 424，且模型錯誤標頭會指出 400/422,
或 422。驗證/失敗、SDK 剖析例外，或拆除後的 HTTP 404，都不能證明
輸入契約有效。請在清理前擷取回應，並記錄確切的評分
來源雜湊值，以免之後的本機修正被誤認為即時測試通過。
取消未完成的作業，只移除已獲授權的測試資源，

並確認清理完成。即使運算停止，儲存體、映像和記錄仍可能持續產生費用。
只有在資源群組明確專供此
次執行使用，且已核准刪除時，才可刪除整個資源群組。支出目標不是受強制執行的 Azure
帳單上限。
Pull request 自動化

## 英文課程工作流程會針對英文課程、支援

資料、範例、交付程式碼及其自身檢查的變更執行。翻譯專用路徑會
排除，但會明確納入編寫完成的英文測驗目錄。
工作流程會檢查 Markdown 和本機連結、測驗、瀏覽器行為、圖形

互動、PDF 交付、Python 範例和全新核心筆記本。另有獨立
工作執行 R 和離線 Azure SDK 契約測試。SDK 工作會安裝並
檢查獨立的 ML 和 Cosmos 設定檔，並在無須驗證的情況下執行 Cosmos 測試資料和
隔離測試。一個已鎖定的 Linux
Python 3.13/工作會安裝真正的試算表引擎，並保留其重新計算和
呈現證據，包括失敗執行的報告。
工作流程契約測試和以校驗和釘選的 actionlint 會檢查自動化

本身。Actions 使用不可變更的修訂版本，checkout 不會保留憑證，
且 PR 權限為唯讀。一般 PR 執行不會取得 Azure
憑證，也不會建立付費雲端資源。即時 Azure 和已驗證的
入口網站操作流程仍是另行授權的驗收關卡。
完成證據

## 請在 pull request 或驗證報告中記錄直譯器、

Node/R/瀏覽器/SDK 版本、確切指令、結果、有意義的/斷言，以及尚未解決的阻礙。
不要提交憑證、私人套件 URL、特定訂用帳戶的設定、
執行後的筆記本雜訊或產生的資料集
模型。/所有 20 課都必須有經審查的練習結果和明確的驗證

狀態。無法使用的 R、試算表、Studio 或即時雲端檢查仍須列為
阻礙；即使本機 CI 通過，仍不得宣稱整門課程「完全可正常運作」。
所有 20 課都必須有經審查的練習結果和明確的驗證狀態。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->