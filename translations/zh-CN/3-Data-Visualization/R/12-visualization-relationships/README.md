# 关系可视化：关于蜂蜜的一切 🍯

|![ 图解笔记作者： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/zh-CN/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|关系可视化 - _图解笔记作者： [@nitya](https://twitter.com/nitya)_ |

继续探索以自然为主题的示例，使用一个源自以下机构的数据集，了解蜂蜜产量、蜂群数量、单群产量和价格之间的关系： [美国农业部](https://www.nass.usda.gov/About_NASS/index.php)。各行描述的是州和年份，而非蜂蜜品种。

该数据集包含 626 条报告州/年份观测记录，涵盖 1998–2012 年。各列记录蜂群数量、单群产量、总产量、库存、每磅价格和产值。并非每个州每年都有数据。

你可以探究某个州的产量和价格如何变化，或比较各州的单群产量。该时段与有关以下事件的报告时间重叠： [蜂群崩溃失调](https://npic.orst.edu/envir/ccd.html)，但此数据集不包含有关该失调、疾病或单只蜜蜂健康状况的直接指标。

## [课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/22)

使用 ggplot2 的 `geom_point()` 和 `geom_line()` 来探索 [统计关系](https://ggplot2.tidyverse.org/)。先查看单个观测值，然后明确汇总绘制年度折线所需的数值。

## 散点图

使用散点图展示每个州的蜂蜜价格逐年如何变化。ggplot2 使用 `ggplot` 和 `geom_point`可以方便地对各州数据分组，并同时显示分类数据和数值数据的数据点。 

先导入数据：

在本课目录中启动 R，并确保已安装 `ggplot2` ；请参阅 [R 设置与验证指南](../README.md)。这 626 条观测记录涵盖 1998–2012 年的 44 个报告州，各年份的数据覆盖范围有所不同。产量以磅为单位，单群产量以每群磅数为单位，价格以名义美元/磅为单位 (未经通胀调整)。这个历史数据集无法确定蜜蜂健康状况变化的成因，也无法描述当前状况。

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

你会发现蜂蜜数据中有几个有趣的列，包括年份和每磅价格。让我们按美国各州对这些数据进行分组并探索：

| 州 | 蜂群数 | 单群产量 | 总产量 | 库存   | 每磅价格 | 产值 | 年份 |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


创建一个基本散点图，展示蜂蜜每磅价格与其美国原产州之间的关系。将 `y` 轴设得足够高，以显示所有州：

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![散点图 1](../../../../../translated_images/zh-CN/scatter1.86b8900674d88b26.webp)

现在将年份映射到连续颜色刻度，以显示每条观测记录的时间：

> ✅ 了解感知均匀的 [viridis 颜色刻度](https://ggplot2.tidyverse.org/reference/scale_viridis.html)，这种色阶在常见的色觉缺陷情况下仍然易于辨认。

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![散点图 2](../../../../../translated_images/zh-CN/scatter2.4d1cbc693bad20e2.webp)

不要只依赖颜色，查看某个州的实际数值。亚利桑那州在该时段末期的名义价格高于期初，但并非每年都上涨。将表格与图表并列保留，以便以无障碍的方式查找确切数值：

| 州 | 蜂群数 | 单群产量 | 总产量 | 库存  | 每磅价格 | 产值 | 年份 |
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


另一种表示年份的方法是用点的大小。较大的点代表较晚的年份，而非较高的价格；横向位置仍表示价格。保留大小图例，以区分这些编码。

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

你可以看到点的大小逐渐增加。

![散点图 3](../../../../../translated_images/zh-CN/scatter3.722d21e6f20b3ea2.webp)

产量变化是否有助于解释价格模式？这是一个有待探究的问题，而非结论。仅凭这些记录，无法区分供给、需求、通胀、报告方式变化或环境因素的影响。先比较各年的汇总数据。

## 折线图

问题：蜂蜜每磅价格是否逐年明显上涨？最简单的发现方式是创建一张折线图：

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` 是报告州价格的未加权平均值，并非加权后的全国价格。 `totalprod` 和 `numcol` 是各报告州的总量； `yieldpercol` 是总产量除以蜂群总数。 `geom_line()` 连接这些明确汇总的年度数据，不进行平滑处理，也不添加置信带。州平均值周围的区间不能衡量全国总量的不确定性。

在整个时段内，各州平均价格总体呈上升趋势，但并非每年都上涨。例如，价格从 2002 年的约 $1.37/美元/磅，上涨到 $1.49/美元/磅，然后在 2004 年降至 $1.28/美元/磅。2004 年的报告州数量也从 44 个变为 41 个。

![折线图 1](../../../../../translated_images/zh-CN/line1.299b576fbb2a59e6.webp)

2002 年至 2003 年，各报告州的蜂蜜产量是增加还是减少？比较年度总量：

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![折线图 2](../../../../../translated_images/zh-CN/line2.3b18fcda7176ceba.webp)

产量从 2002 年的 171,265,000 磅增加到 2003 年的 181,372,000 磅，这两年均有 44 个报告州。在此期间，产量和各州平均价格都上涨了；简单地用“产量减少意味着价格上涨”来解释，并不适用于这一比较。

这项比较无法确定价格变化的原因。接下来，查看州级观测数据，了解年度总量掩盖了哪些模式。

## 分面网格

一个 <strong>分面网格</strong> 会针对不同观测组在单独面板中重复显示同一张图表 (此处每个面板对应一年)。使用相同的轴变量和刻度，便于进行比较。ggplot2 将每个州/年份观测值绘制为一个点；不要用线连接不同州的数据，因为这些州在此轴上没有自然顺序。

使用 `facet_wrap` 创建分面网格，这是 [ggplot2 文档](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

建议的做法

![在此可视化中，你可以并排比较各年每群产量和蜂群数量，并将列的 wrap 设置为 3：](../../../../../translated_images/zh-CN/facet.491ad90d61c2a7cc.webp)

分面网格

## 留意蜂群数量或单群产量异常高的州，并对照表格核实感兴趣的数据点。各面板看起来相似，并不能证明状况没有变化。

双折线图 <strong>双轴折线图</strong> 共用一个水平轴，但为每个数据系列设置独立的垂直刻度。R 的 `par()` 和 `plot()` 让你可以比较蜂群总数与单群产量，它们的单位不同。请根据各自标注的坐标轴读取每条线：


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

![叠加图](../../../../../translated_images/zh-CN/dual-line.fc4665f360a54018.webp)

双轴使用各自独立设定的刻度；两条线相交并不代表数值相等，也不意味着存在因果关系。也可以尝试改用垂直对齐的独立图表。上方的历史图片早于明确的总量数据和散点分面图：请根据当前代码、1998–2012 年的时段以及报告州覆盖范围的变化进行解读，而不要据此判断当今的蜜蜂健康状况。

加油，蜜蜂们!

🐝❤️

## 🚀 挑战

在本课中，你进一步了解了散点图和折线网格（包括分面网格）的其他用途。挑战一下自己，使用不同的数据集创建分面网格，也许可以选用之前课程中用过的数据集。留意创建它们需要多长时间，以及使用这些技术时需要谨慎决定绘制多少个网格。

## [课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## 复习与自学

折线图既可以很简单，也可以相当复杂。请阅读一些关于 [ggplot2 文档](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) 中各种绘制方式的内容。尝试使用文档中列出的其他方法，改进你在本课中创建的折线图。

## 作业

[深入蜂巢](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->