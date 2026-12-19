# Visualizing Relationships: All About Honey 🍯

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/en/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualizing Relationships - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

Continuing our nature-focused examples, explore relationships between honey production, colony counts, yield, and price using a dataset derived from the [United States Department of Agriculture](https://www.nass.usda.gov/About_NASS/index.php). The rows describe states and years, not varieties of honey.

The dataset contains 626 reporting-state/year observations from 1998–2012. Its columns record colony counts, yield per colony, total production, stocks, price per pound, and production value. Not every state appears in every year.

You can ask how production and price vary within a state, or compare yield per colony between states. The period overlaps reports of [colony collapse disorder](https://npic.orst.edu/envir/ccd.html), but this dataset contains no direct measures of that disorder, disease, or individual bee health.

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Use ggplot2's `geom_point()` and `geom_line()` to explore [statistical relationships](https://ggplot2.tidyverse.org/). Start with individual observations, then explicitly summarize the values needed for a yearly line.

## Scatterplots

Use a scatterplot to show how the price of honey has evolved, year over year, per state. ggplot2, using `ggplot` and `geom_point`, conveniently groups the state data and displays data points for both categorical and numeric data. 

Let's start by importing the data:

Start R in this lesson directory with `ggplot2` already installed; see the [R setup and validation guide](../README.md). The 626 observations cover 44 reporting states in 1998–2012, with varying coverage by year. Production is measured in pounds, yield in pounds per colony, and prices in nominal USD per pound (not inflation-adjusted). This historical dataset cannot establish causes of bee-health changes or describe current conditions.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

You notice that the honey data has several interesting columns, including year and price per pound. Let's explore this data, grouped by U.S. state:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Create a basic scatterplot to show the relationship between the price per pound of honey and its U.S. state of origin. Make the `y` axis tall enough to display all the states:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![scatterplot 1](../../../../../translated_images/en/scatter1.86b8900674d88b26.webp)

Now map year to a continuous color scale to show when each observation was recorded:

> ✅ Learn about the perceptually uniform [viridis scales](https://ggplot2.tidyverse.org/reference/scale_viridis.html), designed to remain useful with common forms of color-vision deficiency.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![scatterplot 2](../../../../../translated_images/en/scatter2.4d1cbc693bad20e2.webp)

Check a state's actual values rather than relying only on the colors. Arizona's nominal price is higher at the end of the period than at the start, but it does not increase every year. Keep the table alongside the chart as an accessible way to recover exact values:

| state | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Another way to encode year is dot size. Larger dots represent later years, not higher prices; horizontal position still shows price. Keep the size legend to distinguish these encodings.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

You can see the size of the dots gradually increasing.

![scatterplot 3](../../../../../translated_images/en/scatter3.722d21e6f20b3ea2.webp)

Could changes in production help explain price patterns? This is a question to investigate, not a conclusion. These records alone cannot separate supply, demand, inflation, reporting changes, or environmental effects. Start by comparing yearly summaries.

## Line charts

Question: Is there a clear rise in price of honey per pound year over year? You can most easily discover that by creating a single line chart:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` is the unweighted mean of reporting-state prices, not a weighted national price. `totalprod` and `numcol` are reporting-state totals; `yieldpercol` is total production divided by total colonies. `geom_line()` connects these explicit yearly summaries without smoothing or a confidence band. An interval around state means would not measure uncertainty about a national total.

The mean state price generally rises over the full period, but not every year. For example, it rises from about $1.37/lb in 2002 to $1.49/lb in 2003, then falls to $1.28/lb in 2004. The number of reporting states also changes from 44 to 41 in 2004.

![line chart 1](../../../../../translated_images/en/line1.299b576fbb2a59e6.webp)

Did reporting-state honey production increase or decrease from 2002 to 2003? Compare the yearly totals:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![line chart 2](../../../../../translated_images/en/line2.3b18fcda7176ceba.webp)

Production increases from 171,265,000 lb in 2002 to 181,372,000 lb in 2003, with 44 reporting states in both years. Both production and mean state price rose over that interval; a simple “less production means a higher price” explanation does not describe this comparison.

This comparison does not identify the cause of the price change. Next, inspect the state-level observations to see which patterns are hidden by the yearly totals.

## Facet grids

A **facet grid** repeats the same chart in separate panels for groups of observations (here, one year per panel). Use the same axis variables and scales to make comparisons easier. ggplot2 plots each state/year observation as a point; do not join different states with a line, because they have no natural ordering along this axis.

Create a facet grid by using `facet_wrap` as recommended by [ggplot2's documentation](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

In this visualization, you can compare the yield per colony and number of colonies year over year, side by side with a wrap set at 3 for the columns:

![facet grid](../../../../../translated_images/en/facet.491ad90d61c2a7cc.webp)

Look for states with unusually high colony counts or yields, and verify any point of interest against the table. Similar-looking panels do not prove that conditions were unchanged.

## Dual-line Plots

A **dual-axis line chart** shares one horizontal axis but gives each series a separate vertical scale. R's `par()` and `plot()` let you compare total colony counts with yield per colony, which have different units. Read each line against its own labeled axis:


```r
old_par <- par(mar=c(5, 4, 4, 4) + 0.3)
plot(annual$year, annual$numcol, col="blue", type="l",
     xlab="Year", ylab="Reporting-state colonies")
par(new=TRUE)
plot(annual$year, annual$yieldpercol, col="red", type="l",
     axes=FALSE, xlab="", ylab="")
axis(side=4, at=pretty(range(annual$yieldpercol)))
mtext("Colony-weighted yield (lb)", side=4, line=3)
legend("topright", c("Total colonies", "Weighted yield"), col=c("blue", "red"), lty=1)
par(old_par)
```

![superimposed plots](../../../../../translated_images/en/dual-line.fc4665f360a54018.webp)

Dual axes use independently chosen scales; their crossings do not imply equal values or causation. Try vertically aligned separate plots as an alternative. Historical images above predate the explicit totals and scatter facets: interpret the current code, the 1998–2012 period and changing reporting-state coverage, not today's bee health.

Go, bees, go!

🐝❤️

## 🚀 Challenge

In this lesson, you learned a bit more about other uses of scatterplots and line grids, including facet grids. Challenge yourself to create a facet grid using a different dataset, maybe one you used prior to these lessons. Note how long they take to create and how you need to be careful about how many grids you need to draw using these techniques.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Review & Self Study

Line plots can be simple or quite complex. Do a bit of reading in the [ggplot2 documentation](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) on the various ways you can build them. Try to enhance the line charts you built in this lesson with other methods listed in the docs.

## Assignment

[Dive into the beehive](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->