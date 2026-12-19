# 關係視覺化：所有 About Honey 🍯

|![ Sketchn註記者 [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/zh-TW/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|關係視覺化－ _繪圖筆記由 [@nitya](https://twitter.com/nitya)_ |

延續以自然為主題的範例，使用取自 [美國農業部](https://www.nass.usda.gov/About_NASS/index.php)的資料集，探索蜂蜜產量、蜂群數量、單位蜂群產量與價格之間的關係。各列描述的是州別與年份，而非蜂蜜品種。

資料集包含 626 筆回報州別/年度觀測值，涵蓋 1998–2012 年。欄位記錄蜂群數量、每個蜂群的產量、總產量、庫存、每磅價格及產值。並非每個州每年都有資料。

你可以探討單一州內產量與價格如何變化，或比較各州每個蜂群的產量。這段期間與有關 [蜂群崩壞症候群](https://npic.orst.edu/envir/ccd.html)的報告時間重疊，但此資料集並未直接測量該症候群、疾病或個別蜜蜂的健康狀況。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/22)

使用 ggplot2 的 `geom_point()` 和 `geom_line()` 來探索 [統計關係](https://ggplot2.tidyverse.org/)。先從個別觀測值開始，再明確彙總繪製年度折線所需的數值。

## 散佈圖

使用散佈圖呈現各州蜂蜜價格逐年如何變化。ggplot2 搭配使用 `ggplot` 和 `geom_point`，會方便地依州別分組資料，並呈現類別與數值資料的資料點。 

先從匯入資料開始：

在本課程目錄中啟動 R，並確認已安裝 `ggplot2` ；請參閱 [R 設定與驗證指南](../README.md)。這 626 筆觀測值涵蓋 1998–2012 年的 44 個回報州別，各年份的資料涵蓋範圍不一。產量以磅為單位，每個蜂群的產量以磅計，價格則為每磅名目美元 (未經通貨膨脹調整)。這份歷史資料集無法證明蜜蜂健康變化的成因，也無法描述目前的狀況。

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

你會發現蜂蜜資料有幾個有趣的欄位，包括年份與每磅價格。讓我們依美國州別分組來探索這些資料：

| 州別 | 蜂群數量 | 每蜂群產量 | 總產量 | 庫存   | 每磅價格 | 產值 | 年份 |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


建立基本散佈圖，呈現蜂蜜每磅價格與其美國產地州別之間的關係。請將 `y` 軸的高度設得足以顯示所有州別：

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![散佈圖 1](../../../../../translated_images/zh-TW/scatter1.86b8900674d88b26.webp)

接著將年份對應到連續色階，以顯示每筆觀測資料的紀錄時間：

> ✅ 了解感知均勻的 [viridis 色階](https://ggplot2.tidyverse.org/reference/scale_viridis.html)，這些色階在常見的色覺障礙情況下仍易於辨識。

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![散佈圖 2](../../../../../translated_images/zh-TW/scatter2.4d1cbc693bad20e2.webp)

請查看州別的實際數值，而不要只依賴顏色。亞利桑那州的名目價格在這段期間末期高於初期，但並非每年都上漲。將表格與圖表一併保留，便能以易於存取的方式查閱確切數值：

| 州別 | 蜂群數量 | 每蜂群產量 | 總產量 | 庫存  | 每磅價格 | 產值 | 年份 |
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


另一種表示年份的方式是使用點的大小。較大的點代表年份較晚，而非價格較高；水平位置仍表示價格。請保留大小圖例，以區分這些視覺編碼。

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

你可以看到點的大小逐漸增加。

![散佈圖 3](../../../../../translated_images/zh-TW/scatter3.722d21e6f20b3ea2.webp)

產量的變化是否有助於解釋價格模式？這是值得探究的問題，而非結論。單靠這些紀錄，無法區分供給、需求、通貨膨脹、回報方式變更或環境影響。先從比較年度摘要開始。

## 折線圖

問題：蜂蜜每磅價格是否逐年明顯上漲？建立單一折線圖，就能最容易地找出答案：

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` 是各回報州別價格的未加權平均值，並非加權後的全國價格。 `totalprod` 和 `numcol` 是各回報州別的總計； `yieldpercol` 則是總產量除以蜂群總數。 `geom_line()` 會連接這些明確彙總的年度數值，不會進行平滑處理，也不會加入信賴帶。州別平均值周圍的區間並不能衡量全國總量的不確定性。

整段期間的州別平均價格大致上升，但並非年年上漲。例如，價格從 2002 年的約 $1.37/美元／磅，上漲至 2003 年的 $1.49/美元／磅，接著在 2004 年降至 $1.28/美元／磅。2004 年的回報州別數量也從 44 個變為 41 個。

![折線圖 1](../../../../../translated_images/zh-TW/line1.299b576fbb2a59e6.webp)

2002 年至 2003 年間，各回報州別的蜂蜜產量是增加還是減少？請比較年度總量：

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![折線圖 2](../../../../../translated_images/zh-TW/line2.3b18fcda7176ceba.webp)

產量從 2002 年的 171,265,000 磅增加至 2003 年的 181,372,000 磅，兩年都有 44 個回報州別。在這段期間，產量與州別平均價格都上升；簡單以「產量減少導致價格上漲」來解釋，並不適用於這項比較。

這項比較無法找出價格變化的原因。接著檢視州別層級的觀測值，看看年度總量掩蓋了哪些模式。

## 分面網格

一種 <strong>分面網格</strong> 會依觀測值群組，在不同面板中重複呈現同一張圖表 (此處每個面板代表一年)。使用相同的軸變數與刻度，能讓比較更容易。ggplot2 會將每個州別/年度觀測值繪製為一個點；不要用折線連接不同州別，因為它們在此軸上沒有自然的順序。

使用 `facet_wrap` 建立分面網格，這是 [ggplot2 文件](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

的建議做法

![此視覺化將每個蜂群的產量與蜂群數量按年並列比較，並將欄數的 wrap 設為 3：](../../../../../translated_images/zh-TW/facet.491ad90d61c2a7cc.webp)

留意蜂群數量或產量異常高的州別，並對照表格核實感興趣的資料點。面板看起來相似，並不能證明狀況沒有變化。

## 雙折線圖

雙軸折線圖 **共用同一個水平軸，但為每個資料序列分別設定垂直刻度。R 的** 和 `par()` 可讓你比較蜂群總數與每個蜂群的產量，這兩者的單位不同。請參照各自標示的座標軸來解讀每條線： `plot()` 疊加圖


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

![雙軸使用各自獨立選定的刻度；兩條線交叉不代表數值相等，也不表示因果關係。你也可以嘗試改用垂直對齊的獨立圖表。上方的歷史圖像早於明確的總計資料與散佈圖分面；請依據目前的程式碼、1998–2012 年期間及回報州別數量的變化來解讀，而非將其視為當今蜜蜂健康狀況的描述。](../../../../../translated_images/zh-TW/dual-line.fc4665f360a54018.webp)

加油，蜜蜂，加油

！!

🐝❤️

## 🚀 挑戰

在本課程中，你進一步了解了散佈圖與折線網格的其他用途，包括分面網格。試著使用不同的資料集建立分面網格，也許可以選用上課前曾使用過的資料集。留意建立所需的時間，以及使用這些技巧時，必須審慎決定要繪製多少個網格。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## 複習與自學

折線圖可以很簡單，也可以相當複雜。請閱讀一些 [ggplot2 文件](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) ，了解建立折線圖的各種方式。試著運用文件中列出的其他方法，改進你在本課程中建立的折線圖。

## 作業

[深入探索蜂巢](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->