# 測驗

這些測驗是以下資料科學課程的課前與課後測驗： https://aka.ms/datascience-beginners

## 新增翻譯版測驗

若要新增測驗翻譯，請在 `src/assets/translations` 資料夾中建立相符的測驗結構。標準測驗位於 `src/assets/translations/en`。這些測驗分為數個組別。請確保編號與正確的測驗章節相符。本課程總共有 40 個測驗，編號從 0 開始。

編輯翻譯後，請依照以下位置的慣例，編輯翻譯資料夾中的 index.js 檔案以匯入所有檔案： `en`.

編輯 `index.js` 檔案（位於 `src/assets/translations` ）以匯入新的翻譯檔案。

接著，編輯此應用程式中 `App.vue` 的下拉選單以新增您的語言。請讓語系縮寫與該語言的資料夾名稱一致。

最後，如果翻譯後的課程中有測驗連結，請編輯所有連結，將此語系作為查詢參數加入： `?loc=fr` 即為一例。



## 專案設定

使用 Node.js 22.22.2 以上版本 (22.x), 24.15.0+ (24.x)，或 26+，並使用 npm。
共用交付檢查是使用 Node.js 22.24.0 執行的。
請從 `quiz-app`:

```sh
npm ci
```

### 編譯並在開發期間熱重新載入

```sh
npm run serve
```

開啟 Vite 顯示的網址，通常是 `http://localhost:5173`.

### 編譯並壓縮以供正式環境使用

```sh
npm run build
```

### 檢查檔案

```sh
npm run lint
```

若要自動修正，請執行 `npm run lint -- --fix`.

### 執行迴歸測試

```sh
npm test
npm audit
```

測試會驗證全部 40 個英文測驗 ID 和答案鍵，以及每個問題的
答錯後的/重試與/完成行為、無效 ID 復原、語系選擇、
題目會依據各測驗的資料推進，而非使用寫死的題目數量。
完成後會隱藏答案按鈕。

### 自訂設定

此應用程式使用 Vue 3、Vue Router 4、vue-i18n 11 和 Vite。請參閱
[Vite 設定參考文件](https://vite.dev/config/)。Vue CLI 和 Babel
不再需要。測驗資料仍存放於 `src/assets/translations`；資料會以
純文字呈現，不會編譯為 vue-i18n 訊息範本。

預設的公開基底路徑為 `/`。若要部署至子路徑，請執行
`npm run build -- --base=/quizzes/` (或 `npm run serve -- --base=/quizzes/`
以進行本機開發)。路由器歷程記錄與資產 URL 會使用相同的基底路徑。
設定主機提供 `index.html` ，以供例如 `/quiz/0`;
若部署於子路徑，該回退規則也應限定在該子路徑範圍內。
`public/staticwebapp.config.json` 提供根路徑部署所需的 Azure Static
Web Apps 歷程記錄回退設定；資產檔案會排除在外，因此找不到的檔案會回傳 404。
若部署至子路徑，請將主機回退規則改為 `/quizzes/index.html`.
已棄用的 `routes.json` 設定不會使用。
部署 `dist`，而非來源資料夾。已追蹤的 `dist` 檔案會重新產生
並透過 `npm run build`；依賴項或來源變更後，請重新建置。

`?loc=en`, `?loc=es`，以及現有的部分 `?loc=fr` 翻譯仍然存在
受到支援。未知或重複的語系參數會回退至英文。
首頁和測驗連結會保留所選的語系。
無效的測驗 ID 會顯示復原連結，而不是空白的測驗卡片。

從儲存庫根目錄， `npm run test:browser` 會建置隔離的正式環境
副本以供 `/` 以及 `/quizzes/`，在 Chromium 中測試直接載入與重新載入，接著
檢查 Docsify 側邊欄和本機圖片。即使失敗，也會移除其建置副本並
即使失敗也會停止本機伺服器；它絕不會取代受版本控制的 `dist` 檔案。
Docsify 部分需要能存取固定版本的 CDN 資產，位於 `index.html`.

致謝：感謝此測驗應用程式的原始版本： https://github.com/arpan45/simple-quiz-vue

## 部署至 Azure

Azure 部署為選用項目；課程內容和本機測驗不需要使用
付費雲端資源。請先檢視所選方案、權限和費用。

請依照最新的 [Azure Static Web Apps 快速入門指南](https://learn.microsoft.com/azure/static-web-apps/getting-started)
連線至您擁有的存放庫。此應用程式請使用以下組建設定：

| 設定 | 值 |
| --- | --- |
| 應用程式位置 | `quiz-app` |
| API 位置 | 留空；此測驗應用程式沒有 API |
| 輸出位置 | `dist` |
| 建置指令 | `npm run build` |

請檢視為您的部署所產生的工作流程，而不要複製舊的
工作流程範本。請將部署憑證存放在 GitHub Actions 機密中，絕不要
放在原始程式檔或筆記本輸出內容中。請使用上文所述的支援 Node.js 版本，並執行以下指令來
安裝相依套件： `npm ci`.

建置作業會複製 `public/staticwebapp.config.json` 到 `dist`。請參閱目前的
[設定參考文件](https://learn.microsoft.com/azure/static-web-apps/configuration)
以了解導覽備援和子路徑部署。部署後，開啟並
重新載入直接的測驗網址，例如 `/quiz/0?loc=en`；確認缺少的資產網址
會回傳 404，而不是 HTML 進入點。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->