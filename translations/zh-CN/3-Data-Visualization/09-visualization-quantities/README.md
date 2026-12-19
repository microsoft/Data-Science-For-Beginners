# 可视化数量

|![ 速写笔记绘制者 [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-CN/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| 可视化数量 - _速写笔记绘制者 [@nitya](https://twitter.com/nitya)_ |

在本课中，你将使用 Python 比较测量值，并统计明尼苏达州鸟类物种数据集中的类别数量。443 行数据中的每一行描述的是一个物种，而非单只鸟或种群调查。你还将调查可疑的测量值，而不是假设经过整理的数据集没有错误。

## [课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## 使用 Matplotlib 观察翼展

要创建各种简单或复杂的绘图和图表，一个非常出色的库是 [Matplotlib](https://matplotlib.org/stable/index.html)。一般而言，使用这些库绘制数据的流程包括：确定要处理的数据框部分，对数据执行必要的转换，指定 x 轴和 y 轴的值，决定要显示哪种图表，然后显示图表。Matplotlib 提供了种类繁多的可视化方式，但本课将重点介绍最适合展示数量的图表：折线图、散点图和条形图。

> ✅ 选择最适合数据结构和你想讲述的内容的图表。 
>
> - 分析随时间变化的趋势：折线图
> - 比较类别值：条形图或柱形图
> - 展示各部分与整体的关系：饼图
> - 展示数值分布：直方图或箱线图
> - 展示两个测量值之间的关系：散点图

如果你有一个数据集，并想了解其中包含多少某项内容，首先要做的事情之一就是检查它的值。 

✅ Matplotlib 有非常实用的“速查表” [可供参考](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## 绘制鸟类翼展值的折线图

打开 `notebook.ipynb` 本课文件夹根目录中的文件，并添加一个单元格。

> 注意：数据存储在此仓库根目录下的 `/data` 文件夹中。

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

这些数据包含文本和数字：


|      | 名称                         | 科学名称         | 类别              | 目        | 科   | 属       | 保护状态 | 最小长度 | 最大长度 | 最小体重 | 最大体重 | 最小翼展 | 最大翼展 |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | 黑腹树鸭 | Dendrocygna autumnalis | 鸭类/雁类/水禽 | 雁形目 | 鸭科 | 树鸭属 | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | 黄褐树鸭       | Dendrocygna bicolor    | 鸭类/雁类/水禽 | 雁形目 | 鸭科 | 树鸭属 | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | 雪雁                   | Anser caerulescens     | 鸭类/雁类/水禽 | 雁形目 | 鸭科 | 雁属       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | 罗斯雁                 | Anser rossii           | 鸭类/雁类/水禽 | 雁形目 | 鸭科 | 雁属       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | 大白额雁  | Anser albifrons        | 鸭类/雁类/水禽 | 雁形目 | 鸭科 | 雁属       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

让我们绘制最大翼展值。这条折线按数据集中的行顺序连接各行，而非按时间顺序连接：这些连接线段只是绘图演示，并不代表趋势。长度和翼展均按厘米处理 (厘米)，体重按克处理 (克)，下文将调查可疑值。

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![最大翼展](../../../../translated_images/zh-CN/max-wingspan-02.e79fd847b2640b89.webp)

你立刻注意到了什么？似乎至少有一个异常值——翼展相当惊人! 2300 厘米的翼展相当于 23 米——明尼苏达州有翼手龙出没吗？让我们调查一下。

你可以在 Excel 中对测量值排序，以找到这些异常值。这里我们继续直接在图表中调查它们；未经检查数据来源和单位，不要擅自更正。

为 x 轴添加标签，显示涉及的是哪些鸟类：

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![带标签的翼展](../../../../translated_images/zh-CN/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

即使将标签旋转 45 度，也还是太多而无法阅读。我们试试另一种策略：只标记异常值，并将标签放在图表内部。你可以使用散点图来腾出更多标注空间：

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

这是怎么回事？你使用了 `tick_params` 来隐藏底部标签，然后遍历鸟类数据集。绘图时使用 `bo`绘制小的蓝色圆点；对于最大翼展超过 500 的鸟类，你会在圆点旁显示其标签。你还稍微调整了标签在 y 轴方向的位置 (`y * (1 - 0.05)`) 并用鸟类名称作为标签。

你发现了什么？

![异常值](../../../../translated_images/zh-CN/labeled-wingspan-02.6110e2d2401cd523.webp)

## 筛选数据

白头海雕和草原隼记录的翼展异常大。 <strong>异常值</strong> 是指远离大多数其他值的数值；它可能反映单位不一致、记录错误，也可能是真实观测结果。单凭图表无法判断是哪一种情况。为了进行比较，绘制一张暂时排除这两个物种的图：

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

此图暂时排除了两个可疑的翼展值；这不会更改 `birds`。更正测量值前，请根据数据来源核实单位。统计数量和长度时仍应保留所有鸟类，因为这些数据不依赖翼展。

![翼展散点图](../../../../translated_images/zh-CN/scatterplot-wingspan-02.1c33790094ce36a7.webp)

现在剩余的翼展更容易比较了，可以回到完整数据集，探讨其他问题。

虽然折线图和散点图可以展示数据值及其分布，但我们还想了解这个数据集本身包含的数量。你可以创建可视化图表来回答以下数量问题：

> - 列出的物种中，每种鸟类类别分别有多少个？
> - 列出的物种中，每种记录的保护状态分别有多少个？
> - 列出的物种中，每个属或目分别有多少个 (生物分类群)?

## 探索条形图

需要展示数据分组时，条形图很实用。让我们探索此数据集中有哪些鸟类类别，看看按数量计算哪一类最常见。

在笔记本文件中创建一个基本的条形图。

✅ 统计类别数量时，请使用全部 443 条物种记录。翼展可疑并不意味着该物种的类别无效。

选择单位明确的数量。统计每个类别中的物种数量，而不要堆叠长度和体重，因为它们无法有意义地相加：

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

许多类别名称挤满了水平轴。将条形图改为水平显示，这样标签更容易阅读，而且不会改变计数。

✅ 注意，你使用 Pandas 管理数据，然后让 Matplotlib 负责绘图。

由于类别很多，请将类别标签放在垂直轴上，并使用水平条形图：

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![类别和长度](../../../../translated_images/zh-CN/category-counts-02.0b9a0a4de42275ae.webp)

鸭类、/雁类、/水禽类别中列出的物种最多：45 个。这并不意味着它在明尼苏达州拥有最多的个体鸟类；该数据集并未衡量种群数量。请在图表旁附上类别计数表，方便读者查阅准确数值，而不必依赖图像。

✅ 试试统计此数据集中的其他项目。有没有什么结果让你感到意外？

## 比较数据

你可以通过创建新的坐标轴，尝试不同的分组数据比较。试着根据鸟类类别比较 MaxLength：

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![比较数据](../../../../translated_images/zh-CN/category-length-02.7304bf519375c980.webp)

将结果与你对这些鸟类的预期进行比较，但在接受结果之前请先检查表格。图表看起来合理，并不能证明底层测量值正确。

通过叠加数据，可以创建更有趣的条形图可视化。让我们针对某个鸟类类别，将最小长度和最大长度叠加显示：

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

每个类别都有一条表示最大值中最长长度的柱，以及另一条表示最小值中最短长度的柱。这些极值可能来自不同物种，因此两者之间的差距并不代表单只鸟的生长范围。历史图片展示的是早期版本；请以当前代码中明确的聚合方式和图例为准。

![叠加显示的值](../../../../translated_images/zh-CN/superimposed-02.f03058536baeb2ed.webp)

## 🚀 挑战

这个鸟类数据集提供了大量有关特定生态系统中不同鸟类类型的信息。上网搜索其他与鸟类有关的数据集。尝试围绕这些鸟类创建图表，发现一些你以前不知道的事实。

## [课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## 复习与自学

本课介绍了如何使用 Matplotlib 可视化数量。请进一步研究其他处理数据集并进行可视化的方法。 [Plotly](https://github.com/plotly/plotly.py) 是我们不会在本系列课程中介绍的工具之一，不妨看看它能提供哪些功能。

## 作业

[折线图、散点图和条形图](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->