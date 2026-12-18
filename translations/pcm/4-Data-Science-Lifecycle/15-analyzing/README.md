# The Data Science Lifecycle: Analyzing

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pcm/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Data Science Lifecycle: Analyzing - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

## [Pre-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Wetín you go learn and wetín you need sabi first

Use di Python environment for dis course and start di notebook for dis lesson
directory. Based on lesson 7 and lesson 14, you go summarize, sample and
query data; find things wey no match; and explain why patterns no dey prove by
demself say na cause-and-effect or say dem represent everybody.

To analyze for data lifecycle na to check whether di data wey dey available fit answer question. E fit show say dem need more evidence or different kind evidence. Dis step fit also check whether model dey solve di problem wey dem intend. Dis lesson focus on Exploratory Data Analysis (EDA): techniques to find features, relationships and limitations before modeling.

We go use one example dataset from [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) to show how we fit use Python and Pandas library take do am. Dis dataset get count of some common words wey dey emails, but di sources of di emails dey anonymous. Use di [notebook](notebook.ipynb) wey dey dis directory to follow di steps.

## Exploratory Data Analysis

Di capture phase for di lifecycle na di stage wey dem dey collect di data and di problems/questions wey dey ground, but how we go take know say di data fit support di final result? 
Make we remember say data scientist fit ask dis kind questions when dem dey collect data:

-   I get enough data to solve dis problem?
-   Di quality of di data dey okay for dis problem?
-   If I find new information from di data, we go need change or redefine di goals?
Exploratory Data Analysis na di process wey go help us sabi di data well and fit help answer dis kind questions, plus identify di wahala wey dey di dataset. Make we look some techniques wey dem dey use to achieve dis.

## Data Profiling, Descriptive Statistics, and Pandas

How we go take know say we get enough data to solve dis problem? Data profiling fit summarize and gather general information about di dataset through descriptive statistics techniques. Data profiling dey help us understand wetin dey available, and descriptive statistics dey help us understand how many things dey available.

For previous lessons, we don use pandas' [`describe()` method](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) to summarize number columns. E dey report counts wey no miss, smallest and biggest values, averages, standard deviations and quantiles. These summaries fit help you check coverage and unusual values, but dem no show by themselves say the data plenty enough or represent the whole group.

## Sampling and Querying

To explore everything wey dey inside one big dataset fit take plenty time. Sample na small selection wey dey help us inspect the data. Bigger sample wey dem design well fit reduce random uncertainty, but size by itself no fit correct selection bias. To generalize am to one population, you need understand how dem select the observations. The notebook dey use `random_state=42` so e go make the ten-row inspection repeatable; this no mean say the email source wey dey underneath represent the whole population.
Pandas get the [`sample()` function for im library](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) wey you fit pass argument give am to choose how many random samples you wan get and use. 

To dey query data generally fit help you answer some general questions and theories wey you fit get. Different from sampling, queries let you control and focus on specific parts of the data wey you get questions about. 
Di [`query()` method](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) dey filter **rows** wey dey use one condition. For the notebook, `email_df.query("the < to")` dey select emails wey get “to” more times pass “the”. To select columns na separate operation, like `email_df[["the", "to"]]`.

## Exploring with Visualizations

You no need wait until dem don clean and analyze the data well well before you start creating visualizations. In fact, having a visual representation as you dey explore fit help identify patterns, relationships, and problems inside the data. Plus, visualizations provide one way to communicate with people wey no dey involved in managing the data, and e fit be chance to share and clarify extra questions wey dem no address for the capture stage. Refer to the [section on Visualizations](../../3-Data-Visualization/README.md) to learn more about some popular ways to explore visually.

## Exploring to identify inconsistencies

All di topics for dis lesson fit help you identify values wey dey miss or no dey consistent, but pandas get functions wey fit check some of dem. [isna() or isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) fit check for values wey dey miss. One important part of exploring these values inside your data na to find out why dem end up like dat from di beginning. This fit help you decide wetin be di [actions to take to fix dem](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Assignment

[Exploring for answers](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->