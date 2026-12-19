# 比例視覺化

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/zh-HK/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|比例視覺化 - _視覺筆記由 [@nitya](https://twitter.com/nitya)_ |

在本課堂中，你會將 <strong>比例</strong>: 類別的數量除以觀測值總數。Agaricus/Lepiota 蘑菇資料集包含 8,124 個假設樣本，每個樣本有 23 個欄位。列數並非不同物種的數量，也不是對其在大自然中豐度的估算。

這些樣本只用於學習資料分析，並非用來判斷真實蘑菇是否安全可食用。你會比較三種呈現整體中各部分的方法：

- 圓餅圖 🥧
- 圓環圖 🍩
- 華夫餅圖 🧇

> 💡 使用本課堂中的 ggplot2 範例探索蘑菇資料集。Microsoft 的 [Charticulator 儲存庫](https://github.com/microsoft/charticulator) 已封存；其中的舊教學並非必要或持續維護的學習途徑。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## 認識蘑菇 🍄

在本課堂目錄中啟動 R，並使用 `ggplot2` 和 `dplyr` （已安裝）；請參閱 [R 設定與驗證指南](../README.md)。這些假設的蘑菇樣本用於學習分析，不用於安全識別或判斷是否可食用。現在匯入資料：

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

系統會列印一個適合用來分析的資料表：


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| 有毒 | 凸形    | 光滑      | 棕色     | 有瘀傷 | 刺鼻 | 離生            | 緊密        | 窄    | 黑色      | 擴大   | 相等      | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一個         | 垂生   | 黑色             | 零散  | 市區   |
| 可食用    | 凸形    | 光滑      | 黃色    | 有瘀傷 | 杏仁味  | 離生            | 緊密        | 寬     | 黑色      | 擴大   | 棒狀       | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一個         | 垂生   | 棕色             | 大量   | 草地 |
| 可食用    | 鐘形      | 光滑      | 白色     | 有瘀傷 | 茴香味   | 離生            | 緊密        | 寬     | 棕色      | 擴大   | 棒狀       | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一個         | 垂生   | 棕色             | 大量   | 草甸 |
| 有毒 | 凸形 | 鱗片狀 | 白色 | 有瘀傷 | 刺鼻 | 離生 | 緊密 | 窄 | 棕色 | 擴大 | 相等 | 光滑 | 光滑 | 白色 | 白色 | 部分 | 白色 | 一個 | 垂生 | 黑色 | 零散 | 市區 |
| 可食用 | 凸形 | 光滑 | 綠色 | 沒有瘀傷 | 沒有 | 離生 | 擁擠 | 寬 | 黑色 | 漸尖 | 相等 | 光滑 | 光滑 | 白色 | 白色 | 部分 | 白色 | 一個 | 易消失 | 棕色 | 豐富 | 草地 |
| 可食用 | 凸形 | 鱗片狀 | 黃色 | 有瘀傷 | 杏仁味 | 離生 | 緊密 | 寬 | 棕色 | 擴大 | 棒狀 | 光滑 | 光滑 | 白色 | 白色 | 部分 | 白色 | 一個 | 垂生 | 黑色 | 大量 | 草地 |
      
各欄以文字描述類別。要繪製比例圖，只需計算每個類別的列數；無須為類別名稱任意指定數值。 `names()` 會列出欄位名稱，而非其資料類型。預設情況下， `read.csv()` 會將欄位名稱中的連字號改為句點，因此程式碼會使用 `cap.color` 而非 `cap-color`:

```r
names(mushrooms)
```

輸出如下：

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

按 `class` 欄分組列，然後使用 `n()` 計算每組中的樣本數：

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


列印新的摘要 `grouped`；原本在 `mushrooms` 中的列仍然保留：

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| 可食用 | 4208 |
| 有毒| 3916 |



如果按照此表所列的順序建立 class 類別標籤，就可以製作圓餅圖。 

## 圓餅圖!

一張 <strong>圓餅圖</strong> 會將圓形分成大小與數量成比例的扇形。兩個類別合共構成 8,124 個樣本的整體：51.8% 可食用，48.2% 有毒。請在圖表旁保留資料表，讓讀者毋須從扇形角度估算數值。

```r
pie(grouped$count,grouped$class, main="Edible?")
```

瞧，這就是根據蘑菇的兩個類別，顯示資料比例的圓餅圖。標籤順序正確與否相當重要，尤其是這個例子，因此請務必核對標籤陣列的建立順序!

![圓餅圖](../../../../../translated_images/zh-HK/pie1-wb.685df063673751f4.webp)

## 圓環圖!

圓環圖是一種視覺效果較有趣的圓餅圖，中間有一個圓孔。讓我們用這種方法來看看資料。

看看蘑菇生長的各種棲息地：

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

輸出如下：

| habitat| count |
| --------- | --------- |
| 草地    | 2148 |
| 落葉| 832 |
| 草甸    | 292 |
| 路徑| 1144 |
| 市區    | 368 |
| 廢棄物| 192 |
| 木材| 3148 |


在這裏，你會按棲息地將資料分組。表中列出 7 個棲息地，因此可用它們作為圓環圖的標籤：

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![圓環圖](../../../../../translated_images/zh-HK/donut-wb.34e6fb275da9d834.webp)

這段程式碼只使用 ggplot2：在極座標中，堆疊直條會變成圓環。標籤與數量來自同一個 habitat 欄。

對於七個類別，使用標籤的橫向長條圖通常比扇形圖更容易比較。無論使用哪一種圖表，請同時保留棲息地數量表，讓讀者無須依賴顏色也能查閱數值。

現在你已知道如何將資料分組，再以圓餅圖或圓環圖呈現，可以繼續探索其他圖表類型。試試華夫餅圖，以另一種方式探索數量。

## 華夫餅圖!

華夫餅圖以方格網顯示比例。我們可以使用已載入的 ggplot2 製作，分析期間無須安裝其他套件。

選取一部分資料來分組：

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

建立標籤並將資料分組，即可製作華夫餅圖：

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

最大餘數法會先分配整數格，再將剩餘格子分配給小數部分最大的類別。1,000 個格子合共代表 100%；每個類別與其精確比例的差距少於一格。顏色名稱對應各個類別，而非假設的排序。

![華夫餅圖](../../../../../translated_images/zh-HK/waffle.aaa75c5337735a6e.webp)

你已練習三種呈現整體中各部分的方法。選擇圖表前，請確認類別之間沒有重疊，而且其數量總和等於所述總數。保留精確數量；如果精確比較比整體比例視覺化更重要，請使用長條圖。

## 🚀 挑戰

使用 ggplot2，以圓餅圖和長條圖比較相同的類別數量。保持類別標籤和顏色一致，並說明哪種圖表較容易比較細微差異。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## 複習與自學

有時候不容易判斷何時該使用圓餅圖、圓環圖或華夫餅圖。以下是一些相關文章：

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

自行搜尋更多資料，了解這個令人難以取捨的決定。

## 作業

[試試在 Excel 中操作](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->