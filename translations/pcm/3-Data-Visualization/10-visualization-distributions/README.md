# Visualizing Distributions

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pcm/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualizing Distributions - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

For the lesson wey pass, you check suspicious wingspan values and compare bird groups by length. For here, you go explore how measurements spread across the species wey dem list. Make you investigate any value wey look suspicious; an outlier no mean say na mistake automatically.

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Explore di birds dataset

Another way wey you fit take dig into data na to look how e dey spread, or how di data dey arrange along one axis. Maybe, for example, you wan sabi di general distribution for dis dataset, of di maximum wingspan or maximum body mass for di birds wey dey Minnesota.

Make we find some facts about di distributions of data wey dey dis dataset. For di _notebook.ipynb_ file wey dey di root of dis lesson folder, import Pandas, Matplotlib, and your data:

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


Normally, you fit quick look how di data dey spread by using scatter plot like we do for di last lesson:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![max length per order](../../../../translated_images/pcm/scatter-wb.9d98b0ed7f0388af.webp)

Each point dey represent the maximum length of one species, measured in centimeters, grouped by biological order. To see how many species dey fall inside each measurement range, use histogram.

## Working with histograms

Wan **histogram** dey divide numeric values into intervals wey dem dey call **bins**, den dey count wetin dem observe for each interval. E no be like bar chart wey get named categories; im horizontal axis follow numeric scale. For here, `kind='hist'` dey draw histogram of maximum body mass; each row dey count one species, no be one individual bird.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribution over the entire dataset](../../../../translated_images/pcm/dist1-wb.0d0cac82e2974fbb.webp)

Most of the species wey dem list get maximum body mass wey dey below 2,000 g. Try 30 bins instead of 10 make you see finer details. Choice of bins dey change wetin display show, e no dey change the observations wey dey underneath:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribution over the entire dataset with larger bins param](../../../../translated_images/pcm/dist2-wb.2c0a7a3499b2fbf5.webp)

Di full distribution na **skew to the right**: plenty observations dey near the low end, with one long tail wey dey reach toward bigger masses. To study smaller species, choose one subset—but describe the filter well, because the new chart no longer represent all species.

Choose species wey dia maximum body mass pass 1 g but no reach 60 g, and use 40 bins:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![filtered histogram](../../../../translated_images/pcm/dist3-wb.64b88db7f9780200.webp)

✅ To go back to the full distribution, plot `birds['MaxBodyMass']` instead of `filteredBirds['MaxBodyMass']`. To select a column and filter rows na different operations.

Di histogram get some nice color and labeling enhancements wey you fit try too:

A **2D histogram** dey divide two numeric axes into rectangular bins. The color of each rectangle dey show how many observations fall inside that pair of ranges. Compare maximum body mass in grams with maximum length in centimeters:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Color bar dey show count of species, no be how strong correlation be. Check where observations gather, then see whether the relationship wey you notice still dey when you choose different bins.

![2D plot](../../../../translated_images/pcm/2D-wb.ae22fdd33936507a.webp)

Histograms dey work well by default for numeric data. Wetin you go do if you wan see distributions based on text data? 

## Explore di dataset for distributions using text data 

Dis dataset get better information about di bird category and dia genus, species, and family as well as dia conservation status. Make we dig into dis conservation information. Wetin be di distribution of di birds based on dia conservation status?

> ✅ For di dataset, dem dey use some acronyms to describe conservation status. Dis acronyms dey come from di [IUCN Red List Categories](https://www.iucnredlist.org/), one organization wey dey catalog species' status.
> 
> - CR: Critically Endangered
> - EN: Endangered
> - EX: Extinct
> - LC: Least Concern
> - NT: Near Threatened
> - VU: Vulnerable

Group di numeric minimum wingspans according to conservation status. Use di same bin edges for every group so say di counts go fit compare. Na here we **stack** di counts: di total height dey count all di species wey dey inside dat bin. An **overlay**, for contrast, dey draw transparent bars one on top di oda without adding dia heights. Di y-axis na count, no be wingspan or mass.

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

![wingspan and conservation collation](../../../../translated_images/pcm/histogram-conservation-wb.3c40450eb072c14d.webp)

Di filtered sample get 179 LC, 10 NT, 3 VU and 1 EN species; EX and CR no get any observation. So raw counts mostly reflect di LC group, e no mean say wingspan dey predict conservation status. Compare proportions or use other filters before you make any claim. Di historical illustration wey dey above come before di shared-bin, stacked version; your current chart suppose get di labels and counts wey dem specify for di code.

## Density plots

Wan **kernel density estimate (KDE)** dey show one smooth estimate of how numeric values dey spread. Its vertical axis na probability density, no be count: area under one normalized curve na 1. Dis one no get anything to do with bird population density, wey go need counts of individual birds per unit area.

To work with density plots, make you sabi one new plotting library, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Load Seaborn, try one basic density plot:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Density plot](../../../../translated_images/pcm/density1.8801043bd4af2567.webp)

Di curve dey summarize di same minimum-wingspan values wey histogram get, but e height no fit compare directly wit count bar. As di [Seaborn documentation](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) talk am say, smoothing fit hide structure or extend pass valid boundaries. Strange observations na reason to investigate di data, no be to remove dem automatically.

Now estimate how maximum body mass dey distribute. This one dey estimate density from the original observations; e no dey smooth the heights of histogram wey don already dey:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![smooth bodymass line](../../../../translated_images/pcm/density2.8e7647257060ff54.webp)

Di **bandwidth** dey control smoothing. Smaller `bw_adjust` dey show more variation for nearby areas; bigger value dey smooth pass. No setting dey automatically more accurate:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![less smooth bodymass line](../../../../translated_images/pcm/density3.84ae27da82f31e6b.webp)

✅ Read about di parameters wey dey available for dis type of plot and experiment!

Make we compare how body mass dey spread by biological order. With `common_norm=False`, each group curve get area wey equal 1, so you dey compare shapes, no be group sizes. Keep one count table beside the plot to show how much data support each curve:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![bodymass per order](../../../../translated_images/pcm/density4.e9d6c033f15c500f.webp)

You fit compare two variables too. A kernel density estimate (KDE) need enough observations wey get variation. Keep all species as points, but estimate density only for groups wey get at least five observations and covariance wey no be singular (variation for both directions). Dis teaching safeguard no be guarantee say statistical reliability dey.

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

![multiple densities, superimposed](../../../../translated_images/pcm/multi.56548caa9eae8d0f.webp)

Di three Vulnerable observations and di one Endangered observation still dey visible as points, no be unreliable density contours. Make research check whether bigger sample go support di grouping wey dey show before you interpret am.

## 🚀 Challenge

Finda eksampul bilong histogram we dem dey yus for anoda field. Wetin dem measure wey dem plot, wetin each bin dey count, and how bin width dey affect the story? Chart wey complex pass no mean say e go useful pass.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Review & Self Study

For dis lesson, you don use Matplotlib and you don start to work with Seaborn to show more advanced charts. Do some research on `kdeplot` for Seaborn, one "continuous probability density curve for one or more dimensions". Read di [documentation](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) to understand how e dey work.

## Assignment

[Apply your skills](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->