# 使用 R 製作視覺化

英文版 R 替代課程涵蓋第 09 至 12 課，使用與 Python 課程相同的內置資料集。第 13 課使用 [共用的 JavaScript 網絡專案](../13-meaningful-visualizations/README.md)，而非獨立的 R 應用程式。

開始前，請準備目前受支援的 R 安裝版本，並安裝 **ggplot2 4.0 或更新版本** 以及 **dplyr 1.1 或更新版本** 。請按照所屬機構認可的 CRAN 鏡像/套件安裝流程操作；分析範例不會安裝套件或下載資料。這些範例不需要 tidyverse、lubridate、colorspace、webr 或 waffle。

## 執行課堂內容

將 R 工作目錄設為包含該課 README 的目錄 (例如 `3-Data-Visualization/R/09-visualization-quantities`)。在全新的 R 工作階段中，依次執行其中的 `r` 資料路徑例如 `../../../data/birds.csv` 均相對於該目錄。現有的插圖是舊版內容；程式碼定義了目前的標籤、彙總方式和圖表語義。

無須安裝任何內容即可檢查所需套件：

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## 驗證英文範例

在存放庫根目錄中，並確保 Python 和 `Rscript` 位於 PATH 上：

```shell
python 3-Data-Visualization/tests/validate_r.py
```

此執行器只會擷取四份英文課堂 README 中的 R 程式碼區塊，並在 <strong>全新</strong> `Rscript --vanilla` 程序中逐一執行每個程式碼序列、將 ggplot 物件輸出為 PDF，並檢查資料集總數和彙總結果。它不會執行 shell 安裝區塊或本地化內容。指令碼、PDF 和記錄檔會寫入已忽略的/目錄下；不會覆寫任何來源筆記本或插圖。 `3-Data-Visualization/artifacts/r`；不會覆寫任何來源筆記本或插圖。

缺少 R 執行環境或套件代表 <strong>驗證關卡未通過</strong>, ，並非通過。在配備 R 的電腦上執行此指令以檢查你的修改；Python 筆記本或 JavaScript 測試無法驗證 R。請參閱存放庫的 [驗證記錄](../../VALIDATION.md) ，了解本機執行環境是否可用，與 R CI 執行是否已完成之間的分別。

## 練習與預期結果

- [09：數量](09-visualization-quantities/README.md)：443 筆鳥類物種記錄；各類別的數量總和為 443。請在來源資料中保留可疑的翼展觀測值。
- [10：分佈](10-visualization-distributions/README.md)：1–60 g 子集中有 193 筆物種記錄；使用共用分箱，並如實標示計數。
- [11：比例](11-visualization-proportions/README.md)：8,124 筆蘑菇觀測值；其中 4,208 筆可食用，3,916 筆有毒。華夫餅圖使用明確的四捨五入方式。
- [12：關係](12-visualization-relationships/README.md)：626 個州/年蜂蜜觀測值；總量及按蜂群數加權的產量，與未加權的州平均價格不同。
- [13：有意義的視覺化](13-meaningful-vizualizations/README.md)：共用圖表練習與作業。

作業仍須由學員自行完成。Excel 活動是手動圖表審查練習；執行這些檢查並不代表已完成活動。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->