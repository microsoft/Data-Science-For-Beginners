# 数量可视化

|![总结数量可视化方法的速写笔记](../../../../../translated_images/zh-CN/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| 数量可视化 - _速写笔记作者： [@nitya](https://twitter.com/nitya)_ |

在本课中，你将使用 R 比较明尼苏达州鸟类物种数据集中的测量值并统计类别数量。443 行数据分别描述一个物种，而不是单只鸟或种群调查。你还将调查可疑的测量值，而不是假定经过整理的数据集毫无错误。

## [课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## 使用 ggplot2 观察翼展

一个非常出色的库，可以创建各种简单而精致的绘图和图表，它就是 [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html)。总体而言，使用这些库绘制数据的过程包括：确定要处理的数据框部分，对数据进行必要的转换，指定 x 轴和 y 轴的值，决定要展示哪种图表，然后绘制图表。

`ggplot2` 遵循 [图形语法](https://en.wikipedia.org/wiki/Ggplot2)：一种将图表描述为数据、视觉映射和图层的方法。 <strong>美学映射</strong> 将一列数据与某种视觉属性关联起来，例如水平位置或颜色。 <strong>几何对象</strong> 指定要绘制的标记，例如点、线或条形。

> ✅ 图表 = 数据 + 美学映射 + 几何对象
>
> - 数据指数据集
> - 美学映射表示要研究的变量 (x 和 y 变量)
> - 几何对象指图表类型 (折线图、条形图等)

选择最合适的几何对象 (图表类型) 应根据你的数据以及你想通过图表讲述的内容来选择。 

> - 分析随时间变化的趋势：折线图
> - 比较类别的值：条形图或柱形图
> - 展示各部分与整体的关系：饼图
> - 展示数值分布：直方图或箱线图
> - 展示两个测量值之间的关系：散点图

✅ 你也可以查看这份关于 ggplot2 的说明性 [速查表](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) 。

## 绘制鸟类翼展折线图

将本课目录设为工作目录，打开 R 控制台并导入数据集。开始之前，请使用 `ggplot2` 和 `dplyr` 通过所在机构批准的软件包源准备好 R。本示例不会安装软件包；请参阅 [R 验证说明](../README.md).
> 注意：数据集存储在此仓库的根目录下的 `/data` 文件夹中。

让我们导入数据集并查看前几行。R 的 `head()` 默认显示六行；下表摘录了其中五行。

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

数据开头既有文本，也有数字：

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

让我们绘制最大翼展值。长度和翼展以厘米计 (厘米)，体重以克计 (克)，下面将调查可疑的数值。

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

这里，加载已经安装的 `ggplot2` 软件包，并使用 `library("ggplot2")`. `ggplot()` 指定数据集和坐标轴变量； `geom_line()` 添加一条线。鸟类名称不是时间序列，因此这条折线只是对数值的探索，并不代表趋势。

![最大翼展-折线图](../../../../../translated_images/zh-CN/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

你马上注意到了什么？似乎至少有一个离群值——翼展相当惊人! 翼展超过 2000 厘米，也就是超过 20 米——明尼苏达州有翼手龙出没吗？让我们来调查一下。

你可以在 Excel 中对测量值排序，找出这些异常值。这里继续直接在图表中调查；在核对来源和单位之前，不要更正这些值。

为 x 轴添加标签，显示涉及的是哪些鸟类：

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

我们在 `theme` 中指定角度，并在 `xlab()` 和 `ylab()` 中分别指定 x 轴和 y 轴标签。 `ggtitle()` 为图表命名/图表。

![最大翼展-改进折线图](../../../../../translated_images/zh-CN/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

即使将标签旋转 45 度，数量仍然太多，难以阅读。我们试试另一种方法：只标注离群值，并将标签放在图表内部。你可以使用散点图，为标签腾出更多空间：

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

这里发生了什么？你使用了 `geom_point()` 函数来绘制散点。借此，你为那些具有其 `MaxWingspan > 500` 的鸟类添加了标签，并隐藏了 x 轴标签以减少杂乱。 

你发现了什么？

![最大翼展-散点图](../../../../../translated_images/zh-CN/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## 筛选数据

白头海雕和草原隼的记录翼展异常大。 <strong>离群值</strong> 是指远离大多数其他值的数值；它可能反映单位不匹配、记录错误，也可能是真实观察结果。仅凭图表无法判断是哪一种情况。创建一个仅包含翼展小于 500 厘米的数据框，以便比较其余数值：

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

我们为这张翼展图创建了一个单独的数据框 `birds_filtered` 。计数和其他测量值仍应使用原始 `birds` 数据：可疑的翼展并不会使鸟类的类别或体重数据失效。更正或删除观察值之前，请对照来源调查单位。

![最大翼展-改进散点图](../../../../../translated_images/zh-CN/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

现在其余翼展更容易比较了，我们回到完整数据集，探讨其他问题。

虽然折线图和散点图可以展示数据值及其分布，但我们还想思考这个数据集中固有的数值。你可以创建可视化图表，回答以下关于数量的问题：

> - 每个鸟类类别中列出了多少个物种？
> - 每种记录的保护状态下列出了多少个物种？
> - 每个属或目中列出了多少个物种 (生物分类群)?

## 探索条形图

需要展示数据分组时，条形图很实用。让我们探索数据集中的鸟类类别，看看按数量计算哪类最常见。
让我们统计原始数据集中的物种数量。不要把长度、体重和翼展堆叠在一起：它们的单位不同，不能有意义地相加。

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

这个 [dplyr `count()` 函数](https://dplyr.tidyverse.org/reference/count.html) 会为每个类别返回一行。 `geom_col()` 利用这些计数作为条形高度。它们的总和为全部 443 个物种。

类别名称挤满了横轴。我们可以在不改变计数的情况下，让它们更容易阅读。

类别很多，因此将标签放在纵轴上，并使用水平条形：

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` 统计每个类别的行数，而 `sort = TRUE` 按计数从大到小排序。设置因子水平可以让图表保留这一类别顺序。 `coord_flip()` 交换坐标轴，生成水平条形。

![类别-长度](../../../../../translated_images/zh-CN/category-length.7e34c296690e85d6.webp)

鸭类、/雁类和/水禽类别列出的物种最多：45 个。这并不意味着它在明尼苏达州个体鸟类数量最多；该数据集并未衡量鸟类丰度。将 `birds_count` 作为表格与图表一同展示，这样读者无需依赖图像就能查到确切数值。

✅ 尝试对该数据集进行其他计数。有什么结果让你感到意外吗？

## 比较数据

你可以通过创建新的坐标轴，尝试比较不同的数据分组。试着根据鸟类类别比较 MaxLength：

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

我们对原始 `birds` 数据按 `Category`进行汇总：每个类别中最大的最大长度和最小的最小长度，单位为厘米。这两个极值可能属于不同物种；它们并不是某一只鸟的长度范围。

![数据比较](../../../../../translated_images/zh-CN/comparingdata.f486a450d61c7ca5.webp)

将这些数值与你对这些鸟类的预期进行比较，但在接受结果之前请先查看表格。图表看起来合理，并不能证明底层测量值正确。

你可以通过叠加数据，让条形图可视化得更有意思。让我们在某个鸟类类别上叠加最小长度和最大长度：

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![叠加的数值](../../../../../translated_images/zh-CN/superimposed-values.5363f0705a1da416.webp)

蓝色条形表示该类别记录的最大长度，橙色表示记录的最小长度。这些条形是叠加的，不是相加的。请在表格中列出这些值并说明颜色的含义，避免读者只能自行猜测两种条形代表什么。

## 🚀 挑战

这个鸟类数据集提供了大量关于特定生态系统中不同鸟类的信息。上网搜索，看看能否找到其他与鸟类有关的数据集。练习绘制这些鸟类相关的图表，发现一些你以前不知道的事实。

## [课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## 复习与自学

你已经使用 `ggplot2` 来可视化数量。作为选做练习，可以探索另一个可视化库，例如 [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) 或 [Plotly](https://github.com/plotly/plotly.R#readme)，并比较它们呈现相同数据的方式。

## 作业

[折线图、散点图和条形图](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->