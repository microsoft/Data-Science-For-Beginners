# 分佈視覺化

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-MO/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| 分佈視覺化 - _Sketchnote 繪製者： [@nitya](https://twitter.com/nitya)_ |

上一課中，你調查了可疑的翼展數值，並按長度比較了不同鳥類類別。在這裏，你將探索所列物種的測量值如何分佈。可疑數值值得調查；離群值並不一定是錯誤。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## 探索鳥類資料集

另一種深入分析資料的方法，是查看資料的分佈，亦即資料沿某個軸如何排列。例如，你可能想了解這個資料集內明尼蘇達州鳥類的最大翼展或最大體重的大致分佈。 

讓我們來了解這個資料集中的一些資料分佈情況。在本課資料夾根目錄的 _notebook.ipynb_ 檔案中，匯入 Pandas、Matplotlib 和你的資料：

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | 名稱                         | 學名         | 類別              | 目        | 科   | 屬       | 保育狀況 | 最短身長 | 最長身長 | 最低體重 | 最高體重 | 最小翼展 | 最大翼展 |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | 黑腹樹鴨 | Dendrocygna autumnalis | 鴨/雁/水禽 | 雁形目 | 鴨科 | 樹鴨屬 | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | 黃褐樹鴨       | Dendrocygna bicolor    | 鴨/雁/水禽 | 雁形目 | 鴨科 | 樹鴨屬 | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | 雪雁                   | Anser caerulescens     | 鴨/雁/水禽 | 雁形目 | 鴨科 | 雁屬       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | 羅斯雁                 | Anser rossii           | 鴨/雁/水禽 | 雁形目 | 鴨科 | 雁屬       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | 大白額雁  | Anser albifrons        | 鴨/雁/水禽 | 雁形目 | 鴨科 | 雁屬       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


一般而言，你可以像上一課那樣，利用散佈圖快速查看資料的分佈方式：

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![各目最大身長](../../../../translated_images/zh-MO/scatter-wb.9d98b0ed7f0388af.webp)

每個點代表一個物種的最大身長，單位為厘米，並按生物分類的目分組。若要查看某個測量值範圍內有多少個物種，可使用直方圖。

## 使用直方圖

一個 <strong>直方圖</strong> 會將數值劃分為稱為 <strong>分箱</strong>, 的區間，然後計算每個區間內的觀測值數量。與以具名類別繪製的長條圖不同，直方圖的水平軸採用數值刻度。在這裏， `kind='hist'` 會繪製最大體重的直方圖；每列計算的是一個物種，而非一隻個別鳥類。

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![整個資料集的分佈](../../../../translated_images/zh-MO/dist1-wb.0d0cac82e2974fbb.webp)

大多數列出的物種，其最大體重低於 2,000 克。試試使用 30 個分箱，而非 10 個，以查看更多細節。分箱選擇會改變圖表呈現方式，但不會改變底層觀測值：

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![使用較大分箱參數的整個資料集分佈](../../../../translated_images/zh-MO/dist2-wb.2c0a7a3499b2fbf5.webp)

整體分佈呈 <strong>右偏</strong>: 的形態：大部分觀測值集中在較低的一端，並有一條長尾延伸至較大的體重。若要研究體型較小的物種，可選取一個子集——但要清楚說明篩選條件，因為新圖表已不再代表所有物種。

選取最大體重大於 1 克且小於 60 克的物種，並使用 40 個分箱：

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![篩選後的直方圖](../../../../translated_images/zh-MO/dist3-wb.64b88db7f9780200.webp)

✅ 若要返回完整分佈，請繪製 `birds['MaxBodyMass']` 而非 `filteredBirds['MaxBodyMass']`。選取欄與篩選列是不同的操作。

你亦可以試試為直方圖加入一些漂亮的色彩和標籤：

一個 <strong>二維直方圖</strong> 會將兩個數值軸劃分為矩形分箱。每個矩形的顏色顯示落在該組範圍內的觀測值數量。比較以克為單位的最大體重與以厘米為單位的最大身長：

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

色條顯示物種數量，而非相關性的強度。查看觀測值集中在哪些位置，然後確認在不同分箱選擇下，表面上看似存在的關係是否仍然成立。

![二維圖](../../../../translated_images/zh-MO/2D-wb.ae22fdd33936507a.webp)

直方圖預設適合數值資料。如果你需要根據文字資料查看分佈，該怎麼辦？ 

## 使用文字資料探索資料集的分佈 

這個資料集亦包含有關鳥類類別、屬、物種和科，以及保育狀況的豐富資料。讓我們深入了解這些保育資訊。按保育狀況劃分，鳥類的分佈是怎樣的？

> ✅ 資料集使用了幾個縮寫來描述保育狀況。這些縮寫源自 [IUCN 紅色名錄類別](https://www.iucnredlist.org/)，這是一個為物種狀況編目錄的組織。
> 
> - CR：極危
> - EN：瀕危
> - EX：絕種
> - LC：無危
> - NT：近危
> - VU：易危

按保育狀況分組，整理數值型的最小翼展。所有組別都使用相同的分箱邊界，確保計數可以互相比較。在這裏，我們將計數 <strong>堆疊</strong> 起來：每個分箱的總高度代表該分箱內的所有物種數量。相較之下， <strong>重疊</strong>, 會將透明長條互相疊放，但不會把它們的高度相加。縱軸表示數量，而非翼展或體重。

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

![翼展與保育狀況對照](../../../../translated_images/zh-MO/histogram-conservation-wb.3c40450eb072c14d.webp)

篩選後的樣本中有 179 個 LC、10 個 NT、3 個 VU 及 1 個 EN 物種；EX 和 CR 沒有觀測值。因此，原始計數主要反映 LC 組別，並不能證明翼展能預測保育狀況。作出結論前，請比較比例或嘗試其他篩選條件。上方的歷史示意圖早於共用分箱、堆疊版本；你現在繪製的圖表應有程式碼中指定的標籤和計數。

## 密度圖

一個 **核密度估計 (KDE)** 會繪製數值分佈的平滑估計圖。其縱軸表示機率密度，而非數量：標準化曲線下的面積為 1。這與鳥類的種群密度無關；後者需要知道每單位面積內的個別鳥隻數量。

若要製作密度圖，請先熟悉一個新的繪圖程式庫， [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

載入 Seaborn 後，試試繪製基本的密度圖：

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![密度圖](../../../../translated_images/zh-MO/density1.8801043bd4af2567.webp)

這條曲線概括了與直方圖相同的最小翼展數值，但其高度不能直接與長條的計數比較。正如 [Seaborn 文件](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) 所述，平滑處理可能會掩蓋資料結構，或延伸至有效範圍之外。異常觀測值值得調查，但並不代表一定要將其刪除。

現在估算最大體重的分佈。這是根據原始觀測值估算密度，而非對現有直方圖的高度進行平滑處理：

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![較平滑的體重曲線](../../../../translated_images/zh-MO/density2.8e7647257060ff54.webp)

「 <strong>頻寬</strong> 」控制平滑程度。較小的 `bw_adjust` 頻寬會顯示更多局部變化；較大的數值則會進一步平滑。兩種設定都不一定較準確：

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![較不平滑的體重曲線](../../../../translated_images/zh-MO/density3.84ae27da82f31e6b.webp)

✅ 閱讀這類圖表可用的參數介紹，並試驗一下!

按生物分類的目比較體重分佈。使用 `common_norm=False`後，每個組別的曲線下面積均為 1，因此你比較的是形狀，而非組別大小。請在圖表旁保留計數表，顯示每條曲線背後有多少資料：

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![各目體重](../../../../translated_images/zh-MO/density4.e9d6c033f15c500f.webp)

你亦可以比較兩個變數。核密度估計 (KDE) 需要足夠數量且有變化的觀測值。保留所有物種作為點，但只為至少有五個觀測值且協方差矩陣非奇異的組別估算密度 (兩個方向上的變化)。這項教學用的防護條件，並不能保證統計結果可靠。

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

![多個密度圖疊加](../../../../translated_images/zh-MO/multi.56548caa9eae8d0f.webp)

三個易危物種觀測值和唯一一個瀕危物種觀測值仍會以點顯示，而非繪製不可靠的密度等高線。作出解讀之前，請先研究更大的樣本是否足以支持表面上看似存在的分組。

## 🚀 挑戰

找出其他領域使用直方圖的例子。圖中繪製的是甚麼測量值？每個分箱計算甚麼？分箱寬度會如何影響解讀？圖表更複雜，並不代表一定更有用。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## 複習與自學

在本課中，你使用了 Matplotlib，並開始使用 Seaborn 製作更精細的圖表。請查找有關 Seaborn 中 `kdeplot` 「一維或多維的連續機率密度曲線」的資料。閱讀 [文件](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) 以了解其運作方式。

## 作業

[應用你的技能](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->