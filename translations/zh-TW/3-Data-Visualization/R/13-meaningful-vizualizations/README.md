# 製作有意義的視覺化

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/zh-TW/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| 有意義的視覺化 - _Sketchnote 繪製者 [@nitya](https://twitter.com/nitya)_ |

> 「只要把資料折磨得夠久，它就會招認任何事」—— [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

資料科學家的基本技能之一，是能夠建立有意義的資料視覺化，協助回答你可能有的問題。在將資料視覺化之前，你需要先確認資料已經清理並準備妥當，就像你在先前的課程中所做的一樣。完成後，你就可以開始決定如何呈現資料最合適。

在本課程中，你將複習：

1. 如何選擇正確的圖表類型
2. 如何避免誤導性的圖表
3. 如何運用色彩
4. 如何設定圖表樣式，提升易讀性
5. 動畫或 3D 何時有幫助，何時會遮蔽資料
6. 如何製作富有創意的視覺化

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## 選擇正確的圖表類型

在先前的課程中，你使用 ggplot2 和 base R 建立圖表。請根據你提出的問題，選擇 [合適的圖表類型](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) 並參考這張表：

| 你需要：               | 建議使用：                 |
| -------------------------- | ------------------------------- |
| 呈現隨時間變化的資料趨勢 | 折線圖                            |
| 比較類別         | 以零為基準的長條圖        |
| 比較總量與部分   | 長條圖、堆疊長條圖                |
| 呈現關係         | 散佈圖；使用分面比較群組 |
| 呈現分布         | 直方圖、盒鬚圖、小提琴圖          |
| 呈現比例           | 長條圖；若整體中的部分不多，可使用圓餅圖、甜甜圈圖或華夫圖 |

> ✅ 繪圖前先將文字形式的數值轉換為數字，並檢查單位與缺漏值。只有在連接觀測值具有意義時才使用折線，例如時間序列；類別名稱並不會自動形成連續尺度。

## 避免誤導

即使資料科學家謹慎地為資料選擇了正確的圖表，仍有許多方法可以呈現資料來證明某個論點，而往往會損害資料本身的可信度。誤導性的圖表和資訊圖表有許多例子!

[![Alberto Cairo 著《How Charts Lie》](../../../../../translated_images/zh-TW/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 點選上方圖片，觀看一場探討誤導性圖表的研討會演講

這張圖依日期反轉 X 軸，呈現與事實相反的趨勢：

![錯誤圖表 1](../../../../../translated_images/zh-TW/bad-chart-1.596bc93425a8ac30.webp)

[這張圖表](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) 更具誤導性，因為視線會被引向右方，讓人得出 COVID 病例數隨時間在各郡都減少的結論。事實上，只要仔細查看日期，就會發現日期被重新排列，造成這種誤導性的下降趨勢。

![錯誤圖表 2](../../../../../translated_images/zh-TW/bad-chart-2.62edf4d2f30f4e51.webp)

這個例子運用了色彩和反轉的垂直軸：死亡人數較多的資料點出現在頁面較下方的位置。這可能會讓增加看起來像是減少。圖表中法律實施的時間，本身並不能證明該法律造成了變化：

![錯誤圖表 3](../../../../../translated_images/zh-TW/bad-chart-3.e201e2e915a230bc.webp)

這張奇特的圖表展示了比例如何被操弄，效果令人捧腹：

![錯誤圖表 4](../../../../../translated_images/zh-TW/bad-chart-4.8872b2b881ffa96c.webp)

虛 <strong>假相關</strong> 是表面上存在的統計關聯，但無法證明兩者具有有意義的因果關係。 [《Spurious Correlations》](https://tylervigen.com/spurious-correlations) 以彼此無關的時間序列說明這點，例如離婚率與人造奶油消費量。Reddit 上也有一個社群蒐集 [容易誤導或令人困惑的圖表](https://www.reddit.com/r/dataisugly/top/?t=all).

了解視覺很容易被誤導性圖表欺騙，這一點非常重要。即使資料科學家的出發點是好的，選擇不恰當的圖表類型，例如用圓餅圖呈現過多類別，也可能造成誤導。

## 色彩

你可以從上方的「佛羅里達州槍枝暴力」圖表看到，色彩能為圖表增添一層意義，尤其是使用 ggplot2 和 RColorBrewer 等未內建多種經過審核的色彩函式庫與調色盤的函式庫所製作的圖表。如果你要手動製作圖表，不妨花點時間了解 [色彩理論](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ 不要只依賴色彩。請加入直接標籤、容易區分的標記形狀或線條樣式、足夠的對比，以及文字摘要或資料表。工具提示應作為補充，而非取代無須滑鼠懸停即可取得的資訊。

色彩所代表的意義會因文化和情境而異；紅色不一定代表危險，綠色也不一定代表成功。請用標籤說明對應關係，不要期待讀者自行推斷。

請依變數類型選擇調色盤：

| 變數 | 調色盤 | 範例 |
| --- | --- | --- |
| 無序類別 | 不暗示排序的不同色彩 | 鳥類物種 |
| 有序數值 | 連續漸層：清楚呈現由淺至深的變化 | 由低至高的產量 |
| 以有意義的中點為中心的數值 | 發散色階：從中性色向兩個方向延伸 | 低於或高於零的變化 |

## 調整圖表樣式以提升易讀性

如果圖表無法讀取，就沒有意義。請選擇適當的尺寸，確保標籤清晰易讀。如果類別變數有許多較長的標籤，例如州名，可以使用水平長條圖，或將圖表拆分成較小的面板。

為座標軸加上標籤，必要時提供圖例，並提供工具提示，以利理解資料。

如果標籤很長，可以先嘗試換行，再旋轉標籤。選用的 [plot3D 套件](https://cran.r-project.org/web/packages/plot3D/index.html) 可以繪製三維資料，但透視效果可能會遮住資料點並扭曲比較結果。除非第三個維度能回答你的問題，否則建議使用二維視圖或多個小面板。本課程不需要安裝 plot3D。

![3D 圖表](../../../../../translated_images/zh-TW/3d.db1734c151eee87d.webp)

## 動畫與 3D 圖表呈現

動畫可以幫助讀者理解變化過程，但也可能分散注意力，或讓人更難記住比較結果。設計動畫圖表時，請提供暫停控制、尊重減少動態效果的偏好，並提供靜態摘要。

一個歷史案例是《衛報》的 *Bussed Out*, 該作品結合互動地圖與圖表，以及可捲動的文章，探討將無家可歸者遷移至美國各地的計畫。請將此視為敘事範例，而非目前的函式庫設定指南。

![以巴士遷移](../../../../../translated_images/zh-TW/busing.8157cf1bc89a3f65.webp)

> 《Bussed Out: How America Moves its Homeless》，來自 [《衛報》](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study)。視覺化由 Nadieh Bremer 與 Shirley Wu 製作

本課程無法深入教學這些強大的視覺化函式庫，不過你可以在 Vue.js 應用程式中使用函式庫嘗試 D3，將《危險關係》這本書的視覺化呈現為動畫社交網路。

> *《危險關係》* (1782)由 Choderlos de Laclos 所著，是一部 <strong>書信體小說</strong>: 以書信呈現的故事。書中角色包括 Valmont 子爵與 Merteuil 侯爵夫人。將寄件者與收件者繪製成圖，可讓你探索人物之間的通信關係，但不要因此將圖表視為故事的完整呈現。

你將使用以下工具完成一個網頁應用程式： [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network)、D3 和 Vue 的相容性建置版本。 <strong>節點</strong> 代表一個角色； <strong>連結</strong>, 或邊，代表一封信件。力導向模擬會移動節點，以產生易讀的版面配置。拖曳節點會改變其位置，不會改變底層的通信資料。距離是版面配置的選擇，不是友情或重要性的衡量方式。

這個較舊的圖表元件保留供本練習使用，並非原生的 Vue 3 實作。請使用專案中已簽入的相依套件，不要以外部教學中的版本取代。動畫視圖沒有提供完整的無障礙替代內容：若要改作他用，請加入寄件者與收件者表格及文字摘要。

![《危險關係》](../../../../../translated_images/zh-TW/liaisons.90ce7360bcf84765.webp)

## 專案：使用 D3.js 建立網路圖表

> 這個 R 學習路徑與 JavaScript 學習路徑共用 [入門範本](../../13-meaningful-visualizations/starter/README.md) 和 [解答](../../13-meaningful-visualizations/solution/README.md) ；沒有獨立的本機網頁應用程式。

1. 請按照上方連結的共用入門範本 README 中的指示操作。安裝專案的相依套件前，請確認你已安裝 npm 和受支援的 Node.js 版本。

2. 開啟 `3-Data-Visualization/13-meaningful-visualizations/starter/src`。其 `assets` 資料夾內有編號的信件，並標註了「收件者」和「寄件者」。

3. 在 `createLinks()` 中完成 `components/Nodes.vue` ，並使用下方的查找表。名稱必須完全相符；兩個資料集都一致使用 `Cécile Volanges` (包括原本拼法為 `Cécile de Volanges`).

的第 1 封信。建立一個從角色名稱對應至節點 ID 的查找表，然後在 `links` 陣列中為每封信建立一個項目。遇到無法辨識的名稱時應拒絕處理，不要默默地將信件連到錯誤的角色：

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

使用 `Map.has`檢查是否包含：節點 ID `0` 有效，但遇到未知名稱時必須報錯，不可沿用前一封信的端點。重新建立時應取代陣列，而不是重複新增邊。請參閱 [共用課程](../../13-meaningful-visualizations/README.md) 中的圖表回歸指令，以及預期的 15 個節點和 176 條連結。

從共用入門範本目錄執行 `npm run serve` 並檢查圖表。解讀網路之前，請先將幾條連結與信件記錄進行比對。

## 🚀 挑戰

瀏覽網路，找出誤導性的視覺化。作者如何誤導讀者？這是刻意的嗎？試著修正這些視覺化，呈現它們原本應有的樣貌。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## 複習與自學

以下是一些關於誤導性資料視覺化的延伸閱讀：

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

探索這些歷史資產與文物的視覺化：

https://handbook.pubpub.org/

閱讀這篇文章，了解動畫如何增進視覺化效果：

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## 作業

[建立自己的自訂視覺化](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->