# Visualizing Quantities

|![Sketchnote summarizing ways to visualize quantities](../../../../../translated_images/en/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualizing Quantities - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

In this lesson, you will use R to compare measurements and count categories in a dataset of Minnesota bird species. Each of the 443 rows describes a species, not an individual bird or a population survey. You will also investigate suspicious measurements rather than assuming that a prepared dataset is error-free.

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Observe wingspan with ggplot2

An excellent library to create both simple and sophisticated plots and charts of various kinds is [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). In general terms, the process of plotting data using these libraries includes identifying the parts of your dataframe that you want to target, performing any transforms on that data necessary, assigning its x and y axis values, deciding what kind of plot to show, and then showing the plot.

`ggplot2` follows the [Grammar of Graphics](https://en.wikipedia.org/wiki/Ggplot2): a way to describe a chart as data, visual mappings, and layers. An **aesthetic mapping** connects a column to a visual property, such as horizontal position or color. A **geometry** specifies the marks to draw, such as points, lines, or bars.

> ✅ Plot = Data + Aesthetics + Geometry
>
> - Data refers to the dataset
> - Aesthetics indicate the variables to be studied (x and y variables)
> - Geometry refers to the type of plot (line plot, bar plot, etc.)

Choose the best geometry (type of plot) according to your data and the story you want to tell through the plot. 

> - To analyze trends over time: line
> - To compare category values: bar or column
> - To show how parts relate to a whole: pie
> - To show a numeric distribution: histogram or box plot
> - To show relationships between two measurements: scatterplot

✅ You can also check out this descriptive [cheatsheet](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) for ggplot2.

## Build a line plot about bird wingspan values

Open the R console with this lesson directory as your working directory and import the dataset. Before starting, prepare R with `ggplot2` and `dplyr` using your institution's approved package source. No example installs packages; see the [R validation instructions](../README.md).
> Note: The dataset is stored in the root of this repo in the `/data` folder.

Let's import the dataset and inspect its first rows. R's `head()` displays six rows by default; the table below is a five-row excerpt.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

The head of the data has a mix of text and numbers:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Let's plot the maximum wingspan values. Lengths and wingspans are treated as centimeters (cm), and body mass as grams (g), with suspicious values investigated below.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Here, you load the already installed `ggplot2` package with `library("ggplot2")`. `ggplot()` specifies the dataset and axis variables; `geom_line()` adds a line. Bird names are not a time series, so this first line is an exploration of values, not evidence of a trend.

![MaxWingspan-lineplot](../../../../../translated_images/en/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

What do you notice immediately? There seems to be at least one outlier - that's quite a wingspan! A 2000+ centimeter wingspan equals more than 20 meters - are there Pterodactyls roaming Minnesota? Let's investigate.

You could sort the measurements in Excel to locate these unusual values. Here, continue investigating them directly in the plot; do not correct them without checking the source and units.

Add labels to the x-axis to show what kind of birds are in question:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

We specify the angle in the `theme` and specify the x and y axis labels in `xlab()` and `ylab()` respectively. The `ggtitle()` gives a name to the graph/plot.

![MaxWingspan-lineplot-improved](../../../../../translated_images/en/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Even with the rotation of the labels set to 45 degrees, there are too many to read. Let's try a different strategy: label only those outliers and set the labels within the chart. You can use a scatter chart to make more room for the labeling:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

What's going on here? You used the `geom_point()` function to plot scatter points. With this, you added labels for birds who had their `MaxWingspan > 500` and also hid the labels on the x axis to declutter the plot. 

What do you discover?

![MaxWingspan-scatterplot](../../../../../translated_images/en/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filter your data

The Bald eagle and Prairie falcon have unusually large recorded wingspans. An **outlier** is a value far from most other values; it might reflect a unit mismatch, a recording error, or a genuine observation. The chart alone cannot tell us which. Create a separate dataframe with wingspans below 500 cm to compare the remaining values:

```r
birds_filtered <- subset(birds, MaxWingspan < 500)

ggplot(data=birds_filtered, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  ylab("Wingspan (CM)") +
  xlab("Birds") +
  ggtitle("Max Wingspan in Centimeters") + 
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) +
  theme(axis.text.x=element_blank(), axis.ticks.x=element_blank())
```

We made a separate dataframe `birds_filtered` for this wingspan illustration. Keep the original `birds` data for counts and other measurements: a suspicious wingspan does not invalidate a bird's category or mass. Investigate units against the source before correcting or removing an observation.

![MaxWingspan-scatterplot-improved](../../../../../translated_images/en/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Now that the remaining wingspans are easier to compare, return to the complete dataset for other questions.

While line and scatter plots can display information about data values and their distributions, we want to think about the values inherent in this dataset. You could create visualizations to answer the following questions about quantity:

> - How many listed species belong to each bird category?
> - How many listed species have each recorded conservation status?
> - How many listed species belong to each genus or order (biological classification groups)?

## Explore bar charts

Bar charts are practical when you need to show groupings of data. Let's explore the categories of birds that exist in this dataset to see which is the most common by number.
Let's count species in the original dataset. Do not stack lengths, masses and wingspans together: their different units cannot be added meaningfully.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

The [dplyr `count()` function](https://dplyr.tidyverse.org/reference/count.html) returns one row per category. `geom_col()` uses these counts as bar heights. They sum to all 443 species.

The category names crowd the horizontal axis. We can make them easier to read without changing the counts.

Since there are many categories, place their labels on the vertical axis and use horizontal bars:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` counts rows for each category, and `sort = TRUE` orders the counts from largest to smallest. Setting the factor levels preserves this category order in the chart. `coord_flip()` swaps the axes to produce horizontal bars.

![category-length](../../../../../translated_images/en/category-length.7e34c296690e85d6.webp)

The Ducks/Geese/Waterfowl category has the most listed species: 45. This does not mean that it contains the most individual birds in Minnesota; the dataset does not measure abundance. Include `birds_count` as a table alongside the chart so readers can recover exact values without relying on the image.

✅ Try some other counts on this dataset. Does anything surprise you?

## Comparing data

You can try different comparisons of grouped data by creating new axes. Try a comparison of the MaxLength of a bird, based on its category:

```r
birds_grouped <- birds %>%
  group_by(Category) %>%
  summarise(
  MaxLength = max(MaxLength, na.rm = T),
  MinLength = min(MinLength, na.rm = TRUE),
  .groups = "drop"
           ) %>%
  arrange(Category)
  
ggplot(birds_grouped,aes(Category,MaxLength))+geom_bar(stat="identity")+coord_flip()
```

We summarize the original `birds` data by `Category`: the longest maximum and shortest minimum length in each category, in centimeters. These two extremes can belong to different species; they are not a single bird's range.

![comparing data](../../../../../translated_images/en/comparingdata.f486a450d61c7ca5.webp)

Compare the values with what you expect about these birds, but check the table before accepting the result. A plausible-looking chart is not proof that the underlying measurements are correct.

You can create more interesting visualizations of bar charts by superimposing data. Let's superimpose Minimum and Maximum Length on a given bird category:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![super-imposed values](../../../../../translated_images/en/superimposed-values.5363f0705a1da416.webp)

The blue bar shows the category's longest recorded maximum length; orange shows its shortest minimum length. These are overlaid, not added. Provide these values in a table and explain the colors so readers do not have to infer what the two bars mean.

## 🚀 Challenge

This bird dataset offers a wealth of information about different types of birds within a particular ecosystem. Search around the internet and see if you can find other bird-oriented datasets. Practice building charts and graphs around these birds to discover facts you didn't realize.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Review & Self Study

You have used `ggplot2` to visualize quantities. For optional practice, explore another visualization library, such as [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) or [Plotly](https://github.com/plotly/plotly.R#readme), and compare how it presents the same data.

## Assignment

[Lines, Scatters, and Bars](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->