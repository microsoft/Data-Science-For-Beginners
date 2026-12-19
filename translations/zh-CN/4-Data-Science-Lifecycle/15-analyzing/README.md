# 数据科学生命周期：分析

|![ 涂鸦笔记由 [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-CN/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| 数据科学生命周期：分析 - _涂鸦笔记由 [@nitya](https://twitter.com/nitya)_ |

## [课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## 学习目标和先修要求

使用课程的 Python 环境，并启动本课目录中的笔记本
。在第 7 课和第 14 课的基础上，你将汇总、抽样并
查询数据；识别不一致之处；并解释为什么模式本身并不能证明因果关系
或代表性。

数据生命周期中的分析阶段会考察现有数据能否支持对某个问题的解答。它可能会揭示我们需要更多或不同的证据。此步骤还可以评估模型是否解决了预期的问题。本课重点介绍探索性数据分析 (EDA)：在建模之前，用于发现特征、关系和局限性的技术。

 我们将使用来自 [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) 的示例数据集，展示如何使用 Python 和 Pandas 库进行分析。该数据集统计了电子邮件中一些常见词语的出现次数，这些邮件的来源是匿名的。请使用此目录中的 [笔记本](notebook.ipynb) 跟着一起操作。

## 探索性数据分析

在生命周期的采集阶段，我们会获取数据，并了解当前的问题和疑问；但我们如何知道这些数据能否帮助实现最终目标？ 
回想一下，数据科学家获取数据时可能会提出以下问题：

-   我有足够的数据来解决这个问题吗？
-   对于这个问题，这些数据的质量可以接受吗？
-   如果通过这些数据发现了其他信息，我们是否应该考虑更改或重新定义目标？
探索性数据分析是了解数据的过程，可用于回答这些问题，并识别使用该数据集时面临的挑战。让我们来看看一些实现这一目标的技术。

## 数据剖析、描述性统计和 Pandas

我们如何评估是否有足够的数据来解决这个问题？数据剖析可以通过描述性统计技术汇总并收集数据集的一些整体概况。数据剖析帮助我们了解有哪些数据可用，而描述性统计帮助我们了解各类数据的数量。 

在之前的课程中，我们使用了 pandas 的 [`describe()` 方法](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) 来汇总数值列。它会报告非缺失值计数、最小值和最大值、均值、标准差以及分位数。这些汇总有助于检查数据覆盖范围和异常值，但仅凭它们无法证明数据充分或具有代表性。

## 抽样和查询

探索大型数据集中的所有内容可能非常耗时。样本是从数据中选取的较小部分，有助于我们检查数据。更大且设计合理的样本可以减少随机不确定性，但仅靠样本量无法消除选择偏差。要将结论推广到总体，必须了解观测值是如何选取的。笔记本使用 `random_state=42` ，以便每次都能重复进行十行检查；这并不意味着底层电子邮件来源具有代表性。
Pandas 库中有一个 [`sample()` 函数](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) 你可以传入想要获取的随机样本数量，并使用该函数。 

一般性地查询数据，有助于回答一些普遍性问题和验证你可能提出的理论。与抽样不同，查询让你能够控制并聚焦于数据中你有疑问的特定部分。 
该 [`query()` 方法](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) 会筛选 <strong>行</strong> 并应用条件。在笔记本中， `email_df.query("the < to")` 会选出“to”的出现次数多于“the”的电子邮件。选择列是另一种独立操作，例如 `email_df[["the", "to"]]`.

## 使用可视化进行探索

不必等到数据彻底清理和分析完毕后才开始创建可视化。事实上，在探索过程中使用可视化表示，有助于识别数据中的模式、关系和问题。此外，可视化也能帮助与不参与数据管理的人进行交流，并提供机会分享和澄清采集阶段未解决的其他问题。请参阅 [可视化部分](../../3-Data-Visualization/README.md) 了解一些常见的可视化探索方法。

## 通过探索识别不一致之处

本课的所有主题都有助于识别缺失值或不一致的值，而 pandas 还提供了一些函数来检查其中的某些情况。 [isna() 或 isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) 可以检查缺失值。探索数据中的这些值时，一个重要环节是了解它们最初为何会变成这样。这有助于你决定采取哪些 [措施来解决这些问题](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## 作业

[探索并寻找答案](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->