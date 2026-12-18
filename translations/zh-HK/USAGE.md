# 使用指南

本指南提供使用《初學者資料科學》課程的範例和常見工作流程。

## 目錄

- [如何使用本課程](#how-to-use-this-curriculum)
- [學習課程](#working-with-lessons)
- [使用 Jupyter Notebook](#working-with-jupyter-notebooks)
- [使用測驗應用程式](#using-the-quiz-application)
- [常見工作流程](#common-workflows)
- [自學者提示](#tips-for-self-learners)
- [教師提示](#tips-for-teachers)

## 如何使用本課程

本課程設計靈活，可透過多種方式使用：

- <strong>自定進度學習</strong>: 按自己的步調獨立學習各課程
- <strong>課堂教學</strong>: 作為有指導教學的結構化課程使用
- <strong>讀書小組</strong>: 與同學協作學習
- <strong>工作坊形式</strong>: 短期密集學習課程

## 學習課程

每節課均採用一致的結構，以提升學習成效：

### 課程結構

1. <strong>課前測驗</strong>: 測試你已有的知識
2. <strong>圖解筆記</strong> (選修)：重點概念的視覺化摘要
3. <strong>影片</strong> (選修)：補充影片內容
4. <strong>文字課程</strong>: 核心概念和解說
5. **Jupyter Notebook**: 編碼實作練習
6. <strong>作業</strong>: 練習已學內容
7. <strong>課後測驗</strong>: 鞏固你的理解

### 課程範例工作流程

```bash
# 1. Navigate to the lesson directory
cd 1-Introduction/01-defining-data-science

# 2. Read the README.md
# Open README.md in your browser or editor

# 3. Take the pre-lesson quiz
# Click the quiz link in the README

# 4. Open the Jupyter notebook (if available)
jupyter lab

# 5. Complete the exercises in the notebook

# 6. Work on the assignment

# 7. Take the post-lesson quiz
```

## 使用 Jupyter Notebook

### 啟動 Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### 執行 Notebook 儲存格

1. <strong>執行儲存格</strong>: 按下 `Shift + Enter` 或按一下「Run」按鈕
2. <strong>執行所有儲存格</strong>: 在 JupyterLab 中，選擇「Run」→「Run All Cells」
3. <strong>重新啟動核心</strong>: 遇到問題時，選擇「Kernel」→「Restart」

### 範例：在 Notebook 中處理資料

```python
# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Run this example from the repository root.
df = pd.read_csv('data/birds.csv')

# Explore the data
df.head()
df.info()
df.describe()

# Create a visualization
plt.figure(figsize=(10, 6))
df['Category'].value_counts().head(10).sort_values().plot.barh()
plt.title('Ten Most Common Bird Categories in the Dataset')
plt.xlabel('Number of species')
plt.ylabel('Category')
plt.tight_layout()
plt.show()
```

### 儲存你的工作

- Jupyter 會定期自動儲存
- 手動儲存：按下 `Ctrl + S` (或 `Cmd + S` （macOS）)
- 你的進度會儲存在 `.ipynb` 檔案中

## 使用測驗應用程式

### 在本機執行測驗應用程式

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### 進行測驗

1. 每節課的頂部都連結至課前測驗
2. 每節課的底部都連結至課後測驗
3. 每個測驗有 3 條問題
4. 測驗旨在鞏固學習，而非全面測試知識

### 測驗編號

- 測驗編號為 0–39 (共 40 個測驗)
- 每節課通常設有課前和課後測驗
- 測驗網址包含測驗編號： `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## 常見工作流程

### 工作流程 1：初學者完整學習路徑

```bash
# 1. Set up your environment (see INSTALLATION.md)

# 2. Start with Lesson 1
cd 1-Introduction/01-defining-data-science

# 3. For each lesson:
#    - Take pre-lesson quiz
#    - Read the lesson content
#    - Work through the notebook
#    - Complete the assignment
#    - Take post-lesson quiz

# 4. Progress through all 20 lessons sequentially
```

### 工作流程 2：按主題學習

如果你對特定主題感興趣：

```bash
# Example: Focus on Data Visualization
cd 3-Data-Visualization

# Explore lessons 9-13:
# - Lesson 9: Visualizing Quantities
# - Lesson 10: Visualizing Distributions
# - Lesson 11: Visualizing Proportions
# - Lesson 12: Visualizing Relationships
# - Lesson 13: Meaningful Visualizations
```

### 工作流程 3：以專案為本的學習

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### 工作流程 4：雲端資料科學

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

此學習路徑會在 Azure ML Studio 中使用傳統機器學習，以及 Azure ML
SDK v2。生成式 AI 是獨立的選修主題：請使用
[《生成式 AI 初學者》](https://github.com/microsoft/generative-ai-for-beginners)
了解生成式 AI 和 Microsoft Foundry 的簡介。這並非完成這些課程的
先修要求。

## 自學者提示

### 保持井然有序

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### 定期練習

- 每天或每週預留專門的學習時間
- 每週至少完成一節課
- 定期複習之前的課程

### 參與社群

- 加入 [專屬 Discord 頻道](https://aka.ms/foundry/discord)
- 分享你的進度並提出問題

### 建立自己的專案

完成課程後，將所學概念應用於個人專案：

```python
# Example: Analyze your own dataset
import pandas as pd

# Load your own data
my_data = pd.read_csv('my-project/data.csv')

# Apply techniques learned
# - Data cleaning (Lesson 8)
# - Exploratory data analysis (Lesson 7)
# - Visualization (Lessons 9-13)
# - Analysis (Lesson 15)
```

## 教師提示

### 課堂設定

1. 參閱 [for-teachers.md](for-teachers.md) 以取得詳細指引
2. 選擇共用環境（例如 Codespaces），以及受支援的作業管理工具。GitHub Classroom 已於 2026 年 8 月停止服務；詳情請參閱 [for-teachers.md](for-teachers.md).
3. 建立溝通渠道 (Discord、Slack 或 Teams)

### 課程規劃

**建議的 10 週時間表:**

- **第 1–2 週**: 簡介 (第 1–4 課)
- **第 3–4 週**: 資料處理 (第 5–8 課)
- **第 5–6 週**: 資料視覺化 (第 9–13 課)
- **第 7–8 週**: 資料科學生命週期 (第 14–16 課)
- **第 9 週**: 雲端資料科學 (第 17–19 課)
- **第 10 週**: 真實世界應用及期末專案 (第 20 課)

### 執行 Docsify 以離線存取

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### 作業評分

- 檢查學生的 Notebook，確認練習已完成
- 透過測驗分數檢查學生是否理解
- 根據資料科學生命週期原則評估期末專案

### 建立作業

```python
# Example custom assignment template
"""
Assignment: [Topic]

Objective: [Learning goal]

Dataset: [Provide or have students find one]

Tasks:
1. Load and explore the dataset
2. Clean and prepare the data
3. Create at least 3 visualizations
4. Perform analysis
5. Communicate findings

Deliverables:
- Jupyter notebook with code and explanations
- Written summary of findings
"""
```

## 離線使用

### 下載資源

本地資料集和已安裝的 Python 程式庫可在沒有網絡連線的情況下使用。文件網站仍會載入 CDN 資源，而遠端 Notebook、影片、託管於其他地方的測驗，以及 Azure 練習則各有不同的網絡需求。請預先在離線環境測試計劃中的課堂活動，不要假設複製下來的內容已包含所有資源。

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### 在本機執行文件網站

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### 在本機執行測驗應用程式

```bash
cd quiz-app
npm run serve
```

## 存取翻譯內容

現有 40 多種語言的翻譯版本：

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

每個翻譯版本都與英文版本採用相同結構。

## 其他資源

### 繼續學習 Microsoft 課程

- [初學者機器學習](https://github.com/microsoft/ML-For-Beginners)：在資料準備課程後，深入學習傳統迴歸、分類、分群和模型評估。
- [初學者 AI](https://github.com/microsoft/AI-For-Beginners)：了解基礎資料工作流程後，探索神經網絡、電腦視覺和語言處理。
- [初學者網頁開發](https://github.com/microsoft/Web-Dev-For-Beginners)：在擴展第 13 課的互動式視覺化之前，先學習 HTML、CSS 和 JavaScript。

這些是選修的進階學習方向，並非每節課的先修要求。本課程的雲端學習路徑仍會使用 **Azure Machine Learning** 進行傳統表格機器學習，採用目前的 Studio 工作流程和 SDK v2；不會轉用其他 AI 平台。

### 繼續學習

- [Microsoft Learn](https://docs.microsoft.com/learn/) - 其他學習路徑
- [學生中心](https://docs.microsoft.com/learn/student-hub) - 學生資源
- [Microsoft Foundry](https://aka.ms/foundry/forum) - 選修 AI 社群論壇，與本課程的傳統 Azure ML 學習路徑分開

### 相關課程

- [初學者 AI](https://aka.ms/ai-beginners)
- [初學者機器學習](https://aka.ms/ml-beginners)
- [初學者網頁開發](https://aka.ms/webdev-beginners)
- [初學者生成式 AI](https://aka.ms/genai-beginners)

## 取得協助

- 查看 [TROUBLESHOOTING.md](TROUBLESHOOTING.md) 了解常見問題
- 搜尋 [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- 加入我們的 [Discord](https://aka.ms/ds4beginners/discord)
- 參閱 [CONTRIBUTING.md](CONTRIBUTING.md) 以回報問題或作出貢獻

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->