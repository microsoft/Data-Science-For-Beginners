# Visualizing Relationships: All About Honey 🍯

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/pcm/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualizing Relationships - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

As we dey continue with our nature-focused examples, make we explore how honey production, number of colonies, yield, and price relate to one another using dataset wey come from the [United States Department of Agriculture](https://www.nass.usda.gov/About_NASS/index.php). Di rows dey describe states and years, no be different kinds of honey.

Di dataset get 626 state-we-report/yia observations from 1998–2012. E im columns dey show colony counts, yield per colony, total production, stocks, price per pound, and production value. No be every state dey show for every year.

You fit ask how production and price dey change inside one state, or compare yield per colony between states. The period dey overlap with reports of [colony collapse disorder](https://npic.orst.edu/envir/ccd.html), but this dataset no get direct measurements of that disorder, disease, or individual bee health.

## [Kwiz Bifo Lekchọ](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Use ggplot2 wey get `geom_point()` and `geom_line()` to check out [how statistics dey relate](https://ggplot2.tidyverse.org/). Start with each observation, then clearly summarize the values wey you need for one line wey show each year.

## Scatterplots

Use scatterplot to show how di price of honey don change year by year for each state. ggplot2, wit `ggplot` and `geom_point`, dey group di state data well and dey show data points for both categorical and numeric data. 

Make we start by importing the data:

Start R for dis lesson directory wit `ggplot2` wey don already install; see di [Guide for setting up and validating R](../README.md). Di 626 observations cover 44 states wey dey report from 1998–2012, and di coverage dey vary by year. Dem measure production in pounds, yield in pounds per colony, and prices in nominal USD per pound (wey no adjust for inflation). Dis historical dataset no fit establish wetin cause changes for bee health or describe current conditions.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

You go notice say di honey data get plenty interesting columns, like year and price per pound. Make we check dis data, grouped by U.S. state:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Create one basic scatterplot to show di relationship wey dey between di price per pound of honey and di U.S. state wey e come from. Make di `y` axis tall enough to show all di states:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![scatterplot 1](../../../../../translated_images/pcm/scatter1.86b8900674d88b26.webp)

Nau, map year go one continuous color scale to show wen dem record each observation:

> ✅ Learn about di ones wey eye dey see evenly [viridis scales](https://ggplot2.tidyverse.org/reference/scale_viridis.html), wey dem design make dem still useful for common types of problem wey make person no dey see color well.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![scatterplot 2](../../../../../translated_images/pcm/scatter2.4d1cbc693bad20e2.webp)

Check the actual values for one state instead of relying only on the colors. Arizona’s nominal price dey higher at the end of the period pass for the beginning, but e no dey increase every year. Keep the table beside the chart as an accessible way to get the exact values:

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


Anoda wey yu fit use encode year na dot size. Bigger dots mean later years, no be higher prices; horizontal position still dey show price. Keep the size legend so yu fit tell these encodings apart.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

You go see say di size of di dots dey increase small small.

![scatterplot 3](../../../../../translated_images/pcm/scatter3.722d21e6f20b3ea2.webp)

Ṣé àwọn mgbanwe na production fit help explain price patterns? Na question wey we suppose investigate, no be conclusion. These records alone no fit separate supply, demand, inflation, reporting changes, or environmental effects. Start by compare yearly summaries.

## Line charts

Question: Di price of honey per pound dey rise year by year? You fit see dis one well by creating one single line chart:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` na average of prices for states wey report, without giving any state extra weight; e no be weighted national price. `totalprod` plus `numcol` na totals for states wey dey report; `yieldpercol` na total production divided by total colonies. `geom_line()` dey connect these clear yearly summaries without smoothing them or adding a confidence band. An interval around state averages no go measure uncertainty about a national total.

Average price across states generally dey go up for the whole period, but e no go up every year. For example, e rise from about $1.37/lb for 2002 reach $1.49/lb for 2003, then e fall reach $1.28/lb for 2004. Number of states wey report am too change from 44 to 41 for 2004.

![line chart 1](../../../../../translated_images/pcm/line1.299b576fbb2a59e6.webp)

Reporting state production honey increase or decrease from 2002 reach 2003? Compare total for each year:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![line chart 2](../../../../../translated_images/pcm/line2.3b18fcda7176ceba.webp)

Production increase from 171,265,000 lb for 2002 reach 181,372,000 lb for 2003, and na 44 states report am for both years. Production and average price for each state both go up for that period; simple explanation say “less production mean higher price” no describe this comparison.

Dis comparison no show wetin cause the price change. Next, check the observations for each state to see the patterns wey the yearly totals dey hide.

## Facet grids

A **facet grid** dey repeat the same chart for separate panels for groups of observations (for here, one year for each panel). Use the same axis variables and scales make comparison easier. ggplot2 dey plot each state/observation for one year as one point; no join different states with a line, because dem no get any natural order along this axis.

Create one facet grid by using `facet_wrap` as di ggplot2 documentation recommend [ggplot2's documentation](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

For dis visualization, you fit compare di yield per colony and number of colonies year by year, side by side wit wrap set at 3 for di columns:

![facet grid](../../../../../translated_images/pcm/facet.491ad90d61c2a7cc.webp)

Luku for states wey get colony counts or yields wey high pass normal, and confirm any point wey catch eye wit di table. Panels wey look alike no prove say conditions no change.

## Dual-line Plots

One **line chart wey get two vertical axes** dey share one horizontal axis but e dey give each series im own vertical scale. R im `par()` and `plot()` dey let you compare total number of colonies with yield per colony, wey get different units. Check each line against im own axis wey get label:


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

![superimposed plots](../../../../../translated_images/pcm/dual-line.fc4665f360a54018.webp)

Dual axes dey use scales wey dem choose separately; where dem cross no mean say dem get equal values or say one cause the other. Try separate plots wey line up vertically as another option. The old images above come before the clearly stated totals and scatter facets: interpret the current code, the 1998–2012 period, and how coverage of reporting states dey change, no be bee health for today.

Go, bees, go!

🐝❤️

## 🚀 Challenge

For dis lesson, you don learn small about di different ways to use scatterplots and line grids, including facet grids. Try challenge yourself to create one facet grid using another dataset, maybe one wey you don use before for dis lessons. Note how long e dey take to create and how you go need to dey careful about how many grids you go draw wit dis techniques.

## [Quiz pós palestra](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Review & Self Study

Line plots fit dey simple or dey complex. Try read small for di [ggplot2 documentation](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) about di different ways you fit build dem. Try improve di line charts wey you don build for dis lesson wit other methods wey dey di docs.

## Assignment

[Dive enter the beehive](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->