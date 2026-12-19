# 危險關係資料視覺化專案

請使用整個儲存庫共用設定檔中支援的 Node.js 版本，詳情請參閱 [INSTALLATION.md](../../../INSTALLATION.md)；該版本也符合此應用程式的引擎需求。npm 隨 Node.js 一併提供。請從此 `starter` 目錄執行以下命令。

## 專案設定

```shell
npm ci
```

### 編譯並為開發環境啟用熱重載

```shell
npm run serve
```

### 編譯並為正式環境進行壓縮

```shell
npm run build
```

### 使用 ESLint 檢查程式碼

```shell
npm run lint
```

### 自訂設定

請參閱 [Vite 設定參考資料](https://vite.dev/config/)。
開發伺服器僅在 localhost 上監聽。正式環境檔案會寫入 `dist`。
Vue 的相容性組建可讓課程中的 `vue-d3-network` 元件正常運作，
而無須保留已過時的 Vue CLI 相依套件鏈。

`createLinks()` 在 `src/components/Nodes.vue` 中刻意保持未完成狀態：入門範例會顯示 15 個彼此獨立的字元節點，直到你實作它為止。請遵循 [課程中的身分安全演算法](../README.md)；參考解答有 176 個連結。請參閱 [解答驗證說明](../solution/README.md#validate-the-graph) ，以進行兩個應用程式共用的資料集與瀏覽器檢查。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->