# Work wit Data: Data Preparation

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pcm/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Data Preparation - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

## [Pre-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Dependin on di source, raw data fit get some wahala wey go make analysis and modeling hard. Dis kain data na wetin dem dey call “dirty” data, and e go need clean up. Dis lesson go show techniques wey go help clean and change di data so e go fit handle wahala like missing, wrong, or incomplete data. Di topics wey dem go cover for dis lesson go use Python and di Pandas library, and dem go [show am for di notebook](notebook.ipynb) wey dey inside dis folder.

Use di Python requirements for di root folder and run am from dis lesson directory. Di notebook purposely dey raise one `TypeError` when e dey add an array wey get `None`; read di explanation, den continue wit di next cell. Dis one cell get tag `raises-exception` for validation wey get limit. Di practice cells wey get only comments and di final TODO still na student work, no be completed solutions.

Assign columns wey don fill directly, for example `df['age'] = df['age'].fillna(df['age'].median())`. No use `df['age'].fillna(..., inplace=True)`: changing a selected Series no dey reliably update the parent, especially with pandas Copy-on-Write. Forward/backward fill dey use `.ffill()` and `.bfill()`; use am only when the row order get meaningful connection.

For names wey nearly be the same, `.str.strip()` e only dey trim the ends; `.str.replace(r'\s+', ' ', regex=True).str.strip()` e still dey collapse extra spaces wey dey inside. Names wey match na candidates for review, **no be unique person IDs**. The notebook dey flag candidates and keep different IDs and purchase records, instead of quietly deleting people.

## Wetin you go learn and wetin you need before you start

After lesson 07, you go inspect values wey dey miss, choose and explain why you pick one cleaning strategy, and know the difference between duplicate record and name wey fit belong to different people. The root Python environment get the libraries; you no need service account. Keep the original values and explain every change so another person fit review your decisions.

## Why e dey important to clean data

- **Make am easy to use and use again**: When dem organize and normalize data well, e dey easier to search, use, and share am with other people.

- **Consistency**: Data science often need make person work with more than one dataset, where dem need join datasets from different sources together. Make sure say dem standardize each dataset in the same way go make sure say the data still dey useful when dem merge all of dem into one dataset.

- **Model quality**: Proper cleaning fit improve model quality; imputation or deletion wey no get good reason fit also bring bias. Fit learned preprocessing on training data only, and evaluate the effect instead of assuming say every cleaning step go help.

## Common cleaning goals and strategies

- **Wetin you fit discover from dataset**: Exploration of data, wey dem go cover for one [lesson wey go come later](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) fit help you find data wey need cleaning. To use eye check values inside dataset fit make you know wetin to expect for the rest of am, or give you idea of problems wey fit solve. Exploration fit involve basic querying, visualizations, and sampling.

-  **Formatting**: Depending on where data come from, e fit get differences for how dem present am. Dis fit cause wahala when dem dey search for and show the value; dem fit see am inside dataset, but no represent am well for visualizations or query results. Common formatting problems include removing extra spaces, fixing dates, and correcting data types. Na usually the people wey dey use the data go decide how to fix formatting wahala. For example, standards for how dem present dates and numbers fit differ from one country to another. 

- **Repeated records**: Rows fit repeat because person import dem by mistake, because the same event happen more than once for real, or because of one-to-many join. First define wetin one record represent before you remove anything. Check identifiers and totals to know the difference between duplicate records and repeated values.

- **Data Wey No Dey**: Data wey no dey fit cause wrong results, and results wey no strong or get bias. Sometimes, person fit fix am by reloading the data, using calculation and code like Python to fill in the missing values, or simply removing the value and the data wey connect to am. Plenty reasons fit make data no dey, and the steps to fix these missing values fit depend on how and why dem go missing for the first place. 

## Exploring DataFrame information
>
> **Wetin you go learn:** By di time you finish dis subsection, you suppose sabi find general information about di data wey dey inside pandas DataFrames.

Wen you don load your data into pandas, e go dey inside DataFrame (check di [previous lesson](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) for detailed overview). But if di DataFrame get 60,000 rows and 400 columns, how you go start to understand wetin you dey work wit? Luckily, [pandas](https://pandas.pydata.org/) get tools wey go help you quickly see di overall information about di DataFrame plus di first few and last few rows.

To explore dis functionality, we go import di Python scikit-learn library and use one popular dataset: di **Iris data set**.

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

- **DataFrame.info**: To start, di `info()` method dey print summary of di content wey dey inside di `DataFrame`. Make we check dis dataset to see wetin we get:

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

From dis, we sabi say di *Iris* dataset get 150 entries for four columns wit no null entries. All di data dey store as 64-bit floating-point numbers.

- **DataFrame.head()**: Next, to check di actual content of di `DataFrame`, we go use di `head()` method. Make we see wetin di first few rows of our `iris_df` look like:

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

- **DataFrame.tail()**: To check di last few rows of di `DataFrame`, we go use di `tail()` method:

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

> **Takeaway:** Just by looking di metadata about di information for DataFrame or di first and last few values, you fit quickly get idea about di size, shape, and content of di data wey you dey deal wit.

## Dealing wit Missing Data
>
> **Wetin you go learn:** By di end of dis subsection, you suppose sabi how to replace or remove null values from DataFrames.

Plenty datasets get missing values. How you handle them fit affect both your analysis and the decisions wey people make based on am.

One marker wey you don already see na `NaN`, or Not a Number. E be special floating-point value wey pandas dey commonly use to represent missing numeric observation.

Marker for missing value dey depend on dtype: floating-point columns plenty times dey use `NaN`, datetime columns dey use `NaT`, and nullable pandas types fit use `pd.NA`. Python `None` fit still show for object columns or dem fit change am to the column marker for missing value. Use `isna()`/`notna()` instead of comparing values directly with these markers, and check dtype before you choose wetin to do.

Check out `NaN` and `None` for dis lesson's [notebook](notebook.ipynb). Di intentional `TypeError` dey show one NumPy object array, no be how every pandas reduction dey behave.

- **Detecting null values**: For `pandas`, di `isnull()` and `notnull()` methods na di main methods to detect null data. Both dey return Boolean masks over your data. We go use `numpy` for `NaN` values:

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

Look well the output. Zero na valid number, e no mean say value dey missing. The empty string `''` dem still dey treat am as value wey dey present for here. If your source dey use empty string to mean "unknown", write down that rule and change am clearly to a missing-value marker before analysis.

Now, make we use dis methods di way you go use dem normally. You fit use Boolean masks directly as ``Series`` or ``DataFrame`` index, wey dey useful wen you wan work wit missing (or present) values.

> **Takeaway**: Both `isnull()` and `notnull()` dey show similar results wen you use dem for `DataFrame`s: dem dey show di results and di index of di results, wey go help you wella as you dey work wit your data.

- **Comotting null values**: pandas fit comot entries wey no get value from one `Series` or rows and columns from one `DataFrame`. Size of dataset by itself no mean say make you delete am: first think about why values no dey and whether removing dem go bias your results. To see the operation, go back to `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Before you assign the result back, `example1.dropna()` e dey select the same values as `example1[example1.notnull()]`. Assigning the result back replaces our variable with the filtered Series; the index labels wey remain still be 0 and 2.

Because `DataFrame`s get two dimensions, e get more options to drop data.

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

(Did you notice say pandas don upcast two of di columns to floats to fit di `NaN`s?)

You no fit drop single value from `DataFrame`, so you go need drop full rows or columns. Depending on wetin you dey do, you fit wan drop one or di other, and pandas dey give you options for both. For data science, columns dey represent variables and rows dey represent observations, so you go likely drop rows of data; di default setting for `dropna()` na to drop all rows wey get any null values:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

If e dey necessary, you fit drop NA values from columns. Use `axis=1` to do am:

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Notice say dis fit drop plenty data wey you fit wan keep, especially for small datasets. Wetin if you wan drop rows or columns wey get plenty or even all null values? You fit set di `how` and `thresh` parameters for `dropna`.

Normally, `how='any'`. Use `help(example2.dropna)` to check the options wey dey available. If you set `how='all'` e go remove only rows or columns wey all their values dey missing. Make we add one column wey all im values dey missing to our example:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Di `thresh` parameter dey give you more control: you go set di number of *non-null* values wey row or column need get to remain:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Here, di first and last row don drop, because dem get only two non-null values.

- **Filling null values**: Sometimes e go make sense to fill null values wit valid ones instead of dropping dem. You fit use `isnull` to do dis directly, but e fit dey stressful if di values wey you wan fill plenty. Because dis na common task for data science, pandas get `fillna`, wey dey return copy of di `Series` or `DataFrame` wit di missing values replaced wit wetin you choose. Make we create another example `Series` to see how dis dey work.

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

You fit fill all di null entries wit one value, like `0`:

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

You fit **forward-fill** null values, wey mean use di last valid value to fill di null:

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

You fit also **back-fill** to use di next valid value backward to fill di null:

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

For one `DataFrame`, you fit specify one `axis` wey you fit use take fill missing values. To use `example2` again:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Notice say if previous value no dey for forward-filling, di null value go remain.

Dis na mechanical demonstration, e no mean say make you copy am go across columns wey no relate. To fill temperature wey dey miss with value from neighboring population column no go make sense. Use forward-fill only when the order and meaning of the observations make am reasonable.

> **Takeaway:** E get plenty ways wey you fit take handle missing values for your datasets. Di particular way wey you go use (whether na to remove am, replace am, or even how you go replace am) go depend on di kind data wey you dey work with. Di more you dey work with datasets, di more you go sabi how to handle missing values.

## How to remove duplicate data

> **Learning goal:** By di end of dis subsection, you suppose sabi how to find and remove duplicate values from DataFrames.

Apart from missing data, you go also see duplicated data for real-world datasets. E good say `pandas` get easy way to detect and remove duplicate entries.

- **How to find duplicates: `duplicated`**: You fit use di `duplicated` method for pandas to find duplicate values. E go return Boolean mask wey go show whether one entry for `DataFrame` na duplicate of di one wey dey before am. Make we create another example `DataFrame` to see how e dey work.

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

- **How to remove duplicates: `drop_duplicates`:** E go just return copy of di data wey all di `duplicated` values na `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Both `duplicated` and `drop_duplicates` dey default to check all di columns but you fit tell am make e check only some columns for your `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Wetin to remember:** Check duplicate records well before you remove dem. Transactions or measurements wey repeat, or names wey people share, fit dey correct. Define the record key and check how e go affect totals; write down any rows wey you remove.


## 🚀 Challenge

All di things wey we talk about dey inside [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Plus, exercises dey after each section, try dem out!

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Review & Self Study

E get plenty ways wey you fit take prepare your data for analysis and modeling, and cleaning di data na important step wey you go need to do by yourself. Try dis challenges from Kaggle to learn techniques wey dis lesson no cover.

- [Data Cleaning Challenge: Parsing Dates](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Data Cleaning Challenge: Scale and Normalize Data](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Assignment

[Evaluating Data from a Form](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->