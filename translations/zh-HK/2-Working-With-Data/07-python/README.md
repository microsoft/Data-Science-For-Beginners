# 處理數據：Python 與 Pandas 庫

| ![ 筆記手稿由 [(@sketchthedocs)](https://sketchthedocs.dev) 繪製 ](../../../../translated_images/zh-HK/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 使用 Python - _筆記手稿由 [@nitya](https://twitter.com/nitya) 繪製_                 |

[![介紹影片](../../../../translated_images/zh-HK/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

雖然資料庫提供了非常有效的方式來儲存資料並使用查詢語言取用，但最靈活的資料處理方式是撰寫自己的程式來操作資料。在很多情況下，使用資料庫查詢會是一個較有效率的方式。然而，在有些需要更複雜資料處理的情況下，SQL 並不容易達成。  
資料處理可以用任何程式語言來撰寫，但有些語言在處理資料方面屬於較高階。資料科學家通常偏好以下其中一種語言：

* **[Python](https://www.python.org/)**, 是一種通用程式語言，因簡單易用，常被視為最適合初學者的選擇之一。Python 有大量額外的程式庫，可協助你解決許多實際問題，例如從 ZIP 封存檔中擷取資料，或將圖片轉換成灰階。除了資料科學外，Python 亦常用於網頁開發。 
* **[R](https://www.r-project.org/)** 是一種為統計運算及繪圖而設計的程式語言及環境。其 CRAN 套件儲存庫提供許多分析工具。
* **[Julia](https://julialang.org/)** 是一種為高效能數值運算而設計的通用語言。效能取決於實作方式和工作負載，而不只是語言本身。

本課程將聚焦於使用 Python 進行簡單資料處理。我們假設你具備基本的 Python 知識。如果你想更深入了解 Python，可以參考以下資源：

* [以海龜圖形與分形趣學 Python](https://github.com/shwars/pycourse) - GitHub 上快速入門 Python 程式設計課程  
* [開始使用 Python](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) 微軟學習平台學習路徑  

資料有許多形式。本課程將考慮三種資料形式 — <strong>表格資料</strong>、<strong>文字</strong> 與 <strong>圖片</strong>。

我們將著重在幾個資料處理示例，而非全面介紹所有相關函式庫。這樣能讓你了解可行的主要方法，並知道未來需找解決方案時的方向。  

> <strong>最重要的建議</strong>：當你需要對資料執行某些不懂的方法時，嘗試上網搜尋。[Stackoverflow](https://stackoverflow.com/) 通常有很多有用的 Python 程式碼範例，涵蓋多數常見任務。  



## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## 學習目標及先備知識

你會按索引對齊 Series、篩選及分組 DataFrame、處理按時間索引的計數，並擷取簡單的詞項共現。基本 Python 知識及根目錄的 requirements 是先決條件。請在本課程目錄執行 notebooks；嘗試使用可選的外部資料前，先使用本機的歷史/合成輸入資料。

## 表格資料與資料框

當我們談到關聯式資料庫時，你已經接觸過表格資料。當資料繁多且分散於多個相互關聯的表格中，使用 SQL 工作肯定更合理。然而，有很多情況是我們擁有一個資料表，想從中獲得關於資料的 <strong>理解</strong> 或 <strong>洞見</strong>，例如分佈、變數間的關聯等。在資料科學中，我們經常需要對原始資料做出轉換，接著做視覺化。上述兩步驟均可輕鬆用 Python 完成。  

Python 中有兩個最實用的函式庫可助你處理表格資料：

* **[Pandas](https://pandas.pydata.org/)** 允許你操作所謂的 <strong>資料框</strong>（Dataframes），類似關聯資料表。你可以設定命名欄位，並對列、欄及整體資料框執行不同操作。  
* **[Numpy](https://numpy.org/)** 是一個用於處理 <strong>張量</strong>，即多維 <strong>陣列</strong> 的函式庫。陣列中所有值具有相同底層型態，結構較資料框簡單，數學運算較多且負擔較小。  

還有幾個你應該了解的函式庫：

* **[Matplotlib](https://matplotlib.org/)** 是資料視覺化及繪圖函式庫  
* **[SciPy](https://www.scipy.org/)** 提供額外科學計算功能。我們在談論機率與統計時已接觸此函式庫  

以下是你通常在 Python 程式開頭用來匯入這些函式庫的程式碼：

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas 以幾個基本概念為核心。

### 系列 (Series)

**Series** 是一列值的序列，類似串列或 numpy 陣列。主要差別是系列有個 <strong>索引</strong>，對系列執行運算（例如加法）時會考慮索引。索引可以很簡單，比如整數行號（預設由串列或陣列建立系列時使用的索引），也可以有複雜結構，如日期區間。  

> <strong>注意</strong>：在附贈筆記本 [`notebook.ipynb`](notebook.ipynb) 中，有些 Pandas 的入門程式碼。我們此處僅概述部分範例，你完全可以查看完整筆記本。  

舉個例子：我們想分析冰淇淋店的銷售情況。生成一段期間內每日銷售量（售出商品數量）的系列：  

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![時間序列圖](../../../../translated_images/zh-HK/timeseries-1.80de678ab1cf727e.webp)

假設每週我們都會為朋友聚會額外準備 10 包冰淇淋。我們可建立另一個以週為索引的系列，來展示此情況：  

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

兩個系列相加可得總數：  

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![時間序列圖](../../../../translated_images/zh-HK/timeseries-2.aae51d575c55181c.webp)

> <strong>注意</strong> ， `items_sold + additional_items` 會產生 `NaN` (<em>非數字</em>) 在日期未包含於 `additional_items`。pandas 會按日期標籤對齊兩個 Series。此處 `fill_value=0` 是合適的，因為沒有每週記錄代表額外包裝數量為零，而不是銷售數量未知。

對時間序列，我們也能以不同時間間隔 <strong>重取樣</strong>。例如，我們想算每月銷售量平均，可用如下程式碼：  

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![月平均時間序列](../../../../translated_images/zh-HK/timeseries-3.f3147cbc8c624881.webp)

### 資料框 (DataFrame)

資料框本質上是具有相同索引的一組系列組合。我們可以將多個系列組合成資料框：  

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

這會建立一個橫向表格如下：  

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

我們也可以用系列當作欄，利用字典指定欄名：  

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

這會得到如下表格：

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

<strong>注意</strong>，我們也可以透過轉置前一表格來得到這樣的欄列排版，例如寫成  

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

`.T` 表示將資料框轉置，即將行列互換，而 `rename` 可重命名欄位以符合前例。  

以下為資料框可執行的一些重要操作：

<strong>欄位選擇</strong>。我們可以用 `df['A']` 選取單一欄，該操作回傳一個系列。也能用 `df[['B','A']]` 選取多個欄，回傳另一資料框。  

<strong>根據條件篩選行</strong>。例如想保留欄 `A` 大於 5 的行，可寫成 `df[df['A']>5]`。  

> <strong>注意</strong>：篩選結果的運作方式如下：表達式 `df['A']<5` 會回傳一個布林系列，指出原系列中每個元素是否符合條件。以布林系列索引時，會回傳符合條件的資料框子集。因此不能直接用 Python 的一般布林運算，例如寫 `df[df['A']>5 and df['A']<7]` 是錯誤的。正確應用是使用 `&` 運算子，寫成 `df[(df['A']>5) & (df['A']<7)]`（<em>括號不可省略</em>）。  

<strong>建立新計算欄位</strong>。可使用直覺式表達式輕鬆為資料框建立新欄：  

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

此範例計算 A 欄與其平均值的偏差。實際上是在計算系列，再將該系列指派給左邊，形成新欄。因此，不能使用不支援系列的運算，下例即錯誤：  

```python
# 錯誤的程式碼 -> df['ADescr'] = "Low" 如果 df['A'] < 5 否則 "Hi"
df['LenB'] = len(df['B']) # <- 錯誤的結果
``` 

後者範例雖符合語法，但會產生錯誤結果，因為它將系列 B 的長度指派給所有欄位，而非我們想要的個別元素長度。  

若要計算像這樣的複雜表達式，可用 `apply` 函數。上例改寫如下：  

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# 或者
df['LenB'] = df['B'].apply(len)
```

以上操作完成後，我們會得到以下資料框：  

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

<strong>用數字選取行</strong> 可以用 `iloc` 結構。例如，要選取前 5 行：  

```python
df.iloc[:5]
```

<strong>群組</strong> 經常用來達成類似 Excel 中 <em>樞紐分析表</em> 功能。假設想算同一個 `LenB` 下欄 `A` 的平均值，可透過依 `LenB` 分組並呼叫 `mean`：  

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

若想同時計算平均與組內元素數量，可用更複雜的 `aggregate` 函數：  

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

結果為下表：  

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### 取得資料

我們已了解如何從 Python 物件建立 Series 和 DataFrame。資料亦可以來自 CSV 檔案。在本課程目錄中執行以下指令，載入隨附的蜂蜜資料集：

```python
df = pd.read_csv('../../data/honey.csv')
```

我們將在「挑戰」部分看到更多載入數據的範例，包括從外部網站抓取數據


### 列印與繪圖

數據科學家經常需要探索數據，因此能夠視覺化數據非常重要。當 DataFrame 很大時，我們通常只想列印前幾行以確認一切是否正確。這可以通過呼叫 `df.head()` 完成。如果你是從 Jupyter Notebook 執行，它會以漂亮的表格形式列出 DataFrame。

我們也見過使用 `plot` 函數來視覺化某些欄位。雖然 `plot` 對許多任務很有用，且透過 `kind=` 參數支援多種圖表類型，但你也可以隨時使用原生 `matplotlib` 庫來繪製更複雜的圖形。我們會在後續課程中詳細介紹數據視覺化。

本概述涵蓋了 Pandas 的大多數重要概念，然而該庫功能非常豐富，你可以用它做的事不勝枚舉！現在，讓我們將這些知識應用到具體問題的解決中。

## 🚀 挑戰 1：分析 COVID 傳播

首先探索 **歷史通報的 COVID-19 個案**, 使用隨附的 Johns Hopkins CSSE 快照，涵蓋 **2020 年 1 月 22 日至 6 月 15 日**. 該 [上游儲存庫](https://github.com/CSSEGISandData/COVID-19) 於 2023 年 3 月 10 日停止每日更新。這些是通報數字，並非所有感染個案或目前的監測數據。筆記本會顯示其日期範圍並讀取本機人口查詢表，因此預設分析可離線運作。

因為我們想演示如何處理數據，邀請你打開 [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) 從上到下閱讀。你也可以執行儲存格，並挑戰我們最後留給你的練習。

![COVID 傳播](../../../../translated_images/zh-HK/covidspread.f3d131c4f1d260ab.webp)

> 如果你不知道如何在 Jupyter Notebook 中執行程式碼，可參考[這篇文章](https://soshnikov.com/education/how-to-execute-notebooks-from-github/)。

## 處理非結構化數據

雖然數據經常是以表格形式出現，但在某些情況下我們需要處理較不結構化的數據，例如文字或影像。此時，為了應用之前所學的數據處理技術，我們需要以某種方式<strong>提取</strong>結構化數據。以下是幾個範例：

* 抽取文字中的關鍵字，並查看這些關鍵字出現的頻率
* 使用神經網絡擷取圖片中物件的相關資訊
* 擷取圖片尺寸或物件標籤，同時檢查權限及不確定性

## 🚀 挑戰 2：分析 COVID 研究論文

練習文字處理，使用八篇 <strong>虛構摘要</strong> 嵌入筆記本中。這個小型、採用儲存庫授權的測試資料集，讓預設練習無需大型下載即可重現。它並非真實的生物醫學語料庫，亦不能支援治療建議。

可選的真實數據路徑會使用歷史上的 [CORD-19 dataset](https://github.com/allenai/cord19)。其最終版本於 **2022 年 6 月 2 日**, ，據其維護者所述，已索引論文超過一百萬篇。請取得 `metadata.csv` ，可從官方發布說明或 Kaggle 取得 (（可能需要註冊）)，檢視數據集及個別論文的授權條款，並將 `CORD19_METADATA` 設定為本機 CSV 路徑。記錄來源網址、發布日期、位元組大小及 SHA-256 摘要值。最終完整封存檔列出的大小為 **18.7 GB**; ；切勿僅為取得中繼資料而下載全文。系統不會自動進行外部下載。

兩條路徑都需要 `abstract` 及 `publish_time` 欄。缺少摘要時會以空文字代替；無法解析的日期會被回報，並從按日期分析中剔除，但不會從所有詞語計數中剔除。筆記本會計算完整詞語的提及次數，並產生一個 **11 × 7 非負共現矩陣**. 共同提及並不代表某種藥物能治療某種病症；否定語句、出版偏差及出版量變化都很重要。為了令圖表更平滑，不會刪除一月份的計數。

打開 [`notebook-papers.ipynb`](notebook-papers.ipynb) 從上到下閱讀。你也可以執行儲存格，並挑戰我們最後留給你的練習。

![COVID 醫療處理](../../../../translated_images/zh-HK/covidtreat.b2ba59f57ca45fbc.webp)

## 處理影像數據

近來，有非常強大的 AI 模型被開發出來，使我們能夠理解影像。有許多任務可以使用預訓練神經網路或雲端服務來解決。一些範例包括：

* <strong>圖像分類</strong> 將圖像歸類至預先定義的類別。
* <strong>物件偵測</strong> 定位物件並預測其類別。
* <strong>人臉偵測</strong> 定位人臉；這與識別人物不同，亦不會確定其情緒、性別認同或年齡。

這些是可選概念，並非佈建雲端服務的必要條件。至於 [AI for Beginners 電腦視覺課程](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) ，則提供補充性的概念學習路徑。本課程在後續雲端練習中仍採用傳統資料科學和 Azure Machine Learning。

**服務備註 (已於2026年12月審閱):** Face API 的 [屬性文件](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) 指出情緒和性別功能已停用，而年齡相關功能則受到限制。請勿依從承諾可不受限制地進行推斷的舊版工作坊。在考慮使用生物特徵服務前，請先查閱 [最新概覽](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) 及 [有限存取政策](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) 。識別功能設有資格和審批要求。請取得適當同意、盡量縮短資料保留時間，並避免根據外貌推斷他人的內在狀態。

## 結論

無論你已經擁有結構化或非結構化數據，使用 Python 都能完成與數據處理與理解相關的所有步驟。這很可能是最靈活的數據處理方式，這也是大多數數據科學家將 Python 作為主要工具的原因。如果你對數據科學歷程認真投入，深入學習 Python 應該是個好主意！

## [課後小測](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## 複習與自學

<strong>書籍</strong>

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

<strong>線上資源</strong>

* 官方 [10 分鐘學習 Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) 教學
* [Pandas 視覺化文件](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [初學者機器學習：為迴歸準備資料](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) 將這些表格和圖表連繫至傳統預測；這是補充內容，並非本課程的替代品。

### 設定及參考結果

使用根目錄的 [安裝指南](../../INSTALLATION.md) 及 requirements，然後從此課程目錄執行 Python 筆記本。沒有任何筆記本會安裝套件。基本分組範例會明確選取數值型 `A` and `DivA` 欄位；分組計數總和為九。 `ME` 是月末重採樣頻率。COVID 和 synthetic-papers 路徑不需要網絡連線。

可選的 [R 筆記本](R/notebook.ipynb) 使用 R 核心及 `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`，以及 `repr` 套件。請從 `R`執行；它使用產生的資料，且未經 Python 執行驗證。請按照 R 環境的指示，在筆記本外安裝 R 相依套件。

有了 `Rscript` 以及那六個已可用的套件，請從存放庫根目錄執行無需安裝的驗證關卡：

```shell
python 2-Working-With-Data/tests/validate_r.py
```

runner 只會使用 Python 標準函式庫，原封不動地擷取每個 R 程式碼儲存格，然後呼叫 `Rscript --vanilla` 並以此筆記本的 `R` 目錄作為其工作目錄。它會檢查閏年日期、52 次星期日遞增、缺失值處理、月平均值、群組平均值/計數，以及五張單頁 PDF 圖表。可見的 ggplot 運算式會明確印出，與筆記本的顯示行為一致。它絕不會填寫練習、安裝套件或編輯筆記本。

產物會儲存在其下的一個唯一目錄中 `2-Working-With-Data/tests/artifacts`；使用 `--output-dir <directory>` 以選擇其他產物根目錄。缺少 R 或套件時會回報 <strong>受阻</strong> ，並以非零狀態結束，而非通過。執行逾時為 180 秒。結構測試可在不使用 R 的情況下透過 `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`，但它們並 <strong>不</strong> 能證明 R 範例會執行。

**學習 Python**

* [用烏龜圖形與分形有趣學習 Python](https://github.com/shwars/pycourse)
* [Python 初學者入門](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) 微軟學習路徑（Microsoft Learn）

## 作業

[為上述挑戰做更詳細的數據研究](assignment.md)

## 版權聲明

本課程由 [Dmitry Soshnikov](http://soshnikov.com) ♥️ 撰寫

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->