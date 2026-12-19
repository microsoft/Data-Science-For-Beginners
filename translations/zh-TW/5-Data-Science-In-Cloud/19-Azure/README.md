# 雲端資料科學：Azure Machine Learning SDK v2

## 簡介

在第 18 課中，你使用 Azure Machine Learning Studio 描述一項訓練
實驗。在此處，你會使用 Python 描述相同的傳統表格式分類工作。平台仍是
，而且仍是 **Azure Machine Learning**, ，不是另一個 AI
服務。

從本機開始：你可以驗證資料並建構 SDK 物件，無須登入
或花費任何費用。訓練和選用部署是分開且明確
授權的步驟。 **離線檢查無法證明雲端作業或端點
可正常運作.**

[課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## 學習目標

你將把生命週期中的擷取、分析和維護階段連結至
具版本的 Azure ML 資產。版本是具名快照，可讓你
識別哪些輸入產生了某個結果。

課程結束時，你將能準備避免資料洩漏的資料分割、描述受限的 AutoML
作業，追蹤資料/作業、/環境、/模型的世系，並說明如何測試和
移除選用的已驗證受控端點。

## 概念基礎

目標 `DEATH_EVENT` 代表 **追蹤期間心臟衰竭患者死亡
的情形**. 這不代表心臟病發作或心臟衰竭的發病。這份
小型歷史資料集僅供教育用途，不可用於診斷、分級或治療。
其追蹤期間各異，且族群經過篩選，因此限制了泛化能力。

我們不納入 `time` (追蹤期間) 作為預測因子，因為在
所提議的基準預測時間點，這項資訊尚不可得。移除它並不會讓這項練習
成為經驗證的臨床模型。請參閱 [第 18 課](../18-Low-Code/README.md) 以了解
特徵的意義、來源歸屬，以及相符的 Studio 設定。

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. 準備本機環境

請使用課程的 Python 環境執行筆記本。將額外的
[雲端設定檔](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) 安裝至隔離的環境，而非安裝至執行正式環境應用程式的
環境。Python 3.10–3.13 符合這些用戶端套件需求；遠端受控的 AutoML 訓練環境
則是另一個環境。
在

2026 年 12 月 11 日 <strong>確認的穩定公開版本</strong> 為
`azure-ai-ml==1.35.2` 和 `azure-identity==1.27.1`。「SDK v2」指的是 API 世代；
該套件的 `1.x` 版本並 <strong>不會</strong> 使它變成 SDK v1。此處不使用已淘汰的
`azureml.core`/`azureml-sdk` 路徑。請勿將其 `AutoMLConfig`,
`AciWebservice` 或 `Model.deploy` 範例複製到這本筆記本中。

在 `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

這些測試會在封鎖網路連線的情況下，建構並序列化實際的 SDK 實體。
它們也會拒絕格式錯誤的評分輸入。它們不會進行驗證、提交
作業或驗證服務權限。

### 取得並準備資料

下載 [UCI Heart Failure Clinical Records ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
並解壓縮 `heart_failure_clinical_records_dataset.csv` 至 `artifacts/source`.
或者，從 [課程的 Kaggle 鏡像](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
取得相同的位元組。請勿上傳個人病患資料。來源位元組已使用此 SHA-256 檢查：

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

此 [資料準備指令碼](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) 會檢查此檢查碼、13 個來源
欄位、有限數值、299 列和目標計數 (203 個 0、96 個 1).
若下載內容不同，必須進行調查，不可默默將其視為第 1 版。

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

此指令碼會寫入 239 列訓練資料和 60 列保留測試資料，並在每個 CSV 旁建立 `MLTable` 檔案，
`request.json` 以及 `data-manifest.json`。MLTable 說明如何讀取表格。
每個檔案都明確將 `DEATH_EVENT` 轉換為整數：CSV 文字不會
宣告欄位型別，而 Studio 會拒絕分類工作中推斷出的十進位目標值。
這項讀取指示不會改寫 CSV 值。
只有在你明確註冊資料時，SDK 才會上傳資料夾。

此分割會在每個目標類別內使用種子 42，其中測試資料有 19 個正例。
請勿將該測試集用於模型選擇。準備好的 CSV 含有 11 個基準
預測因子和目標；兩者皆不含 `time`.

### 開啟筆記本

從此課程目錄執行 [引導式筆記本](notebook.ipynb) 。它一開始會使用合成輸入，僅用來測試請求格式，並非模擬臨床
證據。請從
執行 [參考筆記本](solution/notebook.ipynb) ； `solution`;
它會明確定位父項輔助程式和產物。

所有參考筆記本中的雲端切換開關預設為 `False`。在符合以下門檻前，請保持停用。啟用雲端作業後，請勿使用「全部執行」。
3. 授權小型訓練執行

## 使用現有且明確核准的 Azure ML 工作區。登入前，請確認其訂用帳戶、

資源群組、區域、管理員核准的權限、CPU 配額和
金額預算。筆記本不會建立工作區或
指派角色。請只向管理員要求所需的工作區資料
作業、/運算，以及
（如有需要） (端點作業權限，而非訂用帳戶範圍的擁有者存取權。) 獲得授權後，請在自己的電腦上使用 Azure CLI 驗證，並選取

已核准的訂用帳戶。參考範例使用
，讓它 `AzureCliCredential` 使用你明確執行的登入，而非嘗試無關的認證。請在本機殼層設定
和
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` 。這些識別碼是組態，
`AZUREML_TRAINING_SKU` 不是祕密；切勿將權杖或認證放入筆記本。
SKU 是在確認區域可用性、記憶體、

價格和配額後所做的審慎選擇。CPU 規格例如
只是一個範例，並非 `Standard_DS3_v2` 容量保證或固定價格。
設定

| 課程預設值 | 原因 | 訓練節點 |
| --- | --- | --- |
| 最低 0、最高 1 | 讓閒置的訓練運算資源縮減至零。 | 閒置縮減時間 |
| 120 秒 | 避免保留常駐的最低節點數。 | 試驗並行數 |
| 限制同時進行的訓練。 | 1 | AutoML 逾時 |
| 試驗逾時 / 5 分鐘 | 20 / 限制搜尋範圍；不保證能找到有用的模型。 | 試驗次數 |
| 驗證摺數 / 使用訓練資料執行含交叉驗證的小型搜尋。 | 3 / 3 | 集成 |
| 可解釋性作業 / 初始停用 | 避免在主要逾時範圍外執行額外工作。 | 筆記本運算執行個體 |
| 不需要 | 在本機進行協調，而非租用另一部 VM。 | 線上部署 |
| 關閉 | 即使閒置，佈建的推論資源仍可能產生費用。 | 逾時不等於金額上限：佇列、 |

佈建、儲存和清除作業可能會/延長經過時間。參考範例也會在本機監控 30 分鐘後，取消尚未完成的訓練
作業。請在 Studio 中監控成本管理和
作業；中斷筆記本連線並
不會 **取消遠端工作。** 4. 建置、檢查並追蹤作業

## 輔助程式會在不向 Azure 傳送內容的情況下建置作業。先從小型物件開始：

參考範例會將準備好的資料夾註冊為明確指定版本的 MLTable，

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

然後將傳回的資產 ID 提供給此函式。它會使用分類、
以及三摺交叉驗證。AUC 衡量不同
`AUC_weighted` 閾值下的排序表現；它不是經校準的個人機率，也不代表臨床核准。
也請檢查各類別的召回率、混淆矩陣和族群限制。
在父項作業

完成 **後，使用 Studio 中的** 模型 + 子作業 <strong>檢查</strong> 選取的試驗。記錄其確切子作業名稱，以及介於 0 和 1 之間的有限主要指標。
請勿根據保留測試結果來選擇模型。參考範例
刻意要求你檢閱該子作業，而非另外引入
第二個本機 AutoML
MLflow 執行階段。/在

輸出 + 記錄 <strong>中確認</strong>, 資料夾包含 `outputs/mlflow-model` 、模型簽章及其
`MLmodel`。筆記本會使用明確的模型名稱和版本註冊該資料夾， `conda.yaml`而非猜測的 pickle 檔案。
接著，它會透過模型資產 API 下載已註冊的模型，並檢查
特徵簽章、相依性檔案位置和檔案雜湊，而不解除封裝模型。這也可避免
，因為該函式內部會呼叫
某些 AutoML 執行不支援的子作業擷取功能。 `jobs.download()`它會檢查所選作業是否為此父項作業下列出的已完成子作業。
某些 AutoML 子作業可透過 SDK 列出，但無法使用
擷取。參考範例使用列出功能，而不使用該不受支援的
擷取功能。如果清單未列出環境，請從 Studio 複製所選作業解析出的具版本
`jobs.get(child_name)`環境
參照，並放入
。請勿以猜測的版本或 **標籤取代。** 參考範例會在其登錄或目前工作區中查詢該確切環境版本；格式正確但不存在的 ID 並不足夠。 `REVIEWED_ENVIRONMENT_ID`.
它會將解析出的環境 ID 及其來源資訊，連同資料、 `latest` 父項作業、子作業和模型 ID 一起記錄在

中。請將環境
定義、產生的訓練程式碼和模型相依性檔案與執行證據一併保存。
這裡不會宣稱環境參照是由 SDK 自動推斷而得，而是經過人工審查。
參考範例拒絕覆寫現有的 `lineage.json`。開始
另一次執行之前，請先完成並確認清除作業，然後將清除收據依其執行
ID 保存在證據目錄中。切勿為了略過此檢查而移除尚未完成的收據；
發生筆記本工作階段失敗時，這是尋找資源的依據。

AutoML 會選擇其受控訓練環境；在本機釘選 SDK 並不會 `lineage.json`釘選該遠端執行階段。請勿以自創的「latest」映像覆寫它。
若要嚴格重現訓練，請先檢閱匯出的訓練程式碼和
解析出的環境，再建置另一個命令作業。
4. 選用的受控 HTTPS 推論與清除

參考範例將已註冊的 MLflow
模型與
明確的評分介接器
以及解析出的訓練環境配對。此 AutoML 範例請使用相符的 Microsoft 精選

## 環境，並確認它支援匯出的模型和推論伺服器。請勿自行編造映像標籤，或將套件安裝到未經審查的

容器建置中。 `python_function` 這是文件所述的自訂評分途徑，不會自動產生無程式碼環境。
[介接器會載入已驗證的模型一次，從模型簽章讀取其特徵名稱、](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) 驗證請求並傳回數值類別標籤。
它不會安裝套件。僅提供訓練環境，並不能
證明自動產生的推論容器會啟動。
請檢查
受控端點配額預留

而不只是單一 VM 的核心數。對於受 20% 執行個體預留限制的 SKU，
一個執行個體在無條件進位後需要兩個執行個體的配額。四核心
的 DS3_v2 因此在驗證時需要八個可用的系列核心，而不是六個。請選擇
符合執行階段記憶體需求和實際配額的核准 SKU；
請勿略過此檢查，也不要假設較小的執行個體一定能運作。

輔助程式會在部署前重新檢查下載產物的雜湊。傳送準備好的 [JSON 前，請檢查模型簽章。產生的](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
評分指令碼
所用的封套是 DS3_v2
不同的
契約。
取得另外核准的服務配額

和預算後，請設定
並 `input_data` 啟用部署。受控端點使用 Microsoft Entra 驗證
、單一執行個體和 HTTPS。呼叫端身分也需要 `Inputs` 適當的端點評分權限。請勿停用 TLS 驗證或 **列印持有人權杖。筆記本會驗證 HTTPS 評分 URI、呼叫** 指定的部署，並檢查每筆輸入都有一個 0

或 1 結果。它不會承諾/特定標籤。缺少欄位的請求必須驗證失敗；Azure 可能 `AZUREML_SERVING_SKU` 直接傳回 HTTP 400
或 422，也可能傳回 HTTP 424，並在模型錯誤標頭中指出
(`aad_token`)422。驗證失敗不算是成功的格式錯誤輸入測試。
部署失敗時，輔助程式會嘗試在清除前將診斷記錄儲存至本機。
請妥善保密。容器啟動失敗需要執行階段診斷；不應降低驗證要求，
也不應逕自認定原因是配額。/只使用一次保留測試標籤來回報準確率和各類別召回率，
並納入多數類別基準和小型測試集的規模。反覆根據此測試集
調整模型會讓它變成另一個驗證集。選用的模型/解釋會耗用額外資源，且解釋的是擬合後的模型，而非因果關係。
400/即使發生失敗，也請執行參考範例中明確確認的清除作業。它
只會刪除使用此執行唯一名稱和擁有權標記的端點與訓練叢集。
刪除端點會移除其部署。請確認刪除完成，並在 Studio 中檢查執行中的作業、節點，以及任何另行建立的運算
執行個體。模型、

資料資產、已上傳的 Blob、登錄映像和記錄可能
仍然存在並產生費用。封存資產並不會刪除其儲存的
位元組。只有透過另行核准的專用資源清除程序，才能刪除整個資源群組；
請勿使用此筆記本執行此操作。

Azure ML
工作區的虛刪除
可能會保留中繼資料，並在刪除工作區後保留其名稱 14 天。移除
資源群組不代表名稱可立即重複使用。對於另行
獲准使用的暫時性工作區，請在/移除
其資源群組前，先檢閱永久刪除作業；絕不可清除現有的
共用工作區來避開名稱
衝突。

Azure ML [工作區虛刪除](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
可能會保留中繼資料，並在刪除工作區後保留其名稱 14 天。移除
資源群組不代表名稱可立即重複使用。對於另行
獲准使用的暫時性工作區，請在 <strong>永久刪除前</strong> 移除
其資源群組；絕不可清除現有的/共用工作區來避開名稱
衝突。

## 整合成果

現在已有兩種不同類型的證據：本機結構描述/API 檢查，以及
僅在獲授權執行後取得的即時服務結果。請分開記錄。
將來源雜湊、衍生的分割雜湊、確切資產/環境/作業 ID、
指標、模型簽章、回應形狀及清理收據一併保存。

2026 年 12 月 11 日，隔離的傳統 Azure ML 檢查完成了資料註冊、
所有三個有界限的 AutoML 試驗、模型註冊，以及五個
已下載模型檔案的驗證。明確的評分介接器部署在 DS2_v2
已解析的 Microsoft 精選環境所在的執行個體上，並透過經驗證的 HTTPS 端點傳回 60 筆
數值預測。

保留集準確率為 **70%**, 相較於 **68.3%** 多數類別
基準的 68.3%。死亡類別召回率僅為 **36.8%**; 36.8%；非死亡類別召回率為
**85.4%**. 85.4%。訓練交叉驗證 AUC **0.7738** 為 0.7738，是不同的指標
，而且使用不同的資料列。這些小型群體的結果並非臨床驗證。

第一次格式錯誤的請求檢查揭露了 SDK 錯誤解析失敗，原因是
介接器傳回錯誤字串，而非包含 code 和
message 的物件。修正後，有界限的即時後續測試驗證了 SDK
呼叫和直接的已驗證 HTTPS。兩者對有效輸入都傳回相同的 60 筆預測
。缺少欄位和超大整數請求各自傳回
HTTP 424，模型狀態為 400，並附有結構化的 `InvalidRequest` 錯誤。在此，
424 表示模型拒絕了輸入；這些是預期的拒絕
檢查，不是成功的預測，也不是驗證失敗。

後續測試重複使用已驗證的模型和確切的預先建置環境，沒有
重新訓練，而且其評分來源雜湊與已發布的介接器相符。
端點和專用工作區已移除，且另行確認了資源群組不存在。
先前的容器啟動和服務配額失敗
仍是真實的歷史失敗，而非預期的負向測試。

之後另行完成了完整的瀏覽器操作流程，建立了版本化的訓練
資產，完成一項有界限、透過 Studio 提交的作業，並檢視其指標、
混淆矩陣、五個 MLflow 檔案和執行階段中繼資料。其勝出模型
VotingEnsemble 透過 Studio 註冊。其交叉驗證 AUC 為
**0.7644**; 0.7644；請勿將該次執行與上方評估的 SDK 訓練模型混淆。
請參閱 [第 18 課的操作流程](../18-Low-Code/README.md#putting-it-together)
，了解 UI 設定和解讀方式。

進階端點精靈提供 Entra 驗證和自訂評分功能，
但其精選環境選取器沒有列出模型已解析的版本。
仍可存取具版本的登錄頁面。經核准的 SDK 備援方案
使用該確切環境和未變更的介接器，部署
透過 Studio 註冊的模型。SDK 呼叫和已驗證 HTTPS 再次傳回
60 筆相符的預測，且兩種格式錯誤的輸入案例都傳回 HTTP 424，
模型狀態為 400，並附有 `InvalidRequest`.

對於這個透過 Studio 訓練的模型，保留集準確率為 **71.67%** ，而
相同 **68.33%** 基準為 26.32%。死亡類別召回率為 **26.32%** ；非死亡類別
召回率為 92.68%。 **92.68%**. 準確率較高不代表對死亡類別的辨識能力較佳。
這些結果屬於另一個 VotingEnsemble 執行，而非先前透過 SDK 訓練的 RandomForest。
沒有根據所收集的類別標籤計算保留集 AUC。
」

原生 Studio <strong>測試</strong> 索引標籤在部署完成後出現。其
由使用者觸發的單列請求顯示 **「測試模型失敗：網路錯誤」**,
，但同一請求透過已驗證的 HTTPS 成功。瀏覽器
推論因此未經驗證；服務成功並不能消除 UI
失敗。請勿悄悄切換執行階段、停用驗證或降低
瀏覽器防護。每次執行都要保留範圍限定的清理收據；最終
雲端費用尚未確認。

## 練習時間

完成這份 [作業](assignment.md)。若無法存取 Azure，請提交本機
檢查結果和經審閱的作業規格，並明確標示受阻的即時步驟。
這是有用的證據，但不能宣稱已部署模型。

請將你對分類和評估的說明，與 Microsoft 的
[《ML for Beginners》分類課程](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
進行比較。這份補充的傳統機器學習教材並不能取代 Azure ML 平台。

如果你之後想要建置生成式 AI 應用程式，Microsoft 的
[《Generative AI for Beginners》](https://github.com/microsoft/generative-ai-for-beginners)
是選修的獨立學習路徑。其模型和應用程式工作流程
並不能取代本課的傳統 Azure ML SDK v2 實驗。

## 解答操作流程

這份 [參考筆記本](solution/notebook.ipynb) 將準備、訓練、
選取、/註冊、部署和清理分開處理。啟用每個階段之前，請先閱讀說明儲存格。
輔助程式與引導式筆記本共用，因此
兩者的承載資料結構描述和安全作業設定不會各自分歧。

預期的本機結果為 239 筆/訓練資料、60 筆/測試資料，且沒有目標/後續欄位
的請求，以及通過的離線測試。即時執行的勝出模型、指標和預測
標籤會因執行而異；必須回報失敗和無法取得配額的情況。

## 知識測驗

1. 為什麼排除 `time` 可以減少預測時的資料洩漏，卻無法證明臨床有效性？
2. 訓練叢集閒置後，將最低節點數設為零仍可能產生哪些費用？

## 本章回顧

你已將資料合約連結至有界限、具版本的 AutoML 工作流程，並了解
本機證據的界線。接下來，第 20 課將探討如何檢視
真實應用程式中的證據。

[課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## 來源與版本檢視

檢視日期：2026 年 12 月 11 日：

- [Azure ML 發行歷程](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) 和 [Azure Identity 發行歷程](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md)：上述為目前穩定版用戶端的固定版本；尚未發行的項目並非安裝目標。
- [PyYAML 發行版本](https://github.com/yaml/pyyaml/releases)：固定版本的剖析器會讀取匯出的模型中繼資料，並使用 `safe_load`；此設定檔並非完整的傳遞相依項目鎖定檔。
- [使用 SDK v2 設定 AutoML](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2)：MLTable、分類和限制。
- [官方表格 AutoML 範例](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing)：子作業和產生的成品；其資料集與我們的不同。
- [MLflow 受控端點指南](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2)：已註冊模型、免程式碼和明確的自訂評分，以及 `input_data`.
- [端點驗證](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) 和 [工作區權限](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [SDK v1 支援公告](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1)：支援已於 2026 年 6 月 30 日結束；這不表示所有現有的 v1 作業都已停止執行。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->