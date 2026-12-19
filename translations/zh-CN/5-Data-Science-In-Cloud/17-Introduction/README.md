# 云端数据科学简介

|![ 绘图笔记作者： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-CN/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| 云端数据科学：简介 - _绘图笔记作者： [@nitya](https://twitter.com/nitya)_ |


在本课中，你将学习云的基本原理，了解为什么使用云服务运行数据科学项目可能会很有吸引力，并查看一些在云端运行的数据科学项目示例。 


## [课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## 什么是云？

云或云计算，是指通过互联网提供托管在基础设施上的各种按需付费计算服务。这些服务包括存储、数据库、网络、软件、分析和智能服务等解决方案。 

通常，我们将云分为公有云、私有云和混合云，具体如下： 

* 公有云：公有云由第三方云服务提供商拥有和运营，向公众通过互联网提供计算资源。 
* 私有云：指由单一企业或组织专门使用的云计算资源，其服务和基础设施由专用网络维护。 
* 混合云：将私有云或本地基础设施与公有云服务连接起来，使组织能够选择不同工作负载和数据的存放位置。

大多数云计算服务属于三种类别：基础设施即服务 (IaaS)、平台即服务 (PaaS) 和软件即服务 (SaaS).

* 基础设施即服务 (IaaS)：用户租用服务器和虚拟机等 IT 基础设施 (VM)、存储、网络和操作系统 
* 平台即服务 (PaaS)：用户租用用于开发、测试、交付和管理软件应用程序的环境。用户无需担心设置或管理开发所需的底层服务器、存储、网络和数据库基础设施。 
* 软件即服务 (SaaS)：用户可通过互联网按需访问软件应用程序，通常采用订阅制。用户无需操心软件应用程序的托管和管理、底层基础设施或维护工作，例如软件升级和安全补丁。 

一些最大的云服务提供商包括 Amazon Web Services、Google Cloud Platform 和 Microsoft Azure。

责任由双方共同承担：即使提供商负责管理服务器和软件
更新，你仍需要妥善处理数据权限、访问控制、
配置和保留期限等决策。按需付费并不意味着设有支出上限。
即使没有正在运行的训练
作业，存储和已配置的推理终结点也可能继续产生费用。

## 为什么选择云端进行数据科学？ 

开发人员和 IT 专业人员选择使用云服务的原因有很多，包括以下几点：

* 创新：你可以将云服务提供商创建的创新服务直接集成到应用程序中，为应用程序提供强大支持。
* 灵活性：你只需为所需服务付费，并且可以从丰富的服务中进行选择。通常，你可以按实际使用量付费，并根据不断变化的需求调整服务。 
* 预算：你无需预先投资购买硬件和软件，也无需设置和运行本地数据中心，只需为实际使用的部分付费。 
* 可扩展性：资源可以根据项目需求进行扩展，这意味着应用程序可以随时根据外部因素调整计算能力、存储和带宽的使用量。 
* 生产力：你可以专注于业务，而不必把时间花在可由他人管理的任务上，例如管理数据中心。 
* 可靠性：云计算提供多种持续备份数据的方式，你还可以制定灾难恢复计划，即使在危机时刻也能维持业务和服务运行。
* 安全性：你可以利用各种策略、技术和控制措施来增强项目的安全性。 

 这些都是人们选择使用云服务的一些常见原因。现在我们已经更好地了解了云是什么及其主要优势，接下来就更具体地看看数据科学家和数据开发人员的工作，以及云如何帮助他们应对可能遇到的各种挑战： 

* 存储大量数据：你无需购买、管理和保护大型服务器，可以使用 Azure Cosmos DB、Azure SQL Database 和 Azure Data Lake Storage 等解决方案，直接将数据存储在云端。
* 执行数据集成：数据集成是数据科学的重要组成部分，可帮助你从收集数据过渡到采取行动。借助云端提供的数据集成服务，你可以使用 Data Factory 从各种来源收集、转换并集成数据，将其存入单个数据仓库。 
* 处理数据：处理海量数据需要强大的计算能力，而并非人人都能使用足够强大的机器，因此许多人选择直接利用云端强大的计算能力来运行和部署解决方案。 
* 使用数据分析服务：利用 Azure Synapse Analytics、Azure Stream Analytics 和 Azure Databricks 等云服务，将数据转化为可执行的洞察。 
* 使用机器学习和数据智能服务：你无需从头开始，可以使用云服务提供商提供的机器学习算法，例如 AzureML。你还可以使用认知服务，例如语音转文本、文本转语音、计算机视觉等。

## 学习目标和先决条件

基于数据生命周期，说明何时使用远程计算/和存储，
比较云服务的责任分工和成本，并判断何时本地
分析已足够。本课是一节阅读与/研究课程：无需账户、部署
或付费资源。接下来的两课将继续学习 Azure Machine
Learning 中的经典表格机器学习。

## 云端数据科学示例 

我们通过几个场景来具体了解一下。 
 
### 实时社交媒体情绪分析

这是历史架构示意图，并非可运行的练习。截至
本课程审核日期 (2026 年 12 月 11 日)，实时 X/Twitter 数据需要单独申请已验证的 API 访问权限，并遵守相关条款、隐私要求，
取得同意并考虑定价。Azure 流处理/资源也可能产生费用。请勿为本课的研究
作业配置这些资源；请使用获得适当许可的静态示例来讨论设计。
（保留）

我们先从一个机器学习初学者常常会研究的场景开始：实时社交媒体情绪分析。 

假设你运营一家新闻媒体网站，并希望利用实时数据了解读者可能感兴趣的内容。为此，你可以构建一个程序，对 Twitter 帖子中与读者相关的话题进行实时情绪分析。 

你需要关注的关键指标是特定话题的推文数量 (话题标签) 以及情绪倾向；情绪倾向可通过围绕指定话题执行情绪分析的分析工具来确定。 

创建此项目所需的步骤如下： 

* 创建一个用于流式输入的事件中心，以收集来自 Twitter 的数据 
* 配置并启动 Twitter 客户端应用程序，以调用 Twitter Streaming API 
* 创建 Stream Analytics 作业 
* 指定作业输入和查询 
* 创建输出接收器并指定作业输出 
* 启动作业 

要查看完整流程，请参阅 [文档](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### 科学论文分析

再来看一个由以下作者创建的项目： [Dmitry Soshnikov](http://soshnikov.com)，他是本课程的作者之一。 

Dmitry 创建了一款用于分析 COVID 论文的工具。通过查看这个项目，你将了解如何创建一款从科学论文中提取知识、获取洞察并帮助研究人员高效浏览大量论文的工具。

让我们看看其中使用的不同步骤： 

* 使用以下工具提取和预处理信息： [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* 使用 [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) 来并行处理
* 使用以下工具存储和查询信息： [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* 使用 Power BI 创建交互式仪表板，以便探索和可视化数据

要查看完整流程，请访问 [Dmitry 的博客](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
如你所见，我们可以通过多种方式利用云服务来开展数据科学工作。 

## 脚注

来源：

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## 课后测验

## [课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## 作业

[市场调研](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->