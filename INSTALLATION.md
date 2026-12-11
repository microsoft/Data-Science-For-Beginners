# Installation Guide

This guide will help you set up your environment to work with the Data Science for Beginners curriculum.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Quick Start Options](#quick-start-options)
- [Local Installation](#local-installation)
- [Verify Your Installation](#verify-your-installation)

## Prerequisites

Before you begin, you should have:

- Basic familiarity with command line/terminal
- A GitHub account (free)
- Stable internet connection for initial setup

## Quick Start Options

### Option 1: GitHub Codespaces

GitHub Codespaces provides a development machine in your browser. This repository does not supply a custom Dev Container configuration, so opening a Codespace does **not** install the course's dependencies.

1. Navigate to the [repository](https://github.com/microsoft/Data-Science-For-Beginners)
2. Click the **Code** dropdown menu
3. Select the **Codespaces** tab
4. Click **Create codespace on main**
5. Wait for the environment to initialize, then follow steps 3-5 below in its terminal.

Check your account's Codespaces allowance and stop the Codespace when finished. Browser-based development is convenient, but compute beyond your allowance may incur charges.

### Option 2: Local Development

For working on your own computer, follow the detailed instructions below.

## Local Installation

### Step 1: Install Git

Git is required to clone the repository and track your changes.

**Windows:**
- Download from [git-scm.com](https://git-scm.com/download/win)
- Run the installer with default settings

**macOS:**
- Install via Homebrew: `brew install git`
- Or download from [git-scm.com](https://git-scm.com/download/mac)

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

### Step 2: Clone the Repository

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Step 3: Install Python and Jupyter

Use **Python 3.12 or 3.13** for the local lessons. The course dependency profile targets these versions; do not combine it with an old global Python environment. Azure Machine Learning lessons have a separate environment and permission checklist in [lesson 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**
1. Download Python from [python.org](https://www.python.org/downloads/)
2. During installation, check "Add Python to PATH"
3. Verify installation:
```bash
python --version
```

**macOS:**
```bash
# Using Homebrew
brew install python3

# Verify installation
python3 --version
```

**Linux:**
```bash
# Most Linux distributions come with Python pre-installed
python3 --version

# If not installed:
# Debian/Ubuntu
sudo apt-get install python3 python3-pip

# Fedora
sudo dnf install python3 python3-pip
```

### Step 4: Set Up Python Environment

It's recommended to use a virtual environment to keep dependencies isolated.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**Command Prompt:**
```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

If PowerShell activation is restricted by your organization, do not change its policy: use `.\venv\Scripts\python.exe` instead of `python` in subsequent commands.

### Step 5: Install Python Packages

Install the checked-in dependency profile into your virtual environment:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` lists the direct dependencies; `requirements.txt` records the resolved versions. Keep your organization's package configuration outside this repository. Do not copy tokens or private registry addresses into project files. R lessons require a separate R installation and the packages listed in their [setup guide](3-Data-Visualization/R/README.md); installing Python packages does not install R.

### Step 6: Install Node.js and npm (For Quiz App)

Use **Node.js 22.24 or a supported newer LTS meeting each app's `engines` requirement**, with npm. Node is needed for the quiz, visualization web project, and PDF export, not the introductory Python scripts.

**Windows/macOS:**
- Download from [nodejs.org](https://nodejs.org/) (LTS version recommended)
- Run the installer

**Linux:**
```bash
# Debian/Ubuntu
# WARNING: Piping scripts from the internet directly into bash can be a security risk.
# It is recommended to review the script before running it:
#   curl -fsSL https://deb.nodesource.com/setup_lts.x -o setup_lts.x
#   less setup_lts.x
# Then run:
#   sudo -E bash setup_lts.x
#
# Alternatively, you can use the one-liner below at your own risk:
curl -fsSL https://deb.nodesource.com/setup_lts.x | sudo -E bash -
sudo apt-get install -y nodejs

# Fedora
sudo dnf install nodejs

# Verify installation
node --version
npm --version
```

### Step 7: Install Quiz App Dependencies

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Step 8: Install Docsify (Optional)

To serve the documentation locally:

```bash
npm install -g docsify-cli
```

Local hosting is not the same as offline operation: Docsify's CDN assets, videos, external links, and cloud services still need network access.

## Verify Your Installation

### Test Python and Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

Your browser should open with the Jupyter interface. Open a lesson's `.ipynb` file and select the virtual environment's Python kernel. Restart the kernel before **Run All**. Follow the lesson's working-directory instructions: many notebooks load data relative to their own directory.

From the repository root, verify the introductory examples:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

See [VALIDATION.md](VALIDATION.md) for the English notebook, R, web, and cloud validation boundaries. A green local check does not validate paid Azure operations.

### Test Quiz Application

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

The quiz app should be available at `http://localhost:8080` (or another port if 8080 is busy).

### Test Documentation Server

```bash
# From the root directory of the repository
docsify serve
```

The documentation should be available at `http://localhost:3000`.

## Using VS Code

Install VS Code's Python and Jupyter extensions, open the repository, and select the interpreter inside `venv`. You can use the same commands as the local installation above.

There is no checked-in `.devcontainer` configuration. If you choose to create one, install the same dependency profile and verify it before sharing it with a class; “Reopen in Container” alone is not a complete course setup.

## Next Steps

- Explore the [README.md](README.md) for an overview of the curriculum
- Read [USAGE.md](USAGE.md) for common workflows and examples
- Check [TROUBLESHOOTING.md](TROUBLESHOOTING.md) if you encounter issues
- Review [CONTRIBUTING.md](CONTRIBUTING.md) if you want to contribute

## Getting Help

If you encounter issues:

1. Check the [TROUBLESHOOTING.md](TROUBLESHOOTING.md) guide
2. Search existing [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Join our [Discord community](https://aka.ms/ds4beginners/discord)
4. Create a new issue with detailed information about your problem
