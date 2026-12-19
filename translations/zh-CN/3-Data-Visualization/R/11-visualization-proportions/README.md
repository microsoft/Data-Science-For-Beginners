# 可视化比例

|![ 素描笔记作者： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/zh-CN/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|可视化比例 - _素描笔记作者： [@nitya](https://twitter.com/nitya)_ |

在本课中，你将可视化 <strong>比例</strong>: 各类别的计数除以观测总数。Agaricus/Lepiota 蘑菇数据集包含 8,124 个假设样本，共有 23 列。行数并不代表不同物种的数量，也不是对其在自然界中丰度的估计。

这些样本用于学习数据分析，并非用于判断现实中的蘑菇是否安全可食用。你将比较三种展示整体各部分的方法：

- 饼图 🥧
- 环形图 🍩
- 华夫图 🧇

> 💡 使用本课中的 ggplot2 示例来探索蘑菇数据集。Microsoft 的 [Charticulator 仓库](https://github.com/microsoft/charticulator) 已归档；其历史教程并非必修或仍在维护的学习路径。

## [课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## 认识蘑菇 🍄

在本课目录中启动 R，并使用 `ggplot2` 和 `dplyr` 已安装；请参阅 [R 安装与验证指南](../README.md)。这些假设的蘑菇样本用于学习分析，而不是安全鉴别或判断是否可食用。现在来导入数据：

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

打印出一张包含许多有用分析数据的表：


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
这些列用文本描述类别。要绘制比例图，只需统计每个类别中的行数；无需为类别名称随意指定数字。 `names()` 列出列名，而不是它们的数据类型。默认情况下， `read.csv()` 会将列名中的连字符改成点，因此代码使用 `cap.color` 而不是 `cap-color`:

```r
names(mushrooms)
```

输出为：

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

按 `class` 列分组，然后使用 `n()` 统计每组中的样本数：

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


打印新的汇总表 `grouped`；原始行仍保留在 `mushrooms` 中：

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



如果按照表格中列出的顺序创建类别标签，就可以绘制饼图。 

## 饼图!

一张 <strong>饼图</strong> 将圆形分成与计数成比例的扇区。两个类别构成由 8,124 个样本组成的整体：51.8% 可食用，48.2% 有毒。请将表格与图表放在一起，避免读者只能根据扇区角度估算数值。

```r
pie(grouped$count,grouped$class, main="Edible?")
```

瞧，这张饼图展示了这两类蘑菇数据所占的比例。确保标签顺序正确非常重要，尤其是在这里，因此请务必核实标签数组的构建顺序!

![饼图](../../../../../translated_images/zh-CN/pie1-wb.685df063673751f4.webp)

## 环形图!

环形图是一种更具视觉吸引力的饼图，中间有一个空洞。让我们用这种方法查看数据。

看看蘑菇生长的各种栖息地：

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

输出为：

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


这里按栖息地对数据进行分组。表中列出了 7 种栖息地，因此将它们用作环形图的标签：

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![环形图](../../../../../translated_images/zh-CN/donut-wb.34e6fb275da9d834.webp)

这段代码只使用 ggplot2：堆叠柱形图在极坐标中变成了圆环。标签和计数都来自同一个栖息地列。

对于七个类别，带标签的水平条形图通常比扇区更容易比较。无论使用哪种图表，都应保留栖息地计数表，以便读者无需依赖颜色也能查看具体数值。

现在你已经学会了如何对数据分组，并将其绘制为饼图或环形图，可以继续探索其他图表类型。试试华夫图，它是探索数量的另一种方式。

## 华夫图!

华夫图用方格网格展示比例。我们可以使用已加载的 ggplot2 来构建，无需在分析过程中安装其他软件包。

选择数据中的一个部分进行分组：

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

先创建标签，再对数据分组，即可绘制华夫图：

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

最大余数法先分配整数块，再将剩余方块分配给小数部分最大的类别。1,000 个方块总计为 100%；每个类别与其精确占比的差异小于一个方块。颜色名称与类别对应，而不是依据假定的排序。

![华夫图](../../../../../translated_images/zh-CN/waffle.aaa75c5337735a6e.webp)

你已经练习了三种展示整体各部分的方法。在选择图表前，请确认类别之间没有重叠，且计数之和等于给定总数。保留精确计数；如果精确比较比展示部分与整体的关系更重要，应使用条形图。

## 🚀 挑战

使用 ggplot2，在饼图和条形图中比较相同类别的计数。保持类别标签和颜色一致，并说明哪种图表更便于比较细微差异。

## [课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## 复习与自学

有时并不容易判断该使用饼图、环形图还是华夫图。以下是一些关于这一主题的文章：

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

请自行查找更多资料，了解这个令人纠结的选择。

## 作业

[在 Excel 中试一试](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->