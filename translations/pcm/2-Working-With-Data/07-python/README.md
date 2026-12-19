# Wok Wit Data: Python an di Pandas Library

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pcm/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Wok Wit Python - _Sketchnote by [@nitya](https://twitter.com/nitya)_                 |

[![Intro Video](../../../../translated_images/pcm/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Even though databases dey very beta for store data an query dem wit query languages, di most flexible way to process data na to write your own program to manipulate data. For plenty cases, to do query for database go be beta way. But for some cases wey need complex data processing, e no go easy to do am wit SQL.
You fit program data processing for any programming language, but some languages dey more high-level when e come to data work. Data scientists dey mostly dey use one of dis languages:

* **[Python](https://www.python.org/)**, na programming language wey fit do plenty different kind work, and people dey often see am as one of the best options for beginners because e simple. Python get plenty extra libraries wey fit help you solve many practical problems, like extracting your data from ZIP archive or converting picture to grayscale. Apart from data science, people dey also often use Python for web development. 
* **[R](https://www.r-project.org/)** na programming language and environment wey dem design for statistical computing and graphics. E get plenty tools for analysis for im CRAN package repository.
* **[Julia](https://julialang.org/)** na general-purpose language wey dem design for high-performance numerical computing. How well e perform depend on the implementation and workload, no be just the language.

For dis lesson, we go focus on how to use Python for simple data processing. We go assume say you get small basic knowledge about the language. If you want explore Python more, you fit check one of these resources:

* [Learn Python in a Fun Way with Turtle Graphics and Fractals](https://github.com/shwars/pycourse) - Quick intro course inside GitHub for Python Programming
* [Take your First Steps with Python](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Learning Path for [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Data fit get many form. For dis lesson, we go look three forms of data - **tabular data**, **text** an **images**.

We go focus on some examples of data processing, no be to give you full overview of all libraries. Dis one go help you understand main idea of wetin fit happen, and e go also help you sabi where to find solution to your problems when you need am.

> **Most useful advice**. When you need perform certain operation for data wey you no sabi how to do, try search am for internet. [Stackoverflow](https://stackoverflow.com/) dey normally get plenty useful Python code samples for many common tasks.



## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Wetin you suppose learn and wetin you need sabi before

You go align Series by index, filter and group DataFrames, handle counts wey get time index, and extract simple term co-occurrences. Basic Python and the root requirements na wetin you need first. Run notebooks from dis lesson directory; use the local historical/synthetic inputs before you try optional external data.

## Tabular Data an Dataframes

You don already meet tabular data when we dey talk about relational databases. When you get plenty data wey dey inside many different linked tables, e make sense to use SQL to work am. But many times we get table of data wey we need understand or get insight about am, like how di data scatter, di relation between di values, and more. For data science, na plenty times we need transform di original data before we fit create visualizations. All these steps easy to do using Python.

For Python, there two libraries wey fit help you handle tabular data:

* **[Pandas](https://pandas.pydata.org/)** dey allow you manipulate **Dataframes**, wey be like relational tables. Columns fit get names, and you fit do different operations on rows, columns or dataframe generally.
* **[Numpy](https://numpy.org/)** na library wey dey work with **tensors**, that is, multi-dimensional **arrays**. Array get one type of data, e simple pass dataframe, but e fit do plenty mathematical operations and e no get too much overhead.

You also get some other libraries you suppose sabi:

* **[Matplotlib](https://matplotlib.org/)** na library for data visualization and graph plotting
* **[SciPy](https://www.scipy.org/)** na library wey get extra scientific functions. We don already see am when we dey talk about probability an statistics

Dis na piece of code wey you go normally use to import dis libraries for start of your Python program:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas dey focus on some basic ideas.

### Series 

**Series** na sequence of values, like list or numpy array. Di main difference na say series still get **index**, and when you dey do operation on series (like add dem), e dey use di index. Index fit be simple like integer row number (di default index when you create series from list or array), or e fit be complex structure like date interval.

> **Note**: Some introductory Pandas code dey inside di notebook [`notebook.ipynb`](notebook.ipynb) wey dey with this. We go just show some examples small here, but you fit check di full notebook.

Example be say: we wan analyze sales for our ice-cream spot. Make we generate series of sales numbers (number of items wey we sell each day) for some time:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Time Series Plot](../../../../translated_images/pcm/timeseries-1.80de678ab1cf727e.webp)

Now suppose we dey organize party for friends each week, and we carry extra 10 packs ice-cream for di party. We fit create another series, indexed by week, to show dat:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

When we add two series join, we go get total number:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Time Series Plot](../../../../translated_images/pcm/timeseries-2.aae51d575c55181c.webp)

> **Note** say `items_sold + additional_items` go produce `NaN` (*Not a Number*) for dates wey no dey inside `additional_items`. pandas dey align the two Series based on their date labels. For here `fill_value=0` dey appropriate because no weekly entry mean say zero extra packs, no be an unknown number of sales.

With time series, we fit also **resample** di series for different time intervals. For example, suppose we wan calculate mean sales each month. We fit use dis code:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Monthly Time Series Averages](../../../../translated_images/pcm/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

DataFrame na collection of series wey get di same index. You fit join plenty series to form one DataFrame:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Dis one go create horizontal table like dis:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

We fit also use Series as columns, an set column names by using dictionary:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Dis one go give us table like dis:

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | I      |
| 1   | 2   | like   |
| 2   | 3   | to     |
| 3   | 4   | use    |
| 4   | 5   | Python |
| 5   | 6   | and    |
| 6   | 7   | Pandas |
| 7   | 8   | very   |
| 8   | 9   | much   |

**Note** we fit also get dis table layout if we transpose di previous table, like by typing 

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Wen you see `.T` na di transpose operation for DataFrame, dat mean e dey take rows change am to columns and columns to rows, and di `rename` operation fit rename columns to match di previous example.

Here na some important operations we fit do on DataFrames:

**Column selection**. You fit choose individual columns by typing `df['A']` - dis operation return Series. You fit choose some columns make dem go another DataFrame by typing `df[['B','A']]` - dis one return another DataFrame.

**Filtering** only rows wey meet certain criteria. For example, to keep only rows wey get column `A` greater than 5, you fit write `df[df['A']>5]`.

> **Note**: Filtering dey work like this. The expression `df['A']<5` go return boolean series, weh go show true or false for each element in original series `df['A']`. When boolean series use as index, e go select rows wey true only for the DataFrame. So you no fit use arbitrary Python boolean expression like `df[df['A']>5 and df['A']<7]` because e go wrong. Instead, use special `&` operator for boolean series, like `df[(df['A']>5) & (df['A']<7)]` (*make sure you put brackets correct*).

**Create new columns wey you fit calculate**. You fit easily create new columns for your DataFrame by writing expression like dis:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Dis example dey calculate how A differ from its mean. Wetin actually dey happen be say we dey calculate series, then assign am to the left-hand side, to create new column. So no fit use operations wey no fit with series, like dis code below wey no correct:

```python
# Wrong code -> df['ADescr'] = "Low" if df['A'] < 5 else "Hi"
df['LenB'] = len(df['B']) # <- Result no correct
``` 

Dis example, even though e correct for syntax, e no dey correct for result: e assign di length of entire series `B` to all values for di column, no be length of individual elements like we want.

If you need to compute complex expressions like dis, you fit use `apply` function. Di last example fit write am dis way:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# or
df['LenB'] = df['B'].apply(len)
```

After di operations, di DataFrame go be like dis:

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | I      | -4.0 | 1    |
| 1   | 2   | like   | -3.0 | 4    |
| 2   | 3   | to     | -2.0 | 2    |
| 3   | 4   | use    | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | and    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | very   | 3.0  | 4    |
| 8   | 9   | much   | 4.0  | 4    |

**Select rows based on position** fit do using `iloc`. For example, to choose first 5 rows from DataFrame:

```python
df.iloc[:5]
```

**Grouping** dey often used like *pivot tables* for Excel. Suppose we wan calculate mean value of column `A` based on number of `LenB`. Then we go group our DataFrame by `LenB`, and call `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

If you wanna calculate mean and number of elements in each group, fit use complex `aggregate` function:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Dis one go give us this table:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### How to Get Data

We don see how to build Series and DataFrames from Python objects. Data fit also come from CSV file. If you dey run am from dis lesson directory, load the honey dataset wey dey inside with:

```python
df = pd.read_csv('../../data/honey.csv')
```

We go see more example of how to load data, including to fetch am from external web sites, for the "Challenge" section


### Printing and Plotting

Data Scientist dem dey often need to explore data, so e important to fit visualize am. When DataFrame big, many times we just want to sure say everything dey go well by to print the first few rows. You fit do dis by to run `df.head()`. If you dey run am from Jupyter Notebook, e go print the DataFrame for correct tabular form.

We don also see how to use `plot` function to visualize some columns. Even though `plot` good for plenty tasks and e fit support different graph types via `kind=` parameter, you fit always use raw `matplotlib` library to plot something more complex. We go talk about data visualization better for separate course lessons.

Dis overview don cover the main concepts wey dey important for Pandas, but the library get plenti tins, and e no get limit for wetin you fit do with am! Now make we use this knowledge do correct solution for specific problem.

## 🚀 Challenge 1: Analyzing COVID Spread

First, make we explore **historical COVID-19 cases wey dem report**, by using the bundled Johns Hopkins CSSE snapshot wey cover **22 January–15 June 2020**. Di [upstream repository](https://github.com/CSSEGISandData/COVID-19) stop daily updates on 10 March 2023. Na reported counts be dis, no be all infections or current surveillance. Di notebook dey show im date range and read di local population lookup, so di default analysis dey work offline.

Since we wan show how to handle data, we dey invite you to open [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) and read am from top to bottom. You fit also run the cells, and do some challenges wey we leave for you for end.

![COVID Spread](../../../../translated_images/pcm/covidspread.f3d131c4f1d260ab.webp)

> If you no sabi how to run code for Jupyter Notebook, check [this article](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Working with Unstructured Data

Even though data plenty times dey tabular form, sometimes we need deal with less structured data like text or pictures. For dis kain case, to apply data processing techniques we don see before, we need to somehow **extract** structured data. Here na some examples:

* To dey bring out keywords from text, and check how many times dem show up
* To use neural networks bring out information about objects for the picture
* To bring out image dimensions or object labels, while checking permissions and uncertainty

## 🚀 Challenge 2: Analyzing COVID Papers

Do text processing practice wit eight **made-up abstracts** wey dey inside notebook. This small fixture wey get repository license make the default exercise fit happen again without big download. E no be real biomedical corpus and e no fit support treatment recommendations.

Di optional path wey dey use real data dey use di historical [CORD-19 dataset](https://github.com/allenai/cord19). Dem release am for di last time on **2 June 2022**, wey get more than one million indexed papers, according to di people wey maintain am. Get `metadata.csv` from di official release instructions or Kaggle (you fit need to register), check di dataset license and each paper license, then set `CORD19_METADATA` to one local CSV path. Record di source URL, release date, byte size and SHA-256 digest. Dem list di final complete archive as **18.7 GB**; no download full texts just to get metadata. E no go download anything from outside automatically.

Both paths need `abstract` and `publish_time` columns. Abstracts wey no dey available turn to empty text; dem dey report dates wey dem no fit parse and leave dem out of analyses wey use dates, but no comot dem from all term counts. The notebook dey count mentions of complete words and dey produce one **11 × 7 matrix of co-occurrence wey no get negative values**. When dem mention a drug and condition together, e no prove say the drug dey treat the condition; negation, publication bias and changes for publication volume matter. Dem no comot January counts just to make plots smoother.

Open [`notebook-papers.ipynb`](notebook-papers.ipynb) and read am from top to bottom. You fit still run cells and do some challenges we leave for you at the end.

![Covid Medical Treatment](../../../../translated_images/pcm/covidtreat.b2ba59f57ca45fbc.webp)

## Processing Image Data

Recently, powerful AI models don show wey to understand images well well. Plenty tasks fit solve by pre-trained neural networks, or cloud services. Some examples na:

* **Klasifikeshọn imij** e dey put imij for category we don set before.
* **Dẹtẹkshọn ọbjek** e dey find ọbjek and guess their categories.
* **Dẹtẹkshọn fọ feys** e dey find faces; e different from knowing who person be and e no show their emotion, gender identity, or age.

Dis na optional concepts, dem no be requirement to provision cloud service. Di [AI for Beginners lessons for computer vision](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) dey provide extra conceptual path. Dis course still use classical data science and Azure Machine Learning for im later cloud exercises.

**Service note (dem review am for December 2026):** Face API im [documentation about attributes](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) talk say emotion and gender features don retire, and age-related features get limit. No follow old workshops wey promise say person fit make inference without restriction. Check di [overview wey dey current](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) plus [policy for limited access](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) before you think about using biometric service. Recognition features get eligibility and approval requirements. Get correct consent, reduce how long you keep data, and no try infer wetin dey happen inside people from how dem look.

## Conclusion

Whether your data structured or no structured, if you get Python you fit do all the data processing and understanding steps. E dey probably the most flexible way for data processing, and na why many data scientists dey use Python as their primary tool. To learn Python well no be small thing if you serious about your data science journey!

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Review & Self Study

**Books**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Online Resources**

* Ofishal [10 minutes reach Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) tutorial
* [Dokyumenteshon about Pandas visualization](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [ML for Beginners: how to prepare data for regression](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) E connect these tables and plots to classical prediction; na extra help, e no replace this lesson.

### Setup and wetin happen for reference

Use di root [guide for installation](../../INSTALLATION.md) and requirements, den run Python notebooks from di directory for dis lesson. No notebook dey install packages. Di basic grouping example dey select numeric `A` and `DivA` columns directly; group counts add up to nine. `ME` na di frequency for resampling at month-end. Di COVID and synthetic-papers paths no need network.

Di optional [R notebook](R/notebook.ipynb) dey use R kernel and di `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, plus `repr` packages. Run am from `R`; e dey use data wey dem generate and Python run no validate am. Install R dependencies outside di notebook, follow the instructions for your R environment.

Wit `Rscript` and dose six packages don already dey available, run di validation gate wey no need installation from di repository root:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Di runner dey use only Python standard library to extract every R code cell just as e be, then e dey call `Rscript --vanilla` wey belong to dis notebook own `R` directory as di working directory. E dey check dates for leap years, 52 Sunday additions, how e dey handle missing values, monthly averages, group averages/counts, and five one-page PDF plots. E dey explicitly print visible ggplot expressions, just as notebook display dey work. E no dey complete exercises, install packages, or edit di notebook.

Dem dey store artifacts inside one unique directory under `2-Working-With-Data/tests/artifacts`; use `--output-dir <directory>` to pick another artifact root. If R or packages no dey, e go report **BLOCKED** with nonzero status, no be pass. Execution get timeout of 180 seconds. The structural tests fit run without R using `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, but dem **no** prove say the R examples dey run.

**Learning Python**

* [Learn Python in a Fun Way with Turtle Graphics and Fractals](https://github.com/shwars/pycourse)
* [Take your First Steps with Python](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Learning Path for [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Assignment

[Do more detailed data study for the challenges wey dey top](assignment.md)

## Credits

Dis lesson dem write am wit ♥️ by [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->