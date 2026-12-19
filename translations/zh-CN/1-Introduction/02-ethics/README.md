# 数据伦理简介

|![ 速写笔记作者： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-CN/02-Ethics.728d166895302ab0.webp)|
|:---:|
| 数据科学伦理—— _速写笔记作者： [@nitya](https://twitter.com/nitya)_ |

---

我们都是生活在数据化世界中的数据公民。

数据市场让组织能够交换数据集。作为 <strong>应用开发者</strong>, 我们可以将数据驱动的洞察和算法驱动的自动化整合到用户体验中，但数据可用并不意味着获得了许可，也不代表数据质量合格或适用。我们还必须考虑大规模使用算法时可能造成的危害。

对于 <strong>数据科学家</strong>, 而言，大量个人数据和行为数据使详细画像成为可能。这类画像可能在当事人不知情的情况下影响决策。这引发了有关隐私、自主权、知情同意，以及收集数据是否确有必要等问题。这里所述的原则并不依赖于对全球数据量的某种具体预测。

数据伦理是 _必要的防护措施_ 可帮助数据科学与工程领域尽量减少潜在危害和意外后果。下面的 Gartner 2020 年插图是业界关注这些问题的历史示例，并非当前预测。

![Gartner 的 AI 技术成熟度曲线 - 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

在本课中，我们将探索引人入胜的数据伦理领域——从核心概念和挑战，到案例研究以及治理等应用 AI 概念——这些内容有助于在使用数据和 AI 的团队与组织中建立伦理文化。




## 学习目标与先修要求

在第 01 课的数据科学流程基础上，识别受影响的人群，区分伦理问题与法律认定，并提出切实可行的防护措施。无需编程或账户。历史示例用于说明原则，并非当前法律建议。

## [课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## 基本定义

我们先来了解一些基本术语。

“伦理”（ethics）一词源自 [希腊语“ethikos”](https://en.wikipedia.org/wiki/Ethics) (其词根“ethos”) 意为 _品格或道德本性_. 

<strong>伦理</strong> 关乎支配我们在社会中行为的共同价值观和道德原则。伦理并非以法律为基础，而是基于
广泛认可的“对与错”规范。不过，伦理考量会影响企业治理举措和政府法规，从而形成更多合规激励。

<strong>数据伦理</strong> 是 [伦理学的一个新分支](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) 它“研究和评估与以下方面相关的道德问题： _数据、算法及相应实践_". 这里， **"数据"** 侧重于与生成、记录、整理、处理、传播、共享和使用相关的行为， **"算法"** 侧重于 AI、智能体、机器学习和机器人，而 **"实践"** 侧重于负责任的创新、编程、黑客行为和伦理准则等主题。”

<strong>应用伦理</strong> 是 [道德考量的实际应用](https://en.wikipedia.org/wiki/Applied_ethics)。它是调查伦理问题的过程，涉及 _现实世界中的行为、产品和流程_, 然后采取纠正措施，使其符合我们的伦理价值观。

<strong>伦理文化</strong> 关乎 [_将……付诸实践_ 应用伦理](https://hbr.org/2019/05/how-to-design-an-ethical-organization) 以确保我们的伦理原则和实践在整个组织中得到一致且可规模化的采纳。成功的伦理文化会制定组织范围内的伦理原则，提供有意义的合规激励，并通过鼓励和强化组织各层级的理想行为来巩固伦理规范。


## 伦理概念

本节将讨论诸如 <strong>共同价值观</strong> (原则) 以及 <strong>伦理挑战</strong> (问题) 等数据伦理概念，并探讨 <strong>案例研究</strong> 帮助你在现实情境中理解这些概念。

### 1. 伦理原则

每项数据伦理策略都始于明确 _伦理原则_ ——也就是描述可接受行为并指导我们在数据与 AI 项目中采取合规行动的“共同价值观”。你可以在个人或团队层面制定这些原则。不过，大多数大型组织会在 _伦理 AI_ 使命宣言或框架中阐述这些原则，并在企业层面制定、在所有团队中一致执行。

**示例:** Microsoft 的 [负责任 AI](https://www.microsoft.com/en-us/ai/responsible-ai) 使命宣言写道： _"我们致力于推动 AI 发展，并以人为本的伦理原则作为指引"_ ——下方框架列出了 6 项伦理原则：

![Microsoft 的负责任 AI](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

让我们简要了解这些原则。 _透明度_ 和 _问责制_ 是其他原则赖以建立的基础价值观——我们先从这里开始：

* [<strong>问责制</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) 要求从业者 _对……负责_ 其数据与 AI 运营，以及对这些伦理原则的遵守情况。
* [<strong>透明度</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) 确保数据和 AI 相关行为 _易于理解_ (可解释) 让用户理解决策的内容及其原因。
* [<strong>公平性</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) ——着重确保 AI 公平对待 _所有人_ 并解决数据和系统中存在的系统性或隐性的社会技术偏见。
* [<strong>可靠性与安全性</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) ——确保 AI 的行为 _始终如一_ 地符合既定价值观，尽量减少潜在危害或意外后果。
* [<strong>隐私与安全</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) ——关乎理解数据沿袭，并为用户提供 _数据隐私及相关保护_ 。
* [<strong>包容性</strong>](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) ——关乎有意识地设计 AI 解决方案，并加以调整以满足 _广泛的人类需求_ 与能力。

> 🚨 思考一下你的数据伦理使命宣言可以是什么样。了解其他组织的伦理 AI 框架——以下是一些示例： [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles)和 [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/)。它们有哪些共同价值观？这些原则与它们运营的 AI 产品或行业有何关联？

### 2. 伦理挑战

明确伦理原则后，下一步就是评估我们的数据和 AI 行为，看看它们是否符合这些共同价值观。请从两个类别思考你的行为： _数据收集_ 和 _算法设计_. 

在数据收集方面，相关行为很可能涉及 <strong>个人数据</strong> 或个人身份信息 (PII) 即可识别在世个人的信息。这也包括 [各种非个人数据](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) 这些数据 _综合起来_ 可以识别某个人。伦理挑战可能涉及 _数据隐私_, _数据所有权_, 以及知情同意等相关主题， _知情同意_ 和 _知识产权_ 等用户相关问题。

在算法设计方面，相关行为包括收集和整理 <strong>数据集</strong>, 然后用它们训练和部署 <strong>数据模型</strong> 以便在现实情境中预测结果或自动化决策。伦理挑战可能源于 _数据集偏见_, _数据质量_ 问题、 _不公平_ 以及 _失实呈现_ 等算法问题，其中有些问题具有系统性。

无论哪种情况，伦理挑战都揭示了我们的行为可能与共同价值观相冲突的领域。为了发现、缓解、减少或消除这些问题，我们需要针对自己的行为提出道德层面的“是/否”问题，并在需要时采取纠正措施。下面来看看一些伦理挑战及其引发的道德问题：


#### 2.1 数据所有权

数据收集通常涉及能够识别数据主体的个人数据。 [数据所有权](https://permission.io/blog/data-ownership) 关乎 _对数据的控制_ 以及 [_用户权利_](https://permission.io/blog/data-ownership) 这些权利与数据的创建、处理和传播相关。 

我们需要提出的道德问题包括： 

 * 谁拥有这些数据？ (用户还是组织)
 * 数据主体享有哪些权利？ (例如：访问、更正、删除、可携带性)
 * 组织享有哪些权利？ (例如：更正恶意用户评论)

#### 2.2 知情同意

[知情同意](https://legaldictionary.net/informed-consent/) 指用户同意某项行为 (例如收集数据) 并且 _充分了解_ 相关事实，包括目的、潜在风险和替代方案。 

可以探讨以下问题：

 * 用户（ (数据主体) ）是否允许收集和使用数据？
 * 用户是否了解收集数据的目的？
 * 用户是否了解参与可能带来的风险？

#### 2.3 知识产权

[知识产权](https://en.wikipedia.org/wiki/Intellectual_property) 指人类创造活动产生的无形创作，它们可能 _具有经济价值_ 并归个人或企业所有。 

可以探讨以下问题：

 * 收集的数据对用户或企业是否具有经济价值？
 * 用户 <strong>是否</strong> 在此拥有知识产权？
 * 组织 <strong>是否</strong> 在此拥有知识产权？
 * 如果这些权利确实存在，我们应如何保护它们？

#### 2.4 数据隐私

[数据隐私](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) 或信息隐私，指保护用户隐私和身份，尤其是涉及个人身份信息时。 

可以探讨以下问题：

 * 用户的 (个人) 数据是否得到保护，免受黑客攻击和泄露？
 * 用户数据是否仅对获授权的用户和情境开放？
 * 共享或传播数据时，用户的匿名性是否得到保护？
 * 有人能否通过将此数据集与其他信息关联起来，重新识别个人？


#### 2.5 被遗忘权

“ [被遗忘权](https://en.wikipedia.org/wiki/Right_to_be_forgotten) ”或 [删除权](https://www.gdpreu.org/right-to-be-forgotten/) 为用户提供额外的个人数据保护。具体而言，在特定情况下，用户有权要求从互联网搜索结果和其他位置删除或移除个人数据， _从而_ 让他们在线重新开始，不再因过去的行为而受到影响。

可以探讨以下问题：

 * 系统是否允许数据主体请求删除数据？
 * 撤回用户同意是否应触发自动删除？
 * 数据是否在未经同意或通过非法手段收集？
 * 我们是否遵守政府有关数据隐私的法规？


#### 2.6 数据集偏见

数据集或 [收集偏见](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) 指选择了 _不具代表性_ 的数据子集用于算法开发，从而可能导致不同群体的结果不公平。偏见类型包括选择或抽样偏见、志愿者偏见和工具偏见。 

可以探讨以下问题：

 * 我们招募的数据主体是否具有代表性？
 * 我们是否针对各种偏见测试了收集或整理后的数据集？
 * 我们能否缓解或消除发现的偏见？

#### 2.7 数据质量

[数据质量](https://lakefs.io/data-quality-testing/) 关注用于开发算法的整理后数据集是否有效，并检查特征和记录是否满足 AI 用途所需的准确度和一致性要求。

可以探讨以下问题：

 * 我们是否采集了有效的 _特征_ 来满足使用场景的需要？
 * 数据采集是否 _一致_ 地覆盖了不同的数据来源？
 * 数据集是否足够 _完整_ 以覆盖不同条件或场景？
 * 采集的信息是否 _准确_ 地反映了现实？

#### 2.8 算法公平性

[算法公平性](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) 用于检查算法设计是否系统性地歧视特定数据主体子群体，从而导致 [潜在危害](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) 体现在 _资源分配_ (方面，即对该群体拒绝或扣留资源) 以及 _服务质量_ (方面，即 AI 对某些子群体的准确度不如对其他群体。). 

可以探讨以下问题：

 * 我们是否评估了模型在不同子群体和条件下的准确度？
 * 我们是否仔细审查了系统可能造成的危害， (例如刻板印象？)?
 * 我们能否修改数据或重新训练模型，以缓解已发现的危害？

了解更多内容，请参阅 [AI 公平性检查清单](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) 等资源。

#### 2.9 失实呈现

[数据失实呈现](https://www.sciencedirect.com/topics/computer-science/misrepresentation) 指我们是否以欺骗性方式传达基于如实报告的数据所得的洞察，以支持预设叙事。 

可以探讨以下问题：

 * 我们是否报告了不完整或不准确的数据？
 * 我们呈现数据的方式是否会导致误导性结论？
 * 我们是否使用有选择性的统计方法来操纵结果？
 * 是否存在可能得出不同结论的其他解释？

#### 2.10 自由选择

“ [自由选择的假象](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) ”指系统的“选择架构”利用决策算法引导人们做出偏好的选择，同时看似为他们提供了选项和控制权。这些 [暗黑模式](https://www.darkpatterns.org/) 可能对用户造成社会和经济危害。由于用户决策会影响行为画像，这些做法可能会左右未来的选择，从而加剧或扩大此类危害的影响。

可以探讨以下问题：

 * 用户是否了解做出该选择的影响？
 * 用户是否知道有哪些 (替代) 选择，以及每种选择的利弊？
 * 用户之后能否撤销自动生成或受影响的选择？

### 3. 案例研究

要将这些伦理挑战置于现实情境中，了解一些案例研究会很有帮助；这些案例凸显了在此类伦理违规行为被忽视时，个人和社会可能遭受的伤害及后果。 

以下是几个例子：

| 伦理挑战 | 案例研究  | 
|--- |--- |
| <strong>知情同意</strong> | 1972 - [塔斯基吉梅毒研究](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) 参与研究的非裔美国男性被承诺可获得免费医疗服务 _但研究人员欺骗了他们_ 研究人员没有告知受试者他们的诊断结果或可用的治疗方案。许多受试者死亡，他们的伴侣或子女也受到影响；这项研究持续了40年。 | 
| <strong>数据隐私</strong> |  2007年—— [Netflix 数据竞赛](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) 向研究人员提供了 _来自5万名客户的1000万条匿名化电影评分_ 以帮助改进推荐算法。然而，研究人员能够将匿名数据与 _外部数据集_ (（例如 IMDb 评论）) 中的个人身份信息关联起来，从而实际上“反匿名化”了一些 Netflix 订阅用户。|
| <strong>数据收集偏差</strong>  | 2013年——波士顿市 [开发了 Street Bump](https://www.boston.gov/transportation/street-bump)，这是一款让市民上报路面坑洞的应用程序，帮助市政府获取更好的道路数据，以查找并修复问题。然而， [低收入群体使用汽车和手机的机会较少](https://hbr.org/2013/04/the-hidden-biases-in-big-data)，导致他们遇到的道路问题无法通过该应用反映出来。开发人员与学者合作，解决 _公平获取机会和数字鸿沟_ 问题，以促进公平。 |
| <strong>算法公平性</strong> | 2018年—— [Gender Shades 研究](http://gendershades.org/overview.html) 测量了商业分类器在不同肤色和二元性别群体之间的错误率差异。2019年，另有针对 Apple Card 的投诉引发了公平性担忧； [纽约州监管机构于2021年开展的调查](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) 并 <strong>未</strong> 发现违法歧视的证据，但指出了透明度和客户服务方面的不足。应区分指控、测得的差异和法律认定。 |
| <strong>数据失实呈现</strong> | 2020年—— [佐治亚州公共卫生部发布了新冠疫情图表](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) 这些图表在横轴上采用了非时间顺序排列，看起来误导了公众对确诊病例趋势的判断。这说明可通过图表设计技巧造成失实呈现。 |
| <strong>自由选择的假象</strong> | 2020年——学习应用 [ABCmouse 支付了 $1000万美元，以了结 FTC 的投诉](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) 投诉称家长被诱导订阅，却无法取消。这说明了选择架构中的暗黑模式：用户会被引导做出可能有害的选择。 |
| <strong>数据隐私与用户权利</strong> | 2021年——有关 [超过5.3亿名用户的 Facebook 数据遭泄露](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) 的报道引发了关于通知和透明度的质疑。这并非另一项独立的 [2019 $50亿美元 FTC 隐私和解](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook)事件的起因。请区分有记录的事件、法律认定和你自己的伦理评估。 |

想了解更多案例研究？请查看以下资源：

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) ——涵盖各行各业的伦理困境。 
* [数据科学伦理课程](https://www.coursera.org/learn/data-science-ethics#syllabus) ——探讨具有里程碑意义的案例研究。
* [问题出在哪里](https://deon.drivendata.org/examples/) ——包含示例的 deon 检查清单

> 🚨 想想你看过的这些案例——你在生活中是否遇到过或受到过类似伦理挑战的影响？你能否再想到至少一个案例，说明本节讨论的某种伦理挑战？

## 应用伦理

我们讨论了伦理概念、挑战以及现实情境中的案例研究。但我们该如何开始 _应用_ 伦理原则和实践到我们的项目中？又该如何 _将这些实践落到实处_ 以实现更好的治理？让我们来看看一些现实解决方案： 

### 1. 职业准则

职业准则为组织提供了一种选择，可以通过“激励”成员支持其伦理原则和使命宣言。准则是关于职业行为的 _道德指引_ ，帮助员工或成员做出符合所在组织原则的决定。然而，准则的效果取决于成员是否自愿遵守；许多组织还会提供额外奖励并施加惩罚，以激励成员遵守准则。

例如：

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) 道德准则
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) 行为准则 (创建于2013年)
 * [ACM 道德准则与职业行为规范](https://www.acm.org/code-of-ethics) (自1993年起)

> 🚨 你是否属于专业工程或数据科学组织？请访问其网站，看看是否制定了职业道德准则。这体现了哪些伦理原则？他们如何“激励”成员遵守准则？

### 2. 伦理检查清单

职业准则规定了从业者应遵守的 _伦理行为_ ，但它们在 [执行方面存在已知局限](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) ，尤其是在大型项目中。因此，许多数据科学专家 [倡导使用检查清单](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md)，以便 <strong>将原则与实践联系起来</strong> ，并以更明确、可执行的方式落实。 

检查清单将问题转化为“是/否”任务，便于将其落实并纳入标准产品发布流程进行跟踪。 

例如：

 * [Deon](https://deon.drivendata.org/) ——一份通用数据伦理检查清单，依据 [行业建议](https://deon.drivendata.org/#checklist-citations) 制定，并提供命令行工具，便于集成。
 * [隐私审计检查清单](https://cyber.harvard.edu/ecommerce/privacyaudit.html) ——从法律和社会风险角度，为信息处理实践提供一般性指导。
 * [AI 公平性检查清单](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) ——由 AI 从业者制定，支持在 AI 开发周期中采用并集成公平性检查。
 * [数据与 AI 伦理的22个问题](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) ——一个更开放的框架，旨在初步探讨设计、实施和组织层面的伦理问题。

### 3. 伦理法规

伦理关乎界定共同价值观，并 _自愿_. <strong>合规</strong> 则关乎 _遵守法律_ （在法律有相关规定的情况下）。 <strong>治理</strong> 广义上涵盖组织为执行伦理原则并遵守现行法律而采取的所有运作方式。

如今，组织治理有两种形式。首先，它关乎界定 **AI 伦理** 原则，并制定实践措施，在组织所有 AI 相关项目中落实这些原则。其次，它关乎遵守组织运营所在地区政府强制规定的所有 <strong>数据保护法规</strong> 。

数据保护与隐私法规示例：

 * `1974`, [美国《隐私法》](https://www.justice.gov/opcl/privacy-act-1974) ——规范 _联邦政府._ 对个人信息的收集、使用和披露。
 * `1996`, [美国《健康保险流通与责任法案》 (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) ——保护个人健康数据。
 * `1998`, [美国《儿童在线隐私保护法》 (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) ——保护13岁以下儿童的数据隐私。
 * `2018`, [《通用数据保护条例》 (GDPR)](https://gdpr-info.eu/) ——赋予用户权利，并保护数据和隐私。
 * `2018`, [《加利福尼亚州消费者隐私法案》 (CCPA)](https://www.oag.ca.gov/privacy/ccpa) 赋予消费者更多 _权利_ 来管理其 (个人) 数据。
 * `2021`；中国的 [《个人信息保护法》](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) 于2021年11月1日通过并生效。这是一个具有历史意义的里程碑，并非对所有现行义务的概述。请根据你的司法管辖区和具体日期，查阅适用的法律及监管指引。

> 🚨 欧盟制定的 GDPR（ (《通用数据保护条例》）) 如今仍是最具影响力的数据隐私法规之一。你知道它还规定了 [8项用户权利](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) 以保护公民的数字隐私和个人数据吗？了解这些权利是什么，以及它们为何重要。


### 4. 伦理文化

请注意， _合规_ (（做到足以符合“法律条文”）) 与解决 [系统性问题](https://www.coursera.org/learn/data-science-ethics/home/week/4) (（如僵化、信息不对称和分配不公）) 之间仍存在一道难以捉摸的鸿沟，而这些问题可能加速 AI 被武器化。 

后者需要 [通过协作方式共同构建伦理文化](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) ，建立情感联结和一致的共同价值观 _，并在整个组织中推广_ 。这要求行业内形成更多 [正式的数据伦理文化](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) ，让组织中的 _任何人_ 都能 [拉响安灯绳](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (，及早提出伦理方面的担忧) ，并使 _伦理评估_ (（例如招聘中的评估）) 成为 AI 项目团队组建的核心标准。

---

## [课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## 复习与自主学习 

课程和书籍有助于理解核心伦理概念与挑战，而案例研究和工具则有助于在现实情境中实践应用伦理。以下是一些可供入门的资源。

* [面向初学者的机器学习](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) ——微软关于公平性的课程。
* [负责任 AI 原则](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) ——Microsoft Learn 提供的免费学习路径。
* [伦理与数据科学](https://resources.oreilly.com/examples/0636920203964) ——O'Reilly 电子书 (M. Loukides、H. Mason 等)
* [数据科学伦理](https://www.coursera.org/learn/data-science-ethics#syllabus) ——密歇根大学的在线课程。
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) ——德克萨斯大学的案例研究。

## 作业

[撰写一份数据伦理案例研究](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->