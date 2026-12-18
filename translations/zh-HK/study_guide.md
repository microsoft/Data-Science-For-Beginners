# 學習指南：建立數據信心

歡迎! 開始之前，你毋須了解整個數據科學領域
。先從一個你關心的問題開始，逐步完成一個小例子，
再運用所學提出更好的問題。

本指南助你了解 [20 節課程](README.md#lessons).
它是課程的輔助資料，並非用來取代課程中的講解、
數據集、測驗或作業。學習時記得自行做筆記。

## 簡介

數據科學運用觀察結果來探究問題。例如，一份每日氣溫清單
可以幫助你描述一星期的天氣，卻無法解釋天氣變化的所有
原因。學會分辨數據顯示了甚麼，以及數據無法證明甚麼，與學會
編寫程式碼同樣重要。

你會由提出問題和負責任地使用數據開始，逐步學習數據準備、圖表
和溝通。後面的課程會介紹雲端服務和機器
學習，即讓程式從例子中學習模式。先完成本機
活動；開始學習毋須 Azure 帳戶。

## 學習目標

目標是解釋你的選擇，而不只是重現結果。有用的
結果包括所提問題、所用數據、採取的步驟，以及結論的限制。
。

使用以下目標檢查自己的進度。如果其中一項仍不熟悉，
請返回相關課程，先試做一個較小的例子，再繼續。

- <strong>提出有用的問題</strong>: 找出你想了解甚麼，以及現有的
  觀察結果能否幫助解答問題。
- <strong>負責任地處理數據</strong>: 檢查許可、私隱和可能的偏差，
  即數據或你對數據的詮釋出現系統性偏差。
- <strong>準備和探索觀察結果</strong>: 找出缺失值、比較不同組別，並
  選擇符合問題的計算方式。
- <strong>清晰解釋結果</strong>: 選擇合適的圖表，說明其單位，
  並避免聲稱相關性足以證明因果關係。
- <strong>確保工作可重現</strong>: 記錄足夠資料，讓其他人可以使用相同的數據和軟件
  重複你的步驟。

## 必要背景知識

先閱讀 [安裝指南](INSTALLATION.md)，然後執行其中一個
[入門例子](examples/README.md)。這些小程式讓你有機會
在開啟較長的筆記本之前，先檢查設定是否正確。

筆記本結合說明文字和可執行的程式碼儲存格。其 <em>核心</em> 是
執行程式碼並在不同儲存格之間記住數值的程序。重新啟動
核心並依次執行儲存格，有助找出意外
依賴先前實驗的步驟。

- **Python 基礎**: 練習儲存數值、使用項目清單，以及呼叫
  函數；函數是可接受輸入並傳回
  結果的具名操作。第 07 課會以這些概念為基礎，而非教授完整的 Python。
- <strong>獨立環境</strong>: 使用課程文件記載的 Python 環境，
  這是一組與其他專案分開存放的套件。請遵循
  安裝指南中列出的支援版本和安全性說明，不要
  隨便安裝當時可用的版本。
- <strong>存放作品的地方</strong>: 將筆記和練習副本與
  參考解答分開存放。分享 fork 時，請勿提交認證資料、私人紀錄或產生的
  輸出。

## 規劃學習路線

課程建議用十星期完成，每星期上兩課。請把這當作
規劃參考，而非限期：統計學或新的程式工具可能
值得你額外安排一節自修課。

下表列出每個階段可達成的小目標。也請完成
課程本身的活動；這些簡短的階段檢查不能取代課程的
作業或評分指引。

| 星期 | 課程 | 實用的階段檢查 |
| --- | --- | --- |
| 1 | [01：定義數據科學](1-Introduction/01-defining-data-science/README.md) 及 [02：倫理](1-Introduction/02-ethics/README.md) | 提出一個問題，並指出使用數據可能影響哪些人。 |
| 2 | [03：定義數據](1-Introduction/03-defining-data/README.md) 及 [04：統計與概率](1-Introduction/04-stats-and-probability/README.md) | 描述數據集中的數值類型，並在不作因果推論的情況下解釋一項摘要。 |
| 3 | [05：關聯式數據](2-Working-With-Data/05-relational-databases/README.md) 及 [06：非關聯式數據](2-Working-With-Data/06-non-relational/README.md) | 解釋在甚麼情況下，關聯式資料表或文件形式的紀錄適合用來解答問題。 |
| 4 | [07：Python](2-Working-With-Data/07-python/README.md) 及 [08：數據準備](2-Working-With-Data/08-data-preparation/README.md) | 載入資料表、檢查缺失值，並解釋一項清理決定。 |
| 5 | [09：數量](3-Data-Visualization/09-visualization-quantities/README.md) 及 [10：分佈](3-Data-Visualization/10-visualization-distributions/README.md) | 比較不同組別，並顯示測量值的分佈情況。 |
| 6 | [11：比例](3-Data-Visualization/11-visualization-proportions/README.md) 及 [12：關係](3-Data-Visualization/12-visualization-relationships/README.md) | 標示部分與整體的比較，並解釋為何相關性不能證明因果關係。 |
| 7 | [13：有意義的視覺化](3-Data-Visualization/13-meaningful-visualizations/README.md) 及 [14：數據科學生命週期](4-Data-Science-Lifecycle/14-Introduction/README.md) | 為受眾選擇圖表，並記錄數據來源。 |
| 8 | [15：分析](4-Data-Science-Lifecycle/15-analyzing/README.md) 及 [16：溝通](4-Data-Science-Lifecycle/16-communication/README.md) | 展示一項發現及其支持證據和限制。 |
| 9 | [17：雲端概念](5-Data-Science-In-Cloud/17-Introduction/README.md) 及 [18：低程式碼機器學習](5-Data-Science-In-Cloud/18-Low-Code/README.md) | 解釋雲端資源何時有用，並指出相關的權限、成本和清理需要。 |
| 10 | [19：Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) 及 [20：真實世界例子](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | 分辨訓練 (學習模式) 與推論 (使用已訓練模型作出預測)，並評估一項真實世界的主張。 |

如想使用另一種繪圖語言，
[R 視覺化學習路線](3-Data-Visualization/R/README.md) 涵蓋第 09 至 12 課。
請依照該路線的設定指示；可正常運作的 Python 環境不會安裝 R。

## 建立課堂學習流程

你現在已經有一條課程學習路線。建立可重複的流程，有助你分辨
困難源自新概念、數據還是設定。

每課都試試使用相同的步驟。測驗讓你留意
哪些內容需要再看一次，而不是催促你趕快完成，或拿自己的進度與
別人比較。

1. <strong>嘗試課前測驗</strong> 並記下不熟悉的詞語。
2. <strong>分小節閱讀課程內容</strong>, 用自己的話解釋每個新概念，
   然後再複製課程中的程式碼。
3. <strong>在文件記載的環境和工作目錄中執行例子</strong>.
   工作目錄是用來解析相對檔案路徑的資料夾。
4. <strong>更改一項輸入並預測結果</strong>. 比較你的預測與
   實際結果，然後嘗試完成作業，再開啟解答。
5. **完成課後測驗，並記下一段簡短反思**: 哪些地方順利、
   哪些地方令你意外，以及你想重溫甚麼。

有時練習中的程式碼儲存格故意留空。請參考課程的
指示和 [驗證指南](VALIDATION.md) ，以分辨學員的
TODO 和應該可以直接執行、毋須修改的參考例子。

## 練習簡單計算

處理大型數據集之前，先試試手動即可核對的計算。
以下三個鳥類體重是 **以克為單位的虛構練習數值，**, 並非
來自課程的鳥類數據集，也不是任何真實族群的樣本。

請在不同的 Python 儲存格中執行每個例子。每個程式碼區塊都包含所需的輸入，
因此你也可以獨立執行。首先計算觀察值的數量，
然後計算平均值，最後讓計算過程可以重複使用。

### 步驟 1：計算觀察值數量

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

方括號會建立一個 <em>清單</em>, ，即一組依次排列的數值。
`len` 會計算清單中的項目數，並 `print` 顯示結果： `3`。你可以把這想像成
在總結之前，先查看記錄表上有多少項測量值。

### 步驟 2：計算平均值

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

「 <em>平均值</em> 」是測量值總和除以測量值數量。
在這裏， `20 + 35 + 45` 是 `100`，而 `100 / 3` 約為 `33.3` 克。
你也可以想像把總重量平均分給三項觀察值。

程式會輸出 `Mean mass: 33.3 g`。「 `f` 」會在引號之前
讓大括號中的數值顯示在文字內； `:.1f` 則會顯示一位小數
。顯示時的四捨五入不會更改儲存的計算結果。

### 步驟 3：重複使用計算

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` 會定義一個函數，而 `masses` 則是呼叫函數時提供的清單名稱。
。 `return` 會將計算所得的平均值傳回呼叫端。結果
仍然是 `Mean mass: 33.3 g`，但現在你可以用同一操作處理另一份
以克為單位的數值測量清單。

`if not masses` 會檢查清單是否為空。在這種情況下，
`raise ValueError(...)` 會顯示清晰的訊息並停止，而不是除以零。
空清單不代表平均值是零，而是代表無法根據所提供的觀察值
計算平均值。

## 融會貫通

這個小例子遵循大型分析的相同步驟：提出
問題、檢視觀察結果、進行合適的計算，並解釋
結果的意思。圖表或已訓練模型會為這個過程增添工具，
但不會取代判斷能力。

利用這個循環串連課程各部分。在整個過程中，都要考慮許可、私隱和可能的
偏差；意料之外的結果也可能令你重新思考最初的問題。
。

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

此圖使用 Mermaid，這是一種 GitHub 支援的文字式圖表格式。
如果你的閱讀器顯示的是原始內容而非圖表，請按以下步驟理解：
問題、數據、準備、分析、溝通，然後提出另一個問題。

## 引導式練習

你已計算觀察值的數量和平均值。現在更改輸入，
看看結果的哪些部分取決於數據，哪些部分取決於數據的
次序。

每次更改前先作出預測，然後再次執行第三個例子。
在筆記中保留原始數值，方便你比較結果，
而毋須靠記憶。

1. 加入 `100` 至練習清單。預測平均值會上升還是下降。
2. 還原原始數值，並將它們重新排列為 `[45, 20, 35]`。預測
   重新排序會否改變平均值。
3. 試試 `mean_mass([])` 定義函數後執行。閱讀錯誤訊息，
   並解釋為何傳回零會造成誤導。
4. 寫兩句話：一句描述計算所得的平均值，另一句
   解釋為何這些虛構觀察值不能代表所有鳥類。

下一步可以嘗試使用實際課程數據的
[載入和分析例子](examples/README.md)。詮釋數值之前，請先檢查數據來源、
欄位說明和單位。

## 解答詳解

完成練習後，參考以下解釋並比較自己的推理。
意料之外的結果也是有用的證據：檢查輸入值和
操作，再判斷是否真的需要更複雜的方法。

前兩項更改都可以使用同一函數處理，因為函數接受清單作為
輸入。第三項更改則刻意測試空輸入檢查；出現這個
錯誤是預期之內，並不代表安裝出了問題。

- <strong>加入較大的觀察值</strong>: 總和會變成 `200` ，而數量
  會變成 `4`，因此平均值是 `50.0 g`。較大的數值可能會大幅移動平均值，
  所以也要檢視數據分佈。
- <strong>更改次序</strong>: 總和和數量維持為 `100` 和 `3`，因此
  顯示的平均值維持不變。 `33.3 g`.
- <strong>移除所有觀察值</strong>: 函數會引發 `ValueError` ，並顯示
  `Provide at least one mass in grams.` 請收集或提供有效的觀察值，
  然後再計算平均值。
- <strong>解釋限制</strong>: 你可以這樣寫：「這三個練習
  數值的平均值約為 33.3 g。它們是為這項練習而虛構的，因此不能
  證明任何鳥類族群的平均體重。」

## 知識檢查

先不要看程式碼，試着解釋以下概念。能夠用
淺白的語言說明，是檢查你是否理解計算
的一個好方法。

如果答案不清楚，請返回小例子，而不是加入更多
工具。你可以在下方參考建議答案，並比較自己的推理。

1. 為甚麼空清單的平均值不應該是零？
2. 如果兩項測量值往往一同上升，是否就能證明其中一項會導致
   另一項改變？

<details>
<summary>比較你的推理</summary>

空清單不包含任何觀察值。零是可能測得的結果，
不能取代缺失的證據。

關係可能反映其他影響因素、觀察資料的
選取方式或偶然因素。要確立因果關係，需要額外證據及
合適的研究設計。

</details>

## 為你的進度喝采，並選擇下一步

你已有一條學習路線、一套可重複使用的課堂流程，以及一個簡單計算
可以解釋和調整。當資料集變得更大時，請繼續保持這些習慣：
檢查輸入資料、核對運算，並說明結果的限制。

在新增另一個平台之前，先繼續完成下一課程課堂。
雲端活動需要各自的權限和清理工作，而且一次成功的
本機或自動化檢查，並不能證明所有託管服務都
可供你的帳戶使用。

- <strong>深入學習傳統機器學習</strong>: 繼續學習
  [《初學者機器學習》](https://github.com/microsoft/ML-For-Beginners)
  如果你想多練習如何選擇和評估模型。
- **探索更廣泛的 AI 概念**: 使用
  [《初學者 AI》](https://github.com/microsoft/AI-For-Beginners) 來學習
  這門數據科學課程以外的方法。
- **另外探索生成式 AI**: 使用
  [《初學者生成式 AI》](https://github.com/microsoft/generative-ai-for-beginners)
  來學習生成內容的系統。這項可選的延伸內容不會取代
  課程中的傳統 Azure Machine Learning 學習路線。

如果某個步驟無法正常運作，請參閱 [疑難排解](TROUBLESHOOTING.md) ，或
[支援](SUPPORT.md)，或者在
[專屬 Discord 頻道](https://aka.ms/foundry/discord).
尋求協助時，請提供課堂、指令、
軟件版本和錯誤訊息，但請移除憑證和個人資料。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->