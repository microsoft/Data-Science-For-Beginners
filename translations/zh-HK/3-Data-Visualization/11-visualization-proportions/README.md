# 比例的視覺化

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-HK/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|比例的視覺化 - _繪圖筆記由 [@nitya](https://twitter.com/nitya)_ |

在本課堂中，你會將 <strong>比例</strong>: 類別計數除以觀測總數。Agaricus/Lepiota 蘑菇資料集包含 8,124 個假設樣本，每個樣本有 23 個欄位。列數並不代表不同物種的數量，也不是對自然界中蘑菇數量的估算。

這些樣本只用於學習資料分析，並非用來判斷真實蘑菇是否可以安全食用。你會比較三種呈現整體各部分的方法：

- 圓形圖 🥧
- 圓環圖 🍩
- 華夫餅圖 🧇

> 💡 使用本課堂中的 Matplotlib 和 PyWaffle 範例來探索蘑菇資料集。Microsoft 的 [Charticulator 儲存庫](https://github.com/microsoft/charticulator) 已封存；其過往教學並非必要或仍有維護的學習途徑。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## 認識你的蘑菇 🍄

蘑菇很有趣。讓我們匯入資料集來研究一下：

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

系統會輸出一個包含不少有用分析資料的表格：


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

欄位以文字描述類別。要繪製比例，請計算各類別中的列數；無須為類別名稱任意指定數字。在課程採用的 pandas 2.3 教學設定中，這些文字欄位使用 `object` dtype (資料類型):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

輸出如下：

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

較新的 pandas 版本可能會推斷出專用的字串 dtype，因此上方的清單可能有所不同。以下的選用轉換會將偵測到的文字欄位轉換為 pandas 的 `category` dtype；無論使用文字欄位還是類別欄位，計數步驟都適用。

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` 是按 edible/poisonous 類別分組的新摘要； `mushrooms` 中的原始列仍然保留。 `count()` 會計算每個欄位中非缺失項目的數量。此處計數相同，因為用於這些圖表的欄位沒有缺失項目。


| 類別 | 樣本數 | 佔 8,124 個樣本的比例 |
| --- | ---: | ---: |
| Edible | 4,208 | 51.8% |
| Poisonous | 3,916 | 48.2% |

這個精簡表格概括了下文使用的計數。來源 `population` 欄位包含「Scattered」等類別標籤； `edibleclass['population']` 包含非缺失項目的 <strong>計數</strong>, 並非實際測量得出的蘑菇族群數量。

如果依照此表所示的次序建立類別標籤，就可以繪製圓形圖：

## 圓形圖!

圓形圖會 <strong>將圓形圖</strong> 分成與計數成比例的扇形。請使用互不重疊且合計構成指定整體的類別。圖表旁應附上計數表，讓讀者無須從扇形角度估算數值。

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

瞧，這個圓形圖展示了這兩種蘑菇類別在此資料中的比例。標籤的次序尤其重要，因此請務必核對建立標籤陣列時所用的次序!

![圓形圖](../../../../translated_images/zh-HK/pie1-wb.e201f2fcc3354131.webp)

## 圓環圖!

圓環圖是更吸引人的圓形圖，中央有一個孔。讓我們用這種方法看看資料。

看看蘑菇生長的各種棲息地：

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

這裏按棲息地將資料分組。共有 7 個棲息地，因此請將它們用作圓環圖的標籤：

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

![圓環圖](../../../../translated_images/zh-HK/donut-wb.be3c12a22712302b.webp)

此程式碼會在圓形圖中央疊加一個白色圓形。更改 `0.40` 即可調整圓孔半徑，而不會改變底層比例。若有七個類別，使用帶標籤的橫向長條圖通常比用扇形更容易比較。

你可以用多種方式調整圓環圖的標籤。特別是可以突顯標籤，提升可讀性。詳情請參閱 [文件](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

現在你已知道如何將資料分組，並以圓形圖或圓環圖呈現，可以繼續探索其他圖表類型。試試華夫餅圖，以另一種方式探索數量。

## 華夫餅圖!

「華夫餅」圖以方格呈現比例。使用 [PyWaffle](https://pywaffle.readthedocs.io/) （來自） [課程共用環境](../../INSTALLATION.md)；請在開啟筆記本前先準備好套件，不要在分析程式碼儲存格內安裝套件。

選取一部分資料進行分組：

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

先建立標籤，再將資料分組，即可製作華夫餅圖：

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

每個方格代表約 0.1% 的觀測值。先將精確配額向下取整，再把餘下方格分配給小數餘數最大的類別，便可確保總數恰好為 1,000；每個類別與其精確比例的差異少於一格。標籤和顏色會依照相同的類別索引排列，因此不會在不知不覺間錯配。這些假設樣本只供分析使用，絕不可用作判斷蘑菇是否可食用的指引。

![華夫餅圖](../../../../translated_images/zh-HK/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle 亦支援使用其隨附的 Font Awesome 資源中的圖示；可用圖示視乎已安裝的版本而定。如果要試用圖示，請保持大小一致，並以文字提供計數或百分比，不要只依賴顏色。

你已練習三種呈現整體各部分的方法。選擇圖表前，請確認類別之間沒有重疊，而且計數總和等於指定總數。請保留準確計數；如果精確比較比展示整體各部分更重要，請使用長條圖。

## 🚀 挑戰

使用 Matplotlib 比較圓形圖和長條圖呈現的相同類別計數。保持類別標籤和顏色一致，並說明哪種圖表更容易比較細微差異。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## 複習及自修

有時不容易判斷何時應使用圓形圖、圓環圖或華夫餅圖。以下有幾篇相關文章可供閱讀：

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

自行搜尋更多資料，了解這個令人難以抉擇的問題。

## 作業

[在 Excel 中試試](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->