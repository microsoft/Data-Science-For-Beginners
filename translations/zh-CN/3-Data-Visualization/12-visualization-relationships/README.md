# 可视化关系：关于蜂蜜的一切 🍯

|![ 速写笔记由 [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-CN/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|关系可视化 - _速写笔记由 [@nitya](https://twitter.com/nitya)_ |

继续探索以自然为主题的示例，使用一份源自以下机构的数据集，探究蜂蜜产量、蜂群数量、单群产量和价格之间的关系： [美国农业部](https://www.nass.usda.gov/About_NASS/index.php)。各行描述的是州和年份，而非蜂蜜品种。

这份历史数据集包含 626 条观测记录，涵盖 1998—2012 年间美国 44 个州，每行对应一个上报州的/年份。各年份的覆盖范围不尽相同。价格为每磅名义美元 (，未按通胀调整)；产量以磅为单位，单群产量以每群蜂的磅数为单位。这些观测可以显示关联，但无法确定蜂群健康状况变化的原因，也无法描述当今的情况。

你可以探究一个州内产量和价格如何变化，也可以比较各州的单群产量。这一时期恰逢有关以下问题的报告： [蜂群崩溃综合征](https://npic.orst.edu/envir/ccd.html)，但此数据集不包含有关该综合征、疾病或单只蜜蜂健康状况的直接测量数据。

## [课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/22)

在本课中，你可以使用以前接触过的 Seaborn 库来可视化变量之间的关系。Seaborn 中尤其有用的是它的 `relplot` 函数，它可以快速绘制散点图和折线图，以可视化“[统计关系](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)”，帮助数据科学家更好地理解变量之间的关系。

## 散点图

使用散点图展示各州蜂蜜价格逐年如何变化。Seaborn 使用 `relplot`可以方便地按州对数据分组，并同时显示分类数据和数值数据的数据点。 

我们先导入数据和 Seaborn：

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

你会发现蜂蜜数据中有几个有趣的列，包括年份和每磅价格。让我们按美国各州对这些数据分组并进行探索：

| 州 | 蜂群数量 | 单群产量 | 总产量 | 库存   | 每磅价格 | 产值 | 年份 |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| 阿拉巴马州    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| 亚利桑那州    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| 阿肯色州    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| 加利福尼亚州    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| 科罗拉多州    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


绘制一个基本散点图，展示蜂蜜每磅价格与其美国原产州之间的关系。将 `y` 轴设置得足够高，以显示所有州：

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![散点图 1](../../../../translated_images/zh-CN/scatter1.5e1aa5fd6706c5d1.webp)

现在，用蜂蜜色系展示相同的数据，以显示价格随年份的变化。你可以添加一个“hue”参数，展示逐年的变化：

> ✅ 对于年份这类有序值，请选择明暗渐变清晰的顺序调色板。请参阅 [Seaborn 调色板指南](https://seaborn.pydata.org/tutorial/color_palettes.html)。保留图例并提供表格形式的替代内容；仅靠颜色并非所有读者都能理解。

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![散点图 2](../../../../translated_images/zh-CN/scatter2.c0041a58621ca702.webp)

请查看某个州的实际数值，不要只依赖颜色。亚利桑那州在这段时期末的名义价格高于期初，但价格并非逐年上涨：

| 州 | 蜂群数量 | 单群产量 | 总产量 | 库存  | 每磅价格 | 产值 | 年份 |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| 亚利桑那州    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| 亚利桑那州    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| 亚利桑那州    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| 亚利桑那州    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| 亚利桑那州    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| 亚利桑那州    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| 亚利桑那州    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| 亚利桑那州    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| 亚利桑那州    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| 亚利桑那州    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| 亚利桑那州    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| 亚利桑那州    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| 亚利桑那州    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| 亚利桑那州    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| 亚利桑那州    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


还可以用点的大小而不是颜色来编码年份。较大的点代表较晚的年份，而非较高的价格；横向位置仍表示价格。添加大小图例有助于读者区分这两种编码：

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

你可以看到点的大小逐渐增加。

![散点图 3](../../../../translated_images/zh-CN/scatter3.3c160a3d1dcb36b3.webp)

产量变化是否有助于解释价格模式？这是一个值得探究的问题，而不是结论。仅凭这些记录，无法区分供需、通胀、报告方式变化或环境影响。可以先比较各年的汇总数据。

## 折线图

问题：蜂蜜每磅价格是否逐年明显上涨？绘制一张折线图就能轻松看出：

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

整个时期内，各州平均价格总体呈上涨趋势，但并非每年都上涨。例如，价格从 2002 年的约 $1.37/美元/磅上涨到 2003 年的 $1.49/美元/磅，随后在 2004 年降至 $1.28/美元/磅。2004 年上报数据的州数量也从 44 个变为 41 个。

![折线图 1](../../../../translated_images/zh-CN/line1.f36eb465229a3b1f.webp)

✅ 我们先明确汇总数据，再进行绘图： `mean_price` 是上报州价格的未加权平均值，并非按产量加权的全国价格。 `totalprod` 和 `numcol` 是所有上报州的总计。 `yieldpercol` 是总产量除以蜂群总数得到的 (按蜂群数量加权的单群产量). `estimator=None, errorbar=None` 可以避免二次汇总或自助法置信带。各州平均值周围的区间不能表示全国总量的不确定性。请参阅 [Seaborn 关系图教程](https://seaborn.pydata.org/tutorial/relational.html).

2002 年至 2003 年，上报州的蜂蜜产量是增加还是减少？比较各年的总量：

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![折线图 2](../../../../translated_images/zh-CN/line2.a5b3493dc01058af.webp)

2002 年的产量为 171,265,000 磅，2003 年增至 181,372,000 磅，两年均有 44 个州上报数据。在这段时期内，产量和各州平均价格都上涨了；简单地用“产量减少导致价格上涨”来解释，并不符合这一组比较结果。

这项比较无法确定价格变化的原因。接下来查看各州的观测数据，看看年度总量掩盖了哪些模式。

## 分面网格

一个 <strong>分面网格</strong> 会按观测组在不同面板中重复显示同一张图。这里，每个面板展示一年，使用相同的坐标变量和刻度，便于比较。仅 15 个年度面板就已经很多了：除非读者仍能看清结果，否则不要同时按州和年份拆分。

继续使用 `relplot` 来创建分面网格，正如 [Seaborn 文档](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

每个点对应一个州的/年份观测值。不要用折线连接不同的州：沿这个坐标轴，各州之间不存在自然顺序。按年份比较单群产量与蜂群数量，每行放三个分面：

![分面网格](../../../../translated_images/zh-CN/facet.6a34851dcd540050.webp)

留意蜂群数量或单群产量异常高的州，并对照表格核实感兴趣的数据点。外观相似的面板并不能证明情况没有变化。

## 双折线图

一种 <strong>双纵轴折线图</strong> 共享同一个横轴，但为每个数据系列分别设置纵轴刻度。Matplotlib 的 [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) 可以让你比较蜂群总数与单群产量，二者的单位不同。请根据各自标注的坐标轴读取每条线：

```python
fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(data=annual, x='year', y='numcol', ax=ax, estimator=None, errorbar=None,
             label='Reporting-state colonies', legend=False)
ax.set(xlabel='Year', ylabel='Total colonies', title='Honey production, 1998–2012')

ax2 = ax.twinx()
sns.lineplot(data=annual, x='year', y='yieldpercol', ax=ax2, color='r',
             estimator=None, errorbar=None, label='Colony-weighted yield', legend=False)
ax2.set_ylabel('Yield per colony (lb)')
ax.figure.legend();
```

![叠加图](../../../../translated_images/zh-CN/dual-line.a4c28ce659603fab.webp)

双纵轴使用各自独立选择的刻度：曲线交叉并不代表数值相等，也不代表存在因果关系。可以尝试使用上下对齐的独立图表，减少歧义。上面的历史图片展示的是早期版本；当前可运行的示例则明确展示了上报州总量、加权单群产量和散点分面。解读时只考虑 1998—2012 年这一时期，并检查 `annual['states']` 数据覆盖范围的变化。

加油，蜜蜂，加油！!

🐝❤️

## 🚀 挑战

在本课中，你进一步了解了散点图和折线图网格的其他用途，包括分面网格。挑战自己使用另一份数据集创建分面网格，也许可以用本系列课程之前接触过的数据集。留意创建所需的时间，并注意使用这些方法时需要绘制多少个网格。

## [课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## 复习与自学

折线图可以很简单，也可以相当复杂。请阅读一些关于如何绘制折线图的内容，参阅 [Seaborn 文档](https://seaborn.pydata.org/generated/seaborn.lineplot.html) 中介绍的各种方法。尝试使用文档中列出的其他方法，改进本课中绘制的折线图。

## 作业

[深入蜂巢](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->