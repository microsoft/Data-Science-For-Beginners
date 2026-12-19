# AGENTS.md

## プロジェクト概要

Data Science for Beginnersは、Microsoft Azure Cloud Advocatesが作成した、10週間・20レッスンの包括的なカリキュラムです。このリポジトリは、Jupyterノートブック、インタラクティブなクイズ、実践的な課題を含むプロジェクトベースのレッスンを通じて、データサイエンスの基礎概念を学べる教材です。

学習者向けガイドには [study_guide.md](study_guide.md) を、対応環境については
[INSTALLATION.md](INSTALLATION.md) を、受け入れ確認については
[VALIDATION.md](VALIDATION.md) を、英語版の更新履歴については
[CHANGELOG.md](CHANGELOG.md) を参照してください。

**主要な技術:**

- **Jupyterノートブック**: Python 3を使用した主要な学習媒体
- **Pythonライブラリ**: データ分析と可視化のためのpandas、numpy、matplotlib
- **Vue.js 3とVite**: クイズアプリケーション (quiz-appフォルダー)
- **Docsify**: ローカルでのドキュメントホスティング。CDNアセットには引き続きネットワーク接続が必要
- **Node.js/npm**: JavaScriptコンポーネントのパッケージ管理
- **Markdown**: すべてのレッスンコンテンツとドキュメント
- **RとSQL**: 個別のRの例とローカルのリレーショナルデータ演習
- **Azure Machine Learning SDK v2**: 従来型の表形式機械学習。別個のPython環境とライブサービスでの検証が必要

**アーキテクチャ:**

- 豊富な翻訳を含む多言語の教育用リポジトリ
- レッスンモジュールに構成 (1-Introductionから6-Data-Science-In-Wildまで)
- 各レッスンにはREADME、ノートブック、課題、クイズが含まれる
- レッスン前の評価用の独立したVue.jsクイズアプリケーション/レッスン後の評価
- ドキュメントに記載されたセットアップ後はGitHub Codespacesを使用できます。リポジトリにはDev Containerの構成ファイルは含まれていません

## 対象範囲と安全性

英語カリキュラムを作業する場合は、生成された翻訳ではなく、執筆元のソースを変更してください
翻訳。 `scripts/english-manifest.json` がソースの一覧を定義します。
例外として `quiz-app/src/assets/translations/en` を含みます。これは
翻訳ディレクトリの除外に対する明示的な例外です。

- その他すべての翻訳ツリー、ローカライズ済みノートブック、生成された
  ルート文書内のCO-OP TRANSLATORブロックを保持してください。
- 20レッスンの順序、クイズ識別子、意図的に残された学習者向けTODOを維持してください。
  テストを成功させるために、演習を完成済みの解答に変えないでください。
- レッスン18～19では従来型のAzure Machine Learningを維持してください。関連するFoundryや
  生成AIカリキュラムは任意の拡張であり、代替プラットフォームではありません。
- 資格情報、アカウント固有のセットアップ、テストで生成されたデータセット、
  モデルのダウンロード、実行済みノートブックの出力はコミットに含めないでください。
- 明示的に許可されたAzureリソースのみを使用してください。ライブテストの前に、アカウント、
  サブスクリプション、リージョン、リソースの所有者を決めてください。テストを通すために認証、ポリシー、共有リソースの設定を弱めないでください。
  テストを通すために認証、ポリシー、共有リソースの設定を弱めないでください。

## セットアップコマンド

### リポジトリのセットアップ

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Python環境のセットアップ

ローカルの教育用プロファイルはPython 3.12および3.13に対応しています。CIでは
正確なCPython 3.13.5の基準も検証します。これは再現性のための古い対象であり、後続のセキュリティパッチを避ける推奨ではありません。ローカルとAzureの
ML依存関係プロファイルを混在させないでください。
ML依存関係プロファイルを混在させないでください。

PowerShellでは、アクティブ化ポリシーを変更せずに環境を使用できます。

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

その他のシェルでは、アクティブ化の手順に従ってください。 `INSTALLATION.md`.
以下のコマンドは、目的の環境がアクティブであることを前提とします。そうでない場合は、その環境の
完全なインタープリターパスを使用してください。 `requirements.in` 直接依存関係の
仕様として `requirements.txt` 解決済みプロファイルとして扱ってください。依存関係の
変更をテストし、バージョン固定を無制限の `latest` インストールに置き換えないでください。

### クイズアプリケーションのセットアップ

```bash
# Navigate to quiz app
cd quiz-app

# Restore the checked-in dependency versions
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Run automated quiz checks
npm test

# Run lint checks
npm run lint
```

プロジェクトの `engines` フィールドの条件を満たすNode.jsリリースを使用してください。Viteの
開発用URLは通常 `http://localhost:5173`です。ポートが使用中の場合は、サーバーが表示するアドレスを
使用してください。

### Docsifyドキュメントサーバー

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### 可視化プロジェクトのセットアップ

meaningful-visualizationsのような可視化プロジェクトの場合 (レッスン13):

```powershell
# Navigate to starter or solution folder
cd 3-Data-Visualization\13-meaningful-visualizations\starter

# Restore dependencies
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Lint files
npm run lint
```

レッスン13では、既存のグラフコンポーネントのため、Vueの互換ビルドを意図的に使用しています。
と `vue` の `@vue/compat` バージョンを一致させ、依存関係やコンポーネントを変更した後はグラフの動作を
テストしてください。

## 開発ワークフロー

### Jupyterノートブックの使用

1. リポジトリのルートでJupyterを起動します。 `jupyter notebook`
2. 目的のレッスンフォルダーに移動します
3. を開いて `.ipynb` 演習に取り組みます
4. ノートブックで宣言された作業ディレクトリとサポートデータのパスに従ってください
5. ほとんどのノートブックではpandas、numpy、matplotlibを使用します。これらがインストールされていることを確認してください

### レッスンの構成

各レッスンには通常、次の内容が含まれます。

- `README.md` 理論と例を含むメインレッスンのコンテンツ
- `notebook.ipynb` 実践的なJupyterノートブック演習
- `assignment.ipynb` または `assignment.md` 練習課題
- `solution/` フォルダー — 解答ノートブックとコード
- `images/` フォルダー — 補助的なビジュアル素材

### クイズアプリケーションの開発

- 開発中のホットリロードにViteを使用するVue.js 3アプリケーション
- クイズは次に保存されています `quiz-app/src/assets/translations/`
- 言語ごとに独自の翻訳フォルダーがあります (en、fr、esなど)
- クイズ番号は0から始まり、39まで続きます (クイズは合計40個)

### 翻訳の追加

- 翻訳はリポジトリルートの `translations/` フォルダーに配置します
- 各言語には英語版と同じ完全なレッスン構成があります
- チェックイン済みのCo-op Translator構成は、
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`にあります。これはアクティブなワークフローではありません。
  コンテンツを再生成する前に、メンテナーの翻訳プロセスを確認してください。
- 翻訳の変更は別の作業です。その言語の `AGENTS.md`
  を読み、生成された構成を維持してください。英語版のみの更新には含めないでください。
  を読み、生成された構成を維持してください。英語版のみの更新には含めないでください。

## テスト手順

### クイズアプリケーションのテスト

```bash
cd quiz-app

# Run lint checks
npm run lint

# Check quiz catalog, scoring and routing behavior
npm test

# Test build process
npm run build

# Manual testing: Start dev server and verify quiz functionality
npm run serve
```

### ノートブックのテスト

- リポジトリのルートから `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` を実行してください。出力ディレクトリはチェックアウトの外側に配置する必要があります
- 英語版アセット一覧を `scripts/python-assets.json` 最新の状態に保ってください
- 意図的に残された学習者向けTODOと、範囲を限定して宣言された教育上の例外を維持してください
- データファイルにアクセスでき、出力が正しく生成されることを確認してください
- 可視化が適切に描画されることを確認してください
- を実行して `python -m unittest discover -s scripts -p "test_*.py"` 導入例とランナーの保護機能を確認してください
- R、スプレッドシート、ブラウザー、Azureライブ環境の各パスは個別に検証してください。詳細は `VALIDATION.md`
- ローカルノートブックランナーは、別プロファイルのアセットを実行せずにブロックとして報告します。通常のローカルスコープでの成功は、
  コース全体の成功を意味しません。すべての必須プロファイルが
  利用可能な場合に限り、 `--require-all` を使用してください。
  を使用してください。

### スプレッドシートとデータベースのテスト

リポジトリのルートから、ローカルデータベースとスプレッドシートのヘルパー回帰テストを実行します。
リポジトリのルートから、ローカルデータベースとスプレッドシートのヘルパー回帰テストを実行します。

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

2つ目のコマンドにはLibreOffice CalcとPopplerが必要です。
使い捨てのワークブックコピーを再計算し、グラフを描画します。必要なエンジンがない場合は成功ではなくブロックとして扱われます。
英語版のワークフローでは、このゲートを1つのLinuxプロファイルで実行し、
その証跡を保持します。ExcelのUIを使った確認は別個のチェックです。

Cosmosの検証はオプトインであり、ローカルPythonプロファイルとは別です。その
ヘルパーはAzureアカウントをプロビジョニングしません。選択したIDと専用のテスト対象を
事前に確認し、最小限のスコープのアクセス権を使い、明確なクリーンアップ担当者を決めてください。
通常のプルリクエストジョブから、有料のクラウドテストやポータルへのサインインフローを
実行しないでください。

オフラインSDKジョブはMLとCosmosの両プロファイルをインストールして検証し、認証なしで
それらの契約テストと分離テストを実行します。ライブMLサービングには
レビュー済みのバージョン管理されたリモート環境で、レッスンのスコアリングアダプターを使用します。
ローカルSDKプロファイルはサービングランタイムではありません。
クリーンアップ前に、クライアント側の例外だけでなく、実際の正常および不正なHTTP応答を記録してください。

### ドキュメントのテスト

リポジトリのルートから実行します。

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

これらのチェックでは英語版の一覧を使用し、生成された翻訳ブロックを維持しながら、ローカルのリンク先とアンカーを確認します。
Markdownのチェックではルートの
`AGENTS.md`も対象となります。すべての外部URLやホストされたサービスが利用可能であることを証明するものではありません。
大幅なレイアウト変更やコンテンツ変更の後は、
学習者向けに表示されるドキュメントを確認してください。

を使用して `npm run test:browser` 実際のウェブサイトの/空白の
ブラウザーページだけでなく、クイズの流れを確認してください。レッスン13には個別のグラフブラウザーテストがあります。適切な場合は、
または `PUPPETEER_EXECUTABLE_PATH` を使用して
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` インストール済みの対応ブラウザーを選択してください。
サンドボックスを有効にしたままにし、テストが作成したプロセスのみを停止してください。

### プルリクエストの自動化

`.github/workflows/english-curriculum-validation.yml` は主要な
ランタイム横断の受け入れワークフローです。 `.github/workflows/curriculum-build-validation.yml`
と `.github/workflows/codeql.yml` は、補完的なビルドおよび/セキュリティチェックを提供します。
可能な場合は、高コストのチェックを重複させるのではなく、既存のジョブを拡張してください。

- 通常のプルリクエストチェックは、再現可能で、特権が不要で、
  Azure資格情報や有料プロビジョニングを必要としない状態にしてください。
- サードパーティのアクションは、リポジトリの既存の方針に従ってバージョンを固定してください。
  プルリクエストのコードを、権限の強い `pull_request_target`
  トークンで実行しないでください。
- 資格情報や非公開のセットアップ情報を含めずに、有用な失敗診断情報をアップロードしてください。
  スキップまたはブロックされたランタイムは、合格したランタイムではありません。
- 動作を修正する場合は、直接関連する回帰テストを追加してください。
  実際にテストしたリビジョン、環境、コマンドの結果を報告してください。

### コード品質チェック

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## コードスタイルのガイドライン

### Python (Jupyterノートブック)

- PythonコードにはPEP 8のスタイルガイドラインに従ってください
- 分析対象のデータがわかる、明確な変数名を使用してください
- コードセルの前に、説明を含むMarkdownセルを配置してください
- 各コードセルは、単一の概念または操作に絞ってください
- データ操作にはpandas、可視化にはmatplotlibを使用してください
- 一般的なインポートパターン：
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- 既存のVue.js 3コンポーネントのパターンとベストプラクティスに従ってください
- のESLint構成 `quiz-app/eslint.config.js`
- Vueの単一ファイルコンポーネントを使用してください (.vueファイル)
- コンポーネントベースのアーキテクチャを維持してください
- を実行して `npm run lint` 変更をコミットする前に確認してください

### Markdownドキュメント

- 見出しの階層を明確にしてください (# ## ### など)
- 言語指定子を含むコードブロックを使用してください
- 画像には代替テキストを追加してください
- 関連するレッスンやリソースにリンクしてください
- 読みやすさを考慮し、行の長さを適切に保ってください
- 新しい専門用語を定義し、例が重要な理由を説明して、
  直前の概念につなげてください。正確性や結果を保証するような表現ではなく、明快で励みになる
  言葉を選んでください。
- 新しい学習ガイドでは、リストやコードの前に各セクションを紹介してください。コード例は小さな基礎から始め、アイデアを1つずつ追加して再利用可能な
  操作へと発展させ、出力とよくある間違いを説明してください。
  出力とよくある間違いを説明してください。
- 役立つ見出しアンカーを維持してください。疑似コードや歴史的な資料は明確にラベル付けし、表の行は列の定義と整合させてください。
  表の行は列の定義と整合させてください。
- を更新し、 `study_guide.md` および `CHANGELOG.md` も更新してください。変更が学習者の導線やサポート対象の学習体験に影響する場合は、
  これらも更新してください。

### ファイル構成

- レッスンの内容は番号付きフォルダーにあります (01-defining-data-scienceなど)
- 解答は専用の `solution/` サブフォルダーにあります
- 翻訳は英語版の構成を `translations/` フォルダー内で再現します
- データファイルは `data/` またはレッスン固有のフォルダーに保持してください

## ビルドとデプロイ

### クイズアプリケーションのデプロイ

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Azure Static Web Appsへのデプロイ

quiz-appはAzure Static Web Appsにデプロイできます。

1. Azure Static Web Appリソースを作成する
2. GitHubリポジトリに接続する
3. ビルド設定を構成する：
   - アプリの場所： `quiz-app`
   - 出力の場所： `dist`
4. ホスティングのワークフローを別途構成し、デプロイ後のディープリンクを確認してください

検証ワークフロー自体は本番環境のホスティングを構成しません。
を使用してください。非推奨の `public/staticwebapp.config.json`は `routes.json` サポート対象の構成ではありません。既存の追跡対象
は、 `quiz-app/dist` 生成出力ルールに対する意図的な
例外です。最終的なソース変更から再ビルドしてください。別のブランチからハッシュ付きバンドルをコピーしてはいけません。
別のブランチからハッシュ付きバンドルをコピーしてはいけません。

### ドキュメントサイト

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- このリポジトリにはDev Container構成は含まれていません
- 利用可能なCodespaces環境で `INSTALLATION.md` に従ってください
- GitHubのUIからリポジトリをCodespaceで開いてください
- 固定されたPythonおよびJavaScriptの依存関係を明示的にインストールしてください

## プルリクエストのガイドライン

### 提出前に

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### PRタイトルの形式

- 明確で説明的なタイトルを付けてください
- 形式： `[Component] Brief description`
- 例：
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### 必須チェック

- すべてのコードがエラーなく実行されることを確認してください
- 参照ノートブックと宣言された演習セットアップセルが実行されることを確認し、
  意図的な演習と、範囲を限定して宣言された教育上の例外を維持してください
- Vue.jsアプリが正常にビルドされることを確認してください
- ドキュメントのリンクが機能することを確認してください
- 変更した場合はクイズアプリケーションをテストしてください
- 関連のない/生成済み翻訳に変更がないことを確認してください
- 関連するR、データベース、スプレッドシート、ブラウザー、クラウドの各ゲートを個別に確認してください。
  実行できないチェックは、ローカル実行の成功だけでコース全体が機能すると
  証明したかのように扱わず、実行できなかったことを記録してください

### 貢献ガイドライン

- 既存のコードスタイルとパターンに従ってください
- 複雑なロジックには説明コメントを追加してください
- 関連するドキュメントを更新してください
- 該当する場合は、複数のレッスンモジュールで変更をテストしてください
- CONTRIBUTING.mdファイルを確認してください

## 補足情報

### よく使われるライブラリ

- **pandas**: データの操作と分析
- **numpy**: 数値計算
- **matplotlib**: データの可視化とプロット
- **seaborn**: 統計データの可視化 (一部のレッスン)
- **scikit-learn**: 機械学習 (上級レッスン)

### データファイルの操作

- データファイルは `data/` フォルダーまたはレッスン固有のディレクトリにあります
- ほとんどのノートブックでは、相対パスにあるデータファイルを想定しています
- 主なデータ形式は CSV ファイルです
- 一部のレッスンでは、非リレーショナルデータの例に JSON を使用します

### 多言語サポート

- リポジトリ内の Co-op Translator のガイダンスを利用した、40 以上の言語への翻訳
- Co-op Translator の YAML はテンプレートで、/にある参照ファイルです
  `.github/PULL_REQUEST_TEMPLATE/`そのディレクトリから実行されるものではありません
- 翻訳は `translations/` 言語コードを含むフォルダーにあります
- クイズの翻訳は `quiz-app/src/assets/translations/`

### 開発環境の選択肢

1. <strong>ローカル開発</strong>: Python、Jupyter、Node.js をローカルにインストールします
2. **GitHub Codespaces**: コース専用のセットアップを使用した、ブラウザー上の開発環境
3. <strong>カスタムコンテナー</strong>: コントリビューターが管理する環境です。提供されている Dev Container 設定はありません
4. <strong>その他のノートブックホスト</strong>: 依存関係と実行方法を各自で確認する必要がある任意の環境

### レッスンコンテンツのガイドライン

- 各レッスンは独立していますが、前のレッスンの概念を基に構成されています
- レッスン前のクイズで既習知識を確認します
- レッスン後のクイズで学習内容を定着させます
- 課題では実践的な練習ができます
- スケッチノートで内容を視覚的に要約します

### よくある問題のトラブルシューティング

**Jupyter カーネルの問題:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**npm のインストールに関する失敗:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**ノートブックでのインポートエラー:**

- 必要なライブラリがすべてインストールされていることを確認します
- ローカルのコース環境では Python 3.12 または 3.13 を使用してください。Azure ML には別の依存関係プロファイルがあります
- 仮想環境が有効になっていることを確認します

**Docsify が読み込まれない:**

- リポジトリのルートから配信していることを確認します
- 次のファイルが `index.html` 存在することを確認します
- 適切なネットワークアクセスがあることを確認します (ポート 3000)

### パフォーマンスに関する考慮事項

- ノートブックでは、大規模なデータセットの読み込みに時間がかかることがあります
- 複雑なプロットでは、描画に時間がかかることがあります
- Vue.js 開発サーバーを使うと、ホットリロードにより素早く反復できます
- 本番ビルドは最適化され、圧縮されています

### セキュリティに関する注意事項

- 機密データや認証情報をコミットしないでください
- ドキュメントに記載された、キーを使用しない Azure 認証方法を優先してください。次の情報を記載しないでください
  アカウント ID、認証情報、プライベートなパッケージソース、または接続
  文字列を、例、スクリーンショット、ノートブックの出力、公開レポートに含めないでください。
- Azure 関連のレッスンでは、Azure アカウントの認証情報が必要になる場合があります
- セキュリティ修正を適用するため、依存関係を最新の状態に保ってください

## 翻訳への貢献

- メンテナーの翻訳プロセスに従ってください。英語版のみの更新の一環として、翻訳の自動化を
  有効化または変更しないでください
- 翻訳の正確性を高めるための手動修正を歓迎します
- 既存の翻訳フォルダー構成に従ってください
- クイズのリンクに言語パラメーターを含めるよう更新してください： `?loc=fr`
- 翻訳されたレッスンが正しく表示されることを確認してください

## 関連リソース

- メインカリキュラム： https://aka.ms/datascience-beginners
- Microsoft Learn： https://learn.microsoft.com/training/
- 学生ハブ： https://learn.microsoft.com/training/student-hub/
- 専用 Discord チャンネル： https://aka.ms/foundry/discord
- その他の Microsoft カリキュラム：ML for Beginners、AI for Beginners、Web Dev for Beginners

## プロジェクトのメンテナンス

- コンテンツを最新の状態に保つため、定期的に更新します
- コミュニティからの貢献を歓迎します
- 問題は GitHub で管理しています
- PR はカリキュラムのメンテナーがレビューします
- 毎月、コンテンツを確認して更新します

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->