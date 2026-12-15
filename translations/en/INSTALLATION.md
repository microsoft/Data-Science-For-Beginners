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

The reproducible teaching baseline is **CPython 3.13.5**. The course dependency
profile also supports Python 3.12 and current Python 3.13 maintenance releases;
CI checks these alongside the exact baseline on Linux and Windows.

**Security note:** 3.13.5 is an older patch release, not the latest security
release. Do not downgrade an existing maintained environment just to follow the
lessons. Prefer a current supported 3.13 patch for new everyday work; use an
isolated 3.13.5 environment when reproducing that exact teaching baseline.
The [3.13.5 release page](https://www.python.org/downloads/release/python-3135/)
provides its official installers.

Do not combine the course dependencies with an old global Python environment.
Azure Machine Learning lessons have a separate environment and permission
checklist in [lesson 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Download a supported Python 3.13 installer from [python.org](https://www.python.org/downloads/), or use the exact baseline release linked above.
2. During installation, check "Add Python to PATH"
3. Verify installation:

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

If it is outside the supported 3.12/3.13 range, install a supported interpreter
through your distribution's instructions or an approved version manager.
Do not replace the operating system's own Python. On macOS/Linux, use the
verified interpreter's command (for example `python3.13`) instead of `python`
to create the virtual environment below.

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
Follow the [official Node.js installation instructions](https://nodejs.org/en/download)
for your distribution or an approved version manager. Check that the selected
version meets the project's `engines` requirement; a distribution's default
package may be older. Do not pipe an unreviewed download into a privileged shell.

```bash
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

Open the address printed by Vite, normally `http://localhost:5173`. If that port is busy, Vite may select another port.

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

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->