# 可视化分布

|![ 绘图笔记作者 [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-CN/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| 可视化分布 - _绘图笔记作者 [@nitya](https://twitter.com/nitya)_ |

在上一课中，你调查了可疑的翼展数值，并按长度比较了不同鸟类类别。本课将探索所列物种的测量值分布情况。可疑数值值得调查；离群值并不一定是错误。

## [课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## 探索鸟类数据集

深入了解数据的另一种方法是观察其分布，也就是数据沿某个轴的组织方式。例如，你可能想了解这个数据集中明尼苏达州鸟类的最大翼展或最大体重的大致分布情况。 

让我们来了解这个数据集中的一些数据分布情况。在本课文件夹根目录的 _notebook.ipynb_ 文件中，导入 Pandas、Matplotlib 和你的数据：

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | 名称                         | 学名         | 类别              | 目        | 科   | 属       | 保护状况 | 最小体长 | 最大体长 | 最小体重 | 最大体重 | 最小翼展 | 最大翼展 |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | 黑腹树鸭 | Dendrocygna autumnalis | 鸭类/雁类/水禽 | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | 棕树鸭       | Dendrocygna bicolor    | 鸭类/雁类/水禽 | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | 雪雁                   | Anser caerulescens     | 鸭类/雁类/水禽 | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | 罗斯雁                 | Anser rossii           | 鸭类/雁类/水禽 | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | 大白额雁  | Anser albifrons        | 鸭类/雁类/水禽 | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


通常，你可以像上一课那样，通过散点图快速查看数据的分布情况：

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![按目划分的最大体长](../../../../translated_images/zh-CN/scatter-wb.9d98b0ed7f0388af.webp)

每个点代表一个物种的最大体长，单位为厘米，并按生物学分类中的目分组。若要查看每个测量值区间包含多少个物种，可以使用直方图。

## 使用直方图

直方图 <strong>直方图</strong> 将数值划分为称为 <strong>组距</strong>, 的区间，然后统计每个区间中的观测值数量。与显示命名类别的条形图不同，直方图的横轴采用数值刻度。这里， `kind='hist'` 绘制最大体重的直方图；每行统计一个物种，而不是一只鸟。

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![整个数据集的分布](../../../../translated_images/zh-CN/dist1-wb.0d0cac82e2974fbb.webp)

所列大多数物种的最大体重低于 2,000 克。试试使用 30 个组距，而不是 10 个，以查看更细致的情况。组距的选择会改变图表的呈现方式，但不会改变底层观测值：

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![使用较大组距参数的整个数据集分布](../../../../translated_images/zh-CN/dist2-wb.2c0a7a3499b2fbf5.webp)

整体分布呈 <strong>右偏</strong>: 大多数观测值集中在较低端，较大的体重方向上则拖着长尾。若要研究体型较小的物种，可以筛选一个子集——但要清楚说明筛选条件，因为新图表不再代表所有物种。

选择最大体重大于 1 克且小于 60 克的物种，并使用 40 个组距：

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![筛选后的直方图](../../../../translated_images/zh-CN/dist3-wb.64b88db7f9780200.webp)

✅ 若要恢复完整分布，请绘制 `birds['MaxBodyMass']` 而不是 `filteredBirds['MaxBodyMass']`。选择列和筛选行是两种不同的操作。

你还可以尝试为直方图添加一些漂亮的颜色和标签：

二维 <strong>二维直方图</strong> 将两个数值轴划分为矩形区间。每个矩形的颜色表示落在对应两个区间内的观测值数量。比较以克为单位的最大体重和以厘米为单位的最大体长：

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

颜色条表示物种数量，而不是相关性的强弱。观察数据聚集的位置，然后检查在改变组距选择后，表面上的关系是否仍然存在。

![二维图](../../../../translated_images/zh-CN/2D-wb.ae22fdd33936507a.webp)

直方图通常很适合数值数据。如果你需要根据文本数据查看分布情况，该怎么办？ 

## 使用文本数据探索数据集中的分布 

该数据集还包含鸟类类别、属、种、科以及保护状况等信息。让我们深入了解这些保护信息。按保护状况划分，鸟类的分布情况如何？

> ✅ 数据集中使用了几个缩写来描述保护状况。这些缩写来自 [IUCN 红色名录类别](https://www.iucnredlist.org/)，该组织负责记录物种的保护状况。
> 
> - CR：极危
> - EN：濒危
> - EX：灭绝
> - LC：无危
> - NT：近危
> - VU：易危

按保护状况对最小翼展数值分组。所有组都使用相同的组距边界，以便比较数量。这里我们将数量 <strong>堆叠</strong> 起来：柱子的总高度统计该组距中的所有物种。相比之下， <strong>叠加</strong>, 则会将透明柱形彼此覆盖，而不会将它们的高度相加。纵轴表示数量，不是翼展或体重。

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![翼展与保护状况汇总图](../../../../translated_images/zh-CN/histogram-conservation-wb.3c40450eb072c14d.webp)

筛选后的样本包含 179 个 LC、10 个 NT、3 个 VU 和 1 个 EN 物种；EX 和 CR 没有观测值。因此，原始数量主要反映 LC 组的情况，并不能证明翼展可以预测保护状况。得出结论前，请比较比例或尝试其他筛选条件。上方的历史示例早于使用统一组距的堆叠版本；你现在的图表应包含代码中指定的标签和数量。

## 密度图

核 **核密度估计 (KDE)** 绘制数值分布的平滑估计曲线。纵轴表示概率密度，而不是数量：归一化曲线下方的面积为 1。这与鸟类种群密度无关；后者需要统计单位面积内的鸟只数量。

要使用密度图，请先熟悉一个新的绘图库： [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

加载 Seaborn 后，试试绘制一个基本的密度图：

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![密度图](../../../../translated_images/zh-CN/density1.8801043bd4af2567.webp)

该曲线概括了与直方图相同的最小翼展数值，但曲线高度不能直接与柱形的数量相比较。正如 [Seaborn 文档](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) 所述，平滑处理可能会掩盖数据结构，或使曲线延伸到有效范围之外。异常观测值值得调查，但不应因此自动将其删除。

现在估计最大体重的分布。这是根据原始观测值估计密度，并不是对已有直方图的柱高进行平滑：

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![较平滑的体重曲线](../../../../translated_images/zh-CN/density2.8e7647257060ff54.webp)

带宽 **控制平滑程度。较小的** 带宽 `bw_adjust` 会显示更多局部变化；较大的值会使曲线更平滑。两种设置都不一定更准确：

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![较不平滑的体重曲线](../../../../translated_images/zh-CN/density3.84ae27da82f31e6b.webp)

✅ 阅读有关此类图表可用参数的介绍并进行尝试!

按生物学分类中的目比较体重分布。使用 `common_norm=False`时，每组曲线下方的面积都是 1，因此比较的是形状，而非组的大小。请在图旁保留数量表，以显示每条曲线背后的数据量：

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![按目划分的体重](../../../../translated_images/zh-CN/density4.e9d6c033f15c500f.webp)

你也可以比较两个变量。核密度估计 (KDE) 需要足够多且有变化的观测值。保留所有物种作为散点，但只对观测值不少于五个且协方差矩阵非奇异的组估计密度； (两个方向上的变化)。此教学用检查条件并不能保证统计结果可靠。

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![多组密度叠加图](../../../../translated_images/zh-CN/multi.56548caa9eae8d0f.webp)

三个易危物种和一个濒危物种仍以散点显示，而不是不可靠的密度等高线。解读表面上的分组情况前，请先研究更大的样本是否足以支持这一结论。

## 🚀 挑战

找出其他领域中使用直方图的例子。图中绘制的是什么测量值？每个组距统计什么？组距宽度会如何影响呈现的信息？图表更复杂并不意味着它一定更有用。

## [课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## 复习与自主学习

在本课中，你使用了 Matplotlib，并开始使用 Seaborn 绘制更复杂的图表。请查阅 `kdeplot` Seaborn 中的“一维或多维连续概率密度曲线”。阅读 [文档](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) 以了解其工作原理。

## 作业

[应用你的技能](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->