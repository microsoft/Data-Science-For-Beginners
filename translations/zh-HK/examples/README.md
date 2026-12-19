# 適合初學者的資料科學範例

歡迎來到範例目錄! 這個簡單而且附有詳盡註解的範例集，旨在幫助你開始學習資料科學，即使你完全是初學者也適用。

## 📚 你會在這裏找到甚麼

每個範例都是獨立的，並包含：

- <strong>清晰的註解</strong> 解釋每個步驟
- <strong>簡單易讀的程式碼</strong> 一次示範一個概念
- <strong>真實世界的背景</strong> 幫助你了解何時以及為何使用這些技巧
- <strong>預期輸出</strong> 讓你知道應該留意甚麼

## 🚀 開始使用

### 先決條件

執行這些範例之前，請確保你已具備：

- 《 [安裝指南](../INSTALLATION.md)》所述的環境：CPython 3.13.5 是可重現教學的基準版本，同時亦支援 Python 3.12 和仍受維護的 3.13 修補版本。選用較舊的指定修補版本前，請先閱讀指南中的安全注意事項。
- 了解如何執行 Python 指令碼

### 安裝所需程式庫

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### 執行範例

指令碼會以自身檔案的位置為基準尋找隨附的資料集，因此無論在儲存庫根目錄還是從 `examples`執行都可以。例如：

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

範例 05 在介紹問題後會暫停。使用 `--no-pause` 即可在無人操作的情況下執行。範例 04 和 05 分別會輸出四張蜂蜜圖表和兩張鳥類圖表；如果沒有設定 `--output-dir`，圖片會存到目前目錄。請勿提交生成的圖表。在無頭環境的電腦上，請在執行前於 Shell 中設定 `MPLBACKEND=Agg` 。

預期檢查結果：範例 01 會顯示平均值為 **87.60** ，而 Diana 的最高分為 **95**; ；範例 02 會載入 **443 列和 13 欄**; ；範例 03 會識別出 **ND** 的 **33,120,000 磅** 產量，年份為 2012 年。範例 05 會識別出，在隨附的資料中，疣鼻天鵝是體重最重的鳥類，而白頭海鵰的翼展最長。這些是歷史資料集的結果，並非目前的種群或產量估算。

請在儲存庫根目錄執行 `python -m unittest discover -s scripts -p "test_examples.py"` ，以檢查指令碼、工作目錄、重新導向的輸出，以及生成的 PNG 檔案。

## 📖 範例概覽

### 1. Hello World－資料科學風格

**檔案:** `01_hello_world_data_science.py`

你的第一個資料科學程式! 學習如何：

- 載入簡單的資料集
- 顯示資料的基本資訊
- 輸出你的第一個資料科學結果

非常適合想親眼看看第一個資料科學程式如何運作的初學者。

---

### 2. 載入及探索資料

**檔案:** `02_loading_data.py`

學習處理資料的基礎知識：

- 從 CSV 檔案讀取資料
- 查看資料集的前幾列
- 取得資料的基本統計資料
- 了解資料類型

這通常是任何資料科學專案的第一步!

---

### 3. 簡單的資料分析

**檔案:** `03_simple_analysis.py`

進行你的第一次資料分析：

- 計算基本統計量 (平均數、中位數、眾數)
- 找出最大值和最小值
- 計算各個值出現的次數
- 根據條件篩選資料

看看如何回答有關資料的簡單問題。

---

### 4. 資料視覺化基礎

**檔案:** `04_basic_visualization.py`

建立你的第一個視覺化圖表：

- 製作簡單的長條圖
- 建立折線圖
- 製作圓形圖
- 將視覺化圖表儲存為圖片

學習以視覺方式傳達你的發現!

---

### 5. 使用真實資料

**檔案:** `05_real_world_example.py`

透過完整範例將所學融會貫通：

- 從儲存庫載入真實資料
- 檢查缺失資料，並說明合適的清理方式
- 進行分析
- 建立有意義的視覺化圖表
- 得出結論

這個範例會展示從頭到尾的完整工作流程。

---

## 🎯 如何使用這些範例

1. <strong>從頭開始</strong>: 範例按難度順序編號。先從 `01_hello_world_data_science.py` 開始，然後逐步學習下去。

2. <strong>閱讀註解</strong>: 每個檔案都附有詳細註解，解釋程式碼的作用及原因。請仔細閱讀!

3. <strong>動手試驗</strong>: 試着修改程式碼。改變某個值會有甚麼結果？弄壞它，再把它修好——這就是學習方法!

4. <strong>執行程式碼</strong>: 執行每個範例並觀察輸出。將結果與你的預期比較。

5. <strong>在此基礎上延伸</strong>: 理解某個範例後，試着加入自己的想法，擴展範例。

## 💡 給初學者的提示

- <strong>不要操之過急</strong>: 先花時間理解每個範例，再繼續下一個
- <strong>親自輸入程式碼</strong>: 不要只複製貼上。親自輸入有助你學習和記憶
- <strong>查閱不熟悉的概念</strong>: 遇到不明白的內容時，可以在網上或主要課程中搜尋
- <strong>提出問題</strong>: 加入 [專屬 Discord 頻道](https://aka.ms/foundry/discord) 尋求協助
- <strong>定期練習</strong>: 盡量每天寫一點程式碼，而不是每星期只練習一次但一次練很久

## 🔗 下一步

完成這些範例後，你便可以：

- 學習主要課程中的教材
- 嘗試每個課程資料夾中的習作
- 探索 Jupyter 筆記本，深入學習
- 建立自己的資料科學專案

## 📚 其他資源

- [主要課程](../README.md) －完整的 20 節課程
- [教師專區](../for-teachers.md) －在課堂中使用這套課程
- [Microsoft Learn](https://docs.microsoft.com/learn/) －免費網上學習資源
- [Python 說明文件](https://docs.python.org/3/) －Python 官方參考資料

## 🤝 貢獻

發現錯誤，或有新範例的構思？歡迎你作出貢獻! 請參閱我們的 [貢獻指南](../CONTRIBUTING.md).

---

**學習愉快! 🎉**

謹記：每位專家都曾經是初學者。一步一步來，不要害怕犯錯——錯誤也是學習過程的一部分!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->