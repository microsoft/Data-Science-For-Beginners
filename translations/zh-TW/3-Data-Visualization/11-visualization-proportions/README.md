# 視覺化比例

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-TW/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|視覺化比例－ _繪圖筆記由 [@nitya](https://twitter.com/nitya)_ |

在本課程中，你將視覺化 <strong>比例</strong>: 各類別計數占觀測總數的比例。Agaricus/Lepiota 蘑菇資料集包含 8,124 個假設樣本，共有 23 個欄位。列數並不代表不同物種的數量，也不是對其在自然界中豐度的估計。

這些樣本僅供學習資料分析之用，不能用來判斷真實蘑菇是否可安全食用。你將比較三種呈現整體中各部分的方式：

- 圓餅圖 🥧
- 環圈圖 🍩
- 華夫圖 🧇

> 💡 使用本課程中的 Matplotlib 和 PyWaffle 範例探索蘑菇資料集。Microsoft 的 [Charticulator 存放庫](https://github.com/microsoft/charticulator) 已封存；其歷史教學內容並非必要或持續維護的學習路徑。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## 認識你的蘑菇 🍄

蘑菇很有趣。讓我們匯入資料集來研究它們：

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

輸出表格，其中包含一些很適合分析的資料：


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| 有毒 | 凸形    | 光滑      | 棕色     | 有菌環 | 辛辣 | 離生            | 密集        | 窄    | 黑色      | 漸寬   | 等長      | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一個         | 垂生   | 黑色             | 分散  | 都市   |
| 可食用    | 凸形    | 光滑      | 黃色    | 有菌環 | 杏仁味  | 離生            | 密集        | 寬     | 黑色      | 漸寬   | 棒狀       | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一個         | 垂生   | 棕色             | 眾多   | 草地 |
| 可食用    | 鐘形      | 光滑      | 白色     | 有菌環 | 茴香味   | 離生            | 密集        | 寬     | 棕色      | 漸寬   | 棒狀       | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一個         | 垂生   | 棕色             | 眾多   | 草原 |
| 有毒 | 凸形    | 鱗狀       | 白色     | 有菌環 | 辛辣 | 離生            | 密集        | 窄    | 棕色      | 漸寬   | 等長      | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一個         | 垂生   | 黑色             | 分散  | 都市   |

這些欄位以文字描述類別。若要繪製比例圖，請計算各類別的列數；不需要為類別名稱指定任意數字。在本課程使用的 pandas 2.3 教學環境中，這些文字欄位使用 `object` dtype (資料型別):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

輸出結果如下：

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

較新版的 pandas 可能會推斷出專用的字串 dtype，因此上方清單可能有所不同。以下的選用轉換會將偵測到的文字欄位轉為 pandas 的 `category` dtype；無論使用文字欄位或類別欄位，計數步驟都適用。

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` 是依可食用/有毒類別分組後的新摘要；原始列仍保留在 `mushrooms` 中。 `count()` 會計算每個欄位中非缺失項目的數量。此處的計數相同，因為用於這些圖表的欄位沒有缺失項目。


| 類別 | 樣本數 | 占 8,124 個樣本的比例 |
| --- | ---: | ---: |
| 可食用 | 4,208 | 51.8% |
| 有毒 | 3,916 | 48.2% |

這張精簡表格彙整了下方圖表使用的計數。來源 `population` 欄包含「分散」等類別標籤； `edibleclass['population']` 則包含非缺失項目的 <strong>計數</strong>, 並非實際測得的蘑菇族群數量。

如果依照此表所列的順序建立類別標籤，就可以繪製圓餅圖：

## 圓餅圖!

一張 <strong>圓餅圖</strong> 會將圓形分成多個扇形，各扇形的大小與計數成正比。請使用彼此互斥且合計構成所述整體的類別。在圖表旁附上計數表，讓讀者不必從扇形角度估算數值。

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

瞧，這張圓餅圖依據蘑菇的兩種類別，呈現了資料中的比例。標籤順序正確非常重要，尤其是這裡；請務必確認建立標籤陣列時使用的順序。!

![圓餅圖](../../../../translated_images/zh-TW/pie1-wb.e201f2fcc3354131.webp)

## 環圈圖!

環圈圖是一種視覺效果較有趣的圓餅圖，中間有個洞。讓我們用這種方式來查看資料。

看看蘑菇生長的各種棲地：

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

此處是依棲地對資料分組。共有 7 種棲地，因此請將它們用作環圈圖的標籤：

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![環圈圖](../../../../translated_images/zh-TW/donut-wb.be3c12a22712302b.webp)

這段程式碼會在圓餅圖中央疊上一個白色圓形。修改 `0.40` 即可調整圓洞的半徑，不會改變底層的比例。若有七種類別，使用帶標籤的橫條圖通常比扇形更容易比較。

你可以透過多種方式調整環圈圖標籤。特別是標籤，可以加以強調以提升易讀性。詳情請參閱 [說明文件](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

現在你已經知道如何將資料分組，並以圓餅圖或環圈圖呈現，也可以探索其他圖表類型。試試華夫圖，這是另一種呈現數量的方式。

## 華夫圖!

「華夫」圖以方格呈現比例。使用 [PyWaffle](https://pywaffle.readthedocs.io/) 搭配 [課程共用環境](../../INSTALLATION.md)；請在開啟筆記本之前先準備好環境，不要在分析儲存格中安裝套件。

選取資料中的一個區段進行分組：

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

建立標籤並將資料分組，即可製作華夫圖：

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

1,000 個方格各代表約 0.1% 的觀測值。先將精確配額向下取整，再把剩餘方格分配給小數部分最大的類別，便能確保總數恰好為 1,000；各類別與其精確比例的差異都小於一個方格。標籤和顏色使用相同的類別索引，因此不會在不知情的情況下彼此錯置。這些假設樣本僅供分析，絕不能作為判斷蘑菇是否可食用的依據。

![華夫圖](../../../../translated_images/zh-TW/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle 也支援使用其內建 Font Awesome 資源中的圖示；可用圖示取決於安裝的版本。如果你嘗試使用圖示，請保持圖示大小一致，並以文字提供計數或百分比，而不要只依賴顏色。

你已練習三種呈現整體中各部分的方式。選擇圖表前，請確認類別之間沒有重疊，且計數總和等於所述總數。保留精確計數；若精確比較比呈現部分與整體的關係更重要，請使用長條圖。

## 🚀 挑戰

使用 Matplotlib 在圓餅圖和長條圖中比較相同的類別計數。保持類別標籤和顏色一致，並說明哪種圖表更容易比較細微差異。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## 複習與自學

有時候不容易判斷何時該使用圓餅圖、環圈圖或華夫圖。以下提供一些相關文章供你閱讀：

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

請自行研究，深入了解這個令人困惑的選擇。

## 作業

[在 Excel 中試試看](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->