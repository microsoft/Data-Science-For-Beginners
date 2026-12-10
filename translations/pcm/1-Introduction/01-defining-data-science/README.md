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
One important thing na <b>how to store</b> di data, wey mean how to arrange am so e go process faster. Different kinds of databases dey store structured and unstructured data, and <a href="../../2-Working-With-Data/README.md">we go look dem for our course</a>.
</dd>
<dt>Big Data</dt>
<dd>
Many times, we need store and process very large amount of data wey get simple structure. Special methods and tools dey to store dat data across different computers inside computer cluster, and process am well.
</dd>
<dt>Machine Learning</dt>
<dd>
One way to understand data na to <b>build a model</b> wey go fit predict wetin we want. Dem dey call di process of building models from data <b>machine learning</b>. You fit check our <a href="https://aka.ms/ml-beginners">Machine Learning for Beginners</a> Curriculum to learn more about am.
</dd>
<dt>Artificial Intelligence</dt>
<dd>
Artificial intelligence (AI) sef dey depend on data, and e involve building very complex models wey copy how human mind dey work. Machine learning na one area of AI. AI methods often dey help us turn unstructured data (for example, natural language) into structured insights.
</dd>
<dt>Visualization</dt>
<dd>
Human beings no fit understand huge amount of data easily, but once we create useful visualizations with dat data, we fit understand am better and draw some conclusions. So, e important make we know plenty ways to show information with pictures—na something we go cover for <a href="../../3-Data-Visualization/README.md">Section 3</a> of our course. Other related fields include <b>Infographics</b>, and <b>Human-Computer Interaction</b> generally.
</dd>
</dl>

## Kinds of Data

As we don talk already, data dey everywhere. We just need collect am the right way! E good make we know di difference between **structured** and **unstructured** data. Di first one usually dey arranged in one clear structure, often as one table or plenty tables, while di other one na just collection of files. Sometimes, we fit also talk about **semi-structured** data, wey get some kind structure but e fit change plenty.

| Structured                                                                   | Semi-structured                                                                                | Unstructured                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| List of people with their phone numbers                                      | Wikipedia pages with links                                                                     | Text of Encyclopedia Britannica        |
| Temperature in all rooms of a building at every minute for the last 20 years | Collection of scientific papers in JSON format with authors, data of publication, and abstract | File share with corporate documents     |
| Data for age and gender of all people entering the building                  | Internet pages                                                                                 | Raw video feed from surveillance camera |

## Where We Fit Get Data

Plenty places dey where we fit get data, and e no go possible to list all of dem! But make we mention some usual places where you fit get data:

* **Structured**
  - **Internet of Things** (IoT), wey include data from different sensors, like temperature or pressure sensors, dey provide plenty useful data. For example, if office building get IoT sensors, we fit control heating and lights automatically to reduce cost.
  - **Surveys** wey we ask users to fill after dem buy something, or after dem visit website.
  - **Analysis of behavior** fit, for example, help us understand how far user dey go inside website, and di usual reason wey make am leave di site.
* **Unstructured**
  - **Texts** fit provide plenty insights, like general **sentiment score**, or finding keywords and meaning.
  - **Images** or **Video**. Video from surveillance camera fit help us estimate traffic for road, and tell people about possible traffic jam.
  - Web server **Logs** fit help us understand which pages for our site people dey visit pass, and how long dem dey stay.
* Semi-structured
  - **Social Network** graphs fit provide plenty data about users’ personalities and how well information fit spread.
  - If we get plenty photographs from party, we fit try to get **Group Dynamics** data by building graph of people wey dey take pictures with each other.

If you know different places wey data fit come from, you fit think about different situations where dem fit use data science techniques to understand wetin dey happen better and improve business processes.

## Wetin You Fit Do with Data

For Data Science, we dey focus on dese steps for data journey:

<dl>
<dt>1) Data Acquisition</dt>
<dd>
Di first step na to collect di data. For plenty cases, e fit be simple process, like data wey dey enter database from web application, but sometimes we need use special methods. For example, data from IoT sensors fit plenty too much, so e good make we use buffering endpoints like IoT Hub to collect all di data before we process am further.
</dd>
<dt>2) Data Storage</dt>
<dd>
To store data fit hard, especially if na big data we dey talk about. Wen we dey decide how to store data, e make sense to think about how you go want search for di data later. Dem fit store data in some different ways:
<ul>
<li>Relational database dey store collection of tables, and e dey use special language wey dem call SQL to search inside dem. Usually, dem dey arrange tables into different groups wey dem call schemas. Plenty times, we need change di data from di original form so e go fit di schema.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">A NoSQL</a> database, like <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, no force data to follow schemas, and e allow people store more complex data, for example, hierarchical JSON documents or graphs. But NoSQL databases no get all di rich ways to search wey SQL get, and dem no fit enforce referential integrity, wey mean rules about how data dey arranged inside tables and how tables relate to each other.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Data Lake</a> storage dey used for large collections of data wey still dey raw, unstructured form. People often dey use data lakes with big data, where all di data no fit enter one computer, so dem need store and process am with cluster of servers. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> na data format wey people often dey use together with big data.</li> 
</ul>
</dd>
<dt>3) Data Processing</dt>
<dd>
Na dis be di most exciting part of di data journey. E involve changing di data from di original form into form wey we fit use for visualization/model training. Wen we dey work with unstructured data like text or images, we fit need use some AI techniques to get <b>features</b> from di data, so we go change am into structured form.
</dd>
<dt>4) Visualization / Human Insights</dt>
<dd>
Many times, to understand data, we need show am with pictures. If we get plenty different visualization techniques to use, we fit find di right way to see am and get insight. Often, data scientist need to "play with data", show am plenty times and look for some relationships. Also, we fit use statistical techniques to test hypothesis or prove say different parts of data get connection.
</dd>
<dt>5) Training a predictive model</dt>
<dd>
Since di final goal of data science na to make decisions based on data, we fit want use <a href="http://github.com/microsoft/ml-for-beginners">Machine Learning</a> techniques to build model wey fit predict. We fit then use am to make predictions with new data sets wey get similar structure.
</dd>
</dl>

Of course, e depend on di actual data, some steps fit no dey needed (for example, if di data don already dey database, or if we no need train model), or we fit repeat some steps plenty times (like data processing).

## Digitalization and Digital Transformation

For di last decade, plenty businesses don start understand how important data be wen dem dey make business decisions. To use data science principles to run business, first dem need collect some data, wey mean turn business processes into digital form. Dem dey call dis **digitalization**. To use data science techniques on dis data to guide decisions fit lead to big increase for productivity (or even make business change direction), and dem dey call dis **digital transformation**.

Make we look one example. Suppose we get data science course (like dis one) wey we dey teach online to students, and we want use data science to improve am. How we fit do am?

We fit start by asking, "Wetin we fit turn into digital data?" Di simplest way na to measure how long e dey take each student to finish each module, and measure wetin dem learn by giving dem multiple-choice test at di end of each module. If we calculate average time wey all students take, we fit find which modules dey hard pass for students, and work to make dem simpler.

> You fit argue say dis method no perfect, because modules fit get different lengths. E probably go fair pass if we divide di time by di length of di module (by number of characters), and compare those values instead.

Wen we start to analyze results from multiple-choice tests, we fit try find out which concepts students dey find hard to understand, and use dat information improve the content. To do dat, we need design tests so say each question connect to one particular concept or chunk of knowledge.

If we wan make am even more complex, we fit plot di time wey each module take against di age category of students. We fit discover say for some age categories, e dey take too much time to finish di module, or say students dey drop out before dem finish am. Dis fit help us give age recommendations for di module, and reduce people dissatisfaction wey wrong expectations dey cause.

## 🚀 Challenge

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