# Installation Guide

This guide will help you set up your environment to work with the Data Science for Beginners curriculum.

Start with the Python setup for lessons and examples. The quiz app and documentation
server are optional, so you can add those tools when you need them.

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

### Option 1: GitHub Codespaces (Recommended for Beginners)

GitHub Codespaces provides a development environment in your browser, without
requiring a local Python installation. You need a GitHub account; usage allowances
and charges depend on your account.

1. Navigate to the [repository](https://github.com/microsoft/Data-Science-For-Beginners)
2. Click the **Code** dropdown menu
3. Select the **Codespaces** tab
4. Click **Create codespace on main**
5. Wait for the environment to initialize

This repository does not currently include a custom dev container configuration,
so do not assume that lesson packages are pre-installed. In the Codespaces terminal,
follow the Python environment and package steps below before opening a notebook.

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

Use standard, non-free-threaded **CPython 3.13.5** as the compatibility baseline
for the local Python examples. Choose the [Python 3.13.5 release](https://www.python.org/downloads/release/python-3135/)
when reproducing this exact environment.

Python 3.13.5 is an older maintenance release, not the latest security update.
Do not downgrade a newer, security-patched installation globally or override your
organization's patching policy. Keep exact-version experiments in a separate
environment. See the [Python version status](https://devguide.python.org/versions/)
for supported releases.

Cloud SDKs can have different Python requirements. Use a separate environment and
the current service instructions linked in the cloud lessons; local checks do
not certify cloud package installation, training, or deployment.

**Windows:**
1. Download the standard Windows installer from the [Python 3.13.5 release page](https://www.python.org/downloads/release/python-3135/).
2. During installation, check "Add Python to PATH"
3. Verify that the selected interpreter reports `Python 3.13.5`:
```bash
python --version
```

**macOS:**
Use the macOS installer from the same release page, or your organization's
approved Python version manager. A generic Homebrew installation may select a
different version. Verify the interpreter before creating the virtual environment:

```bash
python3.13 --version
```

**Linux:**
Your distribution's `python3` package may provide a different version. Use an
approved version manager to install Python 3.13.5 alongside the system Python;
do not replace the interpreter used by your operating system.

```bash
python3.13 --version
```

### Step 4: Set Up Python Environment

It's recommended to use a virtual environment to keep dependencies isolated.
In the commands below, `python` must refer to your selected Python 3.13.5
interpreter. On macOS/Linux, you may need `python3.13` until the environment is
activated.

```bash
# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows PowerShell:
.\venv\Scripts\Activate.ps1

# On macOS/Linux:
source venv/bin/activate
```

### Step 5: Install Python Packages

Install the required data science libraries:

```bash
python -m pip install jupyter pandas numpy matplotlib seaborn scikit-learn
```

`python -m pip` installs packages into the Python environment you selected. Some
lessons introduce additional libraries; install those only when the lesson needs them.

### Python 3.13.5 Validation Scope

Exact-version checks passed using the Windows x64 build of CPython 3.13.5 with
the existing installed pandas 2.3.3, NumPy 2.4.4, and scikit-learn 1.8.0 packages. Checks covered
examples 01-03, Lesson 8's data-preparation cells, local lifecycle notebook cells,
and both Azure notebooks' default local-only stages. The sample-path and cloud
data-preparation regression tests also passed. These package versions describe
the checked environment; they are not dependency pins.

This was not a fresh package installation or a complete course execution.
Plotting examples 04-05, full Jupyter rendering, R, large external-dataset
workflows, and Azure training/deployment still need their own checks. After
installing the required packages, rerun the available regression tests with
your selected interpreter:

```bash
python -m unittest discover -s scripts -p test_examples.py -v
python -m unittest discover -s 5-Data-Science-In-Cloud/19-Azure -p test_prepare_data.py -v
```

### Step 6: Install Node.js and npm (For Quiz App)

The quiz application uses Vue 3 and Vite. Choose a supported Node.js version that
meets [`quiz-app/package.json`](quiz-app/package.json), such as Node.js 22.24 or
newer in the 22.x line, or a supported 24.x/26.x release.

**Windows/macOS:**
- Download from [nodejs.org](https://nodejs.org/) (LTS version recommended)
- Run the installer

**Linux:**
```bash
# Verify installation
node --version
npm --version
```

For Linux installation options, follow the [Node.js download instructions](https://nodejs.org/en/download).
Distribution package managers may provide an older version, so check the version
before continuing.

### Step 7: Install Quiz App Dependencies

```bash
# Navigate to quiz app directory
cd quiz-app

# Install dependencies
npm ci

# Return to root directory
cd ..
```

### Step 8: Install Docsify (Optional)

For serving the documentation on your own computer:

```bash
npm install -g docsify-cli
```

## Verify Your Installation

### Test Python and Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
.\venv\Scripts\Activate.ps1
# On macOS/Linux:
source venv/bin/activate

# Start Jupyter Notebook
jupyter notebook
```

Your browser should open with the Jupyter interface. You can now navigate to any lesson's `.ipynb` file.

### Test Quiz Application

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Open the address printed by Vite, normally `http://localhost:5173`. If that port is
busy, Vite may choose another available port.

### Test Documentation Server

```bash
# From the root directory of the repository
docsify serve
```

The documentation should be available at `http://localhost:3000`.

## Using VS Code with a Container

If you already use Docker, the VS Code Dev Containers extension can open a folder
inside a container. A container is a separate environment for your tools and packages.

There is no checked-in `.devcontainer` configuration in this repository. Follow
the [Dev Containers getting-started guide](https://code.visualstudio.com/docs/devcontainers/containers)
to add a Python configuration to your own fork, then install the lesson packages
inside it. Local Python or Codespaces are simpler starting points if you are new
to containers.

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
