# 資料處理：非關聯式l Data

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-HK/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|使用 NoSQL 資料 - _Sketchnote 由 [@nitya](https://twitter.com/nitya)_ |

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/10)

資料不限於關聯式資料庫。本課會聚焦於非關聯式資料，並介紹試算表和 NoSQL 的基礎知識。

## 學習目標和先備知識

以第 05 課為基礎，比較表格式活頁簿與 JSON 文件、使用儲存格參照計算利潤，以及篩選文件欄位。試算表練習需要 Excel 或 LibreOffice Calc。以下列出選做的本機 Cosmos DB 練習所需的平台特定條件；此練習不需要 Azure 訂閱。

## 試算表

試算表是一種熟悉的資料儲存和探索方式，無需預先設定資料庫。本課會介紹試算表的基本組成部分、公式和函數。範例使用 Microsoft Excel；其他試算表應用程式通常也提供類似功能，但名稱可能不同。

![空白的 Microsoft Excel 活頁簿，內有兩張工作表](../../../../translated_images/zh-HK/parts-of-spreadsheet.120711c82aa18a45.webp)

試算表是一個檔案，可在電腦、裝置或雲端檔案系統的檔案系統中存取。軟件本身可能以瀏覽器為本，亦可能是必須安裝在電腦或下載為應用程式的程式。在 Excel 中，這些檔案亦稱為 <strong>活頁簿</strong> 本課餘下部分會使用這個術語。

活頁簿包含一張或多張 <strong>工作表</strong>, 每張工作表都有一個分頁。工作表包含 <strong>儲存格</strong>, 用來存放值或公式。儲存格是列與欄的交叉位置：欄以字母標示，列以數字標示。例如， `B3` 是第 B 欄、第 3 列的儲存格。標題儲存格會說明某列或某欄中的值代表甚麼。

為了練習這些概念，我們會使用隨附的庫存範例，該範例最初由 [Microsoft 範本](https://templates.office.com/).

### 管理庫存 

名為「InventoryExample」的試算表檔案，是一份格式化的庫存項目試算表，內有三張工作表，分頁標示為「Inventory List」、「Inventory Pick List」和「Bin Lookup」。「Inventory List」工作表的第 4 列是標題列，用來描述標題欄中各個儲存格的值。

在 Excel 中開啟 `InventoryExample.xltm` 的副本，並 <strong>停用巨集</strong>. 公式閱讀練習不需要 VBA。在 LibreOffice Calc 中，請查看公式，但留意格式可能會有些差異；載入檔案或檢視快取值都不能證明公式已重新計算。

![Microsoft Excel 庫存清單範例中反白顯示的公式](../../../../translated_images/zh-HK/formula-excel.ad1068c220892f5e.webp)

有些儲存格的值取決於其他儲存格的值。Inventory List 試算表會追蹤庫存中每件物品的成本，但如果我們想知道庫存中所有物品的總值，該怎麼辦？ [<strong>公式</strong>](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) 會對儲存格資料執行操作，並用於計算此範例中的庫存成本。這份試算表在 Inventory Value 欄中使用公式，將 QTY 標題下的數量乘以 COST 標題下的成本，計算每件物品的價值。按兩下或選取儲存格即可查看公式。你會留意到，公式以等號開頭，後面接着計算或運算。 

![Microsoft Excel 庫存清單範例中反白顯示的函數](../../../../translated_images/zh-HK/function-excel.be2ae4feddc10ca0.webp)

若要計算 Inventory Value 欄的總和，請使用 Excel 的 [**SUM 函數**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89)。函數是有名稱的計算；其 <strong>引數</strong> 是所使用的值或儲存格範圍。例如， `=SUM(D5:D10)` 會將 D5 至 D10 儲存格中的值相加。在庫存範例中，請查看 `B3` 中的公式，了解哪些庫存價值儲存格會計入總和。

## NoSQL

NoSQL 是非關聯式資料儲存方式的統稱，可理解為「非 SQL」、「非關聯式」或「不止 SQL」。這類資料庫系統可分為 4 種類型。

![鍵值資料存放區的圖示，以 4 個不同的數字鍵分別對應 4 個不同的值](../../../../translated_images/zh-HK/kv-db.e8f2b75686bbdfcb.webp)
> 來源： [Michał Białecki 網誌](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[鍵值](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) 資料庫會配對唯一鍵與值，唯一鍵是與某個值關聯的唯一識別碼。這些配對會使用 [雜湊表](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) 儲存，並配合適當的雜湊函數。


![圖形資料存放區的圖示，顯示人物、興趣和地點之間的關係](../../../../translated_images/zh-HK/graph-db.d13629152f79a9da.webp)
> 來源： [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[圖形](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) 資料庫會描述資料中的關係，並以節點和邊的集合表示。節點代表實體，即現實世界中存在的事物，例如學生或銀行結單。邊代表兩個實體之間的關係。每個節點和邊都有屬性，提供有關節點和邊的額外資訊。

![欄式資料存放區的圖示，顯示一個客戶資料庫，其中有兩個名為 Identity 和 Contact Info 的欄系列](../../../../translated_images/zh-HK/columnar-db.ffcfe73c3e9063a8.webp)

[欄式](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) 資料存放區會像關聯式資料結構一樣，將資料整理成欄和列，但每欄會分成稱為欄系列的群組。每個欄系列中的資料彼此相關，並可作為一個單位擷取和變更。 


### 使用 Azure Cosmos DB 的文件資料存放區 

[文件](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) 資料存放區以鍵值資料存放區的概念為基礎，由一系列欄位和物件組成。本節會使用 Cosmos DB 模擬器探索文件資料庫。 

Azure Cosmos DB for NoSQL 會儲存 JSON 文件，並支援類似 SQL 的查詢語言。 `SELECT` 以及 `WHERE` 在 [上一課](../05-relational-databases/README.md)中會很熟悉，但這並非相同的 SQL 方言或關聯式模型。例如，Cosmos DB 的聯結是在單一項目內進行，而非像關聯式資料表聯結般在容器之間進行。我們會使用本機 Cosmos DB Emulator 練習匯入文件和執行查詢。

文件是由欄位和物件值組成的集合，欄位會描述物件值所代表的內容。以下是一個文件範例。

```json
{
    "firstname": "Eva",
    "age": 44,
    "id": "8c74a315-aebf-4a16-bb38-2430a9896ce5",
    "_rid": "bHwDAPQz8s0BAAAAAAAAAA==",
    "_self": "dbs/bHwDAA==/colls/bHwDAPQz8s0=/docs/bHwDAPQz8s0BAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f95-010a691e01d7\"",
    "_attachments": "attachments/",
    "_ts": 1630544034
}
```

此文件中值得留意的欄位包括： `firstname`, `id`，以及 `age`。其他帶有底線的欄位由 Cosmos DB 產生。

#### 使用 Cosmos DB Emulator 探索資料

請在本機使用 **Azure Cosmos DB for NoSQL** 模擬器，而非付費 Azure 帳戶。 [官方安裝指南](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) 提供 Windows 安裝程式 (64 位元 Windows 10、/11 或 Windows Server 2019、具管理員權限進行安裝、至少 2 GB RAM 和 10 GB 磁碟空間)。按照該指南啟動模擬器，並開啟其本機資料總管。只應在你有權變更憑證和防火牆規則的電腦上安裝。

Linux 和/macOS 使用者應參閱 [模擬器版本和限制](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) 以及 [Linux 模擬器文件](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux)，而不要假設 Windows 步驟可原封不動地套用。不同版本的平台和功能支援各異。請按照憑證匯入指引操作；不要停用 TLS 驗證。本來源指示於 2026 年 12 月審閱；本次更新期間並未實際操作模擬器介面。

模擬器會開啟瀏覽器視窗，當中的 Explorer 檢視可讓你探索文件。

![Cosmos DB Emulator 的 Explorer 檢視](../../../../translated_images/zh-HK/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

建立名為 `SampleDB` 的本機資料庫，以及名為 `Persons` 的容器，並設定分割區索引鍵 `/id`。容器會存放文件。為了確保結果可重現，請使用以下六筆記錄 `PersonsData.json`, <strong>而非</strong> 依版本而異的「Start with Sample」資料集。使用 **New Item**, 一次貼上一個物件，並加入唯一字串 `id` (`"person-1"` ，然後 `"person-6"`)儲存。不要將外層 JSON 陣列整個複製到單一項目中。如果使用大量上載介面，請確認它匯入了六份獨立文件，並產生或保留唯一字串 ID。

![在 Cosmos DB Emulator 中探索範例資料](../../../../translated_images/zh-HK/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### 使用 Cosmos DB Emulator 查詢文件資料

我們亦可按一下新的 SQL Query 按鈕來查詢範例資料， (即由左起第二個按鈕).

`SELECT * FROM c` 會傳回容器中的所有文件。現在加入 where 子句，找出所有年齡未滿 40 歲的人。

`SELECT * FROM c where c.age < 40`

 ![在 Cosmos DB Emulator 中執行 SELECT 查詢，找出 age 欄位值小於 40 的範例資料文件](../../../../translated_images/zh-HK/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

使用隨附的六位人物資料，查詢會傳回 <strong>四份</strong> 文件：Christophe、Prema、Arthur 和 Zoe。較舊的螢幕截圖顯示的是不同的範例；你的結果應以隨附記錄為準。

#### JSON 和文件

JSON 表示物件、陣列和基本值。 `PersonsData.json` 檔案包含以上使用的六個物件。匯入前請確認 ID 是唯一字串，並確認分割區索引鍵；JSON 回應不會自動成為有效的資料庫項目。

API 的 JSON 回應可能需要整理後才能成為資料庫項目：請檢查其結構、識別碼、分割區索引鍵和保留欄位。以下歷史範例代表從 Microsoft Twitter 帳戶擷取並儲存為文件的一則推文。

```json
{
    "created_at": "2021-08-31T19:03:01.000Z",
    "id": "1432780985872142341",
    "text": "Blank slate. Like this tweet if you’ve ever painted in Microsoft Paint before. https://t.co/cFeEs8eOPK",
    "_rid": "dhAmAIUsA4oHAAAAAAAAAA==",
    "_self": "dbs/dhAmAA==/colls/dhAmAIUsA4o=/docs/dhAmAIUsA4oHAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f84-a0958ad901d7\"",
    "_attachments": "attachments/",
    "_ts": 1630537000
}
```

此文件中值得留意的欄位包括： `created_at`, `id`，以及 `text`.

這是一份 **2021 年的歷史 Twitter 快照**, 並非要求你呼叫現今的 X/Twitter API。無需 API 帳戶。匯入隨附的推文物件時，請保留其字串 `id`, `text` 和 `created_at`；省略 Cosmos 產生的 `_rid`, `_self`, `_etag`, `_attachments` 和 `_ts` 欄位。模擬器會產生自己的中繼資料。

## 🚀 挑戰


將以下十筆歷史記錄 `TwitterData.json` 匯入另一個容器：

1. 建立 JSON 檔案的獨立工作副本。對每個物件，保留 `id`, `text` 和 `created_at`；移除以上列出的 Cosmos 產生欄位。
1. 選取 **New Container**, 選擇現有的 `SampleDB` 資料庫，並將容器命名為 `Tweets`.
1. 將分割區索引鍵設定為 `/id`。確認你使用的是 <strong>本機模擬器</strong>, 而非需要付費的 Azure 帳戶。
1. 開啟 `Tweets` 並使用 **Upload Item** 匯入已清理的副本。如果你的模擬器版本沒有大量上載功能，請對每個物件使用 **New Item** 。
1. 執行 `SELECT * FROM c` 並確認有 <strong>十個獨立項目</strong>, 而且每個項目都保留原有的唯一字串 `id`。不要將外層陣列儲存為單一項目。

試着執行幾個 select 查詢，找出 text 欄位中包含 Microsoft 的文件。提示：試試使用 [LIKE 關鍵字](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

參考查詢： `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`。請按照此處所示區分大小寫：隨附的十個推文物件中，有六個包含 `Microsoft`。如果無法使用模擬器，你仍可檢視 JSON，並套用等效的 Python 篩選條件 (`'Microsoft' in item['text']`) 以了解資料，但這 <strong>並不能驗證</strong> Cosmos 查詢是否成功執行。

### 選用的執行階段驗證

維護者提供的輔助工具 [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) 會對已啟動並執行的 **NoSQL** 端點執行這些匯入和查詢。在模擬器模式中，它會建立名稱唯一的驗證資料庫，檢查 `/id` 分割區索引鍵和文件往返情況，然後只刪除該資料庫。它亦會檢查重複項目是否會遭拒並傳回 HTTP 409，以及格式錯誤的查詢是否會傳回 HTTP 400。它不會安裝模擬器、建立 Azure 帳戶或驗證 Data Explorer 介面。

在存放庫根目錄中，將選用相依項目安裝到隔離環境：

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

執行前，請透過環境 `COSMOS_KEY` 私下提供 `COSMOS_ENDPOINT` ，並將 (設定為模擬器的 HTTPS 端點（ `https://localhost:8081/`)預設值）。請按照官方憑證匯入指示操作； `COSMOS_CA_BUNDLE` 可指向受信任的 PEM 憑證套件。切勿停用 TLS 驗證或提交金鑰。預期數量為 **6 位人物、4 位未滿 40 歲的人物、10 則推文，以及 6 筆區分大小寫的 Microsoft 配對**. 缺少相依項目或設定時，檢查結果會顯示為受阻，而非通過。

雲端測試是獨立且明確獲授權的維護者流程，並使用 **無金鑰的 Microsoft Entra 驗證**, 而非 `COSMOS_KEY`獲授權的維護者必須先準備專用的 `dsbeg-validate-*` NoSQL 帳戶、一個 `dsbeg-validation-*` 資料庫，以及空白的 `Persons`/`Tweets` 容器，並設定分割區索引鍵 `/id` 透過 Azure 管理 API 建立。Entra 資料平面權限並不能取代建立資料庫和容器所需的管理權限。請使用 [原生 Cosmos DB 資料平面角色指引](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control)，並將內建的 Data Contributor 角色限制在該專用資料庫。

確認已登入的 CLI 身分和訂用帳戶後，私下提供端點並執行：

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

在此模式下，輔助程式只會匯入和查詢資料；不會建立或刪除已準備好的資料庫。資源擁有者必須刪除專用帳戶/資源群組，並透過一個 `finally` 清理流程，並獨立核實資源已不存在，即使驗證失敗亦然。成功的 API 報告並不能證明已完成清理。切勿為此檢查授予訂用帳戶範圍的權限。

雲端測試可能會產生費用，其結果亦不能證明本機模擬器或其 UI 正常運作。一般拉取請求不得佈建雲端資源或取得 Azure 認證。這些請求可以執行標準程式庫的測試資料和隔離測試，並使用 `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## 複習及自學

- 這個試算表還加入了一些本課程未涵蓋的格式設定和功能。Microsoft 提供了大量 [Excel 文件和影片](https://support.microsoft.com/excel) ，有興趣深入了解的話，可以參閱這些資源。

- 這份架構文件詳細介紹不同類型的非關聯式資料的特性： [非關聯式資料與 NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB 是一種雲端非關聯式資料庫，也可儲存本課程提及的不同 NoSQL 類型。你可在這個 [Cosmos DB Microsoft Learn 模組](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## 作業

[汽水利潤](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->