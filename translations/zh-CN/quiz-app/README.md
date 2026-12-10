# 测验

这些测验是数据科学课程的课前和课后测验，课程位于 https://aka.ms/datascience-beginners
## 添加翻译后的测验集

通过在 `assets/translations` 文件夹中创建相匹配的测验结构来添加测验翻译。规范测验位于 `assets/translations/en`中。测验分为多个组。请确保编号与正确的测验部分对应。本课程共有 40 个测验，编号从 0 开始。

编辑完译文后，请按照以下约定编辑翻译文件夹中的 index.js 文件，以导入所有文件： `en`.

编辑 `index.js` 中的 `assets/translations` 文件，以导入新翻译的文件。

然后，编辑此应用中 `App.vue` 的下拉菜单，以添加你的语言。请确保本地化缩写与该语言的文件夹名称一致。

最后，如果翻译后的课程中存在测验链接，请编辑所有这些链接，将此本地化标记作为查询参数添加进去： `?loc=fr` 例如。



## 项目设置

使用 Node.js 22.13.0+ (22.x), 24+ (24.x)，或 26+，并使用 npm。
在 `quiz-app`:

```sh
npm ci
```

### 编译并热重载以供开发

```
npm run serve
```

### 编译并压缩以供生产环境使用

```
npm run build
```

### 检查文件格式

```sh
npm run lint
```

要自动修复，请运行 `npm run lint -- --fix`.

### 运行回归测试

```sh
npm test
npm audit
```

测试涵盖测验路由、本地化选择、答案反馈和完成状态。

### 自定义配置

此应用使用 Vue 3、Vue Router 4、vue-i18n 11 和 Vite。请参阅
[Vite 配置参考](https://vite.dev/config/)。Vue CLI 和 Babel
不再需要。测验数据仍保存在 `src/assets/translations`中；它会被渲染
为纯文本，而不会编译为 vue-i18n 消息模板。

默认公共基路径为 `/`。若要部署到子路径，请运行
`npm run build -- --base=/quizzes/` (或 `npm run serve -- --base=/quizzes/`
用于本地开发)。路由历史记录和资源 URL 使用相同的基路径。
将主机配置为提供 `index.html` ，以支持诸如 `/quiz/0`;
这样的历史路由；若部署到子路径，也请将此回退规则限定在该子路径内。
现有的 `public/routes.json` 和网站图标会原样复制到 `dist` 。
部署 `dist`，而不是源文件夹。受版本控制的 `dist` 文件会重新生成
，依赖项或源代码变更后请重新构建。 `npm run build`。现有的不完整

`?loc=en`, `?loc=es`翻译仍受支持。未知或重复的本地化参数将回退为英语。 `?loc=fr` 主页和测验链接会保留所选本地化设置。
感谢原版测验应用的作者：
致谢：感谢这个测验应用的原始版本：

致谢：感谢这个测验应用的原始版本： https://github.com/arpan45/simple-quiz-vue

## 部署到 Azure

以下是帮助你入门的分步指南：

1. 派生 GitHub 仓库
确保静态 Web 应用代码位于你的 GitHub 仓库中。请派生此仓库。

2. 创建 Azure Static Web App
- 创建 [Azure 帐户](http://azure.microsoft.com)
- 前往 [Azure 门户](https://portal.azure.com) 
- 点击“创建资源”，然后搜索“Static Web App”。
- 点击“创建”。

3. 配置 Static Web App
- 基本信息：订阅：选择你的 Azure 订阅。
- 资源组：新建资源组或使用现有资源组。
- 名称：为你的静态 Web 应用指定名称。
- 区域：选择距离用户最近的区域。

- #### 部署详细信息：
- 源：选择“GitHub”。
- GitHub 帐户：授权 Azure 访问你的 GitHub 帐户。
- 组织：选择你的 GitHub 组织。
- 存储库：选择包含静态 Web 应用的仓库。
- 分支：选择要从中部署的分支。

- #### 生成详细信息：
- 生成预设：选择应用所使用的框架 (例如 React、Angular、Vue 等。).
- 应用位置：指定包含应用代码的文件夹 (例如 / 如果它位于根目录).
- API 位置：如果有 API，请指定其位置 (可选).
- 输出位置：指定生成构建输出的文件夹 (例如 build 或 dist).

4. 检查并创建
检查设置并点击“创建”。Azure 将设置所需资源，并在你的仓库中创建 GitHub Actions 工作流。

5. GitHub Actions 工作流
Azure 会自动在你的仓库中创建一个 GitHub Actions 工作流文件 (.github/workflows/azure-static-web-apps-<name>.yml)。此工作流将负责构建和部署流程。

6. 监视部署
前往 GitHub 仓库中的“Actions”选项卡。
你应该会看到一个正在运行的工作流。此工作流会将你的静态 Web 应用构建并部署到 Azure。
工作流完成后，你的应用就会在提供的 Azure URL 上线。

### 工作流文件示例

以下是 GitHub Actions 工作流文件的示例：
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

### 更多资源
- [Azure Static Web Apps 文档](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions 文档](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->