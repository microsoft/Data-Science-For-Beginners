# 雲端資料科學：低程式碼/無程式碼的方式

## 簡介

您已練習擷取、分析與傳達資料。現在，請運用這些
相同的決策，在 **Azure Machine Learning Studio** 設定傳統的
表格式 AutoML 實驗。AutoML 會嘗試不同演算法與設定；您仍須
判斷資料、目標與評估方式是否恰當。

本機準備工作無須 Azure 帳戶即可完成。訓練與
選用的部署會使用付費資源，並須明確授權。
資料建立、有限度的訓練、結果檢視與模型註冊，均已在完整瀏覽器中
檢查。選用的服務功能通過 SDK 與 HTTPS 檢查，
但瀏覽器的 Test 面板回報網路錯誤。以下部署與
驗證紀錄說明了此限制。介面標籤可能不同；請使用
連結的官方指南並記錄差異，不要在付費操作中
憑猜測進行。

[課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## 學習目標

您將描述分類問題、檢視有版本的資料資產、
設定小型 AutoML 搜尋並解讀其驗證結果。這些
技能可延伸至第 19 課在同一平台上使用 Python SDK v2 的工作流程。

您也將學習區分訓練與選用的推論，並保留
清理紀錄。成功執行介面操作，不代表模型對其預定
使用者群體而言安全或有用。

## 概念基礎

一個 <strong>實驗</strong> 會將相關的訓練作業歸為一組。一個 <strong>作業</strong> 是某次特定的執行，
而其 <strong>子作業</strong> 則是用來測試不同模型的試驗。 **資料
資產** 會為資料集與版本命名，讓您日後追蹤輸入資料。

本範例使用歷史上的心臟衰竭臨床紀錄資料集。
`DEATH_EVENT` 是已患有心臟衰竭的患者在追蹤期間死亡，而非心臟病發作，也不是心臟衰竭的發生。這只是學習
練習，不是醫療預測服務。追蹤期間各有不同，
研究群體規模小，而且二元分類練習無法取代存活分析
或臨床驗證。
本範例僅供學習，

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. 了解並準備資料

首先，請判斷做出預測時可以取得哪些資料。本
練習使用基準測量值，並排除追蹤期間 `time`.
納入只有在較晚時間才會得知的測量值，稱為 **預測時點
資料洩漏**: 這可能讓驗證結果看起來更好，卻無助於實際預測。

原始 CSV 有以下 13 個欄位。數值型二元欄位保留為 0/1;
與 1；在訓練與推論之間，不要任意轉換為字串或 Boolean JSON 值。
欄位應維持一致。

| 欄位 | 意義 / 單位 |
| --- | --- |
| `age` | 年齡（歲） |
| `anaemia` | 紅血球或血紅素減少，編碼為 0/1 |
| `creatinine_phosphokinase` | CPK 酵素濃度，微克/L（來源說明中的單位） |
| `diabetes` | 糖尿病指標，0/1 |
| `ejection_fraction` | 每次收縮時心臟射出的血液百分比 |
| `high_blood_pressure` | 高血壓指標，0/1 |
| `platelets` | 血小板，千個血小板/mL（來源說明中的單位） |
| `serum_creatinine` | 血清肌酸酐，毫克/dL |
| `serum_sodium` | 血清鈉，毫當量/L |
| `sex` | 來源中的二元性別編碼；不要據此推論出完整的性別定義 |
| `smoking` | 吸菸指標，0/1 |
| `time` | 追蹤期間（天）；從基準預測因子中排除 |
| `DEATH_EVENT` | 追蹤期間死亡，0/或 1；目標，絕不可作為輸入特徵 |

使用 [UCI 資料集](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([下載 ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
也可以使用 [Kaggle 鏡像](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
但前提是 CSV 符合以下檢查碼。
請保留 [CC BY 4.0 姓名標示](https://creativecommons.org/licenses/by/4.0/)
並引用來源：Chicco 和 Jurman (2020), *機器學習可預測
僅根據血清肌酸酐與射出分率，預測心臟衰竭患者的
存活情形*. 原始臨床研究群體的說明請參閱連結的
資料集文件。論文標題不代表臨床背書。

經檢查的來源包含 **299 列，其中目標值 0 有 203 筆、1 有 96 筆**. 其 CSV
SHA-256 為：

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

使用 [第 19 課的本機準備指示](../19-Azure/README.md#acquire-and-prepare-the-data)
取得精確的 239 列訓練集與/60 列測試集。執行這個小型本機
輔助程式是本低程式碼課程的選用準備工作，不是 Azure SDK 訓練。
教師可將準備好的資料夾與資訊清單提供給偏好
完全使用介面操作的學員。請勿未經確認就逕自替換
資料集。

只上傳 `artifacts/train` 資料夾。裡面包含 `records.csv`，其中有 11 個
基準預測因子與 `DEATH_EVENT`，以及一個 `MLTable` 檔案。 `MLTable` 是一個小型
文字檔，內含讀取指示：它會列出 CSV 檔名及其分隔符號、
編碼、標頭與整數型別 `DEATH_EVENT`。CSV 文字本身不會包含
欄位型別。若未明確轉換為整數，Studio 可能會推斷標籤為小數，
並因此拒絕用於分類，即使每個值都是 0 或 1 也一樣。
Studio 的 **Table (mltable)** 工作流程需要將此檔案與資料一併提供；
只上傳 CSV 並不足夠。

確認此資料夾只包含這兩個檔案，並且已從 CSV 中 `time` 移除
。保留 `artifacts/test/records.csv` 和 `request.json` 在本機
以供最終評估。測試集中有 19 個正例。請勿上傳整個
artifacts 資料夾，否則訓練與測試資料列會混在一起。

## 2. 設定小型 Studio 實驗

進入 Studio 前，請先確認已有核准的工作區、訂用帳戶/資源
群組、區域、管理員核准的權限、CPU 配額、預算
與清理負責人。不要為了繞過權限錯誤而建立工作區，或要求廣泛的 Owner 角色。
訂用帳戶方案或點數不代表此實驗
一定免費。

請在獲得核准後才 [登入 Azure Machine Learning Studio](https://ml.azure.com) 。
官方無程式碼教學課程 [說明作業建立畫面，但使用](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
不同的資料集 **。該頁面部分**. 部署範例仍介紹 ACI
停用驗證的/服務功能；
請勿在此使用這些設定。 <strong>我們的選用部署改採</strong>. 目前的受控 MLflow 端點指南。
。

請使用完整瀏覽器進行互動式登入，並在瀏覽器中完成任何 Windows Hello、
安全金鑰或多重要素驗證提示。確認 <strong>個人檔案</strong> 與 **切換
目錄** ，確保瀏覽器使用已核准的帳戶、目錄與訂用帳戶。
Azure CLI 驗證是另一回事：CLI 工作階段可正常使用，不代表
您知道 Studio 正在使用哪個帳戶。

1. 選取核准的工作區。前往 **編寫 → 自動化 ML → 新增
   自動化 ML 作業<strong>. 經檢查的精靈會將設定分組在以下項目中： </strong>訓練
   方法<strong>, </strong>基本設定<strong>, </strong>工作類型與資料<strong>, </strong>工作設定**,
   <strong>運算</strong> 以及 <strong>檢閱</strong>. 若系統詢問方法，請選擇自動化訓練。
2. 在 <strong>基本設定</strong>, 中，為實驗命名，例如 `heart-failure-education`
   並為作業設定唯一名稱，且記錄下來。
3. 在 <strong>工作類型與資料</strong>, 中，選擇 <strong>分類</strong>. 若要建立新資產，
   請選擇 <strong>建立</strong> 並命名為 `heart-failure-baseline-studio`。如果該名稱
   已存在，請保持作業精靈開啟，並在另一個瀏覽器索引標籤中開啟工作區的 <strong>資料</strong>
   清單。選取現有資產並選擇
   <strong>新增版本</strong> ，而不要建立重複名稱。不論採用哪種流程，都請保留
   **Table (mltable)** 作為其類型，接著選擇 <strong>從本機檔案</strong>.
4. 選取核准的資料存放區，然後選擇 <strong>上傳資料夾</strong> 並且只選取
   `artifacts/train`。其 `MLTable` 必須參照 `./records.csv` ，使用逗號
   分隔符號、UTF-8 編碼、首列標頭，並將欄位轉換為整數；
   `DEATH_EVENT`準備輔助程式會寫入這些設定。確認兩個
   檔案都已上傳完成，且
   **未勾選「若已存在則覆寫」。此流程會使用** 讀取指示，而非獨立的 CSV 格式設定畫面。 `MLTable`
   。
5. 檢閱並建立資產。新資產會從版本 `1`開始；修正內容
   則會建立新版本。記錄其類型、識別碼與版本。返回作業
   精靈， <strong>重新整理</strong> 資料清單，並再次明確選取該資產：
   只重新整理可能仍保留先前的選取項目。請勿覆寫
   支援舊版本的檔案。使用不同名稱可避免與第 19 課的
   `heart-failure-baseline-train:1` MLTable 混淆。檢查來源檔案有 239 列
   與 12 個數值欄，包含兩種目標類別且不含 `time`，並檢視 Studio 在訓練前讀取的
   欄位。
6. 將 `DEATH_EVENT` 設為目標，並確認 Studio 回報的型別為整數，
   而非 **Decimal**. 。選擇 **AUCWeighted** 作為主要指標。
   (SDK 中的名稱： `AUC_weighted`)。選取 **K 折交叉驗證** 並將
   <strong>交叉驗證次數</strong> 設為 **3**. 變更資料選取項目可能會
   重設此欄位，因此提交前請再次確認。將 <strong>測試資料</strong> 設為
   **None**; ；不要使用保留的測試檔案來選擇模型。
7. 開啟 <strong>檢視其他組態設定</strong>. 。取消勾選 **說明最佳
   模型<strong> 與 </strong>啟用集成堆疊<strong>. 關閉 </strong>使用所有支援的
   模型<strong>, ，接著選取 </strong>LogisticRegression** 與 **RandomForest** ，位於
   <strong>允許的模型</strong>. 將選用的 <strong>正類標籤</strong> 留空，以便
   自動選取。這是模型設定，不是登入欄位：請關閉密碼管理員建議，並移除任何自動填入的帳戶資訊。
   。
   儲存這些設定。如果介面
   提供封鎖清單，請記錄等效設定。
8. 展開 <strong>限制</strong>. 將 <strong>最大試驗次數</strong> 設為 **3**, <strong>最大並行試驗次數</strong>
   設為 **1**, <strong>最大節點數</strong> 設為 **1**, **實驗逾時 (分鐘)** 設為 **20**
   ，並將 **反覆項目逾時 (分鐘)** 設為 **15**. 經檢查的 Studio 介面
   不接受低於 15 分鐘的反覆項目逾時；請勿將 SDK 範例中的
   五分鐘限制複製到此欄位。繼續前請檢查是否有行內驗證訊息。
   。
9. 選取核准的 CPU <strong>運算叢集</strong>, 最小 **0**, 最大 **1** 節點，
   並設定 **120 秒** 後閒置縮減。不要使用永久執行的
   運算執行個體或未經審查的無伺服器預設值。請先檢查記憶體、價格、區域容量與配額，
   再選擇實際的 SKU。
10. 提交訓練作業前， <strong>請檢閱所有設定</strong>. 。如果目前的介面無法
    設定這些限制，請在提交前停止，改用第 19 課中明確的 SDK v2
    設定，而非接受不受限制的預設值。

經檢查的 Studio 介面提供堆疊切換選項，但沒有獨立的投票
切換選項。兩種方法都會組合已訓練的模型；僅停用堆疊並不能
證明投票已停用。投票集成作業可能會在
搜尋試驗後增加工作。第 19 課的 SDK 設定檔會明確停用這兩種方法，並
使用五分鐘的試驗逾時。請選擇符合核准
預算的設定檔，不要將這兩種設定視為相同。

監控作業與成本。若達到 30 分鐘的實際執行時間限制時作業仍未完成，請在 Studio
中取消未完成的執行、確認已取消，然後進行清理。搜尋逾時不是
嚴格的支出上限：佈建、解釋與其他操作可能會增加所需時間
與成本。即使小額預算導致最後沒有成功模型，也可能是合理結果。

## 3. 檢視結果，而不只是排行榜

父作業狀態變為 <strong>已完成</strong>, 後，開啟 **模型 + 子作業** 並檢視
所選試驗的 <strong>指標</strong>. 記錄父作業與子作業識別碼、訓練
資料版本、解析後的環境版本、指標與驗證方法。
除了 AUC，也要檢視混淆矩陣與各類別的召回率。

「最佳」是指在此指標下、已嘗試的試驗中表現最佳，不代表可能的最佳結果、
沒有偏差或具臨床效度。特徵解釋描述的是已擬合模型的
行為，而非因果關係。產生解釋是選用項目，
且需另行編列預算的作業。

在所選子作業的 **輸出 + 記錄**, 中，找到包含
的 MLflow 模型資料夾 `MLmodel`、其簽章、 `conda.yaml`, `python_env.yaml`,
`requirements.txt` 與已儲存的模型。除了特徵名稱之外，也要閱讀執行階段中繼資料；
訓練執行階段與您的本機 Python
環境是分開的。

開啟子作業工具列中的 **更多命令 → 註冊模型**. 選取包含該資料夾的命名
輸出，確認 **MLflow** 類型，並輸入模型
名稱與版本。註冊前請先檢閱。 <strong>註冊</strong>. 。依照成功提示連結，檢查
模型類型、版本與 <strong>建立作業</strong> 連結是否與所選子作業相符。
如果缺少成品，請調查該作業，而非選取其他項目。
隨機抽樣。請與
[官方註冊指南](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. 選用的 HTTPS 部署與清理

您可以完成訓練課程，而不必讓 Web 服務持續執行。
部署為選用項目，且有獨立的配額/權限/預算閘門。
即使沒有傳入要求，受控線上執行個體仍可能產生費用。

若要試用推論，請使用 **Endpoints → Real-time endpoints → Create** 並選取
已註冊的 MLflow 模型。請選擇 **More options** 而非立即
提交快速部署面板：其預設勾選了三個執行個體。
在 **Endpoint**, 中選擇唯一名稱、 **Managed** 計算資源，以及 **Microsoft Entra
權杖式 (Azure AD)** 驗證 (`aad_token`)。確認已登入的
身分具有評分權限。請檢視部署與計算設定，
並在提交前確認恰好只有一個核准的服務執行個體。

MLflow 無程式碼部署可根據模型產生評分環境。
在允許建置之前，請先檢視其相依性與組織核准的套件來源。
第 19 課改為提供 Microsoft 精選且已解析的
環境，並搭配明確的評分配接器，且會驗證下載的模型
成品。

進階精靈的 **Code + environment** 步驟包含 **Customize environment
和評分指令碼** 切換開關。若採用這條明確設定路徑，請選取
[第 19 課的評分配接器](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) 以及確切的精選
環境版本（模型記錄的版本）。請勿改用選擇器中的
最新版本。在已檢查的介面中， `ai-ml-automl:65` 曾列出，但
依模型已解析版本篩選後 `41` 沒有傳回任何結果。
版本化登錄頁面和 SDK 參考仍可使用。若精靈中無法使用所需的
版本或驗證設定，請在按下
**Deploy** 前停止，並在取得核准後使用第 19 課明確的 SDK 設定；請勿
停用驗證，也不要建置未經審查的替代環境。

記錄部署是透過 Studio 還是 SDK 建立。接著檢查
實際服務環境，以及模型簽章是否符合 11 個特徵的
要求。等待部署狀態變成 **Succeeded**; 已檢查的介面
沒有顯示 **Test** （在部署仍在建立時）。開啟 **Test**,
明確選取預期的部署，並貼上已準備好的 `request.json`.
這個較短的範例以單一資料列呈現相同結構：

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

上方資料列是合成資料，僅用於示範格式。切勿在要求中包含目標
或後續追蹤期間。此 `input_data` 信封格式符合 MLflow
無程式碼服務和第 19 課的配接器；其他自訂指令碼可能需要
不同格式。請確認
端點 URI 以 **HTTPS**, 開頭、保持 TLS 驗證開啟，且絕不可
將認證貼到已儲存的筆記本中。

選取 **Test** 並檢查實際回應。如果面板顯示
**Network Error**, 請勿將該訊息視為預測，也不要更改
驗證、TLS 或瀏覽器保護措施來讓訊息消失。請將
瀏覽器失敗與任何經授權的 SDK/HTTPS 檢查分開記錄。在
驗證期間，保留測試集的一筆資料列要求透過
已驗證的 HTTPS 成功，但相同要求在 Studio 中顯示
**Failed to test model: Network Error**.

預期每筆資料列會有一個類別標籤，而非保證的 `[true, false]` 序列。值為零
表示擬合模型選取了「追蹤期間未記錄死亡」類別；
這並不能證明某人安全或不會心臟病發作。只使用一次
實際保留測試標籤來回報準確率、召回率和多數類別
基準。請記錄不確定性，而非針對最終測試集調整模型。

測試後，或部署失敗後，請只刪除 <strong>本練習的</strong>
端點和部署。取消未完成的作業、刪除專用訓練
叢集，並停止/刪除任何另外建立的計算執行個體。確認這些
名稱已不存在，且沒有節點正在執行。記錄清理證明。已上傳的
資料、模型資產、儲存體、登錄映像和記錄可能仍會產生費用；
封存資產不代表刪除其位元組。刪除整個資源群組
前，需另行確認所有資源都屬於本練習。
Azure ML 的軟刪除保留期間可能會保留已移除的工作區名稱；請為新的
一次性練習使用新名稱，而不要復原或清除
所有權尚未確認的工作區。

## 整合應用

Studio 與 SDK v2 表達相同的 ML 決策，即使資料資產
精靈不同。請將原始資料雜湊、準備好的分割資訊清單、確切的
資產 ID/版本、作業/環境/模型 ID、評估和清理記錄放在一起。

2026 年 12 月 11 日，完整瀏覽器操作流程上傳了準備好的訓練
資料、建立修正後的整數目標資產版本，並提交一個有界的
Studio 作業。作業約 12 分鐘後完成。其排行榜包含兩個
RandomForest 試驗，以及一個勝出的 VotingEnsemble，其交叉驗證
加權 AUC 為 **0.7644**. 0.7644。檢查了勝出模型的指標、MLflow 檔案和執行階段中繼資料
之後，才透過 Studio 註冊該模型。

原始混淆矩陣彙整了三個驗證折。列為真實
標籤，欄為預測標籤：

| 真實類別 | 預測為 0 | 預測為 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

對於類別 1， <strong>召回率</strong> 是找到的實際正例所占比例：
`38 / (39 + 38)`，也就是 **49.35%**. 這是提醒我們不可只根據
AUC 評判模型的有用資訊。這些計數描述的是訓練交叉驗證資料列，
而不是保留的 60 筆測試集資料。根據彙整計數計算的比率也可能
與 Studio 計算的各折指標平均值不同。

另外檢查了端點精靈：其中可使用 Entra 驗證和自訂
評分指令碼，但未列出確切的精選執行階段。
經核准的 SDK 替代方案使用課程
配接器和確切執行階段，部署了 Studio 註冊的模型。SDK 呼叫與經驗證的 HTTPS 都傳回
相同的 60 筆保留測試預測。缺少欄位和超大整數的要求
分別以 HTTP 424 和模型狀態 400 拒絕，未計為預測。

在這組未觸碰的保留測試資料上，準確率為 **71.67%**, 71.67%，與 **68.33%**
多數類別基準相比。死亡類別召回率為 **26.32%** (19 個案例中的 5 個);
非死亡類別召回率為 **92.68%** (41 個案例中的 38 個)。這些資料列和
指標與上方交叉驗證結果不同。只收集了類別標籤，
因此未計算保留測試集 AUC。

部署後檢查了原生 Test 索引標籤。使用者觸發的要求
顯示 **Failed to test model: Network Error**, 因此，儘管服務檢查成功，瀏覽器推論仍
未經驗證。這並不表示只透過 UI 部署，也不代表端對端 UI 成功。請參閱第 19 課，了解不同的
SDK 訓練模型結果。您仍須確認自己的配額、權限、環境
相容性、部署、成本和清理；
先前的檢查並非保證，也不是臨床驗證。
較早的檢查並非保證，也不是臨床驗證。

## 練習時間

完成 [作業](assignment.md)。如果無法存取雲端，請提交
資料契約和附註設定計畫，並明確將即時步驟標示為
受阻；請勿捏造螢幕截圖或指標。

如需更多傳統機器學習背景知識，請參閱 Microsoft 的
[初學者機器學習分類課程](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
這可補充評估概念，但不會改變本課程的平台設定。

若要另外探索選用主題，請參閱 Microsoft 的
[初學者生成式 AI](https://github.com/microsoft/generative-ai-for-beginners).
其中生成式 AI 應用程式課程不會取代本次 Azure ML
Studio 實驗，也不會增加作業要求。

## 解答導覽

將您的設定與表格及有界作業設定進行比較，詳見
[第 19 課](../19-Azure/README.md)。其參考內容包含本機要求檢查
以及選用的受控 Azure 工作流程。勝出的演算法或
預測不同，本身並不代表錯誤。

請改為檢查目標/特徵是否正確、測試集是否保留，
指標是否為有限值、血統是否有記錄，以及清理是否已驗證。缺少配額
或訓練未成功，都應如實記錄。

## 知識測驗

1. 為什麼基準預測應排除後續追蹤測量值？
2. 為什麼高驗證 AUC 無法證明具有臨床效用？

## 章節回顧

您已將資料集決策與 Studio 的 AutoML 工作流程連結，並學會
區分小型教學實驗與營運系統。在
下一課中，您將使用支援的 SDK v2 表達相同的決策。

[課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## 複習與自學

參考資料查閱日期：2026 年 12 月 11 日：

- [設定 AutoML](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [受控 MLflow 端點和輸入格式](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [驗證線上端點](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [UCI 資料集與標示方式](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

儲存庫中較舊的螢幕截圖是歷史示意圖，並非目前 UI 行為的證據
。這不表示 Azure Container Instances 已退役；
本課程現在選擇經驗證的受控端點。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->