# 验证英语课程

课程包含可运行的参考示例、有意不完整的学生
练习，以及需要浏览器、电子表格、R 或 Azure 帐户的活动。
这些需要不同的检查。Python 成功导入或 JavaScript 构建成功并
不能证明每节课都能正常运行。

首先遵循 [INSTALLATION.md](INSTALLATION.md) 。使用隔离的 Python 环境
并采用仓库中已检入的依赖配置文件。本地配置文件与
[Azure Machine Learning SDK 配置文件](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
云端课程仍然是 Azure ML Studio 和 SDK v2 中的经典表格机器学习，
而不是迁移到其他 AI 平台。

## 仅限英语内容

`scripts/english-manifest.json` 用于标识英语课程和交付
源文件。 `scripts/python-assets.json` 按用途和执行
要求对笔记本分类。在
`quiz-app/src/assets/translations/en`下方纳入编写的英语测验目录；排除所有非英语目录、
根目录/嵌套的翻译目录，以及 `translated_images`.
生成的 `artifacts` 目录，以免将本地验证输出
计入课程源文件。

不要为了获得通过结果而填写学生 TODO。不要把准备作业中
有意设置缺陷的 HTML 表单当作参考答案来修复。不要修改根文件中的
生成的翻译部分。添加英语资源时，请更新其清单和验收检查。
添加英语资源时，请更新其清单和验收检查。

## 本地 Python 示例

在仓库根目录中运行：

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

示例测试会从仓库根目录、脚本所在目录
和无关目录启动脚本；检查有意义的结果以及六个实际的 PNG
文件。它们还会覆盖重定向的 Windows 输出以及鸟类工作流的
交互式/和非交互模式。生成的文件会保存在临时目录中。

固定版本的配置文件已在 Windows、/Python 3.13 上完成解析；仅限 Windows 的依赖项
已相应标注。CI 会在全新的 Linux 和 Windows 环境中安装该配置文件，
用于精确的 CPython 3.13.5 教学基线和当前的 3.12/及 3.13 维护
版本。较旧的基线并非安全更新建议；请参阅
[INSTALLATION.md](INSTALLATION.md)。请记录每个作业实际使用的解释器版本和
结果，而不要根据不同的本地运行推断兼容性。
`requirements.in` 记录直接依赖项的版本范围；维护者应有计划地解析
并测试变更，而不是为了解决单个软件包的问题取消整个环境的固定版本。
此教学配置文件固定使用 pandas 2.3。另有一个独立的 Linux/CPython 3.13.5
兼容性作业，仅将 pandas 升级到当前的 3.x 版本，并在不更改教学锁定文件的情况下
运行相同的检查。请单独报告该作业实际使用的
pandas 版本和结果。

## 使用全新内核的笔记本

首先验证结构并报告每项资源的用途：

```console
python scripts/validate_notebooks.py
```

执行经过审核的本地 Python 参考笔记本：

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

使用 `--only <path-fragment>` 进行有针对性的重新运行。运行器使用当前解释器的
内核，而不是用户任意安装的 Jupyter 内核。它会将辅助
资源复制到临时目录，从每个笔记本声明的位置运行，
限制单元格运行时间，并将执行后的笔记本以及 `notebook-results.json`
写入仓库之外。它绝不会将执行输出写入课程源文件。

意外错误会导致运行失败。数据准备课程中有意设置的
教学异常会按单元格和异常类型标明；这并不意味着
可以放行所有错误。安装/shell 单元格会被本地执行
流程拒绝。运行分析前请先安装依赖项。

准确 <strong>通过</strong>, <strong>失败</strong>, <strong>受阻</strong>, <strong>有意设置的练习</strong>, 或
<strong>结构检查通过</strong> 的情况。结构检查通过并不代表有执行证据。
在完成各自独立的检查前，云端和 R 笔记本条目在 Python 运行器中仍会
受阻。 `--require-all` 如果参考
条目仍处于受阻状态，则返回失败；通常的本地命令有意只测试其
声明的本地范围。

## 图表、R、数据库和作业

运行绘图笔记本后，除了检查退出状态，还要检查图表：
单位、标签、聚合方式、图例、稀疏分组警告和结论都必须
与数据相符。仅凭图像非空无法确认图表正确。

请遵循 [英语 R 指南](3-Data-Visualization/R/README.md) ，并在真实的 R
环境中操作。Python 结果和历史图像无法验证 R 代码。运行
无需安装依赖项的示例，并使用 `Rscript --vanilla`，然后检查生成的图表。

请使用全新的本地测试数据和提供的机场
数据库验证 SQL 示例，包括预期的联接计数。电子表格练习需要真实的
电子表格应用或兼容的计算引擎；ZIP 完整性并不能
证明公式或图表正确。检查公式课程时，不要启用工作簿宏。对于开放式
分析，应遵循每项作业的评分标准，而不是要求学习者得出完全相同的结论。
对于开放式分析，应遵循每项作业的评分标准，而不是要求学习者得出完全相同的结论。

### 电子表格重新计算与渲染

可重复的电子表格检查要求安装 LibreOffice Calc 和
Poppler 工具 (`pdftotext` ，以及 `pdftoppm`)。它使用课程第 6 课财务工作簿和第 16 课通信工作簿的
可丢弃副本：

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

运行器会删除缓存的公式答案，要求 Calc 重新计算，并检查
毛利润和平均值计算。它还会在单独的副本中更改输入值，以验证公式和图表系列会更新。
此外，它会将通信图表渲染为 PDF 和 PNG，并检查预期的图表标签。
报告和可丢弃工作簿会写入
；源工作簿
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`的哈希值必须保持不变。
源工作簿哈希值必须保持不变。

缺少引擎时会返回退出代码 2，并标记为 <strong>受阻</strong>, 而非通过。无头模式下的
Calc 通过只能证明计算和渲染兼容，不能证明 Microsoft
Excel UI 的行为。请单独记录在 Excel 中输入公式、
更改图表数据并观察结果数值和标签的操作过程。

### Cosmos DB for NoSQL

可选的 Cosmos 配置文件与本地 Python 环境分开：

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

这些单元测试会检查测试数据、端点限制、清理责任和
错误处理，不会连接服务。它们无法证明 Emulator 或 Azure 帐户
能够正常工作。

对于已有的本地 Emulator，请私下设置 `COSMOS_KEY` ，并在必要时通过
信任其证书。不要禁用 TLS `COSMOS_CA_BUNDLE` 验证。默认端点是
。 `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

此外，实时 Azure 测试还需要明确授权的专用
`dsbeg-validate-*` 帐户、一个 `dsbeg-validation-*` 数据库，以及 `Persons` 和
`Tweets` 带有分区键的容器 `/id`。请通过管理 API 配置这些资源，
使用范围最小的数据平面权限，并私下将 `COSMOS_ENDPOINT`
设置为该帐户的 HTTPS 端点。请将下方占位符替换为
已验证的测试订阅和数据库：

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

运行器会检查六个人、四个未满 40 岁的人、十条推文以及六条
区分大小写的 Microsoft 匹配结果。它要求重复项目返回 HTTP 409，
格式错误的查询返回 HTTP 400，并验证测试数据文件
未发生更改。报告中不包含凭据和提供商的原始错误文本。

云端辅助工具不会配置或删除已准备好的帐户/数据库：
经授权的资源组所有者必须删除这些测试资源并确认
清理完成，即使测试失败也不例外。本地 Emulator 路径只会删除它自己的
临时数据库。缺少依赖项或选择加入标志时，状态为 <strong>受阻</strong>, 而非
通过。实时 NoSQL SDK 证据不等同于 Emulator UI 证据。

## 英语测验、网站和 PDF

分别使用根目录和测验的锁定文件安装依赖项：

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

使用根目录中列出的英语验证命令 `package.json` 检查
目录、本地链接和浏览器。运行第 13 课的 lint/构建和图结构
行为检查，分别在其入门代码和/解答目录中进行。练习完成前没有边的入门代码
是有意如此；参考答案将边分配给错误角色则不是。
参考答案将边分配给错误角色则不是。

对于 Markdown 变更，请运行：

```console
npm run test:markdown
npm run validate:markdown
```

质量检查会使用英语清单，并纳入根目录中的
`AGENTS.md`。它会检查标题结构、带标签且闭合的代码围栏、
表格列、保证内容块易读所需的间距、空链接以及本地
目标/锚点。生成的翻译块会被排除，且不会导致
报告的源代码行号发生偏移。仍需人工审查说明的
含义、图表描述的无障碍性或科学
主张；lint 工具无法确认事实是否准确。

入门 Python 测试套件还会独立执行三个经过审核的示例，
并检查 `study_guide.md` 其计算结果和空输入时的
行为。它不会执行从 Markdown 复制的任意 shell 命令。

浏览器验收包括第一个和最后一个英语测验、无效 ID、
评分/完成状态、直接重新加载以及文档所述的部署基路径。网站
检查包括导航和有代表性的本地图片。请保持非英语内容的
行为不变，不要编辑其生成的内容。

PDF 验收必须检查完整的 20 个章节、有代表性的文本和
图像以及链接目标，而不能只检查 `%PDF-` 文件签名。分发的 PDF 中的链接
不得暴露开发者本地检出目录的路径。生成的 PDF 和隔离的
测试构建不属于源代码变更；不要提交它们。现有已跟踪的
`quiz-app/dist` 是一个有意保留的例外：请从最终源文件重新生成
它，使用 `npm --prefix quiz-app run build`，绝不要从其他分支复制构建包。

## Azure Machine Learning 实时检查

在请求云端作业之前，先运行 [第 19 课离线测试](5-Data-Science-In-Cloud/19-Azure/README.md)
。这些测试会在不访问网络的情况下构造真实的 SDK 实体，并验证源架构、确定性拆分和评分负载。
它们不需要网络访问，并会验证源架构、确定性拆分和评分负载。
它们 <strong>不能</strong> 证明 Azure 权限、训练、模型注册或推理正常。

进行实时验收时，请明确选择订阅、工作区/资源
组和区域，然后验证权限、配额、SKU 可用性及预算。
使用带唯一标记的测试运行；训练节点最少为零、最多为一个；限制
AutoML 试验次数和运行时间；可选用短期有效且经过身份验证的 HTTPS 推理端点。
绝不要重复使用他人的端点，也不要为了让测试通过而放宽组织策略。
绝不要重复使用他人的端点，也不要为了让测试通过而放宽组织策略。

记录源文件和派生文件的哈希值、数据/模型/环境版本、父级/子级
作业 ID、有限的评估指标、评分响应结构以及对格式错误
输入的预期处理行为。预测结果不保证是标签，也不是临床建议。请单独测试
当前 Studio 流程与 SDK 编排。

本课程的评分适配器在经过审核并进行版本控制的远程环境中运行，
而非本地 SDK 环境。请针对实际部署的适配器验证有效预测和格式错误的
请求。预期的拒绝响应为 HTTP 400/422,
或 HTTP 424，且模型错误标头应指明 400/或 422。身份验证
失败、SDK 解析异常或拆除后出现 HTTP 404，都不能证明
输入契约正常工作。请在清理前捕获响应，并记录
确切的评分源文件哈希值，以免将之后的本地修复误认为实时测试通过。

取消未完成的作业，只删除获准删除的测试资源，
并确认清理完成。计算停止后，存储、映像和日志仍可能继续产生费用。
只有在整个资源组明确专用于此次运行且删除已获批准时，才删除整个资源组。
支出目标并不是 Azure 强制执行的
计费上限。

## 拉取请求自动化

英语课程工作流会针对英语课程、辅助
数据、示例、交付代码及其自身检查的变更运行。它会排除仅涉及翻译的路径，
但会明确纳入编写的英语测验目录。

工作流会检查 Markdown 和本地链接、测验、浏览器行为、图结构
交互、PDF 交付、Python 示例以及使用全新内核的笔记本。另设
独立作业来测试 R 和离线 Azure SDK 契约。SDK 作业会安装并
检查独立的 ML 和 Cosmos 配置文件，并运行 Cosmos 测试数据和
隔离测试，不使用身份验证。一个固定锁定的 Linux/Python 3.13
作业会安装真实的电子表格引擎，并保留其重新计算和
渲染证据，包括失败运行的报告。

工作流契约测试和校验和固定版本的 actionlint 会检查自动化
本身。Actions 使用不可变版本，checkout 不会持久保存凭据，
且 PR 权限为只读。普通 PR 运行不会获得 Azure
凭据，也不会创建付费云资源。实时 Azure 和经过身份验证的
门户操作演示仍是需要单独授权的验收关卡。

## 完成情况证据

记录解释器、/Node、/R、/浏览器和/SDK 版本、精确命令、结果、有意义的
断言以及尚未解决的阻碍，并写入拉取请求或验证报告。
不要提交凭据、私有软件包 URL、特定于订阅的配置、
执行笔记本产生的杂项内容或生成的数据集、/模型。

所有 20 节课都必须有经过审核的练习结果和明确的验证
状态。即使本地 CI 通过，R、电子表格、Studio 或实时云端检查不可用时，仍须明确列出
这些阻碍，不得声称整个课程“完全可用”。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->