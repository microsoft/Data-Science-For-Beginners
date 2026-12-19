# Feilsøkingsveiledning

Denne veiledningen gir løsninger på vanlige problemer du kan støte på når du arbeider med læreplanen Data Science for Beginners.

## Innholdsfortegnelse

- [Problemer med Python og Jupyter](#python-and-jupyter-issues)
- [Problemer med pakker og avhengigheter](#package-and-dependency-issues)
- [Problemer med Jupyter Notebook](#jupyter-notebook-issues)
- [Problemer med quizappen](#quiz-application-issues)
- [Problemer med Git og GitHub](#git-and-github-issues)
- [Problemer med Docsify-dokumentasjonen](#docsify-documentation-issues)
- [Problemer med data og filer](#data-and-file-issues)
- [Ytelsesproblemer](#performance-issues)
- [Få mer hjelp](#getting-additional-help)

## Problemer med Python og Jupyter

### Python ble ikke funnet eller har feil versjon

**Problem:** `python: command not found` eller feil Python-versjon

**Løsning:**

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

**Løsning for Windows:**

1. Installer Python på nytt fra [python.org](https://www.python.org/)
2. Merk av for «Add Python to PATH» under installasjonen
3. Start terminalen på nytt/ledeteksten

### Problemer med aktivering av virtuelt miljø

**Problem:** Det virtuelle miljøet lar seg ikke aktivere

**Løsning:**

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

**Bekreft aktiveringen:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Problemer med Jupyter-kjernen

**Problem:** «Kjernen ble ikke funnet» eller «Kjernen avsluttes stadig»

**Løsning:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Problem:** Feil Python-versjon i Jupyter

**Løsning:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Problemer med pakker og avhengigheter

### Importfeil

**Problem:** `ModuleNotFoundError: No module named 'pandas'` (eller andre pakker)

**Løsning:**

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

### Feil ved pip-installasjon

**Problem:** `pip install` mislykkes på grunn av tillatelsesfeil

**Løsning:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Problem:** `pip install` mislykkes på grunn av feil med SSL-sertifikatet

**Løsning:**

Kontroller systemklokken, proxyinnstillingene og sertifikatkjeden. På et administrert nettverk kan du be administratoren om godkjent pakkekonfigurasjon og CA-sertifikat. La sertifikatverifisering være aktivert; ikke bruk `--trusted-host` for å omgå en mislykket tillitskontroll. Ikke kopier private feed-adresser eller legitimasjon inn i kursfiler.

### Konflikter mellom pakkeversjoner

**Problem:** Inkompatible pakkeversjoner

**Løsning:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Problemer med Jupyter Notebook

### Jupyter starter ikke

**Problem:** `jupyter lab` kommandoen ble ikke funnet

**Løsning:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notatboken lastes ikke inn eller lagres ikke

**Problem:** «Notatboken kunne ikke lastes inn» eller feil ved lagring

**Løsning:**

1. Kontroller filtillatelsene

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Se etter filskader

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Lukk og åpne JupyterLab på nytt etter at du har lagret en kopi av arbeidet. Hvis selve filen inneholder ugyldig JSON, vil det ikke hjelpe å tømme nettleserens hurtigbuffer; sammenlign den med den opprinnelige versjonen i repositoriet uten å overskrive arbeid du ikke har lagret.

### Cellekjøring starter ikke

**Problem:** Cellen sitter fast på «In [*]» eller bruker svært lang tid

**Løsning:**

1. **Avbryt kjernen**: Klikk på «Interrupt»-knappen eller trykk `I, I`
2. **Start kjernen på nytt**: Kjernemeny → Start på nytt
3. **Se etter uendelige løkker** i koden din
4. **Tøm utdata**: Celle → Alle utdata → Tøm

### Plott vises ikke

**Problem:** `matplotlib` plott vises ikke i notatboken

**Løsning:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Valgfrie interaktive plott:** installer den kompatible `ipympl` bakenden i miljøet ditt før du bruker den følgende magiske kommandoen, som bare gjelder for notatbøker. Standardkontrollene i kurset bruker statiske plott og krever ikke dette.

```python
%matplotlib widget
```

## Problemer med quizappen

### npm ci mislykkes

**Problem:** Feil under `npm ci`

**Løsning:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Behold den innlagte lockfilen. Ikke slett den eller bruk `--legacy-peer-deps` for å skjule en avhengighetskonflikt. Hvis feilen skyldes autentisering eller nettverk, bruker du organisasjonens godkjente pakkeoppsett. Ta med den nøyaktige feilen og kjøretidsversjonene i en henvendelse til brukerstøtte, men fjern token og detaljer om private verter.

### Quizappen starter ikke

**Problem:** `npm run serve` mislykkes

**Løsning:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Porten er allerede i bruk

**Problem:** Quizappens standardport, 5173, er allerede i bruk.

**Løsning:** Bruk adressen som Vite skriver ut; den kan velge en annen port. Du kan også velge en ledig port eksplisitt. Ikke avslutt et uvedkommende program bare for å frigjøre en port.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Quizen lastes ikke inn eller siden er tom

**Problem:** Quizappen lastes inn, men viser en tom side

**Løsning:**

1. Se etter feil i nettleserkonsollen (F12)
2. Tøm nettleserens hurtigbuffer og informasjonskapsler
3. Prøv en annen nettleser
4. Kontroller at JavaScript er aktivert
5. Se etter om annonseblokkering forårsaker problemer

```bash
# Rebuild the app
npm run build
npm run serve
```

## Problemer med Git og GitHub

### Git gjenkjennes ikke

**Problem:** `git: command not found`

**Løsning:**

**Windows:**

- Installer Git fra [git-scm.com](https://git-scm.com/)
- Start terminalen på nytt etter installasjonen

**macOS:**

> **Merk:** Hvis du ikke har installert Homebrew, følger du instruksjonene på [https://brew.sh/](https://brew.sh/) for å installere det først.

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

### Kloning mislykkes

**Problem:** `git clone` mislykkes på grunn av autentiseringsfeil

**Løsning:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Tilgang nektet (publickey)

**Problem:** Autentisering med SSH-nøkkel mislykkes

**Løsning:**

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

## Problemer med Docsify-dokumentasjonen

### Docsify-kommandoen ble ikke funnet

**Problem:** `docsify: command not found`

**Løsning:**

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

### Dokumentasjonen lastes ikke inn

**Problem:** Docsify kjører, men innholdet lastes ikke inn

**Løsning:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Bilder vises ikke

**Problem:** Bilder vises med et ikon for brutt lenke

**Løsning:**

1. Kontroller at bildestiene er relative
2. Kontroller at bildefilene finnes i repositoriet
3. Tøm nettleserens hurtigbuffer
4. Kontroller at filendelsene stemmer overens (skiller mellom store og små bokstaver på enkelte systemer)

## Problemer med data og filer

### Feilmeldinger om at filer ikke finnes

**Problem:** `FileNotFoundError` ved innlasting av data

**Løsning:**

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

### Feil ved lesing av CSV-filer

**Problem:** Feil ved lesing av CSV-filer

**Løsning:**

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

### Minnefeil med store datasett

**Problem:** `MemoryError` ved innlasting av store filer

**Løsning:**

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

## Ytelsesproblemer

### Treg ytelse i notatbøker

**Problem:** Notatbøker kjører svært sakte

**Løsning:**

1. **Start kjernen på nytt og tøm utdata**
   - Kjerne → Start på nytt og tøm utdata

2. **Lukk notatbøker du ikke bruker**

3. **Optimaliser koden:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Bruk et utvalg fra store datasett:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Nettleseren krasjer

**Problem:** Nettleseren krasjer eller slutter å svare

**Løsning:**

1. Lukk faner du ikke bruker
2. Tøm nettleserens hurtigbuffer
3. Øk nettleserens minne (Chrome: `chrome://settings/system`)
4. Bruk JupyterLab i stedet:

```bash
pip install jupyterlab
jupyter lab
```

## Få mer hjelp

### Før du ber om hjelp

1. Sjekk denne feilsøkingsveiledningen
2. Søk i [GitHub-problemer](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Se gjennom [INSTALLATION.md](INSTALLATION.md) og [USAGE.md](USAGE.md)
4. Prøv å søke etter feilmeldingen på nettet

### Slik ber du om hjelp

Ta med følgende når du oppretter en sak eller ber om hjelp:

1. **Operativsystem**: Windows, macOS eller Linux (hvilken distribusjon)
2. **Python-versjon**: Kjør `python --version`
3. **Feilmelding**: Kopier hele feilmeldingen
4. **Fremgangsmåte for å gjenskape feilen**: Hva du gjorde før feilen oppstod
5. **Dette har du prøvd**: Løsninger du allerede har forsøkt

**Eksempel:**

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

### Ressurser for fellesskapet

- **GitHub-problemer**: [Rapporter en gjenskapbar feil i en leksjon eller et eksempel](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Still spørsmål om kurset eller oppsettet i den dedikerte kanalen](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Spørsmål og svar-fora](https://docs.microsoft.com/answers/)

### Relatert dokumentasjon

- [INSTALLATION.md](INSTALLATION.md) - Oppsettsinstruksjoner
- [USAGE.md](USAGE.md) - Slik bruker du læreplanen
- [CONTRIBUTING.md](CONTRIBUTING.md) - Slik bidrar du
- [README.md](README.md) - Prosjektoversikt

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->