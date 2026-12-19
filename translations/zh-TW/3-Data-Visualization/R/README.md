# 使用 R 進行視覺化

英文版的 R 替代課程涵蓋第 09 至 12 課，使用與 Python 課程相同的隨附資料集。第 13 課則使用 [共用的 JavaScript 網路專案](../13-meaningful-visualizations/README.md)，而非獨立的 R 應用程式。

開始之前，請準備目前受支援的 R 安裝版本，並安裝 **ggplot2 4.0 或更新版本** 和 **dplyr 1.1 或更新版本** 。請使用組織核准的 CRAN 鏡像站/套件流程；分析範例不會安裝套件或下載資料。這些範例不需要 tidyverse、lubridate、colorspace、webr 或 waffle。

## 執行課程

將 R 工作目錄設為包含該課程 README 的目錄 (例如 `3-Data-Visualization/R/09-visualization-quantities`)。請在新的 R 工作階段中依序執行其 `r` 程式碼區塊。像這樣的資料路徑 `../../../data/birds.csv` 皆為相對於該目錄的路徑。現有的示意圖片是舊版內容；程式碼定義了目前的標籤、彙總方式與圖表語意。

無須安裝任何項目，即可檢查所需套件：

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## 驗證英文範例

在儲存庫根目錄中，並確認 Python 和 `Rscript` 位於 PATH 上：

```shell
python 3-Data-Visualization/tests/validate_r.py
```

執行器只會擷取四份英文課程 README 中的 R 程式碼區塊，並在 <strong>全新</strong> `Rscript --vanilla` 程序中執行每組程式碼，將 ggplot 物件輸出為 PDF，並檢查資料集總數與彙總結果。它不會執行 shell 安裝區塊或本地化內容。指令碼、PDF 和日誌會寫入已列入忽略清單的/目錄 `3-Data-Visualization/artifacts/r`；不會覆寫來源筆記本或示意圖片。

缺少 R 執行環境或套件代表 <strong>驗證未通過</strong>, ，而不是通過。請在具備 R 的電腦上執行此命令以檢查變更；Python 筆記本或 JavaScript 測試無法驗證 R。請參閱儲存庫的 [驗證紀錄](../../VALIDATION.md) ，了解本機是否有可用的執行環境與是否已完成 R CI 執行之間的差別。

## 練習與預期結果

- [09：數量](09-visualization-quantities/README.md)：443 筆鳥類物種紀錄；各類別數量合計為 443。請保留來源資料中可疑的翼展觀測值。
- [10：分布](10-visualization-distributions/README.md)：1–60 g 子集包含 193 筆物種紀錄；使用共用的分箱方式，並如實標示計數。
- [11：比例](11-visualization-proportions/README.md)：8,124 筆蘑菇觀測資料；4,208 筆可食用，3,916 筆有毒。1,000 格瓦夫圖採用明確的四捨五入方式。
- [12：關係](12-visualization-relationships/README.md)：626 個州/年蜂蜜觀測資料；總量與依蜂群數加權的產量，和未加權的州平均價格是不同指標。
- [13：有意義的視覺化](13-meaningful-vizualizations/README.md)：共用的圖表練習與作業。

作業應由學習者自行完成。Excel 活動是手動檢視圖表的練習；執行這些檢查並不代表完成該活動。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->