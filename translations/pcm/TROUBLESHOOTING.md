# Guide to Solve Wahala

Dis guide get solution to common wahala wey you fit meet as you dey use Data Science for Beginners curriculum.

## List of Contents

- [Wahala with Python and Jupyter](#python-and-jupyter-issues)
- [Wahala with Packages and Dependencies](#package-and-dependency-issues)
- [Wahala with Jupyter Notebook](#jupyter-notebook-issues)
- [Wahala with Quiz Application](#quiz-application-issues)
- [Wahala with Git and GitHub](#git-and-github-issues)
- [Wahala with Docsify Documentation](#docsify-documentation-issues)
- [Wahala with Data and Files](#data-and-file-issues)
- [Wahala with Performance](#performance-issues)
- [How to Get More Help](#getting-additional-help)

## Wahala with Python and Jupyter

### Python No Dey or E Get Wrong Version

**Wahala:** `python: command not found` or wrong Python version

**Wetín to do:**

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

**Solution for Windows:**

1. Install Python again from [python.org](https://www.python.org/)
2. As you dey install am, select "Add Python to PATH"
3. Restart your terminal/command prompt

### Wahala to Activate Virtual Environment

**Wahala:** Virtual environment no go activate

**Wetín to do:**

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

**Check say e don activate:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Wahala with Jupyter Kernel

**Wahala:** "Kernel no dey" or "Kernel dey stop anyhow"

**Wetín to do:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Wahala:** Jupyter dey use wrong Python version

**Wetín to do:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Wahala with Packages and Dependencies

### Import Errors

**Wahala:** `ModuleNotFoundError: No module named 'pandas'` (or other packages)

**Wetín to do:**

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

### Pip Installation No Work

**Wahala:** `pip install` no work because of permission errors

**Wetín to do:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Wahala:** `pip install` no work because of SSL certificate errors

**Wetín to do:**

Check the system clock, proxy settings, and certificate chain. If na managed network you dey use, ask your administrator for the approved package setup and CA certificate. Make certificate verification dey on; no use `--trusted-host` to bypass trust check wey no dey work. No copy private feed addresses or credentials put inside course files.

### Package Version Conflict

**Wahala:** Package versions no compatible

**Wetín to do:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Wahala with Jupyter Notebook

### Jupyter No Go Start

**Wahala:** `jupyter lab` command no dey

**Wetín to do:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook No Go Load or Save

**Wahala:** "Notebook no fit load" or errors as you dey save

**Wetín to do:**

1. Check file permissions

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Check whether file don spoil

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Save copy of your work, then close and open JupyterLab again. If the file itself no be valid JSON, clearing browser cache no go repair am; compare am with the original repository version, but no overwrite work wey you never save.

### Cell No Go Run

**Wahala:** Cell don hang for "In [*]" or e dey take forever

**Wetín to do:**

1. **Stop the kernel**: Click "Interrupt" button or press `I, I`
2. **Restart kernel**: Kernel menu → Restart
3. **Check whether infinite loops dey** inside your code
4. **Clear output**: Cell → All Output → Clear

### Plots No Dey Show

**Wahala:** `matplotlib` plots no dey show for notebook

**Wetín to do:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Optional interactive plots:** install the compatible `ipympl` backend for your environment before you use the following notebook-only magic. The normal course checks use static plots, so you no need am.

```python
%matplotlib widget
```

## Wahala with Quiz Application

### npm ci No Work

**Wahala:** Errors as you dey run `npm ci`

**Wetín to do:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Keep the lockfile wey dey checked in. No delete am or use `--legacy-peer-deps` to hide dependency conflict. If na authentication or network wahala cause the error, use the package setup wey your organization approve. Put the exact error and runtime versions for your support request, but remove tokens and private host details.

### Quiz App No Go Start

**Wahala:** `npm run serve` no work

**Wetín to do:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Port Dey Use Already

**Wahala:** The quiz app default port, 5173, don already get something wey dey use am.

**Wetín to do:** Use the address wey Vite print; e fit choose another port, or select port wey nobody dey use. No stop another app wey no concern just to free port.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Quiz No Dey Load or Page Blank

**Wahala:** Quiz app load but e show blank page

**Wetín to do:**

1. Check browser console for errors (F12)
2. Clear browser cache and cookies
3. Try another browser
4. Make sure say JavaScript dey enabled
5. Check whether ad blockers dey cause wahala

```bash
# Rebuild the app
npm run build
npm run serve
```

## Wahala with Git and GitHub

### Git No Dey Recognized

**Wahala:** `git: command not found`

**Wetín to do:**

**Windows:**

- Install Git from [git-scm.com](https://git-scm.com/)
- Restart terminal after you install am

**macOS:**

> **Note:** If you never install Homebrew, follow the instructions for [https://brew.sh/](https://brew.sh/) to install am first.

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

### Clone No Work

**Wahala:** `git clone` no work because of authentication errors

**Wetín to do:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Permission Denied (publickey)

**Wahala:** SSH key authentication no work

**Wetín to do:**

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

## Wahala with Docsify Documentation

### Docsify Command No Dey

**Wahala:** `docsify: command not found`

**Wetín to do:**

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

### Documentation No Dey Load

**Wahala:** Docsify dey serve am but the content no dey load

**Wetín to do:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Images No Dey Show

**Wahala:** Images dey show broken link icon

**Wetín to do:**

1. Check say image paths dey relative
2. Make sure say image files dey inside the repository
3. Clear browser cache
4. Check say file extensions match (for some systems, uppercase and lowercase dey matter)

## Wahala with Data and Files

### File No Found Errors

**Wahala:** `FileNotFoundError` as you dey load data

**Wetín to do:**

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

### Wahala to Read CSV

**Wahala:** Errors as you dey read CSV files

**Wetín to do:**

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

### Memory Wahala with Big Datasets

**Wahala:** `MemoryError` as you dey load big files

**Wetín to do:**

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

## Wahala with Performance

### Notebook Dey Slow

**Wahala:** Notebooks dey run very slowly

**Wetín to do:**

1. **Restart kernel and clear output**
   - Kernel → Restart & Clear Output

2. **Close notebooks wey you no dey use**

3. **Make code work better:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Use sample from big datasets:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Browser Dey Crash

**Wahala:** Browser dey crash or e no dey respond

**Wetín to do:**

1. Close tabs wey you no dey use
2. Clear browser cache
3. Increase browser memory (Chrome: `chrome://settings/system`)
4. Use JupyterLab instead:

```bash
pip install jupyterlab
jupyter lab
```

## How to Get More Help

### Before You Ask for Help

1. Check dis guide to solve wahala
2. Search [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Check [INSTALLATION.md](INSTALLATION.md) and [USAGE.md](USAGE.md)
4. Try to search the error message online

### How to Ask for Help

When you dey create issue or ask for help, include:

1. **Operating System**: Windows, macOS, or Linux (which distribution)
2. **Python Version**: Run `python --version`
3. **Error Message**: Copy the full error message
4. **Steps to Reproduce**: Wetín you do before the error happen
5. **Wetín You Don Try**: Solutions wey you don already try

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

- **GitHub Issues**: [Report lesson or sample bug wey person fit reproduce](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Ask course or setup questions for the special channel](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Q&A Forums](https://docs.microsoft.com/answers/)

### Related Documentation

- [INSTALLATION.md](INSTALLATION.md) - Setup instructions
- [USAGE.md](USAGE.md) - How to use the curriculum
- [CONTRIBUTING.md](CONTRIBUTING.md) - How to contribute
- [README.md](README.md) - Project overview

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->