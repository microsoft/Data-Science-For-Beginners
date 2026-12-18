# 視覺化

![一隻蜜蜂停在薰衣草花上](../../../translated_images/zh-HK/bee.0aa1d91132b12e3a.webp)
> 照片由 <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee 拍攝</a> 於 <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


數據視覺化是數據科學家最重要的工作之一。圖片勝過千言萬語，而視覺化可以幫助你找出數據中各種有趣的部分，例如尖峰、離群值、群組、趨勢等等，讓你了解數據想要呈現的故事。

在這五堂課中，你會探索來自大自然的數據，並運用各種技巧製作有趣又美觀的視覺化圖表。

請先準備好 [共用的 Python 環境](../INSTALLATION.md) 再開啟筆記本 (pandas、NumPy、Matplotlib、Seaborn 和 PyWaffle)。請將每個筆記本各自所在的目錄設為工作目錄來執行：課程 README 中的範例會使用 `../../data`，而參考筆記本則會在 `solution` 使用 `../../../data`。只有標題的入門筆記本刻意把分析工作留給你自行完成。關於 R 套件、工作目錄和執行檢查，請參閱 [R 設定指南](R/README.md).

請在儲存庫根目錄執行以下針對性的 Python 檢查： `python -m unittest discover -s 3-Data-Visualization/tests -v`。這些檢查會執行四個參考筆記本、相關性筆記本，以及英文 Python 課程中的程式碼區塊；將轉譯後的圖表儲存至會被忽略的 `artifacts`。如要進一步練習傳統的預測方法，Microsoft 的 [初學者機器學習](https://github.com/microsoft/ML-For-Beginners) 會以這些數據探索技能為基礎。

| 主題編號 | 主題 | 連結課程 | 作者 |
| :-----------: | :--: | :-----------: | :----: |
| 1. | 視覺化數量 | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | 視覺化分佈 | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | 視覺化比例 | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | 視覺化關係 | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | 製作有意義的視覺化圖表 | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## 鳴謝

這些視覺化課程由以下人士撰寫，並添上 🌸： [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) 和 [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 美國蜂蜜產量數據取自 Jessica Li 在 [Kaggle](https://www.kaggle.com/jessicali9530/honey-production)上的專案。這些 [數據](https://usda.library.cornell.edu/concern/publications/rn301137d) 源自 [美國農業部](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Agaricus/和 Lepiota 蘑菇數據取自 [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset)，由 Hatteras Dunton 修訂。數據描述了 23 種菌褶蘑菇的假設樣本，依據的是 *《奧杜邦學會北美蘑菇野外指南》* (1981)。原始數據集於 1987 年捐贈予 UCI 機器學習儲存庫。這是一項分析練習，並非辨認可食用蘑菇的指南。

🦆 明尼蘇達州鳥類數據來自 [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) ，由 Hannah Collins 從 [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) 擷取而來。

以上所有數據集均採用以下授權： [CC0：創用 CC](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->