# 資料處理：資料準備ion

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-HK/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|資料準備 - _Sketchnote 由 [@nitya](https://twitter.com/nitya)_ |

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/14)



視乎來源，原始資料可能包含一些不一致之處，為分析和建模帶來挑戰。換言之，這些資料可歸類為「髒資料」，需要清理。本課會介紹清理和轉換資料的技巧，以處理缺失、不準確或不完整資料所帶來的挑戰。本課涵蓋的主題會使用 Python 和 Pandas 程式庫，並會在 [目錄中的筆記本示範](notebook.ipynb) 。

使用根目錄中的 Python requirements，並在本課目錄執行。筆記本刻意在加總包含 `TypeError` 的陣列時引發 `None`；閱讀說明後，繼續執行下一個儲存格。這個儲存格標記為 `raises-exception` ，用於有限範圍的驗證。只有註解的練習儲存格和最後的 TODO，仍是學生的作業，並非已完成的解答。

明確指定已填入的欄，例如 `df['age'] = df['age'].fillna(df['age'].median())`。請勿使用 `df['age'].fillna(..., inplace=True)`：修改所選的 Series 未必會可靠地更新其父項，尤其是在 pandas Copy-on-Write 模式下。向前/向後填補會使用 `.ffill()` 及 `.bfill()`；只有在資料列排序具有實際意義時才使用。

對於相近的重複項目， `.str.strip()` 只會刪除首尾空格； `.str.replace(r'\s+', ' ', regex=True).str.strip()` 亦會合併內部空格。名稱相同的項目只是待檢視的候選項目， **並非唯一的個人 ID**. 筆記本會標示候選項目，並保留不同的 ID 和購買紀錄，而不會默默刪除相關人士。

## 學習目標和先備知識

完成第 07 課後，你將會檢視缺失值、選擇並說明清理策略，並分辨重複紀錄和可能共用的姓名。根目錄的 Python 環境已提供所需程式庫；無需服務帳戶。請保留原始值，並說明每項轉換，讓其他人可以檢視你的決定。

## 清理資料的重要性

- <strong>易於使用和重用</strong>: 妥善整理及正規化資料後，會更容易搜尋、使用和分享。

- <strong>一致性</strong>: 資料科學工作往往需要處理多個資料集，並將來自不同來源的資料集合併。確保每個資料集都採用一致的標準化方式，便可在合併成單一資料集後繼續使用。

- <strong>模型質素</strong>: 適當的清理可以改善模型質素；不合理的填補或刪除亦可能引入偏差。只在訓練資料上擬合從資料中學得的前處理，並評估其效果，而不要假設每個清理步驟都有幫助。

## 常見的清理目標和策略

- <strong>探索資料集</strong>: 資料探索（會在 [後續課堂](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) 介紹）可助你找出需要清理的資料。以視覺方式觀察資料集中的值，有助你預期其餘資料的情況，或了解可以解決哪些問題。探索可以包括基本查詢、視覺化和抽樣。

-  <strong>格式設定</strong>: 視乎來源，資料的呈現方式可能不一致，令搜尋和顯示數值時出現問題：數值雖然在資料集中存在，卻未有在視覺化或查詢結果中正確呈現。常見的格式問題包括處理空格、日期和資料類型。如何解決格式問題，通常由資料使用者決定。例如，各地區對日期和數字的呈現方式可能有不同標準。 

- <strong>重複資料</strong>: 重複資料列可能是意外重複匯入、合理的重複事件，或一對多合併所致。刪除任何資料前，先界定每筆紀錄代表甚麼。檢查識別碼和總數，以分辨重複紀錄和重複值。

- <strong>缺失資料</strong>: 缺失資料可能導致不準確，以及較弱或有偏差的結果。有時可以重新載入資料、使用 Python 等運算和程式碼填補缺失值，或直接移除該值及相關資料來處理。資料缺失的原因有很多，而如何處理這些缺失值，可能取決於它們最初缺失的原因和方式。 

## 探索 DataFrame 資訊
>
> **學習目標:** 完成本小節後，你應該能夠熟練地找出 pandas DataFrame 所儲存資料的一般資訊。

將資料載入 pandas 後，最常見的情況是資料會以 DataFrame 的形式呈現(請參閱之前的 [課堂](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) 了解詳細概述)。不過，如果 DataFrame 中的資料集有 60,000 列和 400 欄，你該如何開始了解自己處理的是甚麼資料？幸好， [pandas](https://pandas.pydata.org/) 提供一些方便的工具，讓你快速查看 DataFrame 的整體資訊，以及頭幾列和尾幾列資料。

為了探索這項功能，我們會匯入 Python scikit-learn 程式庫，並使用一個經典資料集： **Iris 資料集**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |萼片長度 (厘米)|萼片寬度 (厘米)|花瓣長度 (厘米)|花瓣寬度 (厘米)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: 首先， `info()` 方法會用來列印 `DataFrame`中現有內容的摘要。來看看這個資料集，了解其中有甚麼：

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

從中我們得知， *Iris* 資料集有 150 個項目、四個欄，而且沒有空值。所有資料均以 64 位元浮點數儲存。

- **DataFrame.head()**: 接着，要查看 `DataFrame`的實際內容，我們會使用 `head()` 方法。看看我們的 `iris_df` 頭幾列資料是甚麼樣子：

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

- **DataFrame.tail()**: 相反，要查看 `DataFrame`的尾幾列資料，我們會使用 `tail()` 方法：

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

> **重點:** 只要查看 DataFrame 資訊的中繼資料，或其中頭幾個和尾幾個值，你便可立即了解所處理資料的大小、形狀和內容。

## 處理缺失資料
>
> **學習目標:** 完成本小節後，你應該知道如何替換或移除 DataFrame 中的空值。

許多資料集都包含缺失值。處理方式會影響你的分析，以及根據分析作出的決定。

你之前已見過的一種標記是 `NaN`，即 Not a Number（非數值）。這是一種特殊的浮點數值，pandas 通常用來表示缺失的數值觀測結果。

缺失值標記視乎 dtype 而定：浮點數欄通常使用 `NaN`，日期時間欄使用 `NaT`，而 pandas 的可空類型可以使用 `pd.NA`。Python 的 `None` 也可能出現在 object 欄中，或被轉換為該欄的缺失值標記。請使用 `isna()`/`notna()` ，而非直接與這些標記比較值，並在選擇操作前檢查 dtype。

探索本課筆記本中的 `NaN` 和 `None` 。 [筆記本](notebook.ipynb)。刻意安排的 `TypeError` 展示的是 NumPy object 陣列，並非所有 pandas 彙總操作的行為。

- <strong>偵測空值</strong>: 在 `pandas`中， `isnull()` 和 `notnull()` 方法是用來偵測空值的主要方法。兩者都會傳回資料的布林遮罩。我們會使用 `numpy` 來偵測 `NaN` 值：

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

仔細看看輸出。零是有效數字，並非缺失值。空字串 `''` 在此處亦會被視為已存在的值。如果你的資料來源以空字串表示「未知」，請記錄這項慣例，並在分析前明確將其轉換為缺失值標記。

現在，讓我們反過來使用這些方法，以更接近實際應用的方式操作。你可以直接將布林遮罩用作 ``Series`` 或 ``DataFrame`` 索引，在需要處理個別缺失 (或存在的) 值時非常有用。

> <strong>重點</strong>: 和 `isnull()` 方法在 `notnull()` s 中使用時會產生相似結果：它們會顯示結果及其索引，讓你在處理資料時更容易掌握情況。 `DataFrame`的方法會產生相似結果：它們會顯示結果及其索引，讓你在處理資料時更容易掌握情況。

- <strong>刪除空值</strong>: pandas 可以從 `Series` 移除缺失項目，或從 `DataFrame`移除資料列和欄。資料集大小本身不足以構成刪除資料的理由：請先考慮值缺失的原因，以及移除資料會否令結果出現偏差。要查看操作效果，請回到 `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

將結果指定回變數之前， `example1.dropna()` 會選取與 `example1[example1.notnull()]`相同的值。指定結果後，變數會被篩選後的 Series 取代；剩餘的索引標籤仍是 0 和 2。

由於 `DataFrame`s 有兩個維度，因此可以有更多刪除資料的選項。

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

(你有否留意到，pandas 將其中兩欄向上轉型為浮點數，以容納 `NaN`s？)

你不能從 `DataFrame`刪除單一值，因此必須刪除整列或整欄。視乎你的操作目的，你可能會想刪除其中一種，因此 pandas 同時提供兩種選項。在資料科學中，欄一般代表變數，而列代表觀測值，所以你較可能刪除資料列； `dropna()` 的預設設定是刪除包含任何空值的所有資料列：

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

請注意，這可能會刪除大量你可能想保留的資料，尤其是較小的資料集。如果你只想刪除包含多個，甚至全部空值的資料列或欄，該怎麼做？你可以在 `dropna` 中，透過 `how` 和 `thresh` 參數指定設定。

預設情況下， `how='any'`。使用 `help(example2.dropna)` 查看可用選項。設定 `how='all'` 只會刪除值全部缺失的資料列或欄。讓我們在範例中加入一個完全缺失的欄：

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

這個 `thresh` 參數讓你更仔細地控制：你可以設定資料列或欄必須包含多少個 <em>非空</em> 值才會保留：

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

在這裏，第一列和最後一列已被刪除，因為它們只包含兩個非空值。

- <strong>填補空值</strong>: 視乎資料集而定，有時以有效值填補空值，會比將它們刪除更合理。你可以使用 `isnull` 在原處完成這項操作，但可能相當費時，尤其是需要填補大量值時。由於這是資料科學中非常常見的工作，pandas 提供了 `fillna`，它會傳回一份 `Series` 或 `DataFrame` ，並將其中的缺失值替換成你選擇的值。讓我們建立另一個示例 `Series` 來看看實際操作方式。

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

你亦可以 <strong>向後填補</strong> ，將下一個有效值向後傳播以填補空值：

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

對於一個 `DataFrame`，你可以指定一個 `axis` ，沿着該方向填補缺失值。再次使用 `example2` ：

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

請注意，如果向前填補時沒有可用的前一個值，空值就會保留下來。

這只是機械式示範，並非建議你將無關欄位的值互相複製。用鄰近的人口欄填補缺失的氣溫毫無意義。只有在觀察值的排序和含義都合理的情況下，才使用向前填補。

> **重點:** 在資料集中處理缺失值的方法有很多。你採用的具體策略 (無論是移除缺失值、替換它們，還是決定如何替換) 都應由該資料的具體情況決定。你處理和使用資料集的次數越多，就越能掌握處理缺失值的方法。

## 移除重複資料

> **學習目標:** 本小節結束時，你應能熟練識別並從 DataFrames 中移除重複值。

除了缺失資料，你亦會在現實世界的資料集中經常遇到重複資料。幸好， `pandas` 提供了簡單的方法來偵測及移除重複項目。

- **識別重複項目： `duplicated`**: 你可以輕易使用 `duplicated` pandas 中的方法來找出重複值。此方法會傳回一個布林遮罩，指出某個 `DataFrame` 是否為較早項目的重複項。讓我們建立另一個示例 `DataFrame` 來看看實際效果。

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

- **移除重複項目： `drop_duplicates`:** 會簡單地傳回一份資料副本，其中所有 `duplicated` 值都已 `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

兩者 `duplicated` 和 `drop_duplicates` 預設都會考慮所有欄，但你可以指定它們只檢查你的 `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **重點:** 移除前先調查重複記錄。重複交易、測量值或相同姓名可能都屬合理情況。先定義記錄的識別鍵並檢查對總數的影響；記錄任何已移除的列。


## 🚀 挑戰

所有討論過的教材均以 [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb)的形式提供。此外，每個章節後都有練習，試試看吧！!

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## 複習及自學

有很多方法可以探索和着手準備資料，以供分析和建模；清理資料是重要的一步，也是一種需要親身實踐的經驗。試試 Kaggle 的以下挑戰，探索本課未涵蓋的技巧。

- [資料清理挑戰：解析日期](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [資料清理挑戰：縮放與標準化資料](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## 作業

[評估表單中的資料](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->