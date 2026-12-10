# 測驗

這些測驗是以下資料科學課程的課前與課後測驗： https://aka.ms/datascience-beginners
## 新增翻譯版測驗

若要新增測驗翻譯，請在以下資料夾中建立對應的測驗結構： `assets/translations` 。原始測驗位於 `assets/translations/en`。測驗分為數個群組。請確保編號與正確的測驗章節一致。本課程共有 40 個測驗，編號從 0 開始。

編輯翻譯後，請依照以下位置的慣例，編輯翻譯資料夾中的 index.js 檔案以匯入所有檔案： `en`.

編輯 `index.js` 檔案，其位於 `assets/translations` ，以匯入新翻譯的檔案。

接著，編輯此應用程式中 `App.vue` 的下拉選單以新增您的語言。請讓語系縮寫與該語言的資料夾名稱一致。

最後，如果翻譯後的課程中有測驗連結，請編輯所有連結，將此語系作為查詢參數加入： `?loc=fr` 即為一例。



## 專案設定

使用 Node.js 22.13.0 以上版本 (22.x), 24+ (24.x)或 26 以上版本，以及 npm。
從以下位置執行這些命令 `quiz-app`:

```sh
npm ci
```

### 編譯並在開發期間熱重新載入

```
npm run serve
```

### 編譯並壓縮以供正式環境使用

```
npm run build
```

### 檢查檔案

```sh
npm run lint
```

若要自動修正，請執行 `npm run lint -- --fix`.

### 執行迴歸測試

```sh
npm test
npm audit
```

測試涵蓋測驗路由、語系選擇、答案回饋及完成流程。

### 自訂設定

此應用程式使用 Vue 3、Vue Router 4、vue-i18n 11 和 Vite。請參閱
[Vite 設定參考文件](https://vite.dev/config/)。Vue CLI 和 Babel
不再需要。測驗資料仍存放於 `src/assets/translations`；資料會以
純文字呈現，不會編譯為 vue-i18n 訊息範本。

預設的公開基底路徑為 `/`。若要部署至子路徑，請執行
`npm run build -- --base=/quizzes/` (或 `npm run serve -- --base=/quizzes/`
以進行本機開發)。路由歷程記錄與資產 URL 使用相同的基底路徑。
請設定主機，讓歷程路由（例如 `index.html` ）提供 `/quiz/0`;
；若部署至子路徑，也請將該備援設定限制在該子路徑內。
現有的 `public/routes.json` 和 favicon 會原封不動地複製至 `dist` 。
請部署 `dist`，而非原始碼資料夾。受版本控制的 `dist` 檔案會重新產生
，使用的命令為 `npm run build`；相依套件或原始碼變更後請重新建置。

`?loc=en`, `?loc=es`，以及現有的部分 `?loc=fr` 翻譯仍
受支援。未知或重複的語系參數會回退為英文。
首頁與測驗連結會保留所選語系。

致謝：感謝此測驗應用程式的原始版本： https://github.com/arpan45/simple-quiz-vue

## 部署至 Azure

以下逐步指南將協助您開始：

1. Fork GitHub 存放庫
確保您的靜態 Web 應用程式程式碼位於 GitHub 存放庫中。請 Fork 此存放庫。

2. 建立 Azure 靜態 Web 應用程式
- 建立 [Azure 帳戶](http://azure.microsoft.com)
- 前往 [Azure 入口網站](https://portal.azure.com) 
- 按一下「建立資源」，然後搜尋「Static Web App」。
- 按一下「建立」。

3. 設定靜態 Web 應用程式
- 基本資訊：訂用帳戶：選取您的 Azure 訂用帳戶。
- 資源群組：建立新的資源群組或使用現有群組。
- 名稱：為您的靜態 Web 應用程式提供名稱。
- 區域：選擇最接近使用者的區域。

- #### 部署詳細資料：
- 來源：選取「GitHub」。
- GitHub 帳戶：授權 Azure 存取您的 GitHub 帳戶。
- 組織：選取您的 GitHub 組織。
- 存放庫：選擇包含靜態 Web 應用程式的存放庫。
- 分支：選取要用於部署的分支。

- #### 建置詳細資料：
- 建置預設值：選擇應用程式使用的架構 (例如 React、Angular、Vue 等).
- 應用程式位置：指定包含應用程式程式碼的資料夾 (例如 / 如果位於根目錄).
- API 位置：如果有 API，請指定其位置 (選用).
- 輸出位置：指定產生建置輸出的資料夾 (例如 build 或 dist).

4. 檢閱並建立
檢閱設定並按一下「建立」。Azure 會設定必要的資源，並在您的存放庫中建立 GitHub Actions 工作流程。

5. GitHub Actions 工作流程
Azure 會自動在您的存放庫中建立 GitHub Actions 工作流程檔案 (.github/workflows/azure-static-web-apps-<name>.yml)。此工作流程會處理建置與部署程序。

6. 監視部署
前往 GitHub 存放庫中的「Actions」分頁。
您應該會看到一個正在執行的工作流程。此工作流程會將靜態 Web 應用程式建置並部署至 Azure。
工作流程完成後，您的應用程式即可透過提供的 Azure URL 使用。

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
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->