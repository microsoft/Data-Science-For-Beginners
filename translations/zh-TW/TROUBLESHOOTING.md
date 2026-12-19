# 疑難排解指南

本指南提供使用「初學者資料科學」課程教材時可能遇到的常見問題解決方法。

## 目錄

- [Python 與 Jupyter 問題](#python-and-jupyter-issues)
- [套件與相依性問題](#package-and-dependency-issues)
- [Jupyter Notebook 問題](#jupyter-notebook-issues)
- [測驗應用程式問題](#quiz-application-issues)
- [Git 與 GitHub 問題](#git-and-github-issues)
- [Docsify 文件問題](#docsify-documentation-issues)
- [資料與檔案問題](#data-and-file-issues)
- [效能問題](#performance-issues)
- [取得更多協助](#getting-additional-help)

## Python 與 Jupyter 問題

### 找不到 Python 或版本不正確

**問題:** `python: command not found` 或 Python 版本不正確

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

1. 從 [python.org](https://www.python.org/)
2. 重新安裝 Python，並在安裝時勾選「將 Python 加入 PATH」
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

**問題:** 「找不到核心」或「核心持續停止運作」

**解決方法:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**問題:** Jupyter 中的 Python 版本不正確

**解決方法:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## 套件與相依性問題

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

檢查系統時鐘、Proxy 設定和憑證鏈。在受管理的網路上，請向管理員索取核准的套件設定和 CA 憑證。請保持啟用憑證驗證；不要使用 `--trusted-host` 來略過失敗的信任檢查。不要將私人套件來源位址或憑證複製到課程檔案中。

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

**問題:** `jupyter lab` 找不到命令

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

3. 儲存一份工作副本後，關閉並重新開啟 JupyterLab。如果檔案本身不是有效的 JSON，清除瀏覽器快取也無法修復；請將檔案與原始儲存庫版本比對，但不要覆寫尚未儲存的工作。

### 儲存格無法執行

**問題:** 儲存格卡在「In [*]」，或執行時間過長

**解決方法:**

1. <strong>中斷核心</strong>: 按一下「Interrupt」按鈕，或按下 `I, I`
2. <strong>重新啟動核心</strong>: Kernel 選單 → Restart
3. <strong>檢查是否有無限迴圈</strong> 在你的程式碼中
4. <strong>清除輸出</strong>: Cell → All Output → Clear

### 圖表未顯示

**問題:** `matplotlib` 圖表未顯示在 Notebook 中

**解決方法:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**選用互動式圖表:** 使用下列僅限 Notebook 的 magic 指令前，請先在環境中安裝相容的 `ipympl` 後端。標準課程檢查使用靜態圖表，不需要此項目。

```python
%matplotlib widget
```

## 測驗應用程式問題

### npm ci 失敗

**問題:** 執行時發生錯誤 `npm ci`

**解決方法:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

保留已納入版本控制的鎖定檔。請勿刪除它，也不要使用 `--legacy-peer-deps` 來掩蓋相依性衝突。如果錯誤與驗證或網路有關，請使用組織核准的套件設定。提出支援請求時，請附上完整錯誤訊息和執行階段版本，但請移除權杖和私人主機詳細資訊。

### 測驗應用程式無法啟動

**問題:** `npm run serve` 執行失敗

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

### 連接埠已在使用中

**問題:** 測驗應用程式的預設連接埠 5173 已在使用中。

**解決方法:** 使用 Vite 顯示的位址；Vite 可能會選擇其他連接埠。你也可以明確指定未使用的連接埠。請勿只為了空出連接埠，就終止與此無關的應用程式。

```bash
# From quiz-app
npm run serve -- --port 5174
```

### 測驗無法載入或頁面空白

**問題:** 測驗應用程式已載入，但顯示空白頁面

**解決方法:**

1. 檢查瀏覽器主控台是否有錯誤 (F12)
2. 清除瀏覽器快取和 Cookie
3. 改用其他瀏覽器
4. 確認已啟用 JavaScript
5. 檢查是否有廣告封鎖器造成干擾

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git 與 GitHub 問題

### 無法辨識 Git

**問題:** `git: command not found`

**解決方法:**

**Windows:**

- 從以下網站安裝 Git： [git-scm.com](https://git-scm.com/)
- 安裝後重新啟動終端機

**macOS:**

> **注意:** 如果尚未安裝 Homebrew，請按照以下網址的指示 [https://brew.sh/](https://brew.sh/) 先行安裝。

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

### 複製失敗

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

### 找不到 Docsify 命令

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

**問題:** 圖片顯示為連結失效圖示

**解決方法:**

1. 確認圖片路徑為相對路徑
2. 確認儲存庫中有圖片檔案
3. 清除瀏覽器快取
4. 確認檔案副檔名相符 (部分系統會區分大小寫)

## 資料與檔案問題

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

### 大型資料集造成的記憶體錯誤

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

### Notebook 執行效能緩慢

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

4. **抽樣大型資料集:**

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

1. 查看本疑難排解指南
2. 搜尋 [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. 參閱 [INSTALLATION.md](INSTALLATION.md) 和 [USAGE.md](USAGE.md)
4. 嘗試在線上搜尋錯誤訊息

### 如何尋求協助

建立 Issue 或尋求協助時，請提供：

1. <strong>作業系統</strong>: Windows、macOS 或 Linux (所使用的發行版)
2. **Python 版本**: 執行 `python --version`
3. <strong>錯誤訊息</strong>: 複製完整錯誤訊息
4. <strong>重現步驟</strong>: 錯誤發生前執行的操作
5. <strong>已嘗試的方法</strong>: 已嘗試過的解決方法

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
- **Discord**: [在專屬頻道詢問課程或設定問題](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [問答論壇](https://docs.microsoft.com/answers/)

### 相關文件

- [INSTALLATION.md](INSTALLATION.md) - 設定說明
- [USAGE.md](USAGE.md) - 如何使用課程教材
- [CONTRIBUTING.md](CONTRIBUTING.md) - 如何貢獻
- [README.md](README.md) - 專案概覽

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->