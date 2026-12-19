# Working with Data: Data Preparation

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/en/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Data Preparation - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

## [Pre-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Depending on its source, raw data may contain some inconsistencies that will cause challenges in analysis and modeling. In other words, this data can be categorized as “dirty” and will need to be cleaned up. This lesson focuses on techniques for cleaning and transforming the data to handle challenges of missing, inaccurate, or incomplete data. Topics covered in this lesson will utilize Python and the Pandas library and will be [demonstrated in the notebook](notebook.ipynb) within this directory.

Use the root Python requirements and run from this lesson directory. The notebook intentionally raises a `TypeError` when summing an array containing `None`; read the explanation, then continue with the next cell. This single cell is tagged `raises-exception` for bounded validation. Comment-only practice cells and the final TODO remain student work, not completed solutions.

Assign filled columns explicitly, for example `df['age'] = df['age'].fillna(df['age'].median())`. Do not use `df['age'].fillna(..., inplace=True)`: mutating a selected Series does not reliably update its parent, particularly with pandas Copy-on-Write. Forward/backward fill uses `.ffill()` and `.bfill()`; only use it when the row ordering has a meaningful relationship.

For near-duplicates, `.str.strip()` only trims the ends; `.str.replace(r'\s+', ' ', regex=True).str.strip()` also collapses internal whitespace. Matching names are candidates for review, **not unique person IDs**. The notebook flags candidates and preserves distinct IDs and purchase records rather than silently deleting people.

## Learning objectives and prerequisites

After lesson 07, you will inspect missing values, choose and justify a cleaning strategy, and distinguish a duplicate record from a possible shared name. The root Python environment supplies the libraries; no service account is needed. Preserve original values and explain each transformation so another person can review your decisions.

## The importance of cleaning data

- **Ease of use and reuse**: When data is properly organized and normalized it’s easier to search, use, and share with others.

- **Consistency**: Data science often requires working with more than one dataset, where datasets from different sources need to be joined together. Making sure that each individual data set has common standardization will ensure that the data is still useful when they are all merged into one dataset.

- **Model quality**: Appropriate cleaning can improve model quality; unjustified imputation or deletion can also introduce bias. Fit learned preprocessing on training data only, and evaluate its effect rather than assuming every cleaning step helps.

## Common cleaning goals and strategies

- **Exploring a dataset**: Data exploration, which is covered in a [later lesson](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) can help you discover data that needs to be cleaned up. Visually observing values within a dataset can set expectations of what that rest of it will look like, or provide an idea of the problems that can be resolved. Exploration can involve basic querying, visualizations, and sampling.

-  **Formatting**: Depending on the source, data can have inconsistencies in how it’s presented. This can cause problems in searching for and representing the value, where it’s seen within the dataset but is not properly represented in visualizations or query results. Common formatting problems involve resolving whitespace, dates, and data types. Resolving formatting issues is typically up to the people who are using the data. For example, standards on how dates and numbers are presented can differ by country. 

- **Duplications**: Repeated rows can result from an accidental repeated import, a legitimate repeated event or a one-to-many join. Define what one record represents before removing anything. Check identifiers and totals to distinguish duplicate records from repeated values.

- **Missing Data**: Missing data can cause inaccuracies as well as weak or biased results. Sometimes these can be resolved by a "reload" of the data, filling in the missing values with computation and code like Python, or simply just removing the value and corresponding data. There are numerous reasons for why data may be missing and the actions that are taken to resolve these missing values can be dependent on how and why they went missing in the first place. 

## Exploring DataFrame information
>
> **Learning goal:** By the end of this subsection, you should be comfortable finding general information about the data stored in pandas DataFrames.

Once you have loaded your data into pandas, it will more likely than not be in a DataFrame(refer to the previous [lesson](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) for detailed overview). However, if the data set in your DataFrame has 60,000 rows and 400 columns, how do you even begin to get a sense of what you're working with? Fortunately, [pandas](https://pandas.pydata.org/) provides some convenient tools to quickly look at overall information about a DataFrame in addition to the first few and last few rows.

In order to explore this functionality, we will import the Python scikit-learn library and use an iconic dataset: the **Iris data set**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |sepal length (cm)|sepal width (cm)|petal length (cm)|petal width (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: To start off, the `info()` method is used to print a summary of the content present in a `DataFrame`. Let's take a look at this dataset to see what we have:

```python
iris_df.info()
```

```text
RangeIndex: 150 entries, 0 to 149
Data columns (total 4 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   sepal length (cm)  150 non-null    float64
 1   sepal width (cm)   150 non-null    float64
 2   petal length (cm)  150 non-null    float64
 3   petal width (cm)   150 non-null    float64
dtypes: float64(4)
memory usage: 4.8 KB
```

From this, we know that the *Iris* dataset has 150 entries in four columns with no null entries. All of the data is stored as 64-bit floating-point numbers.

- **DataFrame.head()**: Next, to check the actual content of the `DataFrame`, we use the `head()` method. Let's see what the first few rows of our `iris_df` look like:

```python
iris_df.head()
```

```text
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2
```

- **DataFrame.tail()**: Conversely, to check the last few rows of the `DataFrame`, we use the `tail()` method:

```python
iris_df.tail()
```

```text
     sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
145                6.7               3.0                5.2               2.3
146                6.3               2.5                5.0               1.9
147                6.5               3.0                5.2               2.0
148                6.2               3.4                5.4               2.3
149                5.9               3.0                5.1               1.8
```

> **Takeaway:** Even just by looking at the metadata about the information in a DataFrame or the first and last few values in one, you can get an immediate idea about the size, shape, and content of the data you are dealing with.

## Dealing with Missing Data
>
> **Learning goal:** By the end of this subsection, you should know how to replace or remove null values from DataFrames.

Many datasets contain missing values. How you handle them can affect both your analysis and the decisions based on it.

One marker you have already seen is `NaN`, or Not a Number. It is a special floating-point value that pandas commonly uses to represent a missing numeric observation.

The missing-value marker depends on dtype: floating-point columns commonly use `NaN`, datetime columns use `NaT`, and nullable pandas types can use `pd.NA`. Python `None` can also occur in object columns or be converted to the column's missing marker. Use `isna()`/`notna()` rather than comparing values directly to these markers, and inspect dtype before choosing an operation.

Explore `NaN` and `None` in this lesson's [notebook](notebook.ipynb). The deliberate `TypeError` demonstrates a NumPy object array, not the behavior of every pandas reduction.

- **Detecting null values**: In `pandas`, the `isnull()` and `notnull()` methods are your primary methods for detecting null data. Both return Boolean masks over your data. We will be using `numpy` for `NaN` values:

```python
import numpy as np

example1 = pd.Series([0, np.nan, '', None])
example1.isnull()
```

```text
0    False
1     True
2    False
3     True
dtype: bool
```

Look closely at the output. Zero is a valid number, not a missing value. The empty string `''` is also treated as a present value here. If your source uses an empty string to mean "unknown", record that convention and explicitly convert it to a missing-value marker before analysis.

Now, let's turn this around and use these methods in a manner more like you will use them in practice. You can use Boolean masks  directly as a ``Series`` or ``DataFrame`` index, which can be useful when trying to work with isolated missing (or present) values.

> **Takeaway**: Both the `isnull()` and `notnull()` methods produce similar results when you use them in `DataFrame`s: they show the results and the index of those results, which will help you enormously as you wrestle with your data.

- **Dropping null values**: pandas can remove missing entries from a `Series` or rows and columns from a `DataFrame`. Dataset size alone does not justify deletion: first consider why values are missing and whether removal would bias your results. To see the operation, return to `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Before assigning the result back, `example1.dropna()` selects the same values as `example1[example1.notnull()]`. Assigning the result replaces our variable with the filtered Series; the remaining index labels are still 0 and 2.

Because `DataFrame`s have two dimensions, they afford more options for dropping data.

```python
example2 = pd.DataFrame([[1,      np.nan, 7], 
                         [2,      5,      8], 
                         [np.nan, 6,      9]])
example2
```

|      | 0 | 1 | 2 |
|------|---|---|---|
|0     |1.0|NaN|7  |
|1     |2.0|5.0|8  |
|2     |NaN|6.0|9  |

(Did you notice that pandas upcast two of the columns to floats to accommodate the `NaN`s?)

You cannot drop a single value from a `DataFrame`, so you have to drop full rows or columns. Depending on what you are doing, you might want to do one or the other, and so pandas gives you options for both. Because in data science, columns generally represent variables and rows represent observations, you are more likely to drop rows of data; the default setting for `dropna()` is to drop all rows that contain any null values:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

If necessary, you can drop NA values from columns. Use `axis=1` to do so:

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Notice that this can drop a lot of data that you might want to keep, particularly in smaller datasets. What if you just want to drop rows or columns that contain several or even just all null values? You specify those setting in `dropna` with the `how` and `thresh` parameters.

By default, `how='any'`. Use `help(example2.dropna)` to inspect the available options. Setting `how='all'` drops only rows or columns whose values are all missing. Let's add an entirely missing column to our example:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

The `thresh` parameter gives you finer-grained control: you set the number of *non-null* values that a row or column needs to have in order to be kept:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Here, the first and last row have been dropped, because they contain only two non-null values.

- **Filling null values**: Depending on your dataset, it can sometimes make more sense to fill null values with valid ones rather than drop them. You could use `isnull` to do this in place, but that can be laborious, particularly if you have a lot of values to fill. Because this is such a common task in data science, pandas provides `fillna`, which returns a copy of the `Series` or `DataFrame` with the missing values replaced with one of your choosing. Let's create another example `Series` to see how this works in practice.

```python
example3 = pd.Series([1, np.nan, 2, None, 3], index=list('abcde'))
example3
```

```text
a    1.0
b    NaN
c    2.0
d    NaN
e    3.0
dtype: float64
```

You can fill all of the null entries with a single value, such as `0`:

```python
example3.fillna(0)
```

```text
a    1.0
b    0.0
c    2.0
d    0.0
e    3.0
dtype: float64
```

You can **forward-fill** null values, which is to use the last valid value to fill a null:

```python
example3.ffill()
```

```text
a    1.0
b    1.0
c    2.0
d    2.0
e    3.0
dtype: float64
```

You can also **back-fill** to propagate the next valid value backward to fill a null:

```python
example3.bfill()
```

```text
a    1.0
b    2.0
c    2.0
d    3.0
e    3.0
dtype: float64
```

For a `DataFrame`, you can specify an `axis` along which to fill missing values. Using `example2` again:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Notice that when a previous value is not available for forward-filling, the null value remains.

This is a mechanical demonstration, not a recommendation to copy across unrelated columns. Filling a missing temperature from a neighboring population column would be meaningless. Forward-fill only when the ordering and meaning of the observations justify it.

> **Takeaway:** There are multiple ways to deal with missing values in your datasets. The specific strategy you use (removing them, replacing them, or even how you replace them) should be dictated by the particulars of that data. You will develop a better sense of how to deal with missing values the more you handle and interact with datasets.

## Removing duplicate data

> **Learning goal:** By the end of this subsection, you should be comfortable identifying and removing duplicate values from DataFrames.

In addition to missing data, you will often encounter duplicated data in real-world datasets. Fortunately, `pandas` provides an easy means of detecting and removing duplicate entries.

- **Identifying duplicates: `duplicated`**: You can easily spot duplicate values using the `duplicated` method in pandas, which returns a Boolean mask indicating whether an entry in a `DataFrame` is a duplicate of an earlier one. Let's create another example `DataFrame` to see this in action.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |letters|numbers|
|------|-------|-------|
|0     |A      |1      |
|1     |B      |2      |
|2     |A      |1      |
|3     |B      |3      |
|4     |B      |3      |

```python
example4.duplicated()
```

```text
0    False
1    False
2     True
3    False
4     True
dtype: bool
```

- **Dropping duplicates: `drop_duplicates`:** simply returns a copy of the data for which all of the `duplicated` values are `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Both `duplicated` and `drop_duplicates` default to consider all columns but you can specify that they examine only a subset of columns in your `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Takeaway:** Investigate duplicate records before removing them. Repeated transactions, measurements or shared names may be legitimate. Define the record's key and check the effect on totals; document any rows removed.


## 🚀 Challenge

All of the discussed materials are provided as a [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Additionally, there are exercises present after each section, give them a try!

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Review & Self Study

There are many ways to discover and approach preparing your data for analysis and modeling and cleaning the data is an important step that is a "hands on" experience. Try these challenges from Kaggle to explore techniques that this lesson didn't cover.

- [Data Cleaning Challenge: Parsing Dates](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Data Cleaning Challenge: Scale and Normalize Data](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Assignment

[Evaluating Data from a Form](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->