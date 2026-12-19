# 製作有意義的視覺化

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/zh-HK/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| 有意義的視覺化 - _由以下人士繪製的速寫筆記 [@nitya](https://twitter.com/nitya)_ |

> 「只要把數據折磨得夠久，它就會招認任何事情」—— [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

數據科學家的基本技能之一，是能夠製作有意義的數據視覺化，協助回答你可能提出的問題。在將數據視覺化之前，你需要確保數據已經清理和準備妥當，正如你在之前的課堂所做的一樣。完成後，你便可以開始決定如何以最佳方式呈現數據。

本課堂將回顧：

1. 如何選擇合適的圖表類型
2. 如何避免誤導性的圖表
3. 如何運用色彩
4. 如何設計圖表，令其更易閱讀
5. 動畫或 3D 何時有幫助，何時會掩蓋數據
6. 如何製作創意視覺化

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## 選擇合適的圖表類型

在之前的課堂中，你使用 ggplot2 和 base R 製作圖表。請根據你提出的問題，選擇 [合適類型的圖表](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) ，可參考下表：

| 你需要：               | 你應使用：                 |
| -------------------------- | ------------------------------- |
| 展示隨時間變化的數據趨勢 | 折線圖                            |
| 比較類別         | 以零為基線的長條圖        |
| 比較總數與部分   | 長條圖、堆疊長條圖                |
| 展示關係         | 散佈圖；使用分面比較各組 |
| 展示分佈         | 直方圖、箱形圖、小提琴圖          |
| 展示比例           | 長條圖；若整體中的部分數量不多，可使用圓餅圖、圓環圖或華夫餅圖 |

> ✅ 繪圖前先將文字格式的數值轉換為數字，並檢查單位和缺失值。只有在連接觀測值有意義時，例如按時間順序排列的數據，才使用折線；類別名稱並不會自動構成連續尺度。

## 避免誤導

即使數據科學家小心選擇適合數據的圖表，仍有許多方法可以展示數據來證明某個觀點，而且往往會損害數據本身的可信性。誤導性的圖表和資訊圖表例子多不勝數。!

[![Alberto Cairo 著《圖表如何說謊》](../../../../../translated_images/zh-HK/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 按一下上方圖片，觀看一場關於誤導性圖表的會議演講

這張圖表根據日期反轉了 X 軸，從而展示與事實相反的情況：

![錯誤圖表 1](../../../../../translated_images/zh-HK/bad-chart-1.596bc93425a8ac30.webp)

[這張圖表](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) 更具誤導性，因為讀者的視線會被引向右方，並得出新冠病例隨時間在各個郡縣減少的結論。事實上，只要仔細查看日期，就會發現它們被重新排列，營造出這種誤導性的下降趨勢。

![錯誤圖表 2](../../../../../translated_images/zh-HK/bad-chart-2.62edf4d2f30f4e51.webp)

這個例子運用了色彩和反轉的垂直軸：死亡人數較多的地方在頁面上看起來較低。這會令人誤以為數字正在下降。圖表上某項法例實施的時間，本身並不能證明該法例造成了變化：

![錯誤圖表 3](../../../../../translated_images/zh-HK/bad-chart-3.e201e2e915a230bc.webp)

這張奇怪的圖表展示了比例可以如何被操弄，效果令人捧腹：

![錯誤圖表 4](../../../../../translated_images/zh-HK/bad-chart-4.8872b2b881ffa96c.webp)

虛假 <strong>相關性</strong> 是表面上的統計關聯，但無法證明存在有意義的因果關係。 [虛假相關性](https://tylervigen.com/spurious-correlations) 以離婚率和人造牛油消耗量等互不相關的時間序列說明這一點。Reddit 上也有一個群組收集 [具誤導性或令人困惑的圖表](https://www.reddit.com/r/dataisugly/top/?t=all).

了解讀者的視線多容易被誤導性圖表欺騙，十分重要。即使數據科學家的本意是好的，選錯圖表類型，例如用圓餅圖展示太多類別，也可能造成誤導。

## 色彩

從上方的「佛羅里達州槍械暴力」圖表可見，色彩可以為圖表增添一層意義，尤其是那些並非使用 ggplot2 和 RColorBrewer 等內置多種經過審核的色彩函式庫和調色板的函式庫製作的圖表。如果你要手動製作圖表，不妨稍為研究一下 [色彩理論](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ 不要單靠顏色傳達資訊。加入直接標籤、容易區分的標記形狀或線條樣式、足夠的對比度，以及文字摘要或數據表。工具提示應作為補充，而不能取代無需懸停便可取得的資訊。

色彩的含義會因文化和情境而異；紅色不一定代表危險，綠色也不一定代表成功。請用標籤說明色彩所代表的含義，不要期望讀者自行推斷。

根據變數類型選擇調色板：

| 變數 | 調色板 | 例子 |
| --- | --- | --- |
| 無序類別 | 使用彼此區分、但不暗示排序的顏色 | 鳥類品種 |
| 有序數值 | 順序色：由淺至深，層次清晰 | 由低至高的產量 |
| 圍繞有意義中點的數值 | 發散色：由中性色向兩個方向變化 | 低於或高於零的變化 |

## 設計易讀的圖表

圖表若難以閱讀，便沒有意義。選擇合適的尺寸，確保標籤清晰易讀。如果類別變數有很多較長的標籤，例如州份名稱，可使用水平長條圖，或將圖表拆分成較小的圖表面板。

為座標軸加上標籤，按需要提供圖例，並提供工具提示，讓數據更容易理解。

如果標籤很長，可先嘗試換行，再將它們旋轉。可選用的 [plot3D 套件](https://cran.r-project.org/web/packages/plot3D/index.html) 可以繪製三維數據，但透視效果可能會遮住資料點，並扭曲比較結果。除非第三個維度能回答你的問題，否則應優先使用二維視圖或小型圖表面板。本課堂不要求安裝 plot3D。

![3D 圖表](../../../../../translated_images/zh-HK/3d.db1734c151eee87d.webp)

## 動畫和 3D 圖表展示

動畫可以幫助讀者理解變化過程，但也可能分散注意力，或令讀者更難記住比較結果。設計動畫圖表時，請提供暫停控制、尊重減少動態效果的偏好，並提供靜態摘要。

一個歷史例子是《衛報》的 *Bussed Out*, 這個項目結合互動地圖和圖表，以及可捲動的文章，探討美國各地安置無家可歸者的計劃。請將此視為敘事方式的例子，而不是現時函式庫設定的指南。

![巴士安置](../../../../../translated_images/zh-HK/busing.8157cf1bc89a3f65.webp)

> 《Bussed Out: How America Moves its Homeless》（美國如何遷移無家可歸者），由 [《衛報》](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study)刊載。視覺化由 Nadieh Bremer 和 Shirley Wu 製作

本課堂篇幅有限，無法深入教授這些強大的視覺化函式庫；你可以在 Vue.js 應用程式中使用函式庫嘗試 D3，將《危險關係》一書呈現為動畫社交網絡。

> *《危險關係》* (1782)（1782 年），作者為 Choderlos de Laclos，是一部 <strong>書信體小說</strong>: 以書信講述的故事。書中角色包括 Vicomte de Valmont 和 Marquise de Merteuil。繪製寄件人和收件人之間的關係，可以讓你探索人物之間的通信往來，但不要將圖表視為故事的完整描述。

你將使用以下項目完成網頁應用程式： [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network)、D3 和 Vue 的相容版本。 <strong>節點</strong> 代表一個角色； <strong>連結</strong>, 或邊代表一封信件。力導向模擬會移動節點，形成易讀的版面。拖曳節點會改變其位置，不會更改底層的通信數據。節點之間的距離是版面配置的選擇，並非友誼或重要程度的量度。

這個較舊的圖表元件只保留作本練習之用，並非原生的 Vue 3 實作。請使用專案內已鎖定的相依項目，不要以外部教學中的版本取代。動畫視圖並未提供完整的無障礙替代方案；如要改作他用，請加入寄件人與收件人表格及文字摘要。

![liaisons](../../../../../translated_images/zh-HK/liaisons.90ce7360bcf84765.webp)

## 專案：使用 D3.js 製作網絡圖表

> 這個 R 學習路徑與 JavaScript 學習路徑共用 [入門範本](../../13-meaningful-visualizations/starter/README.md) 和 [解決方案](../../13-meaningful-visualizations/solution/README.md) ；沒有各自獨立的本機網頁應用程式。

1. 按照上方連結的共用入門範本 README 中的指示操作。安裝專案的相依項目之前，請確保已安裝 npm 和受支援的 Node.js 版本。

2. 開啟 `3-Data-Visualization/13-meaningful-visualizations/starter/src`。其 `assets` 資料夾內有編號的信件，並附有「to」和「from」註記。

3. 完成 `createLinks()` 中的 `components/Nodes.vue` ，並使用下方的查找表。姓名必須完全相符；兩個資料集均一致使用 `Cécile Volanges` (包括原本拼寫為的第 1 封信 `Cécile de Volanges`).

建立角色名稱至節點 ID 的查找表，然後在 `links` 陣列中為每封信建立一個項目。遇到無法識別的姓名時應拒絕處理，不要默默將信件連到錯誤的角色：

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

使用以下內容檢查是否存在： `Map.has`：節點 ID `0` 有效，但遇到未知姓名時必須報錯，不可沿用前一封信的端點。重新建立時應取代整個陣列，而非重複新增邊。請參閱 [共用課堂](../../13-meaningful-visualizations/README.md) ，了解圖表回歸測試指令，以及預期的 15 個節點和 176 條連結。

執行 `npm run serve` ，位置在共用入門範本目錄中，然後檢視圖表。先將多條連結與信件記錄互相比對，再解讀網絡。

## 🚀 挑戰

在互聯網上四處瀏覽，找出具誤導性的視覺化。作者如何欺騙使用者？這是有意為之嗎？試着修正這些視覺化，展示它們應有的樣子。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## 複習及自學

以下是一些關於誤導性數據視覺化的閱讀文章：

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

探索以下歷史資產和文物的視覺化：

https://handbook.pubpub.org/

閱讀這篇文章，了解動畫如何提升你的視覺化效果：

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## 作業

[製作你自己的自訂視覺化](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->