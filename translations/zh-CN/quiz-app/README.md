# 测验

这些测验是数据科学课程的课前和课后测验，课程位于 https://aka.ms/datascience-beginners

## 添加翻译后的测验集

通过在 `src/assets/translations` 文件夹中创建匹配的测验结构来添加测验翻译。规范测验位于 `src/assets/translations/en`。这些测验分为若干组。请确保编号与相应的测验部分一致。本课程共有 40 个测验，编号从 0 开始。

编辑完译文后，请按照以下约定编辑翻译文件夹中的 index.js 文件，以导入所有文件： `en`.

编辑 `index.js` 文件，在 `src/assets/translations` 中以导入新的翻译文件。

然后，编辑此应用中 `App.vue` 的下拉菜单，以添加你的语言。请确保本地化缩写与该语言的文件夹名称一致。

最后，如果翻译后的课程中存在测验链接，请编辑所有这些链接，将此本地化标记作为查询参数添加进去： `?loc=fr` 例如。



## 项目设置

使用 Node.js 22.22.2+ (22.x), 24.15.0+ (24.x)，或 26+ 并使用 npm。
共享交付检查使用 Node.js 22.24.0 运行。
从以下位置运行这些命令 `quiz-app`:

```sh
npm ci
```

### 编译并热重载以供开发

```sh
npm run serve
```

打开 Vite 通常打印的地址 `http://localhost:5173`.

### 编译并压缩以供生产环境使用

```sh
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

测试验证全部 40 个英文测验 ID 和答案键，以及每道题的
答错、/重试和/完成行为、无效 ID 恢复、语言环境选择、
路由复用和部署基路径。题目会根据每个测验的
数据推进，而不是依据硬编码的问题数量。完成后会隐藏答案按钮。

### 自定义配置

此应用使用 Vue 3、Vue Router 4、vue-i18n 11 和 Vite。请参阅
[Vite 配置参考](https://vite.dev/config/)。Vue CLI 和 Babel
不再需要。测验数据仍保存在 `src/assets/translations`中；它会被渲染
为纯文本，而不会编译为 vue-i18n 消息模板。

默认公共基路径为 `/`。对于子路径部署，请运行
`npm run build -- --base=/quizzes/` (或 `npm run serve -- --base=/quizzes/`
用于本地开发)。路由器历史记录和资源 URL 使用相同的基路径。
将主机配置为提供 `index.html` 用于诸如 `/quiz/0`;
这样的历史路由；对于子路径部署，也应将此回退限定在该子路径范围内。
`public/staticwebapp.config.json` 提供根部署的 Azure Static
Web Apps 历史回退；资源文件不在其中，因此缺失的文件会返回 404。
对于子路径部署，将主机回退更改为 `/quizzes/index.html`.
已弃用的 `routes.json` 配置不会被使用。
部署 `dist`，而不是源文件夹。受跟踪的 `dist` 文件会重新生成
使用 `npm run build`；依赖项或源代码更改后请重新构建。

`?loc=en`, `?loc=es`，且现有的部分 `?loc=fr` 翻译仍然
受支持。未知或重复的区域设置参数会回退到英语。
首页和测验链接会保留所选语言区域。
无效的测验 ID 会显示恢复链接，而不是空测验卡片。

从仓库根目录， `npm run test:browser` 构建隔离的生产
副本，用于 `/` 和 `/quizzes/`，在 Chromium 中测试直接加载和重新加载，然后
检查 Docsify 侧边栏和本地图片。它会删除其构建副本，并
即使失败也会停止本地服务器；它绝不会替换已跟踪的 `dist` 文件。
Docsify 部分需要能够访问固定版本的 CDN 资源，位于 `index.html`.

致谢：感谢这个测验应用的原始版本： https://github.com/arpan45/simple-quiz-vue

## 部署到 Azure

Azure 部署是可选的；课程内容和本地测验不需要
付费云资源。请先查看所选计划、权限和费用。

请按照当前的 [Azure Static Web Apps 快速入门](https://learn.microsoft.com/azure/static-web-apps/getting-started)
连接由你控制的存储库。为此应用使用以下构建设置：

| 设置 | 值 |
| --- | --- |
| 应用位置 | `quiz-app` |
| API 位置 | 留空；此测验应用没有 API |
| 输出位置 | `dist` |
| 构建命令 | `npm run build` |

请检查为你的部署生成的工作流，而不是复制旧的
工作流模板。将部署凭据保存在 GitHub Actions secrets 中，绝不要
放在源文件或笔记本输出中。请使用上文所述的受支持 Node.js 版本
，并安装依赖项，命令为 `npm ci`.

构建会将 `public/staticwebapp.config.json` 复制到 `dist`。请参阅当前的
[配置参考文档](https://learn.microsoft.com/azure/static-web-apps/configuration)
以了解导航回退和子路径部署。部署后，打开并
重新加载直接测验 URL，例如 `/quiz/0?loc=en`；确认缺失的资源 URL
返回 404，而不是 HTML 入口点。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->