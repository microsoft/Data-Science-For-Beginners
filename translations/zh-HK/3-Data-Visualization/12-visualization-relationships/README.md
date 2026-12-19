# 關係視覺化：所有 About Honey 🍯

|![ Sketchn註記者 [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-HK/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|關係視覺化－ _素描筆記： [@nitya](https://twitter.com/nitya)_ |

延續以大自然為主題的例子，使用一個源自以下機構資料集的數據，探索蜂蜜產量、蜂群數量、每群產量和價格之間的關係： [美國農業部](https://www.nass.usda.gov/About_NASS/index.php)。各列描述的是州份和年份，而非蜂蜜品種。

這個歷史數據集涵蓋 1998 至 2012 年間美國 44 個州的 626 項觀測資料，每列代表一個有申報的州份/年份。每年的涵蓋範圍各有不同。價格是每磅的名義美元價格 (未按通脹調整)；產量以磅計算，每群產量則以每個蜂群的磅數計算。這些觀測資料可顯示相關性，但無法證明蜜蜂健康狀況變化的成因，亦不能反映現今的狀況。

你可以探討同一州份的產量和價格如何變化，或比較不同州份每群蜂的產量。這段期間與有關以下情況的報告時間重疊： [蜂群崩壞失調症](https://npic.orst.edu/envir/ccd.html)，但此數據集並無直接量度該失調症、疾病或個別蜜蜂健康狀況的資料。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/22)

在本課中，你可以使用之前學過的 Seaborn，這是一個用來視覺化變數之間關係的實用程式庫。特別值得一提的是 Seaborn 的 `relplot` 函數，可透過散佈圖和折線圖快速視覺化「[統計關係](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)」，讓數據科學家更了解變數之間的關係。

## 散佈圖

使用散佈圖，按州份展示蜂蜜價格每年的變化。Seaborn 使用 `relplot`，可方便地將各州份的資料分組，並顯示類別和數值資料的資料點。 

先匯入資料和 Seaborn：

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

你會看到蜂蜜資料有幾個有趣的欄位，包括年份和每磅價格。讓我們按美國州份分組，探索這些資料：

| 州份 | 蜂群數 | 每群產量 | 總產量 | 庫存   | 每磅價格 | 產值 | 年份 |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| 阿拉巴馬州    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| 亞利桑那州    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| 阿肯色州    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| 加利福尼亞州    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| 科羅拉多州    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


建立基本散佈圖，展示蜂蜜每磅價格與其美國產地州份之間的關係。將 `y` 座標軸調整至足夠高，以顯示所有州份：

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![散佈圖 1](../../../../translated_images/zh-HK/scatter1.5e1aa5fd6706c5d1.webp)

現在使用蜂蜜色系展示相同資料，呈現價格隨年份的變化。你可以加入「hue」參數，逐年顯示變化：

> ✅ 對於年份等有序值，請選用明暗層次清晰、由淺至深的順序色盤。請參閱 [Seaborn 色盤指南](https://seaborn.pydata.org/tutorial/color_palettes.html)。保留圖例，並提供表格形式的替代內容；單靠顏色並非所有讀者都能理解。

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![散佈圖 2](../../../../translated_images/zh-HK/scatter2.c0041a58621ca702.webp)

請查看州份的實際數值，而不要只依賴顏色。亞利桑那州在這段期間末的名義價格高於期初，但並非每年都上升：

| 州份 | 蜂群數 | 每群產量 | 總產量 | 庫存  | 每磅價格 | 產值 | 年份 |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| 亞利桑那州    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| 亞利桑那州    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| 亞利桑那州    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| 亞利桑那州    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| 亞利桑那州    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| 亞利桑那州    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| 亞利桑那州    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| 亞利桑那州    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| 亞利桑那州    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| 亞利桑那州    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| 亞利桑那州    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| 亞利桑那州    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| 亞利桑那州    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| 亞利桑那州    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| 亞利桑那州    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


另一種表示年份的方法是使用點的大小，而非顏色。較大的點代表較後期年份，而非較高價格；水平位置仍然表示價格。加入大小圖例，有助讀者分辨這兩種編碼：

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

你會看到點的大小逐漸增加。

![散佈圖 3](../../../../translated_images/zh-HK/scatter3.3c160a3d1dcb36b3.webp)

產量變化能否幫助解釋價格模式？這是值得探討的問題，而非結論。單憑這些紀錄，無法區分供應、需求、通脹、申報方式變化或環境影響。先比較各年的摘要數據。

## 折線圖

問題：蜂蜜每磅價格是否逐年明顯上升？建立單一折線圖是最簡單的觀察方法：

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

整段期間內，各州份的平均價格整體上升，但並非每年都上升。例如，價格由約 $1.37/每磅（2002 年）升至 $1.49/每磅（2003 年），之後於 2004 年跌至 $1.28/每磅。2004 年有申報的州份數目亦由 44 個減至 41 個。

![折線圖 1](../../../../translated_images/zh-HK/line1.f36eb465229a3b1f.webp)

✅ 我們先明確地彙總資料，再繪圖： `mean_price` 是有申報州份價格的未加權平均值，並非按產量加權的全國價格。 `totalprod` 和 `numcol` 是有申報州份的總計。 `yieldpercol` 是總產量除以蜂群總數 (即按蜂群數加權的每群產量). `estimator=None, errorbar=None` 可避免再次彙總，或加入自助法信賴帶。各州份平均值的區間，並不能表示全國總量的不確定性。請參閱 [Seaborn 關係圖教學](https://seaborn.pydata.org/tutorial/relational.html).

2002 至 2003 年間，有申報州份的蜂蜜產量是增加還是減少？比較各年的總量：

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![折線圖 2](../../../../translated_images/zh-HK/line2.a5b3493dc01058af.webp)

產量由 2002 年的 171,265,000 磅增至 2003 年的 181,372,000 磅，兩年均有 44 個州份申報。這段期間的產量和各州份平均價格均有所上升；單純以「產量減少令價格上升」並不能解釋這項比較結果。

這項比較無法確定價格變化的原因。接下來，檢視州份層面的觀測資料，看看哪些模式被年度總量掩蓋。

## 分面網格

分 <strong>面網格</strong> 會按觀測資料組別，在不同面板中重複顯示相同圖表。此處每個面板代表一年，並使用相同的座標軸變數和刻度，方便比較。十五個年度面板已經不少：除非讀者仍能理解結果，否則避免同時按州份和年份拆分。

繼續使用 `relplot` 建立分面網格，這是 [Seaborn 文件](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

每個點代表一項州份/年份觀測資料。不要用線連接不同州份：它們在此座標軸上沒有自然的先後次序。比較每年的每群產量和蜂群數，每列排列三個分面：

![分面網格](../../../../translated_images/zh-HK/facet.6a34851dcd540050.webp)

留意蜂群數或每群產量異常偏高的州份，並對照表格核實感興趣的資料點。圖表面板看起來相似，並不能證明狀況沒有改變。

## 雙折線圖

雙 <strong>座標軸折線圖</strong> 共用一條水平軸，但為每個數據系列設定不同的垂直刻度。Matplotlib 的 [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) 可讓你比較蜂群總數和每群產量，兩者的單位各不相同。請按各自標示的座標軸讀取每條線：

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

![重疊圖表](../../../../translated_images/zh-HK/dual-line.a4c28ce659603fab.webp)

雙座標軸的刻度各自選定：線條交叉並不代表數值相等或存在因果關係。你可以嘗試改用垂直對齊的獨立圖表，以減少歧義。上方的歷史圖片展示較早期的版本；目前可執行的範例則明確顯示有申報州份的總量、加權每群產量，以及散佈圖分面。解讀時只限於 1998 至 2012 年期間，並留意 `annual['states']` 涵蓋範圍的變化。

蜜蜂，加油！!

🐝❤️

## 🚀 挑戰

在本課中，你進一步學習了散佈圖和折線圖網格的其他用途，包括分面網格。挑戰自己使用另一個數據集建立分面網格，也許可以選用之前課堂用過的數據集。留意建立圖表需要多少時間，並謹慎考慮需要繪製多少個網格。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## 複習與自學

折線圖可以很簡單，也可以相當複雜。請閱讀一些 [Seaborn 文件](https://seaborn.pydata.org/generated/seaborn.lineplot.html) ，了解建立折線圖的不同方法。試用文件列出的其他方法，改進你在本課建立的折線圖。

## 作業

[深入蜂巢探究](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->