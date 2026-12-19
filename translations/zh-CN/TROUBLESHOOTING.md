# 故障排除指南

本指南提供了在使用《面向初学者的数据科学》课程时可能遇到的常见问题的解决方法。

## 目录

- [Python 和 Jupyter 问题](#python-and-jupyter-issues)
- [软件包和依赖项问题](#package-and-dependency-issues)
- [Jupyter Notebook 问题](#jupyter-notebook-issues)
- [测验应用问题](#quiz-application-issues)
- [Git 和 GitHub 问题](#git-and-github-issues)
- [Docsify 文档问题](#docsify-documentation-issues)
- [数据和文件问题](#data-and-file-issues)
- [性能问题](#performance-issues)
- [获取更多帮助](#getting-additional-help)

## Python 和 Jupyter 问题

### 未找到 Python 或版本不正确

**问题:** `python: command not found` 或 Python 版本不正确

**解决方法:**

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

**Windows 解决方法:**

1. 从以下网站重新安装 Python： [python.org](https://www.python.org/)
2. 安装时，勾选“将 Python 添加到 PATH”
3. 重新启动终端/命令提示符

### 虚拟环境无法激活

**问题:** 虚拟环境无法激活

**解决方法:**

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

**验证是否已激活:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter 内核问题

**问题:** “未找到内核”或“内核不断崩溃”

**解决方法:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**问题:** Jupyter 中的 Python 版本不正确

**解决方法:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## 软件包和依赖项问题

### 导入错误

**问题:** `ModuleNotFoundError: No module named 'pandas'` (或其他软件包)

**解决方法:**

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

### Pip 安装失败

**问题:** `pip install` 安装时出现权限错误

**解决方法:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**问题:** `pip install` 安装时出现 SSL 证书错误

**解决方法:**

检查系统时钟、代理设置和证书链。在受管网络中，请向管理员询问获准的软件包配置和 CA 证书。请保持证书验证启用；不要使用 `--trusted-host` 来绕过失败的信任检查。不要将私有软件源地址或凭据复制到课程文件中。

### 软件包版本冲突

**问题:** 软件包版本不兼容

**解决方法:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook 问题

### Jupyter 无法启动

**问题:** `jupyter lab` 找不到命令

**解决方法:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook 无法加载或保存

**问题:** “Notebook 加载失败”或保存错误

**解决方法:**

1. 检查文件权限

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. 检查文件是否损坏

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. 保存一份工作副本后，关闭并重新打开 JupyterLab。如果文件本身不是有效的 JSON，清除浏览器缓存也无法修复；请将其与原始仓库版本进行比较，但不要覆盖尚未保存的工作。

### 单元格无法执行

**问题:** 单元格卡在“In [*]”状态或运行时间过长

**解决方法:**

1. <strong>中断内核</strong>: 点击“中断”按钮或按 `I, I`
2. <strong>重启内核</strong>: 内核菜单 → 重启
3. <strong>检查是否存在无限循环</strong> 在代码中
4. <strong>清除输出</strong>: 单元格 → 所有输出 → 清除

### 图表未显示

**问题:** `matplotlib` Notebook 中未显示图表

**解决方法:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**可选的交互式图表:** 请先安装兼容的 `ipympl` 后端，然后再使用以下仅适用于 Notebook 的魔法命令。课程的标准检查使用静态图表，不需要此后端。

```python
%matplotlib widget
```

## 测验应用问题

### npm ci 失败

**问题:** 运行时出错 `npm ci`

**解决方法:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

保留已纳入版本控制的锁定文件。不要删除它，也不要使用 `--legacy-peer-deps` 来掩盖依赖项冲突。如果错误与身份验证或网络有关，请使用组织批准的软件包配置。提交支持请求时，请附上完整错误信息和运行时版本，但要删除令牌和私有主机信息。

### 测验应用无法启动

**问题:** `npm run serve` 运行失败

**解决方法:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### 端口已被占用

**问题:** 测验应用的默认端口 5173 已被占用。

**解决方法:** 使用 Vite 打印的地址；它可能会选择其他端口。也可以明确选择一个未被占用的端口。不要为了释放端口而终止无关应用程序。

```bash
# From quiz-app
npm run serve -- --port 5174
```

### 测验无法加载或页面空白

**问题:** 测验应用已加载，但显示空白页面

**解决方法:**

1. 检查浏览器控制台中的错误 (F12)
2. 清除浏览器缓存和 Cookie
3. 尝试使用其他浏览器
4. 确保已启用 JavaScript
5. 检查是否有广告拦截器造成干扰

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git 和 GitHub 问题

### 无法识别 Git

**问题:** `git: command not found`

**解决方法:**

**Windows:**

- 从以下网站安装 Git： [git-scm.com](https://git-scm.com/)
- 安装后重新启动终端

**macOS:**

> **注意:** 如果尚未安装 Homebrew，请按照以下地址的说明 [https://brew.sh/](https://brew.sh/) 先安装它。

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

### 克隆失败

**问题:** `git clone` 克隆时出现身份验证错误

**解决方法:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### 权限被拒绝 (publickey)

**问题:** SSH 密钥身份验证失败

**解决方法:**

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

## Docsify 文档问题

### 找不到 Docsify 命令

**问题:** `docsify: command not found`

**解决方法:**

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

### 文档无法加载

**问题:** Docsify 已启动，但内容未加载

**解决方法:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### 图片未显示

**问题:** 图片显示为损坏的链接图标

**解决方法:**

1. 检查图片路径是否为相对路径
2. 确保仓库中存在图片文件
3. 清除浏览器缓存
4. 确认文件扩展名匹配 (某些系统区分大小写)

## 数据和文件问题

### 找不到文件错误

**问题:** `FileNotFoundError` 加载数据时

**解决方法:**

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

### CSV 读取错误

**问题:** 读取 CSV 文件时出错

**解决方法:**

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

### 大型数据集导致内存错误

**问题:** `MemoryError` 加载大型文件时

**解决方法:**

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

## 性能问题

### Notebook 运行缓慢

**问题:** Notebook 运行非常缓慢

**解决方法:**

1. <strong>重启内核并清除输出</strong>
   - 内核 → 重启并清除输出

2. **关闭未使用的 Notebook**

3. **优化代码:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **对大型数据集采样:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### 浏览器崩溃

**问题:** 浏览器崩溃或无响应

**解决方法:**

1. 关闭未使用的标签页
2. 清除浏览器缓存
3. 增加浏览器内存 (Chrome： `chrome://settings/system`)
4. 改用 JupyterLab：

```bash
pip install jupyterlab
jupyter lab
```

## 获取更多帮助

### 寻求帮助前

1. 查看本故障排除指南
2. 搜索 [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. 查看 [INSTALLATION.md](INSTALLATION.md) 和 [USAGE.md](USAGE.md)
4. 尝试在线搜索错误消息

### 如何寻求帮助

创建问题或寻求帮助时，请提供：

1. <strong>操作系统</strong>: Windows、macOS 或 Linux (以及具体发行版)
2. **Python 版本**: 运行 `python --version`
3. <strong>错误消息</strong>: 复制完整的错误消息
4. <strong>重现步骤</strong>: 错误发生前执行了哪些操作
5. <strong>已尝试的方法</strong>: 你已经尝试过的解决方法

**示例:**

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

### 社区资源

- **GitHub Issues**: [报告可重现的课程或示例错误](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [在专用频道中提出课程或环境配置问题](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [问答论坛](https://docs.microsoft.com/answers/)

### 相关文档

- [INSTALLATION.md](INSTALLATION.md) - 环境配置说明
- [USAGE.md](USAGE.md) - 如何使用课程
- [CONTRIBUTING.md](CONTRIBUTING.md) - 如何参与贡献
- [README.md](README.md) - 项目概览

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->