# The Data Science Lifecycle: Analyzing

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../sketchnotes/15-Analyzing.png)|
|:---:|
| Data Science Lifecycle: Analyzing - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

## [Pre-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/28)

Analysis helps us assess whether the available data can answer a question or support solving a problem; sometimes it reveals that more or different data is needed. This lesson focuses on **Exploratory Data Analysis (EDA)**: examining summaries and visualizations to understand patterns, relationships, and limitations before drawing conclusions or building models.

We'll use a small extract of an email word-count dataset from [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) with Python and pandas. The included [`emails.csv`](../../data/emails.csv) contains 406 rows, an email identifier, and 16 word-count columns. It does not include spam labels, so we can explore word counts but cannot evaluate a spam classifier with this extract. Use the [notebook](notebook.ipynb) in this directory to follow along.

## Exploratory Data Analysis

The capture phase of the lifecycle is where the data is acquired as well as the problems and questions at hand, but how do we know the data can help support the end result? 
Recall that a data scientist may ask the following questions when they acquire the data:
-   Do I have enough data to solve this problem?
-   Is the data of acceptable quality for this problem?
-   If I discover additional information through this data, should we consider changing or redefining the goals?
Exploratory Data Analysis is the process of getting to know that data and can be used to answer these questions, as well identify the challenges of working with the dataset. Let’s focus on some of the techniques used to achieve this.

## Data Profiling, Descriptive Statistics, and Pandas
How do we evaluate if we have enough data to solve this problem? Data profiling can summarize and gather some general overall information about our dataset through techniques of descriptive statistics. Data profiling helps us understand what is available to us, and descriptive statistics helps us understand how many things are available to us. 

In a few of the previous lessons, we have used Pandas to provide some descriptive statistics with the [`describe()` function]( https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html). It provides the count, max and min values, mean, standard deviation and quantiles on the numerical data. Using descriptive statistics like the `describe()` function can help you assess how much you have and if you need more.

## Sampling and Querying
Exploring every row in a large dataset can take time. **Sampling** means selecting a smaller group of rows to examine. A well-chosen random sample can help you estimate patterns in the larger dataset. A larger sample can reduce random variation, but it does not fix bias: for example, collecting more weekday taxi trips will not tell us how people travel on weekends. Consider both the sample size and which people or events are represented.
Pandas has the [`sample()` function in its library](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) where you can pass an argument of how many random samples you’d like to receive and use. 

General querying of the data can help you answer some general questions and theories you may have. In contrast to sampling, queries allow you to have control and focus on specific parts of the data you have questions about. 
The [`query()` method](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filters rows using a condition. For example, `email_df.query('the < to')` returns emails whose count for `to` exceeds their count for `the`; it keeps all columns. To select columns instead, use column names, such as `email_df[['the', 'to']]`.

## Exploring with Visualizations
You don’t have to wait until the data is thoroughly cleaned and analyzed to start creating visualizations. In fact, having a visual representation while exploring can help identify patterns, relationships, and problems in the data. Furthermore, visualizations provide a means of communication with those who are not involved with managing the data and can be an opportunity to share and clarify additional questions that were not addressed in the capture stage. Refer to the [section on Visualizations](../../3-Data-Visualization/README.md) to learn more about some popular ways to explore visually.

## Exploring to identify inconsistencies
All the topics in this lesson can help identify missing or inconsistent values, but pandas provides methods to check for some of these. [`isna()` or `isnull()`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) identify recognized missing values such as `NaN` or `None`; they do not automatically flag every placeholder, such as `"unknown"`, or an implausible number. Explore why values are missing or inconsistent before deciding what [actions to take to resolve them](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Assignment

[Exploring for answers](assignment.md)
