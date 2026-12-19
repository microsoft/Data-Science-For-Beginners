# 分佈視覺化

|![ Sketchnote by [(@sketchthe文件)](https://sketchthedocs.dev) ](../../../../translated_images/zh-HK/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| 分佈視覺化 - _繪圖筆記由 [@nitya](https://twitter.com/nitya)_ |

在上一課中，你調查了可疑的翼展數值，並按長度比較不同鳥類類別。今次你會探索所列物種的各項測量值如何分佈。可疑數值值得調查；離群值不一定是錯誤。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## 探索鳥類資料集

另一種深入了解資料的方法，是查看其分佈，即資料沿某個軸排列的方式。例如，你可能想了解這個資料集所列明尼蘇達州鳥類的最大翼展或最大體重的整體分佈。 

讓我們看看這個資料集中的分佈有甚麼特點。在本課資料夾根目錄的 _notebook.ipynb_ 檔案中，匯入 Pandas、Matplotlib 和你的資料：

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


一般來說，你可以像上一課那樣，使用散佈圖快速查看資料的分佈方式：

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![按生物目劃分的最大長度](../../../../translated_images/zh-HK/scatter-wb.9d98b0ed7f0388af.webp)

每個點代表一個物種的最大長度（厘米），並按生物目分組。若要查看某個測量值範圍內有多少個物種，請使用直方圖。

## 使用直方圖

直方圖 <strong>直方圖</strong> 會將數值劃分為稱為 <strong>組距</strong>, 的區間，然後計算每個區間內的觀測值數量。與按名稱分類的長條圖不同，直方圖的水平軸採用數值刻度。在這裏， `kind='hist'` 會繪製最大體重的直方圖；每一列計算一個物種，而非一隻個別鳥類。

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![整個資料集的分佈](../../../../translated_images/zh-HK/dist1-wb.0d0cac82e2974fbb.webp)

大部分列出的物種，其最大體重都低於 2,000 g。試試將組距數量設為 30，而非 10，以查看更細緻的分佈。組距選擇會改變圖表的顯示方式，但不會改變底層觀測值：

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![使用較大組距參數時整個資料集的分佈](../../../../translated_images/zh-HK/dist2-wb.2c0a7a3499b2fbf5.webp)

整體分佈呈 <strong>右偏</strong>: 的形狀：大部分觀測值集中在低端，並有一條延伸至較大體重的長尾。若要研究較小型的物種，請選取一個子集；但要清楚說明篩選條件，因為新圖表已不再代表所有物種。

選取最大體重大於 1 g 且小於 60 g 的物種，並使用 40 個組距：

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![已篩選的直方圖](../../../../translated_images/zh-HK/dist3-wb.64b88db7f9780200.webp)

✅ 若要回復整體分佈，請繪製 `birds['MaxBodyMass']` ，而非 `filteredBirds['MaxBodyMass']`。選取欄位和篩選資料列是不同的操作。

你也可以試試為直方圖加入一些色彩和標籤，讓圖表更美觀：

二維直方圖 <strong>二維直方圖</strong> 會將兩個數值軸劃分為矩形組距。每個矩形的顏色表示落在該組範圍組合內的觀測值數量。比較以克為單位的最大體重與以厘米為單位的最大長度：

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

色彩列顯示的是物種數量，而非相關強度。先查看觀測值集中在哪裏，再檢查表面上看似存在的關係，在不同組距設定下是否依然成立。

![二維圖](../../../../translated_images/zh-HK/2D-wb.ae22fdd33936507a.webp)

直方圖預設適用於數值資料。如果你要查看文字資料的分佈，該怎麼辦？ 

## 使用文字資料探索資料集中的分佈 

這個資料集亦包含鳥類類別、屬、種和科，以及保育狀況等實用資料。讓我們深入探討保育資料。按保育狀況劃分，鳥類的分佈是怎樣的？

> ✅ 資料集中使用了幾個縮寫來描述保育狀況。這些縮寫來自 [IUCN 紅色名錄類別](https://www.iucnredlist.org/)；該組織負責記錄物種的狀況。
> 
> - CR：極危
> - EN：瀕危
> - EX：絕種
> - LC：無危
> - NT：近危
> - VU：易危

按保育狀況分組，查看最小翼展的數值。所有組別都使用相同的組距邊界，讓計數可以互相比較。在這裏，我們將數量 <strong>堆疊</strong> 起來：柱子的總高度代表該組距內所有物種的總數。相反， <strong>重疊</strong>, 則會將透明柱子互相疊在一起，但不會把高度相加。縱軸表示數量，而非翼展或體重。

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![翼展與保育狀況彙整圖](../../../../translated_images/zh-HK/histogram-conservation-wb.3c40450eb072c14d.webp)

篩選後的樣本中有 179 個 LC、10 個 NT、3 個 VU 和 1 個 EN 物種；EX 和 CR 則沒有觀測值。因此，原始數量主要反映 LC 組別，並不能證明翼展能預測保育狀況。提出結論前，請比較比例或嘗試其他篩選條件。上方的歷史示例早於共用組距及堆疊版本；你目前的圖表應顯示程式碼中指定的標籤和數量。

## 密度圖

核密度估計 **核密度估計 (KDE)** 會繪製數值分佈的平滑估計。其縱軸表示機率密度，而非數量：標準化曲線下的面積為 1。這與鳥類的種群密度無關；後者需要計算每單位面積內的個別鳥類數量。

若要使用密度圖，請先熟習一個新的繪圖程式庫： [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

載入 Seaborn 後，試試繪製基本的密度圖：

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![密度圖](../../../../translated_images/zh-HK/density1.8801043bd4af2567.webp)

這條曲線概括了與直方圖相同的最小翼展數值，但其高度不能直接與長條的數量相比。正如 [Seaborn 文件](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) 所述，平滑處理可能會掩蓋資料結構，或延伸至有效範圍以外。遇到異常觀測值時應調查資料，而不是自動將它們移除。

現在估算最大體重的分佈。這是根據原始觀測值估算密度，而不是將現有直方圖的柱高平滑處理：

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![較平滑的體重曲線](../../../../translated_images/zh-HK/density2.8e7647257060ff54.webp)

「 <strong>帶寬</strong> 」會控制平滑程度。較小的 `bw_adjust` 帶寬會顯示更多局部變化；較大的值則會作更多平滑處理。兩種設定都不會自動變得更準確：

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![較不平滑的體重曲線](../../../../translated_images/zh-HK/density3.84ae27da82f31e6b.webp)

✅ 閱讀這類圖表可用的參數，並試驗不同設定!

比較不同生物目之間的體重分佈。使用 `common_norm=False`時，每個組別的曲線下面積都是 1，因此你比較的是形狀，而非組別大小。請在圖表旁加入計數表，顯示每條曲線有多少資料作支持：

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![按生物目劃分的體重](../../../../translated_images/zh-HK/density4.e9d6c033f15c500f.webp)

你亦可以比較兩個變數。核密度估計 (KDE) 需要足夠數量且有所變化的觀測值。保留所有物種作為點，但只為至少有五個觀測值且協方差矩陣非奇異的組別估算密度 (在兩個方向上都有變化)。這項教學用的篩選條件並不能保證統計結果可靠。

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![多個密度圖疊加顯示](../../../../translated_images/zh-HK/multi.56548caa9eae8d0f.webp)

三個易危物種的觀測值和單一瀕危物種的觀測值仍以點顯示，而不是繪製不可靠的密度等高線。作出解讀前，請先研究更大的樣本是否能支持這種表面上的分組。

## 🚀 挑戰

找出其他領域使用直方圖的例子。圖表繪製的是甚麼測量值？每個組距計算甚麼？組距寬度會如何影響呈現的結果？圖表越複雜，不代表一定越實用。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## 溫習與自學

在本課中，你使用了 Matplotlib，並開始使用 Seaborn 繪製更進階的圖表。請搜尋有關 Seaborn 中 `kdeplot` 「一個或多個維度的連續機率密度曲線」的資料。閱讀 [文件](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) 以了解其運作方式。

## 作業

[應用你的技能](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->