# 探索 Planetary Computer 資料集

## 指示

使用公開的 [Catalog](https://planetarycomputer.microsoft.com/catalog) 和
[Explorer](https://planetarycomputer.microsoft.com/explore) 調查一個
小型、可重現的可持續發展示例。這項核心活動毋須 Azure 訂閱、帳戶、
應用程式或受管理的 Hub。

1. 閱讀 [Explorer 指南](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   以及集合的說明、授權、提供者、單位和解像度。
2. 選擇 [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   或另一個有文件記錄的集合。要進行範圍有限的示例，請使用西雅圖
   範圍： (經度 -122.4 至 -122.2；緯度 47.5 至 47.7) 以及 2023 年 7 月。
3. 先呈現單一場景，再擴大查詢範圍。記錄集合/項目 ID、
   邊界框、日期、所選波段/色彩比例和存取日期。不要
   下載整個集合。
4. 附上螢幕截圖，以及對相同可見證據的文字描述。
   區分你的觀察與需要更多資料才能驗證的假設。

### 公開中繼資料替代方案

以下標準程式庫 Python 範例最多讀取一頁，當中只有一個
項目。它需要網絡連線，但毋須登入或付費運算。它不會下載
衛星光柵資料，也不能證明 Explorer 曾呈現這些資料。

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

此查詢傳回了 `LC08_L2SP_046027_20230731_02_T1` 在 2026 年 12 月 11 日檢視時
的結果。Catalog 的排序或內容可能會變更；請記錄實際收到的項目，
而不要強行指定該 ID。場景的覆蓋範圍可能超出所要求的
邊界框。中繼資料描述的是觀測結果，而非環境方面的
結論。

開啟傳回的 HTTPS 預覽連結，即可查看該場景，而毋須下載
全解像度的光柵波段。檢視期間已擷取並目視檢查範例中的 1.24 MB PNG：
圖中顯示水域、已開發地區、植被、
山脈和零散的明亮雲層/及積雪。這些觀察並不能證明
土地使用變化或氣候趨勢。請記錄傳回連結中所選的紅色/綠色/藍色波段及
色彩設定；互動式 Explorer 的驗收仍須另行檢查。
。

### 離線備用方案

如果服務、瀏覽器或網絡無法使用，請採用這張隨附的歷史版本
Explorer 示意圖。請標示為 **歷史示意圖，而非即時查詢結果**.
只描述可見內容；將未知的集合、/日期、/波段詳細資料標示為未知，並說明你需要核實哪些資訊。你可以回答相同的五條
問題，但不得聲稱這是新的環境測量結果，亦不得聲稱已
驗證目前的使用者介面。
。

![離線評論所用的歷史 Planetary Computer Explorer 介面](../../../../translated_images/zh-HK/planetary-computer-explorer.c1e95a9b053167d6.webp)

## 你的任務

回答全部五條問題：

1. 資料集涵蓋哪些特徵、單位、空間及/時間範圍？
2. 這個視覺化呈現支持哪些觀察？哪些仍屬假設？
3. 這些觀察如何有助探討可持續發展問題？
4. 解像度、雲層、取樣、日期範圍或呈現方式會帶來哪些限制？
5. 哪種替代視覺化會有幫助？它需要哪些額外資料？

## 可選延伸活動

使用該集合有文件記錄的範例筆記本，並在 <strong>你的本機電腦</strong> 上
探索一小部分資料，並製作替代視覺化。請先閱讀其
相依項目、下載大小和授權要求。已簽署的資產 URL
可能會過期；請使用有文件記錄的 Planetary Computer 簽署流程，而不要
公開權杖。本作業不需要雲端處理，亦未獲授權進行
雲端處理。

## 評分準則

| 優秀 | 達標 | 有待改進 |
| --- | --- | --- |
| 回答全部五條問題；記錄可重現的查詢/呈現方式選擇，或清楚標示離線備用方案；引用授權/和提供者；區分觀察、不確定性及可持續發展假設；提供文字替代內容。 | 回答全部五條問題，並附上來源和部分限制，但可重現性或詮釋仍欠詳細。 | 遺漏問題或來源標註，把歷史影像當作新證據，或提出視覺化結果並不支持的結論。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->