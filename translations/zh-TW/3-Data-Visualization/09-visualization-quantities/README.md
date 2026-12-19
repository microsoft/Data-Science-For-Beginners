# 數量視覺化

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-TW/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| 數量視覺化 - _Sketchnote 繪製者 [@nitya](https://twitter.com/nitya)_ |

在本課程中，你將使用 Python 比較測量值，並計算明尼蘇達州鳥類物種資料集中的類別數量。443 列資料中的每一列都描述一個物種，而非單一鳥類或族群調查。你也會檢視可疑的測量值，而不是假設整理好的資料集毫無錯誤。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## 使用 Matplotlib 觀察翼展

若要建立各種類型的簡單或複雜圖表， [Matplotlib](https://matplotlib.org/stable/index.html)是個很棒的程式庫。一般來說，使用這些程式庫繪製資料的流程包括：找出資料框中要分析的部分、執行所需的資料轉換、指定 x 軸和 y 軸的值、決定要使用哪種圖表，然後顯示圖表。Matplotlib 提供多種視覺化方式；不過在本課程中，讓我們聚焦在最適合呈現數量的圖表：折線圖、散佈圖和長條圖。

> ✅ 選擇最符合資料結構和想傳達內容的圖表。 
>
> - 分析隨時間變化的趨勢：折線圖
> - 比較各類別的數值：長條圖或直條圖
> - 呈現各部分與整體的關係：圓餅圖
> - 呈現數值分布：直方圖或箱形圖
> - 呈現兩項測量值之間的關係：散佈圖

如果你有一個資料集，想知道其中某個項目的數量，首先要做的事情之一就是檢查它的值。 

✅ 網路上有許多很棒的 Matplotlib「速查表」，例如 [這裡](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## 繪製鳥類翼展值的折線圖

開啟 `notebook.ipynb` 這個課程資料夾根目錄中的檔案，並新增一個儲存格。

> 注意：資料儲存在這個儲存庫根目錄的 `/data` 資料夾中。

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

這份資料包含文字和數字：


|      | 名稱                         | 學名         | 類別              | 目        | 科   | 屬       | 保育狀態 | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | 黑腹樹鴨 | Dendrocygna autumnalis | 鴨/雁/水禽 | 雁形目 | 鴨科 | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | 黃褐樹鴨       | Dendrocygna bicolor    | 鴨/雁/水禽 | 雁形目 | 鴨科 | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | 雪雁                   | Anser caerulescens     | 鴨/雁/水禽 | 雁形目 | 鴨科 | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | 羅斯雁                 | Anser rossii           | 鴨/雁/水禽 | 雁形目 | 鴨科 | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | 白額雁  | Anser albifrons        | 鴨/雁/水禽 | 雁形目 | 鴨科 | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

讓我們繪製最大翼展值。這條折線依資料集中的列順序連接資料，而非依時間順序；連接線段只是圖表繪製示範，並不代表趨勢。長度和翼展以公分表示 (公分)，體重以公克表示 (公克)，並在下文檢視可疑的數值。

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![最大翼展](../../../../translated_images/zh-TW/max-wingspan-02.e79fd847b2640b89.webp)

你立刻注意到什麼？似乎至少有一個離群值——翼展也太大了吧! 翼展 2300 公分等於 23 公尺——明尼蘇達州有翼手龍出沒嗎？讓我們來調查。

你可以在 Excel 中排序測量值，找出這些異常值。在這裡，請繼續直接從圖表中調查它們；確認來源和單位之前，先不要更正。

在 x 軸加上標籤，指出這些是哪些鳥類：

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![加上標籤的翼展](../../../../translated_images/zh-TW/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

即使將標籤旋轉 45 度，數量還是太多，難以閱讀。讓我們試試不同的方法：只標示離群值，並將標籤放在圖表內。你可以使用散佈圖，騰出更多空間來放置標籤：

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

這裡發生了什麼事？你使用了 `tick_params` 來隱藏底部標籤，接著對鳥類資料集進行迴圈。你使用 `bo`將圖表繪製成小型藍色圓點，並檢查是否有鳥類的最大翼展超過 500；如果有，就在圓點旁顯示其標籤。你也稍微將標籤沿 y 軸偏移 (`y * (1 - 0.05)`) 並使用鳥類名稱作為標籤。

你發現了什麼？

![離群值](../../../../translated_images/zh-TW/labeled-wingspan-02.6110e2d2401cd523.webp)

## 篩選資料

白頭海鵰和草原隼的翼展紀錄異常大。 <strong>離群值</strong> 是與其他大多數值相距甚遠的數值；這可能是單位不一致、記錄錯誤，或真實觀測結果所致。光看圖表無法判斷是哪一種情況。為了比較，繪製一張暫時排除這兩個物種的圖：

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

這張圖暫時排除了兩筆可疑的翼展資料；並未變更 `birds`。更正測量值之前，請先對照來源確認單位。計算數量和長度時仍應保留所有鳥類，因為這些項目不受翼展影響。

![翼展散佈圖](../../../../translated_images/zh-TW/scatterplot-wingspan-02.1c33790094ce36a7.webp)

現在剩餘的翼展比較起來更容易了，讓我們回到完整資料集，探討其他問題。

折線圖和散佈圖可以呈現資料值及其分布，不過我們也想思考這份資料集本身包含的數量資訊。你可以建立視覺化圖表，回答以下數量相關問題：

> - 列出的物種中，各鳥類類別分別有多少種？
> - 列出的物種中，各保育狀態分別有多少種？
> - 列出的物種中，各屬或各目分別有多少種 (生物分類群)?

## 探索長條圖

若要呈現資料分組，長條圖相當實用。讓我們探索這份資料集中的鳥類類別，看看哪一類的物種數量最多。

在筆記本檔案中建立基本的長條圖。

✅ 計算類別數量時，請使用全部 443 筆物種紀錄。可疑的翼展不會使物種的類別資料失效。

選擇單位明確的數量。請計算各類別中的物種數量，而不是堆疊長度和體重，因為這兩者無法有意義地相加：

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

許多類別名稱擠滿了水平軸。將長條改為橫向排列，讓標籤更容易閱讀，同時不改變計數結果。

✅ 請注意，你使用 Pandas 管理資料，再讓 Matplotlib 負責繪圖。

由於類別很多，請將標籤放在垂直軸上，並使用水平長條：

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![類別與長度](../../../../translated_images/zh-TW/category-counts-02.0b9a0a4de42275ae.webp)

鴨、/雁、/水禽類別列出的物種數量最多，共 45 種。這不代表明尼蘇達州的個別鳥類數量最多；此資料集並未測量族群數量。請在圖表旁附上類別計數表，讓讀者不必只依賴圖像，也能查到確切數值。

✅ 試試看這份資料集中的其他計數。有什麼結果讓你感到意外嗎？

## 比較資料

你可以建立新的座標軸，嘗試不同的群組資料比較。試著依鳥類類別比較 MaxLength：

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![比較資料](../../../../translated_images/zh-TW/category-length-02.7304bf519375c980.webp)

比較這些值是否符合你對這些鳥類的預期，但在接受結果之前，請先檢查表格。圖表看起來合理，並不能證明底層測量值正確。

你可以透過疊加資料，建立更有趣的長條圖視覺化。讓我們疊加某個鳥類類別的最小長度和最大長度：

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

每個類別都有一個長條表示最大長度中的最大值，另一個長條表示最小長度中的最小值。這些極值可能來自不同物種，因此兩者的差距並非單一鳥類的生長範圍。歷史圖片顯示的是早期版本；請以目前程式碼中的明確彙總方式和圖例為準。

![疊加的數值](../../../../translated_images/zh-TW/superimposed-02.f03058536baeb2ed.webp)

## 🚀 挑戰

這份鳥類資料集提供了豐富資訊，涵蓋特定生態系中的不同鳥類。上網搜尋其他以鳥類為主題的資料集。練習為這些鳥類建立圖表，看看能否發現你原本不知道的事實。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## 複習與自學

在第一堂課中，你已了解如何使用 Matplotlib 將數量視覺化。請進一步研究其他使用資料集進行視覺化的方法。 [Plotly](https://github.com/plotly/plotly.py) 是本系列課程不會介紹的工具，不妨看看它能提供哪些功能。

## 作業

[折線圖、散佈圖與長條圖](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->