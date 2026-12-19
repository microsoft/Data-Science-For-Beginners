# 製作有意義的視覺化

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-MO/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| 有意義的視覺化 - _繪圖筆記由 [@nitya](https://twitter.com/nitya)_ |

> 「只要對資料拷問得夠久，它甚麼都會招認」—— [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

數據科學家的基本技能之一，是能夠製作有意義的資料視覺化，協助解答你可能提出的問題。在將資料視覺化之前，你需要確保資料已清理並準備妥當，正如你在之前的課程中所做的一樣。之後，你便可以開始決定如何以最佳方式呈現資料。

本課將回顧：

1. 如何選擇合適的圖表類型
2. 如何避免誤導性的圖表
3. 如何運用色彩
4. 如何設定圖表樣式，令其更易閱讀
5. 動畫或 3D 何時有幫助，何時會掩蓋資料
6. 如何製作創意視覺化

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## 選擇合適的圖表類型

在之前的課程中，你已嘗試使用 Matplotlib 和 Seaborn 製作各種有趣的資料視覺化。一般而言，你可以參考此表，為你提出的問題選擇 [合適的圖表類型](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) ：

| 你的需要：               | 建議使用：                 |
| -------------------------- | ------------------------------- |
| 展示隨時間變化的資料趨勢 | 折線圖                            |
| 比較類別         | 以零為基線的長條圖        |
| 比較總量與部分   | 長條圖、堆疊長條圖                |
| 展示關係         | 散佈圖；使用分面比較各組 |
| 展示分佈         | 直方圖、箱形圖、小提琴圖          |
| 展示比例           | 長條圖；若整體只有少數部分，可用圓形圖、環形圖或華夫格圖 |

> ✅ 繪圖前先將數值文字轉換為數字，並檢查單位和缺失值。只有在連接觀測值具有意義時才使用折線，例如表示時間序列；類別名稱並不會自動構成連續尺度。

## 避免誤導

即使數據科學家小心選擇適合資料的圖表，仍有很多方法可以用圖表呈現資料來證明某個觀點，往往會損害資料本身的可信度。誤導性的圖表和資訊圖表例子比比皆是!

[![Alberto Cairo 著《圖表如何說謊》](../../../../translated_images/zh-MO/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 點擊上方圖片，觀看一場探討誤導性圖表的會議演講

此圖表反轉了 X 軸，按日期呈現與事實相反的結果：

![錯誤圖表 1](../../../../translated_images/zh-MO/bad-chart-1.93130f495b748bed.webp)

[此圖表](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) 更加誤導，因為讀者的視線會被引向右方，從而得出 COVID 病例隨時間在各縣區逐漸減少的結論。事實上，只要仔細查看日期，就會發現日期經過重新排列，營造出這種誤導性的下降趨勢。

![錯誤圖表 2](../../../../translated_images/zh-MO/bad-chart-2.c20e36dd4e6f617c.webp)

此例使用色彩和反轉的垂直軸：死亡人數愈多，位置反而愈低。這可能令人誤以為數字正在下降。圖表上某項法律的實施時間，本身並不能證明該法律導致了變化：

![錯誤圖表 3](../../../../translated_images/zh-MO/bad-chart-3.6865d0afac4108d7.webp)

這張奇怪的圖表展示了比例如何被操弄，效果十分滑稽：

![錯誤圖表 4](../../../../translated_images/zh-MO/bad-chart-4.68cfdf4011b45447.webp)

一種 <strong>虛假相關</strong> 是表面上的統計關聯，但並不能證明存在有意義的因果關係。 [《虛假相關》](https://tylervigen.com/spurious-correlations) 以互不相關的時間序列說明此現象，例如離婚率與人造牛油消耗量。Reddit 上亦有一個群組收集 [誤導或令人困惑的圖表](https://www.reddit.com/r/dataisugly/top/?t=all).

了解視覺如何輕易被誤導十分重要。即使數據科學家的本意良好，選用不合適的圖表類型，例如以圓形圖展示過多類別，也可能造成誤導。

## 色彩

你從上方的「佛羅里達州槍械暴力」圖表看到，色彩可以為圖表增添一層意義，尤其是那些並非使用 Matplotlib 和 Seaborn 等繪圖程式庫製作的圖表；這些程式庫提供各種經過審核的色彩程式庫和調色盤。如果你要手動製作圖表，不妨稍作了解 [色彩理論](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ 不要只依賴色彩。加入直接標籤、容易區分的標記形狀或線條樣式、足夠的對比度，以及文字摘要或資料表。工具提示應作補充，不應取代無需懸停即可取得的資訊。

色彩的含義會因文化和情境而異；紅色不一定代表危險，綠色也不一定代表成功。請以標籤說明色彩所代表的含義，而不要預期讀者自行推斷。

按變數類型選擇調色盤：

| 變數 | 調色盤 | 例子 |
| --- | --- | --- |
| 無序類別 | 使用不同顏色，不暗示排名 | 鳥類品種 |
| 有序數值 | 連續漸變：清晰的由淺至深變化 | 由低至高的產量 |
| 以有意義的中點為中心的數值 | 發散漸變：從中性中心向兩個方向延伸 | 低於或高於零的變化 |

## 設定圖表樣式，提升可讀性

圖表若難以閱讀，便沒有意義。選擇合適的尺寸，確保標籤清晰可讀。如果類別變數有許多較長的標籤，例如州名，可使用橫向長條圖，或將圖表分成較小的面板。

為座標軸加上標籤，並在有需要時提供圖例，也可加入工具提示，讓資料更易理解。

如果標籤較長，可嘗試先換行，再旋轉標籤。 [Matplotlib 的 3D 工具組](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) 可以繪製三維資料，但透視效果可能遮擋資料點並扭曲比較結果。除非第三個維度能回答你的問題，否則建議使用二維視圖或小型面板。

![3D 圖表](../../../../translated_images/zh-MO/3d.0cec12bcc60f0ce7.webp)

## 動畫與 3D 圖表呈現

動畫有助讀者了解變化過程，但亦可能分散注意力，或令比較結果更難記住。設計動畫圖表時，請提供暫停控制、尊重減少動態效果的偏好，並提供靜態摘要。

一個歷史例子是《衛報》的 *Bussed Out*, 該報道結合互動地圖、圖表和可捲動文章，探討將無家可歸者遷往美國各地的計劃。請將此視為敘事方式的例子，而非現時程式庫設定指南。

![巴士運送](../../../../translated_images/zh-MO/busing.7b9e3b41cd4b981c.webp)

> 《Bussed Out：美國如何遷移無家可歸者》，來自 [《衛報》](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study)。視覺化由 Nadieh Bremer 和 Shirley Wu 製作

本課未能深入教授這些強大的視覺化程式庫，不妨在 Vue.js 應用程式中使用程式庫試玩 D3，將小說《危險關係》製作成動畫社交網絡視覺化。

> *《危險關係》* (1782)（1782 年）由 Choderlos de Laclos 所著，是一部 <strong>書信體小說</strong>: 以書信形式講述的故事。角色包括瓦爾蒙子爵和梅爾特伊侯爵夫人。將寄件者和收件者繪製成圖表，可讓你探索人物之間的通信關係，但不要把圖表視為故事的完整呈現。

你將使用以下工具完成一個網頁應用程式： [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network)、D3 及 Vue 的相容性建置版本。一個 <strong>節點</strong> 代表一個角色；一條 <strong>連結</strong>, 或邊，代表一封信件。力導向模擬會移動節點，形成易讀的排列。拖曳節點會改變其位置，不會改動底層的通信資料。距離是排版上的選擇，並非友誼或重要程度的衡量。

本練習保留較舊的圖表元件，並非將它當作 Vue 3 原生實作來介紹。請使用專案中已簽入的相依項目，不要以外部教學中的版本取代。動畫視圖未提供完整的無障礙替代方案：若要改作他用，請加入寄件者與收件者資料表及文字摘要。

![《危險關係》](../../../../translated_images/zh-MO/liaisons.7b440b28f6d07ea4.webp)

## 專案：使用 D3.js 製作網絡圖

> 本課資料夾內附有一個 `solution` 資料夾，可供參考已完成的專案。

1. 請按照起始資料夾根目錄中的 README.md 檔案所列指示操作。安裝專案相依項目之前，請確保電腦已安裝並可執行 NPM 和 Node.js。

2. 開啟 `starter/src` 資料夾。你會看到一個 `assets` 資料夾，內有一個 .json 檔案，列出小說中的所有信件，並附有編號及「收件者」和「寄件者」標註。

3. 完成 `components/Nodes.vue` 中的程式碼以啟用視覺化。尋找名為 `createLinks()` 的方法，並加入以下程式碼。

建立每個角色名稱與其節點 ID 的對照表，然後為每封信件建立一條連結。名稱必須完全一致：資料集一律使用 `Cécile Volanges`，包括第 1 封信 (其來源拼寫為 `Cécile de Volanges`)。建立邊之前，請檢查兩端的節點；若名稱未知，切勿以節點零代替，也不要沿用前一封信的端點。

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

`Map.has` 可用來區分未知名稱與有效 ID `0`。使用 `this.links` 亦可避免重建圖表時產生重複邊。參考解答將此演算法抽取至 `src/graph.mjs` ，讓你無需使用瀏覽器即可進行測試。請在本課目錄中執行 `node --test tests/graph.test.mjs`：兩個資料集都應產生 176 條正確識別的連結，涵蓋 15 個角色。同一角色之間的重複信件仍各自保留為獨立邊。

如需了解 JavaScript 陣列和瀏覽器事件的補充背景，請參閱 Microsoft 的 [初學者網頁開發](https://github.com/microsoft/Web-Dev-For-Beginners)。此內容是視覺化練習的補充，而非替代。

在起始資料夾中執行 `npm run serve` 並檢視圖表。在解讀網絡之前，先將幾條連結與信件紀錄進行比較。

## 🚀 挑戰

瀏覽網絡，找出誤導性的視覺化。作者如何誤導使用者？這是有意為之嗎？試着修正這些視覺化，呈現正確的樣貌。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## 複習與自學

以下是一些探討誤導性資料視覺化的文章：

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

探索這些歷史資產和文物的視覺化：

https://handbook.pubpub.org/

閱讀這篇文章，了解動畫如何提升視覺化效果：

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## 作業

[製作你自己的自訂視覺化](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->