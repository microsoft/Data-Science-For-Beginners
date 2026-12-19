# 視覺化關係：所有 About Honey 🍯

|![ Sketchn筆記由 [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/zh-MO/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|視覺化關係 - _繪圖筆記由 [@nitya](https://twitter.com/nitya)_ |

延續以自然為主題的例子，使用一個由 [美國農業部](https://www.nass.usda.gov/About_NASS/index.php)衍生的資料集，探索蜂蜜產量、蜂群數、每群產量與價格之間的關係。各列描述的是州份和年份，而非蜂蜜品種。

此資料集包含 626 筆以回報州份為單位的/年份觀測值（1998–2012）。各欄記錄蜂群數、每群產量、總產量、存貨、每磅價格及產值。並非每個州份在每一年都有資料。

你可以探討同一州份內產量與價格如何變化，或比較不同州份的每群產量。這段期間與有關 [蜂群崩壞失調症](https://npic.orst.edu/envir/ccd.html)的報告重疊，但此資料集沒有直接記錄該失調症、疾病或個別蜜蜂健康狀況的指標。

## [課前小測驗](https://ff-quizzes.netlify.app/en/ds/quiz/22)

使用 ggplot2 的 `geom_point()` 和 `geom_line()` 來探索 [統計關係](https://ggplot2.tidyverse.org/)。先查看個別觀測值，然後明確彙總繪製年度折線所需的數值。

## 散佈圖

使用散佈圖展示各州份蜂蜜價格逐年如何變化。ggplot2 配合 `ggplot` 和 `geom_point`可方便地按州份分組資料，並同時顯示類別與數值資料的資料點。 

先匯入資料：

在本課程目錄中啟動 R，並確保已安裝 `ggplot2` ；請參閱 [R 設定與驗證指南](../README.md)。這 626 筆觀測值涵蓋 1998–2012 年的 44 個回報州份，各年的資料覆蓋範圍不一。產量以磅計，每群產量以每群蜂的磅數計，價格則以每磅名義美元計 (未經通脹調整)。這份歷史資料集無法確定蜜蜂健康變化的成因，也不能反映目前狀況。

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

你會發現蜂蜜資料有幾個有趣的欄位，包括年份和每磅價格。讓我們按美國州份分組來探索這些資料：

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


繪製基本散佈圖，展示蜂蜜每磅價格與其美國原產州份之間的關係。把 `y` 軸設得足夠高，以顯示所有州份：

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![散佈圖 1](../../../../../translated_images/zh-MO/scatter1.86b8900674d88b26.webp)

現在將年份映射至連續色階，以顯示每筆觀測值的記錄年份：

> ✅ 了解具備感知均勻特性的 [viridis 色階](https://ggplot2.tidyverse.org/reference/scale_viridis.html)，即使在常見的色覺缺陷情況下仍然易於辨識。

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![散佈圖 2](../../../../../translated_images/zh-MO/scatter2.4d1cbc693bad20e2.webp)

查看州份的實際數值，不要只依賴顏色。亞利桑那州在這段期間結束時的名義價格高於開始時，但價格並非每年都上升。請將表格與圖表一併保留，方便以無障礙方式查閱確切數值：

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


另一種編碼年份的方法是使用點的大小。較大的點代表較晚的年份，而非較高的價格；水平位置仍表示價格。保留大小圖例，以便分辨這些編碼方式。

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

你可以看到點的大小逐漸增加。

![散佈圖 3](../../../../../translated_images/zh-MO/scatter3.722d21e6f20b3ea2.webp)

產量變化能否解釋價格模式？這是值得探討的問題，而非結論。單憑這些紀錄，無法區分供應、需求、通脹、回報方式變化或環境影響。先比較各年的摘要資料。

## 折線圖

問題：蜂蜜每磅價格是否逐年明顯上升？最簡單的探索方法是繪製單一折線圖：

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` 是回報州份價格的未加權平均值，而非按權重計算的全國價格。 `totalprod` 和 `numcol` 是回報州份的總數； `yieldpercol` 是總產量除以蜂群總數。 `geom_line()` 將這些明確彙總的年度數值連接起來，不作平滑處理或繪製信賴帶。州份平均值的區間並不能衡量全國總量的不確定性。

整段期間的州份平均價格普遍上升，但並非每年都上升。例如，價格由 2002 年的約 $1.37/美元／磅升至 $1.49/美元／磅，然後在 2004 年跌至 $1.28/美元／磅。2004 年的回報州份數亦由 44 個變為 41 個。

![折線圖 1](../../../../../translated_images/zh-MO/line1.299b576fbb2a59e6.webp)

2002 至 2003 年的回報州份蜂蜜產量是增加還是減少？比較各年的總量：

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![折線圖 2](../../../../../translated_images/zh-MO/line2.3b18fcda7176ceba.webp)

產量由 2002 年的 171,265,000 磅增加至 2003 年的 181,372,000 磅，兩年均有 44 個回報州份。在這段期間，產量和州份平均價格都上升；簡單以「產量減少令價格上升」來解釋，並不適用於這項比較。

這項比較無法確定價格變化的成因。接下來查看州份層面的觀測值，看看哪些模式被年度總量掩蓋。

## 分面網格

一個 <strong>分面網格</strong> 會將同一圖表重複顯示在不同面板中，並按觀測值群組劃分 (此處每個面板代表一年)。使用相同的座標軸變數和刻度，讓比較更容易。ggplot2 會將每個州份/年度觀測值繪製成一個點；不要用折線連接不同州份，因為它們在這條軸上沒有自然的排列次序。

按照 `facet_wrap` 的建議，使用 [ggplot2 文件](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

建立分面網格。在此視覺化中，你可以並排比較每群產量和蜂群數；欄數設定為 3，並以換行方式排列：

![分面網格](../../../../../translated_images/zh-MO/facet.491ad90d61c2a7cc.webp)

留意蜂群數或每群產量異常高的州份，並對照表格核實感興趣的資料點。面板看起來相似，並不能證明狀況沒有改變。

## 雙折線圖

雙軸折線圖 <strong>雙軸折線圖</strong> 共用一條水平軸，但為每個資料序列設定獨立的垂直刻度。R 的 `par()` 和 `plot()` 讓你可以比較蜂群總數與每群產量，兩者的單位不同。請根據各自標示的座標軸讀取每條線：


```r
old_par <- par(mar=c(5, 4, 4, 4) + 0.3)
plot(annual$year, annual$numcol, col="blue", type="l",
     xlab="Year", ylab="Reporting-state colonies")
par(new=TRUE)
plot(annual$year, annual$yieldpercol, col="red", type="l",
     axes=FALSE, xlab="", ylab="")
axis(side=4, at=pretty(range(annual$yieldpercol)))
mtext("Colony-weighted yield (lb)", side=4, line=3)
legend("topright", c("Total colonies", "Weighted yield"), col=c("blue", "red"), lty=1)
par(old_par)
```

![重疊圖](../../../../../translated_images/zh-MO/dual-line.fc4665f360a54018.webp)

雙軸使用各自選定的刻度；兩條線交叉並不代表數值相等或存在因果關係。你也可以改用垂直對齊的獨立圖表。上方的歷史圖片早於明確的總量及散佈圖分面；請以目前的程式碼、1998–2012 年期間及回報州份數的變化作解讀，而非據此判斷今日的蜜蜂健康狀況。

蜜蜂，加油！!

🐝❤️

## 🚀 挑戰

在本課程中，你進一步了解了散佈圖和折線圖網格的其他用途，包括分面網格。挑戰自己使用另一個資料集建立分面網格，也許可以選用你在本課程之前用過的資料集。留意建立這些圖需要多少時間，並注意使用這些技巧時需要繪製多少個網格。

## [課後小測驗](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## 複習與自學

折線圖可以很簡單，也可以相當複雜。不妨閱讀 [ggplot2 文件](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) ，了解建立折線圖的各種方法。試用文件列出的其他方法，改進你在本課程中製作的折線圖。

## 作業

[深入蜂巢](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->