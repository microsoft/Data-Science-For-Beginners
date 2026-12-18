# Visualizing Proportions

|![ Sketchnote wey [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/pcm/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualizing Proportions - _Sketchnote wey [@nitya](https://twitter.com/nitya)_ |

For dis lesson, you go visualize **proportions**: the number of items for each category divided by the total number of observations. The Agaricus/Lepiota mushroom dataset get 8,124 hypothetical samples with 23 columns. The number of rows no mean say na different species, and e no be estimate of how plenty dem dey for nature.

Dis samples na for learning data analysis, no be to decide whether real mushroom safe to chop. You go compare three ways to show parts of one whole:

- Pie charts 🥧
- Donut charts 🍩
- Waffle charts 🧇

> 💡 Use the ggplot2 examples for dis lesson to explore the mushroom dataset. Microsoft's [Charticulator repository](https://github.com/microsoft/charticulator) don archive am; the old tutorials no be required learning path, and dem no dey maintain am.

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Make you sabi your mushrooms 🍄

Start R for this lesson directory with `ggplot2` and `dplyr` wey don already install; check [R setup and validation guide](../README.md). Dis hypothetical mushroom samples teach analysis, no be safe identification or whether e fit chop. Make we import dem:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Dem print one table wey get some fine data for analysis:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
The columns dey describe categories with text. To plot proportions, count the rows for each category; you no need give category names any random numbers. `names()` dey show the column names, no be their data types. By default, `read.csv()` dey change hyphens for column names to dots, na why the code dey use `cap.color` instead of `cap-color`:

```r
names(mushrooms)
```

The result na:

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

Group the rows by the `class` column, then use `n()` to count the samples for each group:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Print the new summary `grouped`; the original rows inside `mushrooms` still dey available:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



If you follow the order wey this table show to create your class category labels, you fit build pie chart. 

## Pie charts!

One **pie chart** dey divide circle into slices according to the counts. The two classes make one whole of 8,124 samples: 51.8% fit chop and 48.2% poisonous. Keep the table beside the chart so readers no go need guess values from the slice angles.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Voilà, pie chart wey dey show the proportions for dis data according to the two mushroom classes. E important well well to put the labels in the correct order, especially for dis example, so make sure say you check the order wey dem use build the label array!

![pie chart](../../../../../translated_images/pcm/pie1-wb.685df063673751f4.webp)

## Donuts!

One pie chart wey get small more visual interest na donut chart, wey be pie chart with hole for the middle. Make we use dis method look our data.

Look the different places wey mushrooms dey grow:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

The result na:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


For here, you dey group your data by habitat. Dem list 7, so use dem as labels for your donut chart:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![donut chart](../../../../../translated_images/pcm/donut-wb.34e6fb275da9d834.webp)

Dis code use only ggplot2: stacked column turn to ring for polar coordinates. The labels come from the same habitat column as the counts.

For seven categories, horizontal bar chart with labels dey often make am easier to compare than slices. Keep the habitat count table beside either chart so the values still dey available without depending on color.

Now wey you don sabi how to group your data and show am as pie or donut, you fit explore other chart types. Try waffle chart, wey na another way to explore quantity.

## Waffles!

Waffle chart dey show proportions as grid of squares. We fit build am with ggplot2 wey don already load, without installing another package while we dey analyze.

Choose one segment of your data to group:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Create waffle chart by making labels and then grouping your data:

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

The largest-remainder method start with whole tiles, then give the remaining tiles to the biggest fractions. The 1,000 tiles add up to 100%; each category dey differ from its exact share by less than one tile. Color names dey match the categories, no be any assumed sort order.

![waffle chart](../../../../../translated_images/pcm/waffle.aaa75c5337735a6e.webp)

You don practice three ways to show parts of one whole. Before you choose one, check say the categories no overlap and their counts add up to the stated total. Keep the exact counts available, and use bar chart when precise comparisons matter pass showing parts of a whole.

## 🚀 Challenge

Use ggplot2 to compare the same category counts with pie chart and bar chart. Make the category labels and colors consistent, and explain which chart dey make small differences easier to compare.

## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Review and self-study

Sometimes e no clear when to use pie, donut, or waffle chart. Here be some articles to read about this matter:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Do some research to find more information about this difficult decision.

## Assignment

[Try am for Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->