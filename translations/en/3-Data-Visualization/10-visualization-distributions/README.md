# Visualizing Distributions

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/en/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualizing Distributions - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

In the previous lesson, you investigated suspicious wingspan values and compared bird categories by length. Here you will explore how measurements are distributed across the listed species. A suspicious value deserves investigation; an outlier is not automatically an error.

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Explore the birds dataset

Another way to dig into data is by looking at its distribution, or how the data is organized along an axis. Perhaps, for example, you'd like to learn about the general distribution, for this dataset, of the maximum wingspan or maximum body mass for the birds of Minnesota. 

Let's discover some facts about the distributions of data in this dataset. In the _notebook.ipynb_ file at the root of this lesson folder, import Pandas, Matplotlib, and your data:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


In general, you can quickly look at the way data is distributed by using a scatter plot as we did in the previous lesson:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![max length per order](../../../../translated_images/en/scatter-wb.9d98b0ed7f0388af.webp)

Each point represents one species' maximum length in centimeters, grouped by biological order. To see how many species fall into each range of a measurement, use a histogram.

## Working with histograms

A **histogram** divides numeric values into intervals called **bins**, then counts observations in each interval. Unlike a bar chart of named categories, its horizontal axis follows a numeric scale. Here, `kind='hist'` draws a histogram of maximum body mass; each row counts one species, not one individual bird.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribution over the entire dataset](../../../../translated_images/en/dist1-wb.0d0cac82e2974fbb.webp)

Most listed species have a maximum body mass below 2,000 g. Try 30 bins instead of 10 to see finer detail. Bin choices change the display, not the underlying observations:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribution over the entire dataset with larger bins param](../../../../translated_images/en/dist2-wb.2c0a7a3499b2fbf5.webp)

The full distribution is **right-skewed**: most observations are near the low end, with a long tail toward larger masses. To study smaller species, select a subset—but describe the filter clearly, because the new chart no longer represents all species.

Select species whose maximum body mass is greater than 1 g and less than 60 g, and use 40 bins:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![filtered histogram](../../../../translated_images/en/dist3-wb.64b88db7f9780200.webp)

✅ To return to the full distribution, plot `birds['MaxBodyMass']` instead of `filteredBirds['MaxBodyMass']`. Selecting a column and filtering rows are different operations.

The histogram offers some nice color and labeling enhancements to try as well:

A **2D histogram** divides two numeric axes into rectangular bins. Each rectangle's color shows how many observations fall into that pair of ranges. Compare maximum body mass in grams with maximum length in centimeters:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

The color bar reports species counts, not the strength of a correlation. Inspect where observations cluster, then check whether an apparent relationship persists under different bin choices.

![2D plot](../../../../translated_images/en/2D-wb.ae22fdd33936507a.webp)

Histograms work well by default for numeric data. What if you need to see distributions according to text data? 

## Explore the dataset for distributions using text data 

This dataset also includes good information about the bird category and its genus, species, and family as well as its conservation status. Let's dig into this conservation information. What is the distribution of the birds according to their conservation status?

> ✅ In the dataset, several acronyms are used to describe conservation status. These acronyms come from the [IUCN Red List Categories](https://www.iucnredlist.org/), an organization that catalogs species' status.
> 
> - CR: Critically Endangered
> - EN: Endangered
> - EX: Extinct
> - LC: Least Concern
> - NT: Near Threatened
> - VU: Vulnerable

Group the numeric minimum wingspans by conservation status. Use the same bin edges for every group so that counts are comparable. Here we **stack** the counts: the total height counts all species in that bin. An **overlay**, in contrast, draws transparent bars on top of each other without adding their heights. The y axis is a count, not a wingspan or mass.

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![wingspan and conservation collation](../../../../translated_images/en/histogram-conservation-wb.3c40450eb072c14d.webp)

The filtered sample has 179 LC, 10 NT, 3 VU and 1 EN species; EX and CR have zero observations. Raw counts therefore mostly reflect the LC group, not evidence that wingspan predicts conservation status. Compare proportions or other filters before making a claim. The historical illustration above predates the shared-bin, stacked version; your current chart should have the labels and counts specified in the code.

## Density plots

A **kernel density estimate (KDE)** draws a smooth estimate of a numeric distribution. Its vertical axis is probability density, not a count: the area under a normalized curve is 1. This is unrelated to bird population density, which would require counts of individual birds per unit area.

To work with density plots, familiarize yourself with a new plotting library, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Loading Seaborn, try a basic density plot:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Density plot](../../../../translated_images/en/density1.8801043bd4af2567.webp)

The curve summarizes the same minimum-wingspan values as the histogram, but its height is not directly comparable to a count bar. As the [Seaborn documentation](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) explains, smoothing can hide structure or extend beyond valid bounds. Unusual observations are a reason to investigate the data, not automatically to remove them.

Now estimate the distribution of maximum body mass. This estimates density from the original observations; it does not smooth the heights of an existing histogram:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![smooth bodymass line](../../../../translated_images/en/density2.8e7647257060ff54.webp)

The **bandwidth** controls smoothing. A smaller `bw_adjust` reveals more local variation; a larger value smooths more. Neither setting is automatically more accurate:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![less smooth bodymass line](../../../../translated_images/en/density3.84ae27da82f31e6b.webp)

✅ Read about the parameters available for this type of plot and experiment!

Compare body-mass distributions by biological order. With `common_norm=False`, each group's curve has area 1, so you compare shapes rather than group sizes. Keep a count table beside the plot to show how much data supports each curve:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![bodymass per order](../../../../translated_images/en/density4.e9d6c033f15c500f.webp)

You can also compare two variables. A kernel density estimate (KDE) needs enough varying observations. Retain all species as points but estimate density only for groups with at least five observations and nonsingular covariance (variation in both directions). This teaching guard is not a guarantee of statistical reliability.

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![multiple densities, superimposed](../../../../translated_images/en/multi.56548caa9eae8d0f.webp)

The three Vulnerable observations and single Endangered observation remain visible as points, not unreliable density contours. Research whether a larger sample would support the apparent grouping before interpreting it.

## 🚀 Challenge

Find examples of histograms used in another field. What measurement is plotted, what does each bin count, and how does the bin width affect the story? A more complex chart is not automatically more useful.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Review & Self Study

In this lesson, you used Matplotlib and started working with Seaborn to show more sophisticated charts. Do some research on `kdeplot` in Seaborn, a "continuous probability density curve in one or more dimensions". Read through [the documentation](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) to understand how it works.

## Assignment

[Apply your skills](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->