# 視覺化分佈

|![總結分佈與直方圖的速寫筆記](../../../../../translated_images/zh-MO/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| 視覺化分佈 - _速寫筆記由 [@nitya](https://twitter.com/nitya)_ |

在上一課中，你調查了可疑的翼展數值，並按長度比較不同鳥類類別。現在，你會探索所列物種的測量值分佈。可疑的數值值得調查；離群值不一定是錯誤。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## 探索鳥類資料集

深入了解資料的另一種方法，是查看其分佈，也就是資料沿着某個軸的排列方式。例如，你可能想了解這個資料集中明尼蘇達州鳥類的最大翼展或最大體重的大致分佈。 

在本課程目錄中啟動 R，並確保 `ggplot2` 已安裝 (請參閱 [R 設定與驗證指南](../README.md))。繪製體重直方圖時請保留所有鳥類：第 09 課只篩選翼展的條件不適用於體重。

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | 黑腹樹鴨 | Dendrocygna autumnalis | 鴨類/雁類/水禽 | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | 黃褐樹鴨       | Dendrocygna bicolor    | 鴨類/雁類/水禽 | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | 雪雁                   | Anser caerulescens     | 鴨類/雁類/水禽 | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | 羅斯雁                 | Anser rossii           | 鴨類/雁類/水禽 | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | 大白額雁  | Anser albifrons        | 鴨類/雁類/水禽 | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

一般而言，你可以像上一課那樣，使用散佈圖快速查看資料的分佈情況：

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![各目最大體長](../../../../../translated_images/zh-MO/max-length-per-order.e5b283d952c78c12.webp)

每個點代表一個物種的最大體長，單位為厘米，並按生物分類目分組。若要查看某項測量值落在各範圍內的物種數量，請使用直方圖。

## 使用直方圖

「 <strong>直方圖</strong> 會將數值分成稱為 <strong>分箱</strong>, 的區間，然後計算每個區間內的觀測值數量。與按類別名稱繪製的長條圖不同，它的水平軸採用數值刻度。在 ggplot2 中， `geom_histogram()` 會繪製這些長條。此處每一列代表一個物種，而非一隻個別的鳥。

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![整個資料集的分佈](../../../../../translated_images/zh-MO/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

所列物種中，大部分的最大體重低於 2,000 克。試試使用 30 個分箱，而非 10 個，以查看更多細節。分箱選擇會改變圖表的呈現方式，但不會改變底層觀測值：

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![30 個分箱的分佈](../../../../../translated_images/zh-MO/distribution-30bins.6a3921ea7a421bf7.webp)

整體分佈呈 <strong>右偏</strong>: 大部分觀測值集中在低值一端，並有一條延伸至較大體重值的長尾。若要研究較小型的物種，請選取一個子集；但要清楚說明篩選條件，因為新圖表不再代表所有物種。

篩選資料，只保留最大體重大於 1 克且小於 60 克的鳥類，並顯示 40 個 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![篩選後的直方圖](../../../../../translated_images/zh-MO/filtered-histogram.6bf5d2bfd8253322.webp)

✅ 若要回到全部 443 個物種，請使用 `data=birds` 而非 `data=birds_filtered_1`。使用 `aes(x=MaxBodyMass)` 以選取相同的測量值。

你也可以試試為直方圖加入一些色彩和標籤：

「 <strong>二維直方圖</strong> 會將兩個數值軸分成矩形分箱。每個矩形的顏色表示落在該組範圍內的觀測值數量。比較以克為單位的最大體重與以厘米為單位的最大體長：

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

色階顯示的是物種數量，而非相關性的強度。查看觀測值聚集的位置，然後檢查在更改分箱選擇後，表面上的關係是否仍然存在。

![二維圖表](../../../../../translated_images/zh-MO/2d-plot.c504786f439bd7eb.webp)

直方圖預設適用於數值資料。如果要按文字資料查看分佈，該怎麼做？ 

## 探索資料集中的文字資料分佈 

此資料集亦包含鳥類類別、屬、種和科，以及保育狀況的豐富資訊。讓我們深入了解保育資訊。按保育狀況來看，鳥類的分佈是怎樣的？

> ✅ 資料集使用了幾個縮寫來描述保育狀況。這些縮寫來自 [IUCN 紅色名錄分類](https://www.iucnredlist.org/)，這個機構負責記錄物種的狀況。
> 
> - CR：極危
> - EN：瀕危
> - EX：絕種
> - LC：無危
> - NT：近危
> - VU：易危

使用共用的分箱邊界，按保育狀況分組最小翼展。堆疊直方圖會將數量垂直相加；疊加直方圖則會將透明的長條相互覆蓋，而不把高度相加。保留原有的狀況代碼，並按名稱而非偶然的排列次序映射標籤。

```r
status_labels <- c(EX="Extinct", CR="Critically Endangered", EN="Endangered",
                   NT="Near Threatened", VU="Vulnerable", LC="Least Concern")
status_colors <- c(EX="red", CR="orange", EN="gold", NT="green", VU="blue", LC="grey")
bin_edges <- seq(min(birds_filtered_1$MinWingspan), max(birds_filtered_1$MinWingspan), length.out=21)
ggplot(data=birds_filtered_1, aes(x = MinWingspan, fill = ConservationStatus)) +
  geom_histogram(position="stack", breaks=bin_edges) +
  scale_fill_manual(name="Conservation status", values=status_colors, labels=status_labels) +
  labs(x="Minimum wingspan (cm)", y="Number of species")
```

![翼展與保育狀況彙整](../../../../../translated_images/zh-MO/wingspan-conservation-collation.4024e9aa6910866a.webp)

這個包含 193 個物種的子集有 LC=179、NT=10、VU=3 及 EN=1。原始數量主要反映 LC 組別；這並不能證明翼展可以預測保育狀況。舊版圖片展示的是較早的版本；請使用目前程式碼所產生的共用分箱標籤與總數。

## 密度圖

「 **核密度估計 (KDE)** 會繪製數值分佈的平滑估計曲線。其垂直軸表示機率密度，而非數量：經標準化的曲線下面積為 1。這與鳥類族群密度無關；後者需要計算每單位面積內的個別鳥類數量。

使用 `geom_density()` 估計最小翼展的分佈：

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![密度圖](../../../../../translated_images/zh-MO/density-plot.675ccf865b76c690.webp)

這條曲線概括了與直方圖相同的最小翼展觀測值，但其高度不能直接與長條的數量比較。平滑處理可能會掩蓋資料結構，或延伸至有效測量範圍之外。現在，根據觀測值估計最大體重的分佈：

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![體重密度圖](../../../../../translated_images/zh-MO/bodymass-smooth.d31ce526d82b0a1f.webp)

「 <strong>頻寬</strong> 會控制平滑程度。較小的 `adjust` 會顯示更多局部變化；較大的數值則會加強平滑效果。兩種設定都不會自動更準確：

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![較少平滑的體重圖](../../../../../translated_images/zh-MO/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ 閱讀此類圖表可用的參數說明，並進行試驗!

按生物分類目比較體重分佈。每個組別的曲線下面積都是 1，因此比較的是形狀，而非組別大小。請在圖表旁保留一張數量表，顯示每條曲線所依據的資料量：

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

只有至少有五個不同觀測值的組別才會繪製密度曲線。這項教學用的限制可避免以單一觀測值擬合平滑曲線；但它並非統計上的保證。請改用點來檢視較小的組別。
![各分類目的體重](../../../../../translated_images/zh-MO/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 挑戰

找出其他領域使用直方圖的例子。圖中繪製的是甚麼測量值？每個分箱計算甚麼？分箱寬度如何影響呈現的資訊？圖表更複雜，不代表一定更有用。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## 複習與自學

你使用了 `ggplot2` 來比較數值分佈。若要進一步練習，請探索 `geom_density_2d()`；它會繪製兩個數值變數的估計密度等高線。閱讀 [文件](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) ，並將等高線與同一批觀測值的散佈圖作比較。

## 作業

[應用你的技能](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->