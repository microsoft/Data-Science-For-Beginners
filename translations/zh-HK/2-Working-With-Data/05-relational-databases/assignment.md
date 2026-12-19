# 顯示機場資料

你獲提供一個 [資料庫](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) 以 [SQLite](https://sqlite.org/index.html) ，當中包含機場資料。資料庫結構如下。你會使用 [SQLite 擴充功能](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) 在 [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) 中顯示不同城市的機場資料。

## 指示

要開始這項作業，你需要先完成幾個步驟。你需要安裝一些工具，並下載範例資料庫。

### 設定系統

你可以使用 Visual Studio Code 和 SQLite 擴充功能來操作資料庫。

1. 前往 [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) 並按照指示安裝 Visual Studio Code
1. 安裝 [SQLite 擴充功能](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) 請按照 Marketplace 頁面的指示安裝擴充功能

### 下載並開啟資料庫

接下來，你會下載並開啟資料庫。

1. 下載 [GitHub 上的資料庫檔案](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) 並將它儲存至某個目錄
1. 開啟 Visual Studio Code
1. 在 SQLite 擴充功能中開啟資料庫，方法是選擇 **Ctl-Shift-P** (或 **Cmd-Shift-P** （Mac 上）) 然後輸入 `SQLite: Open database`
1. 選擇 <strong>從檔案選擇資料庫</strong> 並開啟你之前下載的 **airports.db** 檔案
1. 開啟資料庫後 (你不會看到畫面有任何更新)，請選擇以下指令以建立新的查詢視窗 **Ctl-Shift-P** (或 **Cmd-Shift-P** （Mac 上）) 然後輸入 `SQLite: New query`

開啟後，你可以在新的查詢視窗中對資料庫執行 SQL 陳述式。你可以使用指令 **Ctl-Shift-Q** (或 **Cmd-Shift-Q** （Mac 上）) 對資料庫執行查詢。

> [!NOTE] 
> 如要進一步了解 SQLite 擴充功能，請參閱 [說明文件](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## 資料庫結構

資料庫結構是指資料表的設計和結構。 **airports** 資料庫有兩個資料表， `cities`當中包含英國和愛爾蘭城市清單，而 `airports`則包含所有機場的清單。由於部分城市可能有多個機場，因此建立了兩個資料表來儲存這些資料。在這項練習中，你會使用聯結來顯示不同城市的資料。

| 城市           |
| ---------------- |
| id (PK，整數) |
| city (文字)      |
| country (文字)   |

| 機場                         |
| -------------------------------- |
| id (PK，整數)                 |
| name (文字)                      |
| code (文字)                      |
| city_id (外鍵，參照 **Cities 資料表中的 id**) |

## 作業

建立查詢，以傳回以下資料：

1. 「 `Cities` 」資料表中的所有城市名稱
1. 「 `Cities` 」資料表中愛爾蘭的所有城市
1. 所有機場名稱及其所在城市和國家
1. 英國倫敦的所有機場

## 評分準則

| 優秀 | 合格 | 有待改善 |
| --------- | -------- | ----------------- |
| 四個可執行的唯讀查詢均傳回所要求的欄位和正確資料列；並說明沒有配對的機場 | 至少三個查詢可正常運作，但聯結或解讀仍需要釐清 | 少於三個查詢正確，或聯結時沒有使用相符的鍵 |

## 參考查詢和檢查

存放庫已包含 `airports.db`；複製存放庫後無須下載。支援 SQLite 的編輯器或 Python 標準程式庫中的 `sqlite3` 可在本機查詢資料。請勿修改資料庫以令筆數符合預期。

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

使用隨附版本時，預期會有 **170**, **16**, **180** 和 **6** 筆資料列。機場共有 181 個，但其中一個沒有相符的城市；內部聯結會排除它。使用 `LEFT JOIN` 和 `WHERE cities.id IS NULL`找出該機場。若鍵值不唯一，聯結亦可能增加資料列數目，因此務必檢查鍵值，不要假設各資料表的大小相同。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->