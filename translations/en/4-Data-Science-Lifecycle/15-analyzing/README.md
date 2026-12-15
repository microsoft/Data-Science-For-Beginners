# The Data Science Lifecycle: Analyzing

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/en/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Data Science Lifecycle: Analyzing - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

## [Pre-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Learning objectives and prerequisites

Use the course Python environment and start the notebook in this lesson
directory. Building on lesson 7 and lesson 14, you will summarize, sample and
query data; identify inconsistencies; and explain why patterns do not by
themselves establish causation or representativeness.

Analyzing in the data lifecycle investigates whether the available data can support an answer to a question. It may reveal that more or different evidence is needed. This step can also evaluate whether a model addresses the intended problem. This lesson focuses on Exploratory Data Analysis (EDA): techniques for discovering features, relationships and limitations before modeling.

 We'll be using an example dataset from [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) to show how this can be applied with Python and the Pandas library. This dataset contains a count of some common words found in emails, the sources of these emails are anonymous. Use the [notebook](notebook.ipynb) in this directory to follow along.

## Exploratory Data Analysis

The capture phase of the lifecycle is where the data is acquired as well as the problems and questions at hand, but how do we know the data can help support the end result? 
Recall that a data scientist may ask the following questions when they acquire the data:

-   Do I have enough data to solve this problem?
-   Is the data of acceptable quality for this problem?
-   If I discover additional information through this data, should we consider changing or redefining the goals?
Exploratory Data Analysis is the process of getting to know that data and can be used to answer these questions, as well identify the challenges of working with the dataset. Let’s focus on some of the techniques used to achieve this.

## Data Profiling, Descriptive Statistics, and Pandas

How do we evaluate if we have enough data to solve this problem? Data profiling can summarize and gather some general overall information about our dataset through techniques of descriptive statistics. Data profiling helps us understand what is available to us, and descriptive statistics helps us understand how many things are available to us. 

In previous lessons, we used pandas' [`describe()` method](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) to summarize numerical columns. It reports nonmissing counts, minimum and maximum values, means, standard deviations and quantiles. These summaries help you inspect coverage and unusual values, but do not by themselves establish that the data is sufficient or representative.

## Sampling and Querying

Exploring everything in a large dataset can be time consuming. A sample is a smaller selection that helps us inspect the data. A larger, well-designed sample can reduce random uncertainty, but size alone cannot repair selection bias. Generalizing to a population requires understanding how observations were selected. The notebook uses `random_state=42` so that its ten-row inspection is repeatable; this does not make the underlying email source representative.
Pandas has the [`sample()` function in its library](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) where you can pass an argument of how many random samples you’d like to receive and use. 

General querying of the data can help you answer some general questions and theories you may have. In contrast to sampling, queries allow you to have control and focus on specific parts of the data you have questions about. 
The [`query()` method](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filters **rows** using a condition. In the notebook, `email_df.query("the < to")` selects emails containing more occurrences of “to” than “the”. Selecting columns is a separate operation, such as `email_df[["the", "to"]]`.

## Exploring with Visualizations

You don’t have to wait until the data is thoroughly cleaned and analyzed to start creating visualizations. In fact, having a visual representation while exploring can help identify patterns, relationships, and problems in the data. Furthermore, visualizations provide a means of communication with those who are not involved with managing the data and can be an opportunity to share and clarify additional questions that were not addressed in the capture stage. Refer to the [section on Visualizations](../../3-Data-Visualization/README.md) to learn more about some popular ways to explore visually.

## Exploring to identify inconsistencies

All the topics in this lesson can help identify missing or inconsistent values, but pandas provides functions to check for some of these. [isna() or isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) can check for missing values. One important piece of exploring for these values within your data is to explore why they ended up that way in the first place. This can help you decide on what [actions to take to resolve them](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Assignment

[Exploring for answers](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->