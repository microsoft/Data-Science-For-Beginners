# 視覺化比例

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-MO/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|視覺化比例－ _繪圖筆記由 [@nitya](https://twitter.com/nitya)_ |

在本課堂中，你將視覺化 <strong>比例</strong>: 各類別的數量除以觀察總數。Agaricus/Lepiota 蘑菇資料集包含 8,124 個假設樣本，共有 23 個欄位。列數並非不同物種的數量，也不是對其在自然界中豐度的估算。

這些樣本用於學習資料分析，並非用來判斷真實蘑菇是否可以安全食用。你將比較三種呈現整體中各部分的方法：

- 圓餅圖 🥧
- 環形圖 🍩
- 華夫格圖 🧇

> 💡 使用本課堂中的 Matplotlib 和 PyWaffle 範例探索蘑菇資料集。Microsoft 的 [Charticulator 儲存庫](https://github.com/microsoft/charticulator) 已封存；其過往教學並非必修或持續維護的學習途徑。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## 認識你的蘑菇 🍄

蘑菇很有趣。讓我們匯入一個資料集來研究：

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

輸出表格中列出了一些很適合用來分析的資料：


| 類別     | 菌蓋形狀 | 菌蓋表面 | 菌蓋顏色 | 損傷 | 氣味    | 菌褶附着方式 | 菌褶間距 | 菌褶寬度 | 菌褶顏色 | 菌柄形狀 | 菌柄基部 | 菌環上方的菌柄表面 | 菌環下方的菌柄表面 | 菌環上方的菌柄顏色 | 菌環下方的菌柄顏色 | 菌幕類型 | 菌幕顏色 | 菌環數量 | 菌環類型 | 孢子印顏色 | 族群 | 生境 |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| 有毒 | 凸面    | 光滑      | 棕色     | 有損傷 | 刺鼻 | 離生            | 密集        | 狹窄    | 黑色      | 漸寬   | 等長      | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一個         | 懸垂   | 黑色             | 零散  | 城市   |
| 可食用    | 凸面    | 光滑      | 黃色    | 有損傷 | 杏仁味  | 離生            | 密集        | 寬闊     | 黑色      | 漸寬   | 棒狀       | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一個         | 懸垂   | 棕色             | 眾多   | 草地 |
| 可食用    | 鐘形      | 光滑      | 白色     | 有損傷 | 茴香味   | 離生            | 密集        | 寬闊     | 棕色      | 漸寬   | 棒狀       | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一個         | 懸垂   | 棕色             | 眾多   | 草原 |
| 有毒 | 凸面    | 鱗狀       | 白色     | 有損傷 | 刺鼻 | 離生            | 密集        | 狹窄    | 棕色      | 漸寬   | 等長      | 光滑                   | 光滑                   | 白色                  | 白色                  | 部分   | 白色      | 一個         | 懸垂   | 黑色             | 零散  | 城市   |

各欄以文字描述類別。要繪製比例，請計算每個類別中的資料列數；你不需要為類別名稱指定任意數字。在課程所用的 pandas 2.3 教學設定中，這些文字欄位使用 `object` dtype (（資料類型）):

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

較新版本的 pandas 可能會推斷出專用的字串 dtype，因此上述清單或會有所不同。以下可選的轉換會將偵測到的文字欄位轉換為 pandas 的 `category` dtype；無論使用文字欄位還是類別欄位，計數步驟都適用。

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` 是按可食用類別和/有毒類別分組後的新摘要；原始資料列在 `mushrooms` 中仍然可用。 `count()` 會計算每個欄位中非缺失值的數目。此處各欄的數目相同，因為用於這些圖表的欄位沒有缺失值。


| 類別 | 樣本數 | 佔 8,124 個樣本的比例 |
| --- | ---: | ---: |
| 可食用 | 4,208 | 51.8% |
| 有毒 | 3,916 | 48.2% |

這個精簡表格概括了下方使用的計數。來源 `population` 欄包含「零散」等類別標籤； `edibleclass['population']` 則包含 <strong>非缺失值的數量</strong>, 而非實際測量所得的蘑菇族群數量。

如果按照此表中的順序建立類別標籤，就可以繪製圓餅圖：

## 圓餅圖!

圓餅圖會將 <strong>圓餅圖</strong> 分成與數量成比例的扇形。請使用互不重疊且合起來構成所述整體的類別。在圖表旁保留計數表，讓讀者不必根據扇形角度估算數值。

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

瞧，這個圓餅圖展示了這兩類蘑菇在資料中的比例。正確排列標籤非常重要，尤其是此處；因此請務必核對建立標籤陣列時所用的順序!

![圓餅圖](../../../../translated_images/zh-MO/pie1-wb.e201f2fcc3354131.webp)

## 環形圖!

環形圖是一種視覺效果較有趣的圓餅圖，中間有一個孔洞。讓我們用這種方法看看資料。

看看蘑菇生長的各種生境：

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

這裏是按生境分組的資料。共有 7 種生境，因此請用它們作為環形圖的標籤：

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

![環形圖](../../../../translated_images/zh-MO/donut-wb.be3c12a22712302b.webp)

這段程式碼會在圓餅圖中央加上一個白色圓形。調整 `0.40` 即可調整孔洞半徑，而不會改變底層的比例。若有七個類別，使用帶標籤的水平長條圖通常比扇形更容易比較。

環形圖可以透過多種方式調整標籤。特別是可以突顯標籤，讓它們更易閱讀。詳情請參閱 [文件](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

現在你已知道如何將資料分組，再用圓餅圖或環形圖呈現；你還可以探索其他圖表類型。不妨試試華夫格圖，它是以另一種方式呈現數量。

## 華夫格圖!

「華夫格」圖以方格網呈現比例。使用 [PyWaffle](https://pywaffle.readthedocs.io/) （來自） [課程共用環境](../../INSTALLATION.md)；請在開啟筆記本前先準備好，而不是在分析儲存格中安裝套件。

選取資料中的一個部分來分組：

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

建立標籤並將資料分組，即可繪製華夫格圖：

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

每個 1,000 格中的方格約代表 0.1% 的觀察值。將精確配額向下取整，並把剩餘方格分配給小數餘數最大的類別，可確保總數剛好為 1,000；各類別與其精確比例相差少於一格。標籤和顏色使用相同的類別索引，因此不會在無提示的情況下錯配。這些假設樣本只供分析，絕不可用作判斷蘑菇是否可食用的指引。

![華夫格圖](../../../../translated_images/zh-MO/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle 亦支援使用其隨附的 Font Awesome 資源中的圖示；可用圖示視乎已安裝的版本而定。如果要試用圖示，請保持圖示大小一致，並以文字列出數量或百分比，不要只依賴顏色。

你已練習三種呈現整體各部分的方法。選擇圖表前，請確認各類別沒有重疊，而且其數量總和等於所述總數。保留準確數量；若精確比較比呈現部分與整體更重要，請使用長條圖。

## 🚀 挑戰

使用 Matplotlib 以圓餅圖和長條圖比較相同的類別數量。保持類別標籤和顏色一致，並說明哪種圖表更容易比較細微差異。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## 複習及自學

有時不容易判斷何時應使用圓餅圖、環形圖或華夫格圖。以下有一些相關文章可供閱讀：

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

自行搜尋更多資料，深入了解這個令人難以抉擇的問題。

## 作業

[在 Excel 中試試](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->