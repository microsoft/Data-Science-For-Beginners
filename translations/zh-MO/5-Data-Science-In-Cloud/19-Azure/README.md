# 雲端資料科學：Azure Machine Learning SDK v2

## 簡介

在第 18 課中，你使用 Azure Machine Learning Studio 描述一項訓練
實驗。在這裏，你會使用
Python 描述同一項傳統表格分類任務。平台仍然是 **Azure Machine Learning**, 而不是另一項 AI
服務。

由本機開始：你可以驗證資料及建立 SDK 物件，而無須登入
或花費金錢。訓練和可選的部署是分開且須明確
授權的步驟。 **離線檢查並不能證明雲端作業或端點
能夠運作.**

[課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## 學習目標

你會把生命週期中的資料擷取、分析及維護階段，連繫至
已版本控制的 Azure ML 資產。版本是具名快照，讓你能夠
識別哪些輸入產生了某項結果。

完成本課後，你可以準備避免資料洩漏的資料切分、描述有界限的 AutoML
作業、追蹤資料/作業/環境/模型的來源脈絡，並解釋如何測試及
移除可選的已驗證受控端點。

## 概念基礎

目標欄位 `DEATH_EVENT` 表示 **在心臟衰竭患者的追蹤期間內死亡
情況**. 它並不代表心臟病發作或心臟衰竭發病。這個
小型歷史資料集僅供教學用途，不可用於診斷、分流或治療。
追蹤期各有不同，而且患者群體經過篩選，因此限制了泛化能力。

我們不會使用 `time` (追蹤期長度) 作為預測因子，因為在
建議的基線預測時間，這項資料尚未得知。移除這項資料並不會令本練習
成為經驗證的臨床模型。請參閱 [第 18 課](../18-Low-Code/README.md) 以了解
特徵含義、來源註明及相符的 Studio 設定。

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. 準備本機環境

使用課程的 Python 環境執行筆記簿。將額外的
[雲端設定檔](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) 安裝至隔離環境，而非安裝至
執行正式應用程式的環境。Python 3.10–3.13 符合這些
用戶端套件的要求；遠端受控的 AutoML 訓練環境
則是另一個環境。

截至 **2026 年 12 月 11 日** 檢查的穩定公開版本為
`azure-ai-ml==1.35.2` 以及 `azure-identity==1.27.1`。「SDK v2」指 API 世代；
套件的 `1.x` 版本並 <strong>不會</strong> 令它變成 SDK v1。已淘汰的
`azureml.core`/`azureml-sdk` 路徑不會用到。不要將其中的 `AutoMLConfig`,
`AciWebservice` 或 `Model.deploy` 範例複製到此筆記簿。

在 `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

這些測試會在封鎖網絡連線的情況下，建立並序列化實際的 SDK 實體。
測試亦會拒絕格式錯誤的評分輸入。它們不會進行驗證、提交
作業，或驗證服務權限。

### 取得並準備資料

下載 [UCI Heart Failure Clinical Records ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
並解壓縮 `heart_failure_clinical_records_dataset.csv` 至 `artifacts/source`.
或者，從 [課程的 Kaggle 鏡像](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
取得相同的位元組。請勿上載個人患者資料。來源位元組已按此 SHA-256 核對：

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

準備 [指令碼](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) 會檢查此校驗碼、13 個來源
欄、有限數值、299 行及目標欄位計數 (203 個 0、96 個 1).
如下載內容不同，必須調查，不可逕自視為版本 1。

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

它會寫入 239 行訓練資料及 60 行保留資料，並在每個 CSV 旁建立 `MLTable` 檔案，
`request.json` 以及 `data-manifest.json`。MLTable 用來描述如何讀取資料表。
每個檔案都會明確將 `DEATH_EVENT` 轉換為整數：CSV 文字不會
宣告欄位類型，而 Studio 會拒絕分類任務中推斷為小數的目標欄位。
這項讀取指示不會改寫 CSV 值。
只有在你明確註冊資料時，SDK 才會上載資料夾。

資料切分會在每個目標類別內使用種子 42，其中測試集有 19 個陽性個案。
請勿將該測試集用於模型選擇。準備好的 CSV 含有 11 個基線
預測因子及目標欄位；兩者都不包括 `time`.

### 開啟筆記簿

從本課目錄執行 [導引筆記簿](notebook.ipynb) 。它會先使用合成輸入
來測試要求格式，而不是模擬臨床
證據。執行 [參考筆記簿](solution/notebook.ipynb) 時， `solution`;
它會明確定位上層輔助程式及成品。

所有參考雲端開關預設為 `False`。在符合以下條件前，請保持停用。
啟用雲端操作後，請勿使用「全部執行」。

## 2. 授權小型訓練作業

使用現有且已明確獲批的 Azure ML 工作區。登入前，請先確認其訂用帳戶、
資源群組、區域、管理員核准的權限、CPU 配額及
金額預算。筆記簿不會建立工作區或
指派角色。只向管理員申請所需的工作區資料/作業、
運算及 (（如有需要）) 端點操作權限；不要申請涵蓋整個訂用帳戶的擁有者存取權。

獲得授權後，使用你電腦上的 Azure CLI 進行驗證，並選取
已獲批的訂用帳戶。參考實作使用 `AzureCliCredential` ，以便
採用這次特意進行的登入，而不會嘗試其他不相關的認證。在本機 Shell 設定
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` 及
`AZUREML_TRAINING_SKU` 。這些識別碼屬於設定，
並非機密；切勿將權杖或認證放入筆記簿。

SKU 是經過檢查區域可用性、記憶體、
價格及配額後作出的刻意選擇。例如，CPU 大小 `Standard_DS3_v2` 僅供參考，並非
容量保證或固定價格。

| 設定項目 | 課程預設值 | 原因 |
| --- | --- | --- |
| 訓練節點 | 最少 0 個，最多 1 個 | 縮減閒置的訓練運算資源。 |
| 閒置縮減 | 120 秒 | 避免保留一個常駐節點。 |
| 試驗並行數 | 1 | 限制同時進行的訓練數目。 |
| AutoML 逾時 / 試驗逾時 | 20 / 5 分鐘 | 限制搜尋範圍；不保證能找到實用模型。 |
| 試驗次數 / 驗證摺數 | 3 / 3 | 小規模搜尋，只使用訓練資料進行交叉驗證。 |
| 集成 / 可解釋性作業 | 初始時停用 | 避免主逾時範圍以外的額外作業。 |
| 筆記簿計算執行個體 | 不需要 | 在本機協調作業，而非租用另一部 VM。 |
| 線上部署 | 關閉 | 已佈建的推論資源即使閒置也可能產生費用。 |

逾時並非金額上限：佇列、/佈建、儲存及清理都可能
延長經過的時間。參考實作還會在本機監察 30 分鐘後，取消尚未完成的訓練
作業。請在 Studio 監察 Cost Management 及
作業；中斷筆記簿連線並 <strong>不會</strong> 取消遠端作業。

## 3. 建立、檢查及追蹤作業

輔助程式會建立作業，但不會傳送至 Azure。先從小型物件開始：

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

參考實作會將準備好的資料夾註冊為明確指定版本的 MLTable，
然後將傳回的資產 ID 傳給此函式。它會使用分類、
`AUC_weighted` 三摺交叉驗證。AUC 用來衡量跨越不同
閾值的排序能力；它並非經校準的個人機率，也不代表獲得臨床批准。
亦須檢查各類別的召回率、混淆矩陣及群體限制。

在上層 <strong>已完成</strong> 作業完成後，使用 Studio 的 **Models + child jobs** 檢查
所選試驗。記錄其確切的子作業名稱及介乎 0 至 1 的有限主要指標。
請勿根據保留測試結果來選擇模型。參考實作
刻意要求你檢視該子作業，而不是再引入一個本機 AutoML
執行階段。/MLflow 執行階段。

在 **Outputs + logs**, 確認 `outputs/mlflow-model` 資料夾內含有
`MLmodel`、模型簽章及其 `conda.yaml`。筆記簿會註冊
該資料夾，而非臆測的 pickle，並明確指定模型名稱及版本。
之後會透過模型資產 API 下載已註冊的模型，並檢查
特徵簽章、依賴檔案位置及檔案雜湊，而不會
反序列化模型。這也避免使用 `jobs.download()`，因為它內部會呼叫
某些 AutoML 執行中不受支援的子作業擷取功能。
它會檢查所選作業是否為已完成且列於此上層作業之下的子作業。
部分 AutoML 子作業可透過 SDK 列出，但無法使用
`jobs.get(child_name)`擷取。參考實作用的是列出作業，而不是該不受支援的
擷取功能。如果清單未列出環境，請從 Studio 複製所選作業已解析的
版本化 **Environment** 參照至 `REVIEWED_ENVIRONMENT_ID`.
請勿以臆測的版本或 `latest` 標籤代替。

參考實作會在其登錄或目前工作區中，查找該確切環境版本；
格式正確但不存在的 ID 並不足夠。
它會將已解析的環境 ID 及其來源資訊，與資料、
上層作業、子作業及模型 ID 一併記錄於 `lineage.json`。請保留環境
定義、產生的訓練程式碼及模型依賴檔案，作為執行證據。
不會聲稱已透過 SDK 自動推斷
經人工檢視的環境參照。

參考實作會拒絕覆寫現有的 `lineage.json`。開始
另一次執行前，請先完成並確認清理作業，然後以其執行 ID 將收據保留在
證據目錄中。切勿為了繞過此檢查而刪除尚未完成的收據；這是你在筆記簿工作階段失敗後，尋找資源的方法。
因此，這項檢查可讓你在筆記簿工作階段失敗後找到資源。

AutoML 會選擇其受控訓練環境；在本機固定 SDK 版本並不會
固定該遠端執行階段。不要以臆造的「latest」映像覆寫它。
如要嚴格重現訓練，請先檢視匯出的訓練程式碼及
已解析的環境，再建立獨立的命令作業。

## 4. 可選的受控 HTTPS 推論及清理

參考實作會將已註冊的 MLflow `python_function` 模型與
[明確的評分介接器](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) 及已解析的訓練
環境配對。此 AutoML 範例應使用相符的 Microsoft 精選
環境，並確認其支援匯出的模型及推論
伺服器。不要臆造映像標籤，亦不要在未經審核的
容器組建中安裝套件。

這是有文件說明的自訂評分方式，並非自動產生免程式碼環境。
介接器會載入已驗證的模型一次、從模型簽章讀取特徵名稱、
驗證要求並傳回數值類別標籤。
它不會安裝套件。僅提供訓練環境，並不能
證明自動產生的推論容器可正常啟動。

請檢查 [受控端點配額預留](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
而不只是單一 VM 的核心數目。對於受 20% 執行個體預留規則限制的 SKU，
一個執行個體經向上取整後，須預留兩個執行個體的配額。因此，四核心 DS3_v2
執行個體在驗證時需要八個可用的系列核心，而非六個。請選擇
符合執行階段記憶體需求及實際配額的已批准 SKU；
不要繞過此檢查，也不要假設較小的執行個體必定可用。

輔助程式會在部署前重新檢查已下載成品的雜湊。傳送已準備好的
JSON 前，請檢查 `input_data` 模型簽章。產生的
評分指令碼所用的 `Inputs` 資料封套是另一種 <strong>不同的</strong> 合約。

如已另行批准服務配額/及預算，請設定 `AZUREML_SERVING_SKU` 並
啟用部署。受控端點使用 Microsoft Entra 驗證、
(`aad_token`)單一執行個體及 HTTPS。呼叫端身分亦須具備
適當的端點評分權限。不要停用 TLS 驗證，亦不要列印持有人權杖。
筆記簿會驗證 HTTPS 評分 URI、呼叫
指定部署，並檢查每筆輸入是否各有一個介乎 0/至 1 的結果。它不會保證特定的
標籤。缺少欄位的要求必須驗證失敗；Azure 可能
直接傳回 HTTP 400/或 HTTP 422，亦可能傳回 HTTP 424，並附有識別
400/422 的模型錯誤標頭。驗證失敗不算成功的格式錯誤輸入測試。
部署失敗時，輔助程式會嘗試在清理前將診斷記錄儲存在本機。
請妥善保密。容器啟動失敗需要診斷執行階段問題，
而不是降低驗證要求，或假設原因是配額。

使用保留標籤一次，報告準確率及各類別的召回率，
並包括多數類別基線及較小的測試集規模。反覆
根據此測試集調整模型，會令它變成另一個驗證集。可選的模型
解釋會增加額外工作，而且解釋的是擬合模型，而非因果關係。

即使發生失敗，也要執行參考實作中已明確確認的清理作業。它
只會刪除使用此次執行的唯一名稱及擁有權標籤建立的端點和訓練叢集。
刪除端點會一併移除其部署。確認刪除，並在 Studio 檢查是否仍有執行中的作業、節點，以及任何另外建立的運算
執行個體。
模型/資料資產、已上載的 Blob、登錄映像及記錄可能
仍然保留並產生費用。封存資產並不會刪除其儲存的
位元組。只有透過另行批准、專用的資源清理流程，才可刪除整個資源群組；
不可透過此筆記簿執行。

Azure ML [工作區軟刪除](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
可能會保留中繼資料，並在刪除工作區後 14 天內保留其名稱。移除
資源群組並不代表可立即重用名稱。如要使用另行
獲授權的暫用工作區，請先檢視永久刪除 <strong>再</strong> 移除
其資源群組；切勿清除現有的/共用工作區以繞過名稱
衝突。

## 整合各項內容

你現在有兩種不同的證據：本地結構描述/API 檢查，以及
只有在獲授權執行後才取得的即時服務結果。請分開記錄。
請將來源雜湊值、衍生資料分割雜湊值、確切資產/環境/工作 ID、
指標、模型簽章、回應結構及清理收據一併保存。

2026 年 12 月 11 日，隔離的傳統 Azure ML 檢查完成了資料註冊、
全部三次有限範圍的 AutoML 試驗、模型註冊，以及五個已下載模型檔案的驗證。
明確的評分配接器部署至 DS2_v2
採用已解析的 Microsoft 精選環境的執行個體，並透過經驗證的 HTTPS 端點傳回 60 個
數值預測。

保留集準確率為 **70%**, ，相較之下， **68.3%** 多數類別
基準的準確率為 **36.8%**; 。死亡類別召回率只有
**85.4%**. ；非死亡類別召回率為 **0.7738** 。訓練交叉驗證 AUC
是不同資料列上的另一項指標。這些小型群組的結果並非臨床驗證。

首次格式錯誤要求檢查揭示了 SDK 錯誤剖析失敗，因為
配接器傳回的是錯誤字串，而不是包含代碼和訊息的物件。
修正後，有限範圍的即時後續測試驗證了 SDK 呼叫和直接經驗證的 HTTPS。
有效輸入在兩種方式下均傳回相同的 60 個預測。缺少欄位和整數超出範圍的要求各自傳回
HTTP 424，模型狀態為 400，並附有結構化
錯誤。此處的 `InvalidRequest` 424 表示模型拒絕了輸入；這些是預期中的拒絕
檢查，並非成功的預測，也不是驗證失敗。
後續測試重用了已驗證模型和確切的預先建置環境，沒有

重新訓練；其評分來源雜湊值與已發布的配接器相符。
端點和專用工作區已移除，並獨立驗證資源群組已不存在。
先前的容器啟動和服務配額失敗
仍是真實的歷史失敗，並非預期的負向測試。
其後，另一次完整的瀏覽器操作流程建立了具版本控制的訓練

資產，完成了透過 Studio 提交的有限範圍工作，並檢查其指標、
混淆矩陣、五個 MLflow 檔案及執行階段中繼資料。
勝出的 VotingEnsemble
透過 Studio 註冊。其交叉驗證 AUC 為
**0.7644**; 0.7644；不要將該次執行與上文評估的 SDK 訓練模型混為一談。
請參閱 [第 18 課的操作流程](../18-Low-Code/README.md#putting-it-together)
，了解 UI 設定和解讀方式。

進階端點精靈提供 Entra 驗證和自訂評分選項，
但其精選環境選擇器未列出模型已解析的版本。
具版本控制的登錄頁面仍可存取。獲批准的 SDK 備用方案
部署了該確切環境和未經更改的配接器，並配合
透過 Studio 註冊的模型使用。SDK 呼叫和經驗證的 HTTPS 再次傳回
60 個相符的預測，而兩種格式錯誤輸入的情況均傳回 HTTP 424，
模型狀態為 400，並附有 `InvalidRequest`.

對這個透過 Studio 訓練的模型而言，保留集準確率為 **71.67%** ，相較之下，
相同 **68.33%** 基準的準確率為 **26.32%** 。死亡類別召回率為
，而非死亡類別召回率為 **92.68%**. 。準確率較高並不代表對死亡類別的識別能力較佳。
這些結果屬於獨立的 VotingEnsemble 執行，並非較早前由 SDK 訓練的 RandomForest。
我們沒有根據收集到的類別標籤計算保留集 AUC。
原生 Studio 的

Test **索引標籤在部署完成後顯示。其** 由使用者觸發的單列要求顯示
Failed to test model: Network Error **但同一要求透過經驗證的 HTTPS 成功完成。因此，**,
瀏覽器推論尚未獲得驗證；服務成功並不代表 UI 失敗不再存在。
不要在未說明的情況下切換執行階段、停用驗證或削弱瀏覽器保護。
每次執行均須保留範圍明確的清理收據；
最終雲端帳單尚未驗證。
實踐時間

## 完成這份

作業 [。如無法存取 Azure，請提交本地檢查結果和經審閱的工作規格，並明確標示受阻的即時步驟。](assignment.md)這些都是有用的證據，但不能據此聲稱已部署模型。
請將你對分類和評估的說明，與 Microsoft 的
《ML for Beginners》分類課程

作比較。
[這些補充的傳統機器學習材料並不能取代 Azure ML 平台。](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
如果你日後想開發生成式 AI 應用程式，Microsoft 的

《Generative AI for Beginners》
[是可選的獨立學習路徑。其模型和應用程式工作流程](https://github.com/microsoft/generative-ai-for-beginners)
不能取代本課的傳統 Azure ML SDK v2 實驗。
解答操作流程

## 這份

參考筆記本 [將準備、訓練、](solution/notebook.ipynb) 選擇、
註冊、部署和清理分開處理。啟用每個階段前，請先閱讀說明儲存格。/輔助程式與引導式筆記本共用，因此
兩者的負載結構描述和安全工作設定不會各自偏離。
預期的本地結果為 239

筆訓練資料、60/筆測試資料列，沒有目標/後續欄位/出現在要求中，且離線測試均通過。即時執行的勝出模型、指標和預測
標籤取決於執行結果；失敗及配額不可用的情況必須如實報告。
知識檢查

## 為甚麼排除

1. 可以減少預測時的資料洩漏，卻不能證明臨床有效性？ `time` 最低容量為零的訓練叢集閒置後，仍可能產生哪些費用？
2. 章節回顧

## 你已將資料合約連接至有限範圍且具版本控制的 AutoML 工作流程，並了解

本地證據在哪裡止步。下一課第 20 課將探討如何質疑
真實應用程式中的證據。
課後測驗

[資料來源及版本審閱](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## 審閱日期：2026 年 12 月 11 日：

Azure ML 發佈歷程

- [和](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) Azure Identity 發佈歷程 [：上文列出目前穩定版用戶端的固定版本；尚未發佈的項目並非安裝目標。](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md)PyYAML 發佈版本
- [：固定版本的剖析器會讀取匯出的模型中繼資料，並使用](https://github.com/yaml/pyyaml/releases)；此設定檔並非完整的傳遞相依項鎖定檔。 `safe_load`使用 SDK v2 設定 AutoML
- [：MLTable、分類及限制。](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2)官方表格 AutoML 範例
- [：子工作和產生的構件；其資料集與我們的不同。](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing)MLflow 受控端點指南
- [：已註冊模型、無程式碼和明確的自訂評分，以及](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2)端點驗證 `input_data`.
- [和](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) 工作區權限 [SDK v1 支援公告](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [：支援已於 2026 年 6 月 30 日結束；這並不表示每個現有的 v1 工作都已停止執行。](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1)‌

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->