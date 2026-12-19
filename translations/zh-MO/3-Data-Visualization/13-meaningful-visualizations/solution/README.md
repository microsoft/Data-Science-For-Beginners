# 危險關係資料視覺化專案

請使用儲存庫全域設定檔中列出的受支援 Node.js 版本，詳見 [INSTALLATION.md](../../../INSTALLATION.md)，該版本亦符合此應用程式的引擎需求。npm 隨 Node.js 一併提供。請在此 `solution` 目錄中執行以下命令。

## 專案設定

```shell
npm ci
```

### 編譯並在開發時熱重載

```shell
npm run serve
```

### 編譯並為正式環境縮小檔案

```shell
npm run build
```

### 使用 ESLint 檢查程式碼

```shell
npm run lint
```

### 自訂設定

請參閱 [Vite 設定參考](https://vite.dev/config/)。
開發伺服器只會監聽 localhost。正式環境檔案會寫入 `dist`。
Vue 的相容性建置可讓課程中的 `vue-d3-network` 元件正常運作，
而無需保留已過時的 Vue CLI 相依套件鏈。

### 驗證圖

執行 `npm test` 此處用於對兩個資料集進行身份檢查 (176 個字母及 15 個字元，包括字母 1) 並拒絕未知名稱。入門版本的 `createLinks()` 仍然是一項練習。D3 介接器會將節點和連結複製到非響應式模擬狀態中，避免 D3 的座標更新反覆觸發 Vue 的輸入監視器；其 tick 回呼會更新已呈現的圖表，而卸載時會停止模擬。

如要進行瀏覽器檢查，請透過已核准的瀏覽器安裝程序準備 Playwright Chromium。你可以將 `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` 指向現有的 Chromium 可執行檔，而非下載一個。從儲存庫根目錄，在原始碼輸出目錄以外的位置建置兩個應用程式，然後執行：

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

測試會啟動一個僅限 loopback 使用的伺服器，封鎖外部瀏覽器請求，並檢查節點/連結、動畫、調整大小及清理，並將截圖儲存至 `3-Data-Visualization/artifacts`，並關閉瀏覽器和伺服器。建置前，請先在兩個應用程式目錄中安裝依賴項；Playwright 僅是 solution 的開發依賴項。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->