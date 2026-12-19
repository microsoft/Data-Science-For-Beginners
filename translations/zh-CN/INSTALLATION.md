# 安装指南

本指南将帮助你设置环境，以便使用《数据科学入门》课程。

## 目录

- [先决条件](#prerequisites)
- [快速开始选项](#quick-start-options)
- [本地安装](#local-installation)
- [验证安装](#verify-your-installation)

## 先决条件

开始之前，你应具备：

- 对命令行的基本了解/终端
- GitHub 账户 (免费)
- 用于初始设置的稳定互联网连接

## 快速开始选项

### 选项 1：GitHub Codespaces

GitHub Codespaces 会在浏览器中提供一台开发计算机。此仓库未提供自定义 Dev Container 配置，因此打开 Codespace 并 <strong>不会</strong> 安装课程所需的依赖项。

1. 前往 [仓库](https://github.com/microsoft/Data-Science-For-Beginners)
2. 点击 **Code** 下拉菜单
3. 选择 **Codespaces** 选项卡
4. 点击 **在 main 上创建 codespace**
5. 等待环境初始化，然后在其终端中执行下方第 3 至第 5 步。

查看账户的 Codespaces 使用额度，并在完成后停止 Codespace。通过浏览器开发很方便，但超出额度使用计算资源可能会产生费用。

### 选项 2：本地开发

如果要在自己的计算机上操作，请按照下方的详细说明进行。

## 本地安装

### 第 1 步：安装 Git

克隆仓库并跟踪更改需要 Git。

**Windows:**

- 从以下网址下载： [git-scm.com](https://git-scm.com/download/win)
- 使用默认设置运行安装程序

**macOS:**

- 通过 Homebrew 安装： `brew install git`
- 或者从以下网址下载： [git-scm.com](https://git-scm.com/download/mac)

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

### 第 2 步：克隆仓库

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### 第 3 步：安装 Python 和 Jupyter

可复现的教学基准版本为 **CPython 3.13.5**. 课程依赖项
配置文件还支持 Python 3.12 和当前的 Python 3.13 维护版本；
CI 会在 Linux 和 Windows 上对这些版本以及精确的基准版本进行检查。

**安全提示:** 3.13.5 是较旧的补丁版本，并非最新的安全
版本。不要仅仅为了遵循课程内容而将现有的受维护环境降级。
新建日常使用环境时，建议采用当前受支持的 3.13 补丁版本；若要复现
这一精确的教学基准版本，请使用隔离的 3.13.5 环境。
该 [3.13.5 版本页面](https://www.python.org/downloads/release/python-3135/)
提供其官方安装程序。

不要将课程依赖项与旧的全局 Python 环境混用。
Azure Machine Learning 课程有独立的环境和权限
检查清单，详见 [第 19 课](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. 从以下网址下载受支持的 Python 3.13 安装程序： [python.org](https://www.python.org/downloads/)也可以使用上方链接的精确基准版本。
2. 安装时，勾选“将 Python 添加到 PATH”
3. 验证安装：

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

如果版本不在受支持的 3.12/至 3.13 范围内，请按照发行版说明或使用获准的版本管理器
安装受支持的解释器。
不要替换操作系统自带的 Python。在 macOS/和 Linux 上，请使用
经过验证的解释器命令 (例如 `python3.13`) 而不是 `python`
来创建下方的虚拟环境。

### 第 4 步：设置 Python 环境

建议使用虚拟环境来隔离依赖项。

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**命令提示符:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

如果组织限制了 PowerShell 激活操作，不要更改其策略：后续命令中请使用 `.\venv\Scripts\python.exe` 而不是 `python` 。

### 第 5 步：安装 Python 软件包

将仓库中已纳入版本控制的依赖配置文件安装到虚拟环境中：

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` 列出直接依赖项； `requirements.txt` 记录解析后的版本。将组织的软件包配置保存在此仓库之外。不要将令牌或私有注册表地址复制到项目文件中。R 课程需要单独安装 R，并安装其 [设置指南](3-Data-Visualization/R/README.md)中列出的软件包；安装 Python 软件包并不会安装 R。

### 第 6 步：安装 Node.js 和 npm (适用于测验应用)

请使用 **Node.js 22.24 或受支持的较新 LTS 版本，并满足各应用的 `engines` 要求**, 以及 npm。测验、可视化 Web 项目和 PDF 导出需要 Node；入门 Python 脚本不需要。

**Windows/macOS:**

- 从以下网址下载： [nodejs.org](https://nodejs.org/) (建议使用 LTS 版本)
- 运行安装程序

**Linux:**
请遵循 [Node.js 官方安装说明](https://nodejs.org/en/download)
为你的发行版安装，或使用获准的版本管理器。请确认所选
版本符合项目的 `engines` 要求；发行版默认提供的
软件包可能较旧。不要将未经审核的下载内容通过管道传入具有特权的 shell。

```bash
# Verify installation
node --version
npm --version
```

### 第 7 步：安装测验应用依赖项

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### 第 8 步：安装 Docsify (可选)

如需在本地提供文档服务：

```bash
npm install -g docsify-cli
```

本地托管不等同于离线运行：Docsify 的 CDN 资源、视频、外部链接和云服务仍需要网络连接。

## 验证安装

### 测试 Python 和 Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

浏览器应会打开 Jupyter 界面。打开某一课的 `.ipynb` 文件，并选择虚拟环境中的 Python 内核。在执行 **“全部运行”之前**. 请遵循课程中的工作目录说明：许多笔记本会根据自身所在目录加载数据。

在仓库根目录中验证入门示例：

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

请参阅 [VALIDATION.md](VALIDATION.md) 了解英文笔记本、R、Web 和云端验证的范围。本地检查通过并不代表已验证付费的 Azure 操作。

### 测试测验应用

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

打开 Vite 打印出的地址，通常为 `http://localhost:5173`。如果该端口已被占用，Vite 可能会选择其他端口。

### 测试文档服务器

```bash
# From the root directory of the repository
docsify serve
```

文档应可通过以下地址访问： `http://localhost:3000`.

## 使用 VS Code

安装 VS Code 的 Python 和 Jupyter 扩展，打开仓库，并选择位于 `venv`中的解释器。你可以使用与上述本地安装相同的命令。

仓库中没有纳入版本控制的 `.devcontainer` 配置。如果你决定创建配置，请安装相同的依赖配置文件，并在与班级分享之前进行验证；仅“在容器中重新打开”并不能完成课程环境的设置。

## 后续步骤

- 浏览 [README.md](README.md) 了解课程概览
- 阅读 [USAGE.md](USAGE.md) 了解常见工作流程和示例
- 查看 [TROUBLESHOOTING.md](TROUBLESHOOTING.md) 以排查遇到的问题
- 参阅 [CONTRIBUTING.md](CONTRIBUTING.md) 了解如何参与贡献

## 获取帮助

如果遇到问题：

1. 查看 [TROUBLESHOOTING.md](TROUBLESHOOTING.md) 指南
2. 搜索现有的 [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. 加入我们的 [Discord 社区](https://aka.ms/ds4beginners/discord)
4. 创建新的 issue，并详细说明你遇到的问题

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->