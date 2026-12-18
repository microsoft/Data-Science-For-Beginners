# Visualizing Relationships: All About Honey 🍯

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pcm/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualizing Relationships - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

As we dey continue our examples wey focus on nature, make we explore how honey production, number of colonies, yield, and price relate to one another, using one dataset wey come from the [United States Department of Agriculture](https://www.nass.usda.gov/About_NASS/index.php). The rows dey describe states and years, no be different kinds of honey.

Dis historical dataset get 626 observations across 44 U.S. states from 1998–2012, with one row for each state wey report/year. Coverage dey change by year. Prices na nominal USD per pound (wey dem never adjust for inflation); dem measure production for pounds and yield for pounds per colony. These observations fit show relationships, but dem no fit prove wetin cause changes for bee health or describe how things be today.

You fit ask how production and price dey vary inside one state, or compare yield per colony between states. The period overlap reports of [colony collapse disorder](https://npic.orst.edu/envir/ccd.html), but this dataset no get direct measures of that disorder, disease, or individual bee health.

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/22)

For dis lesson, you fit use Seaborn, wey you don use before, as one good library to show di relationship wey dey between variables. Di `relplot` function for Seaborn dey very useful to create scatter plots and line plots wey go help you quickly show '[statistical relationships](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)', wey go help data scientist understand how di variables dey relate to each other.

## Scatterplots

Use scatterplot to show how di price of honey don change year by year for each state. Seaborn, wit `relplot`, dey group di state data well and e dey show data points for both categorical and numeric data. 

Make we start by importing di data and Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

You go notice say di honey data get plenty interesting columns, like year and price per pound. Make we check dis data, grouped by U.S. state:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Create one basic scatterplot to show di relationship wey dey between di price per pound of honey and di U.S. state wey e come from. Make di `y` axis tall enough to show all di states:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![scatterplot 1](../../../../translated_images/pcm/scatter1.5e1aa5fd6706c5d1.webp)

Now, show di same data wit honey color scheme to show how di price don change over di years. You fit do dis by adding 'hue' parameter to show di change year by year:

> ✅ For values wey get order, like year, choose sequential palette wey get clear change from light reach dark. See [Seaborn guide for color palette](https://seaborn.pydata.org/tutorial/color_palettes.html). Keep legend and table alternative; color by itself no dey accessible to every reader.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![scatterplot 2](../../../../translated_images/pcm/scatter2.c0041a58621ca702.webp)

Check the actual values for one state instead of relying only on the colours. Arizona nominal price dey higher at the end of the period pass for the beginning, but e no increase every year:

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


Another way to show year na to use size of dot instead of color. Bigger dots mean say na later years, no be say price high pass; position for horizontal side still show price. Legend for size go help readers tell the two ways of showing data apart:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

You go see say di size of di dots dey increase small small.

![scatterplot 3](../../../../translated_images/pcm/scatter3.3c160a3d1dcb36b3.webp)

Ṣé mgbanwe n’ime mmepụta nwere ike inye aka kọwaa ụdị mgbanwe ọnụ ahịa? Nke a bụ ajụjụ a ga-enyocha, ọ bụghị nkwubi okwu. Ihe ndekọ ndị a naanị ha enweghị ike ikewapụ mmetụta ọkọnọ, ọchịchọ, mmụba ọnụ ahịa, mgbanwe n’otú e si akọ akụkọ, ma ọ bụ mmetụta gburugburu ebe obibi. Bido site n’iji nchịkọta kwa afọ tụnyere ibe ha.

## Line charts

Question: Di price of honey per pound dey rise year by year? You fit check dis easily by creating one single line chart:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Average price for each state generally dey go up throughout the period, but e no go up every year. For example, e rise from about $1.37/lb for 2002 go to $1.49/lb for 2003, come fall reach $1.28/lb for 2004. Number of states wey report am too change from 44 to 41 for 2004.

![line chart 1](../../../../translated_images/pcm/line1.f36eb465229a3b1f.webp)

✅ We dey aggregate am clearly before we plot am: `mean_price` na average of prices from states wey dey report, without weighting; e no be national price wey production weight. `totalprod` and `numcol` na totals across states wey dey report. `yieldpercol` na total production divided by total colonies (yield wey weight each colony). `estimator=None, errorbar=None` e dey prevent another aggregation or bootstrap confidence band. An interval around the average for states no go show uncertainty about a national total. See [Seaborn tutorial about relational plots](https://seaborn.pydata.org/tutorial/relational.html).

Honey production for reporting-state go increase or decrease from 2002 reach 2003? Compare di total for each year:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![line chart 2](../../../../translated_images/pcm/line2.a5b3493dc01058af.webp)

Production increase from 171,265,000 lb for 2002 go 181,372,000 lb for 2003, as 44 states report am for both years. Both production and average price for each state go up for that period; simple explanation say “less production mean higher price” no describe this comparison.

Dis comparison no show the cause of di price change. Next, check the state-level observations to see the patterns wey yearly totals dey hide.

## Facet grids

A **facet grid** dey repeat di same chart for separate panels for groups of observations. For here, each panel dey show one year wit di same axis variables and scales, wey dey make comparison easier. Fifteen yearly panels don already plenty: no split am by both state and year unless readers fit still follow di result.

Create one facet grid by using `relplot` as Seaborn recommend for [their documentation](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Each point na state/observation for one year. No join different states with line: dem no get natural sequence for this axis. Compare yield and colony count for each year, with three facets for each row:

![facet grid](../../../../translated_images/pcm/facet.6a34851dcd540050.webp)

Look out for states wey get colony counts or yields wey unusually high, then confirm any point wey catch eye with the table. Panels wey look alike no mean say conditions no change.

## Dual-line Plots

Wan **line chart wey get two axes** dey share one horizontal axis, but e give each series im own vertical scale. Matplotlib's [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) e let you compare total colony counts wit yield per colony, wey get different units. Read each line against im own labeled axis:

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

![superimposed plots](../../../../translated_images/pcm/dual-line.a4c28ce659603fab.webp)

Dual axes get scales wey dem choose separately: where dem cross no mean say dem get equal values or say one cause the other. Try separate charts wey align vertically as alternative wey no get plenty room for confusion. The historical images above show earlier versions; the executable examples now show clear totals by reporting state, weighted yield, and scatter facets. Interpret only the 1998–2012 period and check `annual['states']` whether coverage change.

Go, bees, go!

🐝❤️

## 🚀 Challenge

For dis lesson, you don learn more about how to use scatterplots and line grids, including facet grids. Try create one facet grid wit another dataset, maybe one wey you don use before for dis lessons. Note how long e dey take to create and how you need to dey careful about di number of grids wey you dey draw wit dis techniques.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Review & Self Study

Line plots fit dey simple or dey complex. Read more for di [Seaborn documentation](https://seaborn.pydata.org/generated/seaborn.lineplot.html) about di different ways wey you fit build dem. Try improve di line charts wey you don build for dis lesson wit other methods wey dey for di docs.

## Assignment

[Dive into the beehive](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->