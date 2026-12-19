# 安裝指南

本指南會協助你設定環境，以使用《初學者資料科學》課程教材。

## 目錄

- [先決條件](#prerequisites)
- [快速開始選項](#quick-start-options)
- [本機安裝](#local-installation)
- [確認安裝](#verify-your-installation)

## 先決條件

開始之前，你應準備好：

- 對命令列有基本認識/終端機
- GitHub 帳戶 (免費)
- 初次設定時需要穩定的網絡連線

## 快速開始選項

### 選項 1：GitHub Codespaces

GitHub Codespaces 會在瀏覽器中提供一部開發用電腦。此儲存庫沒有提供自訂 Dev Container 設定，因此開啟 Codespace 並 <strong>不會</strong> 安裝課程的相依套件。

1. 前往 [儲存庫](https://github.com/microsoft/Data-Science-For-Beginners)
2. 按一下 **Code** 下拉式選單
3. 選取 **Codespaces** 分頁
4. 按一下 **Create codespace on main**
5. 等待環境完成初始化，然後在其終端機中按照下方第 3 至 5 步操作。

請查看帳戶的 Codespaces 使用額度，並在完成後停止 Codespace。使用瀏覽器開發很方便，但超出額度的運算用量可能會產生費用。

### 選項 2：本機開發

如要在自己的電腦上工作，請按照下方的詳細指示操作。

## 本機安裝

### 步驟 1：安裝 Git

你需要 Git 才能複製儲存庫並追蹤所作的變更。

**Windows:**

- 從以下網址下載： [git-scm.com](https://git-scm.com/download/win)
- 使用預設設定執行安裝程式

**macOS:**

- 透過 Homebrew 安裝： `brew install git`
- 或從以下網址下載： [git-scm.com](https://git-scm.com/download/mac)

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

### 步驟 2：複製儲存庫

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### 步驟 3：安裝 Python 和 Jupyter

可重現的教學基準版本為 **CPython 3.13.5**. 課程相依套件
設定檔亦支援 Python 3.12 及目前的 Python 3.13 維護版本；
CI 會在 Linux 和 Windows 上，連同確切的基準版本一併檢查這些版本。

**安全提示:** 3.13.5 是較舊的修補程式版本，並非最新的安全性
版本。請勿只為了跟從課程而降級現有且受維護的環境。
如要開始日常使用，建議採用目前受支援的 3.13 修補程式版本；如要重現
確切的教學基準版本，請使用獨立的 3.13.5 環境。
此 [3.13.5 發行版本頁面](https://www.python.org/downloads/release/python-3135/)
提供官方安裝程式。

請勿將課程相依套件與舊版全域 Python 環境混用。
Azure Machine Learning 課程有獨立的環境及權限
檢查清單，請參閱 [第 19 課](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. 從以下網址下載受支援的 Python 3.13 安裝程式： [python.org](https://www.python.org/downloads/)；或使用上方連結的確切基準版本。
2. 安裝時，請勾選「Add Python to PATH」
3. 確認安裝：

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

如果版本不在受支援的 3.12/至 3.13 範圍內，請按照所用發行版的指示或透過認可的版本管理工具，安裝受支援的直譯器。
請勿取代作業系統本身的 Python。在 macOS
和/Linux 上，請使用
已驗證直譯器的指令 (例如 `python3.13`) 而非 `python`
來建立下方的虛擬環境。

### 步驟 4：設定 Python 環境

建議使用虛擬環境，將相依套件分隔開來。

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**命令提示字元:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

如果你的機構限制 PowerShell 啟用，請勿更改其原則；在後續指令中請使用 `.\venv\Scripts\python.exe` 而非 `python` 。

### 步驟 5：安裝 Python 套件

將已納入版本控制的相依套件設定檔安裝至虛擬環境：

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` 列出直接相依套件； `requirements.txt` 記錄已解析的版本。請將機構的套件設定留在此儲存庫以外。請勿將權杖或私人登錄位址複製到專案檔案中。R 課程需要另外安裝 R，以及其 [設定指南](3-Data-Visualization/R/README.md)中列出的套件；安裝 Python 套件並不會安裝 R。

### 步驟 6：安裝 Node.js 和 npm (適用於測驗應用程式)

請使用 **Node.js 22.24 或符合各應用程式 `engines` 要求**, 的較新受支援 LTS 版本，並搭配 npm。測驗、視覺化網頁專案和 PDF 匯出功能需要 Node；入門 Python 指令碼則不需要。

**Windows/macOS:**

- 從以下網址下載： [nodejs.org](https://nodejs.org/) (建議使用 LTS 版本)
- 執行安裝程式

**Linux:**
請按照 [Node.js 官方安裝指示](https://nodejs.org/en/download)
為你的發行版安裝，或使用認可的版本管理工具。請確認所選
版本符合專案的 `engines` 要求；發行版提供的預設
套件可能較舊。請勿將未經檢查的下載內容直接傳送至具管理員權限的 Shell。

```bash
# Verify installation
node --version
npm --version
```

### 步驟 7：安裝測驗應用程式相依套件

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### 步驟 8：安裝 Docsify (選用)

如要在本機提供文件：

```bash
npm install -g docsify-cli
```

本機託管並不等同離線使用：Docsify 的 CDN 資源、影片、外部連結和雲端服務仍需要網絡連線。

## 確認安裝

### 測試 Python 和 Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

瀏覽器應會開啟 Jupyter 介面。請開啟某一課的 `.ipynb` 檔案，並選取虛擬環境中的 Python 核心。執行 <strong>全部</strong>. 之前，請先重新啟動核心。請按照課程的工作目錄指示操作：許多筆記本會以自身所在目錄作為基準來載入資料。

在儲存庫根目錄中，確認入門範例：

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

請參閱 [VALIDATION.md](VALIDATION.md) ，了解英文筆記本、R、網頁及雲端驗證的範圍。本機檢查全部通過，並不代表已驗證需付費的 Azure 操作。

### 測試測驗應用程式

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

開啟 Vite 顯示的網址，通常是 `http://localhost:5173`。如果該連接埠已被使用，Vite 可能會選用其他連接埠。

### 測試文件伺服器

```bash
# From the root directory of the repository
docsify serve
```

文件應可透過以下網址瀏覽： `http://localhost:3000`.

## 使用 VS Code

安裝 VS Code 的 Python 和 Jupyter 擴充功能，開啟儲存庫，並選取位於 `venv`中的直譯器。你可以使用與上方本機安裝相同的指令。

儲存庫中沒有已納入版本控制的 `.devcontainer` 設定。如果你選擇建立設定，請安裝相同的相依套件設定檔，並在與班級分享前先行驗證；單靠「Reopen in Container」並不足以完成課程設定。

## 後續步驟

- 瀏覽 [README.md](README.md) 了解課程教材概覽
- 閱讀 [USAGE.md](USAGE.md) 了解常見工作流程和範例
- 遇到問題時，請查看 [TROUBLESHOOTING.md](TROUBLESHOOTING.md) 以尋找解決方法
- 如想作出貢獻，請參閱 [CONTRIBUTING.md](CONTRIBUTING.md) 。

## 取得協助

如果遇到問題：

1. 請查看 [TROUBLESHOOTING.md](TROUBLESHOOTING.md) 指南
2. 搜尋現有的 [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. 加入我們的 [Discord 社群](https://aka.ms/ds4beginners/discord)
4. 並建立新問題，詳細說明你遇到的問題

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->