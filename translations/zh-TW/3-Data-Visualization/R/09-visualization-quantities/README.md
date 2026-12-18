# 數量視覺化

|![概述數量視覺化方式的素描筆記](../../../../../translated_images/zh-TW/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| 數量視覺化 - _素描筆記由 [@nitya](https://twitter.com/nitya)_ |

在本課程中，你將使用 R 比較明尼蘇達州鳥類物種資料集中的測量值並計算類別數量。443 列資料中的每一列都描述一個物種，而非單一鳥隻或族群調查。你也會調查可疑的測量值，而不是假設已整理好的資料集毫無錯誤。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## 使用 ggplot2 觀察翼展

要建立各種類型的簡單或精緻圖表，優秀的函式庫是 [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html)。一般而言，使用這些函式庫繪製資料的流程包括：找出資料框中要處理的部分、對資料進行所需的轉換、指定 x 軸與 y 軸的值、決定要呈現哪種圖表，然後顯示圖表。

`ggplot2` 遵循 [圖形文法](https://en.wikipedia.org/wiki/Ggplot2)：一種將圖表描述為資料、視覺對應與圖層的方式。 <strong>美學對應</strong> 會將資料欄連結至視覺屬性，例如水平位置或顏色。 <strong>幾何物件</strong> 則指定要繪製的標記，例如點、線或長條。

> ✅ 圖表 = 資料 + 美學 + 幾何物件
>
> - 資料指的是資料集
> - 美學表示要研究的變數 (x 與 y 變數)
> - 幾何物件指的是圖表類型 (折線圖、長條圖等。)

根據你的資料和想透過圖表傳達的訊息， (選擇最合適的圖表) 類型。 

> - 分析隨時間變化的趨勢：折線圖
> - 比較類別數值：長條圖或直條圖
> - 顯示各部分與整體的關係：圓餅圖
> - 顯示數值分布：直方圖或盒鬚圖
> - 顯示兩個測量值之間的關係：散佈圖

✅ 你也可以參考這份關於 ggplot2 的說明 [速查表](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) 。

## 建立鳥類翼展值的折線圖

將本課程目錄設為工作目錄，開啟 R 主控台並匯入資料集。開始之前，先使用 `ggplot2` 和 `dplyr` ，透過你所屬機構核准的套件來源準備好 R。本範例不會安裝套件；請參閱 [R 驗證說明](../README.md).
> 注意：資料集存放在此儲存庫的根目錄中的 `/data` 資料夾。

接著匯入資料集並檢視前幾列。R 的 `head()` 預設會顯示六列；下表摘錄其中五列。

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

資料開頭的內容混合了文字與數字：

|      | 名稱                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | 黑腹樹鴨 | Dendrocygna autumnalis | 鴨/雁/水禽 | 雁形目 | 鴨科 | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | 黃褐樹鴨       | Dendrocygna bicolor    | 鴨/雁/水禽 | 雁形目 | 鴨科 | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | 雪雁                   | Anser caerulescens     | 鴨/雁/水禽 | 雁形目 | 鴨科 | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | 羅斯雁                 | Anser rossii           | 鴨/雁/水禽 | 雁形目 | 鴨科 | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | 白額雁  | Anser albifrons        | 鴨/雁/水禽 | 雁形目 | 鴨科 | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

讓我們繪製最大翼展值。長度與翼展以公分 (公分)為單位，體重則以公克 (公克)為單位；下文會調查可疑的數值。

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

在這裡，載入已安裝的 `ggplot2` 套件，並使用 `library("ggplot2")`. `ggplot()` 指定資料集和座標軸變數； `geom_line()` 則會新增一條線。鳥類名稱並非時間序列，因此這條折線只是探索數值，並不代表趨勢。

![最大翼展折線圖](../../../../../translated_images/zh-TW/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

你立刻注意到什麼？似乎至少有一個離群值——翼展相當驚人! 翼展超過 2000 公分，相當於 20 公尺以上——明尼蘇達州有翼龍出沒嗎？我們來調查看看。

你可以在 Excel 中排序測量值，找出這些異常數值。在這裡，請繼續直接從圖表中調查；未查核來源與單位前，請勿修正這些數值。

在 x 軸新增標籤，顯示相關鳥類的種類：

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

我們在 `theme` 中指定角度，並在 `xlab()` 和 `ylab()` 中分別指定 x 軸與 y 軸標籤。 `ggtitle()` 則會為圖表/指定名稱。

![改善後的最大翼展折線圖](../../../../../translated_images/zh-TW/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

即使將標籤旋轉 45 度，數量仍然太多，難以閱讀。讓我們試試不同的策略：只標示離群值，並將標籤放在圖表內。你可以使用散佈圖，騰出更多空間放置標籤：

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

這裡發生了什麼事？你使用了 `geom_point()` 函式來繪製散佈點，並為 `MaxWingspan > 500` 的鳥類加上標籤，同時隱藏 x 軸標籤，讓圖表不那麼雜亂。 

你發現了什麼？

![最大翼展散佈圖](../../../../../translated_images/zh-TW/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## 篩選資料

白頭海鵰和草原隼的翼展紀錄異常大。 <strong>離群值</strong> 是指遠離大多數其他數值的值；這可能反映了單位不一致、記錄錯誤，或是真實觀察結果。單靠圖表無法判斷原因。請建立一個只包含翼展小於 500 公分資料的獨立資料框，以比較其餘數值：

```r
birds_filtered <- subset(birds, MaxWingspan < 500)

ggplot(data=birds_filtered, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  ylab("Wingspan (CM)") +
  xlab("Birds") +
  ggtitle("Max Wingspan in Centimeters") + 
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) +
  theme(axis.text.x=element_blank(), axis.ticks.x=element_blank())
```

我們為這個翼展範例建立了一個獨立資料框 `birds_filtered` 。計數與其他測量值仍應使用原始 `birds` 資料：可疑的翼展不會使鳥類的類別或體重資料失效。修正或移除觀測值之前，請先根據來源調查單位。

![改善後的最大翼展散佈圖](../../../../../translated_images/zh-TW/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

現在其餘翼展比較起來更容易了，接著回到完整資料集，探討其他問題。

折線圖與散佈圖能呈現資料值及其分布，但我們也想了解這個資料集中各項數值所代表的意義。你可以建立視覺化圖表，回答以下數量相關問題：

> - 列出的物種中，每個鳥類類別各有多少種？
> - 列出的物種中，每種已記錄的保育狀態各有多少種？
> - 列出的物種中，每個屬或目各有多少種 (生物分類群)?

## 探索長條圖

需要呈現資料分組時，長條圖很實用。讓我們探索此資料集中有哪些鳥類類別，看看哪一類的物種數量最多。
讓我們計算原始資料集中的物種數量。請勿將長度、體重與翼展堆疊在一起：它們的單位不同，無法有意義地相加。

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

使用 [dplyr `count()` 函式](https://dplyr.tidyverse.org/reference/count.html) 會以每個類別為單位傳回一列。 `geom_col()` 會以這些計數作為長條高度。所有長條的總和為 443 個物種。

類別名稱擠滿了水平軸。我們可以讓標籤更容易閱讀，而不改變計數。

由於類別很多，請將標籤放在垂直軸，並使用橫向長條：

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` 會計算每個類別的資料列數，而 `sort = TRUE` 會依計數從大到小排序。設定因子層級可在圖表中保留此類別順序。 `coord_flip()` 會交換座標軸，產生橫向長條。

![類別長度](../../../../../translated_images/zh-TW/category-length.7e34c296690e85d6.webp)

鴨、/雁與/水禽類別的列出物種數量最多，共 45 種。這不代表明尼蘇達州這個類別的個體鳥類數量最多；此資料集並未測量個體數量。請將 `birds_count` 以表格形式與圖表並列，讓讀者不必依賴圖片也能查得確切數值。

✅ 試試這個資料集中的其他計數。有哪些結果讓你感到意外？

## 比較資料

你可以建立新的座標軸，嘗試比較不同的分組資料。試著依鳥類類別比較 MaxLength：

```r
birds_grouped <- birds %>%
  group_by(Category) %>%
  summarise(
  MaxLength = max(MaxLength, na.rm = T),
  MinLength = min(MinLength, na.rm = TRUE),
  .groups = "drop"
           ) %>%
  arrange(Category)
  
ggplot(birds_grouped,aes(Category,MaxLength))+geom_bar(stat="identity")+coord_flip()
```

我們根據原始 `birds` 資料進行摘要， `Category`：以公分為單位，列出每個類別中最大與最小的最大長度。這兩個極值可能屬於不同物種，並非同一隻鳥的長度範圍。

![比較資料](../../../../../translated_images/zh-TW/comparingdata.f486a450d61c7ca5.webp)

將這些數值與你對這些鳥類的預期相比，但在接受結果之前，請先查核表格。圖表看起來合理，不代表底層測量值正確。

你可以將資料疊加，製作更有趣的長條圖。讓我們在同一鳥類類別中疊加最小與最大長度：

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![疊加的數值](../../../../../translated_images/zh-TW/superimposed-values.5363f0705a1da416.webp)

藍色長條顯示該類別中記錄的最大長度；橘色則顯示記錄的最小長度。兩者是重疊呈現，而非相加。請在表格中提供這些數值，並說明顏色代表的意義，讓讀者不必自行推測兩種長條的含義。

## 🚀 挑戰

這個鳥類資料集提供了豐富資訊，涵蓋特定生態系中的不同鳥類。上網搜尋其他以鳥類為主題的資料集，並練習以這些鳥類建立圖表，發掘你原本不知道的事實。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## 複習與自學

你已使用 `ggplot2` 來呈現數量。若想選擇性練習，可以探索其他視覺化函式庫，例如 [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) 或 [Plotly](https://github.com/plotly/plotly.R#readme)，並比較它們呈現相同資料的方式。

## 作業

[折線圖、散佈圖與長條圖](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->