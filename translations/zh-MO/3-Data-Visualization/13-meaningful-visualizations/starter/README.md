# 危險關係資料視覺化專案

開始之前，請安裝 npm 和 Node.js **20.19+ 或 22.12+**。安裝相依套件（`npm ci`），然後在本機執行專案（`npm run serve`）。

## 專案設定
```
npm ci
```

### 編譯並在開發時自動重新載入
```
npm run serve
```

### 編譯並壓縮以供正式環境使用
```
npm run build
```

### 使用 ESLint 檢查程式碼
```
npm run lint
```

### 自訂設定
請參閱 [Vite 設定參考](https://vite.dev/config/)。
開發伺服器只會在 localhost 上監聽。正式環境檔案會寫入 `dist`。
Vue 的相容性建置可讓課程中的 `vue-d3-network` 元件正常運作，
而無需保留過時的 Vue CLI 相依套件鏈。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->