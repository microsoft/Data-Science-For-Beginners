# 探索 Planetary Computer 資料集

## 操作說明

使用公開的 [Catalog](https://planetarycomputer.microsoft.com/catalog) 和
[Explorer](https://planetarycomputer.microsoft.com/explore) 來探究一個
小型、可重現的永續發展示例。此核心活動不需要 Azure 訂閱、帳戶
應用程式或受管理的 Hub。

1. 閱讀 [Explorer 指南](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   以及某個資料集的說明、授權、提供者、單位和解析度。
2. 選擇 [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   或其他有文件說明的資料集。若要進行範圍有限的示例，請使用西雅圖
   區域 (經度 -122.4 至 -122.2；緯度 47.5 至 47.7) 以及 2023 年 7 月。
3. 在擴大查詢範圍前，先呈現單一場景。記錄資料集/項目 ID，
   邊界框、日期、所選波段/色階和存取日期。請勿
   下載整個資料集。
4. 附上螢幕截圖，以及對相同可見證據的文字描述。
   請區分觀察結果與需要更多資料才能驗證的假設。

### 公開中繼資料替代方案

以下標準函式庫 Python 範例最多讀取一頁，其中包含一個
項目。此範例需要網際網路，但不需要登入或付費運算。它不會下載
衛星光柵資料，也無法證明 Explorer 曾呈現這些資料。

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

parameters = urlencode({
    "collections": "landsat-c2-l2",
    "bbox": "-122.4,47.5,-122.2,47.7",
    "datetime": "2023-07-01T00:00:00Z/2023-07-31T23:59:59Z",
    "limit": 1,
})
url = "https://planetarycomputer.microsoft.com/api/stac/v1/search?" + parameters
with urlopen(url, timeout=30) as response:
    items = json.load(response)["features"]
for item in items:
    print(item["id"], item["properties"]["datetime"], item["bbox"])
    preview = item["assets"].get("rendered_preview")
    if preview:
        print(preview["href"])
```

此查詢在 `LC08_L2SP_046027_20230731_02_T1` 2026 年 12 月 11 日的審查期間回傳了
。Catalog 的排序或內容可能會變動；請記錄實際收到的項目，
而不要強制指定該 ID。場景的足跡範圍可能超出
要求的邊界框。中繼資料描述的是一項觀測，而非環境
結論。

開啟回傳的 HTTPS 預覽連結，即可檢視該單一場景，無須下載
其全解析度光柵波段。審查期間已擷取並目視檢查範例中的 1.24 MB PNG：
圖中顯示水域、開發區域、植被、
山脈與零星明亮的雲/／積雪。這些觀察並不能證明
土地利用變化或氣候趨勢。請記錄所選的紅色/綠色/藍色波段，以及
回傳連結中的色彩設定；互動式 Explorer 驗收仍是
另一項獨立檢查。

### 離線備案

如果服務、瀏覽器或網路無法使用，請採用此處隨附的歷史
版 Explorer 示意圖。請標示為 **歷史示意圖，而非新的查詢結果**.
僅描述可見內容；將未知的資料集/日期/波段詳細資訊標示為
未知，並說明需要哪些資料才能驗證。你可以回答相同的五個
問題，但不得聲稱取得了新的環境測量結果，也不得聲稱已驗證目前的 UI
狀態。

![離線評論使用的歷史版 Planetary Computer Explorer 介面](../../../../translated_images/zh-TW/planetary-computer-explorer.c1e95a9b053167d6.webp)

## 你的任務

回答以下五個問題：

1. 此資料集有哪些特徵、單位，以及空間和/時間涵蓋範圍？
2. 此視覺化支援哪些觀察結果？哪些仍屬假設？
3. 這些觀察結果如何用於探討永續發展問題？
4. 解析度、雲層、取樣、日期範圍或呈現方式會帶來哪些限制？
5. 哪種替代視覺化會有所幫助？需要哪些額外資料？

## 選擇性延伸活動

使用該資料集有文件說明的範例筆記本，在 <strong>你的本機電腦</strong> 上
探索小部分資料並建立替代視覺化。請先閱讀其
相依性、下載大小和授權要求。已簽署的資產 URL
可能會過期；請使用有文件說明的 Planetary Computer 簽署流程，而不要
公開權杖。此作業不要求雲端處理，也未授權進行
雲端處理。

## 評分標準

| 優異 | 尚可 | 需要改進 |
| --- | --- | --- |
| 回答全部五個問題；記錄可重現的查詢/呈現方式選項，或清楚標示離線備案；註明授權/和提供者；區分觀察結果、不確定性及永續發展假設；提供文字替代內容。 | 回答全部五個問題，並提供來源和部分限制，但可重現性或詮釋仍需更多細節。 | 遺漏問題或出處資訊、將歷史影像當作新證據呈現，或根據視覺化得出缺乏支持的結論。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->