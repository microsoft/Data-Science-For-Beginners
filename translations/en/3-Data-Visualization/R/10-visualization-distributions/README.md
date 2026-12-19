# Visualizing Distributions

|![Sketchnote summarizing distributions and histograms](../../../../../translated_images/en/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualizing Distributions - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

In the previous lesson, you investigated suspicious wingspan values and compared bird categories by length. Here you will explore how measurements are distributed across the listed species. A suspicious value deserves investigation; an outlier is not automatically an error.

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Explore the birds dataset

Another way to dig into data is by looking at its distribution, or how the data is organized along an axis. Perhaps, for example, you'd like to learn about the general distribution, for this dataset, of the maximum wingspan or maximum body mass for the birds of Minnesota. 

Start R in this lesson directory with `ggplot2` already installed (see the [R setup and validation guide](../README.md)). Keep all birds for body-mass histograms: lesson 09's wingspan-only filter does not apply to mass.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

In general, you can quickly look at the way data is distributed by using a scatter plot as we did in the previous lesson:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![max length per order](../../../../../translated_images/en/max-length-per-order.e5b283d952c78c12.webp)

Each point represents one species' maximum length in centimeters, grouped by biological order. To see how many species fall into each range of a measurement, use a histogram.

## Working with histograms

A **histogram** divides numeric values into intervals called **bins**, then counts observations in each interval. Unlike a bar chart of named categories, its horizontal axis follows a numeric scale. In ggplot2, `geom_histogram()` draws these bars. Here, each row counts one species, not one individual bird.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribution over entire dataset](../../../../../translated_images/en/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Most listed species have a maximum body mass below 2,000 g. Try 30 bins instead of 10 to see finer detail. Bin choices change the display, not the underlying observations:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribution-30bins](../../../../../translated_images/en/distribution-30bins.6a3921ea7a421bf7.webp)

The full distribution is **right-skewed**: most observations are near the low end, with a long tail toward larger masses. To study smaller species, select a subset—but describe the filter clearly, because the new chart no longer represents all species.

Filter your data to get only those birds whose maximum body mass is greater than 1 and less than 60 grams, and show 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![filtered histogram](../../../../../translated_images/en/filtered-histogram.6bf5d2bfd8253322.webp)

✅ To return to all 443 species, use `data=birds` instead of `data=birds_filtered_1`. Keep `aes(x=MaxBodyMass)` to select the same measurement.

The histogram offers some nice color and labeling enhancements to try as well:

A **2D histogram** divides two numeric axes into rectangular bins. Each rectangle's color shows how many observations fall into that pair of ranges. Compare maximum body mass in grams with maximum length in centimeters:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

The color scale reports species counts, not the strength of a correlation. Inspect where observations cluster, then check whether an apparent relationship persists under different bin choices.

![2d plot](../../../../../translated_images/en/2d-plot.c504786f439bd7eb.webp)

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

Group minimum wingspans by conservation status, using shared bin edges. A stacked histogram adds counts vertically; an overlay draws transparent bars over one another without adding heights. Keep the original status codes and map labels by name, not by their incidental order.

```r
status_labels <- c(EX="Extinct", CR="Critically Endangered", EN="Endangered",
                   NT="Near Threatened", VU="Vulnerable", LC="Least Concern")
status_colors <- c(EX="red", CR="orange", EN="gold", NT="green", VU="blue", LC="grey")
bin_edges <- seq(min(birds_filtered_1$MinWingspan), max(birds_filtered_1$MinWingspan), length.out=21)
ggplot(data=birds_filtered_1, aes(x = MinWingspan, fill = ConservationStatus)) +
  geom_histogram(position="stack", breaks=bin_edges) +
  scale_fill_manual(name="Conservation status", values=status_colors, labels=status_labels) +
  labs(x="Minimum wingspan (cm)", y="Number of species")
```

![wingspan and conservation collation](../../../../../translated_images/en/wingspan-conservation-collation.4024e9aa6910866a.webp)

The 193-species subset contains LC=179, NT=10, VU=3 and EN=1. The raw counts mostly reflect the LC group; they do not prove that wingspan predicts conservation status. Historical images show earlier versions; use the current code's shared-bin labels and totals.

## Density plots

A **kernel density estimate (KDE)** draws a smooth estimate of a numeric distribution. Its vertical axis is probability density, not a count: the area under a normalized curve is 1. This is unrelated to bird population density, which would require counts of individual birds per unit area.

Use `geom_density()` to estimate the distribution of minimum wingspan:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![density plot](../../../../../translated_images/en/density-plot.675ccf865b76c690.webp)

The curve summarizes the same minimum-wingspan observations as the histogram, but its height is not directly comparable to a count bar. Smoothing can hide structure or extend beyond valid measurement bounds. Now estimate the distribution of maximum body mass from its observations:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![bodymass density](../../../../../translated_images/en/bodymass-smooth.d31ce526d82b0a1f.webp)

The **bandwidth** controls smoothing. A smaller `adjust` reveals more local variation; a larger value smooths more. Neither setting is automatically more accurate:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![less smooth bodymass](../../../../../translated_images/en/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Read about the parameters available for this type of plot and experiment!

Compare body-mass distributions by biological order. Each group's curve has area 1, so you compare shapes rather than group sizes. Keep a count table beside the plot to show how much data supports each curve:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Only groups with at least five varying observations receive a density curve. This teaching guard avoids fitting a smooth curve to a single observation; it is not a statistical guarantee. Inspect small groups with points instead.
![bodymass per order](../../../../../translated_images/en/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Challenge

Find examples of histograms used in another field. What measurement is plotted, what does each bin count, and how does the bin width affect the story? A more complex chart is not automatically more useful.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Review & Self Study

You used `ggplot2` to compare numeric distributions. For further practice, explore `geom_density_2d()`, which draws contour lines of estimated density for two numeric variables. Read [the documentation](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) and compare the contours with a scatterplot of the same observations.

## Assignment

[Apply your skills](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->