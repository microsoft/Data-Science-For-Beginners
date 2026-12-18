# 雲端資料科學：低程式碼/無程式碼方式

## 簡介

你已練習擷取、分析和傳達資料。現在，請將這些
相同的決策應用於 **Azure Machine Learning Studio** 以設定傳統的
表格式 AutoML 實驗。AutoML 會嘗試不同的演算法和設定；你仍須
判斷資料、目標及評估是否恰當。

本機準備工作毋須 Azure 帳戶即可完成。訓練和
可選的部署會使用付費資源，並需要明確授權。
資料建立、有限度訓練、結果檢視及模型註冊，
均已在完整瀏覽器中檢查。可選的服務功能已通過 SDK 和 HTTPS 檢查，
但瀏覽器的「測試」面板回報網絡錯誤。以下的部署及
驗證記錄說明了這個限制。介面標籤可能有所不同；請參閱
連結的官方指南，並記錄差異，不要在付費操作中
靠猜測行事。

[課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## 學習目標

你將能描述分類問題、檢視有版本管理的資料資產、
設定小型 AutoML 搜尋，並解讀其驗證結果。這些
技能亦適用於第 19 課在同一平台上的 Python SDK v2 工作流程。

你亦會學習區分訓練和可選的推論，並保留
清理記錄。成功執行介面操作，並不代表模型對其目標群體
安全或有用。

## 概念基礎

一個 <strong>實驗</strong> 會將相關的訓練工作分組。一個 <strong>工作</strong> 是一次特定的執行，
而其 <strong>子工作</strong> 則是用來測試不同模型的試驗。一個 **資料
資產** 會為資料集命名並標示版本，方便你日後追蹤輸入資料。

我們的例子使用歷史性的 Heart Failure Clinical Records 資料集。
`DEATH_EVENT` 是曾患心臟
衰竭的患者在隨訪期間死亡，而非心臟病發作，也不是新發心臟衰竭。這只是學習
練習，並非醫療預測服務。隨訪期間各有不同，
樣本群體較小，而二元分類練習不能取代生存
分析或臨床驗證。

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. 了解及準備資料

首先，想想作出預測時可以取得哪些資料。就這個
練習而言，我們會使用基線測量值，並排除隨訪期間 `time`.
納入只有在稍後才會得知的測量值，便會造成 **預測時點
資料洩漏**: 這可能令驗證結果看起來更好，卻無助於實際預測。

原始 CSV 有以下 13 欄。將數值二元欄保留為 0/1;
不要在訓練和推論之間任意將其轉換為字串或布林 JSON 值。
。

| 欄位 | 含義 / 單位 |
| --- | --- |
| `age` | 年齡（年） |
| `anaemia` | 紅血球或血紅蛋白減少，編碼為 0/1 |
| `creatinine_phosphokinase` | CPK 酵素水平，微克/來源說明中的 L |
| `diabetes` | 糖尿病指示值，0/1 |
| `ejection_fraction` | 每次收縮時流出心臟的血液百分比 |
| `high_blood_pressure` | 高血壓指示值，0/1 |
| `platelets` | 血小板，千個血小板/來源說明中的毫升 |
| `serum_creatinine` | 血清肌酸酐，毫克/分升 |
| `serum_sodium` | 血清鈉，毫當量/升 |
| `sex` | 來源的二元性別編碼；不要據此推斷完整的性別定義 |
| `smoking` | 吸煙指示值，0/1 |
| `time` | 隨訪期間（天）；從基線預測因子中排除 |
| `DEATH_EVENT` | 隨訪期間死亡，0/1；目標，絕不可作為輸入特徵 |

使用 [UCI 資料集](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([下載 ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
「 [Kaggle 鏡像](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
」僅在 CSV 符合以下檢查碼時，才可作為替代來源。
保留 [CC BY 4.0 署名](https://creativecommons.org/licenses/by/4.0/)
並引用來源：Chicco 和 Jurman (2020), *機器學習可以只根據血清肌酸酐和射血
分數，預測心臟衰竭患者的
生存情況*. 原始臨床群體的資料載於連結的
資料集文件中。論文標題並不代表臨床認可。

經檢查的來源包含 **299 行、203 個目標值為零及 96 個目標值為一**. 其 CSV
SHA-256 為：

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

使用 [第 19 課的本機準備指示](../19-Azure/README.md#acquire-and-prepare-the-data)
以取得準確的 239 行訓練/資料和 60 行測試資料拆分。執行這個小型本機
輔助程式是本低程式碼課程的可選準備工作，並非 Azure SDK 訓練。
講師可以向偏好完全使用介面的學員提供已準備好的資料夾和資訊清單。
不要在未經核實的情況下
悄悄換用其他資料集。

只上載 `artifacts/train` 資料夾。當中包含 `records.csv`，有 11 個
基線預測因子以及 `DEATH_EVENT`，還有一個 `MLTable` 檔案。 `MLTable` 是一個小型
文字檔，提供讀取指示：其中列出 CSV 檔名及其分隔符號、
編碼、標題列，以及 `DEATH_EVENT`的整數類型。CSV 文字本身不會記錄
欄位類型。若未明確轉換為整數，Studio 可能會推斷出小數
標籤，並在分類時拒絕使用，即使每個值都是 0 或 1。
Studio 的 **表格 (mltable)** 工作流程要求資料旁邊必須有此檔案；
單獨上載 CSV 並不足夠。

請確認此資料夾只包含這兩個檔案，並且 `time` 已從 CSV
中移除。保留 `artifacts/test/records.csv` 及 `request.json` 在本機
以供最終評估。測試資料中有 19 個正例。不要上載整個
artifacts 資料夾，否則會混入訓練和測試資料列。

## 2. 設定小型 Studio 實驗

進入 Studio 前，請先確認已有工作區、訂閱/資源
群組、區域、管理員核准的權限、CPU 配額、金錢預算
及清理負責人。不要只為繞過權限錯誤而建立工作區或申請廣泛的擁有者角色。
訂閱方案或抵免額並不
保證這項實驗免費。

登入 [Azure Machine Learning Studio](https://ml.azure.com) 但須先取得
批准。 [官方無程式碼教學](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
介紹建立工作畫面的操作，但使用了 <strong>不同的資料集</strong>. 該頁面的部分
部署範例仍介紹 ACI/停用驗證的
服務； <strong>此處不要使用那些設定</strong>. 我們的可選部署改用
目前的受控 MLflow 端點指南。

請使用完整瀏覽器進行互動式登入，並在其中完成任何 Windows Hello、
安全金鑰或多重驗證提示。請檢查 <strong>設定檔</strong> 和 **切換
目錄** 確保瀏覽器使用已核准的帳戶、目錄和訂閱。
Azure CLI 驗證是獨立的：CLI 工作階段正常，並不能確認
Studio 正在使用哪個帳戶。

1. 選取已核准的工作區。前往 **製作 → 自動化 ML → 新增
   自動化 ML 工作<strong>. 經檢查的精靈會將設定分組為 </strong>訓練
   方法<strong>, </strong>基本設定<strong>, </strong>任務類型與資料<strong>, </strong>任務設定**,
   <strong>運算</strong> 及 <strong>檢閱</strong>. 如系統要求選擇方法，請選擇自動化訓練。
2. 在 <strong>基本設定</strong>, 中，輸入實驗名稱，例如 `heart-failure-education`
   並為工作指定一個獨特名稱，然後記錄下來。
3. 在 <strong>任務類型與資料</strong>, 之下，選擇 <strong>分類</strong>. 如要建立新資產，
   請選擇 <strong>建立</strong> 並命名為 `heart-failure-baseline-studio`。如果該名稱
   已存在，請保持工作精靈開啟，並在另一個瀏覽器分頁開啟工作區的 <strong>資料</strong>
   清單。選取現有資產並選擇
   <strong>新增版本</strong> 而非建立同名副本。無論採用哪種流程，請保留
   **表格 (mltable)** 作為其類型，然後選擇 <strong>從本機檔案</strong>.
4. 選取已核准的資料存放區，然後選擇 <strong>上載資料夾</strong> 並且只選取
   `artifacts/train`。其 `MLTable` 必須參照 `./records.csv` ，使用逗號
   分隔符號、UTF-8 編碼、首列標題，並將
   `DEATH_EVENT`轉換為整數；準備輔助程式會寫入這些設定。確認兩個
   檔案均已完成上載，並且
   **「若已存在則覆寫」** 保持關閉。此流程使用 `MLTable`
   讀取指示，而不是另外的 CSV 格式畫面。
5. 檢閱並建立資產。新資產會從版本 `1`開始；修正
   則會建立新版本。記錄其類型、ID 和版本。返回工作
   精靈， <strong>重新整理</strong> 資料清單，並再次明確選取資產：
   單純重新整理可能仍保留之前的選取項目。不要覆寫
   較早版本所依據的檔案。使用不同名稱可避免與第 19 課的
   `heart-failure-baseline-train:1` MLTable 混淆。檢查來源檔案有 239 行
   和 12 個數值欄位，包含兩個目標類別且沒有 `time`，並檢查
   Studio 在訓練前讀取的欄位。
6. 選取 `DEATH_EVENT` 作為目標，並確認 Studio 顯示的是整數
   類型，而非 <strong>小數</strong>. 選擇 **AUCWeighted** 作為主要指標
   (SDK 拼法： `AUC_weighted`)。選取 **k 折交叉驗證** 並將
   <strong>交叉驗證次數</strong> 設為 **3**. 更改資料選取項目可能會
   重設此欄位，因此提交前請再次檢查。將 <strong>測試資料</strong> 設為
   <strong>無</strong>; 不要使用保留的測試檔案來選取模型。
7. 開啟 <strong>檢視其他組態設定</strong>. 清除 **解釋最佳
   模型<strong> 並 </strong>啟用集成堆疊<strong>. 關閉 </strong>使用所有支援的
   模型<strong>, 然後在 </strong>允許的模型<strong> 之下選取 </strong>LogisticRegression** 及
   **RandomForest**. 將可選的 <strong>正類標籤</strong> 留空以便
   自動選取。這是模型設定，並非登入欄位：關閉
   密碼管理員建議，並移除任何自動填入的帳戶資料。
   儲存這些設定。如果介面
   提供封鎖清單，也請記錄同等設定。
8. 展開 <strong>限制</strong>. 將 <strong>試驗次數上限</strong> 設為 **3**, <strong>並行試驗次數上限</strong>
   設為 **1**, <strong>節點數上限</strong> 設為 **1**, **實驗逾時 (分鐘)** 設為 **20**
   及 **反覆項目逾時 (分鐘)** 設為 **15**. 經檢查的 Studio 介面
   不接受少於 15 分鐘的反覆項目逾時；不要把 SDK 範例的
   五分鐘限制填入此欄位。繼續前請檢查是否有欄內驗證訊息。
   。
9. 選取已核准的 CPU <strong>運算叢集</strong>, 最小 **0**, 最大 **1** 節點，
   並設定 **120 秒** 的閒置縮減時間。不要使用長期運行的
   運算執行個體，也不要採用未經審核的無伺服器預設值。只有在檢查記憶體、價格、區域容量和配額後，才選擇實際 SKU。
   。
10. 提交前檢閱所有設定 <strong>提交訓練工作</strong>. 如果目前的介面無法
    設定這些限制，請在提交前停止，並改用第 19 課中明確的 SDK v2
    設定，而不要接受不受限制的預設值。

經檢查的 Studio 介面提供堆疊開關，但沒有獨立的投票開關。
兩種方法都會組合已訓練的模型；只停用堆疊並不能
證明投票已停用。投票集成工作可能會在搜尋試驗後增加額外工作。
第 19 課的 SDK 設定檔會明確停用這兩種方法，並
使用五分鐘的試驗逾時。請選擇符合已核准預算的設定檔，
不要把這兩種設定視為相同。

監察工作和成本。若牆鐘時間達到 30 分鐘仍未完成，請在 Studio 中取消
執行、確認已取消，然後進行清理。搜尋逾時並非
硬性支出上限：資源佈建、解釋及其他操作可能增加所需時間
和成本。預算較少時，實驗可能合理地無法產生成功模型。

## 3. 檢視結果，而不只看排行榜

父工作狀態變為 <strong>已完成</strong>, 後，開啟 **模型 + 子工作** 並檢視
所選試驗的 <strong>指標</strong>. 記錄父工作和子工作 ID、訓練
資料版本、已解析的環境版本、指標及驗證方法。
除了 AUC，亦要檢視混淆矩陣及各類別的召回率。

「最佳」是指在此指標下，已嘗試的試驗中表現最好；並不代表最佳可能結果、
沒有偏差，或具臨床效度。特徵解釋描述的是已擬合模型的
行為，而非因果關係。產生解釋屬可選操作，
並須另外編列預算。

在所選子工作中的 **輸出 + 記錄**, 找到 MLflow 模型資料夾，
其中包含 `MLmodel`、其簽章、 `conda.yaml`, `python_env.yaml`,
`requirements.txt` 以及已儲存的模型。除了
特徵名稱外，亦要閱讀執行階段中繼資料；訓練執行階段與本機 Python
環境是分開的。

開啟子工作的工具列 **更多命令 → 註冊模型**. 選取包含該資料夾的具名
輸出，確認 **MLflow** 類型，並輸入模型
名稱和版本。註冊前先檢閱 <strong>註冊</strong>. 使用成功連結，並檢查
模型的類型、版本和 <strong>建立工作</strong> 連結是否與所選子工作相符。
如果缺少成品，請調查該工作，而不是選取一個
隨機挑選。請參閱
[官方註冊指南](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. 選用的 HTTPS 部署及清理

你可以完成訓練課程，而無須讓網絡服務繼續運行。
部署並非必須，且有獨立的配額/權限/及預算限制。
即使沒有收到任何要求，受管理的線上執行個體仍可能產生費用。

如要試用推論，請使用 **端點 → 即時端點 → 建立** 並選取
已註冊的 MLflow 模型。請選擇 <strong>更多選項</strong> 而非立即
提交快速部署面板：其預設已勾選三個執行個體。
在 <strong>端點</strong>, 中選擇一個獨特名稱、 <strong>受管理</strong> 計算資源及 **Microsoft Entra
以權杖為基礎的 (Azure AD)** 驗證 (`aad_token`)。請確認已登入的
身分具備評分權限。提交前請檢查部署及計算設定，
包括確切的一個已批准服務執行個體。

MLflow 無程式碼部署可根據模型產生評分環境。
允許建置前，請先檢查其相依項目及組織批准的套件來源。
第 19 課則提供已解析、由 Microsoft 精選的環境，並明確指定評分配接器，
以及驗證已下載的模型
成品。

進階精靈的 **程式碼 + 環境** 步驟中有一個 **自訂環境
及評分指令碼** 切換選項。若選擇這條明確設定路徑，請選取
[第 19 課的評分配接器](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) 以及為模型記錄的確切精選
環境版本。請勿改用選擇器中的
最新版本。在已檢查的介面中， `ai-ml-automl:65` 有列出，但
篩選模型已解析的版本時 `41` 沒有任何結果。
有版本的登錄頁面及 SDK 參考仍可使用。若精靈中沒有所需的
版本或驗證設定，請在
<strong>部署</strong> 之前停止，並在取得批准後使用第 19 課的明確 SDK 設定；請勿
停用驗證，亦不要建置未經審查的替代環境。

記錄部署是透過 Studio 還是 SDK 建立。然後檢查
實際服務環境及模型簽章是否符合 11 個特徵的
要求。等候部署狀態變成 <strong>成功</strong>; 在已檢查的介面中
沒有顯示 <strong>測試</strong> （部署仍在建立時）。開啟 <strong>測試</strong>,
，明確選取預期的部署，並貼上已準備好的 `request.json`.
以下較短範例以一個資料列展示相同結構：

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

上方資料列是合成資料，只用來示範格式。請勿在要求中包含目標值
或後續期間。這個 `input_data` 封套符合 MLflow
無程式碼服務及第 19 課的配接器；其他自訂指令碼可能需要
不同格式。請確認
端點 URI 以 **HTTPS**, 開頭，並保持 TLS 驗證啟用；切勿
將認證資料貼到已儲存的筆記本中。

選取 <strong>測試</strong> 並檢查實際回應。如果面板顯示
<strong>網絡錯誤</strong>, ，請勿將該訊息視為預測結果，亦不要更改
驗證、TLS 或瀏覽器保護設定來令訊息消失。請將
瀏覽器錯誤與任何獲授權的 SDK/HTTPS 檢查分開記錄。在
驗證期間，從預留測試集發出的一列要求，透過已驗證的 HTTPS 成功，
但在 Studio 中發出相同要求時，卻顯示
**測試模型失敗：網絡錯誤**.

預期每個資料列會有一個類別標籤，而非保證會出現某個 `[true, false]` 序列。0
代表已擬合模型選取了「跟進期間沒有記錄到死亡」類別；
這並不能證明某人安全或不會心臟病發作。請用
實際的保留標籤，一次過計算準確率、召回率及多數類別
基準。請記錄不確定性，不要針對最終測試集調整模型。

測試後（或部署失敗後），只刪除 <strong>本練習的</strong>
端點及部署。取消未完成的作業、刪除專用訓練
叢集，並停止及/刪除任何另外建立的計算執行個體。確認這些名稱已不存在，
而且沒有節點正在運行。記錄清理確認資料。已上載的
資料、模型資產、儲存空間、登錄映像及記錄檔仍可能產生費用；
封存資產並不會刪除其資料。刪除整個資源群組前，
須另行確認當中所有資源均屬於本練習。
Azure ML 的軟刪除保留期可能會保留已移除的工作區名稱；請為新的
一次性練習使用新名稱，而不要復原或清除一個你尚未確認
擁有權的工作區。

## 綜合應用

Studio 和 SDK v2 表達相同的機器學習決策，即使兩者的資料資產
精靈有所不同。請一併保留原始資料雜湊值、準備好的分割資訊清單、確切的
資產 ID、/版本、作業/環境、/模型 ID、評估結果及清理記錄。

2026 年 12 月 11 日，完整瀏覽器操作示範上載了準備好的訓練
資料、建立了修正後的整數目標資產版本，並提交了一個有界限的
Studio 作業。作業約 12 分鐘後完成。排行榜上有兩個
RandomForest 試驗，以及一個勝出的 VotingEnsemble，其交叉驗證
加權 AUC 為 **0.7644**. 檢查勝出模型的指標、MLflow 檔案及執行階段中繼資料後，
再透過 Studio 註冊。

原始混淆矩陣合併了三個驗證折。列代表真實
標籤，欄代表預測標籤：

| 真實類別 | 預測為 0 | 預測為 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

對於類別 1， <strong>召回率</strong> 是找出實際正例的比例：
`38 / (39 + 38)`，即 **49.35%**. 這提醒我們不應只根據 AUC
來評判模型。這些計數描述的是訓練交叉驗證資料列，
而非 60 列的保留測試集。根據合併計數計算的比例，也可能
與 Studio 計算的逐折指標平均值不同。

另外檢查了端點精靈：當中可使用 Entra 驗證及自訂
評分指令碼，但沒有列出確切的精選執行階段。
獲批准的 SDK 替代方案使用課程配接器及確切執行階段，部署了在 Studio
註冊的模型。SDK 呼叫及已驗證的 HTTPS 均傳回相同的 60 個保留測試集預測結果。
缺少欄位及整數值超出範圍的要求，分別以 HTTP 424 及模型狀態 400
遭拒，並沒有計作預測結果。

在這個未經觸碰的保留測試集上，準確率為 **71.67%**, ，而多數類別 **68.33%**
基準為 26.32%。死亡類別召回率為 **26.32%** (19 個個案中有 5 個);
非死亡類別召回率為 **92.68%** (41 個個案中有 38 個)。這些數據來自不同的資料列，且
其指標與上方的交叉驗證結果不同。我們只收集了類別標籤，
因此沒有計算保留測試集的 AUC。

部署後檢查了原生的「測試」索引標籤。使用者觸發的要求
顯示 **測試模型失敗：網絡錯誤**, 因此，儘管服務檢查成功，瀏覽器推論仍
未經驗證。這並不表示部署只透過 UI 完成，亦不代表 UI 端到端操作成功。
請參閱第 19 課，了解另一個由 SDK 訓練模型的結果。你仍須驗證自己的配額、權限、環境
相容性、部署、成本及清理情況；較早前的檢查
並非保證，亦不構成臨床驗證。
無

## 練習時間

完成 [作業](assignment.md)。如果無法存取雲端，請提交
資料合約及附有註釋的設定計劃，並明確標示無法執行的即時操作；
不要捏造螢幕截圖或指標。

如要了解更多傳統機器學習背景，請參閱 Microsoft 的
[ML for Beginners 分類課程](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
該課程可補充評估概念，但不會改變本課的平台。

如要另行選修其他主題，可探索 Microsoft 的
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners).
當中的生成式 AI 應用課程不會取代本課的傳統 Azure ML
Studio 實驗，亦不會為作業增加要求。

## 解答示範

請將你的設定與
[第 19 課](../19-Azure/README.md)中的表格及有界限的作業設定比較。其參考內容包括本機要求檢查，
以及選用並設有防護措施的 Azure 工作流程。勝出的演算法或
預測結果不同，本身並不代表出錯。

請改為檢查目標/特徵是否正確、測試集是否保留，
指標是否為有限值、系譜是否已記錄，以及清理是否已確認。配額不足
或訓練作業未能成功，都應如實記錄。

## 知識問答

1. 為甚麼基準預測不應包含後續測量值？
2. 為甚麼高驗證 AUC 不能證明模型具備臨床效用？

## 章節回顧

你已將資料集決策與 Studio 的 AutoML 工作流程連繫起來，並學會
分辨小型教學實驗與營運系統。下一課將使用支援的 SDK v2，
以相同方式表達這些決策。

[課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## 複習及自學

資料來源檢閱日期：2026 年 12 月 11 日：

- [設定 AutoML](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [受管理的 MLflow 端點及輸入格式](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [驗證線上端點](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [UCI 資料集及來源註明](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

儲存庫中較舊的螢幕截圖僅作歷史示例，並不代表目前 UI 的行為。
本課並未暗示 Azure Container Instances 即將停用；
本課程現時選用經驗證的受管理端點。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->