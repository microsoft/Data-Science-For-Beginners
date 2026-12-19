# 顯示機場資料

您獲提供一個 [資料庫](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) 建基於 [SQLite](https://sqlite.org/index.html) 其中包含有關機場的資料。下方顯示其結構。您將使用 [SQLite 擴充功能](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) 在 [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) 中顯示不同城市的機場資料。

## 指引

要開始這項作業，您需要先完成幾個步驟：安裝一些工具並下載範例資料庫。

### 設定系統

您可以使用 Visual Studio Code 和 SQLite 擴充功能來操作資料庫。

1. 前往 [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) 並按照指示安裝 Visual Studio Code
1. 安裝 [SQLite 擴充功能](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) 按照 Marketplace 頁面上的指示安裝此擴充功能

### 下載並開啟資料庫

接下來，您將下載並開啟資料庫。

1. 下載 [GitHub 上的資料庫檔案](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) 並將其儲存至某個目錄
1. 開啟 Visual Studio Code
1. 在 SQLite 擴充功能中開啟資料庫，方法是選取 **Ctl-Shift-P** (或 **Cmd-Shift-P** （在 Mac 上）) 然後輸入 `SQLite: Open database`
1. 選取 <strong>從檔案選擇資料庫</strong> 並開啟您先前下載的 **airports.db** 檔案
1. 開啟資料庫後 (畫面上不會出現任何更新)，請選取以下項目以建立新的查詢視窗： **Ctl-Shift-P** (或 **Cmd-Shift-P** （在 Mac 上）) 然後輸入 `SQLite: New query`

開啟後，您可以在新的查詢視窗中執行 SQL 陳述式來查詢資料庫。您可以使用指令 **Ctl-Shift-Q** (或 **Cmd-Shift-Q** （在 Mac 上）) 來對資料庫執行查詢。

> [!NOTE] 
> 如需有關 SQLite 擴充功能的更多資訊，請參閱 [說明文件](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## 資料庫結構

資料庫結構是指其資料表設計和組織方式。 **airports** 資料庫有兩個資料表， `cities`其中列出英國和愛爾蘭的城市，另一個 `airports`則列出所有機場。由於部分城市可能有多個機場，因此建立了兩個資料表來儲存相關資料。在這項練習中，您將使用連接來顯示不同城市的資料。

| 城市           |
| ---------------- |
| id (PK，integer) |
| city (text)      |
| country (text)   |

| 機場                         |
| -------------------------------- |
| id (PK，integer)                 |
| name (text)                      |
| code (text)                      |
| city_id (外鍵，指向 **Cities**) |

## 作業

建立查詢以傳回以下資料：

1. 「 `Cities` 」資料表中的所有城市名稱
1. 「 `Cities` 」資料表中愛爾蘭的所有城市
1. 所有機場名稱及其所屬城市和國家／地區
1. 英國倫敦的所有機場

## 評分標準

| 優秀 | 合格 | 有待改善 |
| --------- | -------- | ----------------- |
| 四個可執行的唯讀查詢均傳回所要求的欄位和正確資料列；並說明未匹配的機場 | 至少三個查詢可正常運作，但連接方式或解讀仍需釐清 | 正確的查詢少於三個，或使用了沒有匹配鍵的連接 |

## 參考查詢與檢查

儲存庫已包含 `airports.db`；複製儲存庫後無需下載。可在本機使用支援 SQLite 的編輯器或 Python 標準程式庫 `sqlite3` 進行查詢。請勿修改資料庫以配合資料筆數。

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

使用隨附的版本時，預期會有 **170**, **16**, **180** 和 **6** 筆資料列。共有 181 個機場，但其中一個沒有匹配的城市；內部連接會排除該機場。使用 `LEFT JOIN` 和 `WHERE cities.id IS NULL`找出該機場。若鍵值並非唯一，連接也可能增加資料列數，因此請務必檢查鍵值，不要假設資料表的大小相同。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->