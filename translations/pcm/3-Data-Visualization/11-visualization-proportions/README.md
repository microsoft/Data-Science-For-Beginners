# Visualizing Proportions

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pcm/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualizing Proportions - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

For dis lesson, you go use picture show **proportion dem**: how many dey each category divided by di total number of observations. Di Agaricus/Lepiota mushroom dataset get 8,124 hypothetical samples wit 23 columns. Di number of rows no be count of different species or estimate of how plenty dem dey for nature.

Dis samples na for learning data analysis, no be for deciding whether real mushroom dey safe to chop. You go compare three ways to show parts of one whole:

- Pie charts 🥧
- Donut charts 🍩
- Waffle charts 🧇

> 💡 Use di Matplotlib and PyWaffle examples for this lesson to explore di mushroom dataset. Microsoft's [Charticulator repository](https://github.com/microsoft/charticulator) don archive am; im old tutorials no be required learning path, and dem no dey maintain am.

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Know your mushrooms 🍄

Mushrooms dey very interesting. Make we import one dataset to study dem:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

One table go show with some correct data for analysis:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

Di columns dey describe categories wit text. To plot proportions, count di rows for each category; you no need assign anyhow numbers to category names. For di course pandas 2.3 teaching profile, these text columns dey use di `object` dtype (data type):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

The output na:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Newer pandas versions fit infer one dedicated string dtype instead, so the list wey dey above fit different. The optional conversion wey follow dey change the text columns dem detect to pandas' `category` dtype; the counting steps work with either text or categorical columns.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` na new summary wey dem group by whether dem fit chop am/or whether e get poison; the original rows wey dey inside `mushrooms` still dey available. `count()` dey count entries wey no dey missing for each column. For here, the counts match because the columns wey dem use for these charts no get any missing entries.


| Klas | Number of samples | Percent of 8,124 samples |
| --- | ---: | ---: |
| Fit chop | 4,208 | 51.8% |
| Get poison | 3,916 | 48.2% |

Dis small table dey summarize di counts wey dem use for wetin follow. Di `population` column get category labels like “Scattered”; `edibleclass['population']` dey hold di **number of entries wey no get value**, wey no be population of mushroom wey dem measure.

If you follow the order wey dey for dis table to create your class category labels, you fit build one pie chart:

## Pie!

One **pie chart** dey divide circle into slices wey size follow the counts. Use categories wey no overlap and wey together make up the whole wey you state. Keep table of counts beside the chart so readers no go need to estimate values from the slice angles.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Voila, one pie chart wey dey show the proportions of dis data based on dis two classes of mushrooms. E dey very important to arrange the labels well, especially for here, so make sure say you check the order wey you take build the label array!

![pie chart](../../../../translated_images/pcm/pie1-wb.e201f2fcc3354131.webp)

## Donuts!

One pie chart wey dey look more interesting na donut chart, wey be pie chart wey get hole for middle. Make we check our data with dis method.

Look the different habitats wey mushrooms dey grow:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

For here, you dey group your data by habitat. Dem get 7 listed, so use dem as labels for your donut chart:

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![donut chart](../../../../translated_images/pcm/donut-wb.be3c12a22712302b.webp)

Dis code dey add one white circle for center of the pie. Change `0.40` am so you fit adjust the hole radius, no be the proportions underneath. For seven categories, horizontal bar chart wey get labels dey often easier to compare pass slices.

Donut charts fit change in different ways to make the labels dey clear. The labels fit dey highlighted to make dem easy to read. Learn more for the [docs](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Now wey you sabi how to group your data and show am as pie or donut, you fit try other types of charts. Try waffle chart, wey be another way to show quantity.

## Waffles!

A 'waffle' chart dey show proportions as grid of squares. Use [PyWaffle](https://pywaffle.readthedocs.io/) from di [shared course environment](../../INSTALLATION.md); set am up before you open di notebook instead of installing packages inside analysis cells.

Select one part of your data to group:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Create one waffle chart by creating labels and then grouping your data:

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

Each of di 1,000 tiles dey represent approximately 0.1% of di observations. To round down di exact quotas and give di remaining tiles to di biggest fractional remainders dey make di total remain exactly 1,000; each category differ from im exact share by less than one tile. Labels and colors dey follow di same category index, so dem no fit quietly drift apart. These hypothetical samples na for analysis, no be advice on whether mushroom safe to chop.

![waffle chart](../../../../translated_images/pcm/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle dey support icons from di Font Awesome resources wey dem bundle am with; di icons wey dey available depend on di version wey you install. If you try icons, make dem all get di same size, and show counts or percentages for text instead of relying on color alone.

You don practise three ways to show parts of one whole. Before you choose one, check say the categories no overlap and say their counts add up to the total wey dem state. Keep the exact counts handy, and use bar chart when precise comparisons matter pass showing parts of one whole.

## 🚀 Challenge

Use Matplotlib make you compare the same counts for each category with pie chart and bar chart. Make the category labels and colors stay the same, and explain which chart make small differences easier to compare.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Review & Self Study

Sometimes e no dey clear when to use pie, donut, or waffle chart. Check dis articles to read more about dis matter:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Do some research to find more information about dis decision wey dey sticky.

## Assignment

[Try am for Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->