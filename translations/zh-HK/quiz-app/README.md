# 測驗

這些測驗是以下資料科學課程的課前及課後測驗： https://aka.ms/datascience-beginners
## 新增翻譯測驗集

在以下資料夾中建立對應的測驗結構，以新增測驗翻譯： `assets/translations` 資料夾。原版測驗位於 `assets/translations/en`。測驗分為多個組別，請確保編號與正確的測驗部分一致。本課程共有 40 個測驗，編號由 0 開始。

編輯翻譯後，請編輯翻譯資料夾中的 index.js 檔案，按照以下慣例匯入所有檔案： `en`.

編輯 `index.js` 中的 `assets/translations` 檔案，以匯入新翻譯的檔案。

然後編輯此應用程式中 `App.vue` 的下拉選單，加入你的語言。語言的本地化縮寫須與其資料夾名稱一致。

最後，編輯翻譯課程中所有測驗連結（如有），將此本地化設定加入為查詢參數： `?loc=fr` 例如。



## 專案設定

使用 Node.js 22.13.0 或以上版本 (22.x), 24+ (24.x)，或 26 以上版本，以及 npm。
從以下位置執行這些指令： `quiz-app`:

```sh
npm ci
```

### 編譯並在開發時熱重載

```
npm run serve
```

### 編譯及壓縮以供正式環境使用

```
npm run build
```

### 檢查檔案的程式碼風格

```sh
npm run lint
```

如要自動修正，請執行 `npm run lint -- --fix`.

### 執行回歸測試

```sh
npm test
npm audit
```

測試涵蓋測驗路由、語言地區選擇、答案回饋及完成狀態。

### 自訂設定

此應用程式使用 Vue 3、Vue Router 4、vue-i18n 11 和 Vite。請參閱
[Vite 設定參考文件](https://vite.dev/config/)。Vue CLI 和 Babel
不再是必要的。測驗資料仍存放於 `src/assets/translations`；資料會以
純文字呈現，而不會編譯為 vue-i18n 訊息範本。

預設的公開基礎路徑為 `/`。如要部署至子路徑，請執行
`npm run build -- --base=/quizzes/` (或 `npm run serve -- --base=/quizzes/`
用於本機開發)。路由歷史記錄和資源 URL 均使用相同的基礎路徑。
設定主機為以下歷史記錄路由提供 `index.html` ，例如 `/quiz/0`;
；部署至子路徑時，也須將該後備處理的範圍限制於該子路徑。
現有的 `public/routes.json` 和 favicon 會原封不動地複製至 `dist` 。
部署 `dist`，而不是原始碼資料夾。已追蹤的 `dist` 檔案會
使用以下指令重新產生： `npm run build`；相依套件或原始碼變更後請重新建置。

`?loc=en`, `?loc=es`，以及現有的部分 `?loc=fr` 翻譯仍然
受支援。未知或重複的語言地區參數會退回使用英文。
首頁及測驗連結會保留所選的語言地區設定。

致謝：感謝此測驗應用程式的原始版本： https://github.com/arpan45/simple-quiz-vue

## 部署至 Azure

以下是助你開始使用的逐步指南：

1. Fork GitHub 儲存庫
確保你的靜態 Web 應用程式程式碼位於你的 GitHub 儲存庫中。請 Fork 此儲存庫。

2. 建立 Azure Static Web App
- 建立 [Azure 帳戶](http://azure.microsoft.com)
- 前往 [Azure 入口網站](https://portal.azure.com) 
- 按一下「建立資源」，然後搜尋「Static Web App」。
- 按一下「建立」。

3. 設定 Static Web App
- 基本資料：訂閱：選擇你的 Azure 訂閱。
- 資源群組：建立新的資源群組或使用現有的資源群組。
- 名稱：為你的靜態 Web 應用程式提供名稱。
- 區域：選擇最接近使用者的區域。

- #### 部署詳細資料：
- 來源：選擇「GitHub」。
- GitHub 帳戶：授權 Azure 存取你的 GitHub 帳戶。
- 組織：選擇你的 GitHub 組織。
- 儲存庫：選擇包含你的靜態 Web 應用程式的儲存庫。
- 分支：選擇你要部署的來源分支。

- #### 建置詳細資料：
- 建置預設值：選擇用來建置應用程式的框架 (例如 React、Angular、Vue 等).
- 應用程式位置：指定包含應用程式程式碼的資料夾 (例如 / 如果位於根目錄).
- API 位置：如果你有 API，請指定其位置 (可選).
- 輸出位置：指定產生建置輸出的資料夾 (例如 build 或 dist).

4. 檢閱並建立
檢閱你的設定，然後按一下「建立」。Azure 會設定所需資源，並在你的儲存庫中建立 GitHub Actions 工作流程。

5. GitHub Actions 工作流程
Azure 會自動在你的儲存庫中建立 GitHub Actions 工作流程檔案 (.github/workflows/azure-static-web-apps-<name>.yml)。此工作流程會處理建置和部署程序。

6. 監察部署
前往 GitHub 儲存庫中的「Actions」分頁。
你應該會看到一個正在執行的工作流程。此工作流程會建置你的靜態 Web 應用程式並將其部署至 Azure。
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
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->