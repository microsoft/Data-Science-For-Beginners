# Defining Data Science

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pcm/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Defining Data Science - _Sketchnote by [@nitya](https://twitter.com/nitya)_               |

---

[![Defining Data Science Video](../../../../translated_images/pcm/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Wetin Be Data?

For our everyday life, data dey surround us all di time. Di text wey you dey read now na data. Di list of phone numbers of your friends for your smartphone na data too, just like di current time wey your watch dey show. As human beings, na natural thing for us to use data, by counting di money we get or by writing letters give our friends.

But data come dey much more important wen dem create computers. Di main work of computers na to do calculations, but dem need data to work with. So, we need understand how computers dey store and process data.

As Internet come dey grow, di work of computers as devices wey dey handle data increase. If you think am well, now we dey use computers more and more to process data and communicate, instead of doing actual calculations. Wen we write e-mail give friend or search for some information for Internet, na really data we dey create, store, send, and change.
> You fit remember di last time wey you use computer to really calculate something?

## Wetin Be Data Science?

For [Wikipedia](https://en.wikipedia.org/wiki/Data_science), dem define **Data Science** as *scientific field wey dey use scientific methods to get knowledge and insights from structured and unstructured data, and apply knowledge and useful insights from data across plenty different areas of work*.

Dis definition show dese important parts of data science:

* Di main goal of data science na to **get knowledge** from data, in other words—to **understand** data, find some hidden relationships and build one **model**.
* Data science dey use **scientific methods**, like probability and statistics. In fact, wen dem first introduce di term *data science*, some people argue say data science na just new fine name for statistics. Today, e don clear say di field wide pass dat one.
* Dem suppose use di knowledge wey dem get to produce some **useful insights**, wey mean practical insights wey you fit apply to real business situations.
* We suppose fit work with both **structured** and **unstructured** data. We go come back later for di course to talk about different kinds of data.
* **Application domain** na important idea, and data scientists often need at least small expert knowledge of di problem area, for example: finance, medicine, marketing, etc.

> Another important part of Data Science na how e dey study di way wey computers fit gather, store and work with data. Statistics dey give us mathematical foundation, while data science dey apply mathematical ideas to really get insights from data.

One way to look at data science (wey dem credit to [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) na to see am as separate way of doing science:

* **Empirical**, where we mostly depend on things we observe and results from experiments
* **Theoretical**, where new ideas dey come from scientific knowledge wey don already dey
* **Computational**, where we dey discover new principles based on some computer experiments
* **Data-Driven**, based on finding relationships and patterns inside data

## Other Fields Wey Get Connection

Since data dey everywhere, data science sef na wide field wey touch plenty other subjects.

<dl>
<dt>Databases</dt>
<dd>
One important thing na <b>how we go store</b> di data, meaning how to arrange am so e go allow faster processing. Different types of databases dey store structured and unstructured data, wey <a href="../../2-Working-With-Data/README.md">we go look into for our course</a>.
</dd>
<dt>Big Data</dt>
<dd>
Many times, we need to store and process very large amounts of data wey get fairly simple structure. Special methods and tools dey to store dat data across a computer cluster and process am efficiently.
</dd>
<dt>Machine Learning</dt>
<dd>
One way to understand data na to <b>build one model</b> wey fit predict the result we want. Dem dey call the process of developing models from data <b>machine learning</b>. You fit check out our <a href="https://aka.ms/ml-beginners">Machine Learning for Beginners</a> Curriculum to learn more about am.
</dd>
<dt>Artificial Intelligence</dt>
<dd>
Artificial intelligence (AI) dey develop systems wey fit do tasks like reasoning, perception, and language processing. Some methods use models wey dem don train; others use clear rules. Machine learning na one area of AI. These systems fit help extract structured information from text or images, but their predictions no show say dem understand things like humans.
</dd>
<dt>Visualization</dt>
<dd>
People no fit make sense of huge amounts of data, but once we create useful visualizations with the data, we fit understand am better and draw some conclusions. So, e important to know plenty ways to visualize information—na something we go cover for <a href="../../3-Data-Visualization/README.md">Section 3</a> of our course. Related fields also include <b>Infographics</b>, and <b>Human-Computer Interaction</b> in general. 
</dd>
</dl>

## Kinds of Data

As we don talk before, data dey everywhere. E dey useful make we sabi di difference between **wey get structure** and **wey no get structure** ways of representing data. Data wey get structure dey follow one clear schema, plenty times as one table or group of tables. Content wey no get structure, like prose or image, no dey follow table schema directly. **Partly structured** data dey use features like named fields or tags, but e no necessarily share one fixed table layout. One file fit contain any of these ways of representing data.

| Wey get structure                                                                   | Wey get small structure                                                                                | Wey no get structure                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| List of people and their phone numbers                                      | Wikipedia pages wey get links                                                                     | Text from Encyclopedia Britannica        |
| Temperature for all rooms inside one building every minute for di last 20 years | Collection of scientific papers for JSON format with authors, date of publication, and abstract | File share with company documents     |
| Number of visitors wey enter one building each hour                              | Internet pages                                                                                 | Images wey dem use with permission             |

## Where We Fit Get Data

Plenty places dey where we fit get data, and e no go possible to list all of dem! But make we mention some usual places where you fit get data:

* **Wey Get Structure**
  - **Internet of Things** (IoT), wey include data from different sensors, like sensors wey dey measure temperature or pressure, dey provide plenty useful data. For example, if dem equip office building with IoT sensors, we fit control heating and lighting automatically so costs go reduce. 
  - **Surveys** wey we dey ask users to fill after dem buy something or visit website.
  - **Behavior Analysis** fit help us understand, for example, how far user dey go inside website and wetin usually make dem comot from am.
* **Wey No Get Structure**
  - **Texts** fit be rich source of useful insights, like one overall **score wey show general feeling**, or to pull out keywords and meaning.
  - **Pictures** or **video**. We fit use video from surveillance camera estimate how much traffic dey road, and tell people about possible traffic jam.
* **Wey Get Small Structure**
  - Web server **logs**, like JSON records, fit help count how many requests different pages get. The time wey request happen alone no tell us how long person read page.
  - **Social-network records** fit describe connections and interactions. Dem no prove person character or wetin dem plan to do. Collect and analyze personal data only when get proper reason and permission.

If you know different places wey data fit come from, you fit think about different situations where dem fit use data science techniques to understand wetin dey happen better and improve business processes.

## Wetin You Fit Do with Data

For Data Science, we dey focus on dese steps for data journey:

<dl>
<dt>1) Data Collection</dt>
<dd>
Di first step na to gather di data. For plenty cases, e fit be straightforward process, like when data dey come from web application enter database, but sometimes we need use special techniques. For example, data from IoT sensors fit too plenty, and e good make we use buffering endpoints like IoT Hub to collect all di data before we process am further.
</dd>
<dt>2) Data Storage</dt>
<dd>
To store data fit hard, especially if we dey talk about big data. When we dey decide how to store data, e make sense to think ahead about how you go like query di data for future. Data fit dey stored in different ways:
<ul>
<li>Relational database dey store collection of tables, and e dey use special language wey dem call SQL to query dem. Usually, dem arrange tables into different groups wey dem call schemas. For plenty cases, we need convert di data from di original form make e fit di schema.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> systems fit store documents, key-value pairs, graphs or other models. For example, Azure Cosmos DB for NoSQL dey store JSON documents and dey support queries wey be like SQL. Schema validation, joins and relationship constraints dey differ from product to product; flexible schema no mean say you no need validate data.</li>
<li>A <a href="https://en.wikipedia.org/wiki/Data_lake">data lake</a> fit hold structured, semi-structured and unstructured data for im original or processed forms. Big collections fit need distributed processing. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, for example, na column-oriented format for structured tabular data wey dem often store for data lake.</li>
</ul>
</dd>
<dt>3) Data Processing</dt>
<dd>
Na di most exciting part of di data journey, wey involve changing di data from im original form enter form wey we fit use for visualization/model training. When we dey work with unstructured data like text or images, we fit need use some AI techniques to extract <b>features</b> from di data, and so change am into structured form.
</dd>
<dt>4) Visualization / Wetin People Understand</dt>
<dd>
Plenty times, to understand di data, we need visualize am. Different visualizations fit show patterns, gaps or surprising values. Statistical techniques help check hypotheses and measure associations, but correlation wey we observe no prove say one thing cause di other.
</dd>
<dt>5) Training predictive model</dt>
<dd>
Because di main goal of data science na to fit make decisions based on data, we fit want use di techniques of <a href="http://github.com/microsoft/ml-for-beginners">Machine Learning</a> to build predictive model. We fit then use am to make predictions with new data sets wey get similar structures.
</dd>
</dl>

Of course, e depend on di actual data, some steps fit no dey needed (for example, if di data don already dey database, or if we no need train model), or we fit repeat some steps plenty times (like data processing).

## Digitalization and Digital Transformation

For di last decade, plenty businesses don start understand how important data be wen dem dey make business decisions. To use data science principles to run business, first dem need collect some data, wey mean turn business processes into digital form. Dem dey call dis **digitalization**. To use data science techniques on dis data to guide decisions fit lead to big increase for productivity (or even make business change direction), and dem dey call dis **digital transformation**.

Make we look one example. Suppose we get data science course (like dis one) wey we dey teach online to students, and we want use data science to improve am. How we fit do am?

We fit start by asking, "Wetin we fit turn into digital data?" Di simplest way na to measure how long e dey take each student to finish each module, and measure wetin dem learn by giving dem multiple-choice test at di end of each module. If we calculate average time wey all students take, we fit find which modules dey hard pass for students, and work to make dem simpler.

> You fit argue say dis method no perfect, because modules fit get different lengths. E probably go fair pass if we divide di time by di length of di module (by number of characters), and compare those values instead.

Wen we start to analyze results from multiple-choice tests, we fit try find out which concepts students dey find hard to understand, and use dat information improve the content. To do dat, we need design tests so say each question connect to one particular concept or chunk of knowledge.

We fit still compare how learners dey complete am for different learning conditions, like device type or whether dem get quiet place to study, when e dey appropriate to collect that information. The time wey person take finish no show ability by itself: wetin dem don experience before, accessibility, interruptions and network connection fit all affect am. Join the measurements with feedback wey learners give by choice before you change the course, instead make you exclude learners because of age or another demographic category.

## Wetin you go learn and wetin you need sabi first

You go describe the data-science process, tell the difference between wetin person observe and conclusion wey get good reason, and follow one text example from how dem collect am reach how dem show am visually. You no need know statistics before; basic Python go help for the optional notebook. Use the root [guide for installation](../../INSTALLATION.md).

Before you start to gather data, identify the purpose, permissions, and how long you go keep am. Useful analysis fit stop for clear visualization or one decision; you no always need to train predictive model.

## 🚀 Challenge

### Setup and wetin suppose happen

Follow di root [installation guide](../../INSTALLATION.md) and install all di things wey e need before you select your notebook kernel. Run each notebook from im own directory. By default, e need live access to Wikipedia; di notebook explain how to provide one saved HTML article wit `WIKIPEDIA_HTML` when you dey offline. If one article no dey available, na acquisition step wey don block, no be successful analysis wey just empty.

Di notebook dey produce article text wey no empty, keyword scores, bar chart and word cloud under `outputs` (abi `COURSE_OUTPUT_DIR`). E no dey ever overwrite di illustration wey dem track. Di [notebook wey dem use as reference](solution/notebook.ipynb) dey analyze Machine Learning; di rankings dey depend on di article wey dem retrieve. Compare at least three phrases and explain why keyword score no be scientific conclusion.

For dis challenge, we go try find concepts wey relate to di field of Data Science by checking texts. We go take one Wikipedia article about Data Science, download and process di text, then build word cloud like dis one:

![Word Cloud for Data Science](../../../../translated_images/pcm/ds_wordcloud.664a7c07dca57de0.webp)

Visit [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') to read through di code. You fit also run di code and see how e dey do all di data transformations as e dey happen. 

> If you no sabi how to run code for Jupyter Notebook, check [dis article](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Assignments

* **Task 1**: Change di code above to find out concepts wey relate to di fields of **Big Data** and **Machine Learning**
* **Task 2**: [Think About Data Science Scenarios](assignment.md)

## Credits

[Dmitry Soshnikov](http://soshnikov.com) write dis lesson with ♥️

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->