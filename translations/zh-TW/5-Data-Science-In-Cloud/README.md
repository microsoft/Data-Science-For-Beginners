# 雲端資料科學

![雲端圖片](../../../translated_images/zh-TW/cloud-picture.f5526de3c6c6387b.webp)

> 照片由 [Jelleke Vanooteghem](https://unsplash.com/@ilumire) 拍攝，來源： [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

當資料或訓練工作負載超出筆記型電腦的負荷時，雲端資源就能派上用場。
這三堂課將介紹雲端，接著探討傳統的表格式
分類，並使用 Azure Machine Learning Studio 和支援的 Python SDK
v2 (`azure-ai-ml`)。這份歷史悠久的心臟衰竭資料集記錄了 **心臟衰竭患者在
追蹤期間的死亡情形**, 而非心臟病發作或
心臟衰竭的發生。這是教學範例，並非臨床決策工具。

兩種方式都採用相同的資料/結構描述合約，並可選擇使用受管理的 HTTPS 部署。
本機準備工作和 SDK 物件檢查不需要 Azure 帳戶。即時訓練
和部署則需要明確核准工作區、權限、配額和預算；這些項目
尚未 <strong>經過</strong> 離線檢查驗證。

![專案結構描述](../../../translated_images/zh-TW/project-schema.420e56d495624541.webp)

## 主題

1. [為什麼要使用雲端進行資料科學？](17-Introduction/README.md)
2. [雲端資料科學：「低程式碼/無程式碼」方式 ](18-Low-Code/README.md)
3. [雲端資料科學：「Azure ML SDK」方式 ](19-Azure/README.md)

## 選讀延伸學習

微軟的 [初學者生成式 AI](https://github.com/microsoft/generative-ai-for-beginners)
介紹如何建置生成式 AI 應用程式。這是另一條選修學習
路徑，不是本模組傳統表格式機器學習內容的先修課程或替代方案，
本模組使用 Azure Machine Learning Studio 和 SDK v2。

## 致謝

這些課程由 Maud Levy [Maud Levy](https://twitter.com/maudstweets) 和 [Tiffany Souterre](https://twitter.com/TiffanySouterre)

雲端範例使用 [UCI Heart failure clinical records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
依據 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
第 19 課指出兩堂雲端課程使用的確切來源檔案和檢查碼。此資料集也有一份
由 Larxel 分享的 [Kaggle 鏡像](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
請勿未經確認，就以鏡像中的位元組取代經過檢查的來源。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->