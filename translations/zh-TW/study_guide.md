# 學習指南：建立使用資料的信心

歡迎! 開始之前，不必先了解資料科學的整個領域
。先從一個你在意的問題著手，完成一個小範例，
再運用所學提出更好的問題。

本指南協助你瀏覽 [20 堂課的課程](README.md#lessons).
它是課程的輔助指南，並不能取代課程中的說明、
資料集、測驗或作業。學習時請記下自己的筆記。

## 簡介

資料科學運用觀察資料來探討問題。舉例來說，一份每日氣溫清單
可以協助你描述一週的狀況，但無法解釋天氣變化的所有
原因。學會分辨資料呈現的內容與資料無法證明的事項，和
學會撰寫程式碼一樣重要。

你將從提出問題和負責任地使用資料開始，接著學習資料準備、圖表
和溝通。後續課程會介紹雲端服務和機器
學習，也就是讓程式從範例中學習模式。先進行本機
活動；開始學習不需要 Azure 帳戶。

## 學習目標

目標是解釋你的選擇，而不只是重現輸出結果。實用的
結果會包含問題、使用的資料、採取的步驟，以及結論的
限制。

使用下列目標檢查自己的進度。如果某項目仍不熟悉，
請回到相關課程，先嘗試較小的範例，再繼續學習。

- <strong>提出有用的問題</strong>: 確認你想了解什麼，以及現有的
  觀察資料是否能協助回答問題。
- <strong>負責任地使用資料</strong>: 確認是否有使用許可、隱私問題和可能的偏差，
  也就是資料或你解讀資料的方式中存在系統性的偏誤。
- <strong>準備並探索觀察資料</strong>: 找出缺失值、比較群組，並
  選擇符合問題的計算方式。
- <strong>清楚說明結果</strong>: 選擇合適的圖表，說明圖表單位，
  並避免宣稱關聯性就能證明因果關係。
- <strong>讓工作可重現</strong>: 記錄足夠的資訊，讓其他人能用相同的資料
  和軟體重做你的步驟。

## 必要背景知識

先閱讀 [安裝指南](INSTALLATION.md)，然後執行其中一個
[入門範例](examples/README.md)。這些小程式讓你有
機會在開啟較長的筆記本之前確認設定是否正確。

筆記本結合說明文字與可執行的程式碼儲存格。它的 <em>核心</em> 是
執行程式碼並在儲存格之間記住數值的程序。重新啟動
核心並依序執行儲存格，有助於發現意外
依賴先前實驗的步驟。

- **Python 基礎**: 練習儲存值、使用項目清單，以及呼叫
  函式。函式是具名的操作，可以接受輸入並傳回
  結果。第 07 課會以這些概念為基礎，而不是從頭教完整的 Python。
- <strong>獨立的環境</strong>: 使用課程文件所述的 Python 環境，
  也就是將一組套件與其他專案分開保存。請遵循
  安裝指南中支援的版本和安全性注意事項，不要
  任意安裝當下能取得的版本。
- <strong>存放工作的地方</strong>: 將筆記和練習副本與
  參考解答分開保存。分享分支時，不要提交憑證、私人紀錄或產生的
  輸出結果。

## 規劃學習路徑

課程建議安排十週，每週兩堂課。請將此視為
規劃輔助，而不是截止期限：統計學或新的程式工具可能
需要額外的學習時間。

表格列出各階段可努力達成的小目標。也請完成
課程本身的活動；這些簡短的檢核點並不能取代課程的
作業或評分說明。

| 週次 | 課程 | 實用的檢核目標 |
| --- | --- | --- |
| 1 | [01：定義資料科學](1-Introduction/01-defining-data-science/README.md) 和 [02：倫理](1-Introduction/02-ethics/README.md) | 寫下一個問題，並指出使用資料可能影響哪些人。 |
| 2 | [03：定義資料](1-Introduction/03-defining-data/README.md) 和 [04：統計與機率](1-Introduction/04-stats-and-probability/README.md) | 描述資料集中的數值類型，並說明一項摘要統計，但不要提出因果主張。 |
| 3 | [05：關聯式資料](2-Working-With-Data/05-relational-databases/README.md) 和 [06：非關聯式資料](2-Working-With-Data/06-non-relational/README.md) | 說明關聯式資料表或文件形式的記錄何時適用於某個問題。 |
| 4 | [07：Python](2-Working-With-Data/07-python/README.md) 和 [08：資料準備](2-Working-With-Data/08-data-preparation/README.md) | 載入表格、檢查缺失值，並說明一項資料清理決策。 |
| 5 | [09：數量](3-Data-Visualization/09-visualization-quantities/README.md) 和 [10：分布](3-Data-Visualization/10-visualization-distributions/README.md) | 比較群組，並呈現測量值的分散情形。 |
| 6 | [11：比例](3-Data-Visualization/11-visualization-proportions/README.md) 和 [12：關係](3-Data-Visualization/12-visualization-relationships/README.md) | 標示部分與整體的比較，並說明為何相關性不能證明因果關係。 |
| 7 | [13：有意義的視覺化](3-Data-Visualization/13-meaningful-visualizations/README.md) 和 [14：資料科學生命週期](4-Data-Science-Lifecycle/14-Introduction/README.md) | 為特定受眾選擇圖表，並記錄資料來源。 |
| 8 | [15：分析](4-Data-Science-Lifecycle/15-analyzing/README.md) 和 [16：溝通](4-Data-Science-Lifecycle/16-communication/README.md) | 呈現一項發現及其佐證與限制。 |
| 9 | [17：雲端概念](5-Data-Science-In-Cloud/17-Introduction/README.md) 和 [18：低程式碼機器學習](5-Data-Science-In-Cloud/18-Low-Code/README.md) | 說明何時適合使用雲端資源，並指出其權限、費用和清理需求。 |
| 10 | [19：Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) 和 [20：真實世界範例](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | 區分訓練 (學習模式) 與推論 (使用已訓練的模型進行預測)，並評估真實世界中的主張。 |

如果想使用另一種繪圖語言，
[R 視覺化學習路徑](3-Data-Visualization/R/README.md) 涵蓋第 09 至 12 課。
請依照該路徑自己的設定說明操作；能用的 Python 環境不會自動安裝 R。

## 建立課程學習流程

你現在已經有了學習課程的路徑。建立可重複的學習流程，有助於你
判斷遇到的困難是來自新概念、資料，還是設定。

每堂課都試著按照相同的流程進行。測驗是讓你發現
哪些內容需要再複習的機會，而不是催促你趕進度或拿自己的進度和
別人比較。

1. <strong>試做課前測驗</strong> 並記下不熟悉的詞彙。
2. <strong>分段閱讀課程內容</strong>, 用自己的話解釋每個新概念，
   再複製課程中的程式碼。
3. <strong>在文件指定的環境和工作目錄中執行範例</strong>.
   工作目錄是用來解析相對檔案路徑的資料夾。
4. <strong>變更一項輸入並預測結果</strong>. 將你的預測與實際結果
   比較，然後先嘗試作業，再開啟解答。
5. <strong>完成課後測驗並寫下簡短的心得</strong>: 哪些做法有效、
   哪些地方讓你意外，以及想要重新複習哪些內容。

未完成的練習儲存格有時是刻意保留的。請參考課程的
指示和 [驗證指南](VALIDATION.md) ，以分辨學習者的
TODO 與無須修改即可執行的參考範例。

## 練習簡單的計算

在處理較大的資料集之前，先試著進行可手動核對的計算。
以下三個鳥類的質量是 **以公克為單位的虛構練習數值，**, 並非
來自課程的鳥類資料集，也不是實際族群的樣本。

請在各自的 Python 儲存格中執行每個範例。每個程式區塊都包含所需
的輸入，因此也可以獨立執行。我們會先計算觀察值的數量，
再計算平均值，最後讓計算流程可以重複使用。

### 步驟 1：計算觀察值的數量

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

方括號會建立一個 <em>清單</em>, 也就是按照順序排列的數值集合。
`len` 會計算其中的項目數，並 `print` 顯示結果： `3`。可以把這想成
在彙整資料之前，先確認記錄表上有多少筆測量值。

### 步驟 2：計算平均值

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

「 <em>平均值</em> 是測量值總和除以測量值數量。
在這裡， `20 + 35 + 45` 是 `100`，而 `100 / 3` 約為 `33.3` 公克。
你也可以想像把總質量平均分給三筆觀察值。

程式會印出 `Mean mass: 33.3 g`。引號 `f` 前面的
會讓大括號中的值顯示在文字裡； `:.1f` 則會顯示到小數點後一位
。顯示時的四捨五入不會改變儲存的計算結果。

### 步驟 3：重複使用計算流程

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` 會定義一個函式，而 `masses` 則是提供給該函式的清單名稱
。 `return` 會將算出的平均值傳回呼叫端。結果
仍是 `Mean mass: 33.3 g`，但現在可以將相同的操作重複用於另一份
以公克為單位的數值測量清單。

`if not masses` 會檢查清單是否為空。在這種情況下，
`raise ValueError(...)` 會停止並顯示清楚的訊息，而不是除以零。
空清單不代表平均值為零，而是表示無法根據提供的觀察值
計算平均值。

## 綜合應用

這個小範例遵循較大型分析的相同模式：提出
問題、檢視觀察資料、進行合適的計算，並解釋
結果的意義。圖表或訓練好的模型能為這個流程增加工具；
但不能取代判斷。

使用這個循環串連課程各部分。整個過程都要考量使用許可、隱私和可能的
偏差，而意外的結果也可能讓你回頭檢視
原本的問題。

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

此圖使用 Mermaid，這是一種 GitHub 支援的文字式圖表格式。
如果你的閱讀器顯示的是原始碼而非圖表，請將步驟理解為：
問題、資料、準備、分析、溝通，接著提出另一個問題。

## 引導式練習

你已經計算了觀察值的數量和平均值。現在變更輸入值，
看看結果的哪些部分取決於資料，哪些部分取決於資料的
順序。

每次變更前先預測結果，然後再次執行第三個範例。
在筆記中保留原始數值，這樣你就能比較結果，
而不必試著回想原本的數值。

1. 將 `100` 加入練習清單。預測平均值會上升還是下降。
2. 還原原始數值，並將它們重新排列成 `[45, 20, 35]`。預測
   重新排序是否會改變平均值。
3. 試試 `mean_mass([])` 定義函式後的情況。閱讀錯誤訊息，
   並說明為什麼傳回 0 會造成誤導。
4. 寫兩個句子：第一句描述算出的平均值，第二句
   解釋為什麼這些虛構的觀察值無法描述所有鳥類。

如果想進一步使用課程中的實際資料，請試試
[載入和分析範例](examples/README.md)。在解讀數值之前，請檢查資料來源、
欄位說明和單位。

## 解答說明

嘗試練習之後，再將你的推理與以下說明比較。
意外的結果是有用的證據：請先檢查輸入值和
操作方式，再假設你需要更複雜的方法。

前兩種變更都能使用相同函式處理，因為它接受清單作為
輸入。第三種變更刻意測試函式的空輸入檢查；該
錯誤是預期結果，不代表安裝設定有問題。

- <strong>新增較大的觀察值</strong>: 總和會變成 `200` 而數量
  會變成 `4`，因此平均值為 `50.0 g`。較大的數值可能大幅改變平均值，
  這也是要一併檢視分布的原因之一。
- <strong>更改順序</strong>: 總和與數量仍是 `100` 和 `3`，因此
  顯示的平均值不變 `33.3 g`.
- <strong>移除所有觀察值</strong>: 函式會引發 `ValueError` 錯誤，並顯示
  `Provide at least one mass in grams.` 請收集或提供有效的觀察值
  再計算平均值。
- <strong>說明限制</strong>: 你可以這樣寫：「這三個練習
  數值的平均值約為 33.3 g。這些數值是為了本練習而虛構的，因此無法
  證明任何鳥類族群的平均質量。」

## 知識檢核

先暫停，不看程式碼並說明這些概念。能用
淺白的語言解釋，是確認計算對你來說
是否合理的好方法。

如果答案不清楚，請回到小範例，而不是增加更多
工具。你可以在下方將自己的推理與建議答案比較。

1. 為什麼空清單不應該產生平均值為 0 的結果？
2. 如果兩個測量值通常會一起上升，是否就能證明其中一個會導致
   另一個改變？

<details>
<summary>比較你的推理</summary>

空清單中沒有觀察值。零是可能測得的結果，
並不能取代缺少的證據。

不。關聯可能反映其他影響因素、觀察資料的
選取方式或偶然因素。要建立因果關係，需要額外證據以及
適當的研究設計。

</details>

## 慶祝你的進步，並選擇下一步

你已經有一條學習路徑、一套可重複使用的課程流程，以及一個小型計算
可以解釋並調整。當資料集變得更大時，請保留這些習慣：
檢查輸入、確認運算，並說明結果的限制。

在新增其他平台之前，先繼續學習下一堂課程。
雲端活動需要各自的權限設定和清理作業，而成功的
本機或自動化檢查，並不能證明每項代管服務都
可供你的帳戶使用。

- <strong>深入學習傳統機器學習</strong>: 繼續學習
  [初學者機器學習](https://github.com/microsoft/ML-For-Beginners)
  當你想多練習如何選擇和評估模型時。
- **探索更廣泛的 AI 概念**: 使用
  [初學者 AI](https://github.com/microsoft/AI-For-Beginners) 來學習
  超越這門資料科學課程的各種方法。
- **單獨探索生成式 AI**: 使用
  [初學者生成式 AI](https://github.com/microsoft/generative-ai-for-beginners)
  適用於生成內容的系統。這項選修延伸內容不會取代
  本課程的傳統 Azure Machine Learning 學習路徑。

如果某個步驟無法正常運作，請參閱 [疑難排解](TROUBLESHOOTING.md) 或
[支援](SUPPORT.md)，或在
[專屬 Discord 頻道](https://aka.ms/foundry/discord).
尋求協助時，請提供課程、命令、
軟體版本和錯誤訊息，但請移除憑證和個人資料。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->