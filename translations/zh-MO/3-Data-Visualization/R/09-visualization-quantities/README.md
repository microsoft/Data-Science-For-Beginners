# 數量視覺化

|![總結數量視覺化方法的速寫筆記](../../../../../translated_images/zh-MO/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| 數量視覺化 - _速寫筆記由 [@nitya](https://twitter.com/nitya)_ |

在本課中，你會使用 R 比較明尼蘇達州鳥類物種資料集中的測量值及類別數量。443 個資料列中的每一列描述一個物種，而非一隻個別鳥類或一次族群調查。你亦會調查可疑的測量值，而不會假設已整理好的資料集毫無錯誤。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## 使用 ggplot2 觀察翼展

用來建立各類簡單及精緻圖表的優秀程式庫是 [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html)。一般而言，使用這些程式庫繪製資料的流程包括：識別資料框中要處理的部分、對資料進行所需轉換、設定 x 軸和 y 軸的值、決定要顯示的圖表類型，然後顯示圖表。

`ggplot2` 遵循 [圖形語法](https://en.wikipedia.org/wiki/Ggplot2)：一種將圖表描述為資料、視覺映射及圖層的方法。 <strong>美學映射</strong> 將資料欄連結至視覺屬性，例如水平位置或顏色。 <strong>幾何圖形</strong> 則指定要繪製的標記，例如點、線或長條。

> ✅ 圖表 = 資料 + 美學 + 幾何圖形
>
> - 資料指資料集
> - 美學表示要研究的變數 (x 和 y 變數)
> - 幾何圖形指圖表類型 (線形圖、長條圖等。)

根據資料及你想透過圖表表達的故事， (選擇最合適的圖表) 類型。 

> - 分析隨時間變化的趨勢：線形圖
> - 比較類別值：長條圖或直條圖
> - 顯示各部分與整體的關係：圓形圖
> - 顯示數值分佈：直方圖或箱形圖
> - 顯示兩項測量值之間的關係：散佈圖

✅ 你亦可以參閱這份 ggplot2 描述性 [速查表](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) 。

## 繪製鳥類翼展線形圖

將本課目錄設為工作目錄，開啟 R 主控台並匯入資料集。開始之前，先使用 `ggplot2` 和 `dplyr` 透過你所屬機構認可的套件來源準備好 R。本課的範例不會安裝套件；請參閱 [R 驗證指引](../README.md).
> 注意：資料集存放於此 repo 根目錄的 `/data` 資料夾中。

讓我們匯入資料集並檢視首幾列。R 的 `head()` 預設會顯示六列；下表摘錄其中五列。

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

資料開頭包含文字和數字：

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

讓我們繪製最大翼展值。長度和翼展以厘米為單位 (厘米)，而體重以克為單位 (克)；下文會調查可疑的數值。

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

在此，你載入已安裝的 `ggplot2` 套件，並使用 `library("ggplot2")`. `ggplot()` 指定資料集和座標軸變數； `geom_line()` 加入線條。鳥類名稱並非時間序列，因此這條線只是探索數值，並非趨勢的證據。

![最大翼展線形圖](../../../../../translated_images/zh-MO/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

你立即注意到甚麼？似乎至少有一個離群值——翼展相當驚人! 超過 2000 厘米的翼展即超過 20 米——明尼蘇達州有翼手龍出沒嗎？讓我們調查一下。

你可以在 Excel 中排序測量值，找出這些異常數值。在此，請繼續直接從圖表中調查；未核對來源和單位前，切勿更正數值。

在 x 軸加上標籤，顯示涉及哪些鳥類：

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

我們在 `theme` 中指定角度，並在 `xlab()` 和 `ylab()` 中分別指定 x 軸和 y 軸標籤。 `ggtitle()` 為圖表/命名。

![改良版最大翼展線形圖](../../../../../translated_images/zh-MO/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

即使將標籤旋轉 45 度，數量仍然太多，難以閱讀。讓我們試試另一種方法：只標示離群值，並將標籤放在圖表內。你可以使用散佈圖騰出更多空間放置標籤：

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

這裡發生了甚麼事？你使用了 `geom_point()` 函數繪製散佈點。藉此，你為翼展 `MaxWingspan > 500` 的鳥類加上標籤，同時隱藏 x 軸上的標籤，讓圖表更簡潔。 

你有甚麼發現？

![最大翼展散佈圖](../../../../../translated_images/zh-MO/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## 篩選資料

白頭海鵰和草原隼記錄的翼展異常大。 <strong>離群值</strong> 是遠離大部分其他數值的值；它可能反映單位不一致、記錄錯誤，或是真實觀察結果。單靠圖表無法判斷是哪一種情況。建立另一個只包含翼展低於 500 厘米資料的資料框，以比較其餘數值：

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

我們為這個翼展示例建立了另一個資料框 `birds_filtered` 。請保留原始的 `birds` 資料，以便計算數量及查看其他測量值：可疑的翼展不會令鳥類的類別或體重資料失效。更正或移除觀察值前，請先根據來源調查單位。

![改良版最大翼展散佈圖](../../../../../translated_images/zh-MO/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

現在其餘翼展更容易比較了，讓我們返回完整資料集，探討其他問題。

線形圖和散佈圖可以顯示資料值及其分佈，但我們也想探討這個資料集本身所包含的數值。你可以建立視覺化圖表，回答以下有關數量的問題：

> - 每個鳥類類別有多少個已列出的物種？
> - 每種已記錄的保育狀況各有多少個已列出的物種？
> - 每個屬或目有多少個已列出的物種 (生物分類群)?

## 探索長條圖

需要展示資料分組時，長條圖十分實用。讓我們探索這個資料集中的鳥類類別，看看哪一類的物種數量最多。
讓我們計算原始資料集中的物種數量。不要將長度、體重和翼展堆疊在一起：它們的單位不同，無法有意義地相加。

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

這個 [dplyr `count()` 函數](https://dplyr.tidyverse.org/reference/count.html) 會按類別傳回一列資料。 `geom_col()` 則以這些計數作為長條高度。所有類別的數量合共為 443 個物種。

類別名稱在水平軸上過於擠迫。我們可以讓它們更易閱讀，而不改變計數。

由於類別很多，請將標籤放在垂直軸，並使用橫向長條：

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` 按類別計算列數，而 `sort = TRUE` 則按數量由多至少排序。設定因子水平可在圖表中保留這個類別順序。 `coord_flip()` 會交換座標軸，形成橫向長條。

![類別長度](../../../../../translated_images/zh-MO/category-length.7e34c296690e85d6.webp)

Ducks/Geese/Waterfowl 類別的已列出物種最多，共 45 個。這不代表明尼蘇達州的這類個別鳥類數量最多；此資料集並未測量鳥類豐度。將 `birds_count` 以表格形式與圖表一併提供，讓讀者無須依賴圖像亦能查閱確切數值。

✅ 試試計算這個資料集中的其他項目。你有甚麼意外發現嗎？

## 比較資料

你可以建立新的座標軸，嘗試比較不同的分組資料。試試根據鳥類類別比較其最大長度：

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

我們將原始 `birds` 資料按 `Category`進行摘要：每個類別的最大長度和最小長度，以厘米為單位。這兩個極值可能屬於不同物種，並非同一隻鳥的長度範圍。

![資料比較](../../../../../translated_images/zh-MO/comparingdata.f486a450d61c7ca5.webp)

將數值與你對這些鳥類的預期比較，但接受結果前請先查看表格。圖表看起來合理，並不能證明底層測量資料正確。

你可以透過疊加資料，製作更有趣的長條圖。讓我們在指定鳥類類別上疊加最小長度和最大長度：

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![疊加數值](../../../../../translated_images/zh-MO/superimposed-values.5363f0705a1da416.webp)

藍色長條表示該類別記錄到的最大長度；橙色表示記錄到的最小長度。兩者是疊加，而非相加。請在表格中列出這些數值並解釋顏色，讓讀者不必猜測兩條長條代表甚麼。

## 🚀 挑戰

這個鳥類資料集提供豐富資料，介紹特定生態系統中不同種類的鳥類。上網搜尋其他以鳥類為主題的資料集，並練習為這些鳥類建立圖表，發掘你未曾留意的事實。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## 複習及自學

你已使用 `ggplot2` 將數量視覺化。作為選做練習，可以探索其他視覺化程式庫，例如 [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) 或 [Plotly](https://github.com/plotly/plotly.R#readme)，並比較它們如何呈現相同資料。

## 作業

[線形圖、散佈圖及長條圖](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->