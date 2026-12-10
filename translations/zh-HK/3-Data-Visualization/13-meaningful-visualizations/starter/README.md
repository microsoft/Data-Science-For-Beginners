# Dangerous Liaisons 資料視覺化專案

要開始使用，請安裝 npm 和 Node.js **20.19+ 或 22.12+**。安裝依賴套件 (`npm ci`)，然後在本機執行專案 (`npm run serve`)。

## 專案設定
```
npm ci
```

### 編譯並為開發模式啟用熱重載
```
npm run serve
```

### 編譯並為正式環境壓縮檔案
```
npm run build
```

### 使用 ESLint 檢查程式碼
```
npm run lint
```

### 自訂設定
請參閱 [Vite 設定參考](https://vite.dev/config/)。
開發伺服器只會監聽 localhost。本機的正式環境檔案會寫入 `dist`。
Vue 的相容性建置會讓課程中的 `vue-d3-network` 元件繼續運作
而不會保留過時的 Vue CLI 相依套件鏈。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->