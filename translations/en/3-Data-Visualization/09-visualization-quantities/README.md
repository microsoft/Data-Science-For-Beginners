# Visualizing Quantities

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/en/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualizing Quantities - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

In this lesson, you will use Python to compare measurements and count categories in a dataset of Minnesota bird species. Each of the 443 rows describes a species, not an individual bird or a population survey. You will also investigate suspicious measurements rather than assuming that a prepared dataset is error-free.

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Observe wingspan with Matplotlib

An excellent library to create both simple and sophisticated plots and charts of various kinds is [Matplotlib](https://matplotlib.org/stable/index.html). In general terms, the process of plotting data using these libraries includes identifying the parts of your dataframe that you want to target, performing any transforms on that data necessary, assigning its x and y axis values, deciding what kind of plot to show, and then showing the plot. Matplotlib offers a large variety of visualizations, but for this lesson, let's focus on the ones most appropriate for visualizing quantity: line charts, scatterplots, and bar plots.

> ✅ Use the best chart to suit your data's structure and the story you want to tell. 
>
> - To analyze trends over time: line
> - To compare category values: bar or column
> - To show how parts relate to a whole: pie
> - To show a numeric distribution: histogram or box plot
> - To show relationships between two measurements: scatterplot

If you have a dataset and need to discover how much of a given item is included, one of the first tasks you have at hand will be to inspect its values. 

✅ There are very good 'cheat sheets' available for Matplotlib [here](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Build a line plot about bird wingspan values

Open the `notebook.ipynb` file at the root of this lesson folder and add a cell.

> Note: the data is stored in the root of this repo in the `/data` folder.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

This data is a mix of text and numbers:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Let's plot the maximum wingspan values. This first line connects rows in their dataset order, not time order: the connecting segments are a plotting demonstration, not evidence of a trend. Lengths and wingspans are treated as centimeters (cm), and body mass as grams (g), with suspicious values investigated below.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Max Wingspan](../../../../translated_images/en/max-wingspan-02.e79fd847b2640b89.webp)

What do you notice immediately? There seems to be at least one outlier - that's quite a wingspan! A 2300 centimeter wingspan equals 23 meters - are there Pterodactyls roaming Minnesota? Let's investigate.

You could sort the measurements in Excel to locate these unusual values. Here, continue investigating them directly in the plot; do not correct them without checking the source and units.

Add labels to the x-axis to show what kind of birds are in question:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![wingspan with labels](../../../../translated_images/en/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Even with the rotation of the labels set to 45 degrees, there are too many to read. Let's try a different strategy: label only those outliers and set the labels within the chart. You can use a scatter chart to make more room for the labeling:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

What's going on here? You used `tick_params` to hide the bottom labels and then created a loop over your birds dataset. Plotting the chart with small round blue dots by using `bo`, you checked for any bird with a maximum wingspan over 500 and displayed their label next to the dot if so. You offset the labels a little on the y axis (`y * (1 - 0.05)`) and used the bird name as a label.

What did you discover?

![outliers](../../../../translated_images/en/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filter your data

The Bald eagle and Prairie falcon have unusually large recorded wingspans. An **outlier** is a value far from most other values; it might reflect a unit mismatch, a recording error, or a genuine observation. The chart alone cannot tell us which. For comparison, draw a plot that temporarily omits these two species:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

This plot temporarily excludes two suspicious wingspans; it does not change `birds`. Verify units against the source before correcting measurements. Keep all birds for counts and lengths, which do not depend on these wingspans.

![scatterplot of wingspans](../../../../translated_images/en/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Now that the remaining wingspans are easier to compare, return to the complete dataset for other questions.

While line and scatter plots can display information about data values and their distributions, we want to think about the values inherent in this dataset. You could create visualizations to answer the following questions about quantity:

> - How many listed species belong to each bird category?
> - How many listed species have each recorded conservation status?
> - How many listed species belong to each genus or order (biological classification groups)?

## Explore bar charts

Bar charts are practical when you need to show groupings of data. Let's explore the categories of birds that exist in this dataset to see which is the most common by number.

In the notebook file, create a basic bar chart.

✅ Use all 443 species records for category counts. A suspicious wingspan does not invalidate a species' category.

Select a quantity with one clear unit. Count the species in each category rather than stacking lengths and masses, which cannot meaningfully be added:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Many category names crowd the horizontal axis. Turn the bars horizontally so labels are easier to read without changing the counts.

✅ Notice that you use Pandas to manage the data, and then let Matplotlib do the charting.

Since there are many categories, place their labels on the vertical axis and use horizontal bars:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![category and length](../../../../translated_images/en/category-counts-02.0b9a0a4de42275ae.webp)

The Ducks/Geese/Waterfowl category has the most listed species: 45. This does not mean that it contains the most individual birds in Minnesota; the dataset does not measure abundance. Include the category counts as a table alongside the chart so readers can recover exact values without relying on the image.

✅ Try some other counts on this dataset. Does anything surprise you?

## Comparing data

You can try different comparisons of grouped data by creating new axes. Try a comparison of the MaxLength of a bird, based on its category:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![comparing data](../../../../translated_images/en/category-length-02.7304bf519375c980.webp)

Compare the values with what you expect about these birds, but check the table before accepting the result. A plausible-looking chart is not proof that the underlying measurements are correct.

You can create more interesting visualizations of bar charts by superimposing data. Let's superimpose Minimum and Maximum Length on a given bird category:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Each category has one bar for its longest maximum and another for its shortest minimum. These extremes can come from different species, so the gap is not the growth range of an individual bird. Historical images show earlier versions; use the explicit aggregation and legend in the current code.

![superimposed values](../../../../translated_images/en/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Challenge

This bird dataset offers a wealth of information about different types of birds within a particular ecosystem. Search around the internet and see if you can find other bird-oriented datasets. Practice building charts and graphs around these birds to discover facts you didn't realize.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Review & Self Study

This first lesson has given you some information about how to use Matplotlib to visualize quantities. Do some research around other ways to work with datasets for visualization. [Plotly](https://github.com/plotly/plotly.py) is one that we won't cover in these lessons, so take a look at what it can offer.

## Assignment

[Lines, Scatters, and Bars](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->