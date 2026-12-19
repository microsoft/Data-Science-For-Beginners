# 《危險關係》資料視覺化專案

請使用儲存庫全域設定檔中所列的受支援 Node.js 版本，詳見 [INSTALLATION.md](../../../INSTALLATION.md)，該版本也符合此應用程式的引擎需求。npm 隨附於 Node.js。請從此 `solution` 目錄。

## 專案設定

```shell
npm ci
```

### 編譯並在開發時進行熱重載

```shell
npm run serve
```

### 編譯並縮小程式碼以供正式環境使用

```shell
npm run build
```

### 使用 ESLint 檢查程式碼

```shell
npm run lint
```

### 自訂設定

請參閱 [Vite 設定參考](https://vite.dev/config/)。
開發伺服器僅會在 localhost 上監聽。正式環境檔案會寫入 `dist`。
Vue 的相容性建置可讓課程中的 `vue-d3-network` 元件正常運作
而無須保留已過時的 Vue CLI 相依鏈。

### 驗證圖表

執行 `npm test` ，以在此對兩個資料集進行身分檢查 (176 個字母和 15 個字元，其中包含字母 1) 並拒絕未知名稱。入門範例的 `createLinks()` 仍是一項練習。D3 配接器會將節點和連結複製到非響應式的模擬狀態中，因此 D3 的座標更新不會反覆觸發 Vue 的輸入監視器；其 tick 回呼會重新整理呈現的圖形，而卸載時則會停止模擬。

進行瀏覽器檢查時，請使用您核准的瀏覽器安裝流程準備 Playwright Chromium。您可以將 `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` 指向現有的 Chromium 可執行檔，而不必下載新的。請從存放庫根目錄在原始碼輸出目錄之外建置兩個應用程式，然後執行：

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

測試會啟動僅限迴送介面的伺服器、封鎖外部瀏覽器請求，並檢查節點/連結、動畫、調整大小與拆除流程，並將螢幕截圖儲存至 `3-Data-Visualization/artifacts`，並關閉瀏覽器與伺服器。建置前請先在兩個應用程式目錄中安裝相依套件；Playwright 僅是解決方案的開發相依套件。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->