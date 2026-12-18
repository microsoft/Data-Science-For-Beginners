# 資料處理：資料準備ion

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-TW/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|資料準備 - _圖解筆記由 [@nitya](https://twitter.com/nitya)_ |

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/14)



依據來源不同，原始資料可能包含一些不一致之處，為分析和建模帶來挑戰。換句話說，這些資料可歸類為「髒資料」，需要清理。本課將介紹清理和轉換資料的技巧，以處理遺漏、不正確或不完整資料所帶來的挑戰。本課將使用 Python 和 Pandas 程式庫，並透過 [筆記本示範](notebook.ipynb) （位於此目錄中）。

使用根目錄的 Python 需求套件，並從本課目錄執行。筆記本會刻意在加總包含 `TypeError` 的陣列時引發 `None`；請閱讀說明，再繼續執行下一個儲存格。這個單一儲存格標記為 `raises-exception` ，用於有限範圍的驗證。只有註解的練習儲存格和最後的 TODO 仍是學生的作業，不是已完成的解答。

明確指定填補後的欄位，例如 `df['age'] = df['age'].fillna(df['age'].median())`。請勿使用 `df['age'].fillna(..., inplace=True)`：修改選取的 Series 並不能可靠地更新其所屬的物件，尤其是在 pandas 的 Copy-on-Write 機制下。向前/和向後填補會使用 `.ffill()` 和 `.bfill()`；只有在列順序具有實際關聯時才使用。

對於近似重複項目， `.str.strip()` 只會修剪前後兩端； `.str.replace(r'\s+', ' ', regex=True).str.strip()` 也會合併內部的空白字元。名稱相符的項目可列為待審查候選項目， **而非唯一的個人 ID**. 筆記本會標示候選項目，並保留不同的 ID 和購買紀錄，而不是在未告知的情況下刪除人員。

## 學習目標與先備知識

完成第 07 課後，你將能檢查遺漏值、選擇並說明清理策略，並區分重複紀錄與可能相同的姓名。根目錄的 Python 環境已提供所需程式庫；不需要服務帳戶。請保留原始值並說明每項轉換，讓其他人能檢視你的決策。

## 清理資料的重要性

- <strong>易於使用和重複利用</strong>: 妥善整理並正規化資料後，會更容易搜尋、使用及與他人分享。

- <strong>一致性</strong>: 資料科學工作經常需要處理多個資料集，並將不同來源的資料集合併。確保每個資料集都採用一致的標準化方式，才能讓它們合併為單一資料集後仍然有用。

- <strong>模型品質</strong>: 適當的清理可以提升模型品質；未經充分理由就進行插補或刪除，也可能引入偏差。只在訓練資料上擬合學得的前處理步驟，並評估其效果，而不要假設每個清理步驟都有幫助。

## 常見的清理目標與策略

- <strong>探索資料集</strong>: 資料探索（將在 [後續課程](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) 中介紹）可以幫助你找出需要清理的資料。視覺檢視資料集中的值，能讓你對其他資料的樣貌建立預期，或了解可以解決哪些問題。探索可以包含基本查詢、視覺化和抽樣。

-  <strong>格式設定</strong>: 依據來源不同，資料的呈現方式可能不一致。這會造成搜尋和呈現資料值的問題：資料集內雖然有這些值，卻未在視覺化或查詢結果中正確呈現。常見的格式問題包括處理空白字元、日期和資料型別。通常由資料使用者負責解決格式問題。例如，日期和數字的呈現標準可能因國家而異。 

- <strong>重複資料</strong>: 重複的列可能來自意外的重複匯入、合理的重複事件，或一對多的合併。在移除任何資料之前，先定義一筆紀錄代表什麼。檢查識別碼和總計，以區分重複紀錄與重複值。

- <strong>遺漏資料</strong>: 遺漏資料可能造成不準確的結果，也可能導致結果品質不佳或產生偏差。有時可以透過「重新載入」資料、使用 Python 等程式和運算填補遺漏值，或直接移除該值及相關資料來解決。資料遺漏的原因很多，採取何種方式處理，可能取決於資料最初為何以及如何遺漏。 

## 探索 DataFrame 資訊
>
> **學習目標:** 完成本小節後，你應該能熟練地找出 pandas DataFrame 所儲存資料的一般資訊。

將資料載入 pandas 後，很可能會以 DataFrame 的形式呈現(請參閱先前的 [課程](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) 以了解詳細概述)。然而，如果 DataFrame 中的資料集有 60,000 列和 400 欄，你該如何開始了解自己處理的是什麼資料？幸好， [pandas](https://pandas.pydata.org/) 提供了一些便利工具，除了查看開頭和結尾的幾列資料，也能快速檢視 DataFrame 的整體資訊。

為了探索這項功能，我們將匯入 Python 的 scikit-learn 程式庫，並使用一個經典資料集： <strong>鳶尾花資料集</strong>.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |萼片長度 (公分)|萼片寬度 (公分)|花瓣長度 (公分)|花瓣寬度 (公分)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: 首先，使用 `info()` 方法列印 `DataFrame`中所含內容的摘要。來看看這個資料集，了解其中有哪些資料：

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

從中我們得知， <em>鳶尾花</em> 資料集有 150 筆資料，分布在四個欄位中，而且沒有空值。所有資料都以 64 位元浮點數儲存。

- **DataFrame.head()**: 接著，若要檢查 `DataFrame`的實際內容，我們會使用 `head()` 方法。來看看 `iris_df` 的前幾列資料：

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

- **DataFrame.tail()**: 相反地，若要檢查 `DataFrame`的最後幾列資料，我們會使用 `tail()` 方法：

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

> **重點整理:** 只要查看 DataFrame 的中繼資料，或其中開頭和結尾的幾個值，就能立即了解所處理資料的大小、形狀和內容。

## 處理遺漏資料
>
> **學習目標:** 完成本小節後，你應該知道如何取代或移除 DataFrame 中的空值。

許多資料集都含有遺漏值。處理方式會影響分析結果，以及根據分析所做出的決策。

你已經看過的一種標記是 `NaN`，也就是 Not a Number（非數值）。這是一種特殊的浮點數值，pandas 常用來表示遺漏的數值觀測值。

遺漏值標記會依資料型別而異：浮點數欄位通常使用 `NaN`，日期時間欄位使用 `NaT`，而 pandas 的可空型別可以使用 `pd.NA`。Python 的 `None` 也可能出現在物件欄位中，或轉換為該欄位的遺漏值標記。請使用 `isna()`/`notna()` 而不要直接將值與這些標記比較，並在選擇操作之前先檢查資料型別。

請在本課的 `NaN` 和 `None` 中探索 [筆記本](notebook.ipynb)。刻意設計的 `TypeError` 示範的是 NumPy 物件陣列，而不是所有 pandas 彙總運算的行為。

- <strong>偵測空值</strong>: 在 `pandas`中， `isnull()` 和 `notnull()` 是偵測空值的主要方法。兩者都會對資料傳回布林遮罩。我們將使用 `numpy` 來處理 `NaN` 值：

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

仔細查看輸出。零是有效數字，不是遺漏值。此處也會將空字串 `''` 視為已存在的值。如果你的資料來源以空字串表示「未知」，請記錄這項慣例，並在分析前明確地將其轉換為遺漏值標記。

接著，讓我們反過來使用這些方法，以更接近實際應用的方式操作。你可以直接將布林遮罩用作 ``Series`` 或 ``DataFrame`` 索引，這在嘗試處理個別遺漏值 (或已存在的) 值時很有用。

> <strong>重點整理</strong>: 使用 `isnull()` 和 `notnull()` 方法時，在 `DataFrame`中會產生類似的結果：它們會顯示結果及其索引，在你處理資料時能提供很大的幫助。

- <strong>移除空值</strong>: pandas 可以從 `Series` 中移除遺漏項目，也可以從 `DataFrame`中移除列或欄。不能只因資料集規模大就刪除資料：請先考慮資料遺漏的原因，以及移除資料是否會使結果產生偏差。若要查看此操作，請回到 `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

在將結果指定回變數之前， `example1.dropna()` 會選取與 `example1[example1.notnull()]`相同的值。指定結果會以篩選後的 Series 取代原變數；剩餘的索引標籤仍為 0 和 2。

由於 `DataFrame`是二維的，因此提供了更多移除資料的選項。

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

(你有注意到 pandas 將其中兩欄的型別向上轉型為浮點數，以容納 `NaN`嗎？)

你無法從 `DataFrame`中移除單一值，因此必須移除整列或整欄。根據你的作業內容，可能會想移除其中一種，因此 pandas 同時提供這兩種選項。在資料科學中，欄通常代表變數，而列代表觀測值，因此你更可能移除資料列； `dropna()` 的預設設定是移除包含任何空值的所有列：

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

如有需要，你也可以移除欄中的 NA 值。使用 `axis=1` 即可：

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

請注意，這可能會移除許多你原本想保留的資料，尤其是在較小的資料集中。如果你只想移除含有多個，甚至全部都是空值的列或欄，該怎麼做？你可以在 `dropna` 中使用 `how` 和 `thresh` 參數來指定設定。

預設情況下， `how='any'`。使用 `help(example2.dropna)` 檢視可用選項。設定 `how='all'` 後，只會移除值全部都是遺漏值的列或欄。讓我們在範例中新增一個完全缺失的欄：

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

此處的 `thresh` 參數能提供更細緻的控制：你可以設定列或欄至少需要有多少個 <em>非空值</em> 才會保留：

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

在這裡，第一列和最後一列都已被移除，因為它們各自只有兩個非空值。

- <strong>填補空值</strong>: 視您的資料集而定，有時以有效值填補空值，會比刪除它們更合理。您可以使用 `isnull` 就地完成這項操作，但這可能很費工，尤其是需要填補許多值時。由於這在資料科學中十分常見，pandas 提供了 `fillna`，它會傳回一份 `Series` 或 `DataFrame` 的副本，並將缺失值替換為您選擇的值。讓我們再建立一個範例 `Series` ，看看實際上如何運作。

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

您可以用單一值填補所有空值，例如 `0`:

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

您可以 <strong>向前填補</strong> 空值，也就是使用前一個有效值來填補空值：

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

您也可以 <strong>向後填補</strong> ，將下一個有效值往回傳遞，以填補空值：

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

對於一個 `DataFrame`，您可以指定一個 `axis` ，沿著該方向填補缺失值。再次使用 `example2` ：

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

這只是機械式的示範，並非建議將不相關欄位的值複製過來。用相鄰的族群欄位填補缺失的溫度毫無意義。只有在觀測資料的順序與意義都合理時，才使用向前填補。

> **重點:** 處理資料集中缺失值的方法有很多種。您採用的具體策略 (無論是移除缺失值、替換缺失值，甚至是如何替換) 都應由資料本身的特性決定。您處理和檢視資料集的次數越多，就越能掌握如何處理缺失值。

## 移除重複資料

> **學習目標:** 完成本小節後，您應能熟練地識別並移除 DataFrame 中的重複值。

除了缺失資料之外，您也常會在真實世界的資料集中遇到重複資料。幸運的是， `pandas` 提供了簡便的方法來偵測及移除重複項目。

- **識別重複項目： `duplicated`**: 您可以使用 pandas 中的 `duplicated` 方法輕鬆找出重複值。此方法會傳回布林遮罩，指出某個 `DataFrame` 是否與先前的項目重複。讓我們再建立一個範例 `DataFrame` 來看看實際效果。

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |字母|數字|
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

- **移除重複項目： `drop_duplicates`:** 會直接傳回一份副本，其中所有 `duplicated` 值都已 `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

和 `duplicated` 預設都會檢查所有欄位，但您可以指定只檢查 `drop_duplicates` 中的部分欄位。 `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **重點:** 移除重複資料前，請先調查重複記錄。重複的交易、測量值或相同名稱可能都是合理的。請先定義記錄的鍵值並確認對總計的影響；也請記錄任何被移除的資料列。


## 🚀 挑戰

所有討論過的教材都提供為 [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb)。此外，每個章節後都有練習，試著做做看!

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## 複習與自學

探索資料分析與建模前的資料準備方法有很多，而清理資料是重要的一步，必須親自動手操作。試試 Kaggle 的下列挑戰，探索本課未涵蓋的技巧。

- [資料清理挑戰：解析日期](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [資料清理挑戰：縮放與正規化資料](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## 作業

[評估表單資料](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->