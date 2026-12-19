# Introduction to Data Ethics

|![ Sketchnote na by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pcm/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Ethics for Data Science - _Sketchnote na by [@nitya](https://twitter.com/nitya)_ |

---

All of us na data citizens wey dey live for world wey data don enter everywhere.

Data marketplaces dey allow organizations exchange datasets. As **App Developers**, we fit add insights wey data drive and automation wey algorithms drive inside user experiences, but say something dey available no mean say person give permission, e get good quality, or e fit the purpose. We still need think about possible harm when dem use algorithms for large scale.

For **Data Scientists**, large collections of personal and behavioral data dey make detailed profiling possible. This kind profile fit affect decisions without people understanding how. This one dey raise questions about privacy, autonomy, informed consent, and whether e really necessary to collect the data at all. The principles wey dey here no depend on any particular prediction about worldwide data volume.

Data ethics na _necessary guardrails_ for data science and engineering, wey dey help us reduce possible harm and unintended consequences. The following 2020 Gartner illustration na historical example of industry interest for these issues, no be current forecast.

![Gartner's Hype Cycle for AI - 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

For this lesson, we go explore the fascinating area of data ethics - from core concepts and challenges, reach case studies and applied AI concepts like governance - wey dey help establish ethics culture for teams and organizations wey dey work with data and AI.




## Learning objectives and prerequisites

Build on the data-science process for lesson 01 to identify people wey the matter affect, separate ethical concerns from legal findings, and suggest practical safeguards. You no need programming or account. Historical examples dey show principles; dem no be current legal advice.

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Basic Definitions

Make we start by understanding the basic terminology.

The word "ethics" come from the [Greek word "ethikos"](https://en.wikipedia.org/wiki/Ethics) (and the root word "ethos") wey mean _character or moral nature_. 

**Ethics** na the shared values and moral principles wey dey govern how we behave for society. Ethics no dey based on laws but on
norms wey plenty people accept about wetin dey "right vs. wrong". But ethical considerations fit influence corporate governance initiatives and government regulations wey dey create more incentives for compliance.

**Data Ethics** na [new branch of ethics](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) wey "dey study and evaluate moral problems wey relate to _data, algorithms and the practices wey connect to dem_". For here, **"data"** dey focus on actions wey relate to generation, recording, curation, processing, dissemination, sharing, and usage, **"algorithms"** dey focus on AI, agents, machine learning, and robots, and **"practices"** dey focus on topics like responsible innovation, programming, hacking, and ethics codes.

**Applied Ethics** na the [practical application of moral considerations](https://en.wikipedia.org/wiki/Applied_ethics). Na the process of investigating ethical issues for _real-world actions, products and processes_, then taking corrective steps to make sure say dem align with our ethical values.

**Ethics Culture** na about [_putting into practice_ applied ethics](https://hbr.org/2019/05/how-to-design-an-ethical-organization) to make sure say our ethical principles and practices dey adopted consistently and for large scale across the whole organization. Successful ethics cultures dey define ethical principles for the whole organization, provide meaningful incentives for compliance, and strengthen ethics norms by encouraging and promoting the behaviors we want at every level of the organization.


## Ethics Concepts

For this section, we go discuss concepts like **shared values** (principles) and **ethical challenges** (problems) for data ethics - and explore **case studies** wey go help you understand these concepts for real-world situations.

### 1. Ethics Principles

Every data ethics strategy dey start by defining _ethical principles_ - the "shared values" wey dey describe acceptable behaviors, and guide actions wey follow rules, for our data & AI projects. You fit define these for individual or team level. But most large organizations dey outline them for an _ethical AI_ mission statement or framework wey dem define at corporate level and enforce consistently across all teams.

**Example:** Microsoft's [Responsible AI](https://www.microsoft.com/en-us/ai/responsible-ai) mission statement talk say: _"We dey committed to advancing AI wey ethical principles dey guide, and wey put people first"_ - e identify 6 ethical principles for the framework wey dey below:

![Responsible AI for Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Make we quickly explore these principles. _Transparency_ and _accountability_ na foundation values wey other principles dey build on - so make we start with them:

* [**Accountability**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) dey make practitioners _responsible_ for their data & AI operations, and for following these ethical principles.
* [**Transparency**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) dey make sure say people fit understand actions wey concern data and AI _wey make sense_ (and fit explain) to users, by explaining wetin decisions be and why dem make am.
* [**Fairness**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) - dey focus on making sure say AI dey treat _everybody_ fairly, and dey address any systemic or implicit socio-technical biases for data and systems.
* [**Reliability & Safety**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) - dey make sure say AI dey behave _consistently_ with the values we don define, while e dey reduce possible harm or unintended consequences.
* [**Privacy & Security**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) - na about understanding data lineage, and providing _data privacy and the protections wey relate to am_ to users.
* [**Inclusiveness**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) - na about designing AI solutions with intention, and adapting them to meet _plenty different human needs_ & abilities.

> 🚨 Think about wetin your data ethics mission statement fit be. Explore ethical AI frameworks from other organizations - here be examples from [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles), and [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Wetin be the shared values wey dem get in common? How these principles relate to the AI product or industry wey dem dey work for?

### 2. Ethics Challenges

Once we don define ethical principles, the next step na to evaluate our data and AI actions and see whether dem align with those shared values. Think about your actions for two categories: _data collection_ and _algorithm design_. 

For data collection, actions go likely involve **personal data** or information wey fit identify person (PII) for living people wey person fit identify. This one include [different kinds of non-personal data](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) wey _when dem put together_ fit identify one person. Ethical challenges fit relate to _data privacy_, _data ownership_, and topics wey relate to am like _informed consent_ and _intellectual property rights_ for users.

For algorithm design, actions go involve collecting & curating **datasets**, then using dem to train & deploy **data models** wey dey predict outcomes or automate decisions for real-world situations. Ethical challenges fit come from _dataset bias_, _data quality_ problems, _unfairness_ ,and _misrepresentation_ for algorithms - including some problems wey affect the whole system.

For both cases, ethics challenges dey show areas wey our actions fit clash with our shared values. To detect, reduce, minimize, or eliminate these concerns - we need ask moral questions wey answer "yes/or no" about our actions, then take corrective steps as needed. Make we look at some ethical challenges and the moral questions wey dem dey raise:


#### 2.1 Data Ownership

Data collection dey often involve personal data wey fit identify the people wey the data concern. [Data ownership](https://permission.io/blog/data-ownership) na about _control_ and [_user rights_](https://permission.io/blog/data-ownership) wey relate to how dem create, process, and share data. 

The moral questions we need ask na: 

 * Who own the data? (user or organization)
 * Wetin be the rights wey data subjects get? (for example: access, erasure, portability)
 * Wetin be the rights wey organizations get? (for example: correct harmful user reviews)

#### 2.2 Informed Consent

[Informed consent](https://legaldictionary.net/informed-consent/) dey define the act of users agreeing to an action (like collecting data) with _full understanding_ of important facts, including the purpose, possible risks, and other choices. 

Questions to explore for here na:

 * User (wey be data subject) give permission make dem capture and use the data?
 * User understand the purpose wey dem capture the data for?
 * User understand the possible risks wey fit come from their participation?

#### 2.3 Intellectual Property

[Intellectual property](https://en.wikipedia.org/wiki/Intellectual_property) na creations wey no be physical things, and wey come from human effort, wey fit _get economic value_ to individuals or businesses. 

Questions to explore for here na:

 * The data we collect get economic value to a user or business?
 * User **get** intellectual property for here?
 * Organization **get** intellectual property for here?
 * If these rights dey, how we dey protect them?

#### 2.4 Data Privacy

[Data privacy](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) or information privacy na about keeping user privacy and protecting user identity when personal information wey fit identify person dey involved. 

Questions to explore for here na:

 * The (personal) data of users dey safe from hacks and leaks?
 * Only authorized users fit access user data, and only for the correct situations?
 * We dey preserve users' anonymity when we share or distribute data?
 * Person fit identify somebody again by connecting this dataset with other information?


#### 2.5 Right To Be Forgotten

The [Right To Be Forgotten](https://en.wikipedia.org/wiki/Right_to_be_forgotten) or [Right to Erasure](https://www.gdpreu.org/right-to-be-forgotten/) dey give users extra protection for personal data. Specifically, e dey give users the right to ask make dem delete or remove personal data from Internet searches and other places, _under certain conditions_ - make dem fit start fresh online without people holding past actions against them.

Questions to explore for here na:

 * The system dey allow data subjects to ask make dem erase their data?
 * If user withdraw consent, e suppose trigger automatic erasure?
 * Dem collect the data without consent or through illegal means?
 * We dey follow government regulations for data privacy?


#### 2.6 Dataset Bias

Dataset or [Collection Bias](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) na about selecting a _wey no represent everybody_ subset of data for algorithm development, wey fit cause unfair outcomes for different groups. Types of bias include selection or sampling bias, volunteer bias, and instrument bias. 

Questions to explore for here na:

 * We recruit data subjects wey represent different people fairly?
 * We test our collected or curated dataset for different types of bias?
 * We fit reduce or remove any bias we discover?

#### 2.7 Data Quality

[Data Quality](https://lakefs.io/data-quality-testing/) dey check whether the curated dataset wey we use to develop algorithms dey valid, and whether the features and records meet the level of accuracy and consistency we need for our AI purpose.

Questions to explore for here na:

 * We capture valid _features_ for our use case?
 * Dem capture data _consistently_ across different data sources?
 * The dataset _complete_ for different conditions or situations?
 * Dem capture information _accurately_ so e reflect wetin dey happen for real life?

#### 2.8 Algorithm Fairness

[Algorithm Fairness](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) dey check whether algorithm design dey systematically discriminate against specific subgroups of data subjects, and dey cause [possible harm](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) for _allocation_ (where dem dey deny or withhold resources from that group) and _quality of service_ (where AI no dey accurate for some subgroups as e dey for others). 

Questions to explore for here na:

 * We evaluate model accuracy for different subgroups and conditions?
 * We check the system well for possible harm (for example, stereotyping)?
 * We fit revise data or train models again to reduce the harms we don identify?

Explore resources like [AI Fairness checklists](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) to learn more.

#### 2.9 Misrepresentation

[Data Misrepresentation](https://www.sciencedirect.com/topics/computer-science/misrepresentation) na about asking whether we dey communicate insights from data wey people report honestly in a deceptive way to support the story we want people to believe. 

Questions to explore for here na:

 * We dey report data wey no complete or no accurate?
 * We dey visualize data in a way wey dey lead to conclusions wey no correct?
 * We dey use selected statistical techniques to manipulate results?
 * Other explanations dey wey fit lead to a different conclusion?

#### 2.10 Free Choice

The [Illusion of Free Choice](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) dey happen when system "choice architectures" dey use decision-making algorithms to nudge people make dem choose the outcome wey the system prefer, while e dey look like say dem get options and control. These [dark patterns](https://www.darkpatterns.org/) fit cause social and economic harm to users. Since user decisions dey affect behavior profiles, these actions fit influence future choices and make the harm increase or continue.

Questions to explore for here na:

 * User understand wetin go happen if dem make that choice?
 * User know about (other) choices and the advantages & disadvantages of each one?
 * User fit reverse a choice wey automation or influence cause later?

### 3. Case Studies

To put these ethical challenges inside real-life situations, e go help make we look case studies wey show the possible harm and consequences to people and society when dem ignore these ethics violations. 

Na some examples be these:

| Ethics Challenge | Case Study  | 
|--- |--- |
| **Informed Consent** | 1972 - [Tuskegee Syphilis Study](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) African American men wey take part for the study dem promise say dem go get free medical care _but dem deceive dem_ as the researchers no tell the participants their diagnosis or say treatment dey available. Many participants die, and their partners or children suffer too; the study last 40 years. | 
| **Data Privacy** |  2007 - Di [Netflix data prize](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) give researchers _10M movie ratings wey dem remove identifying details from, from 50K customers_ to help improve recommendation algorithms. But researchers fit connect the anonymous data with data wey identify people inside _external datasets_ (for example, IMDb comments) — effectively making some Netflix subscribers anonymous data identifiable again.|
| **Collection Bias**  | 2013 - The City of Boston [develop Street Bump](https://www.boston.gov/transportation/street-bump), an app wey allow citizens report potholes, so the city fit get better road data to find and fix problems. But [people for lower-income groups get less access to cars and phones](https://hbr.org/2013/04/the-hidden-biases-in-big-data), so their road problems no show for this app. Developers work with academics to address _fair access and digital divides_ issues for fairness. |
| **Algorithmic Fairness** | 2018 - The [Gender Shades study](http://gendershades.org/overview.html) measure error-rate differences across skin-tone and binary gender groups wey dem evaluate for commercial classifiers. Separate complaints about Apple Card for 2019 raise fairness concerns; the [New York regulator's investigation for 2021](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) no **find** evidence of unlawful discrimination, but e identify shortcomings for transparency and customer service. Make you separate allegation, measured difference, and legal finding. |
| **Data Misrepresentation** | 2020 - The [Georgia Department of Public Health release COVID-19 charts](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) wey look like say dem mislead citizens about trends for confirmed cases because the x-axis no arrange the dates in order. This show how visualization tricks fit misrepresent information. |
| **Illusion of free choice** | 2020 - Learning app [ABCmouse pay $10M to settle an FTC complaint](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) where parents get trapped to pay for subscriptions wey dem no fit cancel. This show dark patterns for how people design choices, where dem push users towards choices wey fit harm dem. |
| **Data Privacy & User Rights** | 2021 - Reporting about [Facebook data exposed for over 530M users](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) raise questions about notification and transparency. This no cause the separate [2019 $5B FTC privacy settlement](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Make you separate documented events, legal findings, and your own ethical assessment. |

You wan explore more case studies? Check these resources:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - ethics dilemmas across different industries. 
* [Data Science Ethics course](https://www.coursera.org/learn/data-science-ethics#syllabus) - landmark case studies wey dem explore.
* [Where things have gone wrong](https://deon.drivendata.org/examples/) - deon checklist with examples

> 🚨 Think about the case studies wey you don see — you don face, or something like am don affect you, for your life? You fit think of at least one other case study wey show one of the ethical challenges wey we don discuss for this section?

## Applied Ethics

We don talk about ethics concepts, challenges, and case studies for real-life situations. But how we go start _to apply_ ethical principles and practices for our projects? And how we go _put_ these practices into action for better governance? Make we check some real-life solutions: 

### 1. Professional Codes

Professional Codes na one option wey organizations fit use to encourage members to support their ethical principles and mission statement. Codes na _moral guidelines_ for professional behaviour, wey dey help employees or members make decisions wey follow their organization’s principles. Dem only work as well as members’ willingness to follow dem; but many organizations offer extra rewards and penalties to encourage members to comply.

Examples include:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Code of Ethics
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) Code of Conduct (wey dem create for 2013)
 * [ACM Code of Ethics and Professional Conduct](https://www.acm.org/code-of-ethics) (since 1993)

> 🚨 You belong to any professional engineering or data science organization? Check their website to see whether dem define professional code of ethics. Wetin this tell you about their ethical principles? How dem dey encourage members to follow the code?

### 2. Ethics Checklists

Professional codes dey define the _ethical behaviour_ wey dem expect practitioners to follow, but dem [get known limitations](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) for enforcement, especially for large-scale projects. Instead, many data science experts [dey support checklists](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), wey fit **connect principles to practices** for ways wey more clear and easy to put into action. 

Checklists change questions into “yes/or no” tasks wey dem fit put into action and track as part of normal product-release workflows. 

Examples include:

 * [Deon](https://deon.drivendata.org/) - general-purpose data ethics checklist wey dem create from [industry recommendations](https://deon.drivendata.org/#checklist-citations) with command-line tool wey make am easy to integrate.
 * [Privacy Audit Checklist](https://cyber.harvard.edu/ecommerce/privacyaudit.html) - dey give general guidance for how to handle information, from legal and social exposure perspectives.
 * [AI Fairness Checklist](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) - AI practitioners create am to support the use and integration of fairness checks into AI development cycles.
 * [22 questions for ethics in data and AI](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) - framework wey get more open-ended questions, arranged to help people first explore ethical issues for design, implementation, and organizational contexts.

### 3. Ethics Regulations

Ethics na about defining shared values and doing the right thing _because you choose to_. **Compliance** na about _following the law_ where and when the law define am. **Governance** broadly cover all the ways organizations operate to enforce ethical principles and comply with established laws.

Today, governance get two forms inside organizations. First, e dey about defining **ethical AI** principles and setting up practices to put adoption into action across all AI-related projects for the organization. Second, e dey about complying with all government-mandated **data protection regulations** for the regions wey the organization operate in.

Examples of data protection and privacy regulations:

 * `1974`, [US Privacy Act](https://www.justice.gov/opcl/privacy-act-1974) - dey regulate _federal government._ collection, use, and disclosure of personal information.
 * `1996`, [US Health Insurance Portability & Accountability Act (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) - dey protect personal health data.
 * `1998`, [US Children's Online Privacy Protection Act (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) - dey protect the data privacy of children wey never reach 13 years.
 * `2018`, [General Data Protection Regulation (GDPR)](https://gdpr-info.eu/) - dey provide user rights, data protection, and privacy.
 * `2018`, [California Consumer Privacy Act (CCPA)](https://www.oag.ca.gov/privacy/ccpa) dey give consumers more _rights_ over their (personal) data.
 * `2021`, China’s [Personal Information Protection Law](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) pass and take effect on 1 November 2021. This na important event for history, e no be summary of all obligations wey dey apply today. Check the law and regulator guidance wey apply to your location and date.

> 🚨 The European Union define GDPR (General Data Protection Regulation) still be one of the most influential data privacy regulations today. You know say e also define [8 user rights](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) to protect citizens’ digital privacy and personal data? Learn wetin dem be and why dem matter.


### 4. Ethics Culture

Note say intangible gap still dey between _compliance_ (doing enough to meet “the letter of the law”) and addressing [systemic issues](https://www.coursera.org/learn/data-science-ethics/home/week/4) (like things becoming rigid, unequal access to information, and unfair distribution) wey fit make people use AI as weapon faster. 

The second one need [collaborative ways to define ethics cultures](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) wey build emotional connections and shared values wey dey consistent _across organizations_ for the industry. This mean say organizations need more [formalized data ethics cultures](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) wey allow _anybody_ to [pull the Andon cord](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (to raise ethics concerns early for the process) and make _ethical assessments_ (for example, for hiring) one of the main criteria for forming teams for AI projects.

---

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Review & Self Study 

Courses and books dey help people understand the main ethics concepts and challenges, while case studies and tools dey help with applied ethics practices for real-life situations. Na some resources wey you fit start with be these.

* [Machine Learning For Beginners](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) - lesson about Fairness, from Microsoft.
* [Principles of Responsible AI](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) - free learning path from Microsoft Learn.
* [Ethics and Data Science](https://resources.oreilly.com/examples/0636920203964) - O'Reilly EBook (M. Loukides, H. Mason et. al)
* [Data Science Ethics](https://www.coursera.org/learn/data-science-ethics#syllabus) - online course from the University of Michigan.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - case studies from the University of Texas.

## Assignment

[Write A Data Ethics Case Study](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->