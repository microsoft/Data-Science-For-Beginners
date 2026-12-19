# 比例可视化

|![ 绘图笔记作者： [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-CN/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|比例可视化 - _绘图笔记作者： [@nitya](https://twitter.com/nitya)_ |

在本课中，你将可视化 <strong>比例</strong>: 类别计数除以观测总数。Agaricus/Lepiota 蘑菇数据集包含 8,124 个假设样本，每个样本有 23 列。行数并不代表不同物种的数量，也不是对其在自然界中丰度的估计。

这些样本仅用于学习数据分析，不能用来判断真实蘑菇是否可以安全食用。你将比较三种展示整体中各部分的方式：

- 饼图 🥧
- 环形图 🍩
- 华夫饼图 🧇

> 使用本课中的 Matplotlib 和 PyWaffle 示例来探索蘑菇数据集。微软的 [Charticulator 仓库](https://github.com/microsoft/charticulator) 已归档；其历史教程并非必修或持续维护的学习路径。

## [课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## 认识蘑菇 🍄

蘑菇非常有趣。让我们导入一个数据集来研究它们：

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

打印出了一张包含一些很适合分析的数据的表格：


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| 有毒 | 凸形    | 光滑      | 棕色     | 有伤痕 | 刺鼻 | 离生            | 紧密        | 窄    | 黑色      | 渐宽   | 等长      | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一个         | 垂生   | 黑色             | 分散  | 城市   |
| 可食用    | 凸形    | 光滑      | 黄色    | 有伤痕 | 杏仁味  | 离生            | 紧密        | 宽     | 黑色      | 渐宽   | 棒状       | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一个         | 垂生   | 棕色             | 众多   | 草地 |
| 可食用    | 钟形      | 光滑      | 白色     | 有伤痕 | 茴香味   | 离生            | 紧密        | 宽     | 棕色      | 渐宽   | 棒状       | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一个         | 垂生   | 棕色             | 众多   | 草甸 |
| 有毒 | 凸形    | 鳞片状       | 白色     | 有伤痕 | 刺鼻 | 离生            | 紧密        | 窄    | 棕色      | 渐宽   | 等长      | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一个         | 垂生   | 黑色             | 分散  | 城市   |

这些列使用文本描述类别。要绘制比例，只需统计每个类别中的行数；无需给类别名称随意分配数字。在课程使用的 pandas 2.3 教学配置中，这些文本列采用 `object` dtype (数据类型):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

输出如下：

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

较新版本的 pandas 也可能推断出专用的字符串 dtype，因此上面的列表可能有所不同。下面这个可选转换会将检测到的文本列转换为 pandas 的 `category` dtype；无论使用文本列还是分类列，计数步骤都适用。

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` 是按可食用/和有毒类别分组后的新汇总结果；中的原始行 `mushrooms` 仍然保留。 `count()` 统计每列中的非缺失条目数。这里这些计数相同，因为用于绘制这些图表的列没有缺失值。


| 类别 | 样本数 | 占 8,124 个样本的比例 |
| --- | ---: | ---: |
| 可食用 | 4,208 | 51.8% |
| 有毒 | 3,916 | 48.2% |

这个简洁的表格汇总了下文使用的计数。源数据中的 `population` 列包含“分散”等类别标签； `edibleclass['population']` 包含 <strong>非缺失条目的计数</strong>, 而不是实测的蘑菇种群数量。

如果按照表格中给出的顺序创建类别标签，就可以绘制饼图：

## 饼图!

饼 <strong>图</strong> 将圆形分成若干扇区，其大小与计数成正比。请使用互斥且合起来构成所述整体的类别。在图表旁保留计数表，这样读者就不必根据扇区角度估算数值。

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

瞧，这就是根据蘑菇的这两个类别展示数据比例的饼图。标签顺序尤其重要，因此请务必核对构建标签数组时所用的顺序!

![饼图](../../../../translated_images/zh-CN/pie1-wb.e201f2fcc3354131.webp)

## 环形图!

环形图是一种更具视觉趣味的饼图，中间有一个孔。让我们用这种方式查看数据。

看看蘑菇生长的各种栖息地：

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

这里是按栖息地对数据进行分组。列出了 7 种栖息地，因此将它们用作环形图的标签：

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![环形图](../../../../translated_images/zh-CN/donut-wb.be3c12a22712302b.webp)

这段代码在饼图中心叠加了一个白色圆形。调整 `0.40` 即可更改孔洞半径，而不会改变底层比例。对于七个类别，使用带标签的横向条形图通常比用扇区更容易比较。

可以通过多种方式调整环形图。尤其可以突出标签以提高可读性。详情请参阅 [文档](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

现在你已经学会如何对数据分组并将其显示为饼图或环形图，可以探索其他类型的图表。试试华夫饼图，它是以另一种方式探索数量的图表。

## 华夫饼图!

“华夫饼”图将比例显示为方格网。使用 [PyWaffle](https://pywaffle.readthedocs.io/) 课程 [共享环境中的](../../INSTALLATION.md)版本；请在打开笔记本前准备好它，而不要在分析单元格中安装软件包。

选择数据中的一部分进行分组：

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

先创建标签，再对数据分组，即可创建华夫饼图：

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

1,000 个方块中的每一个约代表 0.1% 的观测值。先对精确配额向下取整，再将剩余方块分配给小数余数最大的类别，可确保总数恰好为 1,000；每个类别与其精确比例的差异都小于一个方块。标签和颜色使用相同的类别索引，因此不会悄然错位。这些假设样本仅用于分析，绝不能作为判断蘑菇是否可食用的依据。

![华夫饼图](../../../../translated_images/zh-CN/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle 还支持使用其捆绑的 Font Awesome 资源中的图标；可用图标取决于安装版本。如果尝试使用图标，请保持其大小一致，并以文本提供计数或百分比，而不要只依赖颜色。

你已经练习了三种展示整体中各部分的方式。选择图表前，请确认类别之间没有重叠，而且计数总和等于所述总数。保留精确计数；如果精确比较比展示部分与整体的关系更重要，请使用条形图。

## 🚀 挑战

使用 Matplotlib 在饼图和条形图中比较相同类别的计数。保持类别标签和颜色一致，并说明哪种图表更容易比较较小的差异。

## [课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## 复习与自学

有时很难判断何时该使用饼图、环形图或华夫饼图。以下是一些关于这个主题的文章：

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

做些研究，进一步了解这个令人纠结的选择。

## 作业

[在 Excel 中试试看](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->