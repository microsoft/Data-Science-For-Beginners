# トラブルシューティングガイド

このガイドでは、「初学者向けデータサイエンス」カリキュラムの利用中によく発生する問題の解決方法を紹介します。

## 目次

- [PythonとJupyterの問題](#python-and-jupyter-issues)
- [パッケージと依存関係の問題](#package-and-dependency-issues)
- [Jupyter Notebookの問題](#jupyter-notebook-issues)
- [クイズアプリケーションの問題](#quiz-application-issues)
- [GitとGitHubの問題](#git-and-github-issues)
- [Docsifyドキュメントの問題](#docsify-documentation-issues)
- [データとファイルの問題](#data-and-file-issues)
- [パフォーマンスの問題](#performance-issues)
- [追加のサポートを受ける](#getting-additional-help)

## PythonとJupyterの問題

### Pythonが見つからない、またはバージョンが違う

**問題:** `python: command not found` またはPythonのバージョンが違う

**解決方法:**

```bash
# Check Python version
python --version
python3 --version

# If Python 3 is installed as 'python3', create an alias
# On macOS/Linux, add to ~/.bashrc or ~/.zshrc:
alias python=python3
alias pip=pip3

# Or use python3 explicitly
python3 -m pip install jupyter
```

**Windowsでの解決方法:**

1. Pythonを再インストールします。 [python.org](https://www.python.org/)
2. インストール中に「Add Python to PATH」にチェックを入れます
3. ターミナルを再起動します/コマンドプロンプト

### 仮想環境を有効化できない

**問題:** 仮想環境を有効化できない

**解決方法:**

**Windows:**

```powershell
# Activate if your organization's policy permits it
.\venv\Scripts\Activate.ps1

# Otherwise invoke the environment directly; no policy change is needed
.\venv\Scripts\python.exe -m pip check
```

**macOS/Linux:**

```bash
# Source the activation file; it does not need executable permission
source venv/bin/activate
```

**有効化を確認する:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyterカーネルの問題

**問題:** 「カーネルが見つかりません」または「カーネルが繰り返し停止します」

**解決方法:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**問題:** JupyterでPythonのバージョンが違う

**解決方法:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## パッケージと依存関係の問題

### インポートエラー

**問題:** `ModuleNotFoundError: No module named 'pandas'` (またはその他のパッケージ)

**解決方法:**

```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install missing package
pip install pandas

# Install all common packages
python -m pip install -r requirements.txt

# Verify installation
python -c "import pandas; print(pandas.__version__)"
```

### Pipのインストールに失敗する

**問題:** `pip install` 権限エラーで失敗する

**解決方法:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**問題:** `pip install` SSL証明書エラーで失敗する

**解決方法:**

システム時刻、プロキシ設定、証明書チェーンを確認してください。管理されたネットワークを利用している場合は、承認済みのパッケージ設定とCA証明書について管理者に問い合わせてください。証明書の検証は有効のままにしてください。失敗する信頼性チェックを回避するために `--trusted-host` を使用しないでください。非公開のフィードアドレスや認証情報をコースのファイルにコピーしないでください。

### パッケージのバージョンの競合

**問題:** 互換性のないパッケージのバージョン

**解決方法:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebookの問題

### Jupyterが起動しない

**問題:** `jupyter lab` コマンドが見つからない

**解決方法:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### ノートブックを読み込めない、または保存できない

**問題:** 「ノートブックを読み込めませんでした」または保存エラー

**解決方法:**

1. ファイルのアクセス許可を確認する

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. ファイルが破損していないか確認する

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. 作業内容のコピーを保存してから、JupyterLabを終了して再起動してください。ファイル自体が無効なJSONの場合、ブラウザーのキャッシュを消去しても修復されません。未保存の作業を上書きしないように注意しながら、元のリポジトリのバージョンと比較してください。

### セルを実行できない

**問題:** セルが「In [*]」のまま停止する、または実行に非常に時間がかかる

**解決方法:**

1. <strong>カーネルを中断する</strong>: 「Interrupt」ボタンをクリックするか、 `I, I`
2. <strong>カーネルを再起動する</strong>: 「Kernel」メニュー →「Restart」
3. <strong>無限ループがないか確認する</strong> コード内に
4. <strong>出力を消去する</strong>: 「Cell」→「All Output」→「Clear」

### プロットが表示されない

**問題:** `matplotlib` ノートブックにプロットが表示されない

**解決方法:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**対話型プロット（任意）:** 互換性のあるものをインストールします `ipympl` 以下のノートブック専用マジックを使う前に、環境にバックエンドをインストールしてください。標準のコース確認では静的プロットを使用するため、これは必要ありません。

```python
%matplotlib widget
```

## クイズアプリケーションの問題

### npm ciが失敗する

**問題:** 実行中のエラー `npm ci`

**解決方法:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

リポジトリに登録されているロックファイルをそのまま使用してください。削除したり、依存関係の競合を隠すために `--legacy-peer-deps` を使用したりしないでください。認証またはネットワークが原因のエラーの場合は、組織で承認されているパッケージ設定を使用してください。サポートを依頼する際は、正確なエラーと実行環境のバージョンを記載し、トークンや非公開ホストの詳細は削除してください。

### クイズアプリが起動しない

**問題:** `npm run serve` 失敗する

**解決方法:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### ポートがすでに使用されている

**問題:** クイズアプリのデフォルトポート5173がすでに使用されています。

**解決方法:** Viteが表示するアドレスを使用してください。別のポートが選ばれる場合があります。または、明示的に未使用のポートを選択してください。ポートを空けるためだけに、無関係なアプリケーションを終了しないでください。

```bash
# From quiz-app
npm run serve -- --port 5174
```

### クイズが読み込まれない、またはページが真っ白になる

**問題:** クイズアプリは読み込まれるが、ページが真っ白になる

**解決方法:**

1. ブラウザーのコンソールでエラーを確認する (F12)
2. ブラウザーのキャッシュとCookieを消去する
3. 別のブラウザーを試す
4. JavaScriptが有効になっていることを確認する
5. 広告ブロッカーが妨げていないか確認する

```bash
# Rebuild the app
npm run build
npm run serve
```

## GitとGitHubの問題

### Gitが認識されない

**問題:** `git: command not found`

**解決方法:**

**Windows:**

- Gitを次のサイトからインストールします [git-scm.com](https://git-scm.com/)
- インストール後、ターミナルを再起動します

**macOS:**

> **注意:** Homebrewがインストールされていない場合は、次の手順に従って [https://brew.sh/](https://brew.sh/) まずインストールしてください。

```bash
# Install via Homebrew
brew install git

# Or install Xcode Command Line Tools
xcode-select --install
```

**Linux:**

```bash
sudo apt-get install git  # Debian/Ubuntu
sudo dnf install git      # Fedora
```

### クローンに失敗する

**問題:** `git clone` 認証エラーで失敗する

**解決方法:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### アクセスが拒否されました (publickey)

**問題:** SSHキー認証に失敗する

**解決方法:**

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add key to ssh-agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Add public key to GitHub
# Copy key: cat ~/.ssh/id_ed25519.pub
# Add at: https://github.com/settings/keys
```

## Docsifyドキュメントの問題

### Docsifyコマンドが見つからない

**問題:** `docsify: command not found`

**解決方法:**

```bash
# Install globally
npm install -g docsify-cli

# If permission error on macOS/Linux
sudo npm install -g docsify-cli

# Verify installation
docsify --version

# If still not found, add npm global path
# Find npm global path
npm config get prefix

# Add to PATH (add to ~/.bashrc or ~/.zshrc)
export PATH="$PATH:/usr/local/bin"
```

### ドキュメントが読み込まれない

**問題:** Docsifyは起動するが、コンテンツが読み込まれない

**解決方法:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### 画像が表示されない

**問題:** 画像が壊れたリンクアイコンで表示される

**解決方法:**

1. 画像のパスが相対パスになっていることを確認する
2. 画像ファイルがリポジトリ内にあることを確認する
3. ブラウザーのキャッシュを消去する
4. ファイル拡張子が一致していることを確認する (一部のシステムでは大文字と小文字が区別されます)

## データとファイルの問題

### ファイルが見つからないエラー

**問題:** `FileNotFoundError` データの読み込み時に

**解決方法:**

```python
import os

# Check current working directory
print(os.getcwd())

# Use absolute path
data_path = os.path.join(os.getcwd(), 'data', 'filename.csv')
df = pd.read_csv(data_path)

# Or use relative path from notebook location
df = pd.read_csv('../data/filename.csv')

# Verify file exists
print(os.path.exists('data/filename.csv'))
```

### CSVの読み込みエラー

**問題:** CSVファイルの読み込みエラー

**解決方法:**

```python
import pandas as pd

# Try different encodings
df = pd.read_csv('file.csv', encoding='utf-8')
# or
df = pd.read_csv('file.csv', encoding='latin-1')
# or
df = pd.read_csv('file.csv', encoding='ISO-8859-1')

# Handle missing values
df = pd.read_csv('file.csv', na_values=['NA', 'N/A', ''])

# Specify delimiter if not comma
df = pd.read_csv('file.csv', delimiter=';')
```

### 大規模なデータセットでメモリエラーが発生する

**問題:** `MemoryError` 大きなファイルの読み込み時に

**解決方法:**

```python
# Aggregate each chunk without keeping the whole file in memory
chunk_size = 10000
row_count = 0
value_total = 0.0
for chunk in pd.read_csv('large_file.csv', usecols=['value'], chunksize=chunk_size):
    row_count += len(chunk)
    value_total += chunk['value'].sum()
print(f"Rows: {row_count}; total value: {value_total}")

# Or read specific columns only
df = pd.read_csv('file.csv', usecols=['col1', 'col2'])

# Use more efficient data types
df = pd.read_csv('file.csv', dtype={'column_name': 'int32'})
```

## パフォーマンスの問題

### ノートブックの動作が遅い

**問題:** ノートブックの実行が非常に遅い

**解決方法:**

1. <strong>カーネルを再起動して出力を消去する</strong>
   - 「Kernel」→「Restart & Clear Output」

2. <strong>使用していないノートブックを閉じる</strong>

3. **コードを最適化する:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **大規模なデータセットをサンプリングする:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### ブラウザーがクラッシュする

**問題:** ブラウザーがクラッシュする、または応答しなくなる

**解決方法:**

1. 使用していないタブを閉じる
2. ブラウザーのキャッシュを消去する
3. ブラウザーのメモリを増やす (Chromeの場合： `chrome://settings/system`)
4. 代わりにJupyterLabを使用する：

```bash
pip install jupyterlab
jupyter lab
```

## 追加のサポートを受ける

### サポートを依頼する前に

1. このトラブルシューティングガイドを確認する
2. 検索する [GitHubのIssue](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. 確認する [INSTALLATION.md](INSTALLATION.md) と [USAGE.md](USAGE.md)
4. エラーメッセージをオンラインで検索してみる

### サポートの依頼方法

Issueを作成したり、サポートを依頼したりする際は、次の情報を含めてください。

1. <strong>オペレーティングシステム</strong>: Windows、macOS、またはLinux (使用しているディストリビューション)
2. **Pythonのバージョン**: 次のコマンドを実行します `python --version`
3. <strong>エラーメッセージ</strong>: エラーメッセージ全体をコピーする
4. <strong>再現手順</strong>: エラーが発生する前に行った操作
5. <strong>試したこと</strong>: すでに試した解決方法

**例:**

```markdown
**Operating System:** Paste your operating system name and version
**Python Version:** Paste the output of `python --version`
**Error Message:** ModuleNotFoundError: No module named 'pandas'
**Steps to Reproduce:**
1. Activated virtual environment
2. Started Jupyter notebook
3. Tried to import pandas

**What I've Tried:**
- Installed the course requirements in the active environment
- Restarted Jupyter
```

### コミュニティのリソース

- **GitHubのIssue**: [再現可能なレッスンやサンプルのバグを報告する](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [専用チャンネルでコースやセットアップに関する質問をする](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Q&Aフォーラム](https://docs.microsoft.com/answers/)

### 関連ドキュメント

- [INSTALLATION.md](INSTALLATION.md) - セットアップ手順
- [USAGE.md](USAGE.md) - カリキュラムの使い方
- [CONTRIBUTING.md](CONTRIBUTING.md) - 貢献する方法
- [README.md](README.md) - プロジェクトの概要

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->