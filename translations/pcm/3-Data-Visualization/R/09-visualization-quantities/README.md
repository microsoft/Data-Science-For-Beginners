# Visualizing Quantities

|![Sketchnote wey dey summarize different ways to show quantities](../../../../../translated_images/pcm/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| How to Show Quantities - _Sketchnote wey [@nitya](https://twitter.com/nitya)_ |

For dis lesson, you go use R compare measurements and count categories for one dataset of bird species for Minnesota. Each of di 443 rows dey describe one species, no be one individual bird or population survey. You go also investigate measurements wey look suspicious, instead of assuming say dem don prepare di dataset without any error.

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Observe wingspan with ggplot2

One better library wey fit help you create simple and complex plots and charts na [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Di general process to plot data using dis libraries na to first identify di part of your dataframe wey you wan target, do any transform wey di data need, assign di x and y axis values, decide di kind plot wey you wan show, and then show di plot.

`ggplot2` dey follow di [Grammar of Graphics](https://en.wikipedia.org/wiki/Ggplot2): na way to describe chart as data, visual mappings, and layers. One **aesthetic mapping** dey connect one column to one visual property, like horizontal position or color. One **geometry** dey specify di marks to draw, like points, lines, or bars.

> ✅ Plot na Data + Aesthetics + Geometry
>
> - Data mean the dataset
> - Aesthetics show the variables wey dem wan study (x and y variables)
> - Geometry mean the kind plot (line plot, bar plot, and so on)

Choose di best geometry (type of plot) wey go fit your data and di story wey you wan tell through di plot. 

> - To check how trends dey change over time: line
> - To compare values for different categories: bar or column
> - To show how different parts join to make one whole: pie
> - To show how numbers dey spread: histogram or box plot
> - To show how two measurements relate to each other: scatterplot

✅ You fit also check dis descriptive [cheatsheet](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) for ggplot2.

## Build a line plot about bird wingspan values

Open di R console make dis lesson directory be your working directory, then import di dataset. Before you start, prepare R with `ggplot2` and `dplyr` wey you fit get from your institution’s approved package source. No example dey install packages; check di [instructions for validating R](../README.md).
> Note: Di dataset dey inside di root of dis repo for di `/data` folder.

Make we import the dataset and check im first rows. R get `head()` wey dey show six rows by default; di table wey dey below na excerpt wey get five rows.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Di head of di data get mix of text and numbers:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Make we plot the highest wingspan values. We dey treat lengths and wingspans as centimeters (cm), and body mass as grams (g), and we go check suspicious values down below.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

For here, you load the one wey don already install `ggplot2` package wit `library("ggplot2")`. `ggplot()` e dey specify the dataset and axis variables; `geom_line()` e add one line. Name of birds no be time series, so this first line na to explore values, e no be proof say trend dey.

![MaxWingspan-lineplot](../../../../../translated_images/pcm/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Wetin you notice immediately? E be like say one outlier dey - di wingspan big well well! Wingspan wey pass 2000 centimeters na more than 20 meters - Pterodactyl dey waka for Minnesota? Make we check am.

You fit sort the measurements for Excel to find these unusual values. For here, continue to investigate them directly for the plot; no correct them without checking the source and units.

Add labels to di x-axis to show di kind birds wey dey di question:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

We dey specify di angle for di `theme` and di x and y axis labels for `xlab()` and `ylab()` respectively. Di `ggtitle()` dey give name to di graph/plot.

![MaxWingspan-lineplot-improved](../../../../../translated_images/pcm/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Even as we rotate di labels to 45 degrees, e still too much to read. Make we try another strategy: label only di outliers and set di labels inside di chart. You fit use scatter chart to make space for di labeling:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Wetindey happen here? You use di `geom_point()` function to plot scatter points. With dis, you add labels for birds wey get `MaxWingspan > 500` and also hide di labels for di x axis to make di plot clean.

Wetin you discover?

![MaxWingspan-scatterplot](../../../../../translated_images/pcm/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filter your data

Bald eagle and Prairie falcon get recorded wingspans wey unusually big. One **outlier** na value wey dey far from most other values; e fit mean say units no match, person record am wrongly, or na true observation. The chart by itself no fit tell us which one. Make another dataframe with wingspans wey dey below 500 cm to compare the values wey remain:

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

We make one separate dataframe `birds_filtered` for dis wingspan example. Keep di original `birds` data for counts and oda measurements: wingspan wey look suspicious no mean say bird category or mass no valid. Check di units against di source before you correct or remove any observation.

![MaxWingspan-scatterplot-improved](../../../../../translated_images/pcm/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Nau wey di wing spans wey remain don dey easier to compare, go back to di complete dataset make you ask oda questions.

Even though line and scatter plots fit show information about data values and their distributions, we wan think about di values wey dey di dataset. You fit create visualizations to answer di following questions about quantity:

> - How many species wey dem list dey for each bird category?
> - How many species wey dem list get each conservation status wey dem record?
> - How many species wey dem list belong to each genus or order (groups wey dem use classify living things)?

## Explore bar charts

Bar chart dey useful when you need show how data dey grouped. Make we look at the different kinds of birds wey dey this dataset, to see which one plenty pass by number.
Make we count species for the original dataset. No stack lengths, masses and wingspans together: their units dey different, so e no make sense to add them.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Di [dplyr `count()` function](https://dplyr.tidyverse.org/reference/count.html) e dey return one row for each category. `geom_col()` E dey use these counts as bar heights. Dem add up to all 443 species.

Naim category dey too much for the horizontal axis. We fit make dem easier to read without changing the counts.

Sins say plenty kategori dey, put dia labels for vertical axis and use horizontal bars:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` e count rows for each category, and `sort = TRUE` e arrange the counts from biggest to smallest. Setting the factor levels go preserve this category order for the chart. `coord_flip()` e swap the axes to make the bars horizontal.

![category-length](../../../../../translated_images/pcm/category-length.7e34c296690e85d6.webp)

Di Ducks/Geese/Di Waterfowl category get di highest number of listed species: 45. This no mean say e get di highest number of individual birds for Minnesota; di dataset no dey measure how plenty dem be. Include `birds_count` as table beside di chart so readers fit get di exact values without depending on di image.

✅ Try some other counts for dis dataset. Wetin surprise you?

## Comparing data

You fit try different comparisons of grouped data by creating new axes. Try compare di MaxLength of bird, based on di category:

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

We dey summarize di original `birds` data according to `Category`: di longest maximum and shortest minimum length for each category, for centimeters. These two extremes fit belong to different species; dem no be one bird’s range.

![comparing data](../../../../../translated_images/pcm/comparingdata.f486a450d61c7ca5.webp)

Compare di values wit wetin you expect about dese birds, but check di table before you accept di result. Chart wey look like e make sense no be proof say di measurements wey dey underneath am correct.

You fit create more interesting visualizations of bar charts by superimposing data. Make we superimpose Minimum and Maximum Length for given bird category:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![super-imposed values](../../../../../translated_images/pcm/superimposed-values.5363f0705a1da416.webp)

Blue bar dey show the longest maximum length wey dem record for the category; orange dey show the shortest minimum length. Dem overlap; dem no dey add together. Put these values for table and explain wetin the colours mean so readers no go need guess wetin the two bars mean.

## 🚀 Challenge

Dis bird dataset get plenty information about different types of birds wey dey one ecosystem. Search online and see if you fit find other bird-oriented datasets. Practice how to build charts and graphs about dis birds to discover facts wey you no know before.

## [Quiz afta lecture](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Review & Self Study

You don use `ggplot2` to show quantities. If you want do extra practice, try another visualization library, like [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) or [Plotly](https://github.com/plotly/plotly.R#readme), and compare how e dey show the same data.

## Assignment

[Lines, Scatters, and Bars](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->