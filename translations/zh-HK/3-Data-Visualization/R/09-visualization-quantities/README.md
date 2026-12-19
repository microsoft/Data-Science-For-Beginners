# 數量視覺化

|![總結數量視覺化方法的速寫筆記](../../../../../translated_images/zh-HK/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| 數量視覺化 - _速寫筆記由 [@nitya](https://twitter.com/nitya)_ |

在本課堂中，你會使用 R 比較明尼蘇達州鳥類物種資料集中的測量值和類別計數。443 個資料列各自描述一個物種，而非個別鳥類或族群調查。你亦會調查可疑的測量值，而不是假設已整理好的資料集必定沒有錯誤。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## 使用 ggplot2 觀察翼展

其中一個非常適合建立各種簡單及複雜繪圖和圖表的程式庫是 [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html)。一般而言，使用這些程式庫繪製資料的流程包括：識別資料框中要處理的部分、對資料作所需轉換、指定 x 軸和 y 軸的值、決定要顯示哪種圖表，然後顯示圖表。

`ggplot2` 遵循 [圖形語法](https://en.wikipedia.org/wiki/Ggplot2)：一種將圖表描述為資料、視覺映射和圖層的方法。 <strong>美學映射</strong> 會將一個欄連繫至視覺屬性，例如水平位置或顏色。 <strong>幾何物件</strong> 則指定要繪製的標記，例如點、線或長條。

> ✅ 繪圖 = 資料 + 美學映射 + 幾何物件
>
> - 資料是指資料集
> - 美學映射表示要研究的變數 (x 和 y 變數)
> - 幾何物件是指圖表類型 (折線圖、長條圖等。)

根據你的資料和 (類型) 以及你想透過繪圖傳達的故事，選擇最合適的幾何物件。 

> - 分析隨時間變化的趨勢：折線圖
> - 比較不同類別的值：長條圖或直條圖
> - 顯示各部分與整體的關係：圓形圖
> - 顯示數值分佈：直方圖或箱形圖
> - 顯示兩個測量值之間的關係：散佈圖

✅ 你亦可以參閱這份介紹性 [速查表](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) ，了解 ggplot2。

## 建立鳥類翼展值的折線圖

將本課堂目錄設為工作目錄，開啟 R 主控台並匯入資料集。開始之前，先在 R 中準備好 `ggplot2` 和 `dplyr` ，並使用你所屬機構認可的套件來源。本例不會安裝套件；請參閱 [R 驗證指示](../README.md).
> 注意：資料集儲存在此 repo 的根目錄內的 `/data` 資料夾。

讓我們匯入資料集並檢視最初幾個資料列。R 的 `head()` 預設會顯示六個資料列；下表只摘錄五個資料列。

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

資料的開頭包含文字和數字：

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

讓我們繪製最大翼展值。長度和翼展以厘米計 (厘米)，體重則以克計 (克)；下文會調查可疑的數值。

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

在這裏，你會載入已安裝的 `ggplot2` 套件，並使用 `library("ggplot2")`. `ggplot()` 指定資料集和座標軸變數； `geom_line()` 則會新增折線。鳥類名稱並非時間序列，因此這條折線只是用來探索數值，並不能證明存在趨勢。

![最大翼展折線圖](../../../../../translated_images/zh-HK/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

你立即留意到甚麼？似乎至少有一個離群值——翼展也太大了吧! 翼展超過 2000 厘米，即超過 20 米——明尼蘇達州有翼手龍出沒嗎？讓我們調查一下。

你可以在 Excel 中排序測量值，找出這些異常值。在這裏，請繼續直接透過圖表調查；未核對來源和單位之前，不要更正數值。

在 x 軸加上標籤，顯示涉及哪些鳥類：

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

我們在 `theme` 中指定角度，並在 `xlab()` 和 `ylab()` 中分別指定 x 軸和 y 軸標籤。 `ggtitle()` 會為圖表命名/圖表。

![改良版最大翼展折線圖](../../../../../translated_images/zh-HK/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

即使將標籤旋轉 45 度，數量仍然太多，難以閱讀。讓我們試試另一個方法：只標示離群值，並將標籤放在圖表內。你可以使用散佈圖，騰出更多空間放置標籤：

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

這裏發生了甚麼事？你使用了 `geom_point()` 函數繪製散佈點。藉此，你為翼展 `MaxWingspan > 500` 的鳥類加上標籤，並隱藏 x 軸標籤，令圖表更簡潔。 

你發現了甚麼？

![最大翼展散佈圖](../../../../../translated_images/zh-HK/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## 篩選資料

白頭海鵰和草原獵鷹所記錄的翼展異常大。 <strong>離群值</strong> 是指遠離大部分其他數值的值；這可能反映單位不一致、記錄錯誤，或是真實觀測結果。單靠圖表無法判斷原因。建立一個新的資料框，只保留翼展少於 500 厘米的資料，以便比較其餘數值：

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

我們為這個翼展示例建立了一個獨立資料框 `birds_filtered` 。保留原來的 `birds` 資料，以便進行計數和分析其他測量值：可疑的翼展並不會令該鳥類的類別或體重資料失效。更正或移除觀測值之前，請先對照來源調查單位。

![改良版最大翼展散佈圖](../../../../../translated_images/zh-HK/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

現在其餘翼展值更容易比較了，讓我們回到完整資料集，探討其他問題。

折線圖和散佈圖可以顯示資料值及其分佈，但我們也想思考這個資料集本身包含哪些值。你可以建立視覺化圖表，回答以下有關數量的問題：

> - 每個鳥類類別列出了多少個物種？
> - 每種已記錄的保育狀態列出了多少個物種？
> - 每個屬或目列出了多少個物種 (生物分類群組)?

## 探索長條圖

當你需要顯示資料分組時，長條圖十分實用。讓我們探索此資料集中的鳥類類別，看看哪一類的物種數量最多。
讓我們計算原始資料集中的物種數量。不要將長度、體重和翼展加在一起：它們的單位各不相同，無法作有意義的加總。

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

這個 [dplyr `count()` 函數](https://dplyr.tidyverse.org/reference/count.html) 會為每個類別傳回一個資料列。 `geom_col()` 會將這些計數用作長條高度。全部加起來是 443 個物種。

類別名稱擠滿了水平軸。我們可以在不改變計數的情況下，讓它們更容易閱讀。

由於類別很多，可以將標籤放在垂直軸，並使用橫向長條：

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` 會按類別計算資料列數，而 `sort = TRUE` 會按計數由大至小排序。設定因子的各個水平，可在圖表中保留此類別順序。 `coord_flip()` 會交換座標軸，繪製橫向長條。

![類別－長度](../../../../../translated_images/zh-HK/category-length.7e34c296690e85d6.webp)

鴨類/雁類/水禽類別列出的物種最多，共 45 個。這不代表它在明尼蘇達州的個體鳥類數量最多；此資料集並沒有測量鳥類豐度。請將 `birds_count` 以表格形式與圖表一併提供，讓讀者無需單靠圖片便能查閱確切數值。

✅ 試試在這個資料集上進行其他計數。有沒有甚麼令你意外？

## 比較資料

你可以建立新的座標軸，嘗試比較不同的分組資料。試按鳥類類別比較 MaxLength：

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

我們按類別整理了原始 `birds` 資料： `Category`每個類別中最大的最大長度和最小的最小長度，單位為厘米。這兩個極值可能來自不同物種，並非同一隻鳥的長度範圍。

![比較資料](../../../../../translated_images/zh-HK/comparingdata.f486a450d61c7ca5.webp)

將數值與你對這些鳥類的預期比較，但在接受結果之前，請先檢查表格。圖表看起來合理，並不能證明底層測量值正確。

你可以疊加資料，建立更有趣的長條圖視覺化效果。讓我們在指定鳥類類別中疊加最小和最大長度：

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![疊加的數值](../../../../../translated_images/zh-HK/superimposed-values.5363f0705a1da416.webp)

藍色長條顯示該類別中記錄到的最大長度；橙色長條則顯示記錄到的最小長度。兩者是疊加呈現，而非相加。請在表格中列出這些數值，並解釋顏色的含義，避免讀者需要自行推斷兩條長條代表甚麼。

## 🚀 挑戰

這個鳥類資料集提供了大量有關特定生態系統內不同鳥類的資訊。到網上搜尋其他以鳥類為主題的資料集，並練習為這些鳥類建立圖表，發掘你未曾留意的事實。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## 複習及自學

你已使用 `ggplot2` 將數量視覺化。作為選修練習，可以探索其他視覺化程式庫，例如 [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) 或 [Plotly](https://github.com/plotly/plotly.R#readme)，並比較它如何呈現相同的資料。

## 作業

[折線圖、散佈圖和長條圖](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->