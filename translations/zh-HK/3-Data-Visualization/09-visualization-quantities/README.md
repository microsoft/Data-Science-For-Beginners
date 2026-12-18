# 數量視覺化

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-HK/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| 數量視覺化 - _素描筆記由 [@nitya](https://twitter.com/nitya)_ |

在本課堂中，你會使用 Python 比較測量數值，並統計明尼蘇達州鳥類物種資料集中的類別數量。443 個資料列各自描述一個物種，而非個別鳥類或族群調查。你亦會調查可疑的測量值，而不是假設整理好的資料集必定沒有錯誤。

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## 使用 Matplotlib 觀察翼展

其中一個非常適合建立各種簡單及複雜圖表的程式庫是 [Matplotlib](https://matplotlib.org/stable/index.html)。一般而言，使用這些程式庫繪製資料的流程包括：找出資料框中要處理的部分、對資料進行所需轉換、指定 x 軸和 y 軸的值、決定要顯示哪種圖表，然後顯示圖表。Matplotlib 提供多種視覺化方式，但在本課堂中，我們會集中探討最適合呈現數量的圖表：折線圖、散佈圖和長條圖。

> ✅ 選擇最適合資料結構和你想傳達訊息的圖表。 
>
> - 分析隨時間變化的趨勢：折線圖
> - 比較不同類別的值：長條圖或直條圖
> - 顯示各部分與整體的關係：圓形圖
> - 顯示數值分佈：直方圖或箱形圖
> - 顯示兩項測量值之間的關係：散佈圖

如果你有一個資料集，並想找出其中某項事物的數量，首先要做的事情之一就是檢視其數值。 

✅ 網上有不少非常實用的 Matplotlib「速查表」 [這裏](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## 繪製鳥類翼展值的折線圖

開啟 `notebook.ipynb` 本課堂資料夾根目錄中的檔案，並新增一個儲存格。

> 注意：資料儲存在此 repo 根目錄的 `/data` 資料夾中。

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

這些資料包含文字和數字：


|      | 名稱                         | 學名         | 類別              | 目        | 科   | 屬       | 保育狀況 | 最短長度 | 最長長度 | 最小體重 | 最大體重 | 最小翼展 | 最大翼展 |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | 黑腹樹鴨 | Dendrocygna autumnalis | 鴨/雁/水禽 | 雁形目 | 鴨科 | 樹鴨屬 | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | 黃褐樹鴨       | Dendrocygna bicolor    | 鴨/雁/水禽 | 雁形目 | 鴨科 | 樹鴨屬 | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | 雪雁                   | Anser caerulescens     | 鴨/雁/水禽 | 雁形目 | 鴨科 | 灰雁屬       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | 羅氏雁                 | Anser rossii           | 鴨/雁/水禽 | 雁形目 | 鴨科 | 灰雁屬       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | 大白額雁  | Anser albifrons        | 鴨/雁/水禽 | 雁形目 | 鴨科 | 灰雁屬       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

我們來繪製最大翼展值。第一條線會按照資料集中的資料列順序連接各點，而非按時間順序：這些連線只是示範如何繪圖，並非趨勢的證據。長度和翼展以厘米 (cm)為單位，體重則以克 (g)為單位；下文會調查可疑數值。

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![最大翼展](../../../../translated_images/zh-HK/max-wingspan-02.e79fd847b2640b89.webp)

你立即注意到甚麼？似乎至少有一個離群值——翼展實在太長了! 翼展 2300 厘米等於 23 米——明尼蘇達州有翼手龍出沒嗎？我們來調查一下。

你可以在 Excel 中排序測量值，找出這些異常值。在這裏，請繼續直接在圖表中調查它們；未有核對來源和單位前，不要更正數值。

在 x 軸加上標籤，顯示相關鳥類的種類：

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

![帶標籤的翼展](../../../../translated_images/zh-HK/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

即使將標籤旋轉 45 度，數量仍然太多，難以閱讀。我們試試另一個方法：只標示離群值，並將標籤放在圖表內。你可以使用散佈圖，騰出更多空間放置標籤：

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

這裏發生甚麼事？你使用了 `tick_params` 來隱藏底部標籤，然後在鳥類資料集上建立迴圈。你使用 `bo`繪製帶有小型藍色圓點的圖表，並檢查每隻鳥的最大翼展是否超過 500；若是，就在圓點旁顯示其標籤。你亦將標籤沿 y 軸稍微移開 (`y * (1 - 0.05)`) 並以鳥類名稱作為標籤。

你發現了甚麼？

![離群值](../../../../translated_images/zh-HK/labeled-wingspan-02.6110e2d2401cd523.webp)

## 篩選資料

白頭海鵰和草原隼的翼展記錄異常地大。 <strong>離群值</strong> 是指遠離大部分其他數值的值；它可能反映單位不一致、記錄錯誤，亦可能是真實觀察結果。單靠圖表無法判斷原因。作比較時，繪製一張暫時剔除這兩個物種的圖表：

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

此圖表暫時剔除了兩個可疑的翼展值；這不會更改 `birds`。更正測量值前，請先根據來源核實單位。統計數量和長度時，請保留所有鳥類，因為這些項目不受翼展影響。

![翼展散佈圖](../../../../translated_images/zh-HK/scatterplot-wingspan-02.1c33790094ce36a7.webp)

現在剩下的翼展較容易比較，你可以返回完整資料集，探討其他問題。

折線圖和散佈圖可以顯示資料值及其分佈，但我們想探討這個資料集中的數量。你可以建立視覺化圖表，回答以下數量問題：

> - 每個鳥類類別有多少個已列出的物種？
> - 每種已記錄的保育狀況涵蓋多少個已列出的物種？
> - 每個屬或目有多少個已列出的物種 (生物分類群組)?

## 探索長條圖

長條圖適合用來呈現資料分組。讓我們探索這個資料集中的鳥類類別，看看按數量計哪個類別最常見。

在筆記本檔案中建立一個基本長條圖。

✅ 統計類別數量時，請使用全部 443 個物種記錄。翼展值可疑，並不代表該物種的類別資料無效。

選擇一項單位明確的數量。統計每個類別中的物種數量，而不要把長度和體重相加或堆疊，因為它們並不能合理地相加：

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

許多類別名稱擠滿水平軸。將長條改為橫向排列，令標籤更易閱讀，同時不改變數量。

✅ 留意你使用 Pandas 管理資料，再交由 Matplotlib 繪製圖表。

由於類別很多，請將標籤放在垂直軸，並使用橫向長條：

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![類別和長度](../../../../translated_images/zh-HK/category-counts-02.0b9a0a4de42275ae.webp)

鴨/雁/水禽類別列出的物種最多，共有 45 個。這不代表明尼蘇達州的水禽個體數量最多；此資料集並沒有測量鳥類數量。請在圖表旁加入類別數量表，讓讀者無須依賴圖像，也能查閱準確數值。

✅ 試試統計這個資料集中的其他項目。結果有沒有令你意外？

## 比較資料

你可以建立新的座標軸，嘗試不同的分組資料比較。試按鳥類類別比較 MaxLength：

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![比較資料](../../../../translated_images/zh-HK/category-length-02.7304bf519375c980.webp)

將數值與你對這些鳥類的預期作比較，但在接受結果前，請先查看資料表。圖表看起來合理，並不能證明底層測量值正確。

你可以將資料疊加，建立更有趣的長條圖視覺化效果。試試在指定鳥類類別中疊加最小長度和最大長度：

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

每個類別都有一條代表最長最大值的長條，以及另一條代表最短最小值的長條。這些極值可能來自不同物種，因此兩者之間的差距並非單一鳥類的生長範圍。歷史圖片顯示較早版本；請以目前程式碼中的明確彙總方式和圖例為準。

![疊加的數值](../../../../translated_images/zh-HK/superimposed-02.f03058536baeb2ed.webp)

## 🚀 挑戰

這個鳥類資料集提供了豐富資訊，介紹特定生態系統中不同種類的鳥類。上網搜尋其他以鳥類為主題的資料集。試着為這些鳥類建立圖表，找出你原本不知道的事實。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## 複習及自學

第一課介紹了如何使用 Matplotlib 將數量視覺化。請研究其他使用資料集進行視覺化的方法。 [Plotly](https://github.com/plotly/plotly.py) 是我們不會在這些課堂中介紹的其中一個程式庫，不妨看看它能提供甚麼功能。

## 作業

[折線圖、散佈圖和長條圖](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->