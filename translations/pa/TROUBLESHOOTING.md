# ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਗਾਈਡ

ਇਹ ਗਾਈਡ ਡਾਟਾ ਸਾਇੰਸ ਫ਼ਾਰ ਬਿਗਿਨਰਜ਼ ਪਾਠਕ੍ਰਮ ਨਾਲ ਕੰਮ ਕਰਦੇ ਸਮੇਂ ਆ ਸਕਣ ਵਾਲੀਆਂ ਆਮ ਸਮੱਸਿਆਵਾਂ ਦੇ ਹੱਲ ਦਿੰਦੀ ਹੈ।

## ਵਿਸ਼ਾ-ਸੂਚੀ

- [Python ਅਤੇ Jupyter ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ](#python-and-jupyter-issues)
- [ਪੈਕੇਜ ਅਤੇ ਨਿਰਭਰਤਾ ਸੰਬੰਧੀ ਸਮੱਸਿਆਵਾਂ](#package-and-dependency-issues)
- [Jupyter Notebook ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ](#jupyter-notebook-issues)
- [ਕੁਇਜ਼ ਐਪਲੀਕੇਸ਼ਨ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ](#quiz-application-issues)
- [Git ਅਤੇ GitHub ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ](#git-and-github-issues)
- [Docsify ਦਸਤਾਵੇਜ਼ਾਂ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ](#docsify-documentation-issues)
- [ਡਾਟਾ ਅਤੇ ਫ਼ਾਈਲ ਸੰਬੰਧੀ ਸਮੱਸਿਆਵਾਂ](#data-and-file-issues)
- [ਕਾਰਗੁਜ਼ਾਰੀ ਸੰਬੰਧੀ ਸਮੱਸਿਆਵਾਂ](#performance-issues)
- [ਹੋਰ ਮਦਦ ਪ੍ਰਾਪਤ ਕਰੋ](#getting-additional-help)

## Python ਅਤੇ Jupyter ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ

### Python ਨਹੀਂ ਮਿਲਿਆ ਜਾਂ ਗਲਤ ਵਰਜਨ

**ਸਮੱਸਿਆ:** `python: command not found` ਜਾਂ Python ਦਾ ਗਲਤ ਵਰਜਨ

**ਹੱਲ:**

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

**Windows ਲਈ ਹੱਲ:**

1. ਇੱਥੋਂ Python ਮੁੜ ਇੰਸਟਾਲ ਕਰੋ [python.org](https://www.python.org/)
2. ਇੰਸਟਾਲੇਸ਼ਨ ਦੌਰਾਨ “Add Python to PATH” ਚੁਣੋ
3. ਆਪਣਾ ਟਰਮੀਨਲ ਮੁੜ ਸ਼ੁਰੂ ਕਰੋ/ਕਮਾਂਡ ਪ੍ਰੌਂਪਟ

### ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਸਰਗਰਮ ਕਰਨ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ

**ਸਮੱਸਿਆ:** ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਸਰਗਰਮ ਨਹੀਂ ਹੁੰਦਾ

**ਹੱਲ:**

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

**ਸਰਗਰਮ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter ਕਰਨਲ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ

**ਸਮੱਸਿਆ:** “ਕਰਨਲ ਨਹੀਂ ਲੱਭਿਆ” ਜਾਂ “ਕਰਨਲ ਵਾਰ-ਵਾਰ ਬੰਦ ਹੋ ਰਿਹਾ ਹੈ”

**ਹੱਲ:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**ਸਮੱਸਿਆ:** Jupyter ਵਿੱਚ Python ਦਾ ਗਲਤ ਵਰਜਨ

**ਹੱਲ:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## ਪੈਕੇਜ ਅਤੇ ਨਿਰਭਰਤਾ ਸੰਬੰਧੀ ਸਮੱਸਿਆਵਾਂ

### ਇੰਪੋਰਟ ਸੰਬੰਧੀ ਤਰੁੱਟੀਆਂ

**ਸਮੱਸਿਆ:** `ModuleNotFoundError: No module named 'pandas'` (ਜਾਂ ਹੋਰ ਪੈਕੇਜ)

**ਹੱਲ:**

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

### Pip ਇੰਸਟਾਲੇਸ਼ਨ ਅਸਫ਼ਲਤਾਵਾਂ

**ਸਮੱਸਿਆ:** `pip install` ਇਜਾਜ਼ਤ ਸੰਬੰਧੀ ਤਰੁੱਟੀਆਂ ਨਾਲ ਅਸਫ਼ਲ ਹੁੰਦਾ ਹੈ

**ਹੱਲ:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**ਸਮੱਸਿਆ:** `pip install` SSL ਸਰਟੀਫਿਕੇਟ ਸੰਬੰਧੀ ਤਰੁੱਟੀਆਂ ਨਾਲ ਅਸਫ਼ਲ ਹੁੰਦਾ ਹੈ

**ਹੱਲ:**

ਸਿਸਟਮ ਦੀ ਘੜੀ, ਪ੍ਰੌਕਸੀ ਸੈਟਿੰਗਾਂ ਅਤੇ ਸਰਟੀਫਿਕੇਟ ਚੇਨ ਦੀ ਜਾਂਚ ਕਰੋ। ਪ੍ਰਬੰਧਿਤ ਨੈੱਟਵਰਕ ਉੱਤੇ ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਪੈਕੇਜ ਸੰਰਚਨਾ ਅਤੇ CA ਸਰਟੀਫਿਕੇਟ ਲਈ ਆਪਣੇ ਪ੍ਰਸ਼ਾਸਕ ਨਾਲ ਸੰਪਰਕ ਕਰੋ। ਸਰਟੀਫਿਕੇਟ ਦੀ ਪੁਸ਼ਟੀ ਚਾਲੂ ਰੱਖੋ; ਅਸਫ਼ਲ ਹੋ ਰਹੀ ਭਰੋਸੇਯੋਗਤਾ ਜਾਂਚ ਨੂੰ ਬਾਈਪਾਸ ਕਰਨ ਲਈ `--trusted-host` ਦੀ ਵਰਤੋਂ ਨਾ ਕਰੋ। ਨਿੱਜੀ ਫੀਡ ਪਤੇ ਜਾਂ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਕੋਰਸ ਦੀਆਂ ਫ਼ਾਈਲਾਂ ਵਿੱਚ ਨਾ ਪਾਓ।

### ਪੈਕੇਜ ਵਰਜਨਾਂ ਦੇ ਟਕਰਾਅ

**ਸਮੱਸਿਆ:** ਅਣਕੂਲ ਪੈਕੇਜ ਵਰਜਨ

**ਹੱਲ:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ

### Jupyter ਸ਼ੁਰੂ ਨਹੀਂ ਹੁੰਦਾ

**ਸਮੱਸਿਆ:** `jupyter lab` ਕਮਾਂਡ ਨਹੀਂ ਮਿਲੀ

**ਹੱਲ:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook ਲੋਡ ਜਾਂ ਸੇਵ ਨਹੀਂ ਹੁੰਦਾ

**ਸਮੱਸਿਆ:** “Notebook ਲੋਡ ਨਹੀਂ ਹੋ ਸਕਿਆ” ਜਾਂ ਸੇਵ ਕਰਨ ਵੇਲੇ ਤਰੁੱਟੀਆਂ

**ਹੱਲ:**

1. ਫ਼ਾਈਲ ਦੀਆਂ ਇਜਾਜ਼ਤਾਂ ਦੀ ਜਾਂਚ ਕਰੋ

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. ਫ਼ਾਈਲ ਖ਼ਰਾਬ ਹੋਣ ਦੀ ਜਾਂਚ ਕਰੋ

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. ਆਪਣੇ ਕੰਮ ਦੀ ਇੱਕ ਕਾਪੀ ਸੇਵ ਕਰਨ ਤੋਂ ਬਾਅਦ JupyterLab ਬੰਦ ਕਰਕੇ ਮੁੜ ਖੋਲ੍ਹੋ। ਜੇ ਫ਼ਾਈਲ ਖ਼ੁਦ ਅਵੈਧ JSON ਹੈ, ਤਾਂ ਬ੍ਰਾਊਜ਼ਰ ਕੈਸ਼ ਸਾਫ਼ ਕਰਨ ਨਾਲ ਇਹ ਠੀਕ ਨਹੀਂ ਹੋਵੇਗੀ; ਆਪਣਾ ਅਣਸੇਵ ਕੀਤਾ ਕੰਮ ਮਿਟਾਏ ਬਿਨਾਂ ਇਸਦੀ ਤੁਲਨਾ ਮੂਲ ਰਿਪੋਜ਼ਟਰੀ ਵਰਜਨ ਨਾਲ ਕਰੋ।

### ਸੈੱਲ ਚੱਲਦਾ ਨਹੀਂ

**ਸਮੱਸਿਆ:** ਸੈੱਲ “In [*]” ਉੱਤੇ ਅਟਕਿਆ ਹੈ ਜਾਂ ਬਹੁਤ ਸਮਾਂ ਲੈਂਦਾ ਹੈ

**ਹੱਲ:**

1. **ਕਰਨਲ ਰੋਕੋ**: “Interrupt” ਬਟਨ ਉੱਤੇ ਕਲਿੱਕ ਕਰੋ ਜਾਂ ਦਬਾਓ `I, I`
2. **ਕਰਨਲ ਮੁੜ ਸ਼ੁਰੂ ਕਰੋ**: Kernel ਮੀਨੂ → Restart
3. **ਅਨੰਤ ਲੂਪਾਂ ਦੀ ਜਾਂਚ ਕਰੋ** ਆਪਣੇ ਕੋਡ ਵਿੱਚ
4. **ਆਉਟਪੁੱਟ ਸਾਫ਼ ਕਰੋ**: Cell → All Output → Clear

### ਪਲਾਟ ਨਹੀਂ ਦਿਖ ਰਹੇ

**ਸਮੱਸਿਆ:** `matplotlib` ਪਲਾਟ ਨੋਟਬੁੱਕ ਵਿੱਚ ਨਹੀਂ ਦਿਖਦੇ

**ਹੱਲ:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**ਵਿਕਲਪਿਕ ਇੰਟਰਐਕਟਿਵ ਪਲਾਟ:** ਅਨੁਕੂਲ `ipympl` ਬੈਕਐਂਡ ਨੂੰ ਅਗਲਾ ਸਿਰਫ਼ ਨੋਟਬੁੱਕ ਲਈ ਵਰਤਿਆ ਜਾਣ ਵਾਲਾ ਮੈਜਿਕ ਵਰਤਣ ਤੋਂ ਪਹਿਲਾਂ ਆਪਣੇ ਵਾਤਾਵਰਣ ਵਿੱਚ ਇੰਸਟਾਲ ਕਰੋ। ਕੋਰਸ ਦੀਆਂ ਆਮ ਜਾਂਚਾਂ ਸਥਿਰ ਪਲਾਟ ਵਰਤਦੀਆਂ ਹਨ ਅਤੇ ਇਸਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ।

```python
%matplotlib widget
```

## ਕੁਇਜ਼ ਐਪਲੀਕੇਸ਼ਨ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ

### npm ci ਅਸਫ਼ਲ ਹੁੰਦਾ ਹੈ

**ਸਮੱਸਿਆ:** ਦੌਰਾਨ ਤਰੁੱਟੀਆਂ `npm ci`

**ਹੱਲ:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਮੌਜੂਦ ਲੌਕਫ਼ਾਈਲ ਬਰਕਰਾਰ ਰੱਖੋ। ਨਿਰਭਰਤਾ ਦੇ ਟਕਰਾਅ ਨੂੰ ਲੁਕਾਉਣ ਲਈ ਇਸਨੂੰ ਮਿਟਾਓ ਨਾ ਜਾਂ `--legacy-peer-deps` ਦੀ ਵਰਤੋਂ ਨਾ ਕਰੋ। ਜੇ ਤਰੁੱਟੀ ਪ੍ਰਮਾਣਿਕਤਾ ਜਾਂ ਨੈੱਟਵਰਕ ਨਾਲ ਸੰਬੰਧਿਤ ਹੈ, ਤਾਂ ਆਪਣੇ ਸੰਗਠਨ ਦੀ ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਪੈਕੇਜ ਸੰਰਚਨਾ ਵਰਤੋ। ਸਹਾਇਤਾ ਲਈ ਬੇਨਤੀ ਕਰਦੇ ਸਮੇਂ ਸਹੀ ਤਰੁੱਟੀ ਅਤੇ ਰਨਟਾਈਮ ਵਰਜਨ ਦਿਓ, ਪਰ ਟੋਕਨ ਅਤੇ ਨਿੱਜੀ ਹੋਸਟ ਵੇਰਵੇ ਹਟਾ ਦਿਓ।

### ਕੁਇਜ਼ ਐਪ ਸ਼ੁਰੂ ਨਹੀਂ ਹੁੰਦੀ

**ਸਮੱਸਿਆ:** `npm run serve` ਅਸਫ਼ਲ ਹੁੰਦਾ ਹੈ

**ਹੱਲ:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### ਪੋਰਟ ਪਹਿਲਾਂ ਹੀ ਵਰਤੋਂ ਵਿੱਚ ਹੈ

**ਸਮੱਸਿਆ:** ਕੁਇਜ਼ ਐਪ ਦੀ ਮੂਲ ਪੋਰਟ 5173 ਪਹਿਲਾਂ ਹੀ ਵਰਤੋਂ ਵਿੱਚ ਹੈ।

**ਹੱਲ:** Vite ਵੱਲੋਂ ਦਿਖਾਇਆ ਪਤਾ ਵਰਤੋ; ਇਹ ਕੋਈ ਹੋਰ ਪੋਰਟ ਚੁਣ ਸਕਦਾ ਹੈ, ਜਾਂ ਖ਼ੁਦ ਕੋਈ ਖਾਲੀ ਪੋਰਟ ਚੁਣੋ। ਸਿਰਫ਼ ਪੋਰਟ ਖਾਲੀ ਕਰਨ ਲਈ ਕਿਸੇ ਗੈਰ-ਸੰਬੰਧਿਤ ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਬੰਦ ਨਾ ਕਰੋ।

```bash
# From quiz-app
npm run serve -- --port 5174
```

### ਕੁਇਜ਼ ਲੋਡ ਨਹੀਂ ਹੁੰਦੀ ਜਾਂ ਖਾਲੀ ਸਫ਼ਾ ਦਿਖਦਾ ਹੈ

**ਸਮੱਸਿਆ:** ਕੁਇਜ਼ ਐਪ ਲੋਡ ਹੁੰਦੀ ਹੈ ਪਰ ਖਾਲੀ ਸਫ਼ਾ ਦਿਖਾਉਂਦੀ ਹੈ

**ਹੱਲ:**

1. ਤਰੁੱਟੀਆਂ ਲਈ ਬ੍ਰਾਊਜ਼ਰ ਕੰਸੋਲ ਦੀ ਜਾਂਚ ਕਰੋ (F12)
2. ਬ੍ਰਾਊਜ਼ਰ ਕੈਸ਼ ਅਤੇ ਕੂਕੀਜ਼ ਸਾਫ਼ ਕਰੋ
3. ਕੋਈ ਹੋਰ ਬ੍ਰਾਊਜ਼ਰ ਅਜ਼ਮਾਓ
4. ਯਕੀਨੀ ਬਣਾਓ ਕਿ JavaScript ਚਾਲੂ ਹੈ
5. ਜਾਂਚੋ ਕਿ ਐਡ ਬਲੌਕਰ ਰੁਕਾਵਟ ਤਾਂ ਨਹੀਂ ਪਾ ਰਹੇ

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git ਅਤੇ GitHub ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ

### Git ਦੀ ਪਛਾਣ ਨਹੀਂ ਹੋ ਰਹੀ

**ਸਮੱਸਿਆ:** `git: command not found`

**ਹੱਲ:**

**Windows:**

- ਇੱਥੋਂ Git ਇੰਸਟਾਲ ਕਰੋ [git-scm.com](https://git-scm.com/)
- ਇੰਸਟਾਲੇਸ਼ਨ ਤੋਂ ਬਾਅਦ ਟਰਮੀਨਲ ਮੁੜ ਸ਼ੁਰੂ ਕਰੋ

**macOS:**

> **ਨੋਟ:** ਜੇ ਤੁਹਾਡੇ ਕੋਲ Homebrew ਇੰਸਟਾਲ ਨਹੀਂ ਹੈ, ਤਾਂ ਪਹਿਲਾਂ ਇਸਨੂੰ ਇੰਸਟਾਲ ਕਰਨ ਲਈ ਇੱਥੇ ਦਿੱਤੀਆਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ [https://brew.sh/](https://brew.sh/) ।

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

### ਕਲੋਨ ਕਰਨਾ ਅਸਫ਼ਲ ਹੁੰਦਾ ਹੈ

**ਸਮੱਸਿਆ:** `git clone` ਪ੍ਰਮਾਣਿਕਤਾ ਦੀਆਂ ਤਰੁੱਟੀਆਂ ਨਾਲ ਅਸਫ਼ਲ ਹੁੰਦਾ ਹੈ

**ਹੱਲ:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### ਇਜਾਜ਼ਤ ਨਹੀਂ ਮਿਲੀ (publickey)

**ਸਮੱਸਿਆ:** SSH ਕੁੰਜੀ ਨਾਲ ਪ੍ਰਮਾਣਿਕਤਾ ਅਸਫ਼ਲ ਹੁੰਦੀ ਹੈ

**ਹੱਲ:**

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

## Docsify ਦਸਤਾਵੇਜ਼ਾਂ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ

### Docsify ਕਮਾਂਡ ਨਹੀਂ ਮਿਲੀ

**ਸਮੱਸਿਆ:** `docsify: command not found`

**ਹੱਲ:**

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

### ਦਸਤਾਵੇਜ਼ ਲੋਡ ਨਹੀਂ ਹੋ ਰਹੇ

**ਸਮੱਸਿਆ:** Docsify ਚੱਲਦਾ ਹੈ ਪਰ ਸਮੱਗਰੀ ਲੋਡ ਨਹੀਂ ਹੁੰਦੀ

**ਹੱਲ:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### ਤਸਵੀਰਾਂ ਨਹੀਂ ਦਿਖ ਰਹੀਆਂ

**ਸਮੱਸਿਆ:** ਤਸਵੀਰਾਂ ਦੀ ਥਾਂ ਟੁੱਟੇ ਲਿੰਕ ਦਾ ਨਿਸ਼ਾਨ ਦਿਖਦਾ ਹੈ

**ਹੱਲ:**

1. ਜਾਂਚੋ ਕਿ ਤਸਵੀਰਾਂ ਦੇ ਪਾਥ ਸਾਪੇਖ ਹਨ
2. ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤਸਵੀਰਾਂ ਦੀਆਂ ਫ਼ਾਈਲਾਂ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਮੌਜੂਦ ਹਨ
3. ਬ੍ਰਾਊਜ਼ਰ ਕੈਸ਼ ਸਾਫ਼ ਕਰੋ
4. ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਫ਼ਾਈਲ ਐਕਸਟੈਂਸ਼ਨ ਮੇਲ ਖਾਂਦੇ ਹਨ (ਕੁਝ ਸਿਸਟਮਾਂ ਵਿੱਚ ਅੱਖਰਾਂ ਦੇ ਵੱਡੇ-ਛੋਟੇ ਰੂਪ ਦਾ ਫ਼ਰਕ ਮਾਇਨੇ ਰੱਖਦਾ ਹੈ)

## ਡਾਟਾ ਅਤੇ ਫ਼ਾਈਲ ਸੰਬੰਧੀ ਸਮੱਸਿਆਵਾਂ

### ਫ਼ਾਈਲ ਨਾ ਮਿਲਣ ਦੀਆਂ ਤਰੁੱਟੀਆਂ

**ਸਮੱਸਿਆ:** `FileNotFoundError` ਡਾਟਾ ਲੋਡ ਕਰਦੇ ਸਮੇਂ

**ਹੱਲ:**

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

### CSV ਪੜ੍ਹਨ ਦੀਆਂ ਤਰੁੱਟੀਆਂ

**ਸਮੱਸਿਆ:** CSV ਫ਼ਾਈਲਾਂ ਪੜ੍ਹਨ ਵੇਲੇ ਤਰੁੱਟੀਆਂ

**ਹੱਲ:**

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

### ਵੱਡੇ ਡਾਟਾਸੈੱਟਾਂ ਕਾਰਨ ਮੈਮੋਰੀ ਦੀਆਂ ਤਰੁੱਟੀਆਂ

**ਸਮੱਸਿਆ:** `MemoryError` ਵੱਡੀਆਂ ਫ਼ਾਈਲਾਂ ਲੋਡ ਕਰਦੇ ਸਮੇਂ

**ਹੱਲ:**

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

## ਕਾਰਗੁਜ਼ਾਰੀ ਸੰਬੰਧੀ ਸਮੱਸਿਆਵਾਂ

### ਨੋਟਬੁੱਕ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਹੌਲੀ ਹੈ

**ਸਮੱਸਿਆ:** ਨੋਟਬੁੱਕਾਂ ਬਹੁਤ ਹੌਲੀ ਚੱਲਦੀਆਂ ਹਨ

**ਹੱਲ:**

1. **ਕਰਨਲ ਮੁੜ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ ਆਉਟਪੁੱਟ ਸਾਫ਼ ਕਰੋ**
   - Kernel → Restart & Clear Output

2. **ਨਾ ਵਰਤੀਆਂ ਜਾ ਰਹੀਆਂ ਨੋਟਬੁੱਕਾਂ ਬੰਦ ਕਰੋ**

3. **ਕੋਡ ਨੂੰ ਅਨੁਕੂਲ ਬਣਾਓ:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **ਵੱਡੇ ਡਾਟਾਸੈੱਟਾਂ ਦਾ ਨਮੂਨਾ ਲਓ:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### ਬ੍ਰਾਊਜ਼ਰ ਕਰੈਸ਼ ਹੋ ਜਾਂਦਾ ਹੈ

**ਸਮੱਸਿਆ:** ਬ੍ਰਾਊਜ਼ਰ ਕਰੈਸ਼ ਹੋ ਜਾਂਦਾ ਹੈ ਜਾਂ ਜਵਾਬ ਦੇਣਾ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ

**ਹੱਲ:**

1. ਨਾ ਵਰਤੀਆਂ ਜਾ ਰਹੀਆਂ ਟੈਬਾਂ ਬੰਦ ਕਰੋ
2. ਬ੍ਰਾਊਜ਼ਰ ਕੈਸ਼ ਸਾਫ਼ ਕਰੋ
3. ਬ੍ਰਾਊਜ਼ਰ ਦੀ ਮੈਮੋਰੀ ਵਧਾਓ (Chrome: `chrome://settings/system`)
4. ਇਸਦੀ ਥਾਂ JupyterLab ਵਰਤੋ:

```bash
pip install jupyterlab
jupyter lab
```

## ਹੋਰ ਮਦਦ ਪ੍ਰਾਪਤ ਕਰੋ

### ਮਦਦ ਮੰਗਣ ਤੋਂ ਪਹਿਲਾਂ

1. ਇਸ ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਗਾਈਡ ਦੀ ਜਾਂਚ ਕਰੋ
2. ਖੋਜੋ [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. ਵੇਖੋ [INSTALLATION.md](INSTALLATION.md) ਅਤੇ [USAGE.md](USAGE.md)
4. ਤਰੁੱਟੀ ਦੇ ਸੁਨੇਹੇ ਨੂੰ ਆਨਲਾਈਨ ਖੋਜਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰੋ

### ਮਦਦ ਕਿਵੇਂ ਮੰਗਣੀ ਹੈ

ਕੋਈ ਇਸ਼ੂ ਬਣਾਉਂਦੇ ਸਮੇਂ ਜਾਂ ਮਦਦ ਮੰਗਦੇ ਸਮੇਂ ਇਹ ਜਾਣਕਾਰੀ ਸ਼ਾਮਲ ਕਰੋ:

1. **ਓਪਰੇਟਿੰਗ ਸਿਸਟਮ**: Windows, macOS, ਜਾਂ Linux (ਕਿਹੜੀ ਡਿਸਟ੍ਰੀਬਿਊਸ਼ਨ)
2. **Python ਵਰਜਨ**: ਚਲਾਓ `python --version`
3. **ਤਰੁੱਟੀ ਸੁਨੇਹਾ**: ਪੂਰਾ ਤਰੁੱਟੀ ਸੁਨੇਹਾ ਕਾਪੀ ਕਰੋ
4. **ਦੁਬਾਰਾ ਪੈਦਾ ਕਰਨ ਦੇ ਕਦਮ**: ਤਰੁੱਟੀ ਆਉਣ ਤੋਂ ਪਹਿਲਾਂ ਤੁਸੀਂ ਕੀ ਕੀਤਾ
5. **ਤੁਸੀਂ ਕੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਹੈ**: ਉਹ ਹੱਲ ਜਿਨ੍ਹਾਂ ਦੀ ਤੁਸੀਂ ਪਹਿਲਾਂ ਹੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਹੈ

**ਉਦਾਹਰਨ:**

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

### ਭਾਈਚਾਰੇ ਦੇ ਸਰੋਤ

- **GitHub Issues**: [ਦੁਹਰਾਈ ਜਾ ਸਕਣ ਵਾਲੀ ਪਾਠ ਜਾਂ ਨਮੂਨਾ-ਕੋਡ ਦੀ ਖ਼ਰਾਬੀ ਦੀ ਰਿਪੋਰਟ ਕਰੋ](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [ਕੋਰਸ ਜਾਂ ਸੈੱਟਅੱਪ ਬਾਰੇ ਸਵਾਲ ਸਮਰਪਿਤ ਚੈਨਲ ਵਿੱਚ ਪੁੱਛੋ](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [ਸਵਾਲ-ਜਵਾਬ ਫ਼ੋਰਮ](https://docs.microsoft.com/answers/)

### ਸੰਬੰਧਿਤ ਦਸਤਾਵੇਜ਼

- [INSTALLATION.md](INSTALLATION.md) - ਸੈੱਟਅੱਪ ਹਦਾਇਤਾਂ
- [USAGE.md](USAGE.md) - ਪਾਠਕ੍ਰਮ ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰਨੀ ਹੈ
- [CONTRIBUTING.md](CONTRIBUTING.md) - ਯੋਗਦਾਨ ਕਿਵੇਂ ਦੇਣਾ ਹੈ
- [README.md](README.md) - ਪ੍ਰੋਜੈਕਟ ਦੀ ਜਾਣ-ਪਛਾਣ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->