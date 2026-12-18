# 製作有意義的視覺化

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/zh-TW/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| 有意義的視覺化－ _由以下作者繪製的筆記 [@nitya](https://twitter.com/nitya)_ |

> 「只要把資料折磨得夠久，它什麼都會招認」—— [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

資料科學家的基本技能之一，是能夠製作有意義的資料視覺化，協助回答你可能提出的問題。在將資料視覺化之前，你需要先確認資料已經清理並備妥，就像你在先前的課程中所做的一樣。接著，你就可以開始決定如何以最佳方式呈現資料。

在本課程中，你將複習：

1. 如何選擇合適的圖表類型
2. 如何避免誤導性的圖表
3. 如何運用色彩
4. 如何設計圖表樣式以提升可讀性
5. 動畫或 3D 何時有幫助，何時會模糊資料
6. 如何製作創意視覺化

## [課前測驗](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## 選擇合適的圖表類型

在先前的課程中，你曾使用 Matplotlib 和 Seaborn 製作各種有趣的資料視覺化圖表。一般來說，你可以透過下表，根據所要回答的問題，選擇 [合適的圖表類型](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) ：

| 你的需求：               | 建議使用：                 |
| -------------------------- | ------------------------------- |
| 呈現隨時間變化的資料趨勢 | 折線圖                            |
| 比較類別         | 以零為基準線的長條圖        |
| 比較總量與部分   | 長條圖、堆疊長條圖                |
| 呈現關聯         | 散佈圖；使用分面比較不同群組 |
| 呈現分布         | 直方圖、盒鬚圖、小提琴圖          |
| 呈現比例           | 長條圖；若整體中只有少數幾個部分，可使用圓餅圖、環圈圖或華夫圖 |

> ✅ 繪圖前，先將數值文字轉換為數字，並檢查單位與缺失值。只有在連接觀測值具有意義時才使用折線，例如時間序列；類別名稱並不會自動構成連續尺度。

## 避免誤導

即使資料科學家謹慎地為資料選擇合適的圖表，仍有許多方式能以特定方式呈現資料來證明某個論點，而往往會犧牲資料本身的可信度。誤導性的圖表和資訊圖表有很多例子!

[![Alberto Cairo 的《圖表如何說謊》](../../../../translated_images/zh-TW/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 點擊上方圖片，觀看一場探討誤導性圖表的研討會演講

這張圖依日期反轉 X 軸，呈現出與事實相反的結果：

![不佳的圖表 1](../../../../translated_images/zh-TW/bad-chart-1.93130f495b748bed.webp)

[這張圖表](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) 更具誤導性，因為視線會被引導至右方，讓人以為各郡的 COVID 病例數隨時間下降。事實上，仔細查看日期就會發現，日期遭到重新排列，製造出這種誤導性的下降趨勢。

![不佳的圖表 2](../../../../translated_images/zh-TW/bad-chart-2.c20e36dd4e6f617c.webp)

這個例子運用了色彩和反轉的垂直軸：死亡人數越多，反而顯示在頁面越下方。這會讓上升看起來像是下降。圖表上標示法律通過的時間，本身並不能證明該法律造成了變化：

![不佳的圖表 3](../../../../translated_images/zh-TW/bad-chart-3.6865d0afac4108d7.webp)

這張奇特的圖表展示了比例如何被操弄，效果令人啼笑皆非：

![不佳的圖表 4](../../../../translated_images/zh-TW/bad-chart-4.68cfdf4011b45447.webp)

所謂 <strong>虛假相關</strong> 是指表面上存在統計關聯，但並不能證明兩者具有實質的因果關係。 [《虛假相關》](https://tylervigen.com/spurious-correlations) 以離婚率和人造奶油消費量等互不相關的時間序列說明了這一點。Reddit 上也有一個群組專門蒐集 [容易誤導或令人困惑的圖表](https://www.reddit.com/r/dataisugly/top/?t=all).

了解視覺如何輕易受到誤導性圖表欺騙，非常重要。即使資料科學家的本意良善，選錯圖表類型也可能造成誤導，例如用圓餅圖呈現過多類別。

## 色彩

在上方的「佛羅里達州槍枝暴力」圖表中，你已看到色彩如何為圖表增添另一層意義，特別是那些並非使用 Matplotlib 和 Seaborn 等繪圖程式庫製作的圖表；這些程式庫提供多種經過審慎挑選的色彩程式庫與調色盤。如果你要手動製作圖表，不妨稍微研究一下 [色彩理論](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ 不要只依賴色彩。請加上直接標籤、容易區分的標記形狀或線條樣式、足夠的對比，以及文字摘要或資料表。工具提示應作為補充，而非取代無須滑鼠懸停即可取得的資訊。

色彩的意義會因文化和情境而異；紅色不一定代表危險，綠色也不一定代表成功。請用標籤說明色彩對應的意義，不要預期讀者能自行推斷。

請根據變數類型選擇調色盤：

| 變數 | 調色盤 | 範例 |
| --- | --- | --- |
| 無序類別 | 使用不同色彩，不暗示排序 | 鳥類物種 |
| 有序數值 | 連續色階：明確呈現由淺至深的漸變 | 從低到高的產量 |
| 以有意義的中點為中心的數值 | 發散色階：從中性的中心向兩個方向延伸 | 低於或高於零的變化 |

## 調整圖表樣式以提升可讀性

如果圖表難以閱讀，就談不上有意義。請選擇適當的尺寸，讓標籤清晰易讀。如果類別變數包含許多較長的標籤，例如州名，請使用橫向長條圖，或將圖表拆分成較小的面板。

為座標軸加上標籤，視需要提供圖例，並加入工具提示，讓資料更容易理解。

如果標籤太長，可以試著先將文字換行，再旋轉標籤。 [Matplotlib 的 3D 工具組](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) 可以繪製三維資料，但透視效果可能會遮住資料點並扭曲比較結果。除非第三個維度能回答你的問題，否則建議使用二維視圖或多個小型面板。

![3D 圖表](../../../../translated_images/zh-TW/3d.0cec12bcc60f0ce7.webp)

## 動畫與 3D 圖表呈現

動畫可以協助讀者理解變化過程，但也可能造成干擾，或讓比較結果更難記住。設計動畫圖表時，請提供暫停控制項、尊重使用者減少動態效果的偏好，並提供靜態摘要。

一個歷史案例是《衛報》的 <em>流離失所</em>, 它結合互動式地圖和圖表，以及可隨頁面捲動的文章，探討美國各地將無家者遷移安置的計畫。請將此視為敘事範例，而非目前程式庫設定方式的指南。

![巴士遷送](../../../../translated_images/zh-TW/busing.7b9e3b41cd4b981c.webp)

> 《流離失所：美國如何遷送無家者》，出自 [《衛報》](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study)。視覺化由 Nadieh Bremer 與 Shirley Wu 製作

本課程無法深入講解這些強大的視覺化程式庫，不過你可以在 Vue.js 應用程式中搭配程式庫試用 D3，將小說《危險關係》呈現為動態社交網路。

> <em>危險關係</em> (1782)，由 Choderlos de Laclos 所著，是一部 <strong>書信體小說</strong>: 以書信呈現的故事。書中角色包括瓦爾蒙子爵和梅爾特伊侯爵夫人。將寄件者與收件者映射起來，可以讓你探索誰和誰通信，而不會把圖表誤當成完整的故事呈現。

你將使用以下工具完成一個網頁應用程式： [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network)、D3 和 Vue 的相容性版本。 <strong>節點</strong> 代表一個角色； <strong>連結</strong>, 或稱邊，代表一封信件。力導向模擬會移動節點，產生易讀的版面配置。拖曳節點會改變其位置，不會變更底層的通信資料。距離是版面配置的選擇，並非友誼或重要性的衡量方式。

此練習保留了較舊的圖表元件，並非將其呈現為原生 Vue 3 實作。請使用專案中已指定的相依套件，不要以外部教學中的版本取代。動態視圖並未提供完整的無障礙替代方案：若要改作他用，請加入寄件者與收件者資料表及文字摘要。

![危險關係](../../../../translated_images/zh-TW/liaisons.7b440b28f6d07ea4.webp)

## 專案：使用 D3.js 製作網路圖表

> 本課程資料夾中包含一個 `solution` 資料夾，你可以在裡面找到完成的專案，供你參考。

1. 請依照起始資料夾根目錄中 README.md 檔案的指示操作。安裝專案的相依套件前，請確認你的電腦已安裝並可執行 NPM 和 Node.js。

2. 開啟 `starter/src` 資料夾。你會在裡面找到一個 `assets` 資料夾，其中有一個 .json 檔案，包含小說中的所有信件，並以數字編號且標註「to」和「from」。

3. 完成 `components/Nodes.vue` 中的程式碼，啟用視覺化。找到名為 `createLinks()` 的方法，並加入以下程式碼。

建立一個從每個角色姓名對應至其節點 ID 的查找表，然後為每封信建立一條連結。姓名必須完全相符：資料集一律使用 `Cécile Volanges`，包括第 1 封信中的 (來源拼法為 `Cécile de Volanges`)。建立邊之前，請檢查兩個端點；若姓名無法辨識，絕不可改用節點 0，也不可沿用前一封信的端點。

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

`Map.has` 可用來區分無法辨識的姓名與有效 ID `0`。改用 `this.links` 也能避免重新建立圖表時產生重複的邊。參考解答將此演算法抽取到 `src/graph.mjs` ，因此無須使用瀏覽器即可進行測試。請在本課程目錄中執行 `node --test tests/graph.test.mjs`：兩個資料集都必須產生 176 條正確識別的連結，涵蓋 15 個角色。同一對角色之間的多封信仍會保留為不同的邊。

若想了解 JavaScript 陣列和瀏覽器事件的延伸背景，請參閱 Microsoft 的 [初學者網頁開發](https://github.com/microsoft/Web-Dev-For-Beginners)。這是視覺化練習的補充資料，不能取代練習本身。

執行 `npm run serve` （位於起始資料夾中），並檢視圖表。在解讀網路圖之前，請先將幾條連結與信件紀錄互相比對。

## 🚀 挑戰

上網探索誤導性的視覺化。作者如何誤導使用者？這是有意為之的嗎？試著修正這些視覺化，呈現它們應有的樣貌。

## [課後測驗](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## 複習與自學

以下是一些探討誤導性資料視覺化的文章：

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

探索這些呈現歷史資產與文物的視覺化：

https://handbook.pubpub.org/

閱讀這篇文章，了解動畫如何強化你的視覺化：

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## 作業

[建立你自己的自訂視覺化](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->