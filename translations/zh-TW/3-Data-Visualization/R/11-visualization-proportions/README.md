# 比例視覺化

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/zh-TW/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|比例視覺化 - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

在本課程中，你將視覺化 <strong>比例</strong>: 類別計數除以觀測值總數。Agaricus/Lepiota 蘑菇資料集包含 8,124 個假想樣本，每個樣本有 23 個欄位。列數並不代表不同物種的數量，也不代表其在自然界中的豐度估計。

這些樣本僅供學習資料分析，不能用來判斷真實蘑菇是否安全可食。你將比較三種呈現整體中各部分的方式：

- 圓餅圖 🥧
- 甜甜圈圖 🍩
- 華夫餅圖 🧇

> 💡 使用本課程中的 ggplot2 範例探索蘑菇資料集。Microsoft 的 [Charticulator 存放庫](https://github.com/microsoft/charticulator) 已封存；其歷史教學內容並非必要或持續維護的學習途徑。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## 認識你的蘑菇 🍄

在本課程目錄中啟動 R，並使用 `ggplot2` 以及 `dplyr` 已安裝；請參閱 [R 設定與驗證指南](../README.md)。這些假想的蘑菇樣本是用來學習分析，而非安全辨識或判斷是否可食。讓我們匯入資料：

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

系統會列印出一個表格，裡面有一些很適合分析的資料：


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
這些欄位以文字描述類別。若要繪製比例圖，請計算各類別中的列數；不必替類別名稱指派任意數字。 `names()` 會列出欄位名稱，而非資料型別。預設情況下， `read.csv()` 會將欄位名稱中的連字號改成句點，因此程式碼使用 `cap.color` 而非 `cap-color`:

```r
names(mushrooms)
```

輸出結果如下：

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

依照 `class` 欄位分組，再使用 `n()` 計算每個群組中的樣本數：

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


列印新的摘要 `grouped`；原始列仍保留在 `mushrooms` 中：

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



如果按照此表呈現的順序建立類別標籤，就可以繪製圓餅圖。 

## 圓餅圖!

一張 <strong>圓餅圖</strong> 會將圓形分成扇形，各扇形的大小與計數成比例。這兩個類別合計為 8,124 個樣本：51.8% 可食用，48.2% 有毒。請將表格與圖表並列，讓讀者不必從扇形角度估算數值。

```r
pie(grouped$count,grouped$class, main="Edible?")
```

瞧，這張圓餅圖依蘑菇的兩種類別，呈現了資料中的比例。標籤順序正確非常重要，尤其是在此處，因此務必確認建立標籤陣列時使用的順序!

![圓餅圖](../../../../../translated_images/zh-TW/pie1-wb.685df063673751f4.webp)

## 甜甜圈圖!

甜甜圈圖是一種視覺效果較有趣的圓餅圖，中間有一個洞。讓我們用這種方式來查看資料。

看看蘑菇生長的各種棲地：

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

輸出結果如下：

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


這裡會依棲地將資料分組。表中列出 7 種棲地，請將它們用作甜甜圈圖的標籤：

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![甜甜圈圖](../../../../../translated_images/zh-TW/donut-wb.34e6fb275da9d834.webp)

這段程式碼只使用 ggplot2：堆疊直條會在極座標中變成圓環。標籤與計數取自相同的 habitat 欄位。

若有七種類別，標示標籤的水平長條圖通常比扇形更容易比較。無論使用哪種圖表，都請附上棲地計數表，讓讀者無須依賴顏色也能查閱數值。

現在你已經知道如何將資料分組，並以圓餅圖或甜甜圈圖呈現，可以繼續探索其他圖表類型。試試華夫餅圖，這是探索數量的另一種呈現方式。

## 華夫餅圖!

華夫餅圖以方格網格呈現比例。我們可以使用已載入的 ggplot2 建立圖表，不必在分析期間安裝其他套件。

選取資料中的一個區段來分組：

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

建立標籤並將資料分組，即可建立華夫餅圖：

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

最大餘數法會先配置整數格數，再將剩餘格數分配給小數部分最大的類別。總計 1,000 格，代表 100%；每個類別與其精確比例的差距都小於一格。顏色名稱會對應類別，而非假設的排序順序。

![華夫餅圖](../../../../../translated_images/zh-TW/waffle.aaa75c5337735a6e.webp)

你已練習三種呈現整體中各部分的方式。選擇圖表之前，請確認類別彼此不重疊，且計數總和等於所述總數。請保留精確計數；若精確比較比呈現部分與整體的關係更重要，請使用長條圖。

## 🚀 挑戰

使用 ggplot2，以圓餅圖和長條圖比較相同的類別計數。保持類別標籤與顏色一致，並說明哪種圖表較容易比較細微差異。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## 複習與自學

有時候不容易判斷何時該使用圓餅圖、甜甜圈圖或華夫餅圖。以下有幾篇相關文章可供閱讀：

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

請自行研究，進一步了解這個令人猶豫的選擇。

## 作業

[在 Excel 中試試看](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->