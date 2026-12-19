# 现实世界中的数据科学

| ![ 手绘笔记： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-CN/20-DataScience-RealWorld.976976229ee11342.webp) |
| :--------------------------------------------------------------------------------------------------------------: |
|               现实世界中的数据科学 - _手绘笔记： [@nitya](https://twitter.com/nitya)_               |

我们的学习之旅即将结束!

我们从数据科学和伦理的定义入手，探索了各种数据分析与可视化工具和技术，回顾了数据科学生命周期，并了解了如何借助云计算服务扩展和自动化数据科学工作流。因此，你可能会想： _"我究竟该如何将这些所学应用到现实情境中?"_

本课将探讨数据科学在各行各业中的现实应用，并深入了解研究、数字人文和可持续发展领域的具体案例。我们还将介绍学生项目机会，并以实用资源作结，帮助你继续学习之旅!

## 课前测验

## [课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/38)

## 数据科学 + 行业应用

得益于 AI 的普及，开发者如今更容易将 AI 驱动的决策和数据驱动的洞见融入用户体验与开发工作流。以下是数据科学在各行业现实应用中的一些“应用”案例：

 * [Google Flu Trends](https://www.wired.com/2015/10/can-learn-epic-failure-google-flu-trends/) 利用数据科学将搜索词与流感趋势关联起来。尽管这种方法存在缺陷，但它提高了人们对数据驱动的医疗预测所具备的可能性 (和挑战) 的认识。

 * [UPS 路线预测](https://www.technologyreview.com/2018/11/21/139000/how-ups-uses-ai-to-outsmart-bad-weather/) - 介绍 UPS 如何使用数据科学和机器学习预测最佳配送路线，并考虑天气状况、交通模式、配送时限等因素。

 * [纽约市出租车路线可视化](http://chriswhong.github.io/nyctaxi/) - 使用根据 [信息自由法](https://chriswhong.com/open-data/foil_nyc_taxi/) 收集的数据，帮助人们直观了解纽约市出租车的一天，了解它们如何穿行于繁忙的城市、赚取多少收入，以及每个 24 小时周期内行程的持续时间。

 <em> [Uber 数据科学工作台](https://eng.uber.com/dsw/) - 使用从数百万次 Uber 行程中收集的关于 (上车和下车地点、行程时长、首选路线等的数据) ，来 </em>每天* 构建数据分析工具，辅助定价、安全、欺诈检测和导航决策。

 * [体育分析](https://towardsdatascience.com/scope-of-analytics-in-sports-world-37ed09c39860) - 侧重于 _预测分析_ (团队和球员分析——想想 [《点球成金》](https://datasciencedegree.wisconsin.edu/blog/moneyball-proves-importance-big-data-big-ideas/) ——以及粉丝管理) 和 _数据可视化_ (团队和粉丝仪表板、比赛等) ，应用包括人才发掘、体育博彩和库存/及场馆管理。

 * [银行业中的数据科学](https://data-flair.training/blogs/data-science-in-banking/) - 突显数据科学在金融行业中的价值，应用范围涵盖风险建模和欺诈检测、客户细分、实时预测和推荐系统。预测分析也推动了诸如 [信用评分](https://dzone.com/articles/using-big-data-and-predictive-analytics-for-credit).

 * [医疗保健中的数据科学](https://data-flair.training/blogs/data-science-in-healthcare/) - 展示医疗影像等应用 (例如 MRI、X 射线、CT 扫描)、基因组学 (DNA 测序)、药物研发 (风险评估、成功率预测)、预测分析 (患者护理和物资供应物流)、疾病追踪与预防等。

![数据科学在现实世界中的应用](../../../../translated_images/zh-CN/data-science-applications.4e5019cd8790ebac.webp) 图片来源： [Data Flair：6 个令人惊叹的数据科学应用 ](https://data-flair.training/blogs/data-science-applications/)

图中展示了其他领域以及应用数据科学技术的案例。想了解其他应用吗？请查看下方的 [复习与自主学习](?id=review-amp-self-study) 部分。

## 数据科学 + 研究

| ![ 手绘笔记： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-CN/20-DataScience-Research.da434814c51b4ef8.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              数据科学与研究 - _手绘笔记： [@nitya](https://twitter.com/nitya)_              |

现实世界中的应用通常侧重于大规模的行业用例，而 _研究_ 应用和项目则可从两个角度发挥作用：

* _创新机会_ - 探索先进概念的快速原型设计，并测试面向下一代应用的用户体验。
* _部署挑战_ - 调查数据科学技术在现实情境中可能造成的危害或意外后果。

对学生而言，这些研究项目既能提供学习与协作机会，帮助你加深对主题的理解，也能拓宽你对相关人士或团队的认识，并增进你与他们在感兴趣领域的交流。那么，研究项目是什么样的？它们又能产生怎样的影响？

我们来看一个例子—— [MIT Gender Shades 研究](http://gendershades.org/overview.html) 由 Joy Buolamwini 发起 (MIT 媒体实验室) ，并发表了一篇 [具有代表性的研究论文](http://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf) 与当时在 Microsoft Research 任职的 Timnit Gebru 合著 (当时就职于 Microsoft Research) 研究重点是 

 * **什么:** 该研究项目的目标是 _评估自动人脸分析算法和数据集中的偏差_ ，依据性别和肤色进行评估。 
 * **为什么:** 人脸分析被用于执法、机场安保、招聘系统等领域——在这些场景中，不准确的分类 (例如由偏差导致) 可能给受影响的个人或群体带来潜在的经济和社会危害。理解 (并消除或减轻) 偏差是确保公平使用的关键。
 * **如何:** 研究人员发现，现有基准数据集主要使用肤色较浅的对象，于是整理了一套新的数据集 (1000 多张图像) ，该数据集 _更加均衡_ 地涵盖不同性别和肤色。研究人员使用该数据集评估了三款性别分类产品的准确性 (分别来自 Microsoft、IBM 和 Face++). 

结果显示，尽管总体分类准确率较高，但不同子群体之间的错误率存在明显差异——其中 <strong>性别误判</strong> 在女性或肤色较深的人群中发生率更高，表明存在偏差。

**主要成果:** 提高了人们的认识：数据科学需要更多 _具有代表性的数据集_ (以及均衡的子群体) ，也需要更多 _具有包容性的团队_ (和多元化背景) ，以便更早识别并消除或减轻 AI 解决方案中的此类偏差。此类研究工作也有助于许多组织制定 _负责任的 AI_ 原则和实践，以提升其 AI 产品和流程的公平性。


**想了解 Microsoft 的相关研究工作吗?** 

* 请查看 [Microsoft Research 项目](https://www.microsoft.com/research/research-area/artificial-intelligence/?facet%5Btax%5D%5Bmsr-research-area%5D%5B%5D=13556&facet%5Btax%5D%5Bmsr-content-type%5D%5B%5D=msr-project) 中的人工智能项目。
* 探索以下机构的学生项目： [Microsoft Research 数据科学暑期学校](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/).
* 请查看 [Fairlearn](https://fairlearn.org/) 项目和 [负责任的 AI](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) 计划。



## 数据科学 + 人文科学

| ![ 手绘笔记： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-CN/20-DataScience-Humanities.1d1a155f4d12a667.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              数据科学与数字人文 - _手绘笔记： [@nitya](https://twitter.com/nitya)_              |


数字人文 [被定义为](https://digitalhumanities.stanford.edu/about-dh-stanford) “一系列将计算方法与人文探究相结合的实践和方法”。 [斯坦福大学的项目](https://digitalhumanities.stanford.edu/projects) 例如 _"重启历史"_ 和 _"诗意思维"_ 展示了 [数字人文与数据科学](https://digitalhumanities.stanford.edu/digital-humanities-and-data-science) 之间的联系——强调网络分析、信息可视化、空间分析和文本分析等技术，帮助我们重新审视历史和文学数据集，从中获得新的见解和视角。

*想探索并拓展这一领域的项目吗?*

请查看 [《艾米莉·狄金森与情绪韵律》](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671)，这是由 [Jen Looper](https://twitter.com/jenlooper)撰写的历史漫游项目。它探讨了文本分析如何帮助我们针对熟悉的诗歌提出新问题，例如，与不同季节相关的诗歌，其情感分数是否有所不同。情感分数描述的是模型对文本的解读：它不能确定作者的心理状态，也不能证明季节导致了语气变化。

请利用本演示来讨论这些生命周期阶段，而不要将其中较早的服务配置视为当前的部署说明：

 * [`Data Acquisition`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#acquiring-the-dataset) - 用于收集相关数据集以供分析。可选方法包括使用 API ( 例如 [Poetry DB API](https://poetrydb.org/index.html)) 或抓取网页  (例如 [Project Gutenberg](https://www.gutenberg.org/files/12242/12242-h/12242-h.htm)) 并使用诸如 [Scrapy](https://scrapy.org/).
 * [`Data Cleaning`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#clean-the-data) - 说明如何使用 Visual Studio Code 和 Microsoft Excel 等基础工具对文本进行格式化、清理和简化。
 * [`Data Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#working-with-the-data-in-a-notebook) - 说明如何使用 Python 包将数据集导入“笔记本”进行分析 (例如 pandas、numpy 和 matplotlib) 以便整理和可视化数据。
 * [`Sentiment Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#sentiment-analysis-using-cognitive-services) - 展示历史上的文本分析集成。请将其输出与对诗歌的人工解读进行比较，并思考修辞性语言、历史背景和选择偏差会如何影响解读。

Azure Language 的情感分析和观点挖掘服务将 [于 2029 年 3 月 31 日停止使用](https://learn.microsoft.com/azure/ai-services/language-service/sentiment-opinion-mining/overview)。服务指南建议新项目使用 Microsoft Foundry。如需了解这一独立主题，可选读 [面向初学者的生成式 AI](https://github.com/microsoft/generative-ai-for-beginners)；本课程的云计算课程仍使用经典 Azure Machine Learning。

使用前面课程中的本地分析和可视化技术比较文本模式、记录不确定性，并提出另一个问题。此讨论不需要部署到云端。

> 你可以使用 [数字人文工具包](https://github.com/Digital-Humanities-Toolkit) 中的一些工具来开展这些探究


## 数据科学 + 可持续发展

在本活动中，运用生命周期和可视化课程中的知识来评估
一个公开的地理空间示例。你将记录一个范围有限的查询，解读一种
可视化结果并说明其局限性。使用浏览器即可完成；如果无法使用公共服务，
本作业也提供离线评析选项。

| ![ 手绘笔记： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-CN/20-DataScience-Sustainability.d4097bc684431da6.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              数据科学与可持续发展 - _手绘笔记： [@nitya](https://twitter.com/nitya)_              |

《 [2030 年可持续发展议程](https://sdgs.un.org/2030agenda) 》于 2015 年获所有联合国成员国通过，提出了 17 项目标，其中包括 <strong>保护地球</strong> 免遭退化和气候变化影响。 [Microsoft 可持续发展](https://www.microsoft.com/en-us/sustainability) 计划通过探索技术解决方案如何助力建设更可持续的未来，来支持这些目标，并 [聚焦 4 项目标](https://dev.to/azure/a-visual-guide-to-sustainable-software-engineering-53hh) ——到 2030 年实现碳负排放、正向水效益、零废弃物和生物多样性。

应对这些挑战需要谨慎选择规模和证据。
从公开的 [Planetary Computer Catalog](https://planetarycomputer.microsoft.com/catalog)
和 [Explorer](https://planetarycomputer.microsoft.com/explore)入手，而不是付费的计算
环境。 [STAC API](https://planetarycomputer.microsoft.com/docs/reference/stac/)
可按位置和日期搜索元数据。STAC 是 SpatioTemporal Asset
Catalog（时空资产目录）的缩写，是一种描述地理空间观测数据存在位置和时间的标准方式。

作为一个范围有限的示例，请查看
[Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2),
选择西雅图周边的一小块区域和 2023 年 7 月的日期范围，并渲染一个
影像。记录数据集/条目 ID、区域、日期、波段和渲染选项。
云量、传感器分辨率、季节和所选色标都会影响
你能推断出的内容。单张图像不足以证明气候趋势。

这份 [作业](assignment.md) 包含一项公开的单条目元数据查询和
本地演示备用方案。两者都不需要 Azure 订阅或 Hub
帐户。复制资源前，请阅读每个数据集的许可证和提供方署名要求；
可以公开访问并不意味着所有数据集都有相同的再利用条款。
下载大型栅格数据、进行处理和传出数据仍可能产生费用。

2026 年 12 月 11 日，公共目录 API 返回了该范围示例的
元数据，并且 `rendered_preview` PNG 已下载并经过目视检查。
这证实了单个影像的公共 API/预览路径可用，但不代表所有数据集或
交互式 Explorer 用户界面都可用。目录/Explorer 页面返回了其 JavaScript
应用外壳；仅凭这一点并不能 <strong>证实</strong> 浏览器交互有效。
[Planetary Computer Hub 已于 2024 年 6 月 6 日停用](https://github.com/microsoft/PlanetaryComputer/discussions/347);
停用通知区分了该托管计算服务与公共
数据和 API。历史版 Hub 说明并非本课程的前置要求。
  
思考如何利用数据可视化揭示或强化气候变化和森林砍伐等领域的相关洞见。或者，思考如何利用这些洞见创造新的用户体验，促进行为改变，让生活方式更加可持续。 

## 数据科学 + 学生

我们讨论了数据科学在业界和研究中的实际应用，并探索了数字人文和可持续发展领域的数据科学应用案例。那么，作为数据科学初学者，你该如何提升技能、分享专长呢？

以下是一些数据科学学生项目示例，希望能给你带来灵感。

 * [MSR 数据科学暑期学校](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/#!projects) 与 GitHub 合作 [项目](https://github.com/msr-ds3) 探索以下主题：
    - [警察使用武力中的种族偏见](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2019-replicating-an-empirical-analysis-of-racial-differences-in-police-use-of-force/) | [GitHub](https://github.com/msr-ds3/stop-question-frisk)
    - [纽约市地铁系统的可靠性](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2018-exploring-the-reliability-of-the-nyc-subway-system/) | [GitHub](https://github.com/msr-ds3/nyctransit)
 * [数字化物质文化：探索西尔卡普的社会经济分布](https://claremont.maps.arcgis.com/apps/Cascade/index.html?appid=bdf2aef0f45a4674ba41cd373fa23afc)——来自 [Ornella Altunyan](https://twitter.com/ornelladotcom) 及其在克莱蒙特的团队，使用 [ArcGIS StoryMaps](https://storymaps.arcgis.com/).

## 🚀 挑战

搜索一些推荐入门级数据科学项目的文章，例如 [这 50 个主题领域](https://www.upgrad.com/blog/data-science-project-ideas-topics-beginners/) 或 [这 21 个项目创意](https://www.intellspot.com/data-science-project-ideas) 或 [这 16 个附有源代码的项目](https://data-flair.training/blogs/data-science-project-ideas/) 你可以对它们进行拆解和改编。别忘了记录你的学习历程，并与大家分享你的见解。

## 课后测验

## [课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/39)

## 复习与自学

想了解更多应用案例吗？以下是几篇相关文章：

 * [17 个数据科学应用及示例](https://builtin.com/data-science/data-science-applications-examples) - 2021 年 7 月
 * [现实世界中 11 个令人惊叹的数据科学应用](https://myblindbird.com/data-science-applications-real-world/) - 2021 年 5 月
 * [现实世界中的数据科学](https://towardsdatascience.com/data-science-in-the-real-world/home) - 文章合集
 * [12 个附有示例的现实世界数据科学应用](https://www.scaler.com/blog/data-science-applications/) - 2024 年 5 月
 * 数据科学应用领域： [教育](https://data-flair.training/blogs/data-science-in-education/), [农业](https://data-flair.training/blogs/data-science-in-agriculture/), [金融](https://data-flair.training/blogs/data-science-in-finance/), [电影](https://data-flair.training/blogs/data-science-at-movies/), [医疗保健](https://onlinedegrees.sandiego.edu/data-science-health-care/) 等更多领域。

## 作业

[探索行星计算机数据集](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->