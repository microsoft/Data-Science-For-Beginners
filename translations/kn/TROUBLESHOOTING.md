# ಸಮಸ್ಯೆ ಪರಿಹಾರ ಮಾರ್ಗದರ್ಶಿ

Data Science for Beginners ಪಠ್ಯಕ್ರಮದಲ್ಲಿ ಕೆಲಸ ಮಾಡುವಾಗ ನೀವು ಎದುರಿಸಬಹುದಾದ ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳಿಗೆ ಈ ಮಾರ್ಗದರ್ಶಿ ಪರಿಹಾರಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ.

## ವಿಷಯ ಸೂಚಿ

- [Python ಮತ್ತು Jupyter ಸಮಸ್ಯೆಗಳು](#python-and-jupyter-issues)
- [ಪ್ಯಾಕೇಜ್ ಮತ್ತು ಅವಲಂಬನೆಗಳ ಸಮಸ್ಯೆಗಳು](#package-and-dependency-issues)
- [Jupyter Notebook ಸಮಸ್ಯೆಗಳು](#jupyter-notebook-issues)
- [ರಸಪ್ರಶ್ನೆ ಅಪ್ಲಿಕೇಶನ್ ಸಮಸ್ಯೆಗಳು](#quiz-application-issues)
- [Git ಮತ್ತು GitHub ಸಮಸ್ಯೆಗಳು](#git-and-github-issues)
- [Docsify ದಸ್ತಾವೇಜೀಕರಣದ ಸಮಸ್ಯೆಗಳು](#docsify-documentation-issues)
- [ಡೇಟಾ ಮತ್ತು ಫೈಲ್ ಸಮಸ್ಯೆಗಳು](#data-and-file-issues)
- [ಕಾರ್ಯಕ್ಷಮತೆಯ ಸಮಸ್ಯೆಗಳು](#performance-issues)
- [ಹೆಚ್ಚುವರಿ ಸಹಾಯ ಪಡೆಯುವುದು](#getting-additional-help)

## Python ಮತ್ತು Jupyter ಸಮಸ್ಯೆಗಳು

### Python ಕಂಡುಬಂದಿಲ್ಲ ಅಥವಾ ತಪ್ಪಾದ ಆವೃತ್ತಿ

**ಸಮಸ್ಯೆ:** `python: command not found` ಅಥವಾ ತಪ್ಪಾದ Python ಆವೃತ್ತಿ

**ಪರಿಹಾರ:**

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

**Windows ಪರಿಹಾರ:**

1. ಇಲ್ಲಿಂದ Python ಅನ್ನು ಮರುಸ್ಥಾಪಿಸಿ [python.org](https://www.python.org/)
2. ಸ್ಥಾಪನೆಯ ಸಮಯದಲ್ಲಿ, "Add Python to PATH" ಆಯ್ಕೆಯನ್ನು ಗುರುತಿಸಿ
3. ಸ್ಥಾಪನೆಯ ನಂತರ ಟರ್ಮಿನಲ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ/ಕಮಾಂಡ್ ಪ್ರಾಂಪ್ಟ್

### ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸುವ ಸಮಸ್ಯೆಗಳು

**ಸಮಸ್ಯೆ:** ವರ್ಚುವಲ್ ಪರಿಸರ ಸಕ್ರಿಯಗೊಳ್ಳುತ್ತಿಲ್ಲ

**ಪರಿಹಾರ:**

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

**ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter ಕರ್ನಲ್ ಸಮಸ್ಯೆಗಳು

**ಸಮಸ್ಯೆ:** "ಕರ್ನಲ್ ಕಂಡುಬಂದಿಲ್ಲ" ಅಥವಾ "ಕರ್ನಲ್ ಪದೇಪದೇ ಸ್ಥಗಿತಗೊಳ್ಳುತ್ತಿದೆ"

**ಪರಿಹಾರ:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**ಸಮಸ್ಯೆ:** Jupyterನಲ್ಲಿ ತಪ್ಪಾದ Python ಆವೃತ್ತಿ

**ಪರಿಹಾರ:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## ಪ್ಯಾಕೇಜ್ ಮತ್ತು ಅವಲಂಬನೆಗಳ ಸಮಸ್ಯೆಗಳು

### ಆಮದು ದೋಷಗಳು

**ಸಮಸ್ಯೆ:** `ModuleNotFoundError: No module named 'pandas'` (ಅಥವಾ ಇತರ ಪ್ಯಾಕೇಜುಗಳು)

**ಪರಿಹಾರ:**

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

### Pip ಸ್ಥಾಪನೆ ವಿಫಲತೆಗಳು

**ಸಮಸ್ಯೆ:** `pip install` ಅನುಮತಿ ದೋಷಗಳಿಂದ ವಿಫಲವಾಗುತ್ತದೆ

**ಪರಿಹಾರ:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**ಸಮಸ್ಯೆ:** `pip install` SSL ಪ್ರಮಾಣಪತ್ರ ದೋಷಗಳಿಂದ ವಿಫಲವಾಗುತ್ತದೆ

**ಪರಿಹಾರ:**

ಸಿಸ್ಟಂ ಗಡಿಯಾರ, ಪ್ರಾಕ್ಸಿ ಸೆಟ್ಟಿಂಗ್‌ಗಳು ಮತ್ತು ಪ್ರಮಾಣಪತ್ರ ಸರಪಳಿಯನ್ನು ಪರಿಶೀಲಿಸಿ. ನಿರ್ವಹಿತ ನೆಟ್‌ವರ್ಕ್‌ನಲ್ಲಿದ್ದರೆ, ಅನುಮೋದಿತ ಪ್ಯಾಕೇಜ್ ಸಂರಚನೆ ಮತ್ತು CA ಪ್ರಮಾಣಪತ್ರಕ್ಕಾಗಿ ನಿಮ್ಮ ನಿರ್ವಾಹಕರನ್ನು ಕೇಳಿ. ಪ್ರಮಾಣಪತ್ರ ಪರಿಶೀಲನೆಯನ್ನು ಸಕ್ರಿಯವಾಗಿಯೇ ಇರಿಸಿ; ವಿಫಲವಾದ ವಿಶ್ವಾಸ ಪರಿಶೀಲನೆಯನ್ನು ತಪ್ಪಿಸಲು ಇದನ್ನು ಬಳಸಬೇಡಿ. ಖಾಸಗಿ ಫೀಡ್ ವಿಳಾಸಗಳು ಅಥವಾ ರುಜುವಾತುಗಳನ್ನು ಕೋರ್ಸ್ ಫೈಲ್‌ಗಳಲ್ಲಿ ನಕಲಿಸಬೇಡಿ. `--trusted-host` ವಿಫಲವಾದ ವಿಶ್ವಾಸ ಪರಿಶೀಲನೆಯನ್ನು ತಪ್ಪಿಸಲು ಇದನ್ನು ಬಳಸಬೇಡಿ. ಖಾಸಗಿ ಫೀಡ್ ವಿಳಾಸಗಳು ಅಥವಾ ರುಜುವಾತುಗಳನ್ನು ಕೋರ್ಸ್ ಫೈಲ್‌ಗಳಲ್ಲಿ ನಕಲಿಸಬೇಡಿ.

### ಪ್ಯಾಕೇಜ್ ಆವೃತ್ತಿಗಳ ಸಂಘರ್ಷಗಳು

**ಸಮಸ್ಯೆ:** ಹೊಂದಿಕೆಯಾಗದ ಪ್ಯಾಕೇಜ್ ಆವೃತ್ತಿಗಳು

**ಪರಿಹಾರ:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook ಸಮಸ್ಯೆಗಳು

### Jupyter ಪ್ರಾರಂಭವಾಗುತ್ತಿಲ್ಲ

**ಸಮಸ್ಯೆ:** `jupyter lab` ಕಮಾಂಡ್ ಕಂಡುಬಂದಿಲ್ಲ

**ಪರಿಹಾರ:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook ಲೋಡ್ ಆಗುತ್ತಿಲ್ಲ ಅಥವಾ ಉಳಿಯುತ್ತಿಲ್ಲ

**ಸಮಸ್ಯೆ:** "Notebook ಲೋಡ್ ಆಗಲಿಲ್ಲ" ಅಥವಾ ಉಳಿಸುವ ದೋಷಗಳು

**ಪರಿಹಾರ:**

1. ಫೈಲ್ ಅನುಮತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. ಫೈಲ್ ಹಾನಿಗೊಂಡಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. ನಿಮ್ಮ ಕೆಲಸದ ಪ್ರತಿಯನ್ನು ಉಳಿಸಿದ ನಂತರ JupyterLab ಅನ್ನು ಮುಚ್ಚಿ ಮತ್ತೆ ತೆರೆಯಿರಿ. ಫೈಲ್ ಸ್ವತಃ ಅಮಾನ್ಯ JSON ಆಗಿದ್ದರೆ, ಬ್ರೌಸರ್ ಕ್ಯಾಶ್ ತೆರವುಗೊಳಿಸುವುದರಿಂದ ಅದನ್ನು ಸರಿಪಡಿಸಲಾಗುವುದಿಲ್ಲ; ಉಳಿಸದ ಕೆಲಸವನ್ನು ಮೇಲ್ಬರೆಯದೆ, ಮೂಲ ರೆಪೊಸಿಟರಿ ಆವೃತ್ತಿಯೊಂದಿಗೆ ಹೋಲಿಸಿ.

### ಕೋಶ ಕಾರ್ಯಗತಗೊಳ್ಳುತ್ತಿಲ್ಲ

**ಸಮಸ್ಯೆ:** ಕೋಶವು "In [*]"ನಲ್ಲಿ ಸಿಲುಕಿಕೊಂಡಿದೆ ಅಥವಾ ಬಹಳ ಸಮಯ ತೆಗೆದುಕೊಳ್ಳುತ್ತಿದೆ

**ಪರಿಹಾರ:**

1. **ಕರ್ನಲ್ ಅನ್ನು ಅಡ್ಡಿಪಡಿಸಿ**: "Interrupt" ಬಟನ್ ಕ್ಲಿಕ್ ಮಾಡಿ ಅಥವಾ ಒತ್ತಿರಿ `I, I`
2. **ಕರ್ನಲ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ**: Kernel ಮೆನು → Restart
3. **ಅನಂತ ಲೂಪ್‌ಗಳಿವೆಯೇ ಪರಿಶೀಲಿಸಿ** ನಿಮ್ಮ ಕೋಡ್‌ನಲ್ಲಿ
4. **ಔಟ್‌ಪುಟ್ ತೆರವುಗೊಳಿಸಿ**: Cell → All Output → Clear

### ಪ್ಲಾಟ್‌ಗಳು ಕಾಣಿಸುತ್ತಿಲ್ಲ

**ಸಮಸ್ಯೆ:** `matplotlib` ಪ್ಲಾಟ್‌ಗಳು ನೋಟ್‌ಬುಕ್‌ನಲ್ಲಿ ಕಾಣಿಸುತ್ತಿಲ್ಲ

**ಪರಿಹಾರ:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**ಐಚ್ಛಿಕ ಸಂವಾದಾತ್ಮಕ ಪ್ಲಾಟ್‌ಗಳು:** ಹೊಂದಾಣಿಕೆಯದನ್ನು ಸ್ಥಾಪಿಸಿ `ipympl` ಕೆಳಗಿನ ನೋಟ್‌ಬುಕ್‌ಗೆ ಮಾತ್ರ ಅನ್ವಯಿಸುವ ಮ್ಯಾಜಿಕ್ ಬಳಸುವ ಮೊದಲು ನಿಮ್ಮ ಪರಿಸರದಲ್ಲಿ ಬ್ಯಾಕೆಂಡ್ ಅನ್ನು ಸ್ಥಾಪಿಸಿ. ಪ್ರಮಾಣಿತ ಕೋರ್ಸ್ ಪರಿಶೀಲನೆಗಳಿಗೆ ಸ್ಥಿರ ಪ್ಲಾಟ್‌ಗಳೇ ಸಾಕು; ಇದಕ್ಕೆ ಅದರ ಅಗತ್ಯವಿಲ್ಲ.

```python
%matplotlib widget
```

## ರಸಪ್ರಶ್ನೆ ಅಪ್ಲಿಕೇಶನ್ ಸಮಸ್ಯೆಗಳು

### npm ci ವಿಫಲವಾಗುತ್ತದೆ

**ಸಮಸ್ಯೆ:** ಇದನ್ನು ಚಲಾಯಿಸುವಾಗ ದೋಷಗಳು `npm ci`

**ಪರಿಹಾರ:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

ರೆಪೊಸಿಟರಿಯಲ್ಲಿ ಸೇರಿಸಿರುವ ಲಾಕ್‌ಫೈಲ್ ಅನ್ನು ಉಳಿಸಿಕೊಳ್ಳಿ. ಅವಲಂಬನೆ ಸಂಘರ್ಷವನ್ನು ಮರೆಮಾಡಲು ಅದನ್ನು ಅಳಿಸಬೇಡಿ ಅಥವಾ ಇದನ್ನು ಬಳಸಬೇಡಿ. ದೋಷವು ದೃಢೀಕರಣ ಅಥವಾ ನೆಟ್‌ವರ್ಕ್‌ಗೆ ಸಂಬಂಧಿಸಿದ್ದರೆ, ನಿಮ್ಮ ಸಂಸ್ಥೆಯ ಅನುಮೋದಿತ ಪ್ಯಾಕೇಜ್ ಸೆಟಪ್ ಬಳಸಿ. ಸಹಾಯ ಕೋರಿಕೆಯಲ್ಲಿ ನಿಖರವಾದ ದೋಷ ಮತ್ತು ರನ್‌ಟೈಮ್ ಆವೃತ್ತಿಗಳನ್ನು ಸೇರಿಸಿ, ಆದರೆ ಟೋಕನ್‌ಗಳು ಮತ್ತು ಖಾಸಗಿ ಹೋಸ್ಟ್ ವಿವರಗಳನ್ನು ತೆಗೆದುಹಾಕಿ. `--legacy-peer-deps` ರೆಪೊಸಿಟರಿಯಲ್ಲಿ ಸೇರಿಸಿರುವ ಲಾಕ್‌ಫೈಲ್ ಅನ್ನು ಉಳಿಸಿಕೊಳ್ಳಿ. ಅವಲಂಬನೆ ಸಂಘರ್ಷವನ್ನು ಮರೆಮಾಡಲು ಅದನ್ನು ಅಳಿಸಬೇಡಿ ಅಥವಾ ಇದನ್ನು ಬಳಸಬೇಡಿ. ದೋಷವು ದೃಢೀಕರಣ ಅಥವಾ ನೆಟ್‌ವರ್ಕ್‌ಗೆ ಸಂಬಂಧಿಸಿದ್ದರೆ, ನಿಮ್ಮ ಸಂಸ್ಥೆಯ ಅನುಮೋದಿತ ಪ್ಯಾಕೇಜ್ ಸೆಟಪ್ ಬಳಸಿ. ಸಹಾಯ ಕೋರಿಕೆಯಲ್ಲಿ ನಿಖರವಾದ ದೋಷ ಮತ್ತು ರನ್‌ಟೈಮ್ ಆವೃತ್ತಿಗಳನ್ನು ಸೇರಿಸಿ, ಆದರೆ ಟೋಕನ್‌ಗಳು ಮತ್ತು ಖಾಸಗಿ ಹೋಸ್ಟ್ ವಿವರಗಳನ್ನು ತೆಗೆದುಹಾಕಿ.

### ರಸಪ್ರಶ್ನೆ ಅಪ್ಲಿಕೇಶನ್ ಪ್ರಾರಂಭವಾಗುತ್ತಿಲ್ಲ

**ಸಮಸ್ಯೆ:** `npm run serve` ವಿಫಲವಾಗುತ್ತದೆ

**ಪರಿಹಾರ:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### ಪೋರ್ಟ್ ಈಗಾಗಲೇ ಬಳಕೆಯಲ್ಲಿದೆ

**ಸಮಸ್ಯೆ:** ರಸಪ್ರಶ್ನೆ ಅಪ್ಲಿಕೇಶನ್‌ನ ಡೀಫಾಲ್ಟ್ ಪೋರ್ಟ್ 5173 ಈಗಾಗಲೇ ಬಳಕೆಯಲ್ಲಿದೆ.

**ಪರಿಹಾರ:** Vite ತೋರಿಸುವ ವಿಳಾಸವನ್ನು ಬಳಸಿ; ಅದು ಬೇರೆ ಪೋರ್ಟ್ ಆಯ್ಕೆ ಮಾಡಬಹುದು. ಅಥವಾ ಬಳಕೆಯಲ್ಲಿಲ್ಲದ ಪೋರ್ಟ್ ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಆಯ್ಕೆಮಾಡಿ. ಪೋರ್ಟ್ ಮುಕ್ತಗೊಳಿಸಲು ಸಂಬಂಧವಿಲ್ಲದ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ನಿಲ್ಲಿಸಬೇಡಿ.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### ರಸಪ್ರಶ್ನೆ ಲೋಡ್ ಆಗುತ್ತಿಲ್ಲ ಅಥವಾ ಖಾಲಿ ಪುಟ ಕಾಣುತ್ತಿದೆ

**ಸಮಸ್ಯೆ:** ರಸಪ್ರಶ್ನೆ ಅಪ್ಲಿಕೇಶನ್ ಲೋಡ್ ಆಗುತ್ತದೆ, ಆದರೆ ಖಾಲಿ ಪುಟ ಕಾಣಿಸುತ್ತದೆ

**ಪರಿಹಾರ:**

1. ದೋಷಗಳಿಗಾಗಿ ಬ್ರೌಸರ್ ಕನ್ಸೋಲ್ ಪರಿಶೀಲಿಸಿ (F12)
2. ಬ್ರೌಸರ್ ಕ್ಯಾಶ್ ಮತ್ತು ಕುಕೀಗಳನ್ನು ತೆರವುಗೊಳಿಸಿ
3. ಬೇರೆ ಬ್ರೌಸರ್ ಪ್ರಯತ್ನಿಸಿ
4. JavaScript ಸಕ್ರಿಯವಾಗಿದೆಯೇ ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ
5. ಜಾಹೀರಾತು ತಡೆಗಟ್ಟುವಿಕೆಗಳು ಅಡ್ಡಿಪಡಿಸುತ್ತಿವೆಯೇ ಪರಿಶೀಲಿಸಿ

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git ಮತ್ತು GitHub ಸಮಸ್ಯೆಗಳು

### Git ಗುರುತಿಸಲ್ಪಡುತ್ತಿಲ್ಲ

**ಸಮಸ್ಯೆ:** `git: command not found`

**ಪರಿಹಾರ:**

**Windows:**

- ಇಲ್ಲಿಂದ Git ಸ್ಥಾಪಿಸಿ [git-scm.com](https://git-scm.com/)
- ಸ್ಥಾಪನೆಯ ನಂತರ ಟರ್ಮಿನಲ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ

**macOS:**

> **ಸೂಚನೆ:** ನಿಮ್ಮಲ್ಲಿ Homebrew ಸ್ಥಾಪಿತವಾಗಿಲ್ಲದಿದ್ದರೆ, ಮೊದಲು ಅದನ್ನು ಸ್ಥಾಪಿಸಲು ಇಲ್ಲಿರುವ ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ [https://brew.sh/](https://brew.sh/) ಮೊದಲು ಅದನ್ನು ಸ್ಥಾಪಿಸಲು.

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

### ಕ್ಲೋನ್ ವಿಫಲವಾಗುತ್ತದೆ

**ಸಮಸ್ಯೆ:** `git clone` ದೃಢೀಕರಣ ದೋಷಗಳಿಂದ ವಿಫಲವಾಗುತ್ತದೆ

**ಪರಿಹಾರ:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### ಅನುಮತಿ ನಿರಾಕರಿಸಲಾಗಿದೆ (publickey)

**ಸಮಸ್ಯೆ:** SSH ಕೀ ದೃಢೀಕರಣ ವಿಫಲವಾಗುತ್ತದೆ

**ಪರಿಹಾರ:**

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

## Docsify ದಸ್ತಾವೇಜೀಕರಣದ ಸಮಸ್ಯೆಗಳು

### Docsify ಕಮಾಂಡ್ ಕಂಡುಬಂದಿಲ್ಲ

**ಸಮಸ್ಯೆ:** `docsify: command not found`

**ಪರಿಹಾರ:**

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

### ದಸ್ತಾವೇಜೀಕರಣ ಲೋಡ್ ಆಗುತ್ತಿಲ್ಲ

**ಸಮಸ್ಯೆ:** Docsify ಸರ್ವ್ ಆಗುತ್ತದೆ, ಆದರೆ ವಿಷಯ ಲೋಡ್ ಆಗುವುದಿಲ್ಲ

**ಪರಿಹಾರ:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### ಚಿತ್ರಗಳು ಕಾಣಿಸುತ್ತಿಲ್ಲ

**ಸಮಸ್ಯೆ:** ಚಿತ್ರಗಳ ಬದಲಿಗೆ ಮುರಿದ ಲಿಂಕ್ ಐಕಾನ್ ಕಾಣಿಸುತ್ತದೆ

**ಪರಿಹಾರ:**

1. ಚಿತ್ರದ ಮಾರ್ಗಗಳು ಸಂಬಂಧಿತವಾಗಿವೆಯೇ ಪರಿಶೀಲಿಸಿ
2. ಚಿತ್ರ ಫೈಲ್‌ಗಳು ರೆಪೊಸಿಟರಿಯಲ್ಲಿವೆಯೇ ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ
3. ಬ್ರೌಸರ್ ಕ್ಯಾಶ್ ತೆರವುಗೊಳಿಸಿ
4. ಫೈಲ್ ವಿಸ್ತರಣೆಗಳು ಹೊಂದಿಕೆಯಾಗಿವೆಯೇ ಪರಿಶೀಲಿಸಿ (ಕೆಲವು ಸಿಸ್ಟಂಗಳಲ್ಲಿ ಅಕ್ಷರಗಳ ದೊಡ್ಡಕ್ಷರ-ಚಿಕ್ಕಕ್ಷರ ವ್ಯತ್ಯಾಸವನ್ನು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ)

## ಡೇಟಾ ಮತ್ತು ಫೈಲ್ ಸಮಸ್ಯೆಗಳು

### ಫೈಲ್ ಕಂಡುಬಂದಿಲ್ಲ ಎಂಬ ದೋಷಗಳು

**ಸಮಸ್ಯೆ:** `FileNotFoundError` ಡೇಟಾ ಲೋಡ್ ಮಾಡುವಾಗ

**ಪರಿಹಾರ:**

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

### CSV ಓದುವ ದೋಷಗಳು

**ಸಮಸ್ಯೆ:** CSV ಫೈಲ್‌ಗಳನ್ನು ಓದುವಾಗ ದೋಷಗಳು

**ಪರಿಹಾರ:**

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

### ದೊಡ್ಡ ಡೇಟಾಸೆಟ್‌ಗಳೊಂದಿಗೆ ಮೆಮೊರಿ ದೋಷಗಳು

**ಸಮಸ್ಯೆ:** `MemoryError` ದೊಡ್ಡ ಫೈಲ್‌ಗಳನ್ನು ಲೋಡ್ ಮಾಡುವಾಗ

**ಪರಿಹಾರ:**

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

## ಕಾರ್ಯಕ್ಷಮತೆಯ ಸಮಸ್ಯೆಗಳು

### ನೋಟ್‌ಬುಕ್ ನಿಧಾನವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿದೆ

**ಸಮಸ್ಯೆ:** ನೋಟ್‌ಬುಕ್‌ಗಳು ಬಹಳ ನಿಧಾನವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ

**ಪರಿಹಾರ:**

1. **ಕರ್ನಲ್ ಮರುಪ್ರಾರಂಭಿಸಿ ಮತ್ತು ಔಟ್‌ಪುಟ್ ತೆರವುಗೊಳಿಸಿ**
   - Kernel → Restart & Clear Output

2. **ಬಳಕೆಯಲ್ಲಿಲ್ಲದ ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ಮುಚ್ಚಿ**

3. **ಕೋಡ್ ಅನ್ನು ಉತ್ತಮಗೊಳಿಸಿ:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **ದೊಡ್ಡ ಡೇಟಾಸೆಟ್‌ಗಳ ಮಾದರಿ ಬಳಸಿ:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### ಬ್ರೌಸರ್ ಕ್ರ್ಯಾಶ್ ಆಗುತ್ತಿದೆ

**ಸಮಸ್ಯೆ:** ಬ್ರೌಸರ್ ಕ್ರ್ಯಾಶ್ ಆಗುತ್ತದೆ ಅಥವಾ ಪ್ರತಿಕ್ರಿಯಿಸುವುದನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ

**ಪರಿಹಾರ:**

1. ಬಳಕೆಯಲ್ಲಿಲ್ಲದ ಟ್ಯಾಬ್‌ಗಳನ್ನು ಮುಚ್ಚಿ
2. ಬ್ರೌಸರ್ ಕ್ಯಾಶ್ ತೆರವುಗೊಳಿಸಿ
3. ಬ್ರೌಸರ್ ಮೆಮೊರಿಯನ್ನು ಹೆಚ್ಚಿಸಿ (Chrome: `chrome://settings/system`)
4. ಬದಲಿಗೆ JupyterLab ಬಳಸಿ:

```bash
pip install jupyterlab
jupyter lab
```

## ಹೆಚ್ಚುವರಿ ಸಹಾಯ ಪಡೆಯುವುದು

### ಸಹಾಯ ಕೇಳುವ ಮೊದಲು

1. ಈ ಸಮಸ್ಯೆ ಪರಿಹಾರ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಪರಿಶೀಲಿಸಿ
2. ಹುಡುಕಿ [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. ಪರಿಶೀಲಿಸಿ [INSTALLATION.md](INSTALLATION.md) ಮತ್ತು [USAGE.md](USAGE.md)
4. ದೋಷ ಸಂದೇಶವನ್ನು ಆನ್‌ಲೈನ್‌ನಲ್ಲಿ ಹುಡುಕಲು ಪ್ರಯತ್ನಿಸಿ

### ಸಹಾಯವನ್ನು ಹೇಗೆ ಕೇಳುವುದು

ಸಮಸ್ಯೆ ವರದಿ ಮಾಡುವಾಗ ಅಥವಾ ಸಹಾಯ ಕೇಳುವಾಗ, ಇವುಗಳನ್ನು ಸೇರಿಸಿ:

1. **ಆಪರೇಟಿಂಗ್ ಸಿಸ್ಟಂ**: Windows, macOS, ಅಥವಾ Linux (ಯಾವ ವಿತರಣೆ)
2. **Python ಆವೃತ್ತಿ**: ಚಲಾಯಿಸಿ `python --version`
3. **ದೋಷ ಸಂದೇಶ**: ಸಂಪೂರ್ಣ ದೋಷ ಸಂದೇಶವನ್ನು ನಕಲಿಸಿ
4. **ಮರುಉತ್ಪಾದನೆಗೆ ಬೇಕಾದ ಹಂತಗಳು**: ದೋಷ ಸಂಭವಿಸುವ ಮೊದಲು ನೀವು ಏನು ಮಾಡಿದ್ದೀರಿ
5. **ನೀವು ಪ್ರಯತ್ನಿಸಿದವು**: ನೀವು ಈಗಾಗಲೇ ಪ್ರಯತ್ನಿಸಿದ ಪರಿಹಾರಗಳು

**ಉದಾಹರಣೆ:**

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

### ಸಮುದಾಯ ಸಂಪನ್ಮೂಲಗಳು

- **GitHub Issues**: [ಪುನರುತ್ಪಾದಿಸಬಹುದಾದ ಪಾಠ ಅಥವಾ ಮಾದರಿ ದೋಷವನ್ನು ವರದಿ ಮಾಡಿ](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [ಮೀಸಲಾದ ಚಾನಲ್‌ನಲ್ಲಿ ಕೋರ್ಸ್ ಅಥವಾ ಸೆಟಪ್‌ಗೆ ಸಂಬಂಧಿಸಿದ ಪ್ರಶ್ನೆಗಳನ್ನು ಕೇಳಿ](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [ಪ್ರಶ್ನೋತ್ತರ ವೇದಿಕೆಗಳು](https://docs.microsoft.com/answers/)

### ಸಂಬಂಧಿತ ದಸ್ತಾವೇಜೀಕರಣ

- [INSTALLATION.md](INSTALLATION.md) - ಸೆಟಪ್ ಸೂಚನೆಗಳು
- [USAGE.md](USAGE.md) - ಪಠ್ಯಕ್ರಮವನ್ನು ಹೇಗೆ ಬಳಸುವುದು
- [CONTRIBUTING.md](CONTRIBUTING.md) - ಕೊಡುಗೆ ನೀಡುವುದು ಹೇಗೆ
- [README.md](README.md) - ಯೋಜನೆಯ ಅವಲೋಕನ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->