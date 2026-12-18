# 雲端資料科學：低程式碼/無程式碼的方式

## 引言

你已練習擷取、分析和傳達資料。現在，請將這些
相同的決策應用於 **Azure Machine Learning Studio** 以設定傳統的
表格 AutoML 實驗。AutoML 會嘗試不同的演算法和設定；你仍須
判斷資料、目標和評估是否合適。

本機準備工作無須 Azure 帳戶即可完成。訓練和
可選的部署會使用付費資源，並須明確授權。
資料建立、有限度的訓練、結果檢視和模型註冊均已
在完整瀏覽器中檢查。可選的服務功能已通過 SDK 和 HTTPS 檢查，
但瀏覽器的 Test 面板回報網絡錯誤。下文的部署和
驗證紀錄說明了這項限制。介面標籤可能有所不同；請使用
連結的官方指南，並記錄差異，不要對付費操作
靠猜測進行。

[課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## 學習目標

你將描述分類問題、檢視有版本的資料資產、
設定小型 AutoML 搜尋，並解讀其驗證結果。這些
技能可應用於第 19 課在同一平台上的 Python SDK v2 工作流程。

你亦會學習區分訓練和可選的推論，並保留
清理紀錄。成功執行介面操作，不代表模型對其擬用群體而言
安全或有用。

## 概念基礎

一個 <strong>實驗</strong> 會將相關的訓練工作分組。一個 <strong>工作</strong> 是一次特定的執行，
而其 <strong>子工作</strong> 則是用來測試不同模型的試驗。 **資料
資產** 會為資料集和版本命名，方便你日後追蹤輸入資料。

我們的示例使用歷史心臟衰竭臨床紀錄資料集。
`DEATH_EVENT` 是已患有心臟
衰竭的患者在隨訪期間死亡，而不是心臟病發作，也不是心臟衰竭發病。這只是學習
練習，並非醫療預測服務。隨訪期各有不同，
群體規模較小，而二元分類練習不能取代生存
分析或臨床驗證。

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. 了解和準備資料

首先，判斷作出預測時會有哪些資料可用。就本次
練習而言，我們使用基線測量值，並排除隨訪期 `time`.
納入只會在較後時間才得知的測量值，便屬於 **預測時點
資料洩漏**: 這可能令驗證結果看似更好，卻無助於實際預測。

原始 CSV 有以下 13 個欄位。數值型二元欄位請保留為 0/1;
切勿在訓練和推論之間任意將它們轉換為字串或布林 JSON 值。
。

| 欄位 | 含義 / 單位 |
| --- | --- |
| `age` | 年齡，以年為單位 |
| `anaemia` | 紅血球或血紅蛋白減少，編碼為 0/1 |
| `creatinine_phosphokinase` | CPK 酵素水平，微克/來源說明中的 L |
| `diabetes` | 糖尿病指標，0/1 |
| `ejection_fraction` | 每次收縮時離開心臟的血液百分比 |
| `high_blood_pressure` | 高血壓指標，0/1 |
| `platelets` | 血小板，千個血小板/來源說明中的 mL |
| `serum_creatinine` | 血清肌酸酐，mg/dL |
| `serum_sodium` | 血清鈉，mEq/L |
| `sex` | 來源的二元性別編碼；不要將其推斷為全面的性別定義 |
| `smoking` | 吸煙指標，0/1 |
| `time` | 隨訪期，以日為單位；從基線預測因子中排除 |
| `DEATH_EVENT` | 隨訪期間死亡，0/1；目標，絕不可作為輸入特徵 |

使用 [UCI 資料集](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([下載 ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
這個 [Kaggle 鏡像](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
僅當 CSV 的校驗和符合下文所列時，才可作為替代來源。
保留 [CC BY 4.0 署名](https://creativecommons.org/licenses/by/4.0/)
並引用來源：Chicco 和 Jurman (2020), *機器學習可單憑血清肌酸酐和射血
分數，預測心臟衰竭患者的
生存情況*. 原始臨床群體的說明載於連結的
資料集文件中。論文標題並不代表臨床認可。

經檢查的來源包含 **299 行，其中目標值 0 有 203 個，1 有 96 個**. 其 CSV 的
SHA-256 為：

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

使用 [第 19 課的本機準備指示](../19-Azure/README.md#acquire-and-prepare-the-data)
以取得準確的 239 行訓練/集和 60 行測試集。執行這個小型本機
輔助程式是本低程式碼課程的可選準備工作，並非 Azure SDK 訓練。
教師可向偏好全程使用介面的學員提供已準備好的資料夾和資訊清單。
不要悄悄改用未經驗證的
資料集。

只上載 `artifacts/train` 資料夾。當中包含 `records.csv`，有 11 個
基線預測因子和 `DEATH_EVENT`，以及一個 `MLTable` 檔案。 `MLTable` 是小型
說明文字檔，列明 CSV 的名稱、分隔符號、
編碼、標題列，以及 `DEATH_EVENT`的整數類型。CSV 文字不包含
欄位類型。若未明確轉換為整數，Studio 可能會推斷標籤為小數，
並因而拒絕用於分類，即使所有值都是 0 或 1。
Studio 的 **表格 (mltable)** 工作流程要求資料旁邊有這個檔案；
單獨上載 CSV 並不足夠。

請檢查此資料夾只包含這兩個檔案，並確認 `time` 已從 CSV 中
移除。保留 `artifacts/test/records.csv` 和 `request.json` 本機檔案
作最終評估。測試集中有 19 個正例。不要上載整個
artifacts 資料夾，以免訓練和測試資料列混在一起。

## 2. 設定小型 Studio 實驗

進入 Studio 之前，先確認現有的工作區、訂用帳戶/資源
群組、區域、管理員批准的權限、CPU 配額、預算
和負責清理的人員。不要只為繞過權限錯誤而建立工作區，或要求廣泛的擁有者角色。
訂用帳戶方案或抵免額不
保證這項實驗免費。

登入 [Azure Machine Learning Studio](https://ml.azure.com) 之前，先取得
批准。 [官方無程式碼教學課程](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
介紹建立工作所需的畫面，但使用 <strong>不同的資料集</strong>. 。該頁面上的部分
部署示例仍介紹 ACI/停用驗證的
服務功能； **此處不要使用那些設定。**. 我們的可選部署改用
現行的託管 MLflow 端點指南。

請使用完整瀏覽器進行互動式登入，並在其中完成任何 Windows Hello、
安全金鑰或多重驗證提示。請檢查 <strong>個人資料</strong> 和 **切換
目錄** ，確保瀏覽器使用已批准的帳戶、目錄和訂用帳戶。
Azure CLI 驗證是獨立的：CLI 工作階段正常，並不能確認
Studio 正在使用哪個帳戶。

1. 選取已批准的工作區。前往 **製作 → 自動化 ML → 新建
   自動化 ML 工作<strong>. 經檢查的精靈會將設定分為以下類別： </strong>訓練
   方法<strong>, </strong>基本設定<strong>, </strong>工作類型與資料<strong>, </strong>工作設定**,
   <strong>計算</strong> 以及 <strong>檢閱</strong>. 如系統提示選擇方法，請選擇自動化訓練。
2. 在 <strong>基本設定</strong>, 中，為實驗命名，例如 `heart-failure-education`
   ，並為工作指定一個獨有名稱，然後記錄下來。
3. 在 <strong>工作類型與資料</strong>, 中，選擇 <strong>分類</strong>. 建立新資產時，
   選擇 <strong>建立</strong> 並將其命名為 `heart-failure-baseline-studio`。如果該名稱
   已存在，請保持工作精靈開啟，並在另一個瀏覽器分頁中開啟工作區的 <strong>資料</strong>
   清單。選取現有資產並選擇
   <strong>新版本</strong> ，不要建立同名的重複項目。無論使用哪種流程，請保留
   **表格 (mltable)** 作為其類型，然後選擇 <strong>從本機檔案</strong>.
4. 選取已批准的資料存放區，然後選擇 <strong>上載資料夾</strong> 並只選取
   `artifacts/train`。其 `MLTable` 必須參照 `./records.csv` ，並使用逗號
   分隔符號、UTF-8 編碼、首列標題，以及將
   `DEATH_EVENT`轉換為整數；準備輔助程式會寫入這些設定。確認兩個
   檔案都已完成上載，並且
   **覆寫（如已存在）** 保持關閉。此流程使用 `MLTable`
   說明檔，而不是獨立的 CSV 格式畫面。
5. 檢閱並建立資產。新資產的版本由 `1`開始；修正資料
   會建立新版本。記錄其類型、ID 和版本。返回工作
   精靈， <strong>重新整理</strong> 資料清單，並再次明確選取資產：
   只重新整理可能仍會保留先前的選取項目。不要覆寫
   先前版本所用的檔案。使用不同名稱可避免與第 19 課的
   `heart-failure-baseline-train:1` MLTable 混淆。請檢查來源檔案有 239 行
   和 12 個數值欄位，包含兩個目標類別且不含 `time`，並檢查 Studio 在訓練前讀取的
   欄位。
6. 選取 `DEATH_EVENT` 作為目標，並確認 Studio 顯示其類型為整數，
   而非 <strong>小數</strong>. 選擇 **AUCWeighted** 作為主要指標
   (SDK 拼法： `AUC_weighted`)。選取 **K 折交叉驗證** 並將
   <strong>交叉驗證次數</strong> 設為 **3**. 更改資料選取項目可能會
   重設此欄位，因此提交前請再次檢查。將 <strong>測試資料</strong> 保留為
   <strong>無</strong>; 不要使用留出的測試檔案來選擇模型。
7. 開啟 <strong>檢視其他組態設定</strong>. 清除 **解釋最佳
   模型<strong> 和 </strong>啟用集成堆疊<strong>. 關閉 </strong>使用所有支援的
   模型<strong>, 然後在 </strong>允許的模型<strong> 下選取 </strong>LogisticRegression** 和
   **RandomForest**. 將可選的 <strong>正類標籤</strong> 留空，使用
   自動選取。這是模型設定，不是登入欄位：請關閉密碼管理程式建議，並移除任何自動填入的帳戶資料。
   。
   儲存這些設定。如果你的介面
   提供相反的選項，請記錄相應的封鎖清單。
8. 展開 <strong>限制</strong>. 將 <strong>試驗次數上限</strong> 設為 **3**, <strong>並行試驗次數上限</strong>
   設為 **1**, <strong>節點數上限</strong> 設為 **1**, **實驗逾時 (分鐘)** 設為 **20**
   以及 **反覆運算逾時 (分鐘)** 設為 **15**. 經檢查的 Studio 介面
   不接受低於 15 分鐘的反覆運算逾時；不要將 SDK 示例中的
   五分鐘限制照搬到此欄位。繼續操作前，請檢查內嵌的驗證訊息。
   。
9. 選取已批准的 CPU <strong>計算叢集</strong>, 最小 **0**, 最大 **1** 節點，
   並設定 **120 秒** 的閒置縮減時間。不要使用長期運行的
   計算執行個體或未經審查的無伺服器預設設定。只有在檢查記憶體、價格、區域容量和配額後，才選擇實際 SKU。
   。
10. 提交前檢閱所有設定 <strong>提交訓練工作</strong>. 如果目前的介面無法
    設定這些限制，請在提交前停止，改用第 19 課中的明確 SDK v2
    設定，而不要接受不受限制的預設值。

經檢查的 Studio 介面提供堆疊切換選項，但沒有獨立的投票
切換選項。兩種方法都會組合已訓練的模型；單是停用堆疊並不能
證明投票已停用。投票集成工作可能會在
搜尋試驗後增加工作量。第 19 課的 SDK 設定檔會明確停用兩種方法，並
使用五分鐘的試驗逾時。請選擇符合已批准
預算的設定檔，不要將兩種設定視為相同。

監察工作和成本。如果執行 30 分鐘後仍未完成，請在 Studio 中取消
尚未完成的執行，確認已取消，然後進行清理。搜尋逾時並非
嚴格的開支上限：佈建、解釋和其他操作可能會增加所需時間
和成本。小額預算有可能無法產生成功模型。

## 3. 檢視結果，而不只是排行榜

父工作狀態變為 <strong>已完成</strong>, 後，開啟 **模型 + 子工作** 並檢視
所選試驗的 <strong>指標</strong>. 記錄父工作和子工作 ID、訓練
資料版本、已解析的環境版本、指標和驗證方法。
除了 AUC，也要檢視混淆矩陣和各類別的召回率。

「最佳」是指在此指標下，所有已嘗試的試驗中表現最好，並不代表可能的最佳結果、
沒有偏差，或在臨床上有效。特徵解釋描述的是已擬合模型的
行為，而非因果關係。產生解釋是可選的，
並須另行編列預算。

在所選子工作中的 **輸出 + 記錄**, 內，找到包含
的 MLflow 模型資料夾 `MLmodel`、其簽章、 `conda.yaml`, `python_env.yaml`,
`requirements.txt` 以及已儲存的模型。除了特徵名稱，也要閱讀執行階段中繼資料；
訓練執行階段與你的本機 Python
環境是分開的。

開啟子工作工具列中的 **更多命令 → 註冊模型**. 選取包含該資料夾的已命名
輸出，確認其 **MLflow** 類型，並輸入模型
名稱和版本。註冊前請先檢閱 <strong>註冊</strong>. 按成功連結前往，並檢查
模型的類型、版本和 <strong>建立者工作</strong> 連結是否與所選子工作相符。
如果缺少成品，請調查該工作，而不要選取其中一個
隨機抽取一筆資料。與
[官方註冊指南](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. 可選的 HTTPS 部署與清理

你可以完成訓練課程，而無須讓網絡服務繼續運行。
部署屬可選項目，並有獨立的配額/權限/預算限制。
即使沒有收到任何要求，受管理的線上執行個體仍可能產生費用。

如要試用推論，請使用 **端點 → 即時端點 → 建立** 並選取
已註冊的 MLflow 模型。請選擇 <strong>更多選項</strong> 而非立即
提交快速部署面板：其預設已勾選三個執行個體。
在 <strong>端點</strong>, 選擇一個唯一名稱、 <strong>受管理的</strong> 計算資源和 **Microsoft Entra
以權杖為基礎的 (Azure AD)** 驗證 (`aad_token`)。確認已登入的
身分具有評分權限。在提交前，請檢查部署和計算設定，
包括只使用一個已批准的服務執行個體。

MLflow 無程式碼部署可根據模型產生評分環境。
在允許建置之前，請先檢查其相依項目及貴組織已批准的套件來源。
第 19 課則提供已解析的 Microsoft 精選
環境，其中包含明確的評分介接器，並會驗證下載的模型
成品。

進階精靈的 **程式碼 + 環境** 步驟設有 **自訂環境
和評分指令碼** 切換選項。若要採用這條明確路徑，請選取
[第 19 課的評分介接器](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) 以及為模型記錄的精確精選
環境版本。請勿以選擇器中的
在已檢查的介面中， `ai-ml-automl:65` 有列出，但
篩選模型已解析的版本時， `41` 沒有傳回任何結果。
版本化的登錄頁面和 SDK 參考仍可使用。如果精靈中沒有所需的
版本或驗證設定，請在
<strong>部署</strong> 之前停止，並在獲得批准後使用第 19 課明確的 SDK 設定；請勿
停用驗證或建置未經審查的替代環境。

記錄部署是透過 Studio 還是 SDK 建立。然後檢查
實際的服務環境，以及模型簽章是否符合 11 個特徵的
要求。等待部署狀態變為 <strong>成功</strong>; 已檢查的介面
並未顯示 <strong>測試</strong> ，當時部署仍在建立中。開啟 <strong>測試</strong>,
明確選取預期的部署，並貼上已準備好的 `request.json`.
以下較短的範例以一列資料展示相同結構：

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

上方的資料列是合成資料，只用來示範格式。切勿在要求中加入目標
或後續追蹤時長。此 `input_data` 格式符合 MLflow
無程式碼服務和第 19 課的介接器；其他自訂指令碼可能需要不同格式。請驗證
端點 URI 是否以
HTTPS <strong>開頭</strong>, ，保持 TLS 驗證啟用，並切勿
將認證資料貼到已儲存的筆記本中。

選取 <strong>測試</strong> 並檢查實際回應。如果面板顯示
<strong>網絡錯誤</strong>, ，請勿將該訊息視為預測結果，也不要更改
驗證、TLS 或瀏覽器保護設定來令訊息消失。請將
瀏覽器故障與任何獲授權的 SDK/HTTPS 檢查分開記錄。在
驗證期間，保留測試集中的一列要求透過已驗證的 HTTPS 成功送出，但相同要求在 Studio 中顯示
模型測試失敗：網絡錯誤
**預期每列會有一個類別標籤，而非保證必然出現某個**.

序列。零 `[true, false]` 表示已擬合的模型選取了「後續追蹤期間沒有記錄死亡」類別；
這並不能證明某人安全或不會心臟病發作。請使用實際的保留標籤一次，報告準確率、召回率和多數類別
基準。記錄不確定性，而不要根據最終測試集調整模型。
記錄不確定性，而不要根據最終測試集調整模型。
記錄不確定性，而不要根據最終測試集調整模型。

測試完成後，或部署失敗後，請只刪除 <strong>本練習的</strong>
端點和部署。取消未完成的工作、刪除專用訓練叢集，並停止
刪除任何另外建立的計算執行個體。確認相關/名稱已不存在，且沒有節點正在運行。記錄清理收據。已上載的
資料、模型資產、儲存空間、登錄映像和記錄檔仍可能產生費用；
封存資產並不會刪除其資料。刪除整個資源群組前，
須另外確認所有資源均屬於本練習。
刪除整個資源群組前，須另外確認所有資源均屬於本練習。
Azure ML 的軟刪除保留期可能會保留已移除的工作區名稱；若要進行新的
一次性練習，請使用新名稱，而不要復原或清除
尚未確認擁有權的工作區。

## 綜合運用

即使資料資產精靈有所不同，Studio 和 SDK v2 表達的 ML 決策仍然相同。請將原始資料雜湊值、已準備的分割清單、精確的
資產 ID
版本、工作/環境、/模型 ID、評估結果和清理記錄一併保存。/模型 ID、評估結果和清理記錄一併保存。

2026 年 12 月 11 日，在完整的瀏覽器操作流程中，上載了已準備的訓練
資料、建立了更正後的整數目標資產版本，並提交了一個有界限的
Studio 工作。工作約 12 分鐘後完成。其排行榜包含兩個
RandomForest 試驗，以及一個勝出的 VotingEnsemble，並採用交叉驗證
加權 AUC **0.7644**. 。檢查勝出模型的指標、MLflow 檔案和執行階段中繼資料
後，透過 Studio 註冊了該模型。

原始混淆矩陣合併了三個驗證折。列代表真實
標籤，欄代表預測標籤：

| 真實類別 | 預測為 0 | 預測為 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

對於類別 1， <strong>召回率</strong> 是找到的實際正例所佔的比例：
`38 / (39 + 38)`，即 **49.35%**. 這提醒我們不應只根據 AUC
評判模型。這些計數描述的是訓練交叉驗證資料列，
而非保留的 60 列測試集。根據合併計數計算的比率，也可能
與 Studio 計算的各折指標平均值不同。

另外檢查了端點精靈：其中提供 Entra 驗證和自訂
評分指令碼，但未列出精確的精選執行階段。
獲批准的 SDK 備用方案使用課程介接器和精確的執行階段，部署了 Studio
已註冊的模型。SDK 調用和經驗證的 HTTPS 均傳回相同的 60 個保留集預測。
缺少欄位和超大整數的要求
遭拒，分別傳回 HTTP 424 和模型狀態 400，並未計作預測結果。

在這個未經觸碰的保留集上，準確率為 **71.67%**, ，並以 **68.33%**
多數類別基準作比較。死亡類別的召回率為 **26.32%** (19 個個案中有 5 個);
非死亡類別的召回率為 **92.68%** (41 個個案中有 38 個)。這些數值所屬的資料列和
指標，與上述交叉驗證結果不同。收集的只有類別標籤，
因此沒有計算保留集 AUC。

部署後檢查了原生的「測試」索引標籤。由使用者觸發的要求
顯示 **模型測試失敗：網絡錯誤**, 因此，儘管服務檢查成功，瀏覽器推論仍
未經驗證。這並不表示只透過 UI 部署，也不代表 UI 端對端操作成功。
SDK 訓練模型的不同結果，請參閱第 19 課。你仍須驗證自己的配額、權限、環境
相容性、部署、成本和清理情況；先前的檢查
並非保證，也不構成臨床驗證。
並非保證，也不構成臨床驗證。

## 練習時間

完成 [作業](assignment.md)。如無法使用雲端，請提交
資料合約和附有註釋的設定計劃，並明確標示未能進行的即時操作；
請勿虛構螢幕截圖或指標。

如欲了解更多傳統機器學習背景，請參閱 Microsoft 的
[初學者機器學習分類課程](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
該課程補充評估概念，但不會改變本課的平台。

如欲另行選修其他主題，可探索 Microsoft 的
[初學者生成式 AI](https://github.com/microsoft/generative-ai-for-beginners).
其中有關生成式 AI 應用的課程不會取代本課的傳統 Azure ML
Studio 實驗，也不會為作業增加要求。

## 解決方案演示

請將你的設定與
[第 19 課](../19-Azure/README.md)中的表格和有界限的工作設定作比較。其參考內容包括本機要求檢查
和可選的受保護 Azure 工作流程。勝出的演算法或
預測結果不同，本身並不代表出錯。

請改為檢查目標和/特徵是否正確、測試集是否獨立保留、
指標是否為有限值、資料沿革是否有記錄，以及是否已確認清理完成。缺少配額
或訓練未能成功，都應如實記錄。

## 知識測驗

1. 為甚麼基準預測不應納入後續追蹤測量？
2. 為甚麼較高的驗證 AUC 並不能證明模型具臨床用途？

## 章節回顧

你已將資料集決策連繫至 Studio 的 AutoML 工作流程，並學會
區分小型教育實驗與實際運作系統。在
下一課，你將使用受支援的 SDK v2 表達相同的決策。

[課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## 複習與自學

查閱資料日期：2026 年 12 月 11 日：

- [設定 AutoML](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [受管理的 MLflow 端點和輸入格式](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [驗證線上端點](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [UCI 資料集及署名](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

儲存庫中較舊的螢幕截圖僅供歷史說明之用，並非目前 UI 行為的證據。
這並不表示 Azure Container Instances 即將停止服務；
本課程現時選用經驗證的受管理端點。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->