# Gabay sa Pag-troubleshoot

Nagbibigay ang gabay na ito ng mga solusyon sa mga karaniwang problemang maaari mong maranasan habang ginagamit ang kurikulum ng Data Science for Beginners.

## Talaan ng mga Nilalaman

- [Mga Isyu sa Python at Jupyter](#python-and-jupyter-issues)
- [Mga Isyu sa Package at Dependency](#package-and-dependency-issues)
- [Mga Isyu sa Jupyter Notebook](#jupyter-notebook-issues)
- [Mga Isyu sa Quiz Application](#quiz-application-issues)
- [Mga Isyu sa Git at GitHub](#git-and-github-issues)
- [Mga Isyu sa Dokumentasyon ng Docsify](#docsify-documentation-issues)
- [Mga Isyu sa Data at File](#data-and-file-issues)
- [Mga Isyu sa Performance](#performance-issues)
- [Paghingi ng Karagdagang Tulong](#getting-additional-help)

## Mga Isyu sa Python at Jupyter

### Hindi Nahanap ang Python o Maling Bersyon

**Problema:** `python: command not found` o maling bersyon ng Python

**Solusyon:**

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

**Solusyon para sa Windows:**

1. I-install muli ang Python mula sa [python.org](https://www.python.org/)
2. Habang nag-i-install, lagyan ng tsek ang “Add Python to PATH”
3. I-restart ang iyong terminal/command prompt

### Mga Isyu sa Pag-activate ng Virtual Environment

**Problema:** Hindi ma-activate ang virtual environment

**Solusyon:**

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

**Tiyaking naka-activate ito:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Mga Isyu sa Jupyter Kernel

**Problema:** “Hindi nahanap ang kernel” o “Patuloy na humihinto ang kernel”

**Solusyon:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Problema:** Maling bersyon ng Python sa Jupyter

**Solusyon:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Mga Isyu sa Package at Dependency

### Mga Error sa Import

**Problema:** `ModuleNotFoundError: No module named 'pandas'` (o iba pang package)

**Solusyon:**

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

### Mga Pagkabigo sa Pag-install ng Pip

**Problema:** `pip install` nabibigo dahil sa mga error sa pahintulot

**Solusyon:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Problema:** `pip install` nabibigo dahil sa mga error sa SSL certificate

**Solusyon:**

Tingnan ang orasan ng system, mga setting ng proxy, at chain ng certificate. Kung pinamamahalaan ang network, hingin sa iyong administrator ang aprubadong configuration ng package at CA certificate. Panatilihing naka-enable ang pag-verify ng certificate; huwag gamitin ang `--trusted-host` upang lampasan ang nabigong pagsusuri sa pinagkakatiwalaang koneksyon. Huwag kopyahin ang mga pribadong address ng feed o kredensyal sa mga file ng kurso.

### Mga Hindi Pagkakatugma ng Bersyon ng Package

**Problema:** Mga bersyon ng package na hindi magkatugma

**Solusyon:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Mga Isyu sa Jupyter Notebook

### Hindi Magsimula ang Jupyter

**Problema:** `jupyter lab` hindi nahanap ang command

**Solusyon:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Hindi Mag-load o Mag-save ang Notebook

**Problema:** “Hindi ma-load ang notebook” o mga error sa pag-save

**Solusyon:**

1. Suriin ang mga pahintulot ng file

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Tingnan kung sira ang file

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Isara at buksan muli ang JupyterLab pagkatapos mag-save ng kopya ng iyong gawain. Kung hindi wastong JSON ang mismong file, hindi ito maaayos sa pag-clear ng cache ng browser; ihambing ito sa orihinal na bersyon sa repository nang hindi pinapatungan ang iyong hindi pa nase-save na gawain.

### Hindi Tumakbo ang Cell

**Problema:** Na-stuck ang cell sa “In [*]” o napakatagal tumakbo

**Solusyon:**

1. **I-interrupt ang kernel**: I-click ang button na “Interrupt” o pindutin ang `I, I`
2. **I-restart ang kernel**: Menu ng Kernel → Restart
3. **Suriin kung may walang-hanggang loop** sa iyong code
4. **I-clear ang output**: Cell → All Output → Clear

### Hindi Lumalabas ang mga Plot

**Problema:** `matplotlib` hindi lumalabas ang mga plot sa notebook

**Solusyon:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Opsyonal na mga interactive na plot:** i-install ang katugmang `ipympl` backend sa iyong environment bago gamitin ang sumusunod na magic na para lamang sa notebook. Gumagamit ang karaniwang pagsusuri ng kurso ng mga static na plot at hindi ito kailangan.

```python
%matplotlib widget
```

## Mga Isyu sa Quiz Application

### Nabibigo ang npm ci

**Problema:** Mga error habang isinasagawa ang `npm ci`

**Solusyon:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Panatilihin ang lockfile na kasama sa repository. Huwag itong burahin o gamitin ang `--legacy-peer-deps` upang pagtakpan ang salungatan sa dependency. Kung may kaugnayan ang error sa pagpapatotoo o network, gamitin ang aprubadong setup ng package ng iyong organisasyon. Isama sa kahilingan ng suporta ang eksaktong error at mga bersyon ng runtime, ngunit alisin ang mga token at detalye ng pribadong host.

### Hindi Magsimula ang Quiz App

**Problema:** `npm run serve` nabibigo

**Solusyon:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Ginagamit na ang Port

**Problema:** Ginagamit na ang default na port ng quiz app na 5173.

**Solusyon:** Gamitin ang address na ipinakita ng Vite, na maaaring pumili ng ibang port, o tahasang pumili ng hindi ginagamit na port. Huwag ihinto ang ibang application para lamang makapagbakante ng port.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Hindi Naglo-load ang Quiz o Blangkong Pahina

**Problema:** Naglo-load ang quiz app ngunit blangko ang ipinapakita

**Solusyon:**

1. Tingnan kung may mga error sa console ng browser (F12)
2. I-clear ang cache at cookies ng browser
3. Sumubok ng ibang browser
4. Tiyaking naka-enable ang JavaScript
5. Tingnan kung nakakasagabal ang mga ad blocker

```bash
# Rebuild the app
npm run build
npm run serve
```

## Mga Isyu sa Git at GitHub

### Hindi Kinikilala ang Git

**Problema:** `git: command not found`

**Solusyon:**

**Windows:**

- I-install ang Git mula sa [git-scm.com](https://git-scm.com/)
- I-restart ang terminal pagkatapos mag-install

**macOS:**

> **Paalala:** Kung hindi naka-install ang Homebrew, sundin ang mga tagubilin sa [https://brew.sh/](https://brew.sh/) upang i-install muna ito.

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

### Nabibigo ang Clone

**Problema:** `git clone` nabibigo dahil sa mga error sa pagpapatotoo

**Solusyon:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Tinanggihan ang Pahintulot (publickey)

**Problema:** Nabibigo ang pagpapatotoo gamit ang SSH key

**Solusyon:**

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

## Mga Isyu sa Dokumentasyon ng Docsify

### Hindi Nahanap ang Docsify Command

**Problema:** `docsify: command not found`

**Solusyon:**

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

### Hindi Naglo-load ang Dokumentasyon

**Problema:** Naghahatid ng dokumentasyon ang Docsify pero hindi naglo-load ang nilalaman

**Solusyon:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Hindi Lumalabas ang mga Larawan

**Problema:** Sirang link na icon ang ipinapakita sa mga larawan

**Solusyon:**

1. Tiyaking relative ang mga path ng larawan
2. Tiyaking nasa repository ang mga file ng larawan
3. I-clear ang cache ng browser
4. Tiyaking magkatugma ang mga extension ng file (case-sensitive sa ilang system)

## Mga Isyu sa Data at File

### Mga Error na Hindi Nahanap ang File

**Problema:** `FileNotFoundError` kapag naglo-load ng data

**Solusyon:**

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

### Mga Error sa Pagbasa ng CSV

**Problema:** Mga error sa pagbasa ng mga CSV file

**Solusyon:**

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

### Mga Error sa Memory sa Malalaking Dataset

**Problema:** `MemoryError` kapag naglo-load ng malalaking file

**Solusyon:**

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

## Mga Isyu sa Performance

### Mabagal na Performance ng Notebook

**Problema:** Napakabagal tumakbo ng mga notebook

**Solusyon:**

1. **I-restart ang kernel at i-clear ang output**
   - Kernel → Restart & Clear Output

2. **Isara ang mga notebook na hindi ginagamit**

3. **I-optimize ang code:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Gumamit ng sample mula sa malalaking dataset:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Nagka-crash ang Browser

**Problema:** Nagka-crash o hindi tumutugon ang browser

**Solusyon:**

1. Isara ang mga tab na hindi ginagamit
2. I-clear ang cache ng browser
3. Dagdagan ang memory ng browser (Chrome: `chrome://settings/system`)
4. Sa halip, gamitin ang JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Paghingi ng Karagdagang Tulong

### Bago Humingi ng Tulong

1. Tingnan ang gabay sa pag-troubleshoot na ito
2. Maghanap sa [Mga Isyu sa GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Suriin ang [INSTALLATION.md](INSTALLATION.md) at [USAGE.md](USAGE.md)
4. Subukang hanapin online ang mensahe ng error

### Paano Humingi ng Tulong

Kapag gumagawa ng isyu o humihingi ng tulong, isama ang:

1. **Operating System**: Windows, macOS, o Linux (kung aling distribution)
2. **Bersyon ng Python**: Patakbuhin ang `python --version`
3. **Mensahe ng Error**: Kopyahin ang buong mensahe ng error
4. **Mga Hakbang para Muling Magkaroon ng Error**: Ang ginawa mo bago nangyari ang error
5. **Mga Nasubukan Mo Na**: Mga solusyong sinubukan mo na

**Halimbawa:**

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

### Mga Mapagkukunan ng Komunidad

- **Mga Isyu sa GitHub**: [Mag-ulat ng bug sa lesson o sample na maaaring muling maulit](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Magtanong tungkol sa kurso o setup sa nakatalagang channel](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Mga Forum ng Q&A](https://docs.microsoft.com/answers/)

### Kaugnay na Dokumentasyon

- [INSTALLATION.md](INSTALLATION.md) - Mga tagubilin sa pag-setup
- [USAGE.md](USAGE.md) - Paano gamitin ang kurikulum
- [CONTRIBUTING.md](CONTRIBUTING.md) - Paano mag-ambag
- [README.md](README.md) - Pangkalahatang-ideya ng proyekto

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->