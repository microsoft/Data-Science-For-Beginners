# 製作有意義的視覺化

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/zh-MO/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| 有意義的視覺化 - _視覺筆記由 [@nitya](https://twitter.com/nitya)_ |

> 「只要長時間折磨數據，它甚麼都會招認」—— [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

數據科學家的基本技能之一，是能夠製作有意義的數據視覺化，協助解答你可能提出的問題。在將數據視覺化之前，你需要確保數據已像之前的課程所示般清理和準備妥當。完成後，你便可以開始決定如何以最佳方式呈現數據。

本課程將回顧：

1. 如何選擇合適的圖表類型
2. 如何避免使用誤導性的圖表
3. 如何運用色彩
4. 如何設定圖表樣式，令其易於閱讀
5. 動畫或 3D 何時有幫助，何時會掩蓋數據
6. 如何製作具創意的視覺化

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## 選擇合適的圖表類型

在之前的課程中，你使用 ggplot2 和 base R 製作圖表。請根據以下表格，選擇 [合適的圖表類型](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) 以回答你提出的問題：

| 你需要：               | 建議使用：                 |
| -------------------------- | ------------------------------- |
| 呈現隨時間變化的數據趨勢 | 折線圖                            |
| 比較類別         | 以零為基線的長條圖        |
| 比較總量與部分   | 長條圖、堆疊長條圖                |
| 呈現關係         | 散佈圖；使用分面比較不同群組 |
| 呈現分佈         | 直方圖、箱形圖、小提琴圖          |
| 呈現比例           | 長條圖；若整體只有少數部分，可使用圓形圖、環形圖或華夫餅圖 |

> ✅ 繪圖前先將文字格式的數值轉換成數字，並檢查單位及缺失值。只有在連接觀測值具有意義時才使用折線，例如呈現時間序列；類別名稱並不會自動形成連續尺度。

## 避免誤導

即使數據科學家小心選擇適合數據的圖表，仍有很多方法可以呈現數據以證明某個觀點，而往往會因此損害數據本身。有不少誤導性圖表和資訊圖表的例子!

[![Alberto Cairo 著《圖表如何說謊》](../../../../../translated_images/zh-MO/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 按一下上方圖片，觀看一場探討誤導性圖表的會議演講

這張圖表反轉了 X 軸，按日期呈現與事實相反的趨勢：

![錯誤圖表 1](../../../../../translated_images/zh-MO/bad-chart-1.596bc93425a8ac30.webp)

[這張圖表](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) 更加誤導，因為視線會被引向右方，令人得出結論：隨着時間過去，各郡的 COVID 個案有所下降。事實上，只要仔細查看日期，就會發現日期經過重新排列，製造出這種誤導性的下降趨勢。

![錯誤圖表 2](../../../../../translated_images/zh-MO/bad-chart-2.62edf4d2f30f4e51.webp)

這個例子運用了色彩和反轉的垂直軸：死亡人數越多，位置反而越低。這會令人以為數字正在下降。圖表上某項法律實施的時間，本身並不能證明該法律導致了變化：

![錯誤圖表 3](../../../../../translated_images/zh-MO/bad-chart-3.e201e2e915a230bc.webp)

這張奇怪的圖表展示比例如何被操弄，效果十分滑稽：

![錯誤圖表 4](../../../../../translated_images/zh-MO/bad-chart-4.8872b2b881ffa96c.webp)

一種 <strong>虛假相關</strong> 是表面上的統計關聯，但並不能證明存在有意義的因果關係。 [《虛假相關》](https://tylervigen.com/spurious-correlations) 以互不相關的時間序列說明這一點，例如離婚率與人造牛油消耗量。Reddit 上也有一個群組收集 [具誤導性或令人困惑的圖表](https://www.reddit.com/r/dataisugly/top/?t=all).

了解眼睛多麼容易被誤導性圖表欺騙，十分重要。即使數據科學家的出發點是好的，選用不恰當的圖表類型，例如用圓形圖展示過多類別，也可能造成誤導。

## 色彩

你已從上方的「佛羅里達槍械暴力」圖表看到，色彩可以為圖表增添另一層意義，尤其是那些並非使用 ggplot2 和 RColorBrewer 等程式庫製作的圖表；這些程式庫提供多種經過審核的色彩程式庫和調色盤。如果你要手動製作圖表，不妨稍為了解一下 [色彩理論](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ 不要只依賴色彩。請加入直接標籤、可區分的標記形狀或線條樣式、足夠的對比度，以及文字摘要或數據表。工具提示應作補充，而非取代無須懸停即可取得的資訊。

色彩在不同文化和情境中的含義各有不同；紅色不一定代表危險，綠色也不一定代表成功。請使用標籤說明對應關係，而不要期望讀者自行推斷。

根據你所處理的變數類型選擇調色盤：

| 變數 | 調色盤 | 例子 |
| --- | --- | --- |
| 無序類別 | 使用不暗示排序的不同色彩 | 鳥類物種 |
| 有序數值 | 連續型：清晰地由淺至深漸變 | 由低至高的產量 |
| 圍繞有意義中點的數值 | 發散型：從中性中心向兩個方向延伸 | 低於或高於零的變化 |

## 設定圖表樣式，提升可讀性

如果圖表難以閱讀，便沒有意義。請選擇合適的大小，確保標籤清晰易讀。如果某個類別變數有很多較長的標籤，例如州名，可使用橫向長條圖，或將圖表拆分成較小的圖板。

為座標軸加上標籤，並在有需要時提供圖例；亦可提供工具提示，讓數據更易理解。

如果標籤很長，可先嘗試換行，再將其旋轉。可選用的 [plot3D 套件](https://cran.r-project.org/web/packages/plot3D/index.html) 可以繪製三維數據，但透視效果可能會遮住資料點並扭曲比較結果。除非第三個維度能回答你的問題，否則建議使用二維視圖或小型圖板。本課程不要求安裝 plot3D。

![3D 圖表](../../../../../translated_images/zh-MO/3d.db1734c151eee87d.webp)

## 動畫及 3D 圖表呈現

動畫可以幫助讀者理解變化過程，但也可能造成分心，或令比較結果較難記住。設計動畫圖表時，請提供暫停控制、尊重使用者減少動態效果的偏好，並提供靜態摘要。

一個歷史例子是《衛報》的 *Bussed Out*, 這個作品結合互動地圖、圖表和可捲動文章，探討在美國各地安置無家可歸者的計劃。請將此視為敘事方式的例子，而非目前的程式庫設定指南。

![巴士運送](../../../../../translated_images/zh-MO/busing.8157cf1bc89a3f65.webp)

> 《Bussed Out：美國如何安置無家可歸者》，來自 [《衛報》](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study)。視覺化由 Nadieh Bremer 和 Shirley Wu 製作

本課程未能深入教授這些強大的視覺化程式庫；不妨在 Vue.js 應用程式中嘗試使用 D3，透過程式庫將《危險關係》一書呈現為動畫社交網絡。

> *《危險關係》* (1782)（Les Liaisons Dangereuses）由 Choderlos de Laclos 於 1782 年創作，是一部 <strong>書信體小說</strong>: 以書信講述的故事。故事角色包括 Valmont 子爵和 Merteuil 侯爵夫人。將寄件者和收件者映射出來，可以讓你探索彼此之間的通信關係，但不要把圖表當作故事的完整呈現。

你將使用以下項目完成一個網頁應用程式： [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network)、D3 和 Vue 的相容性建置版本。一個 <strong>節點</strong> 代表一個角色；一條 <strong>連線</strong>, 或邊，代表一封信件。力導向模擬會移動節點，形成易讀的版面。拖曳節點會改變其位置，而不會改變底層通信數據。距離是版面配置的選擇，並非友誼或重要程度的測量。

這個較舊的圖形元件保留作本練習之用，並非原生 Vue 3 實作。請使用專案中已簽入的相依套件，不要以外部教學中的版本取代。動畫視圖並未提供完整的無障礙替代方案：如要改作他用，請加入寄件者與收件者表格及文字摘要。

![危險關係](../../../../../translated_images/zh-MO/liaisons.90ce7360bcf84765.webp)

## 專案：使用 D3.js 製作網絡圖表

> 這個 R 學習路徑與 JavaScript 學習路徑共用 [起始範本](../../13-meaningful-visualizations/starter/README.md) 和 [解答](../../13-meaningful-visualizations/solution/README.md) 沒有獨立的本機網頁應用程式。

1. 按照上方連結的共用起始範本 README 中的指示操作。安裝專案相依套件前，請確保已安裝 npm 和受支援的 Node.js 版本。

2. 開啟 `3-Data-Visualization/13-meaningful-visualizations/starter/src`。其 `assets` 資料夾內有信件，每封信均已編號，並附有「收件者」和「寄件者」註記。

3. 完成 `createLinks()` 中的 `components/Nodes.vue` ，並使用下方的對照表。名稱必須完全一致；兩個資料集都一律使用 `Cécile Volanges` (包括第 1 封信，原本拼寫為 `Cécile de Volanges`).

建立角色名稱與節點 ID 的對照表，然後在 `links` 陣列中為每封信建立一個項目。遇到無法識別的名稱時應拒絕處理，不要悄悄將信件連到錯誤的角色：

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

使用以下項目檢查是否存在： `Map.has`：節點 ID `0` 有效，但遇到未知名稱時必須報錯，不可沿用上一封信的端點。重新建置時應取代原有陣列，而非重複新增連線。請參閱 [共用課程](../../13-meaningful-visualizations/README.md) ，了解圖表回歸測試指令，以及預期的 15 個節點和 176 條連線。

執行 `npm run serve` ，在共用起始範本目錄中查看圖表。解讀網絡前，請先抽查幾條連線，並與信件紀錄核對。

## 🚀 挑戰

瀏覽互聯網，找出具誤導性的視覺化。作者如何誤導使用者？這是有意為之嗎？試着修正這些視覺化，呈現它們應有的樣子。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## 回顧與自學

以下是一些探討誤導性數據視覺化的文章：

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

探索以下歷史資產和文物的視覺化：

https://handbook.pubpub.org/

閱讀這篇文章，了解動畫如何提升視覺化效果：

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## 作業

[製作你自己的自訂視覺化](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->