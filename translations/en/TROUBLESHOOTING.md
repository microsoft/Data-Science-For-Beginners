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

**Verify activation:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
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
jupyter lab
```

**Problem:** Wrong Python version in Jupyter

**Solution:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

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
python -m pip install -r requirements.txt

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

Check the system clock, proxy settings, and certificate chain. On a managed network, ask your administrator for the approved package configuration and CA certificate. Keep certificate verification enabled; do not use `--trusted-host` to bypass a failing trust check. Do not copy private feed addresses or credentials into course files.

### Package Version Conflicts

**Problem:** Incompatible package versions

**Solution:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook Issues

### Jupyter Won't Start

**Problem:** `jupyter lab` command not found

**Solution:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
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

3. Close and reopen JupyterLab after saving a copy of your work. If the file itself is invalid JSON, clearing a browser cache will not repair it; compare it with the original repository version without overwriting your unsaved work.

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

**Optional interactive plots:** install the compatible `ipympl` backend in your environment before using the following notebook-only magic. The standard course checks use static plots and do not require it.

```python
%matplotlib widget
```

## Quiz Application Issues

### npm ci Fails

**Problem:** Errors during `npm ci`

**Solution:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Keep the checked-in lockfile. Do not delete it or use `--legacy-peer-deps` to hide a dependency conflict. If the error is authentication or network-related, use your organization's approved package setup. Include the exact error and runtime versions in a support request, but remove tokens and private host details.

### Quiz App Won't Start

**Problem:** `npm run serve` fails

**Solution:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Port Already in Use

**Problem:** The quiz app's default port, 5173, is already in use.

**Solution:** Use the address printed by Vite, which may choose another port, or select an unused port explicitly. Do not terminate an unrelated application just to free a port.

```bash
# From quiz-app
npm run serve -- --port 5174
```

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

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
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
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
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

### Community Resources

- **GitHub Issues**: [Report a reproducible lesson or sample bug](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Ask course or setup questions in the dedicated channel](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Q&A Forums](https://docs.microsoft.com/answers/)

### Related Documentation

- [INSTALLATION.md](INSTALLATION.md) - Setup instructions
- [USAGE.md](USAGE.md) - How to use the curriculum
- [CONTRIBUTING.md](CONTRIBUTING.md) - How to contribute
- [README.md](README.md) - Project overview

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->