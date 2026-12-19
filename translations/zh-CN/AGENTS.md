# AGENTS.md

## 项目概览

Data Science for Beginners 是由 Microsoft Azure Cloud Advocates 创建的全面课程，包含为期 10 周、共 20 节课。此代码库是一项学习资源，通过基于项目的课程教授数据科学基础知识，其中包括 Jupyter 笔记本、交互式测验和动手作业。

请使用 [study_guide.md](study_guide.md) 了解学习者的学习路径，
[INSTALLATION.md](INSTALLATION.md) 了解支持的环境，
[VALIDATION.md](VALIDATION.md) 了解验收检查，以及
[CHANGELOG.md](CHANGELOG.md) 了解英文内容更新历史。

**关键技术:**

- **Jupyter 笔记本**: 主要学习媒介，使用 Python 3
- **Python 库**: 用于数据分析和可视化的 pandas、numpy、matplotlib
- **Vue&#46;js 3 和 Vite**: 测验应用 (quiz&#45;app 文件夹)
- **Docsify**: 本地文档托管；CDN 资源仍需网络连接
- **Node.js/npm**: 用于 JavaScript 组件的包管理
- **Markdown**: 所有课程内容和文档
- **R 和 SQL**: 独立的 R 示例和本地关系数据练习
- **Azure Machine Learning SDK v2**: 经典表格机器学习；需要单独的 Python 环境并验证实时服务

**架构:**

- 包含大量翻译内容的多语言教育代码库
- 按课程模块组织 (从 1&#45;Introduction 到 6&#45;Data&#45;Science&#45;In&#45;Wild)
- 每节课都包含 README、笔记本、作业和测验
- 独立的 Vue&#46;js 测验应用，用于课前/和课后评估
- 完成文档所述的设置后，可以使用 GitHub Codespaces；代码库中没有已签入的 Dev Container 配置

## 范围与安全

处理英文课程时，请修改编写的源文件，而不是生成的
翻译内容。 `scripts/english-manifest.json` 定义了源文件清单。
其中包含 `quiz-app/src/assets/translations/en` 作为明确例外，不受
翻译目录排除规则的限制。

- 保留所有其他翻译目录、本地化笔记本以及根文档中生成的
  CO&#45;OP TRANSLATOR 块。
- 保留 20 节课的顺序、测验标识符和有意设置的学习者 TODO。
  不要为了让测试通过而把练习改成已完成的解答。
- 在第 18 至 19 节课中保留经典的 Azure Machine Learning。相关的 Foundry 或
  生成式 AI 课程属于可选扩展，不是替代平台。
- 不要将凭据、特定账户的设置、测试生成的数据集、
  模型下载内容或已执行的笔记本输出提交到代码库。
- 仅使用明确授权的 Azure 资源。进行实时测试前，应选定账户、
  订阅、区域和资源所有权；不要为了让测试通过而
  削弱身份验证、策略或共享资源设置。

## 设置命令

### 代码库设置

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Python 环境设置

本地教学配置支持 Python 3&#46;12 和 3&#46;13。CI 也会检查
精确的 CPython 3&#46;13&#46;5 基线；这是较早的可复现性目标，不是
避免应用后续安全补丁的建议。不要混用本地和 Azure ML 依赖配置。
对于 PowerShell，可以在不更改激活策略的情况下使用环境：

对于其他 shell，请按照其中的激活说明操作。

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

以下命令假定目标环境已激活；否则请使用该环境的 `INSTALLATION.md`.
完整解释器路径。将
视为直接依赖项 `requirements.in` 规范，将
视为解析后的配置。对依赖项 `requirements.txt` 更改进行测试，而不是用无版本限制的
安装替换固定版本。 `latest` 测验应用设置

### 使用满足项目

```bash
# Navigate to quiz app
cd quiz-app

# Restore the checked-in dependency versions
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Run automated quiz checks
npm test

# Run lint checks
npm run lint
```

字段要求的 Node&#46;js 版本。Vite `engines` 开发 URL 通常为
；如果端口被占用，请使用服务器打印的地址。 `http://localhost:5173`Docsify 文档服务器
可视化项目设置

### 对于 meaningful&#45;visualizations 等可视化项目

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### 第 13 节课

第 13 节课有意使用 Vue 的兼容构建版本来支持现有的图表 (组件。请确保):

```powershell
# Navigate to starter or solution folder
cd 3-Data-Visualization\13-meaningful-visualizations\starter

# Restore dependencies
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Lint files
npm run lint
```

和
版本相互匹配，并在依赖项或组件更改后运行图表行为 `vue` 测试。 `@vue/compat` 开发工作流
使用 Jupyter 笔记本

## 在代码库根目录启动 Jupyter：

### 导航到所需的课程文件夹

1. 打开 `jupyter notebook`
2. 文件以完成练习
3. 遵循笔记本声明的工作目录和支持数据路径 `.ipynb` 大多数笔记本使用 pandas、numpy 和 matplotlib——请确保已安装这些库
4. 课程结构
5. 每节课通常包含：

### &#45; 主要课程内容，包括理论和示例

&#45; Jupyter 笔记本动手练习

- `README.md` &#45; 或
- `notebook.ipynb` &#45; 练习作业
- `assignment.ipynb` 文件夹——解答笔记本和代码 `assignment.md` 文件夹——辅助视觉素材
- `solution/` 测验应用开发
- `images/` 使用 Vite 的 Vue&#46;js 3 应用，开发期间支持热重载

### 测验存储在

- 每种语言都有自己的翻译文件夹
- en、fr、es 等 `quiz-app/src/assets/translations/`
- 测验编号从 0 开始，递增至 39 (总计 40 个测验)
- 添加翻译 (翻译内容放在代码库根目录下的)

### 文件夹中

- 每种语言都包含与英文版本镜像对应的完整课程结构 `translations/` 签入的 Co&#45;op Translator 配置位于
- ，不是正在运行的工作流。
- 重新生成内容前，请确认维护者的翻译流程。
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`翻译更改属于单独的任务：请阅读该语言的
  并保留生成的结构。不要将其纳入仅针对英文内容的
- 更新。 `AGENTS.md`
  测试说明
  测验应用测试

## 笔记本测试

### 从代码库根目录运行

```bash
cd quiz-app

# Run lint checks
npm run lint

# Check quiz catalog, scoring and routing behavior
npm test

# Test build process
npm run build

# Manual testing: Start dev server and verify quiz functionality
npm run serve
```

### ；输出目录必须位于检出目录之外

- 确保英文资源清单保持 `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` 为最新状态
- 保留有意设置的学习者 TODO 和范围明确的教学例外 `scripts/python-assets.json` 确认数据文件可以访问，并且输出已正确生成
- 检查可视化是否正确呈现
- 运行
- 以测试入门示例和运行器保护措施
- 分别验证 R、电子表格、浏览器和实时 Azure 路径；请参阅 `python -m unittest discover -s scripts -p "test_*.py"` 本地笔记本运行器会将独立配置所需的资源报告为受阻，而不是执行付费服务。普通本地范围内运行成功，并不代表整个课程测试通过。使用
- 仅当所有必需配置都可用时。 `VALIDATION.md`
- 电子表格和数据库测试
  从代码库根目录运行本地数据库和电子表格辅助程序回归测试：
  第二条命令需要 LibreOffice Calc 和 Poppler。它会重新计算临时工作簿副本并渲染图表；缺少引擎时会标记为受阻， `--require-all` 而不是通过。英文工作流会在一个 Linux 配置中运行此门禁，并保留相关证据。Excel UI 演练是单独的检查。
  Cosmos 验证是可选的，并且独立于本地 Python 配置。其辅助程序不会预配 Azure 账户。请先验证所选身份和

### 专用测试目标，使用范围最小的访问权限，并明确指定清理责任人。不要从常规拉取请求作业中运行付费云测试或

门户登录流程。
离线 SDK 作业会安装并检查 ML 和 Cosmos 两种配置，然后在不进行身份验证的情况下运行其契约和隔离测试。实时 ML 服务

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

会在经过审核且版本固定的远程环境中使用课程的评分适配器；
本地 SDK 配置并非该服务运行时。清理前应记录实际有效和
格式错误的 HTTP 响应，而不仅仅是客户端异常。
文档测试

从代码库根目录运行：
这些检查使用英文清单、保留生成的翻译块，并检查本地目标和锚点。Markdown 检查也会覆盖根目录
。它们不能证明所有外部 URL 或托管服务都
可用。进行重大布局或内容更改后，请检查面向学习者的文档渲染结果。
使用

访问实际网站的
测验流程，而不只是空白的
浏览器页面。第 13 节课有单独的图表浏览器测试。在适当情况下，使用
或
来选择已安装且受支持的浏览器。

### 保持沙盒启用，只停止测试创建的进程。

拉取请求自动化

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

是主要的
跨运行时验收工作流。
`AGENTS.md`和
提供补充性的构建
安全检查。

在可行时扩展现有作业，而不是重复执行开销较大的检查。 `npm run test:browser` 确保常规拉取请求检查可复现、无需特权，且不使用 Azure 凭据或付费资源预配。/遵循代码库现有做法固定第三方操作的版本。
不要使用具有特权的
令牌执行拉取请求代码。 `PUPPETEER_EXECUTABLE_PATH` 上传有用的故障诊断信息，但不要包含凭据或私密设置细节。运行时被跳过或受阻，不代表运行时通过。
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` 修复行为时添加直接相关的回归测试。报告
实际测试的修订版本、环境和命令结果。

### 代码质量检查

`.github/workflows/english-curriculum-validation.yml` 代码风格指南
Python `.github/workflows/curriculum-build-validation.yml`
Jupyter 笔记本 `.github/workflows/codeql.yml` Python 代码遵循 PEP 8 风格指南/使用能清楚说明所分析数据的变量名
在代码单元格前添加说明性 Markdown 单元格

- 让代码单元格专注于单一概念或操作
  使用 pandas 处理数据，使用 matplotlib 进行可视化
- 常见导入模式：
  JavaScript `pull_request_target`
  Vue&#46;js
- 遵循现有的 Vue&#46;js 3 组件模式和最佳实践
  ESLint 配置位于
- 使用 Vue 单文件组件
  &#46;vue 文件

### 保持基于组件的架构

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## 提交更改前运行

### Markdown 文档 (使用清晰的标题层级)

- 等。
- 添加带有语言标识符的代码块
- 为图像添加替代文本
- 链接到相关课程和资源
- 保持合理的行长以便阅读
- 定义新的技术术语，解释示例的意义，并将其与前面的概念
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### 联系起来。相比承诺准确性或结果有保证，应优先使用清晰、鼓励性的语言。/在新的学习指南中，应在列表或代码之前介绍各个章节。让代码示例从简单基础开始，逐步增加一个新概念，再展示可复用的

- 操作；同时解释输出和可能出现的错误。
- 保留实用的标题锚点。清楚标注伪代码和历史资料，并确保表格行与列定义保持对应。 `quiz-app/eslint.config.js`
- 如果更改影响学习者 (的学习路径或受支持的学习体验，请更新)
- 和
- 文件组织 `npm run lint` 课程内容位于带编号的文件夹中

### 例如 01&#45;defining&#45;data&#45;science 等

- 解答位于专门的 (# ## ### 子文件夹中)
- 翻译内容在
- 文件夹中镜像英文结构
- 将数据文件保存在
- 或课程专属文件夹中
- 构建和部署
  测验应用部署
  Azure Static Web Apps 部署
- quiz&#45;app 可以部署到 Azure Static Web Apps：
  创建 Azure Static Web App 资源
  连接到 GitHub 代码库
- 配置构建设置：
  应用位置：
- 输出位置： `study_guide.md` 单独配置托管工作流，并验证部署后的深层链接 `CHANGELOG.md` 验证工作流本身不会配置生产托管。
  使用

### ；已弃用的

- 不是受支持的 (配置。现有已跟踪的)
- 是针对生成输出规则的有意例外：请根据最终源代码更改重新构建， `solution/` 切勿从其他分支复制带哈希值的捆绑文件。
- 文档站点 `translations/` GitHub Codespaces
- 此代码库不包含开发容器配置 `data/` 按照

## 在可用的 Codespaces 环境中进行设置

### 通过 GitHub UI 在 Codespace 中打开代码库

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### 明确安装固定版本的 Python 和 JavaScript 依赖项

拉取请求指南

1. 提交前
2. PR 标题格式
3. 使用清晰、描述性强的标题
   - 格式： `quiz-app`
   - 示例： `dist`
4. 必需检查

确保所有代码都能无错误运行
确认参考笔记本和声明的练习设置单元格可以执行； `public/staticwebapp.config.json`保留有意设置的练习和范围明确的教学例外 `routes.json` 确认 Vue&#46;js 应用可以成功构建
检查文档链接是否有效 `quiz-app/dist` 如果修改了测验应用，请进行测试
确认无关的
生成翻译内容保持不变

### 分别检查相关的 R、数据库、电子表格、浏览器和云端门禁；

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### 记录无法执行的检查，不要声称本地运行成功

- 就证明整个课程都能正常运行
- 贡献指南 `INSTALLATION.md` 遵循现有代码风格和模式
- 为复杂逻辑添加说明性注释
- 更新相关文档

## 如果适用，请在不同课程模块中测试更改

### 阅读 CONTRIBUTING&#46;md 文件

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### 其他说明

- 常用库
- pandas `[Component] Brief description`
- 数据处理和分析。
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### 关键技术

- 主要学习媒介，使用 Python 3
- 用于数据分析和可视化的 pandas、numpy、matplotlib
  本地文档托管；CDN 资源仍需网络连接
- 用于 JavaScript 组件的包管理
- 所有课程内容和文档
- 独立的 R 示例和本地关系数据练习
- 包管理/测验应用开发
- 练习作业
  翻译内容放在代码库根目录下的
  文件夹中

### 贡献指南

- 遵循现有代码风格和模式
- 为复杂逻辑添加说明性注释
- 更新相关文档
- 如果适用，请在不同课程模块中测试更改
- 阅读 CONTRIBUTING&#46;md 文件

## 其他说明

### 常用库

- **pandas**: 数据处理和分析
- **numpy**: 数值计算
- **matplotlib**: 数据可视化和绘图
- **seaborn**: 统计数据可视化 (部分课程)
- **scikit-learn**: 机器学习 (高级课程)

### 处理数据文件

- 位于 `data/` 文件夹或课程专属目录中的数据文件
- 大多数笔记本都期望数据文件位于相对路径下
- CSV 文件是主要的数据格式
- 部分课程使用 JSON 展示非关系型数据示例

### 多语言支持

- 仓库中提供 40 多种语言的翻译，并附有 Co-op Translator 使用指南
- Co-op Translator YAML 是一个模板/参考位置在
  `.github/PULL_REQUEST_TEMPLATE/`；它不会从该目录运行
- 翻译位于 `translations/` 包含语言代码的文件夹中
- 测验翻译位于 `quiz-app/src/assets/translations/`

### 开发环境选项

1. <strong>本地开发</strong>: 在本地安装 Python、Jupyter 和 Node.js
2. **GitHub Codespaces**: 在浏览器中托管的开发环境，使用课程明确指定的设置
3. <strong>自定义容器</strong>: 由贡献者管理的环境；未提供 Dev Container 配置
4. <strong>其他笔记本托管平台</strong>: 可选环境，需要自行检查依赖项和执行情况

### 课程内容指南

- 每节课程都可独立学习，同时会建立在前面概念的基础上
- 课前测验用于测试已有知识
- 课后测验用于巩固所学内容
- 作业提供动手练习的机会
- 视觉笔记提供可视化总结

### 常见问题排查

**Jupyter 内核问题:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**npm 安装失败:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**笔记本中的导入错误:**

- 确认已安装所有必需的库
- 本地课程配置使用 Python 3.12 或 3.13；Azure ML 使用单独的依赖配置
- 确保已激活虚拟环境

**Docsify 无法加载:**

- 确认你是在仓库根目录下提供服务
- 检查 `index.html` 是否存在
- 确保网络访问正常 (端口 3000)

### 性能注意事项

- 在笔记本中加载大型数据集可能需要一些时间
- 复杂图表的可视化渲染可能较慢
- Vue.js 开发服务器支持热重载，便于快速迭代
- 生产构建经过优化和压缩

### 安全注意事项

- 不得提交敏感数据或凭据
- 优先使用文档中介绍的无密钥 Azure 身份验证方式。不要将
  账户标识、凭据、私有包源或连接
  字符串放入示例、屏幕截图、笔记本输出或公开报告中。
- 与 Azure 相关的课程可能需要 Azure 账户凭据
- 及时更新依赖项以获取安全补丁

## 参与翻译贡献

- 遵循维护者的翻译流程；在仅更新英文内容时，不要启用或更改
  翻译自动化
- 欢迎手动修正，以提高翻译准确性
- 遵循现有的翻译文件夹结构
- 更新测验链接以包含语言参数： `?loc=fr`
- 测试翻译后的课程，确保正确呈现

## 相关资源

- 主课程： https://aka.ms/datascience-beginners
- Microsoft Learn： https://learn.microsoft.com/training/
- 学生中心： https://learn.microsoft.com/training/student-hub/
- 专属 Discord 频道： https://aka.ms/foundry/discord
- 其他 Microsoft 课程：机器学习入门、人工智能入门、Web 开发入门

## 项目维护

- 定期更新以确保内容保持最新
- 欢迎社区贡献
- 在 GitHub 上跟踪问题
- 课程维护者会审查 PR
- 每月审查和更新内容

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->