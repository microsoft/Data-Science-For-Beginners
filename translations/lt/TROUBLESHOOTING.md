# Trikčių šalinimo vadovas

Šiame vadove pateikiami dažnai pasitaikančių problemų, su kuriomis galite susidurti naudodamiesi mokymo programa „Data Science for Beginners“, sprendimai.

## Turinys

- [Python ir Jupyter problemos](#python-and-jupyter-issues)
- [Paketų ir priklausomybių problemos](#package-and-dependency-issues)
- [Jupyter Notebook problemos](#jupyter-notebook-issues)
- [Testų programos problemos](#quiz-application-issues)
- [Git ir GitHub problemos](#git-and-github-issues)
- [Docsify dokumentacijos problemos](#docsify-documentation-issues)
- [Duomenų ir failų problemos](#data-and-file-issues)
- [Našumo problemos](#performance-issues)
- [Kur kreiptis papildomos pagalbos](#getting-additional-help)

## Python ir Jupyter problemos

### Python nerastas arba naudojama netinkama versija

**Problema:** `python: command not found` arba naudojama netinkama Python versija

**Sprendimas:**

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

**Sprendimas sistemoje Windows:**

1. Iš naujo įdiekite Python iš [python.org](https://www.python.org/)
2. Diegdami pažymėkite parinktį „Add Python to PATH“
3. Paleiskite terminalą iš naujo/komandų eilutę

### Virtualiosios aplinkos aktyvinimo problemos

**Problema:** Nepavyksta aktyvinti virtualiosios aplinkos

**Sprendimas:**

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

**Patikrinkite, ar aplinka aktyvinta:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter branduolio problemos

**Problema:** „Kernel not found“ arba „Kernel keeps dying“

**Sprendimas:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Problema:** Jupyter naudojama netinkama Python versija

**Sprendimas:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Paketų ir priklausomybių problemos

### Importavimo klaidos

**Problema:** `ModuleNotFoundError: No module named 'pandas'` (arba kitų paketų)

**Sprendimas:**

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

### Pip diegimo klaidos

**Problema:** `pip install` nepavyksta dėl leidimų klaidų

**Sprendimas:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Problema:** `pip install` nepavyksta dėl SSL sertifikato klaidų

**Sprendimas:**

Patikrinkite sistemos laikrodį, tarpinio serverio nustatymus ir sertifikatų grandinę. Jei naudojatės valdomu tinklu, paprašykite administratoriaus patvirtintos paketų konfigūracijos ir CA sertifikato. Sertifikatų tikrinimo neišjunkite; nenaudokite `--trusted-host` kad apeitumėte nepavykusį patikimumo patikrinimą. Nekopijuokite privačių paketų saugyklų adresų ar prisijungimo duomenų į mokymo programos failus.

### Paketų versijų konfliktai

**Problema:** Nesuderinamos paketų versijos

**Sprendimas:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook problemos

### Jupyter nepasileidžia

**Problema:** `jupyter lab` komanda nerasta

**Sprendimas:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Užrašinė neįkeliama arba neišsaugoma

**Problema:** „Notebook failed to load“ arba išsaugojimo klaidos

**Sprendimas:**

1. Patikrinkite failo leidimus

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Patikrinkite, ar failas nepažeistas

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Išsaugoję darbo kopiją uždarykite ir vėl atidarykite JupyterLab. Jei pats failas yra netinkamas JSON, naršyklės talpyklos išvalymas jo nepataisys; palyginkite jį su pradine saugyklos versija, neperrašydami neišsaugoto darbo.

### Langelyje kodas nevykdomas

**Problema:** Langelyje vykdymas užstrigo ties „In [*]“ arba trunka amžinybę

**Sprendimas:**

1. **Nutraukite branduolio darbą**: Spustelėkite mygtuką „Interrupt“ arba paspauskite `I, I`
2. **Paleiskite branduolį iš naujo**: Meniu „Kernel“ → „Restart“
3. **Patikrinkite, ar nėra begalinių ciklų** jūsų kode
4. **Išvalykite išvestį**: „Cell“ → „All Output“ → „Clear“

### Grafikai nerodomi

**Problema:** `matplotlib` užrašinėje grafikai nerodomi

**Sprendimas:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Pasirinktiniai interaktyvieji grafikai:** įdiekite suderinamą `ipympl` aplinką savo aplinkoje prieš naudodami toliau pateiktą tik užrašinėms skirtą magiją. Standartiniuose kurso patikrinimuose naudojami statiniai grafikai, todėl jos nereikia.

```python
%matplotlib widget
```

## Testų programos problemos

### npm ci nepavyksta

**Problema:** Klaidos vykdant `npm ci`

**Sprendimas:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Palikite versijų fiksavimo failą saugykloje. Jo netrinkite ir nenaudokite `--legacy-peer-deps` priklausomybių konfliktui nuslėpti. Jei klaida susijusi su autentifikavimu arba tinklu, naudokite organizacijos patvirtintą paketų konfigūraciją. Kreipdamiesi pagalbos nurodykite tikslią klaidą ir vykdymo aplinkos versijas, tačiau pašalinkite prieigos raktus ir privačių serverių informaciją.

### Testų programa nepasileidžia

**Problema:** `npm run serve` nepavyksta

**Sprendimas:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Prievadas jau naudojamas

**Problema:** Numatytasis testų programos prievadas 5173 jau naudojamas.

**Sprendimas:** Naudokite Vite nurodytą adresą, kuriame gali būti parinktas kitas prievadas, arba aiškiai nurodykite nenaudojamą prievadą. Nenutraukite nesusijusios programos darbo vien tam, kad atlaisvintumėte prievadą.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Testas neįkeliamas arba puslapis tuščias

**Problema:** Testų programa įkeliama, bet rodomas tuščias puslapis

**Sprendimas:**

1. Patikrinkite, ar naršyklės konsolėje nėra klaidų (F12)
2. Išvalykite naršyklės talpyklą ir slapukus
3. Išbandykite kitą naršyklę
4. Įsitikinkite, kad JavaScript įjungta
5. Patikrinkite, ar netrukdo reklamų blokavimo priemonės

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git ir GitHub problemos

### Git neatpažįstamas

**Problema:** `git: command not found`

**Sprendimas:**

**Windows:**

- Įdiekite Git iš [git-scm.com](https://git-scm.com/)
- Įdiegę iš naujo paleiskite terminalą

**macOS:**

> **Pastaba:** Jei nesate įdiegę Homebrew, vadovaukitės instrukcijomis, pateiktomis adresu [https://brew.sh/](https://brew.sh/) ir pirmiausia jį įdiekite.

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

### Nepavyksta klonuoti

**Problema:** `git clone` nepavyksta dėl autentifikavimo klaidų

**Sprendimas:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Prieiga uždrausta (publickey)

**Problema:** Nepavyksta autentifikuoti SSH raktu

**Sprendimas:**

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

## Docsify dokumentacijos problemos

### Docsify komanda nerasta

**Problema:** `docsify: command not found`

**Sprendimas:**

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

### Dokumentacija neįkeliama

**Problema:** Docsify veikia, bet turinys neįkeliamas

**Sprendimas:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Vaizdai nerodomi

**Problema:** Vietoj vaizdų rodomos neveikiančios nuorodos piktogramos

**Sprendimas:**

1. Patikrinkite, ar vaizdų keliai yra santykiniai
2. Įsitikinkite, kad vaizdų failai yra saugykloje
3. Išvalykite naršyklės talpyklą
4. Patikrinkite, ar failų plėtiniai sutampa (kai kuriose sistemose skiriamos didžiosios ir mažosios raidės)

## Duomenų ir failų problemos

### Klaidos „Failas nerastas“

**Problema:** `FileNotFoundError` įkeliant duomenis

**Sprendimas:**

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

### CSV skaitymo klaidos

**Problema:** Klaidos skaitant CSV failus

**Sprendimas:**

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

### Didelių duomenų rinkinių atminties klaidos

**Problema:** `MemoryError` įkeliant didelius failus

**Sprendimas:**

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

## Našumo problemos

### Lėtai veikianti užrašinė

**Problema:** Užrašinės veikia labai lėtai

**Sprendimas:**

1. **Paleiskite branduolį iš naujo ir išvalykite išvestį**
   - „Kernel“ → „Restart & Clear Output“

2. **Uždarykite nenaudojamas užrašines**

3. **Optimizuokite kodą:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Naudokite didelių duomenų rinkinių pavyzdžius:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Naršyklė užstringa

**Problema:** Naršyklė užstringa arba nebeatsako

**Sprendimas:**

1. Uždarykite nenaudojamus skirtukus
2. Išvalykite naršyklės talpyklą
3. Padidinkite naršyklei skirtą atmintį (Chrome: `chrome://settings/system`)
4. Vietoj jos naudokite JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Kur kreiptis papildomos pagalbos

### Prieš prašydami pagalbos

1. Peržiūrėkite šį trikčių šalinimo vadovą
2. Paieška [GitHub problemų sąraše](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Peržiūrėkite [INSTALLATION.md](INSTALLATION.md) ir [USAGE.md](USAGE.md)
4. Pabandykite internete ieškoti klaidos pranešimo

### Kaip prašyti pagalbos

Kurdami problemos pranešimą arba prašydami pagalbos nurodykite:

1. **Operacinė sistema**: Windows, macOS arba Linux (kuri distribucija)
2. **Python versija**: Vykdykite `python --version`
3. **Klaidos pranešimas**: Nukopijuokite visą klaidos pranešimą
4. **Veiksmai klaidai atkartoti**: Ką darėte prieš atsirandant klaidai
5. **Ką jau bandėte**: Kokius sprendimus jau išbandėte

**Pavyzdys:**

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

### Bendruomenės ištekliai

- **GitHub problemų sąrašas**: [Praneškite apie atkuriamą pamokos arba pavyzdžio klaidą](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Kurso arba sąrankos klausimus užduokite tam skirtame kanale](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Klausimų ir atsakymų forumai](https://docs.microsoft.com/answers/)

### Susijusi dokumentacija

- [INSTALLATION.md](INSTALLATION.md) - Diegimo instrukcijos
- [USAGE.md](USAGE.md) - Kaip naudotis mokymo programa
- [CONTRIBUTING.md](CONTRIBUTING.md) - Kaip prisidėti
- [README.md](README.md) - Projekto apžvalga

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->