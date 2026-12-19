# 視覺化關係：蜂蜜的所有bout Honey 🍯

|![ Sketchn筆記由 [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/zh-HK/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|視覺化關係－ _繪圖筆記由 [@nitya](https://twitter.com/nitya)_ |

延續以大自然為主題的例子，使用取自 [美國農業部](https://www.nass.usda.gov/About_NASS/index.php)的資料集，探索蜂蜜產量、蜂群數量、每群產量和價格之間的關係。每一列描述的是州份和年份，而非蜂蜜品種。

此資料集包含 626 個回報州份－/年份觀測值，涵蓋 1998 至 2012 年。欄位記錄蜂群數量、每群產量、總產量、庫存、每磅價格和產值。並非每個州份每年都有資料。

你可以探討州份內產量和價格如何變化，或比較不同州份的每群產量。這段期間與有關 [蜂群崩潰失調](https://npic.orst.edu/envir/ccd.html)的報告時期重疊，但此資料集沒有直接記錄該失調、疾病或個別蜜蜂健康狀況的指標。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/22)

使用 ggplot2 的 `geom_point()` 和 `geom_line()` 來探索 [統計關係](https://ggplot2.tidyverse.org/)。先查看個別觀測值，再明確彙整繪製年度折線所需的數值。

## 散佈圖

使用散佈圖顯示各州份的蜂蜜價格逐年如何變化。ggplot2 使用 `ggplot` 和 `geom_point`即可方便地按州份分組資料，並顯示類別和數值資料的資料點。 

先匯入資料：

在本課程目錄中啟動 R，並確保已安裝 `ggplot2` ；請參閱 [R 設定與驗證指南](../README.md)。626 個觀測值涵蓋 1998 至 2012 年的 44 個回報州份，各年份的資料範圍不一。產量以磅計，每群產量以每群蜂群的磅數計，價格則以每磅名義美元計 (未經通脹調整)。單憑這份歷史資料，無法確定蜜蜂健康變化的成因，也無法描述目前的情況。

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

你會發現蜂蜜資料有幾個有趣的欄位，包括年份和每磅價格。讓我們按美國州份分組探索這些資料：

| 州份 | 蜂群數量 | 每群產量 | 總產量 | 庫存   | 每磅價格 | 產值 | 年份 |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


建立基本散佈圖，顯示蜂蜜每磅價格與其美國來源州份之間的關係。將 `y` 軸設得夠高，以顯示所有州份：

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![散佈圖 1](../../../../../translated_images/zh-HK/scatter1.86b8900674d88b26.webp)

現在將年份映射至連續色彩比例，以顯示每個觀測值的記錄年份：

> ✅ 了解感知均勻的 [viridis 色彩比例](https://ggplot2.tidyverse.org/reference/scale_viridis.html)，這些色彩比例在常見的色覺缺陷情況下仍然易於辨識。

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![散佈圖 2](../../../../../translated_images/zh-HK/scatter2.4d1cbc693bad20e2.webp)

查看州份的實際數值，不要只依賴顏色。亞利桑那州期末的名義價格高於期初，但並非每年都上升。保留表格並與圖表並列，方便以無障礙方式查閱準確數值：

| 州份 | 蜂群數量 | 每群產量 | 總產量 | 庫存  | 每磅價格 | 產值 | 年份 |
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


另一種表示年份的方法是使用點的大小。較大的點代表較晚的年份，而非較高的價格；水平位置仍然表示價格。保留大小圖例，以區分這些編碼方式。

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

你可以看到點的大小逐漸增加。

![散佈圖 3](../../../../../translated_images/zh-HK/scatter3.722d21e6f20b3ea2.webp)

產量變化是否有助解釋價格模式？這是值得探究的問題，而非結論。單憑這些記錄，無法分辨供應、需求、通脹、回報方式變化或環境影響。先比較各年的摘要。

## 折線圖

問題：蜂蜜每磅價格是否逐年明顯上升？建立一張折線圖最容易看出答案：

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` 是回報州份價格的未加權平均值，並非加權的全國價格。 `totalprod` 和 `numcol` 是回報州份的總數； `yieldpercol` 則是總產量除以蜂群總數。 `geom_line()` 會連接這些明確計算的年度摘要，不會平滑曲線或繪製信賴帶。州份平均值周圍的區間，並不能衡量全國總量的不確定性。

整段期間的州份平均價格整體呈上升趨勢，但並非每年都上升。例如，價格由 2002 年約 $1.37/美元／磅升至 2003 年的 $1.49/美元／磅，之後在 2004 年跌至 $1.28/美元／磅。2004 年的回報州份數目亦由 44 個變為 41 個。

![折線圖 1](../../../../../translated_images/zh-HK/line1.299b576fbb2a59e6.webp)

2002 至 2003 年的回報州份蜂蜜產量是上升還是下降？比較各年的總量：

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![折線圖 2](../../../../../translated_images/zh-HK/line2.3b18fcda7176ceba.webp)

產量由 2002 年的 171,265,000 磅增至 2003 年的 181,372,000 磅，兩年均有 44 個回報州份。在這段期間，產量和州份平均價格都上升；簡單以「產量減少令價格上升」來解釋，並不適用於這項比較。

這項比較無法找出價格變動的成因。接着查看州份層級的觀測值，了解年度總量掩蓋了哪些模式。

## 分面網格

分面網格會 <strong>分面網格</strong> 按觀測值分組，在不同面板中重複顯示同一張圖表 (此處每個面板代表一年)。使用相同的軸變數和比例，讓比較更容易。ggplot2 會將每個州份/年份觀測值繪製為一個點；不要用折線連接不同州份，因為它們在此軸上沒有自然的排序。

使用 `facet_wrap` 建立分面網格，這是 [ggplot2 說明文件](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

建議的方法。這個視覺化讓你可以並排比較每群產量和蜂群數量，並將欄數設定為 3：

![分面網格](../../../../../translated_images/zh-HK/facet.491ad90d61c2a7cc.webp)

留意蜂群數量或每群產量異常高的州份，並對照表格核實感興趣的資料點。面板看起來相似，並不能證明情況沒有變化。

## 雙折線圖

雙軸折線圖 <strong>雙軸折線圖</strong> 共用一條水平軸，但為每個資料系列使用各自的垂直比例。R 的 `par()` 和 `plot()` 讓你比較蜂群總數與每群產量，這兩者的單位並不相同。讀取每條線時，請參照各自標示的軸：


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

![疊加圖](../../../../../translated_images/zh-HK/dual-line.fc4665f360a54018.webp)

雙軸使用各自選定的比例；兩條線相交並不代表數值相等，也不表示因果關係。你亦可以嘗試改用垂直對齊的獨立圖表。上方的歷史圖片早於明確的總量和散佈圖分面；請根據目前的程式碼、1998 至 2012 年的期間，以及回報州份數目的變化來解讀，而非用來判斷當今的蜜蜂健康狀況。

蜜蜂加油！!

🐝❤️

## 🚀 挑戰

在本課中，你進一步認識了散佈圖和折線網格的其他用途，包括分面網格。挑戰自己使用另一個資料集建立分面網格，也許可以選用你在之前課程用過的資料集。留意建立圖表需要多久，並謹慎考慮要用這些技巧繪製多少個網格。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## 複習及自學

折線圖可以很簡單，也可以相當複雜。不妨閱讀 [ggplot2 說明文件](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) ，了解建立折線圖的不同方法。試用文件中列出的其他方法，改進你在本課建立的折線圖。

## 作業

[深入探索蜂巢](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->