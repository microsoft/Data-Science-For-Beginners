# 疑難排解指南

本指南提供常見問題的解決方法，助你處理使用「初學者資料科學」課程時可能遇到的問題。

## 目錄

- [Python 和 Jupyter 問題](#python-and-jupyter-issues)
- [套件和相依性問題](#package-and-dependency-issues)
- [Jupyter Notebook 問題](#jupyter-notebook-issues)
- [測驗應用程式問題](#quiz-application-issues)
- [Git 和 GitHub 問題](#git-and-github-issues)
- [Docsify 文件問題](#docsify-documentation-issues)
- [資料和檔案問題](#data-and-file-issues)
- [效能問題](#performance-issues)
- [取得更多協助](#getting-additional-help)

## Python 和 Jupyter 問題

### 找不到 Python 或版本錯誤

**問題:** `python: command not found` 或 Python 版本錯誤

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

**Windows 解決方法:**

1. 從以下網站重新安裝 Python： [python.org](https://www.python.org/)
2. 安裝時，勾選「Add Python to PATH」
3. 重新啟動終端機/命令提示字元

### 虛擬環境啟用問題

**問題:** 無法啟用虛擬環境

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

**確認是否已啟用:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter 核心問題

**問題:** 「找不到核心」或「核心不斷停止」

**解決方法:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**問題:** Jupyter 中的 Python 版本錯誤

**解決方法:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## 套件和相依性問題

### 匯入錯誤

**問題:** `ModuleNotFoundError: No module named 'pandas'` (或其他套件)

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

### pip 安裝失敗

**問題:** `pip install` 因權限錯誤而失敗

**解決方法:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**問題:** `pip install` 因 SSL 憑證錯誤而失敗

**解決方法:**

檢查系統時鐘、Proxy 設定和憑證鏈。在受管理的網絡上，請向管理員索取已批准的套件設定和 CA 憑證。請保持啟用憑證驗證；不要使用 `--trusted-host` 來繞過失敗的信任檢查。不要將私人套件來源網址或認證資料複製到課程檔案中。

### 套件版本衝突

**問題:** 套件版本不相容

**解決方法:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook 問題

### Jupyter 無法啟動

**問題:** `jupyter lab` 找不到指令

**解決方法:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook 無法載入或儲存

**問題:** 「Notebook 載入失敗」或儲存錯誤

**解決方法:**

1. 檢查檔案權限

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. 檢查檔案是否損毀

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. 儲存一份工作副本後，關閉並重新開啟 JupyterLab。如果檔案本身不是有效的 JSON，清除瀏覽器快取也無法修復；請將檔案與原始程式碼庫版本比較，但不要覆寫尚未儲存的工作。

### 儲存格無法執行

**問題:** 儲存格停留在「In [*]」或執行時間過長

**解決方法:**

1. <strong>中斷核心</strong>: 按一下「Interrupt」按鈕或按 `I, I`
2. <strong>重新啟動核心</strong>: Kernel 選單 → Restart
3. <strong>檢查是否有無限迴圈</strong> 出現在你的程式碼中
4. <strong>清除輸出</strong>: Cell → All Output → Clear

### 圖表未顯示

**問題:** `matplotlib` 圖表沒有在 Notebook 中顯示

**解決方法:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**互動式圖表（選用）:** 使用以下僅適用於 Notebook 的 magic 指令前，請先在你的環境中安裝相容的 `ipympl` 後端。課程的標準檢查會使用靜態圖表，無需安裝此項。

```python
%matplotlib widget
```

## 測驗應用程式問題

### npm ci 失敗

**問題:** 執行期間發生錯誤 `npm ci`

**解決方法:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

保留已納入程式碼庫的 lockfile。不要刪除它，也不要使用 `--legacy-peer-deps` 來掩蓋相依性衝突。如果錯誤與驗證或網絡有關，請使用機構批准的套件設定。提交支援請求時，請附上確切錯誤訊息和執行環境版本，但須移除 token 和私人主機詳細資料。

### 測驗應用程式無法啟動

**問題:** `npm run serve` 失敗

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

### 連接埠已被使用

**問題:** 測驗應用程式的預設連接埠 5173 已被使用。

**解決方法:** 使用 Vite 顯示的網址；它可能會改用另一個連接埠。你也可以明確選擇一個未被使用的連接埠。不要只為了騰出連接埠而終止無關的應用程式。

```bash
# From quiz-app
npm run serve -- --port 5174
```

### 測驗無法載入或頁面空白

**問題:** 測驗應用程式載入後顯示空白頁面

**解決方法:**

1. 檢查瀏覽器主控台是否有錯誤 (F12)
2. 清除瀏覽器快取和 Cookie
3. 試用其他瀏覽器
4. 確保已啟用 JavaScript
5. 檢查是否有廣告攔截器造成干擾

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git 和 GitHub 問題

### 無法辨識 Git

**問題:** `git: command not found`

**解決方法:**

**Windows:**

- 從以下網站安裝 Git： [git-scm.com](https://git-scm.com/)
- 安裝後重新啟動終端機

**macOS:**

> **注意:** 如果你尚未安裝 Homebrew，請先按照以下網址的指示 [https://brew.sh/](https://brew.sh/) 安裝 Homebrew。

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

### 複製存放庫失敗

**問題:** `git clone` 因驗證錯誤而失敗

**解決方法:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### 權限遭拒 (publickey)

**問題:** SSH 金鑰驗證失敗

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

## Docsify 文件問題

### 找不到 Docsify 指令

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

### 文件無法載入

**問題:** Docsify 可以提供服務，但內容無法載入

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

### 圖片未顯示

**問題:** 圖片顯示為損壞連結圖示

**解決方法:**

1. 檢查圖片路徑是否為相對路徑
2. 確保程式碼庫中有圖片檔案
3. 清除瀏覽器快取
4. 確認檔案副檔名相符 (部分系統會區分大小寫)

## 資料和檔案問題

### 找不到檔案錯誤

**問題:** `FileNotFoundError` 載入資料時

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

### CSV 讀取錯誤

**問題:** 讀取 CSV 檔案時發生錯誤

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

### 大型資料集的記憶體錯誤

**問題:** `MemoryError` 載入大型檔案時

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

## 效能問題

### Notebook 執行緩慢

**問題:** Notebook 執行速度非常慢

**解決方法:**

1. <strong>重新啟動核心並清除輸出</strong>
   - Kernel → Restart & Clear Output

2. **關閉未使用的 Notebook**

3. **最佳化程式碼:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **使用大型資料集的樣本:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### 瀏覽器當機

**問題:** 瀏覽器當機或沒有回應

**解決方法:**

1. 關閉未使用的分頁
2. 清除瀏覽器快取
3. 增加瀏覽器記憶體 (Chrome： `chrome://settings/system`)
4. 改用 JupyterLab：

```bash
pip install jupyterlab
jupyter lab
```

## 取得更多協助

### 尋求協助前

1. 查閱本疑難排解指南
2. 搜尋 [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. 查閱 [INSTALLATION.md](INSTALLATION.md) 和 [USAGE.md](USAGE.md)
4. 嘗試在網上搜尋錯誤訊息

### 如何尋求協助

建立 issue 或尋求協助時，請提供以下資料：

1. <strong>作業系統</strong>: Windows、macOS 或 Linux (以及發行版)
2. **Python 版本**: 執行 `python --version`
3. <strong>錯誤訊息</strong>: 複製完整的錯誤訊息
4. <strong>重現步驟</strong>: 錯誤發生前你做了甚麼
5. <strong>你已嘗試的方法</strong>: 你已嘗試過的解決方法

**範例:**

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

### 社群資源

- **GitHub Issues**: [回報可重現的課程或範例錯誤](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [在專屬頻道提出課程或設定方面的問題](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [問答論壇](https://docs.microsoft.com/answers/)

### 相關文件

- [INSTALLATION.md](INSTALLATION.md) - 設定指示
- [USAGE.md](USAGE.md) - 如何使用課程
- [CONTRIBUTING.md](CONTRIBUTING.md) - 如何作出貢獻
- [README.md](README.md) - 專案概覽

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->