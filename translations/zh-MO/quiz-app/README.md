# 測驗

這些測驗是以下資料科學課程的課前和課後測驗： https://aka.ms/datascience-beginners

## 新增翻譯後的測驗集

新增測驗翻譯的方法是在 `src/assets/translations` 資料夾。標準測驗位於 `src/assets/translations/en`。測驗分為多個組別。請確保編號與正確的測驗部分相符。本課程共有 40 個測驗，編號由 0 開始。

編輯翻譯後，請按照以下慣例編輯翻譯資料夾中的 index.js 檔案，匯入所有檔案： `en`.

請編輯 `index.js` 檔案，並在 `src/assets/translations` 匯入新的翻譯檔案。

然後，編輯此應用程式中 `App.vue` 的下拉式選單以新增語言。請確保本地化縮寫與該語言的資料夾名稱一致。

最後，編輯已翻譯課程中所有存在的測驗連結，將此本地化設定加入為查詢參數： `?loc=fr` 例如。



## 專案設定

使用 Node.js 22.22.2 或以上版本 (22.x), 24.15.0+ (24.x)，或 26+ 及 npm。
共用交付檢查是在 Node.js 22.24.0 上執行的。
請從以下位置執行這些命令 `quiz-app`:

```sh
npm ci
```

### 編譯並在開發時熱重載

```sh
npm run serve
```

開啟 Vite 顯示的網址，通常 `http://localhost:5173`.

### 編譯並壓縮以用於正式環境

```sh
npm run build
```

### 檢查檔案的程式碼風格

```sh
npm run lint
```

要自動修正問題，請執行 `npm run lint -- --fix`.

### 執行回歸測試

```sh
npm test
npm audit
```

測試會驗證全部 40 個英文測驗 ID 及答案鍵，以及每條問題在
答錯時、/重試時及/完成時的行為、無效 ID 復原、語言地區選擇、
路由重用及部署基址。問題會根據各測驗的
資料推進，而非使用硬編碼的問題數量。完成後會隱藏答案按鈕。

### 自訂設定

此應用程式使用 Vue 3、Vue Router 4、vue-i18n 11 和 Vite。請參閱
[Vite 設定參考文件](https://vite.dev/config/)。Vue CLI 和 Babel
不再是必要的。測驗資料仍保存在 `src/assets/translations`中；資料會
以純文字呈現，而不會編譯為 vue-i18n 訊息範本。

預設的公開基底路徑為 `/`。如要部署至子路徑，請執行
`npm run build -- --base=/quizzes/` (或 `npm run serve -- --base=/quizzes/`
供本機開發使用)。路由歷程記錄和資產 URL 會使用相同的基底路徑。
設定主機提供 `index.html` 以供歷程路由使用，例如 `/quiz/0`;
如要部署至子路徑，亦請將該備援設定的適用範圍限制於該子路徑。
`public/staticwebapp.config.json` 為根目錄部署提供 Azure Static
Web Apps 歷程備援設定；資產不包括在內，因此不存在的檔案會回傳 404。
如要部署至子路徑，請將主機的備援設定改為 `/quizzes/index.html`.
已棄用的 `routes.json` 設定不會被使用。
請部署 `dist`，而非來源資料夾。已追蹤的 `dist` 檔案會透過
指令 `npm run build`重新產生；相依項或來源變更後，請重新建置。

`?loc=en`, `?loc=es`，而現有的部分 `?loc=fr` 翻譯仍然
受支援。未知或重複的地區設定參數會回退至英文。
首頁和測驗連結會保留所選的地區設定。
無效的測驗 ID 會顯示復原連結，而非空白的測驗卡片。

從存放庫根目錄， `npm run test:browser` 建立隔離的正式環境
副本供 `/` 及 `/quizzes/`，在 Chromium 中測試直接載入和重新載入，然後
檢查 Docsify 側邊欄及本機圖片。它會移除其建置副本並
即使失敗亦會停止本機伺服器；絕不會取代受版本控制的 `dist` 檔案。
Docsify 部分需要存取固定版本的 CDN 資產，位於 `index.html`.

致謝：感謝此測驗應用程式的原始版本： https://github.com/arpan45/simple-quiz-vue

## 部署至 Azure

Azure 部署屬可選項；課程及本地測驗毋須使用
付費雲端資源。請先檢視所選方案、權限及費用。

按照目前的 [Azure Static Web Apps 快速入門](https://learn.microsoft.com/azure/static-web-apps/getting-started)
以連接由你控制的存放庫。此應用程式請使用以下建置設定：

| 設定 | 值 |
| --- | --- |
| 應用程式位置 | `quiz-app` |
| API 位置 | 留空；此測驗應用程式沒有 API |
| 輸出位置 | `dist` |
| 建置指令 | `npm run build` |

請檢視為你的部署產生的工作流程，而不要複製舊有的
工作流程範本。請將部署憑證存放在 GitHub Actions 機密中，切勿
放在原始碼檔案或筆記本輸出中。請使用上文所述的支援 Node.js 版本；安裝相依項目時
請使用 `npm ci`.

建置程序會複製 `public/staticwebapp.config.json` 至 `dist`。請參閱目前的
[設定參考文件](https://learn.microsoft.com/azure/static-web-apps/configuration)
以支援導覽回退及子路徑部署。部署後，開啟並
重新載入直接測驗網址，例如 `/quiz/0?loc=en`；確認缺失的資產網址
會傳回 404，而非 HTML 入口點。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->