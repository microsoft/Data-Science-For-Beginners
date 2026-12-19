# Data Science for Beginnersへの貢献

Data Science for Beginnersカリキュラムへの貢献に関心をお寄せいただき、ありがとうございます! コミュニティからの貢献を歓迎します。

## 目次

- [行動規範](#code-of-conduct)
- [貢献するには](#how-can-i-contribute)
- [はじめに](#getting-started)
- [貢献ガイドライン](#contribution-guidelines)
- [プルリクエストの手順](#pull-request-process)
- [スタイルガイドライン](#style-guidelines)
- [コントリビューターライセンス契約](#contributor-license-agreement)

## 行動規範

このプロジェクトでは、以下を採用しています。 [Microsoft Open Source 行動規範](https://opensource.microsoft.com/codeofconduct/).
詳しくは、以下をご覧ください。 [行動規範に関するFAQ](https://opensource.microsoft.com/codeofconduct/faq/)
または、以下にお問い合わせください [opencode@microsoft.com](mailto:opencode@microsoft.com) その他のご質問やご意見をお寄せください。

## 貢献するには

### バグの報告

コースやセットアップに関する質問は、以下でお尋ねください。
[専用のDiscordチャンネル](https://aka.ms/foundry/discord).
再現可能なレッスンやサンプルのバグについては、まず既存の
[イシュー](https://github.com/microsoft/Data-Science-For-Beginners/issues) を確認し、重複を避けてください。
問題がバグかどうかわからない場合は、Discordで質問し、試したことを共有してください。
バグを報告するときは、できるだけ詳しい情報を記載してください。

- <strong>明確でわかりやすいタイトルを付ける</strong>
- <strong>問題を再現する手順を正確に説明する</strong>
- <strong>具体例を提示する</strong> (コードスニペット、スクリーンショット)
- <strong>確認した動作と期待していた動作を説明する</strong>
- <strong>環境の詳細を記載する</strong> (OS、Pythonのバージョン、ブラウザー)

報告やスクリーンショットに認証情報や個人データを含めないでください。疑わしい
セキュリティの脆弱性は、以下の説明に従って非公開で報告してください。 [SECURITY.md](SECURITY.md).

### 機能改善の提案

機能改善の提案を歓迎します! 機能改善を提案する際は、以下を守ってください。

- <strong>明確でわかりやすいタイトルを付ける</strong>
- <strong>提案する機能改善について詳しく説明する</strong>
- <strong>その機能改善が役立つ理由を説明する</strong>
- **該当する場合は、他のプロジェクトにある類似機能を挙げる**

### ドキュメントへの貢献

ドキュメントの改善はいつでも歓迎します。

- <strong>誤字脱字や文法の誤りを修正する</strong>
- <strong>説明をわかりやすくする</strong>
- <strong>不足しているドキュメントを追加する</strong>
- <strong>古くなった情報を更新する</strong>
- <strong>例やユースケースを追加する</strong>

### コードへの貢献

以下のようなコードの貢献を歓迎します。

- <strong>新しいレッスンや演習</strong>
- <strong>バグ修正</strong>
- <strong>既存のノートブックの改善</strong>
- <strong>新しいデータセットや例</strong>
- <strong>クイズアプリの機能改善</strong>

## はじめに

### 前提条件

貢献を始める前に、以下を用意してください。

1. GitHubアカウント
2. システムにGitがインストールされていること
3. Python 3.12または3.13と、ルートの `requirements.txt` ローカルでPythonレッスンを実行するための環境
4. Node.jsとnpm (クイズアプリへの貢献に必要)
5. カリキュラムの構成に関する知識

詳しくは、 [INSTALLATION.md](INSTALLATION.md) のセットアップ手順をご覧ください。

### フォークとクローン

1. <strong>リポジトリをフォークする</strong> GitHub上で
2. <strong>フォークをクローンする</strong> ローカルに：
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **upstreamリモートを追加する**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### ブランチを作成する

作業用の新しいブランチを作成します。

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

ブランチ名の規則：

- `feature/` 新機能やレッスン
- `fix/` バグ修正
- `docs/` ドキュメントの変更
- `refactor/` コードのリファクタリング

## 貢献ガイドライン

### レッスンコンテンツについて

レッスンを追加したり、既存のレッスンを変更したりする場合：

1. <strong>既存の構成に従う</strong>:
   - レッスン内容を含むREADME.md
   - 演習を含むJupyterノートブック
   - 課題 (該当する場合)
   - 事前・事後クイズへのリンク

2. <strong>以下の要素を含める</strong>:
   - 明確な学習目標
   - 段階を追った説明
   - コメント付きのコード例
   - 練習用の演習
   - 追加リソースへのリンク

3. <strong>アクセシビリティを確保する</strong>:
   - 明確で簡潔な言葉を使う
   - 画像に代替テキストを付ける
   - コードコメントを含める
   - さまざまな学習スタイルを考慮する

### Jupyterノートブックについて

1. <strong>すべての出力をクリアする</strong> コミットする前に：
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Markdownセルを含める** 説明を添えて

3. <strong>一貫した書式を使う</strong>:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. <strong>ノートブックをテストする</strong> 提出前に最後まで

### Pythonコードについて

以下に従ってください。 [PEP 8](https://www.python.org/dev/peps/pep-0008/) スタイルガイドライン：

```python
# Good practices
import pandas as pd

def calculate_mean(data):
    """Calculate the mean of a dataset.
    
    Args:
        data (list): List of numerical values
        
    Returns:
        float: Mean of the dataset
    """
    return sum(data) / len(data)
```

### クイズアプリへの貢献

クイズアプリを変更する場合：

1. <strong>ローカルでテストする</strong>:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. <strong>リンターを実行する</strong>:
   ```bash
   npm run lint
   ```

3. <strong>ビルドが正常に完了することを確認する</strong>:
   ```bash
   npm run build
   ```

4. **Vue.jsスタイルガイドに従う** 既存のパターンも踏襲する

### 翻訳について

翻訳を追加または更新する場合：

1. 以下の構成に従う `translations/` フォルダー
2. フォルダー名には言語コードを使う (例： `fr` フランス語の場合)
3. 英語版と同じファイル構成を維持する
4. 言語パラメーターを含めるよう、クイズのリンクを更新する： `?loc=fr`
5. すべてのリンクと書式をテストする

## プルリクエストの手順

### 提出前に

1. <strong>ブランチを更新する</strong> 最新の変更を取り込んで：
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. <strong>変更をテストする</strong>:
   - 変更したノートブックをすべて実行する
   - 変更した場合はクイズアプリをテストする
   - すべてのリンクが機能することを確認する
   - スペルや文法の誤りがないか確認する

3. <strong>変更をコミットする</strong>:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   わかりやすいコミットメッセージを書く：
   - 現在形を使う (「Added feature」ではなく「Add feature」)
   - 命令形を使う (「Moves cursor to...」ではなく「Move cursor to...」)
   - 1行目は72文字以内にする
   - 関連する場合はイシューやプルリクエストを参照する

4. <strong>フォークにプッシュする</strong>:
   ```bash
   git push origin feature/your-feature-name
   ```

### プルリクエストを作成する

1. 以下に移動します。 [リポジトリ](https://github.com/microsoft/Data-Science-For-Beginners)
2. 「Pull requests」→「New pull request」をクリックする
3. 「compare across forks」をクリックする
4. フォークとブランチを選択する
5. 「Create pull request」をクリックする

### プルリクエストのタイトル形式

以下の形式に従って、明確でわかりやすいタイトルを付けます。

```text
[Component] Brief description
```

例：

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### プルリクエストの説明

プルリクエストの説明には、以下を含めてください。

- <strong>内容</strong>: どのような変更を行いましたか？
- <strong>理由</strong>: これらの変更が必要な理由は何ですか？
- <strong>方法</strong>: どのように変更を実装しましたか？
- <strong>テスト</strong>: 変更をどのようにテストしましたか？
- <strong>スクリーンショット</strong>: 視覚的な変更がある場合はスクリーンショットを含める
- <strong>関連するイシュー</strong>: 関連するイシューへのリンク (例：「Fixes #123")

### レビューのプロセス

1. <strong>自動チェックが</strong> プルリクエストで実行されます
2. <strong>メンテナーが</strong> あなたの貢献をレビューします
3. <strong>追加のコミットを行って</strong> フィードバックに対応します
4. 承認されると、 <strong>メンテナーがマージします</strong> あなたのプルリクエストを

### プルリクエストがマージされた後

1. ブランチを削除する：
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. フォークを更新する：
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## スタイルガイドライン

### Markdown

- 見出しレベルを統一する
- セクション間に空行を入れる
- 言語指定子を含むコードブロックを使う：
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
画像に代替テキストを追加する： `![Alt text](image.png)`
- 行の長さを適切に保つ (80～100文字程度)

### Python

- PEP 8スタイルガイドに従う
- 意味のある変数名を使う
- 関数にdocstringを追加する
- 適切な場合は型ヒントを含める：
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- 既存のVue.js 3コンポーネントのパターンに従う
- 提供されているESLint設定を使う
- モジュール化された再利用可能なコンポーネントを作成する
- 複雑なロジックにはコメントを追加する

### ファイルの整理

- 関連するファイルをまとめて配置する
- 内容がわかるファイル名を付ける
- 既存のディレクトリ構成に従う
- 不要なファイルをコミットしない (.DS_Store.pyc、 node_modules、など。)

## コントリビューターライセンス契約

このプロジェクトでは、貢献や提案を歓迎しています。ほとんどの貢献には、以下への同意が必要です。
コントリビューターライセンス契約 (CLA) 貢献を行う権利を有していることを表明し、
実際に、その貢献を使用する権利を当方に付与していただきます。詳しくは、以下をご覧ください。
https://cla.microsoft.com.

プルリクエストを送信すると、CLAボットがCLAの提出が必要かどうかを自動的に判定し、
プルリクエストに適切な表示を追加します (例：ラベル、コメント)。ボットから提示される
手順に従ってください。CLAを使用するすべてのリポジトリで必要となる手続きは一度だけです。

## ご質問はありますか？

コースやセットアップに関するサポートは、以下でお尋ねください。
[専用のDiscordチャンネル](https://aka.ms/foundry/discord).
以下をご覧ください。 [SUPPORT.md](SUPPORT.md) セットアップガイドと
再現可能なバグの報告や機能リクエストの手順については、こちらをご覧ください。

## ありがとうございます!

皆さんの貢献によって、このカリキュラムはより良いものになります。貢献に時間を割いてくださり、ありがとうございます!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->