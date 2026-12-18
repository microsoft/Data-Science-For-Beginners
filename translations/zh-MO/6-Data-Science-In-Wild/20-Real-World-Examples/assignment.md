# 探索 Planetary Computer 資料集

## 指引

使用公開的 [目錄](https://planetarycomputer.microsoft.com/catalog) 及
[探索器](https://planetarycomputer.microsoft.com/explore) 調查一個
簡單且可重現的可持續發展示例。此核心活動無須 Azure 訂閱、帳戶、
應用程式或受管理的 Hub。

1. 閱讀 [探索器指南](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   以及資料集的描述、授權、提供者、單位和解析度。
2. 選擇 [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   或另一個有文件記錄的資料集。若要進行範圍有限的示例，請使用西雅圖
   區域 (經度 -122.4 至 -122.2；緯度 47.5 至 47.7) 以及 2023 年 7 月。
3. 先轉譯單一影像，再擴大查詢範圍。記錄資料集/項目 ID、
   邊界框、日期及所選波段/色階和存取日期。請勿
   下載整個資料集。
4. 附上一張螢幕截圖，以及對相同可見證據的文字描述。
   請區分你的觀察與需要更多資料驗證的假設。

### 公開中繼資料替代方案

以下標準程式庫 Python 範例最多讀取一頁，其中包含一個
項目。此範例需要網際網絡連線，但無須登入或付費運算。它不會下載
衛星柵格資料，也不能證明探索器曾轉譯這些資料。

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

此查詢傳回 `LC08_L2SP_046027_20230731_02_T1` 筆結果；於 2026 年 12 月 11 日審閱期間
查詢目錄的排序或內容可能有所變動；請記錄實際取得的項目，
而不要強制指定該 ID。影像的覆蓋範圍可能超出所要求的邊界框。中繼資料描述的是一次觀測，並非
環境結論。
—

開啟傳回的 HTTPS 預覽連結，即可檢視該單一影像，而無須下載
其全解析度柵格波段。審閱期間曾擷取並目視檢查此範例的 1.24 MB PNG：它顯示水域、已開發區域、植被、
山脈及零散的明亮雲層
以及/積雪。這些觀察並不能證明
土地利用有所變化，亦不能證明氣候趨勢。請記錄所選的紅色/、綠色/、藍色波段，以及
傳回連結中的色彩設定；互動式探索器的驗收仍須另行檢查。
—

### 離線替代方案

若服務、瀏覽器或網絡無法使用，請採用這張附帶的歷史
探索器示意圖。請標示為 **歷史示意圖，而非新近查詢結果**.
只描述可見內容；將未知的資料集/日期/及波段詳情標示為
未知，並說明需要查證哪些資料。你仍可回答相同的五條
問題，但不得聲稱取得了新的環境測量結果，或完成了對目前介面的
驗證。

![用於離線評析的歷史 Planetary Computer 探索器介面](../../../../translated_images/zh-MO/planetary-computer-explorer.c1e95a9b053167d6.webp)

## 你的任務

回答以下全部五條問題：

1. 資料集有哪些特徵、單位及空間/與時間涵蓋範圍？
2. 此視覺化支援哪些觀察？哪些仍屬假設？
3. 這些觀察可以如何協助探討可持續發展問題？
4. 解析度、雲層、抽樣、日期範圍或轉譯方式會帶來哪些限制？
5. 哪種替代視覺化會有所幫助？它需要哪些額外資料？

## 可選延伸活動

使用資料集有文件記錄的範例筆記本，並在 <strong>你的本機電腦</strong> 上
探索一個小型子集並建立替代視覺化。請先閱讀其
相依項目、下載大小及授權規定。已簽署的資產 URL
可能會過期；請使用有文件記錄的 Planetary Computer 簽署工作流程，而不要
公開權杖。此作業不要求，也不授權使用雲端處理。
—

## 評分標準

| 優秀 | 合格 | 有待改進 |
| --- | --- | --- |
| 回答全部五條問題；記錄可重現的查詢/及轉譯選項，或清楚標示為離線替代方案；註明授權/及提供者；區分觀察、不確定性與可持續發展假設；並提供文字替代說明。 | 回答全部五條問題並列出資料來源及部分限制，但可重現性或詮釋仍需更詳細說明。 | 遺漏問題或來源註明；將歷史影像當作新證據；或作出視覺化內容無法支持的結論。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->