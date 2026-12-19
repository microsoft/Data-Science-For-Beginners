# 雲端資料科學

![雲端圖片](../../../translated_images/zh-MO/cloud-picture.f5526de3c6c6387b.webp)

> 相片由 [Jelleke Vanooteghem](https://unsplash.com/@ilumire) 來自 [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

當資料或訓練工作負載超出手提電腦的處理能力時，雲端資源便能派上用場。
這三個課程會先介紹雲端，然後探索經典的表格資料
分類，並使用 Azure Machine Learning Studio 及其支援的 Python SDK
v2 (`azure-ai-ml`)。這個歷史悠久的心臟衰竭資料集記錄了 **死亡發生於
心臟衰竭患者的跟進期間**, 而非心臟病發作或
心臟衰竭的發病。這是教學示例，並非臨床決策工具。

兩條路徑共用資料/結構描述合約及可選的受管理 HTTPS 部署。
本機準備工作及 SDK 物件檢查毋須 Azure 帳戶。實際訓練
及部署則需要明確的工作區、權限、配額及預算
審批；但這些內容尚 <strong>未</strong> 經離線檢查驗證。

![專案結構描述](../../../translated_images/zh-MO/project-schema.420e56d495624541.webp)

## 主題

1. [為何使用雲端進行資料科學？](17-Introduction/README.md)
2. [雲端資料科學：「低程式碼/免程式碼」方式 ](18-Low-Code/README.md)
3. [雲端資料科學：「Azure ML SDK」方式 ](19-Azure/README.md)

## 可選的延伸學習

Microsoft 的 [生成式 AI 初學者指南](https://github.com/microsoft/generative-ai-for-beginners)
介紹如何構建生成式 AI 應用程式。這是獨立的可選學習
路徑，並非本單元經典表格機器學習課程的先修要求或替代內容；該課程涵蓋
Azure Machine Learning Studio 及 SDK v2。

## 鳴謝

這些課程以 ☁️ 和 💕 撰寫，作者是 [Maud Levy](https://twitter.com/maudstweets) 和 [Tiffany Souterre](https://twitter.com/TiffanySouterre)

雲端示例使用了 [UCI 心臟衰竭臨床紀錄資料集](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
其授權為 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
第 19 課列明兩個雲端課程所使用的確切來源檔案及校驗碼。該資料集亦有一個
Kaggle 鏡像，由 [Larxel 分享](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
請勿擅自以鏡像的檔案內容取代已核對的來源。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->