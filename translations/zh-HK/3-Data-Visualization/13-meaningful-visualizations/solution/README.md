# 危險關係資料視覺化專案

請使用儲存庫整體設定檔中列出的受支援 Node.js 版本 [INSTALLATION.md](../../../INSTALLATION.md)，該版本亦符合此應用程式的引擎需求。Node.js 已包含 npm。請從此 `solution` 目錄執行以下指令。

## 專案設定

```shell
npm ci
```

### 編譯並在開發期間熱重載

```shell
npm run serve
```

### 編譯並為正式環境壓縮

```shell
npm run build
```

### 使用 ESLint 檢查程式碼

```shell
npm run lint
```

### 自訂設定

請參閱 [Vite 設定參考](https://vite.dev/config/)。
開發伺服器只會在 localhost 上監聽。正式環境檔案會寫入 `dist`。
Vue 的相容性建置會讓課程中的 `vue-d3-network` 元件繼續正常運作
而無須保留已過時的 Vue CLI 相依套件鏈。

### 驗證圖表

在此執行 `npm test` 以對兩個資料集進行身份檢查 (176 個字母和 15 個字元，包括字母 1) 以及拒絕未知名稱。入門範本的 `createLinks()` 仍留作練習。D3 配接器會將節點和連結複製到非響應式模擬狀態中，令 D3 的座標更新不會反覆觸發 Vue 的輸入監視器；其 tick 回呼會更新已渲染的圖表，而卸載時則會停止模擬。

進行瀏覽器檢查時，請使用已批准的瀏覽器安裝流程準備 Playwright Chromium。你可以將 `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` 指向現有的 Chromium 可執行檔，而非下載一個。從儲存庫根目錄開始，在原始碼輸出目錄之外建置兩個應用程式，然後執行：

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

測試會啟動僅限 loopback 的伺服器、封鎖瀏覽器對外部的請求，並檢查節點/連結、動畫、調整大小及拆除流程，並將螢幕截圖儲存至 `3-Data-Visualization/artifacts`，然後關閉瀏覽器和伺服器。建置前請先在兩個應用程式目錄中安裝相依項目；Playwright 僅是 solution 的開發相依項目。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->