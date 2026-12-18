# 顯示機場資料

您取得了一個 [資料庫](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) 使用 [SQLite](https://sqlite.org/index.html) ，其中包含機場的相關資訊。結構描述如下。您將使用 [SQLite 擴充功能](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) 搭配 [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) 來顯示不同城市的機場資訊。

## 操作說明

若要開始進行此作業，您需要先完成幾個步驟：安裝一些工具並下載範例資料庫。

### 設定您的系統

您可以使用 Visual Studio Code 和 SQLite 擴充功能來操作資料庫。

1. 前往 [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) 並依照指示安裝 Visual Studio Code
1. 安裝 [SQLite 擴充功能](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) 請依照 Marketplace 頁面上的指示安裝此擴充功能

### 下載並開啟資料庫

接下來，您將下載並開啟資料庫。

1. 下載 [GitHub 上的資料庫檔案](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) 並將它儲存至某個目錄
1. 開啟 Visual Studio Code
1. 在 SQLite 擴充功能中開啟資料庫，方法是選取 **Ctl-Shift-P** (或 **Cmd-Shift-P** （Mac 上）) 並輸入 `SQLite: Open database`
1. 選取 <strong>從檔案選擇資料庫</strong> 並開啟先前下載的 **airports.db** 檔案
1. 開啟資料庫後 (畫面上不會有任何變化)，請選取 **Ctl-Shift-P** (或 **Cmd-Shift-P** （Mac 上）) 並輸入，以建立新的查詢視窗 `SQLite: New query`

開啟後，您可以在新的查詢視窗中對資料庫執行 SQL 陳述式。您可以使用指令 **Ctl-Shift-Q** (或 **Cmd-Shift-Q** （Mac 上）) 對資料庫執行查詢。

> [!NOTE] 
> 如需 SQLite 擴充功能的詳細資訊，請參閱 [說明文件](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## 資料庫結構描述

資料庫的結構描述是其資料表的設計與結構。 **airports** 資料庫包含兩個資料表： `cities`，其中列出英國和愛爾蘭的城市； `airports`，其中列出所有機場。由於有些城市可能有多個機場，因此建立了兩個資料表來儲存這些資訊。在此練習中，您將使用聯結來顯示不同城市的資訊。

| Cities           |
| ---------------- |
| id (PK，整數) |
| city (文字)      |
| country (文字)   |

| Airports                         |
| -------------------------------- |
| id (PK，整數)                 |
| name (文字)                      |
| code (文字)                      |
| city_id (FK，指向 **Cities 中的 id**) |

## 作業

建立查詢以傳回以下資訊：

1. 「cities」資料表中的 `Cities` 所有城市名稱
1. 「cities」資料表中所有位於愛爾蘭的城市 `Cities` 所有城市
1. 所有機場名稱及其城市與國家
1. 所有位於英國倫敦的機場

## 評分標準

| 優異 | 尚可 | 需要改進 |
| --------- | -------- | ----------------- |
| 四個可執行的唯讀查詢皆能傳回所要求的欄位和正確資料列，並說明未配對的機場 | 至少三個查詢可正常運作，但聯結或解讀方式需要釐清 | 正確的查詢少於三個，或聯結時未使用相符的索引鍵 |

## 參考查詢與檢查

儲存庫已包含 `airports.db`；複製儲存庫後無須再下載。您可以使用支援 SQLite 的編輯器，或 Python 標準函式庫中的 `sqlite3` 在本機進行查詢。請勿編輯資料庫來讓筆數符合預期。

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

使用隨附的版本時，預期會有 **170**, **16**, **180** 和 **6** 筆資料列。共有 181 個機場，但其中一個沒有相符的城市；內部聯結會排除該機場。使用 `LEFT JOIN` 和 `WHERE cities.id IS NULL`找出該機場。若索引鍵不唯一，聯結也可能增加資料列數，因此請務必檢查索引鍵，不要假設資料表的筆數相同。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->