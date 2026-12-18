# 處理數據：Python 與 Pandas 函式庫

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-MO/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 使用 Python - _由 [@nitya](https://twitter.com/nitya) 製作的 Sketchnote_                 |

[![介紹視頻](../../../../translated_images/zh-MO/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

雖然資料庫提供非常有效的方式來存儲數據並使用查詢語言進行查詢，但最靈活的數據處理方式是撰寫自己的程式來操作數據。在許多情況下，使用資料庫查詢會是更有效的方法，但在某些需要更複雜數據處理的場合，SQL 並不容易完成這些工作。 
數據處理可以用任何程式語言來編程，但有些語言在處理數據方面層次較高。數據科學家通常偏好以下幾種語言：

* **[Python](https://www.python.org/)**, 一種通用程式語言，因簡單易用，常被視為最適合初學者的選擇之一。Python 有許多額外的程式庫，可協助你解決各種實際問題，例如從 ZIP 封存檔中擷取資料，或將圖片轉換為灰階。除了資料科學之外，Python 亦常用於網頁開發。 
* **[R](https://www.r-project.org/)** 是一種為統計計算及圖形設計的程式語言和環境。其 CRAN 套件儲存庫提供多種分析工具。
* **[Julia](https://julialang.org/)** 是一種通用程式語言，專為高效能數值運算而設計。效能取決於實作方式及工作負載，而非單由程式語言決定。

本課程將專注於使用 Python 進行簡單的數據處理。我們假設你對該語言已有基本了解。如果想更深入了解 Python，可以參考以下資源：

* [用海龜圖形與分形趣味學 Python](https://github.com/shwars/pycourse) - 基於 GitHub 的 Python 編程快速入門課程
* [你的第一步 Python 學習之路](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) — Microsoft Learn 平台學習路徑

數據可以有多種形式。在本課程，我們會考慮三種數據形式—<strong>表格數據</strong>、<strong>文字</strong>及<strong>圖像</strong>。

我們會專注於數個數據處理示例，而非全面介紹所有相關函式庫。這讓你能抓住核心概念，並了解在需要時如何尋找解決方案。

> <strong>最有用的建議</strong>。當你需要執行某項數據操作卻不知如何下手時，嘗試在網路上搜尋。 [Stackoverflow](https://stackoverflow.com/) 通常包含大量 Python 範例程式碼，適用於許多常見任務。 



## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## 學習目標及先備知識

按索引對齊 Series、篩選及分組 DataFrame、處理按時間索引的計數，並擷取簡單的詞語共現。基本 Python 知識及根目錄的 requirements 為先決條件。請從本課程目錄執行 notebooks；在嘗試使用可選的外部資料前，先使用本地的歷史/合成輸入資料。

## 表格數據與資料框 (Dataframes)

對於關聯式數據庫的介紹中，你已經遇過表格數據。當數據量大且包含許多不同聯繫的表格時，使用 SQL 來處理數據絕對是合理的。然而，有很多情況下，我們有一張數據表，需要獲得關於這些數據的<strong>理解</strong>或<strong>洞察</strong>，例如分布、數值間的相關性等等。在數據科學中，經常需要對原始數據做轉換，並接著以視覺化呈現。這兩個步驟都可以用 Python 輕易完成。

在 Python 中，有兩個非常有用的函式庫能幫助你處理表格數據：

* **[Pandas](https://pandas.pydata.org/)** 允許你操作所謂的 **Dataframes**，與關聯式資料表類似。你可以擁有命名的欄位，並對列、欄及整個 Dataframe 執行不同操作。 
* **[Numpy](https://numpy.org/)** 是一個用於處理 <strong>張量</strong>（多維 <strong>陣列</strong>）的函式庫。陣列的所有元素類型相同，結構比 Dataframe 簡單，但是擁有更多數學運算功能，且造成的運算負擔較輕。

你還應該知道另外幾個函式庫：

* **[Matplotlib](https://matplotlib.org/)** 是用於數據視覺化與繪製圖表的函式庫
* **[SciPy](https://www.scipy.org/)** 提供一些額外的科學運算函式庫，我們在討論機率與統計時已經涉及過

下面是一段你一般會在 Python 程式開頭用來匯入這些函式庫的程式碼：

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas 是圍繞幾個基本概念運作。

### 序列 (Series)

**Series** 是一組值的序列，類似於列表或 numpy 陣列。主要差別是 Series 具有<strong>索引值</strong>，當我們對 Series 進行運算（例如相加）時，索引會被考慮在內。索引可以是簡單的整數列號（在用列表或陣列建立 Series 時預設使用的索引），也可以是複雜結構，如日期區間。

> <strong>注意</strong>：附帶的筆記本檔 [`notebook.ipynb`](notebook.ipynb) 中包含一些初學 Pandas 的程式碼範例。我們此處只概述部分範例，你當然可以查看完整筆記本。

以一個例子說明：我們想分析冰淇淋店的銷售情況。生成一段銷售數量（每天售出數量）的序列如下：

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![時間序列圖](../../../../translated_images/zh-MO/timeseries-1.80de678ab1cf727e.webp)

假設我們每週都組織一次朋友聚會，會額外備 10 盒冰淇淋。我們可以建立另一個以週為索引的 Series 來示範此情況：

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

兩個 Series 相加，得到總銷售數量：

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![時間序列圖](../../../../translated_images/zh-MO/timeseries-2.aae51d575c55181c.webp)

> <strong>請注意</strong> ， `items_sold + additional_items` 會產生 `NaN` (<em>非數值</em>) 在未收錄於 `additional_items`的日期上。pandas 會按日期標籤對齊兩個 Series。此處 `fill_value=0` 是合適的，因為沒有每週記錄代表額外包裝數量為零，而非銷售數量未知。

對時間序列數據，我們還可以根據不同時間間隔重採樣。例如，我們想計算每月平均銷售量，可用以下程式碼：

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![每月平均時間序列](../../../../translated_images/zh-MO/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

DataFrame 本質上是具有相同索引的多個 Series 集合。我們可以把幾個 Series 合在一起形成 DataFrame：

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

此操作會生成類似下面的橫向表格：

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

也可以用 Series 作為欄位，並用字典指定欄名：

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

這會產生如下表格：

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | I      |
| 1   | 2   | like   |
| 2   | 3   | to     |
| 3   | 4   | use    |
| 4   | 5   | Python |
| 5   | 6   | and    |
| 6   | 7   | Pandas |
| 7   | 8   | very   |
| 8   | 9   | much   |

<strong>注意</strong> 我們也可以通過轉置前面的表格來獲得這種表格佈局，例如寫成

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

其中 `.T` 表示對 DataFrame 進行轉置操作，即變換列和行，而 `rename` 操作則允許我們重新命名欄位以符合之前的例子。

以下是一些 DataFrame 上最重要的操作：

<strong>欄位選擇</strong>。我們可以用 `df['A']` 選擇單一欄位，會回傳 Series。也可以選擇多欄位組成另一個 DataFrame，寫為 `df[['B','A']]`。

<strong>過濾</strong> 特定條件的列。例如，保留欄 `A` 大於 5 的行，可寫 `df[df['A']>5]`。

> <strong>注意</strong>：過濾的運作方式是這樣的。`df['A']<5` 會回傳布林 Series，表示原來 `df['A']` 每個元素是否為真 (True) 或假 (False)。當布林序列作為索引時，會回傳 DataFrame 中該條件為真的行子集。因此不能寫任意 Python 布林表達式，例如 `df[df['A']>5 and df['A']<7]` 是錯誤的。要使用布林 Series 的特殊運算符 `&`，寫成 `df[(df['A']>5) & (df['A']<7)]` (<em>括號很重要</em>)。

<strong>創建可計算的新欄位</strong>。我們可以用直觀的表達式輕鬆在 DataFrame 中新增可以計算的欄位：

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

此範例計算 A 欄與其平均值的差異。實際執行的是先計算一個 Series，然後將它賦值給左邊，形成另一欄位。因此不能使用不適合於 Series 的任意運算。例如，下面程式碼就是錯誤的：

```python
# 錯誤代碼 -> df['ADescr'] = "Low" 如果 df['A'] < 5 否則 "Hi"
df['LenB'] = len(df['B']) # <- 錯誤結果
``` 

儘管語法正確，但結果錯誤，因為它將 Series `B` 的長度賦予欄位所有值，而非我們預期中每個元素的長度。

若需計算複雜表達式，可以用 `apply` 函數。上述例子改寫如下：

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# 或者
df['LenB'] = df['B'].apply(len)
```

執行上述操作後，我們將得到如下 DataFrame：

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | I      | -4.0 | 1    |
| 1   | 2   | like   | -3.0 | 4    |
| 2   | 3   | to     | -2.0 | 2    |
| 3   | 4   | use    | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | and    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | very   | 3.0  | 4    |
| 8   | 9   | much   | 4.0  | 4    |

<strong>根據數字選擇行</strong> 可以用 `iloc` 語法。例如，選擇前 5 行：

```python
df.iloc[:5]
```

<strong>分組</strong>  常用於取得類似 Excel 透視表結果。假設我們想計算每一個 `LenB` 數值下 `A` 欄的平均值。把 DataFrame 依 `LenB` 分組，再呼叫 `mean`：

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

如果要計算平均值與群組內元素數量，則可用更複雜的 `aggregate` 函數：

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

會得到以下表：

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### 取得數據

我們已了解如何從 Python 物件建立 Series 和 DataFrame。資料亦可來自 CSV 檔案。在本課程目錄中執行以下指令，載入隨附的蜂蜜資料集：

```python
df = pd.read_csv('../../data/honey.csv')
```

我們將會看到更多載入數據的例子，包括從外部網站獲取數據，在「挑戰」部分中展示


### 列印與繪圖

資料科學家經常需要探索數據，因此能夠視覺化是很重要的。當 DataFrame 很大時，很多時候我們只想透過列印前幾行來確保一切正確。這可以透過呼叫 `df.head()` 來完成。如果你在 Jupyter Notebook 中執行，它會以漂亮的表格形式列印出 DataFrame。

我們也看過使用 `plot` 函數來視覺化一些欄位。雖然 `plot` 對許多任務非常有用，並且透過 `kind=` 參數支援很多不同圖表類型，但你總可以使用原生 `matplotlib` 庫來繪製更複雜的東西。我們會在後續課程中詳細介紹資料視覺化。

這個概覽涵蓋了 Pandas 最重要的概念，然而，這個庫非常豐富，你可以用它做的事情沒有上限！現在讓我們將這些知識應用於解決具體問題。

## 🚀 挑戰 1：分析 COVID 傳播

首先，探索 **過往呈報的 COVID-19 個案**, 使用隨附的 Johns Hopkins CSSE 快照，涵蓋 **2020 年 1 月 22 日至 6 月 15 日**. 該 [上游儲存庫](https://github.com/CSSEGISandData/COVID-19) 於 2023 年 3 月 10 日停止每日更新。這些是呈報數字，並非所有感染個案或目前的監測數據。筆記本會顯示其日期範圍，並讀取本機人口查詢表，因此預設分析可在離線狀態下運作。

既然我們想展示如何處理數據，邀請你打開 [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb)，從頭到尾閱讀。你也可以執行程式碼區塊，完成我們在結尾留給你的挑戰。

![COVID 傳播](../../../../translated_images/zh-MO/covidspread.f3d131c4f1d260ab.webp)

> 如果你不知如何在 Jupyter Notebook 中運行程式碼，可以參考[這篇文章](https://soshnikov.com/education/how-to-execute-notebooks-from-github/)。

## 處理非結構化數據

雖然數據通常是表格式，但有些情況我們需要處理較不結構化的數據，如文字或影像。在這種情況下，要應用上述資料處理技巧，我們必須以某種方式<strong>提取</strong>結構化數據。以下是幾個例子：

* 從文字中提取關鍵詞，並查看這些關鍵詞出現的頻率
* 使用神經網絡提取圖片中物件的資訊
* 提取圖片尺寸或物件標籤，同時檢查權限和不確定性

## 🚀 挑戰 2：分析 COVID 相關論文

練習文字處理，使用八篇 <strong>虛構摘要</strong> 嵌入筆記本中。這個小型、採用儲存庫授權的測試資料集，令預設練習可重現，而且無需大量下載。它並非真實的生物醫學語料庫，亦不能支持治療建議。

可選的真實資料路徑會使用歷史上的 [CORD-19 資料集](https://github.com/allenai/cord19)。其最終版本於 **2022年6月2日**, ，據其維護者稱，索引論文超過一百萬篇。請下載 `metadata.csv` ，可從官方發佈指引或 Kaggle 取得 (可能需要註冊)，檢視資料集及各篇論文的授權條款，並將 `CORD19_METADATA` 設為本機 CSV 路徑 **18.7 GB**; 避免只為取得中繼資料而下載全文。系統不會自動從外部下載資料。

兩條路徑均需要 `abstract` 及 `publish_time` 欄位。缺失的摘要會轉為空文字；無法解析的日期會被回報，並從按日期分析中剔除，而非從所有詞語計數中剔除。筆記本會計算完整詞提及次數，並產生一個 **11 × 7 非負共現矩陣**. 共同提及並不代表某種藥物可治療某種疾病；否定語句、出版偏差及出版量變化都很重要。為了令圖表更平滑，不會刪除一月份的計數。

打開 [`notebook-papers.ipynb`](notebook-papers.ipynb) 並從頭讀到尾。你同樣可以執行區塊，並完成我們在結尾留給你的挑戰。

![COVID 醫療治療](../../../../translated_images/zh-MO/covidtreat.b2ba59f57ca45fbc.webp)

## 處理影像數據

最近，強大的 AI 模型問世，讓我們能夠理解影像。有許多任務可以用預訓練神經網路或雲端服務解決。以下是幾例：

* <strong>影像分類</strong> 將影像歸類至預先定義的類別。
* <strong>物件偵測</strong> 定位物件並預測其類別。
* <strong>人臉偵測</strong> 定位人臉；這與識別某人身份不同，也不能判定其情緒、性別認同或年齡。

這些是可選概念，並非配置雲端服務的必要條件。至於 [AI for Beginners 的電腦視覺課程](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) 則提供補充性的概念學習路徑。本課程在後續的雲端練習中，仍會採用傳統資料科學及 Azure Machine Learning。

**服務備註 (於2026年12月審閱):** Face API 的 [屬性文件](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) 指出情緒及性別功能已停止提供，而年齡相關功能則受到限制。請勿遵循聲稱可不受限制地進行推斷的舊工作坊。在考慮使用生物特徵服務前，請查閱 [最新概覽](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) 及 [受限存取政策](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) 。識別功能設有資格及審批要求。請取得適當同意、盡量減少資料保留時間，並避免根據外表推斷他人的內在狀態。

## 結論

無論你已有結構化或非結構化數據，都能利用 Python 執行與數據處理與理解相關的所有步驟。這應該是最具彈性的數據處理方法，這也是多數資料科學家將 Python 作為主要工具的原因。如果你真正嚴肅看待資料科學旅程，深入學習 Python 大概是個好主意！

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## 複習與自學

<strong>書籍</strong>

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

<strong>線上資源</strong>

* 官方 [10 分鐘學會 Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) 教學
* [Pandas 視覺化文件](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [初學者機器學習：為迴歸準備資料](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) 將這些表格和圖表與傳統預測連繫起來；這是補充內容，並非本課程的替代品。

### 設定及參考結果

使用根目錄的 [安裝指南](../../INSTALLATION.md) 及要求，然後在本課程目錄中執行 Python notebooks。沒有任何 notebook 會安裝套件。基本分組範例會明確選取數值型 `A` 及 `DivA` 欄位；分組計數總和為九。 `ME` 是月末重採樣頻率。COVID 和合成論文路徑不需要網絡。

可選用的 [R 筆記本](R/notebook.ipynb) 使用 R 核心及 `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`，以及 `repr` 套件。從 `R`；它使用產生的資料，且未經 Python 執行驗證。請按照 R 環境的指示，在筆記本以外安裝 R 相依套件。

在 `Rscript` 和那六個套件都已可用的情況下，從儲存庫根目錄執行毋須安裝的驗證關卡：

```shell
python 2-Working-With-Data/tests/validate_r.py
```

執行程式只使用 Python 標準程式庫，原樣擷取每個 R 程式碼儲存格，然後呼叫 `Rscript --vanilla` 並以此筆記簿的 `R` 目錄作為其工作目錄。它會檢查閏年日期、52 次星期日遞增、缺失值處理、每月平均值、分組平均值/計數，以及五張單頁 PDF 圖表。明確印出可見的 ggplot 表達式，以配合筆記簿的顯示行為。它不會填寫練習、安裝套件或修改筆記簿。

產物會儲存在以下位置底下的一個唯一目錄中 `2-Working-With-Data/tests/artifacts`；使用 `--output-dir <directory>` 可選擇另一個產物根目錄。若缺少 R 或套件，會回報 **BLOCKED** ，並以非零狀態結束，而非視為通過。執行逾時為 180 秒。結構測試可在沒有 R 的情況下使用 `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`，但它們 <strong>並不</strong> 能證明 R 範例可以執行。

**學習 Python**

* [用烏龜繪圖和分形趣味學 Python](https://github.com/shwars/pycourse)
* [用 Python 起步](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Microsoft Learn 學習路徑 [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## 作業

[對上述挑戰做更詳細的數據研究](assignment.md)

## 作者名單

本課程由 [Dmitry Soshnikov](http://soshnikov.com) 以 ♥️ 撰寫

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->