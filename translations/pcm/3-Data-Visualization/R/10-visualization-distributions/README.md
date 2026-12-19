# Visualizing Distributions

|![Sketchnote wey dey summarize distributions and histograms](../../../../../translated_images/pcm/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Make we visualize distributions - _Sketchnote wey [@nitya](https://twitter.com/nitya)_ |

For di lesson wey pass, you investigate wingspan values wey look suspicious and compare bird categories by length. For here, you go explore how measurements dey spread across di species wey dem list. Value wey look suspicious deserve make person investigate am; outlier no mean say na error automatically.

## [Quiz bifor lekshon](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Explore di birds dataset

Another way wey you fit take check data na to look how e dey spread, or how di data dey arrange along one axis. Maybe, for example, you wan sabi di general spread for dis dataset, di maximum wingspan or maximum body mass for di birds wey dey Minnesota.

Start R for dis lesson directory with `ggplot2` wey don install already (check di [R setup and validation guide](../README.md)). Keep all di birds for body-mass histograms: di wingspan-only filter for lesson 09 no apply to mass.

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

Normally, you fit quick look how di data dey spread by usin scatter plot like how we do am for di last lesson:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![max length per order](../../../../../translated_images/pcm/max-length-per-order.e5b283d952c78c12.webp)

Each point represent maximum length for one species in centimeters, group by biological order. To see how many species dey inside each range of measurement, use histogram.

## Working with histograms

One **histogram** dey divide numeric values into intervals wey dem dey call **bins**, then e dey count observations for each interval. Unlike bar chart wey get named categories, im horizontal axis dey follow numeric scale. For ggplot2, `geom_histogram()` e dey draw dese bars. For dis case, each row dey count one species, no be one individual bird.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribution over entire dataset](../../../../../translated_images/pcm/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Most of the species wey dem list get maximum body mass wey no reach 2,000 g. Try 30 bins instead of 10 make you see finer details. The bin choices dey change wetin show for display, no be the observations wey dey underneath:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribution-30bins](../../../../../translated_images/pcm/distribution-30bins.6a3921ea7a421bf7.webp)

The full distribution na **skewed go right**: plenty observations dey near the low end, with one long tail wey dey point toward bigger masses. To study smaller species, choose one subset—but describe the filter clearly, because the new chart no longer represent all species.

Filter your data make you get only those birds wey their maximum body mass pass 1 and no reach 60 grams, and show 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![filtered histogram](../../../../../translated_images/pcm/filtered-histogram.6bf5d2bfd8253322.webp)

✅ To go back to all 443 species, use `data=birds` instead of `data=birds_filtered_1`. Keep `aes(x=MaxBodyMass)` to select that same measurement.

Di histogram get some nice color and labeling wey you fit try too:

One **2D histogram** dey divide two number axes into rectangular bins. The color of each rectangle show how many observations fall inside that pair of ranges. Compare maximum body mass for grams with maximum length for centimeters:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Color scale dey show how many species dey, e no dey show how strong correlation be. Check where observations gather, then see whether relationship wey look like say e dey still remain when you choose different bins.

![2d plot](../../../../../translated_images/pcm/2d-plot.c504786f439bd7eb.webp)

Histograms dey work well for numeric data by default. But wetin if you wan see how text data dey spread? 

## Explore di dataset for distributions usin text data 

Dis dataset get better information about di bird category and dia genus, species, and family as well as dia conservation status. Make we check di conservation information. How di birds dey spread according to dia conservation status?

> ✅ For di dataset, dem dey use some acronyms to describe conservation status. Dis acronyms dey come from di [IUCN Red List Categories](https://www.iucnredlist.org/), one organization wey dey catalog species' status.
> 
> - CR: Critically Endangered
> - EN: Endangered
> - EX: Extinct
> - LC: Least Concern
> - NT: Near Threatened
> - VU: Vulnerable

Put minimum wingspans together by conservation status, using the same bin boundaries. A stacked histogram dey add counts on top each other; an overlay dey draw transparent bars on top each other without adding their heights. Keep the original status codes, and match labels by name, no be by their incidental order.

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

![wingspan and conservation collation](../../../../../translated_images/pcm/wingspan-conservation-collation.4024e9aa6910866a.webp)

Di subset wey get 193 species get LC=179, NT=10, VU=3 and EN=1. Di raw counts mostly show di LC group; dem no prove say wingspan dey predict conservation status. Historical images show earlier versions; use di shared-bin labels and totals wey dey for di current code.

## Density plots

Wan **kernel density estimate (KDE)** dey draw one smooth estimate of how numeric values dey spread. The vertical axis na probability density, no be count: the area under a normalized curve na 1. This no get anything to do with bird population density, wey go need count of individual birds per unit area.

Use `geom_density()` to estimate how minimum wingspan dey distribute:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![density plot](../../../../../translated_images/pcm/density-plot.675ccf865b76c690.webp)

Di curve dey summarize di same observations for minimum wingspan wey di histogram show, but you no fit compare its height directly wit a count bar. Smoothing fit hide structure or extend pass valid measurement bounds. Now estimate di distribution of maximum body mass from its observations:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![bodymass density](../../../../../translated_images/pcm/bodymass-smooth.d31ce526d82b0a1f.webp)

Di **bandwidth** dey control smoothing. Wen e small `adjust` e go show more local differences; bigger value go smooth am more. No setting dey automatically more accurate:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![less smooth bodymass](../../../../../translated_images/pcm/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Read about di parameters wey dey available for dis type of plot and experiment!

Compare how body mass dey spread across biological order. Curve for each group get area of 1, so you dey compare their shapes, no be group sizes. Keep table wey show count beside the plot to show how much data dey support each curve:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Na groups wey get at least five observations wey differ, dem go get density curve. This teaching guard dey prevent fitting smooth curve to one observation; e no be statistical guarantee. Check small groups with points instead.
![bodymass per order](../../../../../translated_images/pcm/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Challenge

Find eksampul histogram wey dem use for anoda field. Wetin dem measure and plot, wetin each bin dey count, and how bin width dey affect the story? Chart wey complex pass no mean say e go useful pass.

## [Kuaiz afta leksha](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Review & Self Study

Yu don use `ggplot2` to compare numeric distributions. For more practice, explore `geom_density_2d()`, wey dey draw contour lines of estimated density for two numeric variables. Read [di documentation](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) and compare di contours with scatterplot of di same observations.

## Assignment

[Apply your skills](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->