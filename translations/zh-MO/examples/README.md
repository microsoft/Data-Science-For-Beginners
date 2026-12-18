# 初學者友善的資料科學範例

歡迎來到範例目錄! 這個簡單易懂、附有清晰註解的範例集，旨在協助你入門資料科學，即使你完全沒有經驗也可以。

## 📚 你會在這裏找到甚麼

每個範例都可獨立使用，並包含：

- <strong>清晰的註解</strong> 逐步解釋每個步驟
- <strong>簡單易讀的程式碼</strong> 一次示範一個概念
- <strong>實際應用背景</strong> 協助你了解何時及為何使用這些技巧
- <strong>預期輸出</strong> 讓你知道應該看到甚麼

## 🚀 開始使用

### 先決條件

執行這些範例前，請確保你具備：

- 來自 [安裝指南](../INSTALLATION.md)的環境：CPython 3.13.5 是可重現教學的基準版本，同時亦支援 Python 3.12 及仍受維護的 3.13 修補版本。選用較舊的精確修補版本前，請先閱讀指南中的安全注意事項。
- 了解如何執行 Python 指令碼的基本知識

### 安裝所需程式庫

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### 執行範例

這些指令碼會相對於自身檔案的位置尋找隨附的資料集，因此無論從儲存庫根目錄還是從 `examples`執行都可以。例如：

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

範例 05 在介紹問題後會暫停。如要無人值守地執行，請使用 `--no-pause` 。範例 04 和 05 分別會產生四張蜂蜜圖表和兩張鳥類圖表；如未使用 `--output-dir`，圖片就會儲存到目前目錄。請勿提交產生的圖表。在無圖形介面的電腦上，請在執行前於 shell 中設定 `MPLBACKEND=Agg` ，然後再執行。

預期檢查結果：範例 01 顯示平均分數為 **87.60** ，Diana 的最高分為 **95**; ；範例 02 載入 **443 行、13 欄**; ；範例 03 識別出 **ND** 的 **33,120,000 磅** 產量（2012 年）。範例 05 在隨附資料中識別出疣鼻天鵝是最重的鳥類，而白頭海鵰的翼展最長。這些是歷史資料集中的結果，並非目前的種群數量或產量估算。

從儲存庫根目錄執行 `python -m unittest discover -s scripts -p "test_examples.py"` ，以檢查指令碼、工作目錄、重新導向的輸出及產生的 PNG 檔案。

## 📖 範例概覽

### 1. Hello World——資料科學風格

**檔案:** `01_hello_world_data_science.py`

你的第一個資料科學程式! 了解如何：

- 載入簡單的資料集
- 顯示資料的基本資訊
- 輸出你的第一個資料科學結果

非常適合想看看資料科學程式如何運作的完全初學者。

---

### 2. 載入及探索資料

**檔案:** `02_loading_data.py`

學習處理資料的基礎知識：

- 從 CSV 檔案讀取資料
- 查看資料集的前幾行
- 取得資料的基本統計資料
- 了解資料類型

這通常是任何資料科學專案的第一步!

---

### 3. 簡單資料分析

**檔案:** `03_simple_analysis.py`

進行你的第一次資料分析：

- 計算基本統計量 (平均數、中位數、眾數)
- 找出最大值和最小值
- 計算各值出現的次數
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

透過完整範例，整合所學內容：

- 載入儲存庫中的真實資料
- 檢查缺失資料，並說明適當的清理方式
- 進行分析
- 製作有意義的視覺化圖表
- 得出結論

這個範例會展示從頭到尾的完整工作流程。

---

## 🎯 如何使用這些範例

1. <strong>從頭開始</strong>: 範例按難度順序編號。請從 `01_hello_world_data_science.py` 開始，逐步完成後續範例。

2. <strong>閱讀註解</strong>: 每個檔案都附有詳細註解，說明程式碼的作用及原因。請仔細閱讀!

3. <strong>動手試驗</strong>: 試着修改程式碼。改變某個數值會有甚麼結果？弄壞再修好——這就是學習的方法!

4. <strong>執行程式碼</strong>: 執行每個範例並觀察輸出。將結果與你的預期作比較。

5. <strong>在此基礎上發揮</strong>: 了解範例後，試着加入自己的想法，進一步擴展範例。

## 💡 給初學者的提示

- <strong>不要操之過急</strong>: 前往下一個範例前，先花時間了解目前的範例
- <strong>親自輸入程式碼</strong>: 不要只複製貼上。親自輸入有助於學習和記憶
- <strong>查閱不熟悉的概念</strong>: 遇到不明白的內容時，可在網上或主要課程中搜尋相關資料
- <strong>提出問題</strong>: 加入 [專屬 Discord 頻道](https://aka.ms/foundry/discord) 尋求協助
- <strong>定期練習</strong>: 試着每天寫一點程式碼，而不是每星期集中練習很長時間

## 🔗 下一步

完成這些範例後，你便可以：

- 學習主要課程中的各個課程內容
- 嘗試每個課程資料夾中的作業
- 探索 Jupyter 筆記本，深入學習
- 建立自己的資料科學專案

## 📚 其他資源

- [主要課程](../README.md) - 完整的 20 課課程
- [教師專區](../for-teachers.md) - 在你的課堂上使用本課程
- [Microsoft Learn](https://docs.microsoft.com/learn/) - 免費的網上學習資源
- [Python 文件](https://docs.python.org/3/) - Python 官方參考文件

## 🤝 參與貢獻

發現錯誤，或想到新的範例點子？歡迎你作出貢獻! 請參閱我們的 [貢獻指南](../CONTRIBUTING.md).

---

**祝你學習愉快! 🎉**

請記住：每位專家都曾經是初學者。一步一步來，不要害怕犯錯——錯誤是學習過程的一部分!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->