# Visualizing Quantities

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pcm/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualizing Quantities - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

For dis lesson, you go use Python compare measurements and count categories for dataset of bird species for Minnesota. Each of the 443 rows dey describe one species, no be one individual bird or population survey. You go also check measurements wey look suspicious, instead of just assuming say prepared dataset no get error.

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Check wingspan with Matplotlib

One correct library wey fit help you create simple and advanced plots and charts na [Matplotlib](https://matplotlib.org/stable/index.html). Di general way to plot data with dis library na to first identify di part of your dataframe wey you wan use, do any transform wey di data need, assign di x and y axis values, decide di kind plot wey you wan show, and then show di plot. Matplotlib get plenty types of visualizations, but for dis lesson, we go focus on di ones wey dey good for visualizing quantity: line charts, scatterplots, and bar plots.

> ✅ Use di best chart wey go suit di structure of your data and di story wey you wan tell. 
>
> - To analyze trends over time: line chart
> - To compare category values: bar or column chart
> - To show how parts relate to one whole: pie chart
> - To show how numbers spread: histogram or box plot
> - To show relationships between two measurements: scatterplot

If you get dataset and you wan find out how much of one item dey inside, di first thing wey you go do na to check di values.

✅ Matplotlib get correct 'cheat sheets' wey dey available [here](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Create line plot for bird wingspan values

Open di `notebook.ipynb` file wey dey di root of dis lesson folder and add one cell.

> Note: di data dey di root of dis repo for di `/data` folder.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Dis data na mix of text and numbers:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Make we plot the maximum wingspan values. This first line dey connect rows according to the order wey dem dey for their dataset, no be time order: the connecting segments na just to demonstrate plotting, no be evidence of any trend. Dem dey treat lengths and wingspans as centimeters (cm), and body mass as grams (g), with values wey look suspicious dem go investigate below.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Max Wingspan](../../../../translated_images/pcm/max-wingspan-02.e79fd847b2640b89.webp)

Wetin you notice quick quick? E be like say one bird get wingspan wey dey very big - dat one na outlier! 2300 centimeter wingspan na 23 meters - abi na Pterodactyl dey fly for Minnesota? Make we check am.

You fit sort the measurements for Excel to find these unusual values. For here, continue to investigate dem directly for the plot; no correct dem without checking the source and units.

Add labels to di x-axis to show di kind birds wey dey di data:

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

![wingspan with labels](../../../../translated_images/pcm/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Even though we rotate di labels to 45 degrees, e still too much to read. Make we try another way: label only di outliers and put di labels inside di chart. You fit use scatter chart to get more space for di labeling:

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

Wetindey happen here? You use `tick_params` to hide di bottom labels and then loop through di birds dataset. You plot di chart with small round blue dots by using `bo`, check for any bird wey get maximum wingspan wey pass 500, and display di label next to di dot. You shift di labels small for di y axis (`y * (1 - 0.05)`) and use di bird name as di label.

Wetin you discover?

![outliers](../../../../translated_images/pcm/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filter your data

Bald eagle and Prairie falcon get unusually big wingspan wey dem don record. One **outlier** na value wey far from most other values; e fit show say units no match, na recording error, or na true observation. The chart by itself no fit tell us which one. To compare, draw plot wey leave out these two species for now:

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

Dis plot temporarily leave out two suspicious wingspans; e no change `birds`. Check di units against di source before you correct di measurements. Keep all di birds for counts and lengths, wey no depend on these wingspans.

![scatterplot of wingspans](../../../../translated_images/pcm/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Now wey e don easier to compare the remaining wingspans, go back to the complete dataset for other questions.

Even though line and scatter plots fit show information about data values and how dem dey spread, we go wan think about di values wey dey di dataset. You fit create visualizations to answer dis questions about quantity:

> - How many species wey dem list dey for each bird category?
> - How many species wey dem list get each recorded conservation status?
> - How many species wey dem list dey for each genus or order (groups for biological classification)?

## Explore bar charts

Bar charts dey useful when you wan show groupings of data. Make we check di categories of birds wey dey dis dataset to see which one dey plenty pass.

For di notebook file, make one basic bar chart.

✅ Use all 443 species records take count for category. If wingspan look somehow, e no mean say the species category no valid.

Choose one quantity wey get one clear unit. Count the species for each category instead of adding lengths and masses together, because e no make sense to add dem:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Plenty category names dey crowd the horizontal axis. Turn the bars sideways so labels go easier to read without changing the counts.

✅ Notice say you dey use Pandas to manage di data, and then Matplotlib dey do di charting.

Since kategori plenty, put their labels for vertical axis and use horizontal bars:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![category and length](../../../../translated_images/pcm/category-counts-02.0b9a0a4de42275ae.webp)

Ducks/Geese/Waterfowl category get the highest number of species wey dem list: 45. This no mean say e get the most individual birds for Minnesota; the dataset no dey measure how plenty birds dey. Put the category counts for table beside the chart so readers fit see the exact values without depending on the image.

✅ Try some other counts for dis dataset. Wetin surprise you?

## Comparing data

You fit try different comparisons of grouped data by creating new axes. Try compare di MaxLength of birds based on their category:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![comparing data](../../../../translated_images/pcm/category-length-02.7304bf519375c980.webp)

Compare wetin you expect about dese birds with di values, but check di table before you accept di result. Chart wey look believable no be proof say di measurements wey dey underneath correct.

You fit create more interesting bar charts by putting data together. Make we put Minimum and Maximum Length together for di bird categories:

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

Every category get one bar for its highest maximum and another for its lowest minimum. These extremes fit come from different species, so the gap no be the growth range of one bird. Historical images show earlier versions; use the aggregation and legend wey the current code state clearly.

![superimposed values](../../../../translated_images/pcm/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Challenge

Dis bird dataset get plenty information about different types of birds wey dey one ecosystem. Search online to see if you fit find other bird datasets. Practice how to build charts and graphs for di birds to discover things wey you no sabi before.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Review & Self Study

Dis first lesson don show you small about how to use Matplotlib to visualize quantities. Do some research about other ways to work with datasets for visualization. [Plotly](https://github.com/plotly/plotly.py) na one wey we no go cover for dis lessons, so check wetin e fit do.  

## Assignment

[Lines, Scatters, and Bars](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->