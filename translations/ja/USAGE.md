# 使用ガイド

このガイドでは、初心者向けデータサイエンスカリキュラムの使用例と一般的なワークフローを紹介します。

## 目次

- [このカリキュラムの使い方](#how-to-use-this-curriculum)
- [レッスンの進め方](#working-with-lessons)
- [Jupyter Notebookの使用](#working-with-jupyter-notebooks)
- [クイズアプリの使用](#using-the-quiz-application)
- [一般的なワークフロー](#common-workflows)
- [独学者向けのヒント](#tips-for-self-learners)
- [教師向けのヒント](#tips-for-teachers)

## このカリキュラムの使い方

このカリキュラムは柔軟に設計されており、さまざまな方法で利用できます。

- <strong>自分のペースで学習</strong>: 自分のペースでレッスンを独力で進める
- <strong>教室での指導</strong>: 指導付きの体系的なコースとして使用する
- <strong>勉強会</strong>: 仲間と協力しながら学ぶ
- <strong>ワークショップ形式</strong>: 短期間で集中的に学ぶセッション

## レッスンの進め方

学習効果を最大化するため、各レッスンは一貫した構成になっています。

### レッスンの構成

1. <strong>レッスン前のクイズ</strong>: 現在の知識を確認する
2. <strong>スケッチノート</strong> (任意)：主要な概念を視覚的にまとめたもの
3. <strong>動画</strong> (任意)：補足動画コンテンツ
4. <strong>レッスン本文</strong>: 中核となる概念と解説
5. **Jupyter Notebook**: 実践的なコーディング演習
6. <strong>課題</strong>: 学んだことを練習する
7. <strong>レッスン後のクイズ</strong>: 理解を深める

### レッスンの進め方の例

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

## Jupyter Notebookの使用

### Jupyterの起動

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Notebookのセルの実行

1. <strong>セルを実行する</strong>: を押す `Shift + Enter` または「Run」ボタンをクリックする
2. <strong>すべてのセルを実行する</strong>: JupyterLabで「Run」→「Run All Cells」を選択する
3. <strong>カーネルを再起動する</strong>: 問題が発生した場合は、「Kernel」→「Restart」を選択する

### 例：Notebookでデータを扱う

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

### 作業内容の保存

- Jupyterは定期的に自動保存します
- 手動で保存するには、次を押します `Ctrl + S` (または `Cmd + S` macOSの場合)
- 進行状況は次のファイルに保存されます `.ipynb` ファイル

## クイズアプリの使用

### クイズアプリをローカルで実行する

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### クイズを受ける

1. レッスン前のクイズは各レッスンの冒頭にリンクされています
2. レッスン後のクイズは各レッスンの末尾にリンクされています
3. 各クイズには3つの質問があります
4. クイズは網羅的なテストではなく、学習内容の定着を目的としています

### クイズの番号

- クイズには0～39の番号が付いています (合計40個のクイズ)
- 通常、各レッスンにはレッスン前とレッスン後のクイズがあります
- クイズのURLにはクイズ番号が含まれています： `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## 一般的なワークフロー

### ワークフロー1：初心者向けの学習コースを完了する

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

### ワークフロー2：特定のトピックを学ぶ

特定のトピックに関心がある場合：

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

### ワークフロー3：プロジェクトベースの学習

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### ワークフロー4：クラウドベースのデータサイエンス

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

このコースでは、Azure ML StudioとAzure ML SDK v2を使った従来型の機械学習を扱います。
生成AIは別個の任意トピックです。次を利用してください：
[初心者向け生成AI](https://github.com/microsoft/generative-ai-for-beginners)
生成AIとMicrosoft Foundryの概要を学べます。これは、これらのレッスンを完了するための
前提条件ではありません。

## 独学者向けのヒント

### 計画的に学習する

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### 定期的に練習する

- 毎日または毎週、学習のための時間を確保する
- 少なくとも週に1つのレッスンを完了する
- 以前のレッスンを定期的に復習する

### コミュニティに参加する

- 次の [専用Discordチャンネルに参加する](https://aka.ms/foundry/discord)
- 進捗を共有し、質問する

### 自分のプロジェクトを作る

レッスンを完了したら、学んだ概念を個人プロジェクトに応用しましょう：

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

## 教師向けのヒント

### 授業の準備

1. 確認する [for-teachers.md](for-teachers.md) 詳しいガイダンスについては
2. Codespacesなどの共有環境と、サポート対象の課題管理ツールを選びましょう。GitHub Classroomは2026年8月に提供終了しました。次を参照してください： [for-teachers.md](for-teachers.md).
3. コミュニケーション用のチャネルを用意する (Discord、Slack、またはTeams)

### レッスンの計画

**10週間の推奨スケジュール:**

- **第1～2週**: 導入 (レッスン1～4)
- **第3～4週**: データを扱う (レッスン5～8)
- **第5～6週**: データの可視化 (レッスン9～13)
- **第7～8週**: データサイエンスのライフサイクル (レッスン14～16)
- **第9週**: クラウドデータサイエンス (レッスン17～19)
- **第10週**: 実世界での応用と最終プロジェクト (レッスン20)

### オフラインでアクセスするためのDocsifyの実行

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### 課題の採点

- 演習が完了しているか、学生のNotebookを確認する
- クイズのスコアで理解度を確認する
- データサイエンスのライフサイクルの原則に基づいて最終プロジェクトを評価する

### 課題の作成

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

## オフラインでの利用

### リソースのダウンロード

同梱されているローカルデータセットとインストール済みのPythonライブラリは、ネットワーク接続なしで使用できます。ただし、ドキュメントサイトでは引き続きCDNアセットが読み込まれます。また、リモートNotebook、動画、外部でホストされているクイズ、Azureの演習には、それぞれ別途ネットワーク接続が必要です。複製したリポジトリにすべてのリソースが含まれていると思い込まず、事前にオフラインで授業活動を試してください。

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### ドキュメントをローカルで実行する

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### クイズアプリをローカルで実行する

```bash
cd quiz-app
npm run serve
```

## 翻訳版コンテンツへのアクセス

40以上の言語で翻訳を利用できます：

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

各翻訳版は英語版と同じ構成になっています。

## その他のリソース

### Microsoftのカリキュラムで学習を続ける

- [初心者向け機械学習](https://github.com/microsoft/ML-For-Beginners)：データ準備のレッスン後に、従来型の回帰、分類、クラスタリング、モデル評価について理解を深めましょう。
- [初心者向けAI](https://github.com/microsoft/AI-For-Beginners)：データワークフローの基礎を理解した後、ニューラルネットワーク、コンピュータービジョン、言語処理について学びましょう。
- [初心者向けWeb開発](https://github.com/microsoft/Web-Dev-For-Beginners)：レッスン13のインタラクティブな可視化を拡張する前に、HTML、CSS、JavaScriptのスキルを身につけましょう。

これらは任意の次のステップであり、すべてのレッスンの前提条件ではありません。このコースのクラウドコースでは引き続き **Azure Machine Learning** を従来型の表形式MLに使用し、最新のStudioワークフローとSDK v2を扱います。別のAIプラットフォームに切り替えることはありません。

### 学習を続ける

- [Microsoft Learn](https://docs.microsoft.com/learn/) - その他の学習パス
- [学生ハブ](https://docs.microsoft.com/learn/student-hub) - 学生向けリソース
- [Microsoft Foundry](https://aka.ms/foundry/forum) - 任意のAIコミュニティフォーラム。このコースの従来型Azure MLコースとは別です

### 関連するカリキュラム

- [初心者向けAI](https://aka.ms/ai-beginners)
- [初心者向けML](https://aka.ms/ml-beginners)
- [初心者向けWeb開発](https://aka.ms/webdev-beginners)
- [初心者向け生成AI](https://aka.ms/genai-beginners)

## ヘルプを得る

- 確認する [TROUBLESHOOTING.md](TROUBLESHOOTING.md) 一般的な問題について
- 検索する [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- 参加する [Discord](https://aka.ms/ds4beginners/discord)
- 確認する [CONTRIBUTING.md](CONTRIBUTING.md) 問題を報告したり、貢献したりする方法について

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->