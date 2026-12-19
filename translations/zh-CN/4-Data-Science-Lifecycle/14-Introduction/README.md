# 数据科学生命周期简介

|![ 绘图笔记作者： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-CN/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| 数据科学生命周期简介 - _绘图笔记作者： [@nitya](https://twitter.com/nitya)_ |

## [课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## 学习目标与先修知识

基于第 1–8 课的内容：区分数据采集、处理和维护方面的决策；
提出可衡量的利益相关者问题；并评估数据集是否能够支持
这些问题。此作业使用随附的出租车 CSV 文件，以及第 7 课中介绍的基础 pandas
(或电子表格查看器)。你不需要云帐户。

到目前为止，你可能已经意识到数据科学是一个过程。这个过程可以分为 5 个阶段：

- 采集
- 处理
- 分析
- 沟通
- 维护


本课重点介绍生命周期的 3 个部分：采集、处理和维护。

![数据科学生命周期示意图](../../../../translated_images/zh-CN/data-science-lifecycle.a1e362637503c4fb.webp)
> 照片由 [伯克利信息学院](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## 采集

开始作业前，请使用课程的 Python 环境，并打开
`notebook.ipynb` 将本课目录设为工作目录。不需要 Azure
帐户：出租车示例已包含在代码仓库中。

生命周期的第一个阶段非常重要，因为后续阶段都依赖于它。实际上，这个阶段包含了两个环节：获取数据，以及明确需要解决的问题和目标。 
明确项目目标需要深入了解问题或疑问。首先，我们需要找出并联系那些希望解决问题的人。他们可能是企业中的利益相关者，也可能是项目赞助方，他们可以帮助确定哪些人或事物会从项目中受益，以及他们需要什么、为什么需要。明确的目标应当可衡量、可量化，从而界定可接受的结果。 

数据科学家可能会提出的问题：

-	以前有人处理过这个问题吗？发现了什么？
-	所有相关人员都理解目的和目标吗？
-	是否存在模糊之处？如何减少模糊性？
-	有哪些限制条件？
-	最终结果可能是什么样？
-	有多少资源 (时间、人员、计算资源) 可用？

接下来要确定、收集并最终探索实现这些既定目标所需的数据。在这一采集步骤中，数据科学家还必须评估数据的数量和质量。这需要进行一些数据探索，以确认已获取的数据能够帮助实现预期结果。  

数据科学家可能会针对数据提出的问题：

-	我已经有哪些可用数据？
-	这些数据归谁所有？
-	有哪些隐私方面的顾虑？ 
-	我是否有足够的数据来解决这个问题？
-	这些数据的质量是否符合解决此问题的要求？
-	如果通过这些数据发现了其他信息，我们是否应该考虑更改或重新定义目标？

## 处理

生命周期中的处理阶段侧重于发现数据中的模式以及建立模型。处理阶段使用的一些技术需要借助统计方法来揭示模式。对于人类来说，处理大型数据集通常是一项繁琐的任务，因此需要依靠计算机承担繁重的工作，以加快处理过程。数据科学与机器学习也会在这一阶段交汇。正如你在第一课中所学，机器学习是构建模型以理解数据的过程。模型是对数据中变量之间关系的表征，有助于预测结果。

机器学习入门课程涵盖了此阶段常用的技术。点击以下链接了解更多信息：

- [分类](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification)：将数据整理到不同类别中，以便更有效地使用。
- [聚类](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering)：将数据分组成相似的组。
- [回归](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression)：确定变量之间的关系，以预测或估算数值。

## 维护

在生命周期示意图中，你可能注意到维护位于采集和处理之间。维护是贯穿整个项目过程的一项持续工作，包括管理、存储和保护数据，因此应在项目的整个生命周期中加以考虑。 

### 存储数据

关于数据存储方式和位置的考量，会影响存储成本以及数据访问速度。这类决策通常不会由数据科学家单独做出，但他们可能需要根据数据的存储方式来决定如何使用数据。

现代数据存储系统的以下一些方面可能会影响这些选择： 

**本地部署、非本地部署、公有云或私有云**

<strong>本地部署</strong> 是指在组织所在地点的基础设施上托管和管理数据； <strong>非本地部署</strong> 则是指在其他地方托管数据。公有云服务提供商会让多个客户共享底层基础设施，同时在逻辑上隔离各自的资源。你仍需选择合适的区域、访问控制、保留设置和数据保护措施；使用云服务并不会免除这些责任。私有云服务于单个组织，可以托管在本地或异地。你将在 [云课程](../../5-Data-Science-In-Cloud/README.md).

**中了解这些选择。**

在训练模型时，你可能需要更多训练数据。如果你对模型的效果满意，后续还会有更多数据到来，以供模型发挥作用。无论如何，随着数据不断累积，存储和访问数据的成本都会增加。将很少使用的数据（即冷数据）与经常访问的数据（即热数据）分开存储，可以通过硬件或软件服务降低存储成本。如果需要访问冷数据，与热数据相比，检索时间可能会稍长。

### 管理数据

使用数据时，你可能会发现需要运用一些数据清理技术，这些技术在专门介绍 [数据准备](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) 的课程中有所讲解，以构建准确的模型。新数据到来时，也需要运用其中一些方法来保持质量一致。有些项目会使用自动化工具，在数据移至最终位置之前进行清理、聚合和压缩。Azure Data Factory 就是这类工具的一个示例。

### 保护数据安全

数据安全的主要目标之一，是确保使用数据的人员能够掌控收集哪些数据，以及数据在什么情境下使用。保障数据安全包括将访问权限限制在有需要的人员范围内、遵守当地法律法规，并维护道德标准，正如 [伦理课程](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

中所讲的那样。团队可以采取以下措施来保障安全：

- 确认所有数据均已加密
- 告知客户其数据的使用方式
- 移除已离开项目的人员的数据访问权限 
- 只允许特定项目成员修改数据


## 🚀 挑战

数据科学生命周期有许多不同版本，各步骤的名称和阶段数量可能有所不同，但都包含本课提到的相同流程。

了解 [团队数据科学流程生命周期](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) 以及 [跨行业数据挖掘标准流程](https://www.datascience-pm.com/crisp-dm-2/)。列出两者的 3 个相同点和不同点。

|团队数据科学流程 (TDSP)|跨行业数据挖掘标准流程 (CRISP-DM)|
|--|--|
|![团队数据科学生命周期](../../../../translated_images/zh-CN/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![数据科学流程联盟图片](../../../../translated_images/zh-CN/CRISP-DM.8bad2b4c66e62aa7.webp) |
| 图片由 [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | 图片由 [数据科学流程联盟](https://www.datascience-pm.com/crisp-dm-2/) |

## [课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## 复习与自学

应用数据科学生命周期涉及多种角色和任务，其中有些角色和任务可能专注于各个阶段的特定部分。团队数据科学流程提供了一些资源，介绍项目中可能涉及的角色和任务类型。

* [团队数据科学流程中的角色和任务](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [执行数据科学任务：探索、建模和部署](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## 作业

[评估数据集](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->