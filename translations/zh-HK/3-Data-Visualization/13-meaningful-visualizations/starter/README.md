# Dangerous Liaisons 資料視覺化專案

請使用儲存庫全域設定檔中列出的受支援 Node.js 版本，網址位於 [INSTALLATION.md](../../../INSTALLATION.md)，該版本亦符合此應用程式的引擎需求。npm 隨 Node.js 一同提供。請在此 `starter` 目錄中執行以下指令。

## 專案設定

```shell
npm ci
```

### 編譯並為開發模式啟用熱重載

```shell
npm run serve
```

### 編譯並為正式環境壓縮檔案

```shell
npm run build
```

### 使用 ESLint 檢查程式碼

```shell
npm run lint
```

### 自訂設定

請參閱 [Vite 設定參考](https://vite.dev/config/)。
開發伺服器只會監聽 localhost。本機的正式環境檔案會寫入 `dist`。
Vue 的相容性建置會讓課程中的 `vue-d3-network` 元件繼續運作
而不會保留過時的 Vue CLI 相依套件鏈。

`createLinks()` in `src/components/Nodes.vue` 刻意未完成：入門範例會顯示 15 個彼此孤立的字元節點，直至你實作它為止。請遵循 [課程中確保身分識別安全的演算法](../README.md)；參考解答有 176 個連結。請參閱 [解答驗證指示](../solution/README.md#validate-the-graph) 以進行兩個應用程式共用的資料集及瀏覽器檢查。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->