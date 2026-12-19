# Visualizing Proportions

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/en/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualizing Proportions - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

In this lesson, you will visualize **proportions**: category counts divided by the total number of observations. The Agaricus/Lepiota mushroom dataset contains 8,124 hypothetical samples with 23 columns. The number of rows is not a count of distinct species or an estimate of their abundance in nature.

These samples are for learning data analysis, not deciding whether a real mushroom is safe to eat. You will compare three ways of displaying parts of a whole:

- Pie charts 🥧
- Donut charts 🍩
- Waffle charts 🧇

> 💡 Use the Matplotlib and PyWaffle examples in this lesson to explore the mushroom dataset. Microsoft's [Charticulator repository](https://github.com/microsoft/charticulator) is archived; its historical tutorials are not a required or maintained learning path.

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Get to know your mushrooms 🍄

Mushrooms are very interesting. Let's import a dataset to study them:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

A table is printed out with some great data for analysis:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

The columns describe categories using text. To plot proportions, count the rows in each category; you do not need to assign arbitrary numbers to category names. In the course's pandas 2.3 teaching profile, these text columns use the `object` dtype (data type):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

The output is:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Newer pandas versions may infer a dedicated string dtype instead, so the list above can differ. The following optional conversion changes the detected text columns to pandas' `category` dtype; the counting steps work with either text or categorical columns.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` is a new summary grouped by edible/poisonous class; the original rows in `mushrooms` remain available. `count()` counts nonmissing entries in each column. Here those counts agree because the columns used for these charts have no missing entries.


| Class | Sample count | Share of 8,124 samples |
| --- | ---: | ---: |
| Edible | 4,208 | 51.8% |
| Poisonous | 3,916 | 48.2% |

This compact table summarizes the counts used below. The source `population` column contains category labels such as “Scattered”; `edibleclass['population']` contains the **count of nonmissing entries**, not a measured mushroom population.

If you follow the order presented in this table to create your class category labels, you can build a pie chart:

## Pie!

A **pie chart** divides a circle into slices proportional to counts. Use categories that are mutually exclusive and together make up the stated whole. Keep a count table beside the chart so readers do not have to estimate values from slice angles.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Voila, a pie chart showing the proportions of this data according to these two classes of mushrooms. It's quite important to get the order of the labels correct, especially here, so be sure to verify the order with which the label array is built!

![pie chart](../../../../translated_images/en/pie1-wb.e201f2fcc3354131.webp)

## Donuts!

A somewhat more visually interesting pie chart is a donut chart, which is a pie chart with a hole in the middle. Let's look at our data using this method.

Take a look at the various habitats where mushrooms grow:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Here, you are grouping your data by habitat. There are 7 listed, so use those as labels for your donut chart:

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

![donut chart](../../../../translated_images/en/donut-wb.be3c12a22712302b.webp)

This code adds a white circle over the center of the pie. Change `0.40` to adjust the hole's radius, not the underlying proportions. For seven categories, a labeled horizontal bar chart is often easier to compare than slices.

Donut charts can be tweaked in several ways to change the labels. The labels in particular can be highlighted for readability. Learn more in the [docs](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Now that you know how to group your data and then display it as a pie or donut, you can explore other types of charts. Try a waffle chart, which is just a different way of exploring quantity.

## Waffles!

A 'waffle' chart displays proportions as a grid of squares. Use [PyWaffle](https://pywaffle.readthedocs.io/) from the [shared course environment](../../INSTALLATION.md); prepare it before opening the notebook rather than installing packages inside analysis cells.

Select a segment of your data to group:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Create a waffle chart by creating labels and then grouping your data:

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

Each of the 1,000 tiles represents approximately 0.1% of observations. Flooring the exact quotas and assigning remaining tiles to the largest fractional remainders keeps the total exactly 1,000; each category differs from its exact share by less than one tile. Labels and colors follow the same category index, so they cannot silently drift apart. These hypothetical samples are for analysis, never guidance on mushroom edibility.

![waffle chart](../../../../translated_images/en/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle also supports icons from its bundled Font Awesome resources; available icons depend on the installed version. If you try icons, keep their size consistent and provide counts or percentages in text rather than relying on color alone.

You have practiced three ways to display parts of a whole. Before choosing one, check that the categories do not overlap and that their counts add up to the stated total. Keep exact counts available and use a bar chart when precise comparisons are more important than a part-to-whole view.

## 🚀 Challenge

Use Matplotlib to compare the same category counts in a pie chart and a bar chart. Keep category labels and colors consistent, and explain which chart makes small differences easier to compare.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Review & Self Study

Sometimes it's not obvious when to use a pie, donut, or waffle chart. Here are some articles to read on this topic:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Do some research to find more information on this sticky decision.

## Assignment

[Try it in Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->