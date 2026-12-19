# Visualizing Proportions

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/en/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualizing Proportions - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

In this lesson, you will visualize **proportions**: category counts divided by the total number of observations. The Agaricus/Lepiota mushroom dataset contains 8,124 hypothetical samples with 23 columns. The number of rows is not a count of distinct species or an estimate of their abundance in nature.

These samples are for learning data analysis, not deciding whether a real mushroom is safe to eat. You will compare three ways of displaying parts of a whole:

- Pie charts 🥧
- Donut charts 🍩
- Waffle charts 🧇

> 💡 Use the ggplot2 examples in this lesson to explore the mushroom dataset. Microsoft's [Charticulator repository](https://github.com/microsoft/charticulator) is archived; its historical tutorials are not a required or maintained learning path.

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Get to know your mushrooms 🍄

Start R in this lesson directory with `ggplot2` and `dplyr` already installed; see the [R setup and validation guide](../README.md). These hypothetical mushroom samples teach analysis, not safe identification or edibility. Let's import them:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

A table is printed out with some great data for analysis:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
The columns describe categories using text. To plot proportions, count rows in each category; you do not need to assign arbitrary numbers to category names. `names()` lists the column names, not their data types. By default, `read.csv()` changes hyphens in column names to dots, which is why the code uses `cap.color` rather than `cap-color`:

```r
names(mushrooms)
```

The output is:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

Group rows by the `class` column, then use `n()` to count the samples in each group:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Print the new summary `grouped`; the original rows in `mushrooms` remain available:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



If you follow the order presented in this table to create your class category labels, you can build a pie chart. 

## Pie!

A **pie chart** divides a circle into slices proportional to counts. The two classes form one whole of 8,124 samples: 51.8% edible and 48.2% poisonous. Keep the table beside the chart so readers do not have to estimate values from slice angles.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Voila, a pie chart showing the proportions of this data according to these two classes of mushrooms. It's quite important to get the order of the labels correct, especially here, so be sure to verify the order with which the label array is built!

![pie chart](../../../../../translated_images/en/pie1-wb.685df063673751f4.webp)

## Donuts!

A somewhat more visually interesting pie chart is a donut chart, which is a pie chart with a hole in the middle. Let's look at our data using this method.

Take a look at the various habitats where mushrooms grow:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

The output is:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Here, you are grouping your data by habitat. There are 7 listed, so use those as labels for your donut chart:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![donut chart](../../../../../translated_images/en/donut-wb.34e6fb275da9d834.webp)

This code uses only ggplot2: a stacked column becomes a ring in polar coordinates. Labels come from the same habitat column as the counts.

For seven categories, a labeled horizontal bar chart is often easier to compare than slices. Keep the habitat count table alongside either chart so its values remain available without relying on color.

Now that you know how to group your data and then display it as a pie or donut, you can explore other types of charts. Try a waffle chart, which is just a different way of exploring quantity.

## Waffles!

A waffle chart shows proportions as a grid of squares. We can build it with the already loaded ggplot2, without installing another package during analysis.

Select a segment of your data to group:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Create a waffle chart by creating labels and then grouping your data:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

The largest-remainder method starts with whole tiles, then allocates leftover tiles to the largest fractions. The 1,000 tiles sum to 100%; each category differs from its exact share by less than one tile. Color names are keyed to the categories, not an assumed sort order.

![waffle chart](../../../../../translated_images/en/waffle.aaa75c5337735a6e.webp)

You have practiced three ways to display parts of a whole. Before choosing one, check that the categories do not overlap and that their counts add up to the stated total. Keep exact counts available and use a bar chart when precise comparisons are more important than a part-to-whole view.

## 🚀 Challenge

Use ggplot2 to compare the same category counts in a pie chart and a bar chart. Keep category labels and colors consistent, and explain which chart makes small differences easier to compare.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Review & Self Study

Sometimes it's not obvious when to use a pie, donut, or waffle chart. Here are some articles to read on this topic:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Do some research to find more information on this sticky decision.

## Assignment

[Try it in Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->