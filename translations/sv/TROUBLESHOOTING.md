# Felsökningsguide

Den här guiden innehåller lösningar på vanliga problem som du kan stöta på när du arbetar med läroplanen Data Science for Beginners.

## Innehållsförteckning

- [Problem med Python och Jupyter](#python-and-jupyter-issues)
- [Problem med paket och beroenden](#package-and-dependency-issues)
- [Problem med Jupyter Notebook](#jupyter-notebook-issues)
- [Problem med quizappen](#quiz-application-issues)
- [Problem med Git och GitHub](#git-and-github-issues)
- [Problem med Docsify-dokumentationen](#docsify-documentation-issues)
- [Problem med data och filer](#data-and-file-issues)
- [Prestandaproblem](#performance-issues)
- [Få ytterligare hjälp](#getting-additional-help)

## Problem med Python och Jupyter

### Python hittas inte eller fel version

**Problem:** `python: command not found` eller fel Python-version

**Lösning:**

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

**Lösning för Windows:**

1. Installera om Python från [python.org](https://www.python.org/)
2. Markera "Add Python to PATH" under installationen
3. Starta om terminalen/kommandotolken

### Problem med aktivering av virtuell miljö

**Problem:** Den virtuella miljön aktiveras inte

**Lösning:**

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

**Kontrollera att aktiveringen lyckades:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Problem med Jupyter-kärnan

**Problem:** "Kärnan hittades inte" eller "Kärnan avslutas hela tiden"

**Lösning:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Problem:** Fel Python-version i Jupyter

**Lösning:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Problem med paket och beroenden

### Importfel

**Problem:** `ModuleNotFoundError: No module named 'pandas'` (eller andra paket)

**Lösning:**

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

### Installationen med pip misslyckas

**Problem:** `pip install` misslyckas på grund av behörighetsfel

**Lösning:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Problem:** `pip install` misslyckas på grund av SSL-certifikatfel

**Lösning:**

Kontrollera systemklockan, proxyinställningarna och certifikatkedjan. På ett hanterat nätverk kan du be administratören om den godkända paketkonfigurationen och CA-certifikatet. Låt certifikatverifieringen vara aktiverad; använd inte `--trusted-host` för att kringgå en misslyckad tillitskontroll. Kopiera inte privata feedadresser eller autentiseringsuppgifter till kursfiler.

### Konflikter mellan paketversioner

**Problem:** Inkompatibla paketversioner

**Lösning:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Problem med Jupyter Notebook

### Jupyter startar inte

**Problem:** `jupyter lab` kommandot hittades inte

**Lösning:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Anteckningsboken läses inte in eller sparas inte

**Problem:** "Det gick inte att läsa in anteckningsboken" eller fel vid sparande

**Lösning:**

1. Kontrollera filbehörigheterna

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Kontrollera om filen är skadad

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Stäng och öppna JupyterLab igen efter att du har sparat en kopia av ditt arbete. Om själva filen innehåller ogiltig JSON löser det inte problemet att rensa webbläsarens cache. Jämför filen med originalversionen i repot utan att skriva över ditt osparade arbete.

### Cellen körs inte

**Problem:** Cellen har fastnat på "In [*]" eller tar oändligt lång tid

**Lösning:**

1. **Avbryt kärnan**: Klicka på knappen "Interrupt" eller tryck på `I, I`
2. **Starta om kärnan**: Menyn Kernel → Restart
3. **Kontrollera om det finns oändliga loopar** i din kod
4. **Rensa utdata**: Cell → All Output → Clear

### Diagram visas inte

**Problem:** `matplotlib` diagram visas inte i anteckningsboken

**Lösning:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Interaktiva diagram (valfritt):** installera det kompatibla `ipympl` gränssnittet i din miljö innan du använder den notebook-specifika magiska kommandoraden nedan. Kursens standardkontroller använder statiska diagram och kräver inte detta.

```python
%matplotlib widget
```

## Problem med quizappen

### npm ci misslyckas

**Problem:** Fel under `npm ci`

**Lösning:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Behåll den versionshanterade låsfilen. Ta inte bort den och använd inte `--legacy-peer-deps` för att dölja en beroendekonflikt. Om felet gäller autentisering eller nätverk använder du organisationens godkända paketkonfiguration. Ta med det exakta felet och runtime-versionerna i en supportförfrågan, men ta bort token och privata värduppgifter.

### Quizappen startar inte

**Problem:** `npm run serve` misslyckas

**Lösning:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Porten används redan

**Problem:** Quizappens standardport, 5173, används redan.

**Lösning:** Använd adressen som Vite skriver ut, eftersom den kan välja en annan port, eller välj en ledig port uttryckligen. Avsluta inte ett orelaterat program bara för att frigöra en port.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Quizet läses inte in eller sidan är tom

**Problem:** Quizappen läses in men visar en tom sida

**Lösning:**

1. Kontrollera webbläsarkonsolen efter fel (F12)
2. Rensa webbläsarens cache och cookies
3. Prova en annan webbläsare
4. Kontrollera att JavaScript är aktiverat
5. Kontrollera om annonsblockerare stör

```bash
# Rebuild the app
npm run build
npm run serve
```

## Problem med Git och GitHub

### Git känns inte igen

**Problem:** `git: command not found`

**Lösning:**

**Windows:**

- Installera Git från [git-scm.com](https://git-scm.com/)
- Starta om terminalen efter installationen

**macOS:**

> **Obs!:** Om du inte har Homebrew installerat följer du instruktionerna på [https://brew.sh/](https://brew.sh/) för att installera det först.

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

### Kloningen misslyckas

**Problem:** `git clone` misslyckas med autentiseringsfel

**Lösning:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Åtkomst nekas (publickey)

**Problem:** Autentisering med SSH-nyckel misslyckas

**Lösning:**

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

## Problem med Docsify-dokumentationen

### Kommandot Docsify hittas inte

**Problem:** `docsify: command not found`

**Lösning:**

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

### Dokumentationen läses inte in

**Problem:** Docsify körs, men innehållet läses inte in

**Lösning:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Bilder visas inte

**Problem:** Bilder visas med en ikon för bruten länk

**Lösning:**

1. Kontrollera att bildsökvägarna är relativa
2. Kontrollera att bildfilerna finns i repot
3. Rensa webbläsarens cache
4. Kontrollera att filändelserna stämmer (skiftlägeskänsligt på vissa system)

## Problem med data och filer

### Fel om att filen inte hittas

**Problem:** `FileNotFoundError` när data läses in

**Lösning:**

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

### Fel vid läsning av CSV-filer

**Problem:** Fel vid läsning av CSV-filer

**Lösning:**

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

### Minnesfel med stora datamängder

**Problem:** `MemoryError` när stora filer läses in

**Lösning:**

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

## Prestandaproblem

### Långsam notebook-prestanda

**Problem:** Anteckningsböckerna körs mycket långsamt

**Lösning:**

1. **Starta om kärnan och rensa utdata**
   - Kernel → Restart & Clear Output

2. **Stäng oanvända anteckningsböcker**

3. **Optimera koden:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Använd exempel på stora datamängder:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Webbläsaren kraschar

**Problem:** Webbläsaren kraschar eller slutar svara

**Lösning:**

1. Stäng oanvända flikar
2. Rensa webbläsarens cache
3. Öka webbläsarens minne (Chrome: `chrome://settings/system`)
4. Använd i stället JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Få ytterligare hjälp

### Innan du ber om hjälp

1. Läs den här felsökningsguiden
2. Sök i [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Läs igenom [INSTALLATION.md](INSTALLATION.md) och [USAGE.md](USAGE.md)
4. Prova att söka efter felmeddelandet på nätet

### Så ber du om hjälp

Ta med följande när du skapar ett ärende eller ber om hjälp:

1. **Operativsystem**: Windows, macOS eller Linux (vilken distribution)
2. **Python-version**: Kör `python --version`
3. **Felmeddelande**: Kopiera hela felmeddelandet
4. **Steg för att återskapa felet**: Vad du gjorde innan felet uppstod
5. **Vad du har provat**: Lösningar du redan har provat

**Exempel:**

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

### Resurser för gemenskapen

- **GitHub Issues**: [Rapportera ett reproducerbart fel i en lektion eller ett exempel](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Ställ frågor om kursen eller konfigurationen i den särskilda kanalen](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Q&A-forum](https://docs.microsoft.com/answers/)

### Relaterad dokumentation

- [INSTALLATION.md](INSTALLATION.md) - Konfigurationsinstruktioner
- [USAGE.md](USAGE.md) - Så använder du läroplanen
- [CONTRIBUTING.md](CONTRIBUTING.md) - Så bidrar du
- [README.md](README.md) - Projektöversikt

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->