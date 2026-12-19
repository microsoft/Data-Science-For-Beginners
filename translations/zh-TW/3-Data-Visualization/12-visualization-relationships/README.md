# 視覺化關係：所有 About Honey 🍯

|![ Sketchn註記作者 [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-TW/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|視覺化關係－ _圖解筆記作者 [@nitya](https://twitter.com/nitya)_ |

延續以自然為主題的範例，使用取自 [美國農業部](https://www.nass.usda.gov/About_NASS/index.php)的資料集，探索蜂蜜產量、蜂群數量、單位蜂群產量與價格之間的關係。各列描述的是州和年份，而非蜂蜜品種。

這份歷史資料集涵蓋 1998 至 2012 年間美國 44 個州的 626 筆觀測資料，每列代表一個回報州/年份。各年的涵蓋範圍不一。價格為每磅名目美元 (未經通膨調整)；產量以磅計，單位蜂群產量以每群蜂的磅數計。這些觀測資料可呈現關聯性，但無法證明蜂群健康變化的成因，也無法描述今日的狀況。

你可以探討各州的產量與價格如何變化，或比較各州每群蜂的產量。此期間與相關報告所述的 [蜂群崩壞症候群](https://npic.orst.edu/envir/ccd.html)時間重疊，但這份資料集沒有直接記錄該症候群、疾病或個別蜜蜂健康狀況的測量資料。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/22)

在本課中，你可以使用之前學過的 Seaborn，這是一個很適合用來視覺化變數間關係的函式庫。特別值得一提的是 Seaborn 的 `relplot` 函式，可快速繪製散佈圖和折線圖，以視覺化「[統計關係](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)」，協助資料科學家更了解變數之間的關聯。

## 散佈圖

使用散佈圖呈現各州蜂蜜價格逐年變化的情形。Seaborn 使用 `relplot`能方便地將各州資料分組，並顯示類別與數值資料的資料點。 

首先匯入資料和 Seaborn：

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

你會發現蜂蜜資料有幾個有趣的欄位，包括年份和每磅價格。讓我們依美國各州分組來探索這些資料：

| 州 | 蜂群數量 | 單位蜂群產量 | 總產量 | 庫存   | 每磅價格 | 產值 | 年份 |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| 阿拉巴馬州    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| 亞利桑那州    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| 阿肯色州    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| 加州    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| 科羅拉多州    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


建立基本散佈圖，呈現蜂蜜每磅價格與其美國產地州別之間的關係。請將 `y` 軸設得夠高，以便顯示所有州：

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![散佈圖 1](../../../../translated_images/zh-TW/scatter1.5e1aa5fd6706c5d1.webp)

接著，用蜂蜜色系呈現相同資料，顯示價格隨年份的變化。你可以加入「hue」參數來呈現逐年變化：

> ✅ 對於年份這類有順序的數值，請選擇由淺至深清楚漸變的序列色盤。請參閱 [Seaborn 的色盤指南](https://seaborn.pydata.org/tutorial/color_palettes.html)。保留圖例並提供表格替代內容；單靠顏色並非所有讀者都能理解。

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![散佈圖 2](../../../../translated_images/zh-TW/scatter2.c0041a58621ca702.webp)

請查看某個州的實際數值，不要只依賴顏色。亞利桑那州的名目價格在期間末期高於初期，但並非年年上漲：

| 州 | 蜂群數量 | 單位蜂群產量 | 總產量 | 庫存  | 每磅價格 | 產值 | 年份 |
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


另一種表示年份的方式，是用點的大小而非顏色。較大的點代表較晚的年份，而非較高的價格；水平位置仍表示價格。加入大小圖例可協助讀者辨識這兩種視覺編碼：

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

你可以看到點的大小逐漸增加。

![散佈圖 3](../../../../translated_images/zh-TW/scatter3.3c160a3d1dcb36b3.webp)

產量變化是否有助於解釋價格模式？這是值得探討的問題，並非結論。單靠這些紀錄，無法區分供需、通膨、回報方式變化或環境影響。先比較各年度摘要。

## 折線圖

問題：蜂蜜每磅價格是否逐年明顯上升？建立單一折線圖最容易看出結果：

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

整段期間的各州平均價格大致上升，但並非每年都上升。例如，價格從 2002 年的約 $1.37/美元／磅，上升到 2003 年的 $1.49/美元／磅，接著在 2004 年降至 $1.28/美元／磅。2004 年回報資料的州數也從 44 個減少到 41 個。

![折線圖 1](../../../../translated_images/zh-TW/line1.f36eb465229a3b1f.webp)

✅ 我們在繪圖前明確進行彙總： `mean_price` 是回報州價格的未加權平均值，而非按產量加權的全國價格。 `totalprod` 和 `numcol` 是各回報州的總計。 `yieldpercol` 是總產量除以蜂群總數所得的數值 (按蜂群數加權的單位蜂群產量). `estimator=None, errorbar=None` 可避免再次彙總或產生 bootstrap 信賴帶。各州平均值的區間無法代表全國總量的不確定性。請參閱 [Seaborn 的關係圖教學](https://seaborn.pydata.org/tutorial/relational.html).

2002 至 2003 年間，各回報州的蜂蜜產量增加還是減少？請比較各年度總量：

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![折線圖 2](../../../../translated_images/zh-TW/line2.a5b3493dc01058af.webp)

產量從 2002 年的 171,265,000 磅增加到 2003 年的 181,372,000 磅，兩年都有 44 個回報州。在這段期間，產量和各州平均價格都上升；單純以「產量減少導致價格上漲」來解釋，並不適用於這項比較。

這項比較無法指出價格變化的成因。接著檢視各州層級的觀測資料，看看哪些模式被年度總量掩蓋了。

## 分面網格

「 <strong>分面網格</strong> 會將相同圖表依觀測資料群組分別顯示在不同面板中。此處每個面板代表一年，並使用相同的軸變數與刻度，讓比較更容易。十五個年度面板已經不少：除非讀者仍能看懂結果，否則請避免同時依州和年份拆分。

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

建議的做法/每個點代表一筆州

![分面網格](../../../../translated_images/zh-TW/facet.6a34851dcd540050.webp)

年份觀測資料。不要用折線連接不同州，因為這些州在此軸上沒有自然的順序。以每列三個分面的方式，比較各年度的單位蜂群產量與蜂群數量：

## 尋找蜂群數量或單位蜂群產量異常高的州，並對照表格確認感興趣的資料點。面板看起來相似，並不能證明狀況沒有改變。

雙 <strong>雙軸折線圖</strong> 共用一條水平軸，但為每個資料序列設定不同的垂直刻度。Matplotlib 的 [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) 讓你能比較蜂群總數與單位蜂群產量，這兩者的單位不同。請依各自標示的軸來判讀每條線：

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

![疊加圖](../../../../translated_images/zh-TW/dual-line.a4c28ce659603fab.webp)

雙軸使用各自獨立設定的刻度：線條交叉不代表數值相等，也不代表因果關係。你可以試試垂直對齊的獨立圖表，這種呈現方式較不容易引起誤解。上方的歷史圖片展示的是早期版本；目前可執行的範例則明確呈現回報州總量、加權單位蜂群產量和散佈圖分面。解讀時請限於 1998 至 2012 年期間，並確認 `annual['states']` 涵蓋範圍是否有變化。

加油，蜜蜂，加油!

🐝❤️

## 🚀 挑戰

在本課中，你進一步學習了散佈圖與折線網格的其他用途，包括分面網格。挑戰自己，使用不同的資料集建立分面網格，也許可以選用這些課程之前用過的資料集。留意建立圖表所需的時間，並謹慎評估需要繪製多少個網格。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## 複習與自學

折線圖可以很簡單，也可以相當複雜。請閱讀一些 [Seaborn 文件](https://seaborn.pydata.org/generated/seaborn.lineplot.html) 中關於各種繪製方式的內容。試著運用文件中列出的方法，改良你在本課建立的折線圖。

## 作業

[深入探索蜂巢](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->