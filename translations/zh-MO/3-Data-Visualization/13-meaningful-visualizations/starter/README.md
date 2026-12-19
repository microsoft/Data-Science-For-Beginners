# 危險關係資料視覺化專案

請使用儲存庫全域設定檔中列出的支援 Node.js 版本，詳見 [INSTALLATION.md](../../../INSTALLATION.md)，此版本亦符合此應用程式的引擎要求。npm 隨 Node.js 一併提供。請從此 `starter` 目錄執行以下指令。

## 專案設定

```shell
npm ci
```

### 編譯並在開發時自動重新載入

```shell
npm run serve
```

### 編譯並壓縮以供正式環境使用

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
Vue 的相容性建置可讓課程中的 `vue-d3-network` 元件正常運作，
而無需保留過時的 Vue CLI 相依套件鏈。

`createLinks()` in `src/components/Nodes.vue` 刻意保持未完成：初始版本會顯示 15 個互不相連的字元節點，直至你完成實作。請遵循 [課程中的身份安全演算法](../README.md)；參考解決方案有 176 個連結。請參閱 [解決方案驗證指引](../solution/README.md#validate-the-graph) 以查看兩個應用程式共用的資料集及瀏覽器檢查。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->