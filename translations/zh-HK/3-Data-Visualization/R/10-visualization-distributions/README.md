# 分佈視覺化

|![總結分佈與直方圖的速寫筆記](../../../../../translated_images/zh-HK/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| 分佈視覺化 - _速寫筆記由 [@nitya](https://twitter.com/nitya)_ |

在上一課中，你調查了可疑的翼展數值，並按長度比較不同鳥類類別。今課你會探索所列物種的測量值如何分佈。可疑數值值得調查；離群值不一定是錯誤。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## 探索鳥類資料集

另一種深入分析資料的方法，是查看資料的分佈，即資料沿某個軸的排列方式。例如，你可能想了解這個資料集中明尼蘇達州鳥類的最大翼展或最大體重整體分佈。 

在本課目錄中啟動 R，並確保 `ggplot2` 已安裝 (請參閱 [R 安裝與驗證指南](../README.md))。繪製體重直方圖時請保留所有鳥類：第 09 課只篩選翼展的篩選條件不適用於體重。

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | 名稱                         | 學名         | 類別              | 目        | 科   | 屬       | 保育狀況 | 最短體長 | 最長體長 | 最輕體重 | 最重體重 | 最短翼展 | 最長翼展 |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | 黑腹樹鴨 | Dendrocygna autumnalis | 鴨/雁/水禽 | 雁形目 | 鴨科 | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | 黃褐樹鴨       | Dendrocygna bicolor    | 鴨/雁/水禽 | 雁形目 | 鴨科 | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | 雪雁                   | Anser caerulescens     | 鴨/雁/水禽 | 雁形目 | 鴨科 | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | 羅斯雁                 | Anser rossii           | 鴨/雁/水禽 | 雁形目 | 鴨科 | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | 大白額雁  | Anser albifrons        | 鴨/雁/水禽 | 雁形目 | 鴨科 | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

一般來說，你可以像上一課那樣使用散佈圖，快速查看資料的分佈方式：

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![各目最長體長](../../../../../translated_images/zh-HK/max-length-per-order.e5b283d952c78c12.webp)

每個點代表一個物種以厘米為單位的最長體長，並按生物學上的目分組。若要查看某項測量值的各個範圍內有多少物種，請使用直方圖。

## 使用直方圖

一個 <strong>直方圖</strong> 會將數值劃分為稱為 <strong>組距</strong>, 的區間，然後計算每個區間內的觀測值數量。有別於以具名類別繪製的長條圖，其水平軸採用數值刻度。在 ggplot2 中， `geom_histogram()` 會繪製這些長條。此處每列計算的是一個物種，而非一隻個別鳥類。

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![整個資料集的分佈](../../../../../translated_images/zh-HK/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

大部分列出的物種，其最重體重都低於 2,000 g。試用 30 個組距代替 10 個，查看更細緻的分佈。組距選擇會改變圖表呈現方式，但不會改變底層觀測值：

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![30 組距的分佈](../../../../../translated_images/zh-HK/distribution-30bins.6a3921ea7a421bf7.webp)

整體分佈呈 <strong>右偏</strong>: 狀態，大部分觀測值位於較低端，並有一條延伸至較大體重的長尾。若要研究體型較小的物種，可選取一個子集；但請清楚說明篩選條件，因為新圖表不再代表所有物種。

篩選資料，只保留最重體重大於 1 克且小於 60 克的鳥類，並繪製 40 個 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![篩選後的直方圖](../../../../../translated_images/zh-HK/filtered-histogram.6bf5d2bfd8253322.webp)

✅ 若要返回全部 443 個物種，請使用 `data=birds` 而非 `data=birds_filtered_1`。使用 `aes(x=MaxBodyMass)` 以選取相同的測量值。

你亦可以試試為直方圖加入一些色彩和標籤效果：

一個 <strong>二維直方圖</strong> 會將兩個數值軸劃分成矩形組距。每個矩形的顏色表示落在該範圍組合內的觀測值數量。比較以克為單位的最重體重與以厘米為單位的最長體長：

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

顏色刻度表示物種數量，而非相關程度。先查看觀測值集中在哪些位置，再檢查在不同組距選擇下，表面上的關係是否仍然存在。

![二維圖表](../../../../../translated_images/zh-HK/2d-plot.c504786f439bd7eb.webp)

直方圖預設適用於數值資料。如果你想根據文字資料查看分佈，該怎麼辦？ 

## 使用文字資料探索資料集中的分佈 

此資料集亦包含鳥類類別、屬、物種、科及保育狀況等有用資料。讓我們深入了解保育資訊。按保育狀況劃分，鳥類的分佈是怎樣的？

> ✅ 資料集中使用了數個縮寫來描述保育狀況。這些縮寫來自 [IUCN 紅色名錄類別](https://www.iucnredlist.org/)，這個組織會記錄物種的狀況。
> 
> - CR：極危
> - EN：瀕危
> - EX：絕種
> - LC：無危
> - NT：近危
> - VU：易危

按保育狀況分組，以相同的組距邊界繪製最短翼展。堆疊直方圖會將計數逐層向上累加；重疊直方圖則會以透明長條互相覆疊，而不累加高度。保留原有的保育狀況代碼，並按名稱而非偶然的排列次序對應標籤。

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

![翼展與保育狀況的整理](../../../../../translated_images/zh-HK/wingspan-conservation-collation.4024e9aa6910866a.webp)

這個包含 193 個物種的子集有 LC=179、NT=10、VU=3 及 EN=1。原始計數主要反映 LC 組；這並不能證明翼展可預測保育狀況。過往圖片展示較早期的版本；請以現行程式碼使用的共用組距標籤和總數為準。

## 密度圖

一個 **核密度估計 (KDE)** 會繪製數值分佈的平滑估計。其垂直軸表示機率密度，而非計數：正規化曲線下的面積為 1。這與鳥類族群密度無關；後者需要計算每單位面積內的個別鳥類數目。

使用 `geom_density()` 估算最短翼展的分佈：

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![密度圖](../../../../../translated_images/zh-HK/density-plot.675ccf865b76c690.webp)

這條曲線概括了與直方圖相同的最短翼展觀測值，但其高度不能直接與計數長條比較。平滑處理可能會隱藏資料結構，或延伸至有效測量範圍以外。現在，根據觀測值估算最重體重的分佈：

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![體重密度圖](../../../../../translated_images/zh-HK/bodymass-smooth.d31ce526d82b0a1f.webp)

「 <strong>頻寬</strong> 」 `adjust` 控制平滑程度。較小的值會顯示較多局部變化；較大的值則會進一步平滑。兩種設定都不一定更準確：

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![較少平滑的體重圖](../../../../../translated_images/zh-HK/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ 閱讀此類圖表可用的參數資料並試驗一下!

按生物學上的目比較體重分佈。每組曲線下面積均為 1，因此比較的是形狀，而非組別大小。請在圖表旁保留一張計數表，以顯示每條曲線所依據的資料量：

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

只有至少有五個不同觀測值的組別才會繪製密度曲線。這項教學用的防護措施可避免以單一觀測值擬合平滑曲線；但它並非統計上的保證。請改用點來檢視小組別。
![各目體重](../../../../../translated_images/zh-HK/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 挑戰

找出其他領域使用直方圖的例子。圖中繪製了甚麼測量值？每個組距計算甚麼？組距寬度會如何影響解讀？圖表較複雜並不代表一定更有用。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## 複習與自學

你使用了 `ggplot2` 來比較數值分佈。若要進一步練習，請探索 `geom_density_2d()`，它會繪製兩個數值變量的密度估計等高線。閱讀 [文件](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) ，並將等高線與相同觀測值的散佈圖作比較。

## 作業

[應用你的技能](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->