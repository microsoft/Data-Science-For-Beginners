# 適合初學者的資料科學範例

歡迎來到範例目錄! 這個簡單且附有詳盡註解的範例集，旨在協助你開始學習資料科學，即使你完全沒有相關經驗也沒問題。

## 📚 這裡有哪些內容

每個範例都是獨立的，並包含：

- <strong>清楚的註解</strong> 逐步說明每個步驟
- <strong>簡單易讀的程式碼</strong> 一次示範一個概念
- <strong>真實情境</strong> 協助你了解何時以及為何使用這些技巧
- <strong>預期輸出</strong> 讓你知道應該看到什麼結果

## 🚀 開始使用

### 先備條件

執行這些範例之前，請確認你已具備：

- 來自 [安裝指南](../INSTALLATION.md)的環境：CPython 3.13.5 是可重現教學的基準版本，也支援 Python 3.12 和仍受維護的 3.13 修補版本。選擇較舊的特定修補版本之前，請先閱讀指南中的安全性注意事項。
- 了解如何執行 Python 指令碼

### 安裝必要的函式庫

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### 執行範例

這些指令碼會依據檔案所在位置尋找隨附的資料集，因此從儲存庫根目錄或從 `examples`執行都沒問題。例如：

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

範例 05 在介紹完問題後會暫停。若要以無人值守方式執行，請使用 `--no-pause` 。範例 04 和 05 分別會產生四張蜂蜜圖表和兩張鳥類圖表；若未設定 `--output-dir`，圖片就會儲存到目前目錄。請勿提交產生的圖表。在無頭環境的機器上，請先在 Shell 中設定 `MPLBACKEND=Agg` 再執行。

預期檢查結果：範例 01 顯示平均值為 **87.60** ，Diana 的最高分為 **95**; ；範例 02 載入 **443 列、13 欄**; ；範例 03 找出 **ND** 在 2012 年的數值為 **33,120,000 磅** 。範例 05 在隨附的資料中，找出最重的鳥類是疣鼻天鵝，而翼展最寬的是白頭海鵰。這些是歷史資料集中的結果，並非目前的族群數量或產量估計值。

從儲存庫根目錄執行 `python -m unittest discover -s scripts -p "test_examples.py"` ，以檢查指令碼、工作目錄、重新導向的輸出和產生的 PNG 檔案。

## 📖 範例總覽

### 1. Hello World：資料科學風格

**檔案:** `01_hello_world_data_science.py`

你的第一個資料科學程式! 學習如何：

- 載入簡單的資料集
- 顯示資料的基本資訊
- 輸出你的第一個資料科學結果

非常適合想親眼看看第一個資料科學程式如何運作的完全初學者。

---

### 2. 載入與探索資料

**檔案:** `02_loading_data.py`

學習使用資料的基本知識：

- 從 CSV 檔案讀取資料
- 檢視資料集的前幾列
- 取得資料的基本統計資訊
- 了解資料型別

這通常是任何資料科學專案的第一步!

---

### 3. 簡單的資料分析

**檔案:** `03_simple_analysis.py`

進行你的第一次資料分析：

- 計算基本統計量 (平均數、中位數、眾數)
- 找出最大值和最小值
- 計算各值出現的次數
- 依條件篩選資料

看看如何回答有關資料的簡單問題。

---

### 4. 資料視覺化基礎

**檔案:** `04_basic_visualization.py`

建立你的第一個視覺化圖表：

- 製作簡單的長條圖
- 建立折線圖
- 製作圓餅圖
- 將視覺化圖表儲存為圖片

學習以視覺化方式傳達你的發現!

---

### 5. 使用真實資料

**檔案:** `05_real_world_example.py`

透過完整範例將所學融會貫通：

- 載入儲存庫中的真實資料
- 檢查缺失資料，並說明適當的清理方式
- 進行分析
- 建立有意義的視覺化圖表
- 得出結論

這個範例會帶你從頭到尾完成整個工作流程。

---

## 🎯 如何使用這些範例

1. <strong>從頭開始</strong>: 範例依難度順序編號。請從 `01_hello_world_data_science.py` 開始，依序完成後續範例。

2. <strong>閱讀註解</strong>: 每個檔案都有詳細註解，說明程式碼的作用以及這麼做的原因。請仔細閱讀!

3. <strong>動手嘗試</strong>: 試著修改程式碼。更改某個值會發生什麼事？弄壞它再修好它——這就是學習的方式!

4. <strong>執行程式碼</strong>: 執行每個範例並觀察輸出結果。將結果與你的預期比較。

5. <strong>進一步延伸</strong>: 了解範例後，試著加入自己的想法來擴充它。

## 💡 給初學者的建議

- <strong>別急</strong>: 前往下一個範例之前，先花點時間了解目前的範例
- <strong>親自輸入程式碼</strong>: 不要只複製貼上。親自輸入能幫助你學習和記憶
- <strong>查詢不熟悉的概念</strong>: 遇到不懂的內容時，可以上網搜尋，或查閱主要課程
- <strong>提出問題</strong>: 加入 [專屬 Discord 頻道](https://aka.ms/foundry/discord) 尋求協助
- <strong>定期練習</strong>: 試著每天寫一點程式碼，而不是每週只花很長時間練習一次

## 🔗 接下來可以做什麼

完成這些範例後，你就可以：

- 學習主要課程中的課程內容
- 嘗試各課程資料夾中的作業
- 探索 Jupyter 筆記本，深入學習
- 建立自己的資料科學專案

## 📚 其他資源

- [主要課程](../README.md) - 完整的 20 課課程
- [教師專區](../for-teachers.md) - 在課堂中使用這套課程
- [Microsoft Learn](https://docs.microsoft.com/learn/) - 免費的線上學習資源
- [Python 文件](https://docs.python.org/3/) - 官方 Python 參考資料

## 🤝 參與貢獻

發現錯誤，或對新範例有想法嗎？歡迎貢獻! 請參閱 [貢獻指南](../CONTRIBUTING.md).

---

**祝你學習愉快! 🎉**

請記住：每位專家都曾是初學者。一步一步來，別害怕犯錯——錯誤是學習過程的一部分!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->