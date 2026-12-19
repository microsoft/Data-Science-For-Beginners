# 資料視覺化

![薰衣草花上的蜜蜂](../../../translated_images/zh-TW/bee.0aa1d91132b12e3a.webp)
> 照片由 <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> 攝於 <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


資料視覺化是資料科學家最重要的工作之一。圖片勝過千言萬語，而視覺化可以幫助你找出資料中各種有趣的部分，例如尖峰、離群值、群組、趨勢等，進而理解資料想要述說的故事。

在這五堂課中，你將探索取自大自然的資料，並運用各種技巧製作有趣又美觀的視覺化。

請先準備好 [共用的 Python 環境](../INSTALLATION.md) 再開啟筆記本 (pandas、NumPy、Matplotlib、Seaborn 和 PyWaffle)。請以各筆記本所在的目錄作為工作目錄來執行：課程 README 範例使用 `../../data`，而 `solution` 中的參考筆記本則使用 `../../../data`。只有標題的入門筆記本會刻意將分析留給你自行完成。如需 R 套件、工作目錄和執行檢查的說明，請參閱 [R 設定指南](R/README.md).

請從儲存庫根目錄執行指定的 Python 檢查，指令為 `python -m unittest discover -s 3-Data-Visualization/tests -v`。這些檢查會執行四個參考筆記本、相關性筆記本，以及英文 Python 課程中的程式碼區塊，將產生的圖表儲存到遭忽略的 `artifacts`，並檢查數值結果。若想進一步練習傳統的預測方法，Microsoft 的 [初學者機器學習](https://github.com/microsoft/ML-For-Beginners) 將以這些資料探索技能為基礎，帶你繼續學習。

| 主題編號 | 主題 | 連結課程 | 作者 |
| :-----------: | :--: | :-----------: | :----: |
| 1. | 數量的視覺化 | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | 分布的視覺化 | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | 比例的視覺化 | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | 關係的視覺化 | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | 製作有意義的視覺化 | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## 致謝

這些視覺化課程由以下作者撰寫，並獻上 🌸 [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) 和 [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 美國蜂蜜產量的資料取自 Jessica Li 在 [Kaggle](https://www.kaggle.com/jessicali9530/honey-production)上的專案。這些 [資料](https://usda.library.cornell.edu/concern/publications/rn301137d) 源自 [美國農業部](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Agaricus/和 Lepiota 蘑菇資料取自 [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset)，並由 Hatteras Dunton 修訂。這些資料描述 23 種鰓菌類蘑菇的假設樣本，依據的是 *《奧杜邦學會北美蘑菇野外指南》* (1981)。原始資料集於 1987 年捐贈給 UCI 機器學習儲存庫。這是一項分析練習，並非辨識可食用蘑菇的指南。

🦆 明尼蘇達州鳥類資料取自 [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) ，資料擷取自 [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) ，由 Hannah Collins 整理。

以上所有資料集皆採用 [CC0：創用 CC](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->