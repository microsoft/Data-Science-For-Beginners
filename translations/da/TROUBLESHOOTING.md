# Fejlfindingsvejledning

Denne vejledning indeholder løsninger på almindelige problemer, du kan støde på, når du arbejder med pensum i Data Science for Beginners.

## Indholdsfortegnelse

- [Problemer med Python og Jupyter](#python-and-jupyter-issues)
- [Problemer med pakker og afhængigheder](#package-and-dependency-issues)
- [Problemer med Jupyter Notebook](#jupyter-notebook-issues)
- [Problemer med quizprogrammet](#quiz-application-issues)
- [Problemer med Git og GitHub](#git-and-github-issues)
- [Problemer med Docsify-dokumentationen](#docsify-documentation-issues)
- [Problemer med data og filer](#data-and-file-issues)
- [Problemer med ydeevnen](#performance-issues)
- [Få yderligere hjælp](#getting-additional-help)

## Problemer med Python og Jupyter

### Python blev ikke fundet eller har forkert version

**Problem:** `python: command not found` eller forkert Python-version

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

**Løsning til Windows:**

1. Geninstaller Python fra [python.org](https://www.python.org/)
2. Markér "Add Python to PATH" under installationen
3. Genstart din terminal/kommandoprompt

### Problemer med aktivering af virtuelt miljø

**Problem:** Det virtuelle miljø kan ikke aktiveres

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

**Bekræft aktivering:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Problemer med Jupyter-kernen

**Problem:** "Kernel not found" eller "Kernel keeps dying"

**Løsning:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Problem:** Forkert Python-version i Jupyter

**Løsning:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Problemer med pakker og afhængigheder

### Importfejl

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

### Fejl ved installation med pip

**Problem:** `pip install` giver tilladelsesfejl

**Løsning:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Problem:** `pip install` giver fejl med SSL-certifikater

**Løsning:**

Kontrollér systemuret, proxyindstillingerne og certifikatkæden. På et administreret netværk kan du spørge administratoren om den godkendte pakkekonfiguration og CA-certifikatet. Lad certifikatkontrollen være aktiveret; brug ikke `--trusted-host` for at omgå en mislykket tillidskontrol. Kopiér ikke adresser til private pakkekilder eller legitimationsoplysninger ind i kursusfiler.

### Versionskonflikter mellem pakker

**Problem:** Inkompatible pakkeversioner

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

**Problem:** `jupyter lab` kommandoen blev ikke fundet

**Løsning:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook indlæses eller gemmes ikke

**Problem:** "Notebook kunne ikke indlæses" eller fejl ved lagring

**Løsning:**

1. Kontrollér filtilladelserne

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Kontrollér, om filen er beskadiget

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Luk og genåbn JupyterLab, når du har gemt en kopi af dit arbejde. Hvis selve filen ikke er gyldig JSON, hjælper det ikke at rydde browserens cache; sammenlign den med den oprindelige version i repositoriet uden at overskrive dit ikke-gemte arbejde.

### Celle kan ikke køres

**Problem:** Celle sidder fast på "In [*]" eller tager en evighed

**Løsning:**

1. **Afbryd kernen**: Klik på knappen "Interrupt", eller tryk på `I, I`
2. **Genstart kernen**: Menuen Kernel → Restart
3. **Kontrollér, om der er uendelige løkker** i din kode
4. **Ryd output**: Cell → All Output → Clear

### Diagrammer vises ikke

**Problem:** `matplotlib` diagrammer vises ikke i notebooken

**Løsning:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Interaktive diagrammer (valgfrit):** installér den kompatible `ipympl` backend i dit miljø, før du bruger den følgende magi, som kun gælder for notebooks. Standardkontrollerne på kurset bruger statiske diagrammer og kræver ikke denne funktion.

```python
%matplotlib widget
```

## Problemer med quizprogrammet

### npm ci mislykkes

**Problem:** Fejl under `npm ci`

**Løsning:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Behold den versionslåsefil, der er gemt i repositoriet. Slet den ikke, og brug ikke `--legacy-peer-deps` for at skjule en afhængighedskonflikt. Hvis fejlen skyldes godkendelse eller netværket, skal du bruge organisationens godkendte pakkeopsætning. Medtag den nøjagtige fejl og runtime-versionerne i en supportanmodning, men fjern tokens og oplysninger om private værter.

### Quizprogrammet starter ikke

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

### Porten er allerede i brug

**Problem:** Quizprogrammets standardport, 5173, er allerede i brug.

**Løsning:** Brug den adresse, som Vite viser; den kan vælge en anden port. Du kan også vælge en ubrugt port manuelt. Afslut ikke et uvedkommende program blot for at frigøre en port.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Quizzen indlæses ikke, eller siden er blank

**Problem:** Quizprogrammet indlæses, men siden er blank

**Løsning:**

1. Kontrollér browserkonsollen for fejl (F12)
2. Ryd browserens cache og cookies
3. Prøv en anden browser
4. Kontrollér, at JavaScript er aktiveret
5. Kontrollér, om annonceblokering forstyrrer

```bash
# Rebuild the app
npm run build
npm run serve
```

## Problemer med Git og GitHub

### Git genkendes ikke

**Problem:** `git: command not found`

**Løsning:**

**Windows:**

- Installér Git fra [git-scm.com](https://git-scm.com/)
- Genstart terminalen efter installationen

**macOS:**

> **Bemærk:** Hvis du ikke har Homebrew installeret, skal du følge vejledningen på [https://brew.sh/](https://brew.sh/) for at installere det først.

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

**Problem:** `git clone` giver fejl med godkendelse

**Løsning:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Adgang nægtet (publickey)

**Problem:** Godkendelse med SSH-nøgle mislykkes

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

## Problemer med Docsify-dokumentationen

### Docsify-kommandoen blev ikke fundet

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

### Dokumentationen indlæses ikke

**Problem:** Docsify kører, men indholdet indlæses ikke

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

### Billeder vises ikke

**Problem:** Billeder vises med et ikon for et ødelagt link

**Løsning:**

1. Kontrollér, at billedstierne er relative
2. Kontrollér, at billedfilerne findes i repositoriet
3. Ryd browserens cache
4. Kontrollér, at filtypenavnene stemmer overens (der skelnes mellem store og små bogstaver på nogle systemer)

## Problemer med data og filer

### Fejl om, at filen ikke blev fundet

**Problem:** `FileNotFoundError` ved indlæsning af data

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

### Fejl ved læsning af CSV

**Problem:** Fejl ved læsning af CSV-filer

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

### Hukommelsesfejl med store datasæt

**Problem:** `MemoryError` ved indlæsning af store filer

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

## Problemer med ydeevnen

### Notebook-ydeevnen er langsom

**Problem:** Notebooks kører meget langsomt

**Løsning:**

1. **Genstart kernen, og ryd output**
   - Kernel → Restart & Clear Output

2. **Luk notebooks, du ikke bruger**

3. **Optimér koden:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Brug stikprøver fra store datasæt:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Browseren går ned

**Problem:** Browseren går ned eller holder op med at reagere

**Løsning:**

1. Luk faner, du ikke bruger
2. Ryd browserens cache
3. Forøg browserens hukommelse (Chrome: `chrome://settings/system`)
4. Brug i stedet JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Få yderligere hjælp

### Før du beder om hjælp

1. Læs denne fejlfindingsvejledning
2. Søg i [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Gennemgå [INSTALLATION.md](INSTALLATION.md) og [USAGE.md](USAGE.md)
4. Prøv at søge efter fejlmeddelelsen online

### Sådan beder du om hjælp

Når du opretter en issue eller beder om hjælp, skal du medtage:

1. **Operativsystem**: Windows, macOS eller Linux (hvilken distribution)
2. **Python-version**: Kør `python --version`
3. **Fejlmeddelelse**: Kopiér hele fejlmeddelelsen
4. **Trin til at genskabe fejlen**: Hvad du gjorde, før fejlen opstod
5. **Det, du har prøvet**: Løsninger, du allerede har forsøgt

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

### Fællesskabsressourcer

- **GitHub Issues**: [Indberet en fejl i en lektion eller et eksempel, der kan genskabes](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Stil spørgsmål om kurset eller opsætningen i den dedikerede kanal](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Q&A-fora](https://docs.microsoft.com/answers/)

### Relateret dokumentation

- [INSTALLATION.md](INSTALLATION.md) - Installationsvejledning
- [USAGE.md](USAGE.md) - Sådan bruger du pensummet
- [CONTRIBUTING.md](CONTRIBUTING.md) - Sådan bidrager du
- [README.md](README.md) - Projektoversigt

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->