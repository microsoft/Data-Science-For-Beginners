# 測驗

這些測驗是以下資料科學課程的課前和課後測驗： https://aka.ms/datascience-beginners
## 新增翻譯後的測驗集

在以下資料夾中建立對應的測驗結構，以新增測驗翻譯： `assets/translations` 資料夾。標準測驗位於 `assets/translations/en`。測驗分為多個組別，請確保編號與正確的測驗部分對應。本課程共有 40 個測驗，編號從 0 開始。

編輯翻譯後，請按照以下慣例編輯翻譯資料夾中的 index.js 檔案，匯入所有檔案： `en`.

編輯 `index.js` 中的 `assets/translations` 檔案，以匯入新增的翻譯檔案。

然後，編輯此應用程式中 `App.vue` 的下拉式選單以新增語言。請確保本地化縮寫與該語言的資料夾名稱一致。

最後，編輯已翻譯課程中所有存在的測驗連結，將此本地化設定加入為查詢參數： `?loc=fr` 例如。



## 專案設定

使用 Node.js 22.13.0+ (22.x), 24+ (24.x)或 26+，以及 npm。
從以下位置執行這些命令： `quiz-app`:

```sh
npm ci
```

### 編譯並在開發時熱重載

```
npm run serve
```

### 編譯並壓縮以用於正式環境

```
npm run build
```

### 檢查檔案的程式碼風格

```sh
npm run lint
```

要自動修正問題，請執行 `npm run lint -- --fix`.

### 執行回歸測試

```sh
npm test
npm audit
```

測試涵蓋測驗路由、語言環境選擇、答案回饋及完成狀態。

### 自訂設定

此應用程式使用 Vue 3、Vue Router 4、vue-i18n 11 和 Vite。請參閱
[Vite 設定參考文件](https://vite.dev/config/)。Vue CLI 和 Babel
不再是必要的。測驗資料仍保存在 `src/assets/translations`中；資料會
以純文字呈現，而不會編譯為 vue-i18n 訊息範本。

預設的公開基底路徑是 `/`。如要部署至子路徑，請執行
`npm run build -- --base=/quizzes/` (或 `npm run serve -- --base=/quizzes/`
以進行本機開發)。路由器歷史記錄和資源 URL 使用相同的基底路徑。
設定主機為以下歷史記錄路由提供 `index.html` ，例如 `/quiz/0`;
；如部署至子路徑，也應將該回退設定限制在該子路徑內。
現有的 `public/routes.json` 和 favicon 會原樣複製至 `dist` 。
請部署 `dist`，而不是原始碼資料夾。受追蹤的 `dist` 檔案會重新產生
，使用 `npm run build`；依賴項或原始碼變更後請重新建置。

`?loc=en`, `?loc=es`，以及現有的部分 `?loc=fr` 翻譯仍然
受到支援。未知或重複的語言環境參數會回退至英文。
首頁和測驗連結會保留所選的語言環境。

致謝：感謝此測驗應用程式的原始版本： https://github.com/arpan45/simple-quiz-vue

## 部署至 Azure

以下逐步指南可協助你開始：

1. Fork GitHub 儲存庫
確保你的靜態網頁應用程式程式碼位於 GitHub 儲存庫中。請 fork 此儲存庫。

2. 建立 Azure Static Web App
- 建立 [Azure 帳戶](http://azure.microsoft.com)
- 前往 [Azure 入口網站](https://portal.azure.com) 
- 按一下「建立資源」，然後搜尋「Static Web App」。
- 按一下「建立」。

3. 設定 Static Web App
- 基本資料：訂用帳戶：選擇你的 Azure 訂用帳戶。
- 資源群組：建立新的資源群組或使用現有的資源群組。
- 名稱：為你的靜態網頁應用程式輸入名稱。
- 區域：選擇最接近使用者的區域。

- #### 部署詳細資料：
- 來源：選擇「GitHub」。
- GitHub 帳戶：授權 Azure 存取你的 GitHub 帳戶。
- 組織：選擇你的 GitHub 組織。
- 儲存庫：選擇包含靜態網頁應用程式的儲存庫。
- 分支：選擇要用於部署的分支。

- #### 建置詳細資料：
- 建置預設值：選擇用來建置應用程式的框架 (例如 React、Angular、Vue 等).
- 應用程式位置：指定包含應用程式程式碼的資料夾 (例如 / 如果位於根目錄).
- API 位置：如果有 API，請指定其位置 (選填).
- 輸出位置：指定產生建置輸出的資料夾 (例如 build 或 dist).

4. 檢閱並建立
檢閱設定並按一下「建立」。Azure 會設定所需資源，並在你的儲存庫中建立 GitHub Actions 工作流程。

5. GitHub Actions 工作流程
Azure 會自動在你的儲存庫中建立 GitHub Actions 工作流程檔案 (.github/workflows/azure-static-web-apps-<name>.yml)。此工作流程會處理建置和部署程序。

6. 監察部署
前往 GitHub 儲存庫中的「Actions」分頁。
你應該會看到一個正在執行的工作流程。此工作流程會建置你的靜態網頁應用程式並將其部署至 Azure。
工作流程完成後，你的應用程式便會在提供的 Azure URL 上線。

### 工作流程檔案範例

以下是 GitHub Actions 工作流程檔案可能的範例：
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "quiz-app" # App source code path
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### 其他資源
- [Azure Static Web Apps 文件](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions 文件](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->