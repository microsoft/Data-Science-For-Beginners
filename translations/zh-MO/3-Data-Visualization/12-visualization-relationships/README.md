# 視覺化關係：全部 About Honey 🍯

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-MO/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|視覺化關係 - _圖解筆記： [@nitya](https://twitter.com/nitya)_ |

延續以大自然為主題的例子，使用一個取自 [美國農業部](https://www.nass.usda.gov/About_NASS/index.php)的資料集，探索蜂蜜產量、蜂群數量、每群產量與價格之間的關係。各列描述的是州份和年份，而非蜂蜜品種。

這個歷史資料集涵蓋 1998 至 2012 年期間美國 44 個州的 626 筆觀測資料，每列代表一個申報州份及/年份。各年份的涵蓋範圍不一。價格為每磅名義美元 (未經通脹調整)；產量以磅計，每群產量則以每個蜂群的磅數計。這些觀測資料可以顯示相關性，但無法確定蜜蜂健康狀況變化的成因，也不能反映當今的情況。

你可以了解同一州份內產量和價格如何變化，或比較不同州份的每群產量。這段期間與有關 [蜂群崩潰症候群](https://npic.orst.edu/envir/ccd.html)的報告時間重疊，但此資料集並無直接記錄該症候群、疾病或個別蜜蜂健康狀況的數據。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/22)

在本課中，你可以使用之前學過的 Seaborn，這是一個很適合用來視覺化變數之間關係的程式庫。Seaborn 的 `relplot` 函數尤其值得留意，它可快速將散佈圖和折線圖視覺化，以呈現「[統計關係](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)」，讓資料科學家更容易了解變數之間的關聯。

## 散佈圖

使用散佈圖顯示各州蜂蜜價格逐年變化的情況。Seaborn 使用 `relplot`可以方便地按州份分組資料，並同時顯示類別資料和數值資料的資料點。 

先匯入資料和 Seaborn：

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

你會看到蜂蜜資料有幾個有趣的欄位，包括年份和每磅價格。讓我們按美國州份分組，探索這些資料：

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


建立基本散佈圖，顯示蜂蜜每磅價格與其美國原產州份之間的關係。將 `y` 軸的高度設得足夠，以顯示所有州份：

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![散佈圖 1](../../../../translated_images/zh-MO/scatter1.5e1aa5fd6706c5d1.webp)

現在使用蜂蜜色系顯示相同資料，以呈現價格多年來的變化。你可以加入「hue」參數，顯示逐年的變化：

> ✅ 對於年份等有序數值，請選用明確由淺至深漸變的連續色盤。請參閱 [Seaborn 色盤指南](https://seaborn.pydata.org/tutorial/color_palettes.html)。保留圖例，並提供表格作為替代；單靠顏色並非所有讀者都能理解。

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![散佈圖 2](../../../../translated_images/zh-MO/scatter2.c0041a58621ca702.webp)

請查看某州份的實際數值，不要只依賴顏色。亞利桑那州的名義價格在這段期間末比開始時高，但並非每年都上升：

| state | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


另一種表示年份的方法是以點的大小代替顏色。較大的點代表較後期的年份，而非較高的價格；水平位置仍表示價格。加入大小圖例有助讀者分辨兩種編碼：

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

你可以看到點逐漸變大。

![散佈圖 3](../../../../translated_images/zh-MO/scatter3.3c160a3d1dcb36b3.webp)

產量變化是否有助解釋價格模式？這是值得探究的問題，而不是結論。單憑這些紀錄，無法區分供應、需求、通脹、申報方式變化或環境影響。先比較各年的摘要。

## 折線圖

問題：蜂蜜每磅價格是否逐年明顯上升？建立一張折線圖，最容易看出答案：

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

整段期間內各州平均價格大致上升，但並非每年都上升。例如，價格由 2002 年每磅約 $1.37/美元升至 $1.49/美元（2003 年），之後於 2004 年跌至 $1.28/美元。2004 年的申報州份數目亦由 44 個變為 41 個。

![折線圖 1](../../../../translated_images/zh-MO/line1.f36eb465229a3b1f.webp)

✅ 我們先明確地彙總資料，再繪圖： `mean_price` 是申報州份價格的未加權平均值，並非按產量加權的全國價格。 `totalprod` 和 `numcol` 是各申報州份的總計。 `yieldpercol` 是總產量除以蜂群總數 (按蜂群數加權的每群產量). `estimator=None, errorbar=None` 可避免再次彙總，或產生自助法信賴帶。各州平均值的區間並不能表示全國總量的不確定性。請參閱 [Seaborn 關係圖教學](https://seaborn.pydata.org/tutorial/relational.html).

2002 至 2003 年間，申報州份的蜂蜜產量是增加還是減少？比較各年的總量：

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![折線圖 2](../../../../translated_images/zh-MO/line2.a5b3493dc01058af.webp)

產量由 2002 年的 171,265,000 磅增至 2003 年的 181,372,000 磅，兩年均有 44 個申報州份。在這段期間，產量和各州平均價格均上升；單純以「產量減少令價格上升」來解釋，並不適用於這個比較。

這項比較無法確定價格變動的原因。接下來檢視各州的觀測資料，看看年度總量掩蓋了哪些模式。

## 分面網格

一個 <strong>分面網格</strong> 會按觀測資料的群組，在不同面板中重複顯示同一圖表。在此，每個面板代表一個年份，並使用相同的座標變數和刻度，令比較更容易。十五個年度面板已經很多：除非讀者仍能理解結果，否則避免同時按州份和年份拆分。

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

每個點代表一個州份的/年份觀測值。不要用線連接不同州份，因為它們在此座標軸上並無自然次序。比較每年的每群產量和蜂群數量，每列顯示三個分面：

![分面網格](../../../../translated_images/zh-MO/facet.6a34851dcd540050.webp)

留意蜂群數量或每群產量異常高的州份，並對照表格核實感興趣的資料點。面板看起來相似，並不能證明情況沒有變化。

## 雙折線圖

一張 <strong>雙座標軸折線圖</strong> 共用一條水平軸，但為每個資料系列設定各自的垂直刻度。Matplotlib 的 [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) 讓你比較蜂群總數與每群產量，兩者的單位不同。請按各自標示的座標軸讀取每條線：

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

![重疊圖](../../../../translated_images/zh-MO/dual-line.a4c28ce659603fab.webp)

雙座標軸的刻度各自設定：線條交叉並不代表數值相等或存在因果關係。你可以嘗試使用垂直對齊的獨立圖表，這種方式較不易引起誤解。上方的歷史圖片展示較早期的版本；現時可執行的範例則明確顯示申報州份總量、加權每群產量及散佈圖分面。解讀時只涵蓋 1998 至 2012 年期間，並留意 `annual['states']` 涵蓋範圍的變化。

加油，蜜蜂，加油!

🐝❤️

## 🚀 挑戰

在本課中，你進一步學習了散佈圖和折線圖網格的其他用途，包括分面網格。挑戰自己使用另一個資料集建立分面網格，也許可以選用之前課程中用過的資料集。留意建立圖表需要多久，並小心考慮使用這些技巧時需要繪製多少個網格。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## 複習及自學

折線圖可以很簡單，也可以相當複雜。閱讀一下 [Seaborn 文件](https://seaborn.pydata.org/generated/seaborn.lineplot.html) 中介紹的各種繪製方式。試用文件中列出的其他方法，改進本課建立的折線圖。

## 作業

[深入蜂巢](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->