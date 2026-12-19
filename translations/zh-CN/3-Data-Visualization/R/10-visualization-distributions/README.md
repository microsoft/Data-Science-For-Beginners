# 可视化分布

|![概述分布和直方图的速写笔记](../../../../../translated_images/zh-CN/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| 可视化分布 - _速写笔记作者： [@nitya](https://twitter.com/nitya)_ |

在上一课中，你调查了可疑的翼展数值，并按长度比较了不同鸟类类别。现在，你将探索所列物种的测量值如何分布。可疑数值值得调查；离群值并不一定是错误。

## [课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## 探索鸟类数据集

深入了解数据的另一种方法是查看其分布，也就是数据沿某个轴的组织方式。例如，你可能想了解此数据集中明尼苏达州鸟类的最大翼展或最大体重的总体分布。 

在本课目录中启动 R，并确保已安装 `ggplot2` 。 (请参阅 [R 安装与验证指南](../README.md))。绘制体重直方图时请保留所有鸟类：第 09 课中仅筛选有翼展数据的条件不适用于体重。

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | 名称                         | 学名         | 类别              | 目        | 科   | 属       | 保护状态 | 最小体长 | 最大体长 | 最小体重 | 最大体重 | 最小翼展 | 最大翼展 |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | 黑腹树鸭 | Dendrocygna autumnalis | 鸭/雁/水禽 | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | 黄褐树鸭       | Dendrocygna bicolor    | 鸭/雁/水禽 | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | 雪雁                   | Anser caerulescens     | 鸭/雁/水禽 | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | 罗斯雁                 | Anser rossii           | 鸭/雁/水禽 | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | 大白额雁  | Anser albifrons        | 鸭/雁/水禽 | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

通常，你可以像上一课那样，通过散点图快速查看数据的分布情况：

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![各目最大体长](../../../../../translated_images/zh-CN/max-length-per-order.e5b283d952c78c12.webp)

每个点代表一个物种的最大体长（单位：厘米），并按生物学上的目分组。若想了解某个测量值的各个范围内有多少个物种，可以使用直方图。

## 使用直方图

一个 <strong>直方图</strong> 会将数值划分为称为 <strong>分箱</strong>, 的区间，然后统计每个区间中的观测值数量。与显示命名类别的条形图不同，直方图的横轴采用数值刻度。在 ggplot2 中， `geom_histogram()` 用于绘制这些条形。这里每行统计一个物种，而不是一只鸟。

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![整个数据集的分布](../../../../../translated_images/zh-CN/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

所列物种中，大多数最大体重低于 2,000 克。试试使用 30 个分箱而不是 10 个，看看更精细的细节。分箱的选择会改变图表的呈现方式，但不会改变底层观测值：

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![30 个分箱的分布](../../../../../translated_images/zh-CN/distribution-30bins.6a3921ea7a421bf7.webp)

总体分布呈 <strong>右偏</strong>: 状态：大多数观测值集中在较小数值一端，较大体重一侧则拖着长尾。若要研究较小的物种，可以选取一个子集——但要清楚说明筛选条件，因为新的图表不再代表所有物种。

筛选数据，仅保留最大体重超过 1 克且低于 60 克的鸟类，并绘制 40 个分箱的 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![筛选后直方图](../../../../../translated_images/zh-CN/filtered-histogram.6bf5d2bfd8253322.webp)

✅ 若要恢复全部 443 个物种，请使用 `data=birds` 而不是 `data=birds_filtered_1`。使用 `aes(x=MaxBodyMass)` 来选择相同的测量值。

还可以试着为直方图添加一些颜色和标签：

一个 <strong>二维直方图</strong> 会将两个数值轴划分为矩形分箱。每个矩形的颜色表示落入相应范围组合中的观测值数量。比较最大体重（克）与最大体长（厘米）：

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

颜色刻度表示物种数量，而非相关性的强弱。检查观测值聚集的位置，然后换用不同的分箱设置，确认明显的关系是否依然存在。

![二维图](../../../../../translated_images/zh-CN/2d-plot.c504786f439bd7eb.webp)

直方图通常很适合数值数据。如果你想根据文本数据查看分布，该怎么办？ 

## 探索数据集中的文本数据分布 

此数据集还包含有关鸟类类别、属、种和科以及保护状态的信息。让我们深入了解这些保护信息。根据保护状态，鸟类的分布情况如何？

> ✅ 数据集中使用了若干缩写来描述保护状态。这些缩写来自 [IUCN 濒危物种红色名录等级](https://www.iucnredlist.org/)，该组织对物种的状态进行编目。
> 
> - CR：极危
> - EN：濒危
> - EX：灭绝
> - LC：无危
> - NT：近危
> - VU：易危

按保护状态分组最小翼展，并使用统一的分箱边界。堆叠直方图会将计数垂直累加；叠加直方图则会将透明条形相互覆盖，而不累加高度。保留原有状态代码，并根据名称映射标签，不要依赖其偶然的排列顺序。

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

![翼展与保护状态汇总](../../../../../translated_images/zh-CN/wingspan-conservation-collation.4024e9aa6910866a.webp)

这个包含 193 个物种的子集中，LC=179、NT=10、VU=3、EN=1。原始计数主要反映 LC 组的情况；它们不能证明翼展能够预测保护状态。历史图像展示的是早期版本；请使用当前代码中的统一分箱标签和总数。

## 密度图

一种 **核密度估计 (（KDE）)** 会绘制数值分布的平滑估计曲线。其纵轴表示概率密度，而非计数：归一化曲线下的面积为 1。这与鸟类种群密度无关；后者需要统计单位面积内的鸟类个体数量。

使用 `geom_density()` 估计最小翼展的分布：

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![密度图](../../../../../translated_images/zh-CN/density-plot.675ccf865b76c690.webp)

这条曲线概括了与直方图相同的最小翼展观测值，但其高度不能直接与条形的计数相比。平滑处理可能会掩盖结构，或延伸到有效测量范围之外。现在根据观测值估计最大体重的分布：

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![体重密度图](../../../../../translated_images/zh-CN/bodymass-smooth.d31ce526d82b0a1f.webp)

“ <strong>带宽</strong> ” `adjust` 控制平滑程度。较小的值会显示更多局部变化；较大的值会带来更强的平滑效果。两种设置都不一定更准确：

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![较少平滑的体重分布](../../../../../translated_images/zh-CN/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ 阅读有关此类图表可用参数的资料并进行尝试!

按生物学上的目比较体重分布。每组曲线下面积均为 1，因此比较的是形状，而非各组大小。请在图表旁附上计数表，以展示每条曲线所依据的数据量：

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

只有至少包含五个不同观测值的组才会绘制密度曲线。这项教学中的保护措施可避免根据单个观测值拟合平滑曲线；但它并非统计学上的保证。对于较小的组，请改用点来查看。
![各目体重分布](../../../../../translated_images/zh-CN/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 挑战

找出其他领域中使用直方图的例子。图中绘制的是什么测量值？每个分箱统计的是什么？分箱宽度会如何影响所呈现的结论？图表更复杂，并不意味着它更有用。

## [课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## 复习与自学

你使用了 `ggplot2` 来比较数值分布。若要进一步练习，请探索 `geom_density_2d()`；它会绘制两个数值变量的估计密度等高线。阅读 [文档](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) ，并将等高线与相同观测值的散点图进行比较。

## 作业

[运用你的技能](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->