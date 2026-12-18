# 製作有意義的視覺化圖表

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-HK/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| 有意義的視覺化圖表 - _Sketchnote 繪者： [@nitya](https://twitter.com/nitya)_ |

> 「只要你對數據嚴刑逼供，數據就甚麼都會招認」—— [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

數據科學家的基本技能之一，是能夠製作有意義的數據視覺化圖表，幫助解答你可能遇到的問題。在將數據視覺化之前，你需要確保數據已經清理和準備妥當，就如之前的課堂所做的一樣。之後，你便可以開始決定如何以最佳方式呈現數據。

本課將回顧：

1. 如何選擇合適的圖表類型
2. 如何避免使用誤導性的圖表
3. 如何運用色彩
4. 如何設計圖表，令其更易閱讀
5. 動畫或 3D 何時有幫助，以及何時會遮蔽數據
6. 如何製作富創意的視覺化圖表

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## 選擇合適的圖表類型

在之前的課堂中，你試過使用 Matplotlib 和 Seaborn 製作各種有趣的數據視覺化圖表。一般而言，你可以參考下表，為你提出的問題選擇 [合適的圖表類型](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) ：

| 你的需要：               | 建議使用：                 |
| -------------------------- | ------------------------------- |
| 展示數據隨時間的趨勢 | 折線圖                            |
| 比較類別         | 以零為基線的長條圖        |
| 比較總數與部分   | 長條圖、堆疊長條圖                |
| 展示關係         | 散佈圖；使用分面比較不同群組 |
| 展示分佈         | 直方圖、箱形圖、小提琴圖          |
| 展示比例           | 長條圖；如果一個整體只有少數部分，可使用圓形圖、環形圖或華夫餅圖 |

> ✅ 繪圖前先將數字文字轉換成數字，並檢查單位和缺失值。只有在連接觀測值有意義時才使用折線，例如時間序列；類別名稱並不會自動構成連續刻度。

## 避免誤導

即使數據科學家小心選擇適合數據的圖表，仍有很多方法可以展示數據，以證明某個觀點，而往往要以削弱數據本身的可信度為代價。誤導性圖表和資訊圖表的例子多不勝數!

[![Alberto Cairo 著《How Charts Lie》](../../../../translated_images/zh-HK/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 點擊上方圖片，觀看一場探討誤導性圖表的研討會演講

這張圖表反轉了 X 軸，按日期呈現與事實相反的趨勢：

![錯誤圖表 1](../../../../translated_images/zh-HK/bad-chart-1.93130f495b748bed.webp)

[這張圖表](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) 更具誤導性，因為讀者的視線會被引向右方，從而得出 COVID 病例數隨時間在各縣逐漸下降的結論。事實上，仔細查看日期便會發現，日期被重新排列，營造出這種誤導性的下降趨勢。

![錯誤圖表 2](../../../../translated_images/zh-HK/bad-chart-2.c20e36dd4e6f617c.webp)

這個例子運用了色彩和反轉的垂直軸：死亡人數較多的地方反而顯示在圖表較下方，令人誤以為數字正在下降。圖表上某項法例的實施時間，本身並不能證明該法例導致了變化：

![錯誤圖表 3](../../../../translated_images/zh-HK/bad-chart-3.6865d0afac4108d7.webp)

這張古怪的圖表展示了比例如何被操弄，效果令人啼笑皆非：

![錯誤圖表 4](../../../../translated_images/zh-HK/bad-chart-4.68cfdf4011b45447.webp)

虛假 <strong>相關性</strong> 是表面上的統計關聯，並不能證明存在有意義的因果關係。 [《Spurious Correlations》](https://tylervigen.com/spurious-correlations) 以互不相關的時間序列說明這一點，例如離婚率與人造牛油消耗量。Reddit 上亦有一個群組收集 [具誤導性或令人混淆的圖表](https://www.reddit.com/r/dataisugly/top/?t=all).

了解讀者的視線多容易被誤導性圖表欺騙，十分重要。即使數據科學家的出發點是好的，選錯圖表類型也可能造成誤導，例如用圓形圖展示太多類別。

## 色彩

上方的「Florida gun violence」圖表展示了色彩如何為圖表增添一層含義，尤其是那些並非使用 Matplotlib 和 Seaborn 等繪圖程式庫製作的圖表；這些程式庫內置了多種經過審核的色彩程式庫和調色盤。如果你要手動製作圖表，不妨花點時間了解 [色彩理論](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ 不要只依賴色彩。加入直接標籤、可區分的標記形狀或線條樣式、足夠的對比度，以及文字摘要或數據表。工具提示應作補充，不應取代無須懸停即可取得的資訊。

色彩含義會因文化和情境而異；紅色不一定代表危險，綠色也不一定代表成功。請用標籤說明色彩所代表的意義，不要期望讀者自行推斷。

按照變數類型選擇調色盤：

| 變數 | 調色盤 | 例子 |
| --- | --- | --- |
| 無序類別 | 使用不同顏色，不暗示任何排序 | 鳥類品種 |
| 有序數值 | 漸進式：明確由淺至深 | 由低至高的產量 |
| 以有意義的中點為中心的數值 | 發散式：由中性中心向兩個方向延伸 | 低於或高於零的變化 |

## 為圖表加入易讀的樣式

如果圖表難以閱讀，便沒有意義。選擇合適的大小，確保標籤清晰易讀。如果類別變數包含很多較長的標籤，例如州份名稱，可使用橫向長條圖，或將圖表拆分成較小的區塊。

為座標軸加上標籤，必要時加入圖例，並提供工具提示，讓數據更容易理解。

如果標籤太長，可先嘗試換行，再旋轉標籤。 [Matplotlib 的 3D 工具組](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) 可以繪製三維數據，但透視效果可能遮住資料點並扭曲比較結果。除非第三個維度能解答你的問題，否則建議使用二維視圖或多個小圖。

![3D 圖表](../../../../translated_images/zh-HK/3d.0cec12bcc60f0ce7.webp)

## 動畫和 3D 圖表顯示

動畫可以幫助讀者追蹤變化過程，但也可能令人分心，或令比較結果更難記住。設計動畫圖表時，請提供暫停控制、尊重使用者減少動態效果的偏好，並提供靜態摘要。

一個歷史例子是《The Guardian》的 *Bussed Out*, ，它結合互動地圖和圖表，以及一篇隨捲動而閱讀的文章，探討將無家可歸人士遷往美國各地的計劃。請將此視為敘事範例，而非現時程式庫設定指南。

![巴士遷送](../../../../translated_images/zh-HK/busing.7b9e3b41cd4b981c.webp)

> 《Bussed Out: How America Moves its Homeless》，來自 [《The Guardian》](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study)。視覺化圖表由 Nadieh Bremer 和 Shirley Wu 製作

本課不足以深入教授這些功能強大的視覺化程式庫；你可以在 Vue.js 應用程式中使用程式庫試用 D3，將小說《Dangerous Liaisons》呈現為動畫社交網絡。

> *《Les Liaisons Dangereuses》* (1782)是 Choderlos de Laclos 於 1782 年創作的 <strong>書信體小說</strong>: ，以書信形式講述故事。角色包括 Valmont 子爵和 Merteuil 侯爵夫人。將寄件者和收件者繪製成圖表，可以讓你探索人物之間的通信關係，但不要將圖表視為故事的完整呈現。

你將使用以下工具完成一個網頁應用程式： [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network)、D3 和 Vue 的相容版本。當中的 <strong>節點</strong> 代表一個角色； <strong>連結</strong>, 或邊則代表一封信。力導向模擬會移動節點，形成易讀的版面。拖曳節點只會改變其位置，不會改變通信數據。節點之間的距離是版面配置的選擇，並非友誼或重要性的度量。

這個較舊的圖表元件保留作本練習之用，並非原生 Vue 3 實作。請使用專案中已鎖定的相依套件，不要改用外部教學提供的版本。動畫視圖並未提供完整的無障礙替代方案：如要改作他用，請加入寄件者與收件者表格及文字摘要。

![liaisons](../../../../translated_images/zh-HK/liaisons.7b440b28f6d07ea4.webp)

## 專案：使用 D3.js 製作網絡圖表

> 本課的資料夾內包含一個 `solution` 資料夾，你可以在其中找到已完成的專案以供參考。

1. 按照起始資料夾根目錄中 README.md 檔案的指示操作。在安裝專案的相依套件之前，請確保你的電腦已安裝並正在執行 NPM 和 Node.js。

2. 開啟 `starter/src` 資料夾。你會找到一個 `assets` 資料夾，內有一個 .json 檔案，列出小說中的所有信件，並為信件編號及標註「to」和「from」。

3. 完成 `components/Nodes.vue` 中的程式碼，以啟用視覺化圖表。找出名為 `createLinks()` 的方法，並加入以下程式碼。

建立角色名稱至節點 ID 的查找表，然後為每封信建立一條連結。名稱必須完全相符：資料集一律使用 `Cécile Volanges`，包括第 1 封信中的拼法 (是 `Cécile de Volanges`)。建立邊之前，請檢查兩端點；如果名稱不存在，切勿以節點零代替，亦不可沿用上一封信的端點。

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

`Map.has` 可用來區分未知名稱和有效 ID `0`。使用 `this.links` 取代亦可避免重建圖表時產生重複邊。參考解答將這個演算法抽取到 `src/graph.mjs` ，因此無須瀏覽器也能進行測試。在本課目錄中執行 `node --test tests/graph.test.mjs`：兩個資料集都必須產生 176 條可正確識別的連結，涵蓋 15 個角色。同一對角色之間的多封信仍應各自保留為獨立邊。

如想了解 JavaScript 陣列和瀏覽器事件的背景，可參閱 Microsoft 的 [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners)。這是視覺化練習的補充資料，不能取代練習本身。

從起始資料夾執行 `npm run serve` 並查看圖表。解讀網絡之前，先將幾條連結與信件紀錄互相比對。

## 🚀 挑戰

瀏覽互聯網，找出具誤導性的視覺化圖表。作者如何誤導讀者？這是有意為之嗎？試試修正這些圖表，展示它們應有的樣子。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## 複習及自學

以下文章探討具誤導性的數據視覺化，值得一讀：

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

探索以下有關歷史資產和文物的視覺化圖表：

https://handbook.pubpub.org/

閱讀這篇文章，了解動畫如何令視覺化圖表更出色：

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## 作業

[製作自己的自訂視覺化圖表](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->