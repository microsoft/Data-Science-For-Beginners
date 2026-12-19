# 測驗

這些測驗是以下資料科學課程的課前及課後測驗： https://aka.ms/datascience-beginners

## 新增翻譯測驗集

透過在 `src/assets/translations` 資料夾中建立相符的測驗結構，以新增測驗翻譯。標準測驗位於 `src/assets/translations/en`。測驗分為幾個組別。請確保編號與正確的測驗部分一致。本課程共有 40 個測驗，編號由 0 開始。

編輯翻譯後，請編輯翻譯資料夾中的 index.js 檔案，按照以下慣例匯入所有檔案： `en`.

編輯 `index.js` 檔案，以 `src/assets/translations` 匯入新的翻譯檔案。

然後編輯此應用程式中 `App.vue` 的下拉選單，加入你的語言。語言的本地化縮寫須與其資料夾名稱一致。

最後，編輯翻譯課程中所有測驗連結（如有），將此本地化設定加入為查詢參數： `?loc=fr` 例如。



## 專案設定

使用 Node.js 22.22.2 或更新版本 (22.x), 24.15.0+ (24.x)，或 26+ 及 npm。
共用交付檢查使用 Node.js 22.24.0 執行。
在以下位置執行這些指令 `quiz-app`:

```sh
npm ci
```

### 編譯並在開發時熱重載

```sh
npm run serve
```

開啟 Vite 顯示的網址，通常 `http://localhost:5173`.

### 編譯及壓縮以供正式環境使用

```sh
npm run build
```

### 檢查檔案的程式碼風格

```sh
npm run lint
```

如要自動修正，請執行 `npm run lint -- --fix`.

### 執行回歸測試

```sh
npm test
npm audit
```

測試會驗證全部 40 個英文測驗 ID 和答案鍵，以及每條問題的
答錯/重試/完成行為、無效 ID 復原、本地語言選擇，
問題會根據每個測驗的資料推進，而非使用
硬編碼的問題數量。完成後會隱藏答案按鈕。

### 自訂設定

此應用程式使用 Vue 3、Vue Router 4、vue-i18n 11 和 Vite。請參閱
[Vite 設定參考文件](https://vite.dev/config/)。Vue CLI 和 Babel
不再是必要的。測驗資料仍存放於 `src/assets/translations`；資料會以
純文字呈現，而不會編譯為 vue-i18n 訊息範本。

預設的公開基底路徑是 `/`。如要部署至子路徑，請執行
`npm run build -- --base=/quizzes/` (或 `npm run serve -- --base=/quizzes/`
以進行本機開發)。路由器歷史記錄和資產 URL 均使用相同的基底路徑。
設定主機，讓其提供 `index.html` ，供例如 `/quiz/0`;
如部署至子路徑，亦請將此回退設定的範圍限制在該子路徑內。
`public/staticwebapp.config.json` 會提供根目錄部署所需的 Azure Static
Web Apps 歷史記錄回退設定；資產不在此設定涵蓋範圍內，因此找不到的檔案會回傳 404。
如部署至子路徑，請將主機的回退設定改為 `/quizzes/index.html`.
已棄用的 `routes.json` 設定不會使用。
請部署 `dist`，而非原始碼資料夾。受版本控制的 `dist` 檔案會重新產生
使用 `npm run build`；依賴項或原始碼變更後，請重新建置。

`?loc=en`, `?loc=es`，而現有的部分 `?loc=fr` 翻譯仍受支援
不明或重複的語系參數會回退至英文。
首頁和測驗連結會保留已選取的語系。
無效的測驗 ID 會顯示復原連結，而非空白的測驗卡片。

從存放庫根目錄， `npm run test:browser` 會建置隔離的正式環境
副本，以供 `/` 及 `/quizzes/`，並在 Chromium 中測試直接載入及重新載入，然後
檢查 Docsify 側邊欄及本機圖片。它會移除其建置副本，並
即使失敗亦會停止其本機伺服器；絕不會取代已追蹤的 `dist` 檔案。
Docsify 部分需要存取固定版本 CDN 資產所在的 `index.html`.

致謝：感謝此測驗應用程式的原始版本： https://github.com/arpan45/simple-quiz-vue

## 部署至 Azure

Azure 部署是可選的；課程內容和本機測驗不需要
付費雲端資源。請先查看所選方案、權限及費用。

按照目前的 [Azure Static Web Apps 快速入門指南](https://learn.microsoft.com/azure/static-web-apps/getting-started)
以連接你所控制的存放庫。此應用程式請使用以下建置設定：

| 設定 | 值 |
| --- | --- |
| 應用程式位置 | `quiz-app` |
| API 位置 | 留空；這個測驗應用程式沒有 API |
| 輸出位置 | `dist` |
| 建置指令 | `npm run build` |

檢視為你的部署產生的工作流程，而不是複製舊有的
工作流程範本。將部署憑證存放在 GitHub Actions secrets 中，絕不要
放在原始碼檔案或 Notebook 輸出中。使用上文所述的受支援 Node.js 版本，並
使用以下指令安裝相依項目 `npm ci`.

建置程序會複製 `public/staticwebapp.config.json` 到 `dist`。請參閱目前的
[設定參考資料](https://learn.microsoft.com/azure/static-web-apps/configuration)
以了解導覽備援及子路徑部署。部署後，開啟並
重新載入直接測驗網址，例如 `/quiz/0?loc=en`；確認找不到的資產網址
會回傳 404，而非 HTML 入口點。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->