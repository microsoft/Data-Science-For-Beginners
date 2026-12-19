# 視覺化分布

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-TW/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| 視覺化分布 - _圖文筆記由 [@nitya](https://twitter.com/nitya)_ |

在上一課中，你檢視了可疑的翼展數值，並依長度比較不同鳥類類別。本課將探索所列物種的測量值分布情形。可疑的數值值得調查；離群值不一定是錯誤。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## 探索鳥類資料集

另一種深入了解資料的方式，是查看資料的分布，也就是資料沿著某個軸的排列方式。例如，你可能想了解這個資料集中明尼蘇達州鳥類的最大翼展或最大體重大致呈現什麼分布。 

讓我們來看看這個資料集中的一些資料分布特徵。在本課資料夾根目錄的 _notebook.ipynb_ 檔案中，匯入 Pandas、Matplotlib 和你的資料：

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | 黑腹樹鴨 | Dendrocygna autumnalis | 鴨/雁/水禽 | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | 黃褐樹鴨       | Dendrocygna bicolor    | 鴨/雁/水禽 | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | 雪雁                   | Anser caerulescens     | 鴨/雁/水禽 | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | 羅斯雁                 | Anser rossii           | 鴨/雁/水禽 | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | 大額雁  | Anser albifrons        | 鴨/雁/水禽 | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


一般來說，你可以像上一課那樣使用散佈圖，快速查看資料的分布方式：

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![各目最大體長](../../../../translated_images/zh-TW/scatter-wb.9d98b0ed7f0388af.webp)

每個點代表一個物種以公分為單位的最大體長，並依生物分類的目分組。若要查看各測量值範圍內有多少物種，請使用直方圖。

## 使用直方圖

一個 <strong>直方圖</strong> 會將數值分成稱為 <strong>區間</strong>, 的區段，然後計算每個區段中的觀測值數量。不同於以命名類別為資料的長條圖，直方圖的水平軸採用數值刻度。此處， `kind='hist'` 會繪製最大體重的直方圖；每一列計算的是一個物種，而非一隻鳥。

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![整個資料集的分布](../../../../translated_images/zh-TW/dist1-wb.0d0cac82e2974fbb.webp)

大多數列出的物種，其最大體重都低於 2,000 g。試著將區間數從 10 改為 30，查看更細的細節。區間的選擇會改變圖表呈現方式，但不會改變底層觀測值：

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![使用較大區間參數呈現整個資料集的分布](../../../../translated_images/zh-TW/dist2-wb.2c0a7a3499b2fbf5.webp)

整體分布呈現 <strong>右偏</strong>: 大多數觀測值都接近較低端，並有一條延伸至較大體重的長尾。若要研究體型較小的物種，請選取子集；但要清楚說明篩選條件，因為新圖表已不再代表所有物種。

選取最大體重大於 1 g 且小於 60 g 的物種，並使用 40 個區間：

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![篩選後的直方圖](../../../../translated_images/zh-TW/dist3-wb.64b88db7f9780200.webp)

✅ 若要回到完整分布，請繪製 `birds['MaxBodyMass']` 而不是 `filteredBirds['MaxBodyMass']`。選取欄位與篩選列是不同的操作。

你也可以試試直方圖的一些配色和標籤調整功能：

二維 <strong>直方圖</strong> 會將兩個數值軸分成矩形區間。每個矩形的顏色表示落在該組範圍內的觀測值數量。比較以公克為單位的最大體重與以公分為單位的最大體長：

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

色條顯示物種數量，而非相關性的強度。請檢視觀測值聚集的位置，接著確認在不同區間設定下，表面上看似存在的關係是否仍然成立。

![二維圖](../../../../translated_images/zh-TW/2D-wb.ae22fdd33936507a.webp)

直方圖通常很適合呈現數值資料。如果你需要依據文字資料查看分布情形，該怎麼做？ 

## 探索資料集中的文字資料分布 

這個資料集也包含鳥類類別、屬、種、科以及保育狀態等資訊。讓我們深入了解這些保育資訊。依保育狀態來看，鳥類的分布情形如何？

> ✅ 資料集中使用了幾個縮寫來描述保育狀態。這些縮寫來自 [IUCN 瀕危物種紅色名錄分類](https://www.iucnredlist.org/)，這個組織會記錄物種的狀態。
> 
> - CR：極危
> - EN：瀕危
> - EX：滅絕
> - LC：暫無危機
> - NT：近危
> - VU：易危

依保育狀態分組最小翼展的數值。所有組別都使用相同的區間邊界，讓計數結果可以比較。此處我們將計數 <strong>堆疊</strong> 起來：總高度代表該區間內的所有物種數量。相較之下， <strong>重疊</strong>, 則會將透明長條彼此疊放，而不會加總其高度。Y 軸表示數量，不是翼展或體重。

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

![翼展與保育狀態整理](../../../../translated_images/zh-TW/histogram-conservation-wb.3c40450eb072c14d.webp)

篩選後的樣本中有 179 個 LC、10 個 NT、3 個 VU 和 1 個 EN 物種；EX 和 CR 沒有觀測值。因此，原始計數主要反映 LC 組，而非翼展能預測保育狀態的證據。提出結論前，請比較比例或採用其他篩選方式。上方的歷史示意圖早於共用區間的堆疊版本；你目前的圖表應具備程式碼中指定的標籤和計數。

## 密度圖

核密度估計 **（ (KDE)** ）會繪製數值分布的平滑估計。其垂直軸表示機率密度，而非計數：標準化曲線下方的面積為 1。這與鳥類族群密度無關；若要計算鳥類族群密度，需要知道單位面積內的個體鳥類數量。

若要使用密度圖，請先熟悉新的繪圖函式庫 [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

載入 Seaborn 後，試著繪製基本的密度圖：

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![密度圖](../../../../translated_images/zh-TW/density1.8801043bd4af2567.webp)

這條曲線概括了與直方圖相同的最小翼展數值，但其高度無法直接與長條的計數相比。如 [Seaborn 文件](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) 所述，平滑處理可能會隱藏資料結構，或延伸至有效範圍之外。不尋常的觀測值值得調查，但不代表應自動將其移除。

現在估算最大體重的分布。這是根據原始觀測值估算密度；並非將現有直方圖的高度平滑化：

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![較平滑的體重曲線](../../../../translated_images/zh-TW/density2.8e7647257060ff54.webp)

「 <strong>頻寬</strong> 」會控制平滑程度。較小的 `bw_adjust` 值會呈現更多局部變化；較大的值則會讓曲線更平滑。兩種設定都不代表一定更準確：

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![較不平滑的體重曲線](../../../../translated_images/zh-TW/density3.84ae27da82f31e6b.webp)

✅ 閱讀此類圖表可用的參數說明，並進行實驗!

依生物分類的目比較體重分布。使用 `common_norm=False`時，各組曲線下方的面積都是 1，因此比較的是分布形狀，而非組別大小。請在圖表旁保留計數表，顯示每條曲線所依據的資料量：

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![各目體重](../../../../translated_images/zh-TW/density4.e9d6c033f15c500f.webp)

你也可以比較兩個變數。核密度估計 (（KDE）) 需要足夠數量且有所變化的觀測值。保留所有物種作為點，但只針對觀測值至少有五筆且共變異數矩陣非奇異的組別估算密度，並確保 (兩個方向上都有變化)。這項教學用的條件判斷，並不保證統計結果可靠。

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

![多個重疊的密度圖](../../../../translated_images/zh-TW/multi.56548caa9eae8d0f.webp)

三筆易危觀測值和一筆瀕危觀測值仍會以點呈現，而不會顯示不可靠的密度等高線。解讀表面上看似存在的分組情形前，請先調查更大的樣本是否足以支持此現象。

## 🚀 挑戰

找出其他領域使用直方圖的範例。圖中繪製的是什麼測量值？每個區間計算什麼？區間寬度會如何影響圖表呈現的訊息？圖表更複雜，不代表一定更有用。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## 複習與自學

在本課中，你使用了 Matplotlib，並開始使用 Seaborn 製作更進階的圖表。請研究 `kdeplot` Seaborn 中的「一個或多個維度的連續機率密度曲線」。閱讀 [文件](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) 以了解其運作方式。

## 作業

[運用你的技能](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->