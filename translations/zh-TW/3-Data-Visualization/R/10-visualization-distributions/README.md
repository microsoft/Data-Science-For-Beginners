# 視覺化分布

|![總結分布與直方圖的視覺筆記](../../../../../translated_images/zh-TW/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| 視覺化分布 - _繪製者 [@nitya](https://twitter.com/nitya)_ |

在上一課中，你調查了可疑的翼展數值，並依長度比較不同鳥類類別。現在，你將探索所列物種的測量值分布情形。可疑數值值得進一步調查；離群值不一定代表錯誤。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## 探索鳥類資料集

探索資料的另一種方式，是查看資料的分布，也就是資料沿著某個軸如何排列。例如，你可能想了解此資料集中明尼蘇達州鳥類的最大翼展或最大體重整體分布情形。 

在本課程目錄中啟動 R，並確認 `ggplot2` 已安裝 (請參閱 [R 安裝與驗證指南](../README.md))。製作體重直方圖時，請保留所有鳥類：第 09 課僅篩選翼展資料的條件不適用於體重。

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | 黑腹樹鴨 | Dendrocygna autumnalis | 鴨/雁/水禽 | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | 黃褐樹鴨       | Dendrocygna bicolor    | 鴨/雁/水禽 | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | 雪雁                   | Anser caerulescens     | 鴨/雁/水禽 | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | 羅斯雁                 | Anser rossii           | 鴨/雁/水禽 | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | 大白額雁  | Anser albifrons        | 鴨/雁/水禽 | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

一般來說，你可以像上一課那樣，使用散佈圖快速查看資料的分布方式：

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![各目最大體長](../../../../../translated_images/zh-TW/max-length-per-order.e5b283d952c78c12.webp)

每個點代表一個物種的最大體長（公分），並依生物分類的目分組。若要查看某個測量值範圍內有多少物種，請使用直方圖。

## 使用直方圖

一種 <strong>直方圖</strong> 會將數值分成稱為 <strong>區間</strong>, 的範圍，然後計算每個區間中的觀測值數量。與以具名類別繪製的長條圖不同，直方圖的水平軸依照數值刻度排列。在 ggplot2 中， `geom_histogram()` 會繪製這些長條。此處每一列代表一個物種，而非一隻個體鳥類。

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![整個資料集的分布](../../../../../translated_images/zh-TW/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

大多數列出的物種最大體重低於 2,000 g。試著使用 30 個區間，而不是 10 個，看看更細緻的分布。區間的選擇會改變圖表呈現方式，但不會改變底層觀測值：

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![使用 30 個區間的分布](../../../../../translated_images/zh-TW/distribution-30bins.6a3921ea7a421bf7.webp)

整體分布呈現 <strong>右偏</strong>: 大多數觀測值集中在低值端，並向較大體重延伸出長尾。若要研究較小型的物種，可以選取一個子集，但請清楚說明篩選條件，因為新圖表不再代表所有物種。

篩選資料，只保留最大體重大於 1 且小於 60 公克的鳥類，並顯示 40 個 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![篩選後的直方圖](../../../../../translated_images/zh-TW/filtered-histogram.6bf5d2bfd8253322.webp)

✅ 若要回到全部 443 種鳥類，請使用 `data=birds` 而非 `data=birds_filtered_1`。保留 `aes(x=MaxBodyMass)` 以選取相同的測量值。

你也可以試試直方圖的一些色彩與標籤美化功能：

一種 <strong>二維直方圖</strong> 會將兩個數值軸分成矩形區間。每個矩形的顏色表示落在這兩個範圍組合中的觀測值數量。比較以公克為單位的最大體重與以公分為單位的最大體長：

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

色彩刻度表示物種數量，而非相關性的強度。請查看觀測值聚集的位置，再確認表面上看似存在的關係，在變更區間選擇後是否仍然成立。

![二維圖](../../../../../translated_images/zh-TW/2d-plot.c504786f439bd7eb.webp)

直方圖預設就很適合呈現數值資料。如果需要依據文字資料查看分布，該怎麼做？ 

## 探索文字資料的分布 

此資料集也包含鳥類類別、屬、種、科以及保育狀態等豐富資訊。讓我們深入了解這些保育資訊。依保育狀態來看，鳥類的分布情形如何？

> ✅ 資料集中使用了幾個縮寫來描述保育狀態。這些縮寫來自 [IUCN 紅皮書分類](https://www.iucnredlist.org/)，這個組織負責編錄物種的狀態。
> 
> - CR：極危
> - EN：瀕危
> - EX：滅絕
> - LC：暫無危機
> - NT：接近受脅
> - VU：易危

使用共用的區間邊界，依保育狀態分組呈現最小翼展。堆疊直方圖會將數量往上累加；重疊直方圖則以透明長條相互覆蓋，但不會將高度相加。保留原始狀態代碼，並依名稱而非偶然的排列順序對應標籤。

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

![翼展與保育狀態彙整](../../../../../translated_images/zh-TW/wingspan-conservation-collation.4024e9aa6910866a.webp)

這個包含 193 個物種的子集中，LC=179、NT=10、VU=3、EN=1。原始數量主要反映 LC 群組的情況；這並不能證明翼展可以預測保育狀態。歷史圖片呈現的是先前版本；請依照目前程式碼中的共用區間標籤與總數。

## 密度圖

一種 **核密度估計 (KDE)** 會繪製數值分布的平滑估計曲線。其垂直軸表示機率密度，而非數量：正規化曲線下方的面積為 1。這與鳥類族群密度無關；若要計算鳥類族群密度，必須知道每單位面積內個體鳥類的數量。

使用 `geom_density()` 來估計最小翼展的分布：

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![密度圖](../../../../../translated_images/zh-TW/density-plot.675ccf865b76c690.webp)

這條曲線概括了與直方圖相同的最小翼展觀測值，但其高度不能直接與長條的數量相比。平滑處理可能會隱藏資料結構，或延伸到有效測量範圍之外。現在，根據觀測值估計最大體重的分布：

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![體重密度圖](../../../../../translated_images/zh-TW/bodymass-smooth.d31ce526d82b0a1f.webp)

這個 <strong>頻寬</strong> 會控制平滑程度。較小的 `adjust` 會呈現更多局部變化；較大的值則會進一步平滑。兩種設定都不一定比較準確：

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![較不平滑的體重密度圖](../../../../../translated_images/zh-TW/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ 閱讀這類圖表可用的參數說明，並試著實驗!

比較不同生物分類目別的體重分布。每個群組的曲線下面積都是 1，因此比較的是形狀，而非群組大小。請在圖表旁保留計數表，顯示各曲線所依據的資料量：

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

只有至少有五個不同觀測值的群組才會繪製密度曲線。這項教學上的保護措施可避免對單一觀測值擬合平滑曲線，但並非統計上的保證。對於較小的群組，請改用點來檢視。
![各目別的體重](../../../../../translated_images/zh-TW/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 挑戰

找出其他領域使用直方圖的例子。圖中呈現什麼測量值？每個區間計算什麼？區間寬度會如何影響解讀？圖表愈複雜，不代表愈實用。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## 複習與自學

你使用了 `ggplot2` 來比較數值分布。若要進一步練習，請探索 `geom_density_2d()`，它會繪製兩個數值變數的估計密度等高線。請閱讀 [文件](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) ，並將等高線與相同觀測值的散佈圖進行比較。

## 作業

[運用你的技能](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->