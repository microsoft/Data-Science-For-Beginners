# 危險關係資料視覺化專案

若要開始使用，請安裝 npm 和 Node.js **20.19+ 或 22.12+**。安裝相依套件 (`npm ci`)，然後在本機執行專案 (`npm run serve`)。

## 專案設定
```
npm ci
```

### 編譯並為開發環境啟用熱重載
```
npm run serve
```

### 編譯並為正式環境進行壓縮
```
npm run build
```

### 使用 ESLint 檢查程式碼
```
npm run lint
```

### 自訂設定
請參閱 [Vite 設定參考資料](https://vite.dev/config/)。
開發伺服器僅在 localhost 上監聽。正式環境檔案會寫入 `dist`。
Vue 的相容性組建可讓課程中的 `vue-d3-network` 元件正常運作，
而無須保留已過時的 Vue CLI 相依套件鏈。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->