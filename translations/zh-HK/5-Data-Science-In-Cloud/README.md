# 雲端數據科學

![雲端圖片](../../../translated_images/zh-HK/cloud-picture.f5526de3c6c6387b.webp)

> 照片由 [Jelleke Vanooteghem 拍攝](https://unsplash.com/@ilumire) 來自 [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

當數據或訓練工作負載超出手提電腦的負荷時，雲端資源便可派上用場。
這三課會介紹雲端，然後探討傳統表格式
分類，並使用 Azure Machine Learning Studio 和受支援的 Python SDK
v2 (`azure-ai-ml`)。這個歷史悠久的心臟衰竭數據集記錄了 **死亡情況，發生於
心臟衰竭患者的隨訪期間**, ，而非心臟病發作或
心臟衰竭的發病。這是教育示例，並非臨床決策工具。

兩種路徑都採用相同的資料/結構描述合約，並可選擇受管理的 HTTPS 部署。
本機準備及 SDK 物件檢查毋須 Azure 帳戶。實際訓練
和部署則需要明確的工作區、權限、配額及預算
批准；這些內容 <strong>尚未</strong> 經離線檢查驗證。

![專案結構描述](../../../translated_images/zh-HK/project-schema.420e56d495624541.webp)

## 主題

1. [為何使用雲端進行數據科學？](17-Introduction/README.md)
2. [雲端數據科學：「低程式碼/／無程式碼」方式 ](18-Low-Code/README.md)
3. [雲端數據科學：「Azure ML SDK」方式 ](19-Azure/README.md)

## 可選的延伸學習

Microsoft 的 [生成式 AI 入門](https://github.com/microsoft/generative-ai-for-beginners)
會探討如何構建生成式 AI 應用程式。這是獨立的可選學習
路徑，並非本模組中使用 Azure Machine Learning Studio 和 SDK v2 進行傳統表格式機器學習的先修課程，亦不能取代該內容
。

## 鳴謝

這些課程由以下作者帶着 ☁️ 和 💕 編寫： [Maud Levy](https://twitter.com/maudstweets) 和 [Tiffany Souterre](https://twitter.com/TiffanySouterre)

雲端示例使用 [UCI 心臟衰竭臨床紀錄數據集](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
，該數據集以 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
授權。第 19 課列明兩個雲端
課程所用的確切來源檔案及校驗碼。該數據集亦有一個 [由 Larxel 分享的 Kaggle 鏡像](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
；請勿未經說明便以鏡像中的數據取代經核實的來源數據。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->