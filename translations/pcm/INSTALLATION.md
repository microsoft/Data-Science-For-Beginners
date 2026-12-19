# Guide for Installation

Dis guide go help you set up your environment to work with the Data Science for Beginners curriculum.

## Table of Contents

- [Wetín You Need First](#prerequisites)
- [Quick Start Options](#quick-start-options)
- [Local Installation](#local-installation)
- [Check Say Your Installation Work](#verify-your-installation)

## Wetín You Need First

Before you start, make sure say you get:

- Small familiarity with command line/terminal
- GitHub account (wey free)
- Internet connection wey steady for the first setup

## Quick Start Options

### Option 1: GitHub Codespaces

GitHub Codespaces give you development machine for your browser. Dis repository no get custom Dev Container configuration, so if you open Codespace e no **go** install the course dependencies.

1. Go to the [repository](https://github.com/microsoft/Data-Science-For-Beginners)
2. Click the **Code** dropdown menu
3. Choose the **Codespaces** tab
4. Click **Create codespace on main**
5. Wait make the environment set up, then follow steps 3-5 below for im terminal.

Check the Codespaces allowance for your account and stop the Codespace when you don finish. Development for browser dey convenient, but compute wey pass your allowance fit make dem charge you.

### Option 2: Local Development

If you wan work for your own computer, follow the detailed instructions wey dey below.

## Local Installation

### Step 1: Install Git

You need Git to clone the repository and track your changes.

**Windows:**

- Download am from [git-scm.com](https://git-scm.com/download/win)
- Run the installer with the default settings

**macOS:**

- Install am with Homebrew: `brew install git`
- Or download am from [git-scm.com](https://git-scm.com/download/mac)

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

The teaching baseline wey you fit reproduce na **CPython 3.13.5**. The course dependency
profile still support Python 3.12 and current Python 3.13 maintenance releases;
CI check these together with the exact baseline for Linux and Windows.

**Security note:** 3.13.5 na older patch release, e no be the latest security
release. No downgrade environment wey you already dey maintain just to follow the
lessons. For new everyday work, use current supported 3.13 patch; use an
isolated 3.13.5 environment when you wan reproduce that exact teaching baseline.
The [3.13.5 release page](https://www.python.org/downloads/release/python-3135/)
get the official installers.

No mix the course dependencies with old global Python environment.
Azure Machine Learning lessons get separate environment and permission
checklist for [lesson 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Download supported Python 3.13 installer from [python.org](https://www.python.org/downloads/), or use the exact baseline release wey link dey above.
2. As you dey install am, select "Add Python to PATH"
3. Check say installation work:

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

If e no dey inside the supported 3.12/3.13 range, install supported interpreter
following your distribution instructions or approved version manager.
No replace the operating system own Python. For macOS/Linux, use the
command for the interpreter wey you don verify (for example `python3.13`) instead of `python`
to create the virtual environment wey dey below.

### Step 4: Set Up Python Environment

We recommend say you use virtual environment so dependencies go stay separate.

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

If your organization restrict PowerShell activation, no change im policy: use `.\venv\Scripts\python.exe` instead of `python` for the commands wey follow.

### Step 5: Install Python Packages

Install the dependency profile wey dey checked in inside your virtual environment:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` get the direct dependencies; `requirements.txt` record the versions wey dem resolve. Keep your organization package configuration outside dis repository. No copy tokens or private registry addresses enter project files. R lessons need separate R installation and the packages wey dey listed for their [setup guide](3-Data-Visualization/R/README.md); installing Python packages no install R.

### Step 6: Install Node.js and npm (For Quiz App)

Use **Node.js 22.24 or newer supported LTS wey meet each app `engines` requirement**, with npm. The quiz, visualization web project, and PDF export need Node; the introductory Python scripts no need am.

**Windows/macOS:**

- Download am from [nodejs.org](https://nodejs.org/) (Dem recommend LTS version)
- Run the installer

**Linux:**
Follow the [official Node.js installation instructions](https://nodejs.org/en/download)
for your distribution or approved version manager. Check say the version you choose
meet the project `engines` requirement; distribution default
package fit old. No pipe download wey nobody review enter shell wey get privileged access.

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

To serve the documentation for your computer:

```bash
npm install -g docsify-cli
```

Local hosting no be the same thing as offline operation: Docsify CDN assets, videos, external links, and cloud services still need network access.

## Check Say Your Installation Work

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

Your browser suppose open with Jupyter interface. Open one lesson `.ipynb` file and choose the Python kernel wey dey inside your virtual environment. Restart the kernel before **Run All**. Follow the lesson instructions for working directory: plenty notebooks dey load data based on their own directory.

From the repository root, check the introductory examples:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

See [VALIDATION.md](VALIDATION.md) for the English notebook, R, web, and cloud validation boundaries. If local check pass, e no mean say am validate paid Azure operations.

### Test Quiz Application

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Open the address wey Vite print, normally `http://localhost:5173`. If another program dey use that port, Vite fit choose another one.

### Test Documentation Server

```bash
# From the root directory of the repository
docsify serve
```

The documentation suppose dey available for `http://localhost:3000`.

## Using VS Code

Install VS Code Python and Jupyter extensions, open the repository, and choose the interpreter wey dey inside `venv`. You fit use the same commands as the local installation wey dey above.

No checked-in `.devcontainer` configuration dey. If you decide to create one, install the same dependency profile and check am before you share am with class; “Reopen in Container” by itself no be complete course setup.

## Next Steps

- Explore the [README.md](README.md) to see overview of the curriculum
- Read [USAGE.md](USAGE.md) for common workflows and examples
- Check [TROUBLESHOOTING.md](TROUBLESHOOTING.md) if you get problem
- Review [CONTRIBUTING.md](CONTRIBUTING.md) if you wan contribute

## Getting Help

If you get problem:

1. Check the [TROUBLESHOOTING.md](TROUBLESHOOTING.md) guide
2. Search the ones wey already dey [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Join our [Discord community](https://aka.ms/ds4beginners/discord)
4. Create new issue and give detailed information about your problem

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->