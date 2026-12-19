# インストールガイド

このガイドでは、Data Science for Beginners カリキュラムに取り組むための環境設定について説明します。

## 目次

- [前提条件](#prerequisites)
- [クイックスタートの方法](#quick-start-options)
- [ローカルインストール](#local-installation)
- [インストールの確認](#verify-your-installation)

## 前提条件

始める前に、次のものを用意してください。

- コマンドライン/ターミナルの基本的な知識
- GitHubアカウント (無料)
- 初期設定に必要な安定したインターネット接続

## クイックスタートの方法

### 方法1：GitHub Codespaces

GitHub Codespaces を使うと、ブラウザー上で開発マシンを利用できます。このリポジトリにはカスタムの Dev Container 設定が含まれていないため、Codespace を開いてもコースの依存関係は <strong>インストールされ</strong> ません。

1. 次の場所に移動します： [リポジトリ](https://github.com/microsoft/Data-Science-For-Beginners)
2. 「 **Code** ドロップダウンメニュー
3. 「 **Codespaces** 」タブを選択します
4. 「 **Create codespace on main**
5. 」をクリックします

環境が初期化されるまで待ち、その後、ターミナルで以下の手順3～5を実行します。

### アカウントの Codespaces 利用枠を確認し、作業が終わったら Codespace を停止してください。ブラウザーで開発できるのは便利ですが、利用枠を超えると料金が発生する場合があります。

自分のコンピューターで作業する場合は、以下の詳しい手順に従ってください。

## ローカルインストール

### 手順1：Gitをインストールする

リポジトリのクローン作成や変更の追跡には Git が必要です。

**Windows:**

- 次のサイトからダウンロードします： [git-scm.com](https://git-scm.com/download/win)
- 既定の設定でインストーラーを実行します

**macOS:**

- Homebrew でインストールします： `brew install git`
- または次のサイトからダウンロードします： [git-scm.com](https://git-scm.com/download/mac)

**Linux:**

```bash
# Debian/Ubuntu
sudo apt-get update
sudo apt-get install git

# Fedora
sudo dnf install git

# Arch
sudo pacman -S git
```

### 手順2：リポジトリをクローンする

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### 手順3：PythonとJupyterをインストールする

再現可能な授業環境の基準バージョンは **CPython 3.13.5**. です。コースの依存関係
プロファイルは Python 3.12 と、現在提供されている Python 3.13 のメンテナンスリリースにも対応しています。
CI では、Linux と Windows 上でこれらのバージョンと正確な基準バージョンを併せて確認します。

**セキュリティに関する注意:** 3.13.5 は古いパッチリリースであり、最新のセキュリティ
リリースではありません。レッスンに従うためだけに、既存のメンテナンス対象環境を
ダウングレードしないでください。新しい日常的な作業には、現在サポートされている 3.13 の最新パッチを使用してください。
正確な授業環境を再現する場合は、分離された 3.13.5 環境を使用してください。
公式インストーラーは、 [3.13.5 のリリースページ](https://www.python.org/downloads/release/python-3135/)
から入手できます。

コースの依存関係を古いグローバル Python 環境と組み合わせないでください。
Azure Machine Learning のレッスンには、別の環境と権限の
チェックリストがあります。 [レッスン19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. サポート対象の Python 3.13 インストーラーを次のサイトからダウンロードします： [python.org](https://www.python.org/downloads/)または、上記のリンク先にある基準バージョンのリリースを使用します。
2. インストール中に「Add Python to PATH」にチェックを入れます
3. インストールを確認します：

```bash
python --version
```

**macOS:**

```bash
# Homebrew installs a maintained 3.13 patch, not necessarily 3.13.5
brew install python@3.13

# Verify installation
python3.13 --version
```

**Linux:**

```bash
# Check your distribution's existing Python version
python3 --version
```

サポート対象の 3.12～/3.13 の範囲外の場合は、
ディストリビューションの手順または承認済みのバージョンマネージャーを使って、サポート対象のインタープリターをインストールしてください。
オペレーティングシステム独自の Python を置き換えないでください。macOS や/Linux では、
確認済みのインタープリターのコマンドを、 (たとえば `python3.13`) 以下の仮想環境を作成するコマンドの `python`
代わりに使用してください。

### 手順4：Python環境をセットアップする

依存関係を分離するため、仮想環境の使用をおすすめします。

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**コマンドプロンプト:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

組織によって PowerShell の有効化が制限されている場合は、ポリシーを変更せず、 `.\venv\Scripts\python.exe` 以降のコマンドでは `python` の代わりに使用してください。

### 手順5：Pythonパッケージをインストールする

仮想環境に、リポジトリに含まれている依存関係プロファイルをインストールします：

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` 直接依存するパッケージを一覧表示し、 `requirements.txt` 解決済みのバージョンを記録します。組織のパッケージ設定は、このリポジトリの外部に保管してください。トークンや非公開レジストリのアドレスをプロジェクトファイルにコピーしないでください。R のレッスンには別途 R のインストールと、 [セットアップガイド](3-Data-Visualization/R/README.md)に記載されているパッケージが必要です。Python パッケージをインストールしても R はインストールされません。

### 手順6：Node.jsとnpmをインストールする (クイズアプリの場合)

各アプリの **要件を満たす Node.js 22.24 または、それ以降のサポート対象の LTS バージョンと、 `engines` npm**, を使用してください。Node はクイズ、可視化の Web プロジェクト、PDF エクスポートに必要ですが、入門用 Python スクリプトには必要ありません。

**Windows/macOS:**

- 次のサイトからダウンロードします： [nodejs.org](https://nodejs.org/) (LTS バージョンを推奨)
- インストーラーを実行します

**Linux:**
お使いのディストリビューションまたは承認済みのバージョンマネージャーに応じた、 [Node.js の公式インストール手順](https://nodejs.org/en/download)
に従ってください。選択したバージョンがプロジェクトの
要件 `engines` を満たしていることを確認してください。ディストリビューションの既定の
パッケージは古い場合があります。確認していないダウンロードを、特権付きのシェルにパイプしないでください。

```bash
# Verify installation
node --version
npm --version
```

### 手順7：クイズアプリの依存関係をインストールする

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### 手順8：Docsifyをインストールする (任意)

ドキュメントをローカルで提供するには：

```bash
npm install -g docsify-cli
```

ローカルでホストすることは、オフラインで利用できるという意味ではありません。Docsify の CDN アセット、動画、外部リンク、クラウドサービスには引き続きネットワーク接続が必要です。

## インストールの確認

### PythonとJupyterをテストする

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

ブラウザーで Jupyter インターフェースが開きます。レッスンの `.ipynb` ファイルを開き、仮想環境の Python カーネルを選択します。実行する前にカーネルを再起動してください。 <strong>すべて実行</strong>. レッスンに記載された作業ディレクトリの手順に従ってください。多くのノートブックは、自身のディレクトリを基準にデータを読み込みます。

リポジトリのルートから、入門用のサンプルを確認します：

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

英語のノートブック、R、Web、クラウドに関する検証の範囲については、 [VALIDATION.md](VALIDATION.md) を参照してください。ローカルでのチェックが成功しても、有料の Azure 操作が検証されたことにはなりません。

### クイズアプリをテストする

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Vite が表示したアドレスを開きます。通常は `http://localhost:5173`です。そのポートが使用中の場合、Vite は別のポートを選択することがあります。

### ドキュメントサーバーをテストする

```bash
# From the root directory of the repository
docsify serve
```

ドキュメントは次のアドレスで利用できます： `http://localhost:3000`.

## VS Codeを使用する

VS Code の Python 拡張機能と Jupyter 拡張機能をインストールしてリポジトリを開き、 `venv`内にあるインタープリターを選択します。上記のローカルインストールと同じコマンドを使用できます。

リポジトリには `.devcontainer` 設定ファイルが含まれていません。作成する場合は、同じ依存関係プロファイルをインストールし、クラスで共有する前に動作を確認してください。「コンテナーで再度開く」だけでは、コースのセットアップは完了しません。

## 次のステップ

- カリキュラムの概要については、 [README.md](README.md) を確認してください
- 一般的なワークフローと例については、 [USAGE.md](USAGE.md) をお読みください
- 問題が発生した場合は、 [TROUBLESHOOTING.md](TROUBLESHOOTING.md) を確認してください
- コントリビュートする場合は、 [CONTRIBUTING.md](CONTRIBUTING.md) を確認してください

## ヘルプを受ける

問題が発生した場合：

1. 次の [TROUBLESHOOTING.md](TROUBLESHOOTING.md) ガイドを確認してください
2. 既存の [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. を検索してください [Discordコミュニティ](https://aka.ms/ds4beginners/discord)
4. に参加するか、問題の詳細を記載して新しい Issue を作成してください

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->