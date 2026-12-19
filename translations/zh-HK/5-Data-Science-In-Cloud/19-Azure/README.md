# 雲端資料科學：Azure Machine Learning SDK v2

## 簡介

在第 18 課，你使用 Azure Machine Learning Studio 描述一項訓練
實驗。在這裏，你會使用
Python 描述相同的傳統表格分類任務。平台仍然是 **Azure Machine Learning**, 而不是另一項 AI
服務。

由本機開始：你可以驗證資料及建構 SDK 物件，而毋須登入
或花費金錢。訓練及選擇性部署是分開的步驟，而且需要明確
授權。 **離線檢查並不能證明雲端作業或端點
正常運作.**

[課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## 學習目標

你會將生命週期中的擷取、分析及維護階段，連繫到已
版本化的 Azure ML 資產。版本是具名快照，讓你可以
識別哪些輸入產生了某項結果。

完成本課後，你可以準備一個避免資料洩漏的資料分割、描述一項受限的 AutoML
作業，追蹤資料/作業/環境/及模型沿革，並說明如何測試及
移除選擇性且需要驗證的受管理端點。

## 概念基礎

目標欄位 `DEATH_EVENT` 表示 **心臟衰竭患者在跟進期間死亡
的情況**. 它並不表示心臟病發作或心臟衰竭發病。這個
小型歷史資料集僅供教育用途，並非用於診斷、分流或治療。
跟進期長短不一，而且受試者群體經過篩選，因此限制了泛化能力。

我們不會使用 `time` (跟進期間) 作為預測變數，因為在
預定的基線預測時間尚未得知該資料。移除它並不會令這個練習
變成經驗證的臨床模型。請參閱 [第 18 課](../18-Low-Code/README.md) 以了解
特徵含義、來源標註，以及相符的 Studio 設定。

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. 準備本機環境

使用課程的 Python 環境執行筆記簿。將額外的
[雲端設定檔](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) 安裝到隔離的環境中，而非安裝到
執行正式應用程式的環境。Python 3.10–3.13 符合這些
用戶端套件的要求；遠端受管理的 AutoML 訓練環境
則是另一個環境。

截至 **2026 年 12 月 11 日** 檢查的穩定公開版本
`azure-ai-ml==1.35.2` 和 `azure-identity==1.27.1`。「SDK v2」是 API 世代；
套件的 `1.x` 版本 <strong>並</strong> 不會因此變成 SDK v1。這裏不會使用已淘汰的
`azureml.core`/`azureml-sdk` 路徑。不要將其中的 `AutoMLConfig`,
`AciWebservice` 或 `Model.deploy` 範例複製到此筆記簿。

從 `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

這些測試會在封鎖網絡的情況下，建構並序列化實際的 SDK 實體。
它們亦會拒絕格式錯誤的評分輸入。這些測試不會驗證身分、提交
作業或驗證服務權限。

### 取得及準備資料

下載 [UCI Heart Failure Clinical Records ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
並解壓縮 `heart_failure_clinical_records_dataset.csv` 至 `artifacts/source`.
或者，從 [課程的 Kaggle 鏡像](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
取得相同的位元組。請勿上載個人患者資料。來源位元組已透過以下 SHA-256 檢查：

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

此 [資料準備指令碼](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) 會檢查此校驗碼、13 個來源
欄、有限數值、299 個資料列及目標計數 (203 個 0、96 個 1).
如下載的資料不同，必須調查原因，不可默默將其當作版本 1 接受。

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

它會寫入 239 個訓練資料列及 60 個留出資料列，並在每個 CSV 旁建立一個 `MLTable` 檔案，
`request.json` 以及 `data-manifest.json`。MLTable 用來描述如何讀取表格。
每個檔案都明確將 `DEATH_EVENT` 轉換為整數：CSV 文字不會
宣告欄位類型，而 Studio 會拒絕分類任務中推斷為小數的目標值。
此讀取指示不會改寫 CSV 值。
只有在你明確註冊資料時，SDK 才會上載該資料夾。

資料分割會在每個目標類別內使用種子 42，其中測試集有 19 個正例。
不要將該測試集用於模型選擇。準備好的 CSV 含有 11 個基線
預測變數及目標欄；兩者均不包括 `time`.

### 開啟筆記簿

從本課目錄執行 [教學筆記簿](notebook.ipynb) 。它會先使用合成輸入，僅用於測試要求格式，並非模擬臨床
證據。執行
參考筆記簿 [，它會明確尋找](solution/notebook.ipynb) 上層輔助程式及產物。 `solution`;
所有參考雲端開關預設為

。在符合以下 `False`條件之前，請保持停用。啟用雲端操作後，請勿使用「全部執行」。
2. 授權執行小型訓練

## 使用現有且已明確批准的 Azure ML 工作區。登入前，先確認訂用帳戶、

資源群組、區域、管理員批准的權限、CPU 配額及
金額預算。筆記簿不會建立工作區或
指派角色。只向管理員申請必要的工作區資料
作業、/計算資源及
（如有需要） (端點) 操作權限，而非整個訂用帳戶的 Owner 存取權。

獲得授權後，使用你電腦上的 Azure CLI 驗證身分，並選取
已批准的訂用帳戶。參考程式會使用 `AzureCliCredential` ，以
採用你刻意進行的登入，而不會嘗試其他不相關的認證。在本機 Shell 設定
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` 及
`AZUREML_TRAINING_SKU` 。這些識別碼是設定，
並非機密；切勿將權杖或認證放入筆記簿。

SKU 是經檢查區域可用性、記憶體、價格及配額後的刻意選擇。CPU 規格例如
僅為示例，並非 `Standard_DS3_v2` 容量保證或固定價格。
設定

| 課程預設值 | 原因 | 訓練節點 |
| --- | --- | --- |
| 最少 0 個、最多 1 個 | 將閒置訓練計算資源縮減至 0。 | 閒置縮減 |
| 120 秒 | 避免保留常開的最少節點。 | 試驗並行數 |
| 限制同時進行的訓練。 | 1 | AutoML 逾時 |
| 試驗逾時 / 5 分鐘 | 20 / 限制搜尋範圍；不保證能找到實用模型。 | 試驗次數 |
| 驗證摺數 / 只在訓練資料上進行小型搜尋及交叉驗證。 | 3 / 3 | 集成 |
| 可解釋性作業 / 初始時停用 | 避免主要逾時時間以外的額外工作。 | 筆記簿計算執行個體 |
| 不需要 | 在本機進行協調，而非租用另一部 VM。 | 線上部署 |
| 關閉 | 即使閒置，已佈建的推論資源仍可能產生費用。 | 逾時並非費用上限：佇列 |

佈建、儲存及清理都可能/延長所需時間。參考程式亦會在本機監察 30 分鐘後，取消尚未完成的訓練
作業。請在 Studio 監察 Cost Management 及
作業；中斷筆記簿連線並
不會 **取消遠端工作。** 3. 建立、檢查及追蹤作業

## 輔助程式會建立作業，但不會傳送到 Azure。先從小型物件開始：

參考程式會將準備好的資料夾註冊為明確指定版本的 MLTable，

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

然後將傳回的資產 ID 提供給此函式。它會使用分類、
及三折交叉驗證。AUC 衡量不同
`AUC_weighted` 閾值下的排序能力；它不是經校準的個人概率，也不代表獲得臨床批准。
亦請檢查各類別的召回率、混淆矩陣及群體限制。
父

作業狀態為 Completed 後，使用 Studio 的 **Models + child jobs** 檢查 **所選試驗。記錄其準確的子作業名稱，以及介乎 0 至 1 的有限主要指標** 值。不要根據留出測試結果作選擇。參考程式刻意要求你檢查該子作業，而非引入
第二個本機 AutoML
MLflow 執行環境。
在
Outputs + logs/中，確認

資料夾包含 **、模型簽章及其**, 。筆記簿會以明確的模型名稱及版本，註冊 `outputs/mlflow-model` 該資料夾，而非猜測的 pickle。
`MLmodel`之後，它會透過模型資產 API 下載已註冊的模型，並檢查 `conda.yaml`特徵簽章、相依檔案位置及檔案雜湊，而不會反序列化模型。這亦可避免
，因為該功能在某些 AutoML 執行中，內部會呼叫
不受支援的子作業擷取功能。
它會檢查所選作業是否為列於此父作業之下、且已完成的子作業。
部分 AutoML 子作業可透過 SDK 列出，但無法使用 `jobs.download()`擷取。參考程式會使用清單，而非該不受支援的
擷取方式。如果清單沒有列出環境，請從 Studio 複製所選作業已解析的
具版本
Environment
`jobs.get(child_name)`參照至
。不要以猜測的版本或
標籤代替。 **參考程式會在其登錄或目前工作區中查找該確切環境版本；格式正確但不存在的 ID 並不足夠。** 它會在 `REVIEWED_ENVIRONMENT_ID`.
中記錄已解析的環境 ID 及其來源沿革，並列出資料、 `latest` 父作業、子作業及模型 ID。請將環境

定義、產生的訓練程式碼及模型相依檔案，與執行證據一同保存。
不會聲稱手動檢查的環境參照是由 SDK 自動推斷得出。
參考程式拒絕覆寫現有的
。開始 `lineage.json`另一項執行前，先完成並確認清理，然後在證據目錄中以其執行 ID 保存該收據。切勿為了略過此檢查而移除尚未完成的收據；筆記簿工作階段失敗後，你可透過它找出資源。
AutoML 會選擇其受管理的訓練環境；在本機固定 SDK 版本並不會
固定遠端執行階段。不要以虛構的「latest」映像覆寫它。
如要嚴格重現訓練，請先檢查匯出的訓練程式碼及

已解析的環境，再建立獨立的命令作業。 `lineage.json`4. 選擇性受管理 HTTPS 推論及清理
參考程式會將已註冊的 MLflow
模型與
明確的評分配接器

以及已解析的訓練環境配對。對於這個 AutoML 範例，請使用相符的 Microsoft 精選
環境，並確認它支援匯出的模型及推論
伺服器。不要虛構映像標籤，亦不要在未經檢查的容器組建中
安裝套件。

## 這是文件記載的自訂評分途徑，並非自動產生無程式碼環境。

配接器會載入已驗證的模型一次，從模型簽章讀取其特徵名稱， `python_function` 驗證要求並傳回數值類別標籤。
[它不會安裝套件。僅提供訓練環境，並不能](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) 證明自動產生的推論容器會啟動。
請檢查
受管理端點的配額預留，
而不只是單一 VM 的核心數量。對於受 20% 執行個體預留規則限制的 SKU，
一個執行個體在向上取整後，需要預留兩個執行個體的配額。因此，一個四核心的

DS3_v2
在驗證時需要八個可用的系列核心，而非六個。請選擇符合執行階段記憶體需求及實際配額的
已批准 SKU；不要略過此檢查，也不要假設較小的執行個體一定可用。
部署前，輔助程式會重新檢查已下載產物的雜湊。傳送已準備好的
JSON 前，請檢查

模型簽章。產生的 [評分指令碼的](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
封套屬於
另一種 DS3_v2
合約。
如另行獲批提供服務的配額
及預算，請設定

並
啟用部署。受管理端點使用 Microsoft Entra 驗證、 `input_data` 一個執行個體及 HTTPS。呼叫端身分亦需要具備
適當的端點評分權限。請勿停用 TLS 驗證或 `Inputs` 列印 Bearer 權杖。筆記簿會驗證 HTTPS 評分 URI、呼叫 **指定的部署，並檢查每項輸入是否有一個 0** 或 1 的結果。它不會保證

特定標籤。缺少欄位的要求必須無法通過驗證；Azure 可能/直接傳回 HTTP 400 `AZUREML_SERVING_SKU` 或 422，亦可能傳回 HTTP 424，並在模型錯誤標頭中指出
422。驗證失敗不算成功的格式錯誤輸入測試。
(`aad_token`)部署失敗時，輔助程式會嘗試在清理前，將診斷記錄儲存在本機。
請將這些記錄保密。容器啟動失敗需要進行執行階段診斷，而非削弱驗證或假設原因是配額。
只使用一次留出標籤來報告準確率及各類別召回率，
並包括多數類別基線及小型測試集的大小。反覆根據此測試集/調整模型，會令它變成另一個驗證集。選擇性模型
解釋會增加額外工作量，而且解釋的是已擬合模型，而非因果關係。
即使執行失敗，也要執行參考程式明確確認的清理程序。它/只會刪除具有此執行專屬名稱及擁有權標籤的端點和訓練叢集。
400/刪除端點會移除其部署。確認刪除，並在 Studio 檢查是否仍有執行中的作業、節點及任何另行建立的計算
執行個體。模型
和資料資產、已上載的 Blob、登錄映像及記錄可能
仍然保留並產生費用。封存資產不代表刪除其儲存的

位元組。只有透過另行批准且專門針對該資源的清理程序，才可刪除整個資源群組，
而非透過此筆記簿。
Azure ML
工作區軟刪除

可能會保留中繼資料，並在刪除工作區後 14 天內保留其名稱。移除
資源群組並不代表名稱可以立即重用。對於另行
獲批可棄置的工作區，請在
移除
其資源群組之前，先檢查永久刪除/程序；切勿清除現有的
共用工作區以避開名稱
衝突。
Azure ML

工作區軟刪除 [可能會保留中繼資料，並在刪除工作區後 14 天內保留其名稱。移除](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
資源群組並不代表名稱可以立即重用。對於另行
獲批可棄置的工作區，請在
移除 **其資源群組之前，先檢查永久刪除** 程序；切勿清除現有的
共用工作區以避開名稱/衝突。
衝突。

## 整合各部分

你現時有兩種不同類型的證據：本機結構描述/API 檢查，以及，
只有在獲授權執行後才取得的即時服務結果。請分開記錄。
請一併保存來源雜湊、衍生的資料分割雜湊、確切資產/環境/工作 ID、
指標、模型簽章、回應格式及清理收據。

2026 年 12 月 11 日，隔離的傳統 Azure ML 檢查完成了資料註冊、
全部三次有界 AutoML 試驗、模型註冊，以及五個已下載模型檔案的
驗證。明確的評分配接器部署在 DS2_v2
已解析的 Microsoft 策劃環境執行個體上，並透過經驗證的 HTTPS 端點傳回 60 個
數值預測。

保留測試準確率為 **70%**, 相比之下， **68.3%** 多數類別
基準為。死亡類別召回率僅為 **36.8%**; 非死亡類別召回率則為
**85.4%**. 訓練交叉驗證 AUC **0.7738** 是另一項不同的指標，
而且使用不同資料列。這些小型群組結果並非臨床驗證。

首次格式錯誤要求檢查揭示了 SDK 錯誤解析失效，因為
配接器傳回的是錯誤字串，而非包含 code 和
message 的物件。修正後，有界的即時後續測試驗證了 SDK
呼叫及直接經驗證的 HTTPS。對有效輸入，兩者都傳回相同的 60 個預測。
缺少欄位和超大整數要求各自傳回
HTTP 424，模型狀態為 400，並附有結構化 `InvalidRequest` 錯誤。在此，
424 表示模型拒絕了輸入；這些是預期的拒絕
檢查，並非成功預測或驗證失敗。

後續測試重用了已驗證的模型和確切的預先建置環境，沒有
重新訓練；其評分來源雜湊亦與已發佈的配接器相符。
端點及專用工作區已移除，並獨立驗證資源群組已不存在。
較早前的容器啟動及服務配額失敗
仍是真實的歷史失敗，而非預期的負面測試。

其後，另一個完整的瀏覽器操作流程建立了有版本的訓練
資產，完成一個透過 Studio 提交的有界工作，並檢視其指標、
混淆矩陣、五個 MLflow 檔案及執行階段中繼資料。勝出的
VotingEnsemble 透過 Studio 註冊。其交叉驗證 AUC 為
**0.7644**; 不要將該次執行與上文評估的 SDK 訓練模型混為一談。
請參閱 [第 18 課的操作流程](../18-Low-Code/README.md#putting-it-together)
了解 UI 設定及結果解讀。

進階端點精靈提供 Entra 驗證及自訂評分選項，
但其策劃環境選擇器沒有列出模型已解析的版本。
有版本的登錄頁面仍可存取。獲批准的 SDK 後備方案
部署了該確切環境和未經修改的配接器，並配合
透過 Studio 註冊的模型。SDK 呼叫及經驗證的 HTTPS 再次傳回
60 個相符的預測，而兩種輸入格式錯誤的情況均傳回 HTTP 424，並附有
模型狀態 400 和 `InvalidRequest`.

對於這個透過 Studio 訓練的模型，保留測試準確率為 **71.67%** ，而
相同的 **68.33%** 基準為。死亡類別召回率為 **26.32%** ，而非死亡類別召回率
則為 **92.68%**. 準確率較高，並不代表對
死亡類別的識別能力較佳。這些結果屬於獨立的 VotingEnsemble 執行，
而非較早前以 SDK 訓練的 RandomForest。沒有根據所收集的類別標籤
計算保留測試 AUC。

原生 Studio 的 <strong>測試</strong> 索引標籤在部署完成後出現。其
由使用者觸發的單列要求顯示 **Failed to test model: Network Error**,
儘管同一個要求透過經驗證的 HTTPS 成功。因而無法驗證瀏覽器
推論；服務成功並不能抹去 UI
失敗。不要悄悄轉換執行階段、停用驗證或削弱
瀏覽器保護措施。請保留每次執行的限定範圍清理收據；最終
雲端帳單尚未驗證。

## 實踐時間

完成 [作業](assignment.md)。如無法使用 Azure，請提交本機
檢查及經審閱的工作規格，並明確標示受阻的即時步驟。
這是有用的證據，但不代表已部署模型。

請將你對分類及評估的解釋，與 Microsoft 的
[初學者 ML 分類課程](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
作比較。這些補充的傳統機器學習資料不能取代 Azure ML 平台。

如果你之後想建立生成式 AI 應用程式，Microsoft 的
[生成式 AI 初學者課程](https://github.com/microsoft/generative-ai-for-beginners)
是可選的獨立學習路徑。當中的模型及應用程式工作流程
並不能取代本課的傳統 Azure ML SDK v2 實驗。

## 解決方案操作流程

這份 [參考筆記本](solution/notebook.ipynb) 將準備、訓練、
選擇、/註冊、部署及清理分開處理。啟用每個階段前，請先閱讀說明儲存格。
輔助程式與引導式筆記本共用，因此
兩者的酬載結構描述及安全工作設定不會各自偏離。

預期的本機結果為 239/筆訓練資料、60/筆測試資料，且沒有目標/後續欄位
出現在要求中，離線測試亦全部通過。即時勝出模型、指標及預測
標籤取決於執行情況；必須如實報告失敗及無法取得的配額。

## 知識測驗

1. 為甚麼排除 `time` 可以減少預測時的資料洩漏，卻不能證明臨床有效性？
2. 當最低節點數為零的訓練叢集閒置後，仍可能產生哪些費用？

## 本章回顧

你已將資料合約連繫到有界、具版本管理的 AutoML 工作流程，並了解
本機證據的界限。下一課第 20 課會探討如何質疑
真實世界應用程式中的證據。

[課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## 來源及版本檢視

於 2026 年 12 月 11 日檢視：

- [Azure ML 發行記錄](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) 及 [Azure Identity 發行記錄](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md)：上方列出目前穩定的用戶端版本；尚未發行的項目並非安裝目標。
- [PyYAML 發行版本](https://github.com/yaml/pyyaml/releases)：已固定版本的解析器會讀取匯出的模型中繼資料，並使用 `safe_load`；此設定檔並非完整的遞移相依項目鎖定檔。
- [使用 SDK v2 設定 AutoML](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2)：MLTable、分類及限制。
- [官方表格 AutoML 範例](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing)：子工作及產生的成品；其資料集與我們的不同。
- [MLflow 託管端點指南](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2)：已註冊模型、無程式碼及明確自訂評分，以及 `input_data`.
- [端點驗證](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) 及 [工作區權限](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [SDK v1 支援通知](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1)：支援已於 2026 年 6 月 30 日結束；這不代表所有現有 v1 工作都已停止執行。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->