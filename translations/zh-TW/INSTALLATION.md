# 安裝指南

本指南將協助您設定環境，以使用「初學者資料科學」課程教材。

## 目錄

- [先決條件](#prerequisites)
- [快速入門選項](#quick-start-options)
- [本機安裝](#local-installation)
- [確認安裝](#verify-your-installation)

## 先決條件

開始之前，請先準備：

- 基本的命令列/終端機
- GitHub 帳戶 (免費)
- 可供初次設定使用的穩定網際網路連線

## 快速入門選項

### 選項 1：GitHub Codespaces

GitHub Codespaces 會在瀏覽器中提供開發機器。此儲存庫未提供自訂 Dev Container 設定，因此開啟 Codespace <strong>並不會</strong> 安裝課程所需的相依套件。

1. 前往 [儲存庫](https://github.com/microsoft/Data-Science-For-Beginners)
2. 按一下 **Code** 下拉式選單
3. 選取 **Codespaces** 索引標籤
4. 按一下 **Create codespace on main**
5. 等待環境初始化，然後在其終端機中按照下方步驟 3–5 操作。

請確認帳戶的 Codespaces 使用額度，並在完成後停止 Codespace。使用瀏覽器進行開發很方便，但超出額度的運算可能會產生費用。

### 選項 2：本機開發

若要在自己的電腦上作業，請按照下方的詳細指示操作。

## 本機安裝

### 步驟 1：安裝 Git

您需要 Git 才能複製儲存庫並追蹤變更。

**Windows:**

- 從此處下載： [git-scm.com](https://git-scm.com/download/win)
- 使用預設設定執行安裝程式

**macOS:**

- 透過 Homebrew 安裝： `brew install git`
- 或從此處下載： [git-scm.com](https://git-scm.com/download/mac)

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

可重現教學環境的基準版本為 **CPython 3.13.5**. 課程相依套件
設定檔也支援 Python 3.12 和目前的 Python 3.13 維護版本；
CI 會在 Linux 和 Windows 上，將這些版本與指定的基準版本一併檢查。

**安全性注意事項:** 3.13.5 是較舊的修補程式版本，並非最新的安全性
版本。請勿為了跟上課程而將現有環境降級。
日常新工作建議使用目前支援的 3.13 修補程式版本；若要重現該
指定教學基準環境，請使用隔離的 3.13.5 環境。
此 [3.13.5 發行版本頁面](https://www.python.org/downloads/release/python-3135/)
提供官方安裝程式。

請勿將課程相依套件與舊版全域 Python 環境混用。
Azure Machine Learning 課程有獨立的環境與權限
檢查清單，請參閱 [第 19 課](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. 從以下位置下載支援的 Python 3.13 安裝程式： [python.org](https://www.python.org/downloads/)或使用上方連結的指定基準版本。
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

如果版本不在支援的 3.12 至/3.13 範圍內，請依照發行版指示或使用核准的版本管理工具，安裝受支援的直譯器。
依照發行版的指示或使用核准的版本管理工具進行安裝。
請勿取代作業系統本身的 Python。在 macOS 和/Linux 上，請使用
已確認的直譯器命令 (例如 `python3.13`) 而非 `python`
來建立下方的虛擬環境。

### 步驟 4：設定 Python 環境

建議使用虛擬環境，讓相依套件彼此隔離。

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

如果組織限制了 PowerShell 啟用功能，請勿變更其原則；後續命令請改用 `.\venv\Scripts\python.exe` 而非 `python` 。

### 步驟 5：安裝 Python 套件

將儲存庫中已提交的相依套件設定檔安裝到虛擬環境：

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` 列出直接相依套件； `requirements.txt` 記錄解析後的版本。請將組織的套件設定留在此儲存庫之外。請勿將權杖或私人登錄位址複製到專案檔案中。R 課程需要另外安裝 R，並安裝其 [設定指南](3-Data-Visualization/R/README.md)中列出的套件；安裝 Python 套件並不會安裝 R。

### 步驟 6：安裝 Node.js 和 npm (適用於 Quiz App)

請使用 **Node.js 22.24，或符合各應用程式 `engines` 需求**, 的較新受支援 LTS 版本，並搭配 npm。Quiz App、視覺化網頁專案和 PDF 匯出需要 Node；入門 Python 指令碼則不需要。

**Windows/macOS:**

- 從此處下載： [nodejs.org](https://nodejs.org/) (建議使用 LTS 版本)
- 執行安裝程式

**Linux:**
請依照 [官方 Node.js 安裝指示](https://nodejs.org/en/download)
為您的發行版安裝，或使用核准的版本管理工具。請確認所選
版本符合專案的 `engines` 需求；發行版預設提供的
套件可能較舊。請勿將未經檢視的下載內容透過管線傳送至具管理員權限的 Shell。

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

### 步驟 8：安裝 Docsify (選用)

若要在本機提供文件服務：

```bash
npm install -g docsify-cli
```

本機託管不等於離線運作：Docsify 的 CDN 資產、影片、外部連結和雲端服務仍需要網路連線。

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

瀏覽器應會開啟 Jupyter 介面。開啟一課的 `.ipynb` 檔案，並選取虛擬環境的 Python 核心。執行 **Run All**. 前請遵循該課程的工作目錄指示：許多筆記本會依據自身所在目錄載入資料。

在儲存庫根目錄中，確認入門範例：

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

請參閱 [VALIDATION.md](VALIDATION.md) 了解英文筆記本、R、網頁和雲端驗證的範圍。本機檢查通過並不代表已驗證需付費的 Azure 作業。

### 測試測驗應用程式

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

開啟 Vite 顯示的網址，通常是 `http://localhost:5173`。如果該連接埠正在使用中，Vite 可能會改用其他連接埠。

### 測試文件伺服器

```bash
# From the root directory of the repository
docsify serve
```

文件應可在以下位置瀏覽： `http://localhost:3000`.

## 使用 VS Code

安裝 VS Code 的 Python 和 Jupyter 擴充功能，開啟儲存庫，並選取位於 `venv`中的直譯器。您可以使用與上方本機安裝相同的命令。

儲存庫中沒有提交 `.devcontainer` 設定。如果您選擇建立設定，請安裝相同的相依套件設定檔，並在與班級分享前確認無誤；僅使用「在容器中重新開啟」並不足以完成課程環境設定。

## 後續步驟

- 瀏覽 [README.md](README.md) 了解課程教材概觀
- 閱讀 [USAGE.md](USAGE.md) 了解常見工作流程和範例
- 遇到問題時，請查看 [TROUBLESHOOTING.md](TROUBLESHOOTING.md) 以尋找解決方式
- 若想參與貢獻，請參閱 [CONTRIBUTING.md](CONTRIBUTING.md) 。

## 取得協助

如果遇到問題：

1. 請查看 [TROUBLESHOOTING.md](TROUBLESHOOTING.md) 指南
2. 搜尋現有的 [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. 加入我們的 [Discord 社群](https://aka.ms/ds4beginners/discord)
4. 建立新 issue，並詳細說明您遇到的問題

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->