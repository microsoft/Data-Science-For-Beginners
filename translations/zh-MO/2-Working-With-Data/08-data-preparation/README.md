# 資料處理：資料準備ion

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-MO/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|資料準備 - _繪圖筆記由 [@nitya](https://twitter.com/nitya)_ |

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/14)



視乎來源，原始資料可能包含一些不一致之處，為分析和建模帶來挑戰。換言之，這些資料可歸類為「髒資料」，需要清理。本課將重點介紹清理和轉換資料的技巧，以應對資料缺失、不準確或不完整等挑戰。本課涵蓋的主題會使用 Python 和 Pandas 程式庫，並會 [在筆記本中示範](notebook.ipynb) （位於此目錄內）。

使用根目錄的 Python requirements，並在本課目錄中執行。筆記本會刻意在加總包含 `TypeError` 的陣列時引發 `None`；請閱讀說明，然後繼續執行下一個儲存格。這個單一儲存格已標記為 `raises-exception` ，用於有界驗證。只有註解的練習儲存格和最後的 TODO 均留給學生完成，並非已完成的解答。

明確指定已填補的欄，例如 `df['age'] = df['age'].fillna(df['age'].median())`。請勿使用 `df['age'].fillna(..., inplace=True)`：變更所選 Series 未必會可靠地更新其父項，尤其是在 pandas Copy-on-Write 模式下。向前/向後填補會使用 `.ffill()` 及 `.bfill()`；只有在資料列排序具有明確關聯時才使用。

對於近似重複項， `.str.strip()` 只會修剪兩端； `.str.replace(r'\s+', ' ', regex=True).str.strip()` 亦會合併內部空白字元。名稱相同的項目只是有待檢視的候選項， **並非唯一的個人 ID**. 筆記本會標示候選項，並保留不同的 ID 和購買紀錄，而不會在沒有提示的情況下刪除人員。

## 學習目標和先備知識

完成第 07 課後，你將能檢查缺失值、選擇並說明清理策略，以及分辨重複紀錄和可能的同名情況。根目錄的 Python 環境已提供所需程式庫；無需服務帳戶。請保留原始值，並說明每項轉換，讓其他人可以檢視你的決定。

## 清理資料的重要性

- <strong>易於使用和重用</strong>: 妥善整理和正規化資料後，便更容易搜尋、使用和與他人分享。

- <strong>一致性</strong>: 資料科學工作往往需要處理多個資料集，並將來自不同來源的資料集連接在一起。確保每個資料集都採用共同的標準化方式，便能確保合併為單一資料集後，資料仍然有用。

- <strong>模型品質</strong>: 適當的清理可以提升模型品質；沒有充分理據的填補或刪除亦可能引入偏差。只在訓練資料上擬合已學得的預處理步驟，並評估其影響，而不要假設每項清理步驟都有幫助。

## 常見的清理目標和策略

- <strong>探索資料集</strong>: 資料探索（會在 [稍後的課程](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) 中介紹）可協助你找出需要清理的資料。透過視覺方式觀察資料集中的值，可以讓你對其餘資料的樣貌有所預期，或了解可以解決哪些問題。探索過程可以包括基本查詢、視覺化和抽樣。

-  <strong>格式</strong>: 視乎來源，資料的呈現方式可能不一致。這會令搜尋和呈現值時出現問題；即使資料集內有該值，亦可能無法在視覺化或查詢結果中正確呈現。常見的格式問題包括空白字元、日期和資料類型。通常由資料使用者負責解決格式問題。例如，各地對日期和數字的呈現方式可能有不同標準。 

- <strong>重複項</strong>: 重複列可能源於意外重複匯入、合理的重複事件，或一對多連接。在移除任何資料前，先界定一筆紀錄代表甚麼。檢查識別碼和總數，以分辨重複紀錄和重複值。

- <strong>缺失資料</strong>: 缺失資料可能導致不準確，以及較弱或有偏差的結果。有時可以透過「重新載入」資料、使用 Python 等運算和程式碼填補缺失值，或直接移除該值及相關資料來解決。資料缺失的原因有很多，採取甚麼措施來處理缺失值，可能取決於資料最初缺失的原因和方式。 

## 探索 DataFrame 資訊
>
> **學習目標:** 完成本小節後，你應能熟練地找出 pandas DataFrame 所儲存資料的一般資訊。

將資料載入 pandas 後，很可能會以 DataFrame 的形式呈現(請參閱之前的 [課程](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) 以了解詳細概述)。不過，如果 DataFrame 中的資料集有 60,000 列和 400 欄，你該如何開始了解自己正在處理甚麼資料？幸好， [pandas](https://pandas.pydata.org/) 提供一些方便的工具，除了查看 DataFrame 的頭幾列和尾幾列，亦可快速檢視其整體資訊。

為了探索這些功能，我們會匯入 Python scikit-learn 程式庫，並使用一個經典資料集： **Iris 資料集**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |萼片長度 (厘米)|萼片闊度 (厘米)|花瓣長度 (厘米)|花瓣闊度 (厘米)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: 首先， `info()` 方法會列印 `DataFrame`中現有內容的摘要。讓我們看看這個資料集，了解其中有甚麼：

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

從中可知， *Iris* 資料集有 150 筆資料，分佈在四欄中，而且沒有空值。所有資料均以 64 位元浮點數儲存。

- **DataFrame.head()**: 接下來，要檢查 `DataFrame`的實際內容，我們會使用 `head()` 方法。看看這個 `iris_df` 的頭幾列是甚麼樣子：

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

- **DataFrame.tail()**: 相反，要檢查 `DataFrame`的尾幾列，我們會使用 `tail()` 方法：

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

> **重點:** 只要查看 DataFrame 資訊的中繼資料，或其中頭幾個和尾幾個值，就能立即了解正在處理的資料之大小、形狀和內容。

## 處理缺失資料
>
> **學習目標:** 完成本小節後，你應該懂得如何取代或移除 DataFrame 中的空值。

許多資料集都包含缺失值。處理方式會影響你的分析，以及根據分析作出的決定。

你已經見過的一種標記是 `NaN`，即 Not a Number（非數值）。這是一種特殊的浮點值，pandas 通常用它來表示缺失的數值觀測值。

缺失值標記視乎 dtype 而定：浮點欄通常使用 `NaN`，日期時間欄使用 `NaT`，而 pandas 的可空類型則可以使用 `pd.NA`。Python 的 `None` 亦可能出現在 object 欄中，或轉換為該欄的缺失值標記。請使用 `isna()`/`notna()` ，而非直接與這些標記比較值；並在選擇操作前先檢查 dtype。

在本課的 `NaN` 和 `None` 中探索 [筆記本](notebook.ipynb)。刻意引發的 `TypeError` 示範的是 NumPy object 陣列，而非所有 pandas 彙總運算的行為。

- <strong>偵測空值</strong>: 在 `pandas`中， `isnull()` 和 `notnull()` 方法是用來偵測空值的主要方法。兩者都會傳回涵蓋資料的布林遮罩。我們會使用 `numpy` 來處理 `NaN` 值：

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

仔細查看輸出。零是有效數字，並非缺失值。此處的空字串 `''` 亦會被視為已存在的值。如果你的來源以空字串表示「未知」，請記錄這項慣例，並在分析前明確將其轉換為缺失值標記。

現在，讓我們反過來使用這些方法，以更接近實際應用的方式處理資料。你可以直接將布林遮罩用作 ``Series`` 或 ``DataFrame`` 索引，在需要處理單獨的缺失 (或存在的) 值時相當有用。

> <strong>重點</strong>: 和 `isnull()` 方法在 `notnull()` 中使用時會產生類似的結果：它們會顯示結果及其索引，在你處理資料時會非常有幫助。 `DataFrame`s

- <strong>刪除空值</strong>: pandas 可以從 `Series` 中移除缺失項目，或從 `DataFrame`中移除資料列和欄。不要單憑資料集大小便決定刪除資料：先考慮值缺失的原因，以及移除資料會否令結果產生偏差。要查看操作效果，請返回 `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

在將結果重新指派前， `example1.dropna()` 會選取與 `example1[example1.notnull()]`相同的值。指派結果會以篩選後的 Series 取代變數；剩餘的索引標籤仍為 0 和 2。

由於 `DataFrame`s 有兩個維度，因此在刪除資料時有更多選項。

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

(你有否注意到，為了容納 `NaN`s，pandas 將其中兩欄向上轉型為浮點數？)

你不能從 `DataFrame`中只刪除單一值，因此必須刪除整列或整欄。視乎你的工作內容，你可能想刪除其中一種，因此 pandas 兩者都提供了選項。在資料科學中，欄通常代表變數，而列代表觀測值，所以你較可能會刪除資料列； `dropna()` 的預設設定是刪除任何包含空值的資料列：

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

如有需要，你可以從欄中刪除 NA 值。使用 `axis=1` 即可：

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

請注意，這可能會刪除大量你可能想保留的資料，尤其是在較小的資料集中。如果你只想刪除包含多個、甚至全部空值的資料列或欄，該怎麼做？你可以在 `dropna` 中透過 `how` 和 `thresh` 參數指定設定。

預設情況下， `how='any'`。使用 `help(example2.dropna)` 檢視可用選項。設定 `how='all'` 後，只有值全部缺失的資料列或欄才會被刪除。讓我們在範例中加入一個完全缺失的欄：

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

此處的 `thresh` 參數可提供更精細的控制：你可以設定資料列或欄需要有多少個 <em>非空</em> 值才會保留：

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

此處，第一列和最後一列已被刪除，因為它們各自只有兩個非空值。

- <strong>填補空值</strong>: 視乎你的資料集，有時以有效值填補空值會比刪除空值更合理。你可以使用 `isnull` 就地執行這項操作，但如果需要填補很多值，這可能會相當費時。由於這是資料科學中十分常見的工作，pandas 提供了 `fillna`，它會傳回 `Series` 或 `DataFrame` 的副本，並以你選擇的值取代缺失值。讓我們再建立一個例子 `Series` 看看實際上如何運作。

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

你可以用單一值填補所有空值，例如 `0`:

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

你可以 <strong>向前填補</strong> 空值，即使用上一個有效值填補空值：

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

你也可以 <strong>向後填補</strong> 空值，將下一個有效值向前傳播以填補空值：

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

對於 `DataFrame`，你可以指定一個 `axis` ，用來填補缺失值。再次使用 `example2` ：

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

請注意，如果向前填補時沒有可用的前一個值，空值就會保留。

這只是機械式示範，並非建議你把互不相關的欄位值複製過來。用相鄰的人口欄位填補缺失的溫度資料毫無意義。只有在觀察資料的排序和含義合理的情況下，才使用向前填補。

> **重點:** 處理資料集中的缺失值有多種方法。你採用的具體策略 (無論是刪除缺失值、取代缺失值，還是決定如何取代) 都應視乎該資料的具體情況而定。你處理和使用資料集的次數越多，就越能掌握如何處理缺失值。

## 移除重複資料

> **學習目標:** 完成本小節後，你應能熟練地識別並從 DataFrame 中移除重複值。

除了缺失資料外，你在現實世界的資料集中也經常會遇到重複資料。幸好， `pandas` 提供了簡單的方法來偵測及移除重複項目。

- **識別重複項目： `duplicated`**: 你可以使用 pandas 中的 `duplicated` 方法輕易找出重複值。此方法會傳回布林遮罩，指出某個 `DataFrame` 中的項目是否與較早出現的項目重複。讓我們再建立一個例子 `DataFrame` 看看實際效果。

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |字母|數字|
|------|-------|-------|
|0     |甲      |1      |
|1     |乙      |2      |
|2     |甲      |1      |
|3     |乙      |3      |
|4     |乙      |3      |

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

- **移除重複項目： `drop_duplicates`:** 只會傳回一份資料副本，其中所有 `duplicated` 值均為 `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

和 `duplicated` 預設都會檢查所有欄位，但你可以指定它們只檢查 `drop_duplicates` 中的部分欄位： `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **重點:** 移除重複資料前，先調查重複記錄。重複的交易、測量結果或相同姓名可能都合情合理。先確定記錄的識別鍵，並檢查對總數的影響；亦要記錄任何被移除的資料列。


## 🚀 挑戰

本文討論的所有教材均以 [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb)形式提供。此外，每個部分後面都有練習，不妨試做看看!

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## 複習與自學

探索如何發掘資料、處理資料，以及為分析和建模做好準備的方法有很多，而清理資料是其中一個重要步驟，需要親自動手實踐。試試 Kaggle 的以下挑戰，探索本課未涵蓋的技巧。

- [資料清理挑戰：解析日期](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [資料清理挑戰：縮放與正規化資料](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## 作業

[評估表單資料](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->