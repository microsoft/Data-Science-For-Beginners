# 使用数据：数据准备

|![ 涂鸦笔记作者 [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-CN/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|数据准备 - _涂鸦笔记作者 [@nitya](https://twitter.com/nitya)_ |

## [课前测验](https://ff-quizzes.netlify.app/en/ds/quiz/14)



根据来源不同，原始数据可能包含一些不一致之处，给分析和建模带来挑战。换句话说，这些数据可能被归类为“脏数据”，需要进行清理。本课将介绍清理和转换数据的技巧，以应对缺失、不准确或不完整数据带来的问题。本课将使用 Python 和 Pandas 库，并在 [笔记本中演示](notebook.ipynb) 该目录下。

使用根目录中的 Python 依赖配置，并在本课目录中运行。该笔记本会有意在对包含 `TypeError` 的数组求和时引发 `None`；请阅读说明，然后继续执行下一个单元格。这个单元格标记为 `raises-exception` ，用于有限范围内的验证。仅包含注释的练习单元格和最后的 TODO 仍需由学生完成，而非已完成的解答。

显式赋值填充后的列，例如 `df['age'] = df['age'].fillna(df['age'].median())`。不要使用 `df['age'].fillna(..., inplace=True)`：修改选取出的 Series 并不能可靠地更新其父对象，尤其是在 pandas 的 Copy-on-Write 模式下。向前/向后填充使用 `.ffill()` 和 `.bfill()`；只有在行顺序具有明确关系时才使用。

对于近似重复项， `.str.strip()` 只会去除首尾空白； `.str.replace(r'\s+', ' ', regex=True).str.strip()` 还会合并内部空白。名称匹配的记录只是待审核的候选项， **并非唯一的人员 ID**. 该笔记本会标记候选项，并保留不同的 ID 和购买记录，而不是悄悄删除人员。

## 学习目标和先修要求

完成第 07 课后，你将能够检查缺失值、选择并说明清理策略，还能区分重复记录和可能的同名情况。根目录中的 Python 环境已提供所需库；无需服务帐户。请保留原始值并说明每项转换，以便他人审核你的决定。

## 数据清理的重要性

- <strong>便于使用和重复利用</strong>: 数据经过妥善组织和规范化后，更容易搜索、使用和与他人共享。

- <strong>一致性</strong>: 数据科学工作通常需要处理多个数据集，并将来自不同来源的数据集合并。确保每个数据集采用一致的标准化方式，就能保证合并为一个数据集后仍然有用。

- <strong>模型质量</strong>: 恰当的清理可以提升模型质量；缺乏依据的填补或删除也可能引入偏差。只在训练数据上拟合学习得到的预处理，并评估其影响，不要想当然地认为每个清理步骤都有帮助。

## 常见的清理目标和策略

- <strong>探索数据集</strong>: 数据探索（将在 [后续课程](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) 中介绍）可以帮助你发现需要清理的数据。观察数据集中的值，可以让你对其余数据的情况形成预期，或了解可以解决哪些问题。探索可以包括基本查询、可视化和抽样。

-  <strong>格式化</strong>: 数据的呈现方式可能因来源不同而存在不一致。这会导致搜索和表示数值时出现问题：数据集内能看到这些值，但它们在可视化或查询结果中的表示方式可能不正确。常见的格式问题包括空白字符、日期和数据类型的处理。格式问题通常由数据使用者负责解决。例如，不同国家/地区对日期和数字的表示标准可能不同。 

- <strong>重复项</strong>: 重复行可能是意外重复导入、合法的重复事件或一对多连接造成的。在删除任何内容之前，先明确一条记录代表什么。检查标识符和汇总值，以区分重复记录和重复值。

- <strong>缺失数据</strong>: 缺失数据可能导致不准确的结果，也可能造成结果薄弱或有偏差。有时，可以通过“重新加载”数据、使用 Python 等计算和代码填入缺失值，或直接删除该值及其对应数据来解决问题。数据缺失的原因有很多，解决这些缺失值的方法取决于它们最初为何以及如何缺失。 

## 探索 DataFrame 信息
>
> **学习目标:** 完成本小节后，你应该能够熟练查找 pandas DataFrame 中所存数据的一般信息。

将数据加载到 pandas 后，它很可能会以 DataFrame 的形式呈现(请参阅上一节 [课程](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) 了解详细概述)。不过，如果 DataFrame 中的数据集有 60,000 行和 400 列，你该如何着手了解自己处理的是什么数据呢？幸运的是， [pandas](https://pandas.pydata.org/) 提供了一些方便的工具，可以快速查看 DataFrame 的整体信息，以及前几行和后几行。

为了探索这些功能，我们将导入 Python 的 scikit-learn 库，并使用一个经典数据集： **Iris 数据集**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |萼片长度 (厘米)|萼片宽度 (厘米)|花瓣长度 (厘米)|花瓣宽度 (厘米)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: 首先，使用 `info()` 方法打印 `DataFrame`中现有内容的摘要。让我们看看这个数据集，了解其中包含什么：

```python
iris_df.info()
```

```text
RangeIndex: 150 entries, 0 to 149
Data columns (total 4 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   sepal length (cm)  150 non-null    float64
 1   sepal width (cm)   150 non-null    float64
 2   petal length (cm)  150 non-null    float64
 3   petal width (cm)   150 non-null    float64
dtypes: float64(4)
memory usage: 4.8 KB
```

由此可知， *Iris* 数据集有 150 条记录，分布在四列中，且没有空值。所有数据都以 64 位浮点数存储。

- **DataFrame.head()**: 接下来，要检查 `DataFrame`的实际内容，我们使用 `head()` 方法。看看我们的 `iris_df` 前几行是什么样的：

```python
iris_df.head()
```

```text
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2
```

- **DataFrame.tail()**: 反过来，要检查 `DataFrame`的最后几行，我们使用 `tail()` 方法：

```python
iris_df.tail()
```

```text
     sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
145                6.7               3.0                5.2               2.3
146                6.3               2.5                5.0               1.9
147                6.5               3.0                5.2               2.0
148                6.2               3.4                5.4               2.3
149                5.9               3.0                5.1               1.8
```

> **要点:** 仅查看 DataFrame 信息的元数据，或查看其中前几项和最后几项值，就能立即了解所处理数据的大小、形状和内容。

## 处理缺失数据
>
> **学习目标:** 完成本小节后，你应该知道如何替换或删除 DataFrame 中的空值。

许多数据集都包含缺失值。处理方式可能会影响分析结果以及基于分析做出的决策。

你已经见过的一种标记是 `NaN`，即 Not a Number（非数值）。这是一个特殊的浮点数值，pandas 通常用它表示缺失的数值观测。

缺失值标记取决于 dtype：浮点列通常使用 `NaN`，日期时间列使用 `NaT`，可空的 pandas 类型可以使用 `pd.NA`。Python 的 `None` 也可能出现在 object 列中，或被转换为该列的缺失值标记。应使用 `isna()`/`notna()` 而不要直接与这些标记比较，并在选择操作前检查 dtype。

请在本课的笔记本中查看 `NaN` 和 `None` 。 [笔记本](notebook.ipynb)中的有意异常 `TypeError` 展示的是 NumPy object 数组，并不代表所有 pandas 归约操作的行为。

- <strong>检测空值</strong>: 在 `pandas`中， `isnull()` 和 `notnull()` 方法是检测空数据的主要方法。二者都会返回数据上的布尔掩码。我们将使用 `numpy` 来查找 `NaN` 值：

```python
import numpy as np

example1 = pd.Series([0, np.nan, '', None])
example1.isnull()
```

```text
0    False
1     True
2    False
3     True
dtype: bool
```

仔细查看输出。零是有效数字，不是缺失值。此处空字符串 `''` 也会被视为已存在的值。如果你的数据源用空字符串表示“未知”，请记录这一约定，并在分析前显式将其转换为缺失值标记。

现在，我们换个角度，以更贴近实际使用的方式来运用这些方法。你可以将布尔掩码直接用作 ``Series`` 或 ``DataFrame`` 索引，这在尝试处理单独的缺失 (或已存在的) 值时很有用。

> <strong>要点</strong>: 和 `isnull()` 方法用于 `notnull()` 时会产生类似结果：它们会显示结果及其索引，这会在你处理数据时大有帮助。 `DataFrame`中

- <strong>删除空值</strong>: pandas 可以从 `Series` 中删除缺失条目，也可以从 `DataFrame`中删除行和列。不能仅凭数据集大小就决定删除数据：首先要考虑值为何缺失，以及删除是否会使结果产生偏差。要查看此操作，请回到 `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

在将结果赋回之前， `example1.dropna()` 选出的值与 `example1[example1.notnull()]`相同。将结果赋值后，变量就被替换为筛选后的 Series；剩余的索引标签仍为 0 和 2。

由于 `DataFrame`具有两个维度，因此删除数据时有更多选项。

```python
example2 = pd.DataFrame([[1,      np.nan, 7], 
                         [2,      5,      8], 
                         [np.nan, 6,      9]])
example2
```

|      | 0 | 1 | 2 |
|------|---|---|---|
|0     |1.0|NaN|7  |
|1     |2.0|5.0|8  |
|2     |NaN|6.0|9  |

(你注意到 pandas 为容纳 `NaN`，将其中两列向上转换为浮点数了吗？)

你不能从 `DataFrame`中删除单个值，因此必须删除整行或整列。根据具体任务，你可能会选择其中一种，因此 pandas 为两种情况都提供了选项。在数据科学中，列通常表示变量，行通常表示观测，因此你更可能删除数据行；默认情况下， `dropna()` 会删除包含任何空值的所有行：

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

必要时，也可以从列中删除 NA 值。使用 `axis=1` 来执行此操作：

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

请注意，这可能会删除大量你原本想保留的数据，尤其是在较小的数据集中。如果你只想删除包含多个空值，甚至只删除包含全为空值的行或列，该怎么办？你可以在 `dropna` 中通过 `how` 和 `thresh` 参数指定这些设置。

默认情况下， `how='any'`。使用 `help(example2.dropna)` 查看可用选项。设置 `how='all'` 后，只会删除值全部缺失的行或列。让我们在示例中添加一个完全缺失的列：

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

该 `thresh` 参数可以提供更精细的控制：你可以设置行或列至少需要包含多少个 <em>非空</em> 值才能保留：

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

这里，第一行和最后一行已被删除，因为它们各自只包含两个非空值。

- <strong>填充空值</strong>: 根据数据集的不同，有时用有效值填充空值比删除它们更合理。你可以使用 `isnull` 来原地完成此操作，但这可能很费力，尤其是需要填充大量值时。由于这是数据科学中非常常见的任务，pandas 提供了 `fillna`，它会返回一份 `Series` 或 `DataFrame` 的副本，其中缺失值已替换为你指定的值。让我们再创建一个示例 `Series` ，看看它在实践中如何运作。

```python
example3 = pd.Series([1, np.nan, 2, None, 3], index=list('abcde'))
example3
```

```text
a    1.0
b    NaN
c    2.0
d    NaN
e    3.0
dtype: float64
```

你可以用单个值（例如 `0`:

```python
example3.fillna(0)
```

```text
a    1.0
b    0.0
c    2.0
d    0.0
e    3.0
dtype: float64
```

你可以 <strong>向前填充</strong> 空值，即使用上一个有效值来填充空值：

```python
example3.ffill()
```

```text
a    1.0
b    1.0
c    2.0
d    2.0
e    3.0
dtype: float64
```

你也可以 <strong>向后填充</strong> ，将下一个有效值向前传播以填充空值：

```python
example3.bfill()
```

```text
a    1.0
b    2.0
c    2.0
d    3.0
e    3.0
dtype: float64
```

对于 `DataFrame`，你可以指定一个 `axis` ，沿着它填充缺失值。再次使用 `example2` ：

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

请注意，如果向前填充时没有可用的前一个值，空值会保留下来。

这只是一个机械式演示，并不建议将无关列中的值相互复制。用相邻的人口列中的值填补缺失的温度数据毫无意义。只有当观测值的顺序和含义足以支持这样做时，才使用向前填充。

> **要点:** 处理数据集中的缺失值有多种方法。你采用的具体策略 (无论是删除缺失值、替换它们，还是决定如何替换它们) 都应由数据本身的具体情况决定。处理和使用数据集的次数越多，你就越能掌握如何处理缺失值。

## 删除重复数据

> **学习目标:** 完成本小节后，你应该能够熟练识别并从 DataFrame 中删除重复值。

除了缺失数据，你在现实世界的数据集中还经常会遇到重复数据。幸运的是， `pandas` 提供了一种简单的方法来检测并删除重复条目。

- **识别重复项： `duplicated`**: 你可以使用 `duplicated` 方法轻松找出重复值。该方法会在 pandas 中返回一个布尔掩码，用于指示某个 `DataFrame` 是否与之前的条目重复。让我们再创建一个示例 `DataFrame` 来看看它的实际效果。

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |字母|数字|
|------|-------|-------|
|0     |A      |1      |
|1     |B      |2      |
|2     |A      |1      |
|3     |B      |3      |
|4     |B      |3      |

```python
example4.duplicated()
```

```text
0    False
1    False
2     True
3    False
4     True
dtype: bool
```

- **删除重复项： `drop_duplicates`:** 只需返回一份数据副本，其中所有 `duplicated` 值都 `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

两者 `duplicated` 和 `drop_duplicates` 默认都会检查所有列，但你可以指定它们只检查 `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **要点:** 删除之前先调查重复记录。重复的交易、测量结果或相同姓名可能都是合理的。明确记录的键，并检查对汇总结果的影响；记录删除的所有行。


## 🚀 挑战

所有讨论的材料都以 [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb)的形式提供！此外，每个部分后面都有练习，不妨试一试!

## [课后测验](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## 复习与自学

发现并着手准备数据以供分析和建模的方法有很多，而清理数据是一个重要的动手实践步骤。尝试 Kaggle 上的这些挑战，探索本课未涵盖的技术。

- [数据清理挑战：解析日期](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [数据清理挑战：缩放与归一化数据](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## 作业

[评估表单中的数据](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->