# ട്രബിൾഷൂട്ടിംഗ് ഗൈഡ്

Data Science for Beginners പാഠ്യപദ്ധതിയിൽ പ്രവർത്തിക്കുമ്പോൾ നിങ്ങൾക്ക് നേരിടാവുന്ന സാധാരണ പ്രശ്നങ്ങൾക്കുള്ള പരിഹാരങ്ങൾ ഈ ഗൈഡിൽ നൽകുന്നു.

## ഉള്ളടക്കപ്പട്ടിക

- [Python, Jupyter പ്രശ്നങ്ങൾ](#python-and-jupyter-issues)
- [പാക്കേജ്, ഡിപൻഡൻസി പ്രശ്നങ്ങൾ](#package-and-dependency-issues)
- [Jupyter Notebook പ്രശ്നങ്ങൾ](#jupyter-notebook-issues)
- [ക്വിസ് ആപ്ലിക്കേഷൻ പ്രശ്നങ്ങൾ](#quiz-application-issues)
- [Git, GitHub പ്രശ്നങ്ങൾ](#git-and-github-issues)
- [Docsify ഡോക്യുമെന്റേഷൻ പ്രശ്നങ്ങൾ](#docsify-documentation-issues)
- [ഡാറ്റ, ഫയൽ പ്രശ്നങ്ങൾ](#data-and-file-issues)
- [പ്രകടന പ്രശ്നങ്ങൾ](#performance-issues)
- [കൂടുതൽ സഹായം ലഭിക്കൽ](#getting-additional-help)

## Python, Jupyter പ്രശ്നങ്ങൾ

### Python കണ്ടെത്താനായില്ല അല്ലെങ്കിൽ തെറ്റായ പതിപ്പാണ്

**പ്രശ്നം:** `python: command not found` അല്ലെങ്കിൽ തെറ്റായ Python പതിപ്പ്

**പരിഹാരം:**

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

**Windows-നുള്ള പരിഹാരം:**

1. ഇതിൽ നിന്ന് Python വീണ്ടും ഇൻസ്റ്റാൾ ചെയ്യുക [python.org](https://www.python.org/)
2. ഇൻസ്റ്റാളേഷൻ സമയത്ത്, "Add Python to PATH" തിരഞ്ഞെടുക്കുക
3. നിങ്ങളുടെ ടെർമിനൽ പുനരാരംഭിക്കുക/കമാൻഡ് പ്രോംപ്റ്റ്

### വെർച്വൽ എൻവയോൺമെന്റ് സജീവമാക്കുന്നതിലെ പ്രശ്നങ്ങൾ

**പ്രശ്നം:** വെർച്വൽ എൻവയോൺമെന്റ് സജീവമാകുന്നില്ല

**പരിഹാരം:**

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

**സജീവമായെന്ന് ഉറപ്പാക്കുക:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter കേർണൽ പ്രശ്നങ്ങൾ

**പ്രശ്നം:** "കേർണൽ കണ്ടെത്താനായില്ല" അല്ലെങ്കിൽ "കേർണൽ തുടർച്ചയായി നിലയ്ക്കുന്നു"

**പരിഹാരം:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**പ്രശ്നം:** Jupyter-ൽ തെറ്റായ Python പതിപ്പ്

**പരിഹാരം:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## പാക്കേജ്, ഡിപൻഡൻസി പ്രശ്നങ്ങൾ

### ഇംപോർട്ട് പിശകുകൾ

**പ്രശ്നം:** `ModuleNotFoundError: No module named 'pandas'` (അല്ലെങ്കിൽ മറ്റ് പാക്കേജുകൾ)

**പരിഹാരം:**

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

### Pip ഇൻസ്റ്റാളേഷൻ പരാജയങ്ങൾ

**പ്രശ്നം:** `pip install` അനുമതി പിശകുകളോടെ പരാജയപ്പെടുന്നു

**പരിഹാരം:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**പ്രശ്നം:** `pip install` SSL സർട്ടിഫിക്കറ്റ് പിശകുകളോടെ പരാജയപ്പെടുന്നു

**പരിഹാരം:**

സിസ്റ്റം ക്ലോക്ക്, പ്രോക്സി ക്രമീകരണങ്ങൾ, സർട്ടിഫിക്കറ്റ് ശൃംഖല എന്നിവ പരിശോധിക്കുക. നിയന്ത്രിത നെറ്റ്‌വർക്കിലാണെങ്കിൽ, അംഗീകൃത പാക്കേജ് ക്രമീകരണവും CA സർട്ടിഫിക്കറ്റും നിങ്ങളുടെ അഡ്മിനിസ്ട്രേറ്ററോട് ചോദിക്കുക. സർട്ടിഫിക്കറ്റ് പരിശോധന സജീവമായി നിലനിർത്തുക; പരാജയപ്പെട്ട വിശ്വാസ പരിശോധന മറികടക്കാൻ `--trusted-host` ഉപയോഗിക്കരുത്. സ്വകാര്യ ഫീഡ് വിലാസങ്ങളോ ക്രെഡൻഷ്യലുകളോ കോഴ്‌സ് ഫയലുകളിൽ പകർത്തരുത്.

### പാക്കേജ് പതിപ്പുകൾ തമ്മിലുള്ള പൊരുത്തക്കേടുകൾ

**പ്രശ്നം:** പൊരുത്തമില്ലാത്ത പാക്കേജ് പതിപ്പുകൾ

**പരിഹാരം:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook പ്രശ്നങ്ങൾ

### Jupyter ആരംഭിക്കുന്നില്ല

**പ്രശ്നം:** `jupyter lab` കമാൻഡ് കണ്ടെത്താനായില്ല

**പരിഹാരം:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### നോട്ട്ബുക്ക് ലോഡ് ചെയ്യുകയോ സേവ് ചെയ്യുകയോ ചെയ്യുന്നില്ല

**പ്രശ്നം:** "നോട്ട്ബുക്ക് ലോഡ് ചെയ്യാനായില്ല" അല്ലെങ്കിൽ സേവ് ചെയ്യുന്നതിലെ പിശകുകൾ

**പരിഹാരം:**

1. ഫയൽ അനുമതികൾ പരിശോധിക്കുക

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. ഫയൽ കേടായിട്ടുണ്ടോ എന്ന് പരിശോധിക്കുക

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. നിങ്ങളുടെ ജോലിയുടെ ഒരു പകർപ്പ് സേവ് ചെയ്ത ശേഷം JupyterLab അടച്ച് വീണ്ടും തുറക്കുക. ഫയൽ തന്നെ അസാധുവായ JSON ആണെങ്കിൽ, ബ്രൗസർ കാഷെ മായ്ക്കുന്നത് അത് ശരിയാക്കില്ല; സേവ് ചെയ്യാത്ത ജോലിയെ മാറ്റിസ്ഥാപിക്കാതെ യഥാർത്ഥ റിപ്പോസിറ്ററി പതിപ്പുമായി താരതമ്യം ചെയ്യുക.

### സെൽ പ്രവർത്തിക്കുന്നില്ല

**പ്രശ്നം:** സെൽ "In [*]" എന്നതിൽ കുടുങ്ങിയിരിക്കുന്നു അല്ലെങ്കിൽ അനന്തമായി തുടരുന്നു

**പരിഹാരം:**

1. **കേർണൽ തടയുക**: "Interrupt" ബട്ടൺ ക്ലിക്ക് ചെയ്യുക അല്ലെങ്കിൽ അമർത്തുക `I, I`
2. **കേർണൽ പുനരാരംഭിക്കുക**: Kernel മെനു → Restart
3. **അനന്തമായ ലൂപ്പുകൾ ഉണ്ടോ എന്ന് പരിശോധിക്കുക** നിങ്ങളുടെ കോഡിൽ
4. **ഔട്ട്പുട്ട് മായ്ക്കുക**: Cell → All Output → Clear

### പ്ലോട്ടുകൾ പ്രദർശിപ്പിക്കുന്നില്ല

**പ്രശ്നം:** `matplotlib` നോട്ട്ബുക്കിൽ പ്ലോട്ടുകൾ കാണുന്നില്ല

**പരിഹാരം:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**ഓപ്ഷണൽ ഇന്ററാക്ടീവ് പ്ലോട്ടുകൾ:** അനുയോജ്യമായത് ഇൻസ്റ്റാൾ ചെയ്യുക `ipympl` താഴെക്കൊടുത്തിരിക്കുന്ന നോട്ട്ബുക്ക്-മാത്രം മാജിക് ഉപയോഗിക്കുന്നതിന് മുമ്പ് നിങ്ങളുടെ എൻവയോൺമെന്റിൽ ബാക്കെൻഡ്. സാധാരണ കോഴ്‌സ് പരിശോധനകൾ സ്റ്റാറ്റിക് പ്ലോട്ടുകൾ ഉപയോഗിക്കുന്നു; ഇതിന്റെ ആവശ്യമില്ല.

```python
%matplotlib widget
```

## ക്വിസ് ആപ്ലിക്കേഷൻ പ്രശ്നങ്ങൾ

### npm ci പരാജയപ്പെടുന്നു

**പ്രശ്നം:** ഇത് പ്രവർത്തിപ്പിക്കുമ്പോഴുള്ള പിശകുകൾ `npm ci`

**പരിഹാരം:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

ചേർത്തിട്ടുള്ള ലോക്ക്ഫയൽ അതേപടി നിലനിർത്തുക. ഡിപൻഡൻസി പൊരുത്തക്കേട് മറച്ചുവെക്കാൻ അത് ഇല്ലാതാക്കുകയോ `--legacy-peer-deps` ഉപയോഗിക്കുകയോ ചെയ്യരുത്. പിശക് പ്രാമാണീകരണമോ നെറ്റ്‌വർക്കോ സംബന്ധിച്ചതാണെങ്കിൽ, നിങ്ങളുടെ സ്ഥാപനത്തിന്റെ അംഗീകൃത പാക്കേജ് സജ്ജീകരണം ഉപയോഗിക്കുക. സഹായം അഭ്യർത്ഥിക്കുമ്പോൾ കൃത്യമായ പിശകും റൺടൈം പതിപ്പുകളും ഉൾപ്പെടുത്തുക; എന്നാൽ ടോക്കണുകളും സ്വകാര്യ ഹോസ്റ്റ് വിവരങ്ങളും നീക്കം ചെയ്യുക.

### ക്വിസ് ആപ്പ് ആരംഭിക്കുന്നില്ല

**പ്രശ്നം:** `npm run serve` പരാജയപ്പെടുന്നു

**പരിഹാരം:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### പോർട്ട് ഇതിനകം ഉപയോഗത്തിലാണ്

**പ്രശ്നം:** ക്വിസ് ആപ്പിന്റെ ഡിഫോൾട്ട് പോർട്ടായ 5173 ഇതിനകം ഉപയോഗത്തിലാണ്.

**പരിഹാരം:** Vite കാണിക്കുന്ന വിലാസം ഉപയോഗിക്കുക; അത് മറ്റൊരു പോർട്ട് തിരഞ്ഞെടുക്കാനിടയുണ്ട്. അല്ലെങ്കിൽ ഉപയോഗത്തിലില്ലാത്ത ഒരു പോർട്ട് വ്യക്തമായി തിരഞ്ഞെടുക്കുക. ഒരു പോർട്ട് ഒഴിവാക്കാൻ ബന്ധമില്ലാത്ത ആപ്ലിക്കേഷൻ അവസാനിപ്പിക്കരുത്.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### ക്വിസ് ലോഡ് ചെയ്യുന്നില്ല അല്ലെങ്കിൽ ശൂന്യമായ പേജ്

**പ്രശ്നം:** ക്വിസ് ആപ്പ് ലോഡ് ചെയ്യുന്നു, പക്ഷേ ശൂന്യമായ പേജാണ് കാണിക്കുന്നത്

**പരിഹാരം:**

1. പിശകുകൾക്കായി ബ്രൗസർ കൺസോൾ പരിശോധിക്കുക (F12)
2. ബ്രൗസർ കാഷെയും കുക്കികളും മായ്ക്കുക
3. മറ്റൊരു ബ്രൗസർ പരീക്ഷിക്കുക
4. JavaScript പ്രവർത്തനക്ഷമമാണെന്ന് ഉറപ്പാക്കുക
5. പരസ്യ തടയൽ ഉപകരണങ്ങൾ തടസ്സം സൃഷ്ടിക്കുന്നുണ്ടോ എന്ന് പരിശോധിക്കുക

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git, GitHub പ്രശ്നങ്ങൾ

### Git തിരിച്ചറിയുന്നില്ല

**പ്രശ്നം:** `git: command not found`

**പരിഹാരം:**

**Windows:**

- ഇതിൽ നിന്ന് Git ഇൻസ്റ്റാൾ ചെയ്യുക [git-scm.com](https://git-scm.com/)
- ഇൻസ്റ്റാളേഷനുശേഷം ടെർമിനൽ പുനരാരംഭിക്കുക

**macOS:**

> **കുറിപ്പ്:** Homebrew ഇൻസ്റ്റാൾ ചെയ്തിട്ടില്ലെങ്കിൽ, അത് ഇൻസ്റ്റാൾ ചെയ്യുന്നതിന് ആദ്യം [https://brew.sh/](https://brew.sh/) ലുള്ള നിർദ്ദേശങ്ങൾ പിന്തുടരുക.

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

### ക്ലോൺ ചെയ്യുന്നത് പരാജയപ്പെടുന്നു

**പ്രശ്നം:** `git clone` പ്രാമാണീകരണ പിശകുകളോടെ പരാജയപ്പെടുന്നു

**പരിഹാരം:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### അനുമതി നിഷേധിച്ചു (publickey)

**പ്രശ്നം:** SSH കീ പ്രാമാണീകരണം പരാജയപ്പെടുന്നു

**പരിഹാരം:**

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

## Docsify ഡോക്യുമെന്റേഷൻ പ്രശ്നങ്ങൾ

### Docsify കമാൻഡ് കണ്ടെത്താനായില്ല

**പ്രശ്നം:** `docsify: command not found`

**പരിഹാരം:**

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

### ഡോക്യുമെന്റേഷൻ ലോഡ് ചെയ്യുന്നില്ല

**പ്രശ്നം:** Docsify പ്രവർത്തിക്കുന്നു, പക്ഷേ ഉള്ളടക്കം ലോഡ് ചെയ്യുന്നില്ല

**പരിഹാരം:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### ചിത്രങ്ങൾ പ്രദർശിപ്പിക്കുന്നില്ല

**പ്രശ്നം:** ചിത്രങ്ങൾക്ക് പകരം തകർന്ന ലിങ്കിന്റെ ഐക്കൺ കാണുന്നു

**പരിഹാരം:**

1. ചിത്രങ്ങളുടെ പാതകൾ ആപേക്ഷികമാണെന്ന് ഉറപ്പാക്കുക
2. ചിത്ര ഫയലുകൾ റിപ്പോസിറ്ററിയിലുണ്ടെന്ന് ഉറപ്പാക്കുക
3. ബ്രൗസർ കാഷെ മായ്ക്കുക
4. ഫയൽ എക്സ്റ്റൻഷനുകൾ പൊരുത്തപ്പെടുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക (ചില സിസ്റ്റങ്ങളിൽ അക്ഷരവലുപ്പം വ്യത്യാസമുള്ളതാണ്)

## ഡാറ്റ, ഫയൽ പ്രശ്നങ്ങൾ

### ഫയൽ കണ്ടെത്താനായില്ല എന്ന പിശകുകൾ

**പ്രശ്നം:** `FileNotFoundError` ഡാറ്റ ലോഡ് ചെയ്യുമ്പോൾ

**പരിഹാരം:**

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

### CSV വായിക്കുന്നതിലെ പിശകുകൾ

**പ്രശ്നം:** CSV ഫയലുകൾ വായിക്കുന്നതിലെ പിശകുകൾ

**പരിഹാരം:**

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

### വലിയ ഡാറ്റാസെറ്റുകളിലെ മെമ്മറി പിശകുകൾ

**പ്രശ്നം:** `MemoryError` വലിയ ഫയലുകൾ ലോഡ് ചെയ്യുമ്പോൾ

**പരിഹാരം:**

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

## പ്രകടന പ്രശ്നങ്ങൾ

### നോട്ട്ബുക്ക് മന്ദഗതിയിൽ പ്രവർത്തിക്കുന്നു

**പ്രശ്നം:** നോട്ട്ബുക്കുകൾ വളരെ മന്ദഗതിയിലാണ് പ്രവർത്തിക്കുന്നത്

**പരിഹാരം:**

1. **കേർണൽ പുനരാരംഭിച്ച് ഔട്ട്പുട്ട് മായ്ക്കുക**
   - Kernel → Restart & Clear Output

2. **ഉപയോഗിക്കാത്ത നോട്ട്ബുക്കുകൾ അടയ്ക്കുക**

3. **കോഡ് ഒപ്റ്റിമൈസ് ചെയ്യുക:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **വലിയ ഡാറ്റാസെറ്റുകളുടെ സാമ്പിൾ ഉപയോഗിക്കുക:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### ബ്രൗസർ തകരുന്നു

**പ്രശ്നം:** ബ്രൗസർ തകരുകയോ പ്രതികരിക്കാതാകുകയോ ചെയ്യുന്നു

**പരിഹാരം:**

1. ഉപയോഗിക്കാത്ത ടാബുകൾ അടയ്ക്കുക
2. ബ്രൗസർ കാഷെ മായ്ക്കുക
3. ബ്രൗസർ മെമ്മറി വർധിപ്പിക്കുക (Chrome: `chrome://settings/system`)
4. പകരം JupyterLab ഉപയോഗിക്കുക:

```bash
pip install jupyterlab
jupyter lab
```

## കൂടുതൽ സഹായം ലഭിക്കൽ

### സഹായം ചോദിക്കുന്നതിന് മുമ്പ്

1. ഈ ട്രബിൾഷൂട്ടിംഗ് ഗൈഡ് പരിശോധിക്കുക
2. തിരയുക [GitHub പ്രശ്നങ്ങൾ](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. പരിശോധിക്കുക [INSTALLATION.md](INSTALLATION.md) യും [USAGE.md](USAGE.md)
4. പിശക് സന്ദേശം ഓൺലൈനിൽ തിരയാൻ ശ്രമിക്കുക

### സഹായം എങ്ങനെ ചോദിക്കാം

ഒരു ഇഷ്യൂ സൃഷ്ടിക്കുമ്പോഴോ സഹായം ചോദിക്കുമ്പോഴോ, ഇവ ഉൾപ്പെടുത്തുക:

1. **ഓപ്പറേറ്റിംഗ് സിസ്റ്റം**: Windows, macOS, അല്ലെങ്കിൽ Linux (ഏത് വിതരണമാണ്)
2. **Python പതിപ്പ്**: പ്രവർത്തിപ്പിക്കുക `python --version`
3. **പിശക് സന്ദേശം**: പൂർണ്ണമായ പിശക് സന്ദേശം പകർത്തുക
4. **പുനരാവർത്തിക്കാനുള്ള ഘട്ടങ്ങൾ**: പിശക് സംഭവിക്കുന്നതിന് മുമ്പ് നിങ്ങൾ ചെയ്തത്
5. **നിങ്ങൾ പരീക്ഷിച്ച കാര്യങ്ങൾ**: നിങ്ങൾ ഇതിനകം പരീക്ഷിച്ച പരിഹാരങ്ങൾ

**ഉദാഹരണം:**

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

### കമ്മ്യൂണിറ്റി വിഭവങ്ങൾ

- **GitHub Issues**: [പുനരാവർത്തിക്കാവുന്ന പാഠത്തിലെയോ സാമ്പിളിലെയോ പിശക് റിപ്പോർട്ട് ചെയ്യുക](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [കോഴ്‌സിനെയോ സജ്ജീകരണത്തെയോ കുറിച്ചുള്ള ചോദ്യങ്ങൾ നിർദ്ദിഷ്ട ചാനലിൽ ചോദിക്കുക](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [ചോദ്യോത്തര ഫോറങ്ങൾ](https://docs.microsoft.com/answers/)

### ബന്ധപ്പെട്ട ഡോക്യുമെന്റേഷൻ

- [INSTALLATION.md](INSTALLATION.md) - സജ്ജീകരണ നിർദ്ദേശങ്ങൾ
- [USAGE.md](USAGE.md) - പാഠ്യപദ്ധതി എങ്ങനെ ഉപയോഗിക്കാം
- [CONTRIBUTING.md](CONTRIBUTING.md) - എങ്ങനെ സംഭാവന ചെയ്യാം
- [README.md](README.md) - പ്രോജക്റ്റിന്റെ അവലോകനം

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->