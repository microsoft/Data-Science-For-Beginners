# సమస్యల పరిష్కార మార్గదర్శిని

Data Science for Beginners పాఠ్యాంశంతో పని చేస్తున్నప్పుడు ఎదురయ్యే సాధారణ సమస్యలకు ఈ మార్గదర్శిని పరిష్కారాలను అందిస్తుంది.

## విషయ సూచిక

- [Python మరియు Jupyter సమస్యలు](#python-and-jupyter-issues)
- [ప్యాకేజీ మరియు డిపెండెన్సీ సమస్యలు](#package-and-dependency-issues)
- [Jupyter Notebook సమస్యలు](#jupyter-notebook-issues)
- [క్విజ్ అప్లికేషన్ సమస్యలు](#quiz-application-issues)
- [Git మరియు GitHub సమస్యలు](#git-and-github-issues)
- [Docsify డాక్యుమెంటేషన్ సమస్యలు](#docsify-documentation-issues)
- [డేటా మరియు ఫైల్ సమస్యలు](#data-and-file-issues)
- [పనితీరు సమస్యలు](#performance-issues)
- [అదనపు సహాయం పొందడం](#getting-additional-help)

## Python మరియు Jupyter సమస్యలు

### Python కనుగొనబడలేదు లేదా తప్పు సంస్కరణ ఉంది

**సమస్య:** `python: command not found` లేదా తప్పు Python సంస్కరణ

**పరిష్కారం:**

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

**Windows పరిష్కారం:**

1. Pythonను మళ్లీ ఇన్‌స్టాల్ చేయండి: [python.org](https://www.python.org/)
2. ఇన్‌స్టాలేషన్ సమయంలో, "Add Python to PATH" ఎంపికను ఎంచుకోండి
3. మీ టెర్మినల్‌ను మళ్లీ ప్రారంభించండి/కమాండ్ ప్రాంప్ట్

### వర్చువల్ ఎన్విరాన్‌మెంట్‌ను యాక్టివేట్ చేయడంలో సమస్యలు

**సమస్య:** వర్చువల్ ఎన్విరాన్‌మెంట్ యాక్టివేట్ కావడం లేదు

**పరిష్కారం:**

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

**యాక్టివేషన్‌ను ధృవీకరించండి:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter కెర్నల్ సమస్యలు

**సమస్య:** "కెర్నల్ కనుగొనబడలేదు" లేదా "కెర్నల్ పదేపదే ఆగిపోతోంది"

**పరిష్కారం:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**సమస్య:** Jupyterలో తప్పు Python సంస్కరణ

**పరిష్కారం:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## ప్యాకేజీ మరియు డిపెండెన్సీ సమస్యలు

### ఇంపోర్ట్ లోపాలు

**సమస్య:** `ModuleNotFoundError: No module named 'pandas'` (లేదా ఇతర ప్యాకేజీలు)

**పరిష్కారం:**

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

### Pip ఇన్‌స్టాలేషన్ విఫలమవడం

**సమస్య:** `pip install` అనుమతి లోపాలతో విఫలమవుతోంది

**పరిష్కారం:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**సమస్య:** `pip install` SSL సర్టిఫికెట్ లోపాలతో విఫలమవుతోంది

**పరిష్కారం:**

సిస్టమ్ గడియారం, ప్రాక్సీ సెట్టింగ్‌లు, సర్టిఫికెట్ చైన్‌ను తనిఖీ చేయండి. నిర్వహణలో ఉన్న నెట్‌వర్క్‌లో ఉంటే, ఆమోదించిన ప్యాకేజీ కాన్ఫిగరేషన్ మరియు CA సర్టిఫికెట్ కోసం మీ నిర్వాహకుడిని అడగండి. సర్టిఫికెట్ ధృవీకరణను ఆన్‌లోనే ఉంచండి; విఫలమవుతున్న నమ్మక ధృవీకరణను దాటవేయడానికి `--trusted-host` ను ఉపయోగించవద్దు. ప్రైవేట్ ఫీడ్ చిరునామాలు లేదా ఆధారాలను కోర్సు ఫైళ్లలో కాపీ చేయవద్దు.

### ప్యాకేజీ సంస్కరణల మధ్య వైరుధ్యాలు

**సమస్య:** అనుకూలం కాని ప్యాకేజీ సంస్కరణలు

**పరిష్కారం:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook సమస్యలు

### Jupyter ప్రారంభం కావడం లేదు

**సమస్య:** `jupyter lab` కమాండ్ కనుగొనబడలేదు

**పరిష్కారం:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook లోడ్ కావడం లేదా సేవ్ కావడం లేదు

**సమస్య:** "Notebook లోడ్ కావడంలో విఫలమైంది" లేదా సేవ్ లోపాలు

**పరిష్కారం:**

1. ఫైల్ అనుమతులను తనిఖీ చేయండి

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. ఫైల్ దెబ్బతినిందేమో తనిఖీ చేయండి

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. మీ పనిని ఒక కాపీగా సేవ్ చేసిన తర్వాత JupyterLabను మూసి మళ్లీ తెరవండి. ఫైల్‌లోనే చెల్లని JSON ఉంటే, బ్రౌజర్ కాష్‌ను తొలగించడం వల్ల అది సరిచేయబడదు; సేవ్ చేయని పనిని భర్తీ చేయకుండా, దాన్ని అసలు రిపాజిటరీ సంస్కరణతో పోల్చండి.

### సెల్ అమలు కావడం లేదు

**సమస్య:** సెల్ ఈ స్థితిలో నిలిచిపోయింది: "In [*]" లేదా అమలు కావడానికి చాలా సమయం పడుతోంది

**పరిష్కారం:**

1. **కెర్నల్‌ను ఆపండి**: "Interrupt" బటన్‌ను క్లిక్ చేయండి లేదా నొక్కండి `I, I`
2. **కెర్నల్‌ను మళ్లీ ప్రారంభించండి**: Kernel మెను → Restart
3. **అనంతమైన లూప్‌లు ఉన్నాయేమో చూడండి** మీ కోడ్‌లో
4. **అవుట్‌పుట్‌ను తొలగించండి**: Cell → All Output → Clear

### ప్లాట్‌లు ప్రదర్శించబడటం లేదు

**సమస్య:** `matplotlib` ప్లాట్‌లు నోట్‌బుక్‌లో కనిపించడం లేదు

**పరిష్కారం:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**ఐచ్ఛిక ఇంటరాక్టివ్ ప్లాట్‌లు:** అనుకూలమైనదాన్ని ఇన్‌స్టాల్ చేయండి `ipympl` కింది నోట్‌బుక్‌కే పరిమితమైన మ్యాజిక్‌ను ఉపయోగించే ముందు మీ ఎన్విరాన్‌మెంట్‌లో బ్యాకెండ్‌ను ఇన్‌స్టాల్ చేయండి. కోర్సులోని సాధారణ తనిఖీలకు స్టాటిక్ ప్లాట్‌లు సరిపోతాయి; దీని అవసరం లేదు.

```python
%matplotlib widget
```

## క్విజ్ అప్లికేషన్ సమస్యలు

### npm ci విఫలమవుతోంది

**సమస్య:** దీన్ని అమలు చేస్తున్నప్పుడు లోపాలు `npm ci`

**పరిష్కారం:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

రిపాజిటరీలో ఉన్న లాక్‌ఫైల్‌ను అలాగే ఉంచండి. డిపెండెన్సీ వైరుధ్యాన్ని దాచడానికి దాన్ని తొలగించవద్దు లేదా `--legacy-peer-deps` ను ఉపయోగించవద్దు. లోపం ప్రామాణీకరణ లేదా నెట్‌వర్క్‌కు సంబంధించినదైతే, మీ సంస్థ ఆమోదించిన ప్యాకేజీ సెటప్‌ను ఉపయోగించండి. సహాయం కోసం అభ్యర్థనలో ఖచ్చితమైన లోపం మరియు రన్‌టైమ్ సంస్కరణలను చేర్చండి; అయితే టోకెన్‌లు, ప్రైవేట్ హోస్ట్ వివరాలను తొలగించండి.

### క్విజ్ యాప్ ప్రారంభం కావడం లేదు

**సమస్య:** `npm run serve` విఫలమవుతోంది

**పరిష్కారం:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### పోర్ట్ ఇప్పటికే ఉపయోగంలో ఉంది

**సమస్య:** క్విజ్ యాప్ యొక్క డిఫాల్ట్ పోర్ట్ 5173 ఇప్పటికే ఉపయోగంలో ఉంది.

**పరిష్కారం:** Vite చూపించిన చిరునామాను ఉపయోగించండి; అది వేరే పోర్ట్‌ను ఎంచుకోవచ్చు. లేదా ఉపయోగంలో లేని పోర్ట్‌ను స్పష్టంగా ఎంచుకోండి. పోర్ట్‌ను ఖాళీ చేయడానికి సంబంధం లేని అప్లికేషన్‌ను ఆపవద్దు.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### క్విజ్ లోడ్ కావడం లేదు లేదా ఖాళీ పేజీ కనిపిస్తోంది

**సమస్య:** క్విజ్ యాప్ లోడ్ అవుతోంది, కానీ ఖాళీ పేజీ కనిపిస్తోంది

**పరిష్కారం:**

1. లోపాల కోసం బ్రౌజర్ కన్సోల్‌ను తనిఖీ చేయండి (F12)
2. బ్రౌజర్ కాష్ మరియు కుకీలను తొలగించండి
3. వేరే బ్రౌజర్‌ను ప్రయత్నించండి
4. JavaScript ప్రారంభించబడిందని నిర్ధారించుకోండి
5. యాడ్ బ్లాకర్లు అడ్డుకుంటున్నాయేమో తనిఖీ చేయండి

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git మరియు GitHub సమస్యలు

### Git గుర్తించబడటం లేదు

**సమస్య:** `git: command not found`

**పరిష్కారం:**

**Windows:**

- Gitను ఇక్కడి నుంచి ఇన్‌స్టాల్ చేయండి: [git-scm.com](https://git-scm.com/)
- ఇన్‌స్టాలేషన్ తర్వాత టెర్మినల్‌ను మళ్లీ ప్రారంభించండి

**macOS:**

> **గమనిక:** మీరు Homebrewను ఇన్‌స్టాల్ చేయకపోతే, దాన్ని ఇన్‌స్టాల్ చేయడానికి ముందుగా సూచనలను ఇక్కడ అనుసరించండి: [https://brew.sh/](https://brew.sh/) దాన్ని ముందుగా ఇన్‌స్టాల్ చేయడానికి.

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

### క్లోన్ చేయడం విఫలమవుతోంది

**సమస్య:** `git clone` ప్రామాణీకరణ లోపాలతో విఫలమవుతోంది

**పరిష్కారం:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### అనుమతి నిరాకరించబడింది (publickey)

**సమస్య:** SSH కీ ప్రామాణీకరణ విఫలమవుతోంది

**పరిష్కారం:**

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

## Docsify డాక్యుమెంటేషన్ సమస్యలు

### Docsify కమాండ్ కనుగొనబడలేదు

**సమస్య:** `docsify: command not found`

**పరిష్కారం:**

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

### డాక్యుమెంటేషన్ లోడ్ కావడం లేదు

**సమస్య:** Docsify అందిస్తున్నా, కంటెంట్ లోడ్ కావడం లేదు

**పరిష్కారం:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### చిత్రాలు ప్రదర్శించబడటం లేదు

**సమస్య:** చిత్రాల స్థానంలో విరిగిన లింక్ చిహ్నం కనిపిస్తోంది

**పరిష్కారం:**

1. చిత్రాల పాత్‌లు సంబంధిత పాత్‌లేనని నిర్ధారించుకోండి
2. చిత్ర ఫైళ్లు రిపాజిటరీలో ఉన్నాయని నిర్ధారించుకోండి
3. బ్రౌజర్ కాష్‌ను తొలగించండి
4. ఫైల్ ఎక్స్‌టెన్షన్‌లు సరిపోతున్నాయో తనిఖీ చేయండి (కొన్ని సిస్టమ్‌లలో పెద్దచిన్న అక్షరాల తేడా ముఖ్యం)

## డేటా మరియు ఫైల్ సమస్యలు

### ఫైల్ కనుగొనబడలేదు అనే లోపాలు

**సమస్య:** `FileNotFoundError` డేటాను లోడ్ చేస్తున్నప్పుడు

**పరిష్కారం:**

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

### CSV చదవడంలో లోపాలు

**సమస్య:** CSV ఫైళ్లను చదవడంలో లోపాలు

**పరిష్కారం:**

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

### పెద్ద డేటాసెట్‌లతో మెమరీ లోపాలు

**సమస్య:** `MemoryError` పెద్ద ఫైళ్లను లోడ్ చేస్తున్నప్పుడు

**పరిష్కారం:**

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

## పనితీరు సమస్యలు

### నోట్‌బుక్ నెమ్మదిగా పనిచేస్తోంది

**సమస్య:** నోట్‌బుక్‌లు చాలా నెమ్మదిగా నడుస్తున్నాయి

**పరిష్కారం:**

1. **కెర్నల్‌ను మళ్లీ ప్రారంభించి, అవుట్‌పుట్‌ను తొలగించండి**
   - Kernel → Restart & Clear Output

2. **ఉపయోగంలో లేని నోట్‌బుక్‌లను మూసివేయండి**

3. **కోడ్‌ను మెరుగుపరచండి:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **పెద్ద డేటాసెట్‌లలో కొంత నమూనాను మాత్రమే ఉపయోగించండి:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### బ్రౌజర్ క్రాష్ అవుతోంది

**సమస్య:** బ్రౌజర్ క్రాష్ అవుతోంది లేదా స్పందించడం లేదు

**పరిష్కారం:**

1. ఉపయోగంలో లేని ట్యాబ్‌లను మూసివేయండి
2. బ్రౌజర్ కాష్‌ను తొలగించండి
3. బ్రౌజర్ మెమరీని పెంచండి (Chrome: `chrome://settings/system`)
4. బదులుగా JupyterLabను ఉపయోగించండి:

```bash
pip install jupyterlab
jupyter lab
```

## అదనపు సహాయం పొందడం

### సహాయం అడిగే ముందు

1. ఈ సమస్యల పరిష్కార మార్గదర్శిని చూడండి
2. వెతకండి [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. చూడండి [INSTALLATION.md](INSTALLATION.md) మరియు [USAGE.md](USAGE.md)
4. లోప సందేశాన్ని ఆన్‌లైన్‌లో వెతకడానికి ప్రయత్నించండి

### సహాయం ఎలా అడగాలి

సమస్యను నివేదించేటప్పుడు లేదా సహాయం అడిగేటప్పుడు, ఈ వివరాలను చేర్చండి:

1. **ఆపరేటింగ్ సిస్టమ్**: Windows, macOS లేదా Linux (ఏ డిస్ట్రిబ్యూషన్)
2. **Python సంస్కరణ**: ఈ కమాండ్‌ను అమలు చేయండి `python --version`
3. **లోప సందేశం**: పూర్తి లోప సందేశాన్ని కాపీ చేయండి
4. **లోపాన్ని మళ్లీ సృష్టించే దశలు**: లోపం సంభవించడానికి ముందు మీరు చేసిన పని
5. **మీరు ప్రయత్నించినవి**: మీరు ఇప్పటికే ప్రయత్నించిన పరిష్కారాలు

**ఉదాహరణ:**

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

### సముదాయ వనరులు

- **GitHub Issues**: [మళ్లీ సృష్టించగల పాఠం లేదా నమూనా బగ్‌ను నివేదించండి](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [కోర్సు లేదా సెటప్ ప్రశ్నలను ప్రత్యేక ఛానెల్‌లో అడగండి](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [ప్రశ్నోత్తరాల ఫోరమ్‌లు](https://docs.microsoft.com/answers/)

### సంబంధిత డాక్యుమెంటేషన్

- [INSTALLATION.md](INSTALLATION.md) - సెటప్ సూచనలు
- [USAGE.md](USAGE.md) - పాఠ్యాంశాన్ని ఎలా ఉపయోగించాలి
- [CONTRIBUTING.md](CONTRIBUTING.md) - సహకారం ఎలా అందించాలి
- [README.md](README.md) - ప్రాజెక్ట్ అవలోకనం

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->