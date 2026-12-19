# 云端数据科学：Azure Machine Learning SDK v2

## 简介

在第 18 课中，你使用 Azure Machine Learning Studio 描述了一个训练
实验。这里，你将使用
Python 描述相同的经典表格分类任务。平台仍然是 **Azure Machine Learning**, ，而不是另一种 AI
服务。

从本地开始：你可以验证数据并构建 SDK 对象，无需登录
或花费任何费用。训练和可选部署是独立的、明确授权的
步骤。 **离线检查无法证明云端作业或终结点
能够正常工作.**

[课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## 学习目标

你将把生命周期中的采集、分析和维护阶段与
带版本的 Azure ML 资产关联起来。版本是一个具名快照，可用于
确定哪些输入产生了某个结果。

学完本课后，你将能够准备一个避免数据泄漏的数据拆分，描述范围受限的 AutoML
作业，并追踪数据/作业/环境/模型的血缘关系，以及说明如何测试和
移除可选的、需身份验证的托管终结点。

## 概念基础

目标变量 `DEATH_EVENT` 表示 **随访期间心力衰竭患者的死亡
情况**. 它不表示心脏病发作或心力衰竭的发病。这份
小型历史数据集仅用于教学，不用于诊断、分诊或治疗。
随访时间各不相同，且人群经过筛选，因此泛化能力有限。

我们不使用 `time` (随访时长) 作为预测变量，因为在
拟议的基线预测时间点无法得知该信息。移除它并不会让这项练习
变成经过验证的临床模型。请参阅 [第 18 课](../18-Low-Code/README.md) 以了解
特征含义、来源归属以及与 Studio 设置相对应的内容。

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. 准备本地环境

在笔记本中使用课程 Python 环境。将额外的
[云配置文件](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) 安装到隔离环境中，而不是安装到运行生产应用程序的
环境中。Python 3.10–3.13 满足这些
客户端包的要求；远程托管的 AutoML 训练环境则是
另一种环境。

截至 **2026 年 12 月 11 日** 检查的稳定公开发行版
`azure-ai-ml==1.35.2` 和 `azure-identity==1.27.1`。“SDK v2”指 API 代际；
该包的 `1.x` 版本 <strong>并</strong> 不代表它是 SDK v1。此处不使用已弃用的
`azureml.core`/`azureml-sdk` 路径。请勿将其中的 `AutoMLConfig`,
`AciWebservice` 或 `Model.deploy` 示例复制到此笔记本中。

运行 `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

这些测试会在阻止网络访问的情况下构建并序列化实际的 SDK 实体。
它们还会拒绝格式错误的评分输入。它们不会进行身份验证、提交
作业或验证服务权限。

### 获取并准备数据

下载 [UCI Heart Failure Clinical Records ZIP 文件](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
并解压 `heart_failure_clinical_records_dataset.csv` 到 `artifacts/source`.
或者，从 [课程的 Kaggle 镜像](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
获取相同字节的数据。请勿上传个人患者数据。源数据字节已通过以下 SHA-256 校验：

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

该 [准备脚本](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) 会检查此校验和、13 个源
列、有限数值、299 行以及目标变量计数 (203 个 0、96 个 1).
如果下载内容不同，应进行调查，而不是默默将其当作版本 1 接受。

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

该脚本会写入 239 行训练数据和 60 行留出数据，并在每个 CSV 旁边写入 `MLTable` 文件，
`request.json` 以及 `data-manifest.json`。MLTable 用于描述如何读取表格。
每个文件都会明确将 `DEATH_EVENT` 转换为整数：CSV 文本不会
声明列类型，而 Studio 会拒绝将推断出的十进制目标变量用于
分类。此读取指令不会改写 CSV 值。
只有在你明确注册数据时，SDK 才会上传该文件夹。

数据拆分在每个目标类别内使用种子 42，其中测试集中有 19 个正例。
不要将该测试集用于模型选择。准备好的 CSV 包含 11 个基线
预测变量和目标变量；两者均不包含 `time`.

### 打开笔记本

从本课目录运行 [引导式笔记本](notebook.ipynb) 。它仅使用合成输入来测试请求格式，
并非用于模拟临床
证据。运行 [参考笔记本](solution/notebook.ipynb) 时， `solution`;
它会明确定位父级辅助程序和工件。

所有参考云操作开关默认 `False`为关闭
。满足后续的授权条件前，请保持关闭。启用云操作后，请勿使用“全部运行”。

## 2. 授权小规模训练运行

使用已有且明确获批的 Azure ML 工作区。登录前，先确认其订阅、
资源组、区域、管理员批准的权限、CPU 配额和
预算。笔记本不会创建工作区，也不会分配角色。请管理员仅授予所需的工作区数据
作业、/计算、
以及 (（如有需要）) 终结点操作权限，不要授予订阅范围的所有者访问权限。

获得授权后，在本机使用 Azure CLI 进行身份验证，并选择
获批的订阅。参考笔记本使用 `AzureCliCredential` ，以便
使用明确执行的登录，而不是尝试无关的凭据。请在本地 Shell 中设置
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` 和
`AZUREML_TRAINING_SKU` 。这些标识符属于配置，
并非机密；切勿将令牌或凭据放入笔记本。

SKU 是在检查区域可用性、内存、
价格和配额之后做出的审慎选择。例如，CPU 规格 `Standard_DS3_v2` 仅作示例，不
保证有容量或价格固定。

| 设置项 | 课程默认值 | 原因 |
| --- | --- | --- |
| 训练节点 | 最少 0 个，最多 1 个 | 缩减空闲训练计算资源。 |
| 空闲缩减 | 120 秒 | 避免始终保留一个运行中的节点。 |
| 试验并发数 | 1 | 限制同时进行的训练。 |
| AutoML 超时 / 试验超时 | 20 / 5 分钟 | 限制搜索范围；不保证一定能找到有用的模型。 |
| 试验数 / 验证折数 | 3 / 3 | 仅使用训练数据进行交叉验证的小规模搜索。 |
| 集成 / 可解释性作业 | 初始时禁用 | 避免主超时范围之外的额外工作。 |
| 笔记本计算实例 | 不需要 | 在本地进行编排，而不是租用另一台 VM。 |
| 在线部署 | 关闭 | 已预配的推理资源即使空闲也可能产生费用。 |

超时并非费用上限：队列等待、/预配、存储和清理都可能
延长总耗时。参考笔记本还会在本地监控 30 分钟后，取消尚未完成的训练
作业。请在 Studio 中监控成本管理和
作业；断开笔记本连接并 <strong>不会</strong> 取消远程工作。

## 3. 构建、检查并追踪作业

辅助程序会构建作业，但不会向 Azure 发送任何内容。先从一个小对象开始：

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

参考笔记本会将准备好的文件夹注册为明确指定版本的 MLTable，
然后将返回的资产 ID 传给此函数。它使用分类、
`AUC_weighted` 以及三折交叉验证。AUC 衡量不同
阈值下的排序能力；它并非经过校准的个体概率，也不代表临床批准。
还要检查各类别的召回率、混淆矩阵和人群局限性。

父级作业 <strong>已完成</strong> 后，使用 Studio 的 **模型 + 子作业** 检查
所选试验。记录其准确的子作业名称，以及介于 0 和 1 之间的有限主指标
。不要通过查看留出测试结果来进行选择。参考笔记本
特意要求你检查该子作业，而不是引入
第二个本地 AutoML/MLflow 运行时。

在 **输出 + 日志**, 中，验证 `outputs/mlflow-model` 文件夹包含
`MLmodel`、模型签名及其 `conda.yaml`。笔记本会注册
该文件夹，而不是猜测的 pickle 文件，并明确指定模型名称和版本。
随后，它会通过模型资产 API 下载注册的模型，并检查
特征签名、依赖文件位置和文件哈希，而不对模型进行反序列化。这样也可避免
， `jobs.download()`该操作内部会调用
某些 AutoML 运行不支持的子作业检索功能。
它会检查所选作业是否为此父作业下列出的已完成子作业。
某些 AutoML 子作业可以通过 SDK 列出，但无法使用
`jobs.get(child_name)`检索。参考笔记本使用列表功能，而不使用该不受支持的
检索。如果列表中未显示环境，请将所选作业已解析的版本化
环境 <strong>引用</strong> 从 Studio 复制到 `REVIEWED_ENVIRONMENT_ID`.
不要替换成猜测的版本或 `latest` 标签。

参考笔记本会在其注册表或当前工作区中查找该确切环境版本；格式正确但实际不存在的 ID 并不足够。
它会记录已解析的环境 ID 及其来源信息，并与数据、
父作业、子作业和模型 ID 一同保存到
。请保留环境 `lineage.json`定义、生成的训练代码和模型依赖文件，并作为运行证据
保存。人工审核的环境引用并不意味着它是由 SDK 自动推断得出的。
参考笔记本不会声称环境引用是自动推断的。
参考笔记本会拒绝覆盖现有的

。开始 `lineage.json`另一次运行前，请先完成并验证清理，然后在证据目录中按其运行
ID 保存该回执。切勿仅为绕过此检查而删除尚未完成的回执；
发生笔记本会话故障后，你可以通过它查找资源。
AutoML 会选择其托管训练环境；本地固定 SDK 版本并不会

固定该远程运行时。请勿使用臆造的“latest”映像覆盖它。
如果需要严格重现训练，请先检查导出的训练代码和
已解析环境，然后再构建单独的命令作业。
此举可确保训练过程更严格地可复现。

## 4. 可选的托管 HTTPS 推理与清理

参考笔记本将已注册的 MLflow `python_function` 模型与
[明确指定的评分适配器](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) 以及已解析的训练环境配对。
对于此 AutoML 示例，请使用相匹配的 Microsoft 策展环境，并验证其支持导出的模型和推理
服务器。不要臆造映像标签，也不要在未经审核的
容器构建中安装软件包。
这采用的是文档所述的自定义评分途径，而不是自动生成无需代码的环境。

该适配器会加载一次已验证的模型，从模型签名中读取特征名称，
验证请求并返回数值类别标签。
它不会安装软件包。仅提供训练环境并不能
证明自动生成的推理容器能够启动。
请检查

托管终结点配额预留 [而不仅仅是单台 VM 的核心数。对于受 20% 实例预留规则约束的 SKU，](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
向上取整后，一个实例需要两个实例的配额。因此，四核
在验证时需要 8 个可用的系列核心，而不是 6 个。请选择 DS3_v2
同时满足运行时内存需求和实际配额要求的获批 SKU；
不要绕过此检查，也不要假设较小的实例一定可用。
辅助程序会在部署前重新检查下载工件的哈希。检查

模型签名，然后再发送已准备好的
JSON。生成的 `input_data` 评分脚本的
封装格式是另一种 `Inputs` 不同的 **约定。** 请勿混淆两者。

在单独获批推理配额和/预算后，设置 `AZUREML_SERVING_SKU` 并
启用部署。托管终结点使用 Microsoft Entra 身份验证、HTTPS 和一个实例。调用方身份还需要具备
(`aad_token`)相应的终结点评分权限。不要禁用 TLS 验证，也不要
打印持有者令牌。笔记本会验证 HTTPS 评分 URI，调用
指定的部署，并检查每个输入对应一个 0
或 1 的结果。它不会保证/特定标签。缺少列的请求必须验证失败；Azure 可能
直接返回 HTTP 400
或 422，也可能返回 HTTP 424，并通过模型错误标头指出/422。身份验证失败不能算作格式错误输入测试成功。
400/部署失败时，辅助程序会尝试在清理之前将诊断日志保存到本地。
请将这些日志妥善保密。容器启动失败需要诊断运行时问题，
而不是削弱身份验证，或假设原因一定是配额。
使用留出标签一次性报告准确率和各类别召回率，

并包括多数类基线和较小的测试集规模。反复
针对该测试集调参会使其变成另一个验证集。可选的模型
解释会增加额外工作量，且解释的是拟合后的模型，而非因果关系。
即使发生故障，也要执行参考笔记本中明确确认的清理操作。它

只会删除名称唯一且带有本次运行所有权标签的终结点和训练群集。
删除终结点会移除其部署。请确认删除，并在 Studio 中检查正在运行的作业、节点以及任何单独创建的计算
实例。模型、
数据资产、已上传的 Blob、注册表映像和日志可能
仍然保留并产生费用。归档资产并不等于删除其存储的/字节。只能通过单独获批的
专用资源清理流程删除整个资源组，
不要通过此笔记本执行此操作。
不要在此笔记本中删除整个资源组。

Azure ML [工作区软删除](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
可能会保留元数据，并在 14 天内预留已删除工作区的名称。删除
资源组并不意味着名称可立即重新使用。对于单独
授权使用的一次性工作区，请先查看永久删除 **选项，** 然后再
删除/其资源组；切勿清除现有的
共享工作区来绕过名称冲突。

## 整合起来

现在你有两种截然不同的证据：本地架构/API 检查以及
仅在获得授权后执行的实时服务结果。请分别记录。
将源文件哈希、派生拆分哈希、确切的资产/环境/作业 ID、
指标、模型签名、响应形状和清理凭据一并保存。

2026 年 12 月 11 日，隔离的经典 Azure ML 检查完成了数据注册，
全部三个有界 AutoML 试验、模型注册以及五个
已下载模型文件的验证。显式评分适配器部署在具有已解析 Microsoft 策划环境的 DS2_v2
实例上，并通过经过身份验证的 HTTPS 端点返回了 60 个
数值预测。

留出集准确率为 **70%**, ，而 **68.3%** 多数类
基线为。死亡类别召回率仅为 **36.8%**; ；非死亡类别召回率为
**85.4%**. 。训练交叉验证 AUC **0.7738** 是另一个指标，基于
不同的数据行。这些小规模队列结果并非临床验证。

首次格式错误请求检查暴露了 SDK 错误解析故障，因为
适配器返回的是错误字符串，而不是包含代码和
消息的对象。修正后，一次有界实时后续检查验证了 SDK
调用和直接的经过身份验证的 HTTPS。对于有效输入，两者都返回了相同的 60 个预测。
缺少列和超大整数请求均返回
HTTP 424，模型状态为 400，并附带结构化 `InvalidRequest` 错误。这里，
424 表示模型拒绝了输入；这些是预期的拒绝
检查，并非成功的预测，也不是身份验证失败。

后续检查复用了经过验证的模型和确切的预构建环境，没有
重新训练，且其评分源哈希与已发布的适配器相符。
端点和专用工作区已删除，并通过独立验证确认资源组
已不存在。较早发生的容器启动和服务配额故障
仍是真实的历史故障，而非预期的负向测试。

随后，单独的全浏览器演练创建了带版本的训练
资产，完成了有界的 Studio 提交作业，并检查了其指标、
混淆矩阵、五个 MLflow 文件和运行时元数据。获胜的
VotingEnsemble 已通过 Studio 注册。其交叉验证 AUC 为
**0.7644**; ；不要将该运行与上文评估的 SDK 训练模型混淆。
请参阅 [第 18 课的演练](../18-Low-Code/README.md#putting-it-together)
，了解 UI 配置和结果解读。

高级端点向导提供了 Entra 身份验证和自定义评分选项，
但其策划环境选择器未列出模型已解析的版本。
带版本的注册表页面仍可访问。获批的 SDK 后备方案
使用确切的环境和未更改的适配器部署了
Studio 注册的模型。SDK 调用和经过身份验证的 HTTPS 再次返回了
60 个匹配的预测，两个格式错误输入案例也都返回了 HTTP 424，模型
状态为 400，且 `InvalidRequest`.

对于这个通过 Studio 训练的模型，留出集准确率为 **71.67%** ，而
相同的 **68.33%** 基线为。死亡类别召回率为 **26.32%** ，非死亡类别
召回率为 **92.68%**. 。准确率提高并不意味着对死亡类别的识别能力更强。
这些结果属于单独的 VotingEnsemble 运行，
而不是先前由 SDK 训练的 RandomForest。没有根据
收集的类别标签计算留出集 AUC。

原生 Studio 的 <strong>测试</strong> 选项卡在部署完成后出现。其
由用户触发的单行请求显示 **无法测试模型：网络错误**,
，尽管同一请求通过经过身份验证的 HTTPS 成功完成。因此，浏览器
推理尚未得到验证；服务成功并不能抹去 UI
故障。不要悄悄切换运行时、禁用身份验证或削弱
浏览器保护措施。为每次运行保留范围明确的清理凭据；最终
云账单尚未核实。

## 练习时间

完成 [作业](assignment.md)。如果无法访问 Azure，请提交本地
检查结果和经过审查的作业规范，并明确标记实时步骤受阻。
这是有用的证据，但不能据此声称模型已部署。

将你对分类和评估的解释与 Microsoft 的
[《面向初学者的机器学习》分类课程](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
进行比较。这些补充的经典机器学习材料不能取代 Azure ML 平台。

如果你之后想构建生成式 AI 应用，Microsoft 的
[《面向初学者的生成式 AI》](https://github.com/microsoft/generative-ai-for-beginners)
是一条可选的独立学习路径。其中的模型和应用工作流
不能替代本课的经典 Azure ML SDK v2 实验。

## 解决方案演练

这份 [参考笔记本](solution/notebook.ipynb) 将准备、训练、
选择、/注册、部署和清理分开。启用每个阶段前，先阅读说明单元格。
该辅助程序与引导式笔记本共用，因此
两者的有效负载架构和安全作业设置不会彼此偏离。

预期的本地结果为 239 行，/60 行训练集/和测试集，没有目标列/后续列
包含在请求中，且离线测试通过。实时获胜模型、指标和预测
标签取决于运行情况；必须报告失败和不可用的配额。

## 知识测验

1. 为什么排除 `time` 能减少预测时的数据泄漏，却不能证明临床有效性？
2. 训练群集的最小节点数降为零并进入空闲状态后，仍可能产生哪些费用？

## 本章回顾

你将数据契约与有界、带版本的 AutoML 工作流关联起来，并了解了
本地证据的边界。接下来，第 20 课将探讨如何质疑
真实应用中的证据。

[课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## 来源和版本审查

审查日期：2026 年 12 月 11 日：

- [Azure ML 发布历史](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) 和 [Azure Identity 发布历史](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md)：上文固定了当前稳定版客户端；尚未发布的条目不能作为安装目标。
- [PyYAML 发布版本](https://github.com/yaml/pyyaml/releases)：固定版本的解析器会读取导出的模型元数据， `safe_load`；此配置文件并非完整的传递依赖锁定文件。
- [使用 SDK v2 配置 AutoML](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2)：MLTable、分类和限制。
- [官方表格 AutoML 示例](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing)：子作业和生成的工件；其数据集与我们的不同。
- [MLflow 托管端点指南](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2)：已注册模型、无代码选项和显式自定义评分，以及 `input_data`.
- [端点身份验证](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) 和 [工作区权限](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [SDK v1 支持通知](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1)：支持已于 2026 年 6 月 30 日结束；这并不表示所有现有的 v1 作业都已停止运行。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->