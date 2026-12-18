# 數量視覺化

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-MO/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| 數量視覺化 - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

在本課中，你會使用 Python 比較明尼蘇達州鳥類物種資料集中的測量值及類別數量。443 個資料列中的每一列描述一個物種，而非個別鳥類或族群調查。你亦會調查可疑的測量值，而不會假設經整理的資料集必定沒有錯誤。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## 使用 Matplotlib 檢視翼展

有一個非常出色的程式庫，可用來建立各種簡單及複雜的繪圖和圖表，那就是 [Matplotlib](https://matplotlib.org/stable/index.html)。一般而言，使用這些程式庫繪製資料的流程包括：找出資料框中要處理的部分、對資料進行所需的轉換、指定 x 軸和 y 軸的值、決定要顯示哪一種圖表，然後顯示圖表。Matplotlib 提供多種視覺化方式，但在本課中，讓我們集中探討最適合呈現數量的圖表：折線圖、散佈圖和長條圖。

> ✅ 選擇最適合資料結構及你想傳達的內容的圖表。 
>
> - 分析隨時間變化的趨勢：折線圖
> - 比較各類別的值：長條圖或直條圖
> - 展示各部分與整體的關係：圓形圖
> - 展示數值分佈：直方圖或箱形圖
> - 展示兩項測量值之間的關係：散佈圖

如果你有一個資料集，並想了解其中某項目包含多少數量，首先要做的事情之一，就是檢視其數值。 

✅ 網上有不少非常實用的 Matplotlib「速查表」 [此處](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## 繪製鳥類翼展值的折線圖

開啟 `notebook.ipynb` 本課資料夾根目錄中的檔案，並新增一個儲存格。

> 注意：資料儲存在此儲存庫根目錄的 `/data` 資料夾中。

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

這些資料混合了文字和數字：


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

讓我們繪製最大翼展值。第一條線按照資料集中的資料列順序連接各點，而非按時間順序：這些連接線段只是繪圖示範，並不代表趨勢。長度和翼展均以厘米 (厘米)為單位，體重則以克 (克)為單位；下文會調查可疑的數值。

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![最大翼展](../../../../translated_images/zh-MO/max-wingspan-02.e79fd847b2640b89.webp)

你立即留意到甚麼？看來至少有一個離群值——翼展相當驚人! 翼展達 2300 厘米，即 23 米——難道明尼蘇達州有翼手龍出沒？讓我們調查一下。

你可以在 Excel 中排序測量值，找出這些異常值。在這裡，請繼續直接從圖表中調查它們；未核對來源和單位之前，不要更正數值。

在 x 軸加入標籤，顯示相關鳥類的種類：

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

![帶標籤的翼展](../../../../translated_images/zh-MO/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

即使將標籤旋轉 45 度，仍然太多而難以閱讀。讓我們嘗試另一種方法：只標示離群值，並將標籤放在圖表內。你可以使用散佈圖，騰出更多空間放置標籤：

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

這裡發生了甚麼事？你使用了 `tick_params` 來隱藏底部標籤，然後在鳥類資料集中建立迴圈。你使用 `bo`以小型藍色圓點繪製圖表，檢查有沒有鳥類的最大翼展超過 500；如果有，就在圓點旁顯示其標籤。你亦將標籤沿 y 軸稍微移位 (`y * (1 - 0.05)`) 並以鳥類名稱作為標籤。

你發現了甚麼？

![離群值](../../../../translated_images/zh-MO/labeled-wingspan-02.6110e2d2401cd523.webp)

## 篩選資料

白頭海鵰和草原獵鷹的記錄翼展異常大。 <strong>離群值</strong> 是指與大部分其他值相差甚遠的數值；這可能反映單位不一致、記錄錯誤，亦可能是真實觀察結果。單靠圖表無法判斷原因。為作比較，繪製一個暫時省略這兩個物種的圖表：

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

此圖暫時排除兩個可疑的翼展數值；但不會修改 `birds`。更正測量值之前，請先核對來源中的單位。計算數量和長度時，請保留所有鳥類資料，因為這些項目不受翼展值影響。

![翼展散佈圖](../../../../translated_images/zh-MO/scatterplot-wingspan-02.1c33790094ce36a7.webp)

現在其餘翼展更容易比較了，請返回完整資料集，探討其他問題。

折線圖和散佈圖可以呈現資料值及其分佈，但我們希望思考這個資料集中本身包含的數值。你可以建立視覺化圖表，回答以下數量相關問題：

> - 每個鳥類類別中列出了多少個物種？
> - 每種已記錄的保育狀態各有多少個物種？
> - 每個屬或目中列出了多少個物種 (生物分類群)?

## 探索長條圖

需要展示資料分組時，長條圖十分實用。讓我們探索此資料集中的鳥類類別，看看按數量計算哪一類最常見。

在筆記本檔案中建立一個基本長條圖。

✅ 類別計數請使用全部 443 個物種記錄。可疑的翼展不會令物種的類別資料失效。

選擇一個單位明確的數量。計算每個類別中的物種數量，不要堆疊長度和體重，因為兩者不能有意義地相加：

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

橫軸上擠滿了類別名稱。將長條改為水平排列，令標籤更易閱讀，同時不改變計數。

✅ 留意你使用 Pandas 管理資料，然後讓 Matplotlib 負責繪圖。

由於類別很多，請將標籤放在垂直軸，並使用水平長條：

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![類別與長度](../../../../translated_images/zh-MO/category-counts-02.0b9a0a4de42275ae.webp)

鴨類/雁類/水禽類別列出的物種最多，共 45 種。這並不表示明尼蘇達州的水禽個體數量最多；此資料集並沒有測量鳥類數量。請在圖表旁加入類別計數表，讓讀者能查閱確切數值，而不必只依賴圖片。

✅ 嘗試計算此資料集中的其他數值。你有甚麼意外發現嗎？

## 比較資料

你可以建立新的座標軸，嘗試比較不同的分組資料。試按鳥類類別比較其 MaxLength：

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![比較資料](../../../../translated_images/zh-MO/category-length-02.7304bf519375c980.webp)

將數值與你對這些鳥類的預期作比較，但在接受結果之前，請先核對表格。圖表看起來合理，並不代表底層測量值正確。

你可以疊加資料，建立更有趣的長條圖視覺化效果。讓我們在指定的鳥類類別上疊加最小長度和最大長度：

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

每個類別都有一條代表最長最大值的長條，以及另一條代表最短最小值的長條。這些極值可能來自不同物種，因此兩者之間的差距並非單一鳥類的生長範圍。舊版圖片顯示的是較早版本；請以目前程式碼中明確的彙總方式和圖例為準。

![疊加數值](../../../../translated_images/zh-MO/superimposed-02.f03058536baeb2ed.webp)

## 🚀 挑戰

這個鳥類資料集提供了豐富資訊，涵蓋特定生態系統中的不同鳥類。請在互聯網上搜尋其他以鳥類為主題的資料集。嘗試為這些鳥類製作圖表，發掘你以前不知道的事實。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## 複習與自學

本課介紹了如何使用 Matplotlib 將數量視覺化。請研究使用資料集進行視覺化的其他方法。 [Plotly](https://github.com/plotly/plotly.py) 是其中一種本課不會介紹的工具，不妨看看它能提供甚麼功能。

## 作業

[折線圖、散佈圖和長條圖](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->