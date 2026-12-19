# 比例視覺化

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/zh-MO/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|比例視覺化 - _草圖筆記由 [@nitya](https://twitter.com/nitya)_ |

在本課程中，你將視覺化 <strong>比例</strong>: 類別計數除以觀察值總數。Agaricus/Lepiota 蘑菇資料集包含 8,124 個假設樣本及 23 個欄位。行數並非不同物種的數量，也不是對其在自然界中豐度的估算。

這些樣本用於學習資料分析，而非判斷真正的蘑菇是否可以安全食用。你將比較三種呈現整體各部分的方法：

- 圓形圖 🥧
- 環形圖 🍩
- 華夫餅圖 🧇

> 💡 使用本課程中的 ggplot2 範例探索蘑菇資料集。Microsoft 的 [Charticulator 儲存庫](https://github.com/microsoft/charticulator) 已封存；其舊有教學並非必修或持續維護的學習路徑。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## 認識你的蘑菇 🍄

在本課程目錄中啟動 R，並使用 `ggplot2` 及 `dplyr` 已安裝；請參閱 [R 設定與驗證指南](../README.md)。這些假設的蘑菇樣本用於學習分析，並非用來安全辨認蘑菇或判斷其是否可食用。現在匯入資料：

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

系統會輸出一個包含豐富分析資料的表格：


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| 有毒 | 凸面    | 光滑      | 棕色     | 有菌環 | 刺鼻 | 離生            | 密集        | 窄    | 黑色      | 漸寬   | 等寬      | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一個         | 垂生   | 黑色             | 分散  | 市區   |
| 可食用    | 凸面    | 光滑      | 黃色    | 有菌環 | 杏仁味  | 離生            | 密集        | 寬     | 黑色      | 漸寬   | 棒狀       | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一個         | 垂生   | 棕色             | 眾多   | 草地 |
| 可食用    | 鐘形      | 光滑      | 白色     | 有菌環 | 茴香味   | 離生            | 密集        | 寬     | 棕色      | 漸寬   | 棒狀       | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一個         | 垂生   | 棕色             | 眾多   | 草甸 |
| 有毒 | 凸面 | 鱗狀 | 白色 | 有菌環 | 刺鼻 | 離生 | 密集 | 窄 | 棕色 | 漸寬 | 等寬 | 光滑 | 光滑 | 白色 | 白色 | 部分 | 白色 | 一個 | 垂生 | 黑色 | 分散 | 市區 |
| 可食用 | 凸面 | 光滑 | 綠色 | 沒有菌環 | 無 | 離生 | 擁擠 | 寬 | 黑色 | 漸尖 | 等寬 | 光滑 | 光滑 | 白色 | 白色 | 部分 | 白色 | 一個 | 短暫 | 棕色 | 豐富 | 草地 |
| 可食用 | 凸面 | 鱗狀 | 黃色 | 有菌環 | 杏仁味 | 離生 | 密集 | 寬 | 棕色 | 漸寬 | 棒狀 | 光滑 | 光滑 | 白色 | 白色 | 部分 | 白色 | 一個 | 垂生 | 黑色 | 眾多 | 草地 |
      
各欄以文字描述類別。要繪製比例圖，只需計算每個類別的行數；毋須為類別名稱任意指定數值。 `names()` 會列出欄位名稱，而非其資料類型。預設情況下， `read.csv()` 會將欄位名稱中的連字號改為句點，因此程式碼使用 `cap.color` 而非 `cap-color`:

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

按 `class` 欄位將行分組，然後使用 `n()` 計算每組的樣本數：

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


輸出新的摘要 `grouped`；中的原始行 `mushrooms` 仍然保留：

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| 可食用 | 4208 |
| 有毒| 3916 |



如果依照此表列出的順序建立類別標籤，就可以繪製圓形圖。 

## 圓形圖!

圓形圖 <strong>圓形圖</strong> 會將圓形分成與計數成比例的扇形。兩個類別合共構成 8,124 個樣本：51.8% 可食用，48.2% 有毒。請將表格放在圖表旁邊，讓讀者毋須從扇形角度估算數值。

```r
pie(grouped$count,grouped$class, main="Edible?")
```

瞧，這個圓形圖顯示了蘑菇資料中兩個類別的比例。正確排列標籤的順序尤其重要，因此請務必核對建立標籤陣列時所用的順序!

![圓形圖](../../../../../translated_images/zh-MO/pie1-wb.685df063673751f4.webp)

## 環形圖!

環形圖是較具視覺趣味的圓形圖，中間有一個洞。讓我們用這種方法看看資料。

看看蘑菇生長的各種棲息地：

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
| 草地    | 2148 |
| 落葉| 832 |
| 草甸    | 292 |
| 小徑| 1144 |
| 市區    | 368 |
| 廢地| 192 |
| 林地| 3148 |


這裡是按棲息地對資料分組。表中列出 7 種棲息地，因此將它們用作環形圖的標籤：

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![環形圖](../../../../../translated_images/zh-MO/donut-wb.34e6fb275da9d834.webp)

這段程式碼只使用 ggplot2：堆疊直條在極座標中會變成圓環。標籤與計數來自同一個棲息地欄位。

有七個類別時，帶標籤的水平長條圖通常比扇形更容易比較。無論使用哪種圖表，都請將棲息地計數表一併列出，讓讀者無須依賴顏色也能查看數值。

現在你已學會如何將資料分組，再以圓形圖或環形圖呈現，接下來可以探索其他圖表類型。試試華夫餅圖，這是另一種呈現數量的方法。

## 華夫餅圖!

華夫餅圖以方格呈現比例。我們可以使用已載入的 ggplot2 建立圖表，分析過程中毋須安裝其他套件。

選取資料中的一個部分進行分組：

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

建立標籤並將資料分組，以製作華夫餅圖：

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

最大餘數法先分配整數方格，再將剩餘方格分配給小數部分最大的類別。1,000 個方格合共代表 100%；每個類別與其精確比例的差距均少於一格。顏色名稱對應各個類別，而非預設的排序。

![華夫餅圖](../../../../../translated_images/zh-MO/waffle.aaa75c5337735a6e.webp)

你已練習三種呈現整體各部分的方法。選擇其中一種前，請確認各類別沒有重疊，而且計數總和與所列總數一致。請保留精確計數；如果精確比較比呈現部分與整體的關係更重要，請使用長條圖。

## 🚀 挑戰

使用 ggplot2，以圓形圖和長條圖比較相同的類別計數。保持類別標籤和顏色一致，並說明哪種圖表更容易比較細微差異。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## 複習與自學

有時候不容易判斷應該使用圓形圖、環形圖還是華夫餅圖。以下是一些相關文章：

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

請自行搜尋更多資料，了解這個令人難以抉擇的問題。

## 作業

[在 Excel 中試試](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->