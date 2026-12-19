# Visualizing Relationships: All About Honey 🍯

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/en/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualizing Relationships - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

Continuing our nature-focused examples, explore relationships between honey production, colony counts, yield, and price using a dataset derived from the [United States Department of Agriculture](https://www.nass.usda.gov/About_NASS/index.php). The rows describe states and years, not varieties of honey.

This historical dataset has 626 observations across 44 U.S. states from 1998–2012, with one row per reporting state/year. Coverage varies by year. Prices are nominal USD per pound (not inflation-adjusted); production is measured in pounds and yield in pounds per colony. These observations can show associations, but cannot establish what caused changes in bee health or describe today's conditions.

You can ask how production and price vary within a state, or compare yield per colony between states. The period overlaps reports of [colony collapse disorder](https://npic.orst.edu/envir/ccd.html), but this dataset contains no direct measures of that disorder, disease, or individual bee health.

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/22)

In this lesson, you can use Seaborn, which you have used before, as a good library to visualize relationships between variables. Particularly interesting is the use of Seaborn's `relplot` function that allows scatter plots and line plots to quickly visualize '[statistical relationships](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)', which allow the data scientist to better understand how variables relate to each other.

## Scatterplots

Use a scatterplot to show how the price of honey has evolved, year over year, per state. Seaborn, using `relplot`, conveniently groups the state data and displays data points for both categorical and numeric data. 

Let's start by importing the data and Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

You notice that the honey data has several interesting columns, including year and price per pound. Let's explore this data, grouped by U.S. state:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Create a basic scatterplot to show the relationship between the price per pound of honey and its U.S. state of origin. Make the `y` axis tall enough to display all the states:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![scatterplot 1](../../../../translated_images/en/scatter1.5e1aa5fd6706c5d1.webp)

Now, show the same data with a honey color scheme to show how the price evolves over the years. You can do this by adding a 'hue' parameter to show the change, year over year:

> ✅ For ordered values such as year, choose a sequential palette with a clear light-to-dark progression. See [Seaborn's color-palette guide](https://seaborn.pydata.org/tutorial/color_palettes.html). Keep a legend and a tabular alternative; color alone is not accessible to every reader.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![scatterplot 2](../../../../translated_images/en/scatter2.c0041a58621ca702.webp)

Check a state's actual values rather than relying only on the colors. Arizona's nominal price is higher at the end of the period than at the start, but it does not increase every year:

| state | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Another way to encode year is dot size rather than color. Larger dots represent later years, not higher prices; horizontal position still shows price. A size legend helps readers distinguish the two encodings:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

You can see the size of the dots gradually increasing.

![scatterplot 3](../../../../translated_images/en/scatter3.3c160a3d1dcb36b3.webp)

Could changes in production help explain price patterns? This is a question to investigate, not a conclusion. These records alone cannot separate supply, demand, inflation, reporting changes, or environmental effects. Start by comparing yearly summaries.

## Line charts

Question: Is there a clear rise in price of honey per pound year over year? You can most easily discover that by creating a single line chart:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

The mean state price generally rises over the full period, but not every year. For example, it rises from about $1.37/lb in 2002 to $1.49/lb in 2003, then falls to $1.28/lb in 2004. The number of reporting states also changes from 44 to 41 in 2004.

![line chart 1](../../../../translated_images/en/line1.f36eb465229a3b1f.webp)

✅ We aggregate explicitly before plotting: `mean_price` is the unweighted mean of reporting-state prices, not a production-weighted national price. `totalprod` and `numcol` are totals over reporting states. `yieldpercol` is total production divided by total colonies (a colony-weighted yield). `estimator=None, errorbar=None` prevents a second aggregation or bootstrap confidence band. An interval around a mean of states would not express uncertainty about a national total. See [Seaborn's relational tutorial](https://seaborn.pydata.org/tutorial/relational.html).

Did reporting-state honey production increase or decrease from 2002 to 2003? Compare the yearly totals:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![line chart 2](../../../../translated_images/en/line2.a5b3493dc01058af.webp)

Production increases from 171,265,000 lb in 2002 to 181,372,000 lb in 2003, with 44 reporting states in both years. Both production and mean state price rose over that interval; a simple “less production means a higher price” explanation does not describe this comparison.

This comparison does not identify the cause of the price change. Next, inspect the state-level observations to see which patterns are hidden by the yearly totals.

## Facet grids

A **facet grid** repeats the same chart in separate panels for groups of observations. Here, each panel shows one year with the same axis variables and scales, making comparisons easier. Fifteen yearly panels are already a lot: avoid splitting by both state and year unless readers can still follow the result.

Create a facet grid by continuing to use `relplot` as recommended by [Seaborn's documentation](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Each point is a state/year observation. Do not join different states with a line: they have no natural sequence along this axis. Compare yield and colony count in each year, with three facets per row:

![facet grid](../../../../translated_images/en/facet.6a34851dcd540050.webp)

Look for states with unusually high colony counts or yields, and verify any point of interest against the table. Similar-looking panels do not prove that conditions were unchanged.

## Dual-line Plots

A **dual-axis line chart** shares one horizontal axis but gives each series a separate vertical scale. Matplotlib's [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) lets you compare total colony counts with yield per colony, which have different units. Read each line against its own labeled axis:

```python
fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(data=annual, x='year', y='numcol', ax=ax, estimator=None, errorbar=None,
             label='Reporting-state colonies', legend=False)
ax.set(xlabel='Year', ylabel='Total colonies', title='Honey production, 1998–2012')

ax2 = ax.twinx()
sns.lineplot(data=annual, x='year', y='yieldpercol', ax=ax2, color='r',
             estimator=None, errorbar=None, label='Colony-weighted yield', legend=False)
ax2.set_ylabel('Yield per colony (lb)')
ax.figure.legend();
```

![superimposed plots](../../../../translated_images/en/dual-line.a4c28ce659603fab.webp)

Dual axes have independently chosen scales: crossings do not imply equal values or causation. Try separate vertically aligned charts as a less ambiguous alternative. Historical images above illustrate earlier versions; the executable examples now show explicit reporting-state totals, weighted yield, and scatter facets. Interpret only the 1998–2012 period and check `annual['states']` for coverage changes.

Go, bees, go!

🐝❤️

## 🚀 Challenge

In this lesson, you learned a bit more about other uses of scatterplots and line grids, including facet grids. Challenge yourself to create a facet grid using a different dataset, maybe one you used prior to these lessons. Note how long they take to create and how you need to be careful about how many grids you need to draw using these techniques.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Review & Self Study

Line plots can be simple or quite complex. Do a bit of reading in the [Seaborn documentation](https://seaborn.pydata.org/generated/seaborn.lineplot.html) on the various ways you can build them. Try to enhance the line charts you built in this lesson with other methods listed in the docs.

## Assignment

[Dive into the beehive](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->