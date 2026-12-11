# Troubleshooting Guide

This guide provides solutions to common issues you might encounter while working with the Data Science for Beginners curriculum.

## Table of Contents

- [Python and Jupyter Issues](#python-and-jupyter-issues)
- [Package and Dependency Issues](#package-and-dependency-issues)
- [Jupyter Notebook Issues](#jupyter-notebook-issues)
- [Quiz Application Issues](#quiz-application-issues)
- [Git and GitHub Issues](#git-and-github-issues)
- [Docsify Documentation Issues](#docsify-documentation-issues)
- [Data and File Issues](#data-and-file-issues)
- [Performance Issues](#performance-issues)
- [Getting Additional Help](#getting-additional-help)

## Python and Jupyter Issues

### Python Not Found or Wrong Version

**Problem:** `python: command not found` or wrong Python version

**Solution:**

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

**Windows Solution:**
1. Reinstall Python from [python.org](https://www.python.org/)
2. During installation, check "Add Python to PATH"
3. Restart your terminal/command prompt

### Virtual Environment Activation Issues

**Problem:** Virtual environment won't activate

**Solution:**

**Windows PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

If your organization's policy prevents activation, you can select the environment's
Python directly without changing that policy: `.\venv\Scripts\python.exe -m jupyter notebook`.

**macOS/Linux:**
```bash
source venv/bin/activate
```

**Verify activation:**
```bash
# The printed path should point inside your virtual environment
python -c "import sys; print(sys.executable)"
```

### Jupyter Kernel Issues

**Problem:** "Kernel not found" or "Kernel keeps dying"

**Solution:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter notebook
```

**Problem:** Wrong Python version in Jupyter

**Solution:**
```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
pip install jupyter ipykernel

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Package and Dependency Issues

### Import Errors

**Problem:** `ModuleNotFoundError: No module named 'pandas'` (or other packages)

**Solution:**

```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install missing package
pip install pandas

# Install all common packages
pip install jupyter pandas numpy matplotlib seaborn scikit-learn

# Verify installation
python -c "import pandas; print(pandas.__version__)"
```

### Pip Installation Failures

**Problem:** `pip install` fails with permission errors

**Solution:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Problem:** `pip install` fails with SSL certificate errors

**Solution:**

```bash
# Check which Python and pip you are using
python -m pip --version
```

Check your computer's date and time, and follow your organization's certificate
and package-source setup instructions if you use a managed network. Do not disable
certificate checks or mark an untrusted host as trusted to hide the error.

### Package Version Conflicts

**Problem:** Incompatible package versions

**Solution:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Let pip choose compatible versions for your supported Python release
python -m pip install jupyter pandas numpy matplotlib seaborn scikit-learn
python -m pip check
```

Avoid copying old version pins into a new environment: older pandas and NumPy
releases may not support your Python version. If a cloud lesson specifies a
different SDK environment, keep it separate from the local notebook environment.

## Jupyter Notebook Issues

### Jupyter Won't Start

**Problem:** `jupyter notebook` command not found

**Solution:**

```bash
# Install Jupyter
pip install jupyter

# Or use python -m
python -m jupyter notebook

# Add to PATH if needed (macOS/Linux)
export PATH="$HOME/.local/bin:$PATH"
```

### Notebook Won't Load or Save

**Problem:** "Notebook failed to load" or save errors

**Solution:**

1. Check file permissions
```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Check for file corruption
```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. If the file is damaged, recover it from your backup or Git history before
   continuing. Make a copy before attempting repairs; clearing browser data does
   not repair notebook JSON.

### Cell Won't Execute

**Problem:** Cell stuck on "In [*]" or takes forever

**Solution:**

1. **Interrupt the kernel**: Click "Interrupt" button or press `I, I`
2. **Restart kernel**: Kernel menu → Restart
3. **Check for infinite loops** in your code
4. **Clear output**: Cell → All Output → Clear

### Plots Not Displaying

**Problem:** `matplotlib` plots don't show in notebook

**Solution:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Alternative for interactive plots:** Install `ipympl` in the notebook's Python
environment, restart the kernel, then use:
```python
%matplotlib widget
```

The older `%matplotlib notebook` backend is not supported in Jupyter Notebook 7.
Static plots with `%matplotlib inline` are a simpler starting point.

## Quiz Application Issues

### npm install Fails

**Problem:** Errors during `npm install`

**Solution:**

```bash
# Run from quiz-app with a supported Node.js version
npm cache verify
npm ci
```

Keep `package-lock.json`: it records the dependency versions used by the project.
Read the first installation error before changing dependencies; `--legacy-peer-deps`
can hide incompatible packages rather than fix the cause.

### Quiz App Won't Start

**Problem:** `npm run serve` fails

**Solution:**

```bash
# Check Node.js version
node --version  # Must satisfy quiz-app/package.json; Node.js 22.24 is one supported choice

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Port Already in Use

**Problem:** The development server's port is already in use

**Solution:**

```bash
# Choose a different port without stopping another application's process
npm run serve -- --port 5174
```

Vite normally starts on port 5173. Open the exact address printed in the terminal.
To stop a development server you started, press `Ctrl+C` in its terminal.

### Quiz Not Loading or Blank Page

**Problem:** Quiz app loads but shows blank page

**Solution:**

1. Check browser console for errors (F12)
2. Clear browser cache and cookies
3. Try a different browser
4. Ensure JavaScript is enabled
5. Check for ad blockers interfering

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git and GitHub Issues

### Git Not Recognized

**Problem:** `git: command not found`

**Solution:**

**Windows:**
- Install Git from [git-scm.com](https://git-scm.com/)
- Restart terminal after installation

**macOS:**

> **Note:** If you do not have Homebrew installed, follow the instructions at [https://brew.sh/](https://brew.sh/) to install it first.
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

### Clone Fails

**Problem:** `git clone` fails with authentication errors

**Solution:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Reading this public repository does not require a GitHub password or token
```

### Permission Denied (publickey)

**Problem:** SSH key authentication fails

**Solution:**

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

## Docsify Documentation Issues

### Docsify Command Not Found

**Problem:** `docsify: command not found`

**Solution:**

```bash
# Run from the repository root without a global installation
npx --package docsify-cli docsify serve
```

This downloads the CLI if needed and may ask you to confirm installation. The
current documentation page also loads Docsify and its theme from a CDN, so local
serving alone does not provide a fully offline copy.

### Documentation Not Loading

**Problem:** Docsify serves but content doesn't load

**Solution:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Images Not Displaying

**Problem:** Images show broken link icon

**Solution:**

1. Check image paths are relative
2. Ensure image files exist in the repository
3. Clear browser cache
4. Verify file extensions match (case-sensitive on some systems)

## Data and File Issues

### File Not Found Errors

**Problem:** `FileNotFoundError` when loading data

**Solution:**

```python
from pathlib import Path
print(Path.cwd())
print(Path('data/birds.csv').is_file())
```

This check assumes your notebook is in the repository root. For a notebook inside
a lesson folder, use the relative dataset path given by that lesson; starting
Jupyter from the root does not make every notebook use the root as its working
directory. The standalone scripts in `examples` locate their inputs relative to
the script and can be launched from any directory.

### CSV Reading Errors

**Problem:** Errors reading CSV files

**Solution:**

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

### Memory Errors with Large Datasets

**Problem:** `MemoryError` when loading large files

**Solution:**

```python
import pandas as pd

# From the repository root, practice processing a file in small pieces
total_production = 0
for chunk in pd.read_csv('data/honey.csv', chunksize=100):
    total_production += chunk['totalprod'].sum()
print(total_production)
```

Each chunk is a small table. Adding its production total to a running total avoids
keeping all chunks in memory; appending every chunk to a list and joining them
would still require memory for the whole dataset.

```python
# Or load only the columns you need
df = pd.read_csv('data/honey.csv', usecols=['state', 'year', 'totalprod'])
```

`usecols` reduces memory use by leaving other columns out. Choose column names
that actually exist in your dataset.

## Performance Issues

### Slow Notebook Performance

**Problem:** Notebooks run very slowly

**Solution:**

1. **Restart kernel and clear output**
   - Kernel → Restart & Clear Output

2. **Close unused notebooks**

3. **Optimize code:**
```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Sample large datasets:**
```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=0)  # or df.head(1000)
```

### Browser Crashes

**Problem:** Browser crashes or becomes unresponsive

**Solution:**

1. Close unused tabs
2. Clear browser cache
3. Increase browser memory (Chrome: `chrome://settings/system`)
4. Use JupyterLab instead:
```bash
pip install jupyterlab
jupyter lab
```

## Getting Additional Help

### Before Asking for Help

1. Check this troubleshooting guide
2. Search [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Review [INSTALLATION.md](INSTALLATION.md) and [USAGE.md](USAGE.md)
4. Try searching the error message online

### How to Ask for Help

When creating an issue or asking for help, include:

1. **Operating System**: Windows, macOS, or Linux (which distribution)
2. **Python Version**: Run `python --version`
3. **Error Message**: Copy the complete error message
4. **Steps to Reproduce**: What you did before the error occurred
5. **What You've Tried**: Solutions you've already attempted

**Example:**
```
**Operating System:** macOS (include your version)
**Python Version:** 3.13.5
**Error Message:** ModuleNotFoundError: No module named 'pandas'
**Steps to Reproduce:**
1. Activated virtual environment
2. Started Jupyter notebook
3. Tried to import pandas

**What I've Tried:**
- Ran python -m pip install pandas
- Restarted Jupyter
```

### Community Resources

- **GitHub Issues**: [Create an issue](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Join our community](https://aka.ms/ds4beginners/discord)
- **Discussions**: [GitHub Discussions](https://github.com/microsoft/Data-Science-For-Beginners/discussions)
- **Microsoft Learn**: [Q&A Forums](https://docs.microsoft.com/answers/)

### Related Documentation

- [INSTALLATION.md](INSTALLATION.md) - Setup instructions
- [USAGE.md](USAGE.md) - How to use the curriculum
- [CONTRIBUTING.md](CONTRIBUTING.md) - How to contribute
- [README.md](README.md) - Project overview
