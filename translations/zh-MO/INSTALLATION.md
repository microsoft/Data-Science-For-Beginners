# 安裝指南

本指南將協助您設定環境，以便使用《初學者資料科學》課程教材。

## 目錄

- [先決條件](#prerequisites)
- [快速開始選項](#quick-start-options)
- [本機安裝](#local-installation)
- [驗證安裝](#verify-your-installation)

## 先決條件

開始之前，您應具備：

- 基本的命令列操作知識/終端機
- GitHub 帳戶 (免費)
- 初始設定所需的穩定網絡連線

## 快速開始選項

### 選項 1：GitHub Codespaces

GitHub Codespaces 會在瀏覽器中提供一部開發用機器。此存放庫沒有提供自訂的 Dev Container 設定，因此開啟 Codespace <strong>並不會</strong> 安裝課程所需的相依套件。

1. 前往 [存放庫](https://github.com/microsoft/Data-Science-For-Beginners)
2. 按一下 **Code** 下拉式選單
3. 選取 **Codespaces** 分頁
4. 按一下 **在 main 上建立 Codespace**
5. 等待環境初始化，然後在其終端機中按照下方第 3 至 5 步操作。

請查看帳戶的 Codespaces 使用額度，並在完成後停止 Codespace。透過瀏覽器進行開發固然方便，但超出使用額度的運算可能會產生費用。

### 選項 2：本機開發

如要在自己的電腦上操作，請按照以下詳細指示進行。

## 本機安裝

### 步驟 1：安裝 Git

您需要 Git 來複製存放庫及追蹤變更。

**Windows:**

- 從以下位置下載： [git-scm.com](https://git-scm.com/download/win)
- 使用預設設定執行安裝程式

**macOS:**

- 透過 Homebrew 安裝： `brew install git`
- 或從以下位置下載： [git-scm.com](https://git-scm.com/download/mac)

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

### 步驟 2：複製存放庫

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### 步驟 3：安裝 Python 和 Jupyter

可重現的教學基準版本為 **CPython 3.13.5**. 課程的相依性
設定檔亦支援 Python 3.12 及目前的 Python 3.13 維護版本；
CI 會在 Linux 和 Windows 上，連同指定的基準版本一併檢查這些版本。

**安全注意事項:** 3.13.5 是較舊的修補版本，並非最新的安全性
版本。請勿為了跟隨課程內容而將現有環境降級。
日常新工作建議使用目前受支援的 3.13 修補版本；如要重現該
教學基準，請使用獨立的 3.13.5 環境。
此 [3.13.5 版本頁面](https://www.python.org/downloads/release/python-3135/)
提供其官方安裝程式。

請勿將課程的相依套件與舊版全域 Python 環境混用。
Azure Machine Learning 課程有獨立的環境及權限
檢查清單，詳見 [第 19 課](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. 從以下位置下載受支援的 Python 3.13 安裝程式： [python.org](https://www.python.org/downloads/)，或使用上方連結的指定基準版本。
2. 安裝時，勾選「Add Python to PATH」
3. 驗證安裝：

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

如果版本不在受支援的 3.12 至/3.13 範圍內，請按照發行版的指示或使用認可的版本管理工具安裝受支援的直譯器。
按照發行版的指示或使用認可的版本管理工具安裝受支援的直譯器。
請勿替換作業系統本身的 Python。在 macOS 和/Linux 上，請使用
已驗證直譯器的命令 (例如 `python3.13`) 而非 `python`
來建立下方的虛擬環境。

### 步驟 4：設定 Python 環境

建議使用虛擬環境，將相依套件隔離。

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

如果貴機構限制 PowerShell 啟用功能，請勿變更其原則；在後續命令中請使用 `.\venv\Scripts\python.exe` 而非 `python` 。

### 步驟 5：安裝 Python 套件

將已納入版本控制的相依性設定檔安裝至虛擬環境：

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` 列出直接相依套件； `requirements.txt` 則記錄已解析的版本。請將貴機構的套件設定保留在此存放庫之外。請勿將權杖或私人套件庫地址複製到專案檔案中。R 課程需要獨立安裝 R，並安裝其 [設定指南](3-Data-Visualization/R/README.md)所列的套件；安裝 Python 套件並不會安裝 R。

### 步驟 6：安裝 Node.js 和 npm (適用於 Quiz App)

請使用 **Node.js 22.24，或符合各應用程式 `engines` 要求**, 的受支援較新 LTS 版本，並配合 npm 使用。Quiz、視覺化網頁專案及 PDF 匯出需要 Node；入門 Python 指令碼則不需要。

**Windows/macOS:**

- 從以下位置下載： [nodejs.org](https://nodejs.org/) (建議使用 LTS 版本)
- 執行安裝程式

**Linux:**
請按照 [Node.js 官方安裝指示](https://nodejs.org/en/download)
為您的發行版安裝，或使用認可的版本管理工具。請確認所選
版本符合專案的 `engines` 要求；發行版預設提供的
套件可能較舊。請勿將未經檢查的下載內容傳送至具特權的 Shell 執行。

```bash
# Verify installation
node --version
npm --version
```

### 步驟 7：安裝 Quiz App 相依套件

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### 步驟 8：安裝 Docsify (可選)

如要在本機提供文件服務：

```bash
npm install -g docsify-cli
```

本機託管並不等同離線運作：Docsify 的 CDN 資源、影片、外部連結及雲端服務仍需要網絡連線。

## 驗證安裝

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

瀏覽器應會開啟 Jupyter 介面。開啟一課的 `.ipynb` 檔案，並選取虛擬環境的 Python 核心。執行 <strong>全部</strong>. 之前，請先按照課程的工作目錄指示操作：許多 Notebook 會從其所在目錄載入資料。

在存放庫根目錄中，驗證入門範例：

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

請參閱 [VALIDATION.md](VALIDATION.md) ，了解英文 Notebook、R、網頁及雲端驗證的範圍。本機檢查結果為綠色，不代表已驗證付費的 Azure 操作。

### 測試 Quiz 應用程式

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

開啟 Vite 顯示的地址，通常是 `http://localhost:5173`。如果該連接埠正被使用，Vite 可能會選用其他連接埠。

### 測試文件伺服器

```bash
# From the root directory of the repository
docsify serve
```

文件應可在此處存取： `http://localhost:3000`.

## 使用 VS Code

安裝 VS Code 的 Python 和 Jupyter 擴充功能，開啟存放庫，並選取位於 `venv`中的直譯器。您可以使用與上方本機安裝相同的命令。

存放庫中沒有納入 `.devcontainer` 設定。如果您選擇建立設定，請安裝相同的相依性設定檔，並在與班級分享前完成驗證；單靠「在容器中重新開啟」並不足以完成整個課程的設定。

## 後續步驟

- 瀏覽 [README.md](README.md) 以了解課程概覽
- 閱讀 [USAGE.md](USAGE.md) 了解常見工作流程及範例
- 如遇到問題，請查閱 [TROUBLESHOOTING.md](TROUBLESHOOTING.md) 以尋求協助
- 如欲作出貢獻，請參閱 [CONTRIBUTING.md](CONTRIBUTING.md) 。

## 取得協助

如遇到問題：

1. 請查閱 [TROUBLESHOOTING.md](TROUBLESHOOTING.md) 指南
2. 搜尋現有的 [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. 加入我們的 [Discord 社群](https://aka.ms/ds4beginners/discord)
4. 提交新問題，並詳細說明您遇到的情況

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->