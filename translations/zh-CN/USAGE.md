# 使用指南

本指南提供了使用“面向初学者的数据科学”课程的示例和常见工作流程。

## 目录

- [如何使用本课程](#how-to-use-this-curriculum)
- [学习课程](#working-with-lessons)
- [使用 Jupyter Notebook](#working-with-jupyter-notebooks)
- [使用测验应用](#using-the-quiz-application)
- [常见工作流程](#common-workflows)
- [自学提示](#tips-for-self-learners)
- [教师提示](#tips-for-teachers)

## 如何使用本课程

本课程设计灵活，可通过多种方式使用：

- <strong>自主学习</strong>: 按照自己的节奏独立学习课程
- <strong>课堂教学</strong>: 将其用作有指导教学的结构化课程
- <strong>学习小组</strong>: 与同伴协作学习
- <strong>工作坊形式</strong>: 短期集中学习课程

## 学习课程

每节课都遵循一致的结构，以最大限度地促进学习：

### 课程结构

1. <strong>课前测验</strong>: 测试你已有的知识
2. <strong>图解笔记</strong> (可选)：关键概念的可视化摘要
3. <strong>视频</strong> (可选)：补充视频内容
4. <strong>书面课程</strong>: 核心概念和讲解
5. **Jupyter Notebook**: 动手编码练习
6. <strong>作业</strong>: 练习所学内容
7. <strong>课后测验</strong>: 巩固理解

### 课程示例工作流程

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

### 启动 Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### 运行 Notebook 单元格

1. <strong>执行单元格</strong>: 按 `Shift + Enter` 或点击“运行”按钮
2. <strong>执行所有单元格</strong>: 在 JupyterLab 中，选择“运行”→“运行所有单元格”
3. <strong>重启内核</strong>: 如果遇到问题，请选择“内核”→“重启”

### 示例：在 Notebook 中处理数据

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

### 保存你的工作

- Jupyter 会定期自动保存
- 手动保存：按 `Ctrl + S` (或 `Cmd + S` （在 macOS 上）)
- 你的进度保存在 `.ipynb` 文件中

## 使用测验应用

### 在本地运行测验应用

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### 参加测验

1. 课前测验链接位于每节课的顶部
2. 课后测验链接位于每节课的底部
3. 每个测验有 3 道题
4. 测验旨在巩固学习，而不是进行全面测试

### 测验编号

- 测验编号为 0-39 (共 40 个测验)
- 每节课通常都有课前和课后测验
- 测验 URL 中包含测验编号： `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## 常见工作流程

### 工作流程 1：零基础入门路径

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

### 工作流程 2：针对特定主题学习

如果你对某个特定主题感兴趣：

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

### 工作流程 3：基于项目的学习

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### 工作流程 4：基于云的数据科学

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

此学习路径使用 Azure ML Studio 中的经典机器学习以及 Azure ML
SDK v2。生成式 AI 是独立的可选主题：请使用
[生成式 AI 入门](https://github.com/microsoft/generative-ai-for-beginners)
了解生成式 AI 和 Microsoft Foundry 的基础知识。它不是
完成这些课程的先决条件。

## 自学提示

### 保持条理

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### 定期练习

- 每天或每周留出专门的时间
- 每周至少完成一节课
- 定期复习之前的课程

### 参与社区互动

- 加入 [专属 Discord 频道](https://aka.ms/foundry/discord)
- 分享你的进度并提出问题

### 构建自己的项目

完成课程后，将所学概念应用到个人项目中：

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

## 教师提示

### 课堂设置

1. 查看 [for-teachers.md](for-teachers.md) 获取详细指导
2. 选择一个共享环境（例如 Codespaces），以及受支持的作业管理工具。GitHub Classroom 已于 2026 年 8 月停用；请参阅 [for-teachers.md](for-teachers.md).
3. 建立沟通渠道 (Discord、Slack 或 Teams)

### 课程规划

**建议的 10 周计划:**

- **第 1-2 周**: 简介 (第 1-4 课)
- **第 3-4 周**: 数据处理 (第 5-8 课)
- **第 5-6 周**: 数据可视化 (第 9-13 课)
- **第 7-8 周**: 数据科学生命周期 (第 14-16 课)
- **第 9 周**: 云数据科学 (第 17-19 课)
- **第 10 周**: 现实世界应用与结课项目 (第 20 课)

### 运行 Docsify 以便离线访问

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### 作业评分

- 检查学生的 Notebook，确认练习已完成
- 通过测验成绩检查学生是否理解
- 依据数据科学生命周期原则评估结课项目

### 创建作业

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

## 离线使用

### 下载资源

捆绑提供的本地数据集和已安装的 Python 库无需网络连接即可使用。文档网站仍会加载 CDN 资源；远程 Notebook、视频、托管在其他位置的测验以及 Azure 练习则有各自的网络要求。请提前在离线环境中测试计划开展的课堂活动，不要想当然地认为克隆的仓库包含所有资源。

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### 在本地运行文档

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### 在本地运行测验应用

```bash
cd quiz-app
npm run serve
```

## 访问翻译内容

提供 40 多种语言的翻译版本：

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

每种翻译版本都保持与英文版本相同的结构。

## 更多资源

### 继续学习 Microsoft 课程

- [面向初学者的机器学习](https://github.com/microsoft/ML-For-Beginners)：在数据准备课程之后，深入学习经典回归、分类、聚类和模型评估。
- [面向初学者的 AI](https://github.com/microsoft/AI-For-Beginners)：在了解数据处理的基础工作流程后，探索神经网络、计算机视觉和语言处理。
- [面向初学者的 Web 开发](https://github.com/microsoft/Web-Dev-For-Beginners)：在扩展第 13 课的交互式可视化之前，先掌握 HTML、CSS 和 JavaScript 技能。

这些是可选的后续学习内容，并非每节课的先决条件。本课程中的云学习路径仍使用 **Azure Machine Learning** 进行经典表格机器学习，采用当前的 Studio 工作流程和 SDK v2；它不会切换到其他 AI 平台。

### 继续学习

- [Microsoft Learn](https://docs.microsoft.com/learn/) - 其他学习路径
- [学生中心](https://docs.microsoft.com/learn/student-hub) - 面向学生的资源
- [Microsoft Foundry](https://aka.ms/foundry/forum) - 可选的 AI 社区论坛，与本课程的经典 Azure ML 学习路径相互独立

### 相关课程

- [面向初学者的 AI](https://aka.ms/ai-beginners)
- [面向初学者的机器学习](https://aka.ms/ml-beginners)
- [面向初学者的 Web 开发](https://aka.ms/webdev-beginners)
- [面向初学者的生成式 AI](https://aka.ms/genai-beginners)

## 获取帮助

- 查看 [TROUBLESHOOTING.md](TROUBLESHOOTING.md) 了解常见问题
- 搜索 [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- 加入我们的 [Discord](https://aka.ms/ds4beginners/discord)
- 查看 [CONTRIBUTING.md](CONTRIBUTING.md) 以报告问题或参与贡献

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->