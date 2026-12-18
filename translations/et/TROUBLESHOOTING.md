# Tõrkeotsingu juhend

See juhend pakub lahendusi levinud probleemidele, millega võite kokku puutuda Data Science for Beginnersi õppekava kasutamisel&#46;

## Sisukord

- [Pythoni ja Jupyteri probleemid](#python-and-jupyter-issues)
- [Pakettide ja sõltuvustega seotud probleemid](#package-and-dependency-issues)
- [Jupyteri märkmiku probleemid](#jupyter-notebook-issues)
- [Viktoriinirakenduse probleemid](#quiz-application-issues)
- [Giti ja GitHubi probleemid](#git-and-github-issues)
- [Docsify dokumentatsiooni probleemid](#docsify-documentation-issues)
- [Andmete ja failidega seotud probleemid](#data-and-file-issues)
- [Jõudlusprobleemid](#performance-issues)
- [Täiendava abi saamine](#getting-additional-help)

## Pythoni ja Jupyteri probleemid

### Pythonit ei leita või kasutatakse valet versiooni

**Probleem:** `python: command not found` või kasutatakse valet Pythoni versiooni

**Lahendus:**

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

**Windowsi lahendus:**

1. Installige Python uuesti saidilt [python.org](https://www.python.org/)
2. Märkige installimise ajal ruut „Add Python to PATH”
3. Taaskäivitage terminal/või käsuviip

### Virtuaalkeskkonna aktiveerimise probleemid

**Probleem:** Virtuaalkeskkond ei aktiveeru

**Lahendus:**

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

**Aktiveerimise kontrollimine:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyteri kerneli probleemid

**Probleem:** „Kernelit ei leitud” või „Kernel jookseb pidevalt kokku”

**Lahendus:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Probleem:** Jupyteris kasutatakse valet Pythoni versiooni

**Lahendus:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Pakettide ja sõltuvustega seotud probleemid

### Importimisvead

**Probleem:** `ModuleNotFoundError: No module named 'pandas'` (või muude pakettidega)

**Lahendus:**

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

### Pipi installimistõrked

**Probleem:** `pip install` nurjub õiguste puudumise tõttu

**Lahendus:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Probleem:** `pip install` nurjub SSL&#45;sertifikaadi vigade tõttu

**Lahendus:**

Kontrollige süsteemi kella, puhverserveri seadeid ja sertifikaadiahelat&#46; Hallatavas võrgus küsige administraatorilt heakskiidetud paketikinnitust ja CA&#45;sertifikaati&#46; Hoidke sertifikaadi kontrollimine lubatuna; ärge kasutage `--trusted-host` ebaõnnestunud usalduskontrolli vältimiseks&#46; Ärge kopeerige kursuse failidesse privaatsete paketihoidlate aadresse ega mandaatandmeid&#46;

### Pakettide versioonikonfliktid

**Probleem:** Ühildumatud pakettide versioonid

**Lahendus:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyteri märkmiku probleemid

### Jupyter ei käivitu

**Probleem:** `jupyter lab` käsku ei leita

**Lahendus:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Märkmik ei laadi või ei salvesta

**Probleem:** „Märkmiku laadimine nurjus” või salvestusvead

**Lahendus:**

1. Kontrollige failiõigusi

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Kontrollige, kas fail on rikutud

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Pärast töö koopia salvestamist sulgege JupyterLab ja avage see uuesti&#46; Kui fail ise pole korrektne JSON, ei paranda brauseri vahemälu tühjendamine seda; võrrelge faili algse hoidlas oleva versiooniga nii, et te ei kirjuta salvestamata tööd üle&#46;

### Lahter ei käivitu

**Probleem:** Lahter takerdub olekusse „In [*]&#42;” või töötab lõputult

**Lahendus:**

1. **Katkestage kerneli töö**: Klõpsake nuppu „Interrupt” või vajutage klahvi `I, I`
2. **Taaskäivitage kernel**: Menüü Kernel → Restart
3. **Kontrollige, ega tegu pole lõputu tsükliga** oma koodis
4. **Tühjendage väljund**: Cell → All Output → Clear

### Graafikuid ei kuvata

**Probleem:** `matplotlib` märkmikus graafikuid ei kuvata

**Lahendus:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Interaktiivsed graafikud &#40;valikuline&#41;:** installige ühilduv `ipympl` taustaprogramm oma keskkonda enne alloleva, ainult märkmikus kasutatava maagilise käsu rakendamist&#46; Kursuse tavapärased kontrollid kasutavad staatilisi graafikuid ega vaja seda&#46;

```python
%matplotlib widget
```

## Viktoriinirakenduse probleemid

### npm ci nurjub

**Probleem:** Tõrked käsu käivitamisel `npm ci`

**Lahendus:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Säilitage hoidlas olev lukustusfail&#46; Ärge kustutage seda ega kasutage `--legacy-peer-deps` sõltuvuskonflikti varjamiseks&#46; Kui tõrge on seotud autentimise või võrguga, kasutage oma organisatsiooni heakskiidetud paketihaldust&#46; Lisage abipalvele täpne tõrketeade ja käituskeskkonna versioonid, kuid eemaldage tokenid ja privaatsete hostide andmed&#46;

### Viktoriinirakendus ei käivitu

**Probleem:** `npm run serve` nurjub

**Lahendus:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Port on juba kasutusel

**Probleem:** Viktoriinirakenduse vaikeport 5173 on juba kasutusel&#46;

**Lahendus:** Kasutage Vite&#39;i kuvatud aadressi, mis võib valida teise pordi, või määrake selgesõnaliselt vaba port&#46; Ärge lõpetage pordi vabastamiseks mõne sõltumatu rakenduse tööd&#46;

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Viktoriin ei laadi või kuvatakse tühi leht

**Probleem:** Viktoriinirakendus laadib, kuid kuvab tühja lehe

**Lahendus:**

1. Kontrollige brauseri konsoolist tõrkeid (F12)
2. Tühjendage brauseri vahemälu ja küpsised
3. Proovige teist brauserit
4. Veenduge, et JavaScript oleks lubatud
5. Kontrollige, ega reklaamiblokeerijad tööd ei sega

```bash
# Rebuild the app
npm run build
npm run serve
```

## Giti ja GitHubi probleemid

### Gitit ei tuvastata

**Probleem:** `git: command not found`

**Lahendus:**

**Windows:**

- Installige Git saidilt [git-scm.com](https://git-scm.com/)
- Pärast installimist taaskäivitage terminal

**macOS:**

> **Märkus:** Kui teil pole Homebrew&#39;d installitud, järgige esmalt juhiseid aadressil [https://brew.sh/](https://brew.sh/) selle installimiseks&#46;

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

### Kloonimine nurjub

**Probleem:** `git clone` nurjub autentimisvigade tõttu

**Lahendus:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Juurdepääs keelatud (publickey)

**Probleem:** SSH&#45;võtmega autentimine nurjub

**Lahendus:**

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

## Docsify dokumentatsiooni probleemid

### Docsify käsku ei leita

**Probleem:** `docsify: command not found`

**Lahendus:**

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

### Dokumentatsiooni ei laadita

**Probleem:** Docsify server töötab, kuid sisu ei laadi

**Lahendus:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Pilti ei kuvata

**Probleem:** Piltide asemel kuvatakse katkise lingi ikoon

**Lahendus:**

1. Kontrollige, et pilditeed oleksid suhtelised
2. Veenduge, et pildifailid oleksid hoidlas olemas
3. Tühjendage brauseri vahemälu
4. Kontrollige, et faililaiendid kattuksid (mõnes süsteemis on suur&#45; ja väiketähed olulised)

## Andmete ja failidega seotud probleemid

### Faili ei leita

**Probleem:** `FileNotFoundError` andmete laadimisel

**Lahendus:**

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

### CSV&#45;failide lugemise tõrked

**Probleem:** CSV&#45;failide lugemisel tekivad tõrked

**Lahendus:**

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

### Suurte andmekogumite mäluprobleemid

**Probleem:** `MemoryError` suurte failide laadimisel

**Lahendus:**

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

## Jõudlusprobleemid

### Märkmik töötab aeglaselt

**Probleem:** Märkmikud töötavad väga aeglaselt

**Lahendus:**

1. **Taaskäivitage kernel ja tühjendage väljund**
   - Kernel → Restart & Clear Output

2. **Sulgege kasutamata märkmikud**

3. **Optimeerige koodi:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Kasutage suurte andmekogumite näidiseid:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Brauser jookseb kokku

**Probleem:** Brauser jookseb kokku või ei reageeri

**Lahendus:**

1. Sulgege kasutamata vahelehed
2. Tühjendage brauseri vahemälu
3. Suurendage brauseri mälumahtu (Chrome: `chrome://settings/system`)
4. Kasutage selle asemel JupyterLabi&#58;

```bash
pip install jupyterlab
jupyter lab
```

## Täiendava abi saamine

### Enne abi küsimist

1. Vaadake seda tõrkeotsingu juhendit
2. Otsige [GitHubi probleemidest](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Vaadake üle [INSTALLATION.md](INSTALLATION.md) ja [USAGE.md](USAGE.md)
4. Proovige otsida tõrketeadet veebist

### Kuidas abi küsida

Probleemist teatades või abi küsides lisage järgmine teave&#58;

1. **Operatsioonisüsteem**: Windows, macOS või Linux (milline distributsioon)
2. **Pythoni versioon**: Käivitage `python --version`
3. **Tõrketeade**: Kopeerige kogu tõrketeade
4. **Tõrke taasesitamise juhised**: Mida tegite enne tõrke ilmnemist
5. **Mida olete proovinud**: Lahendused, mida olete juba proovinud

**Näide:**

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

### Kogukonna abikanalid

- **GitHubi probleemid**: [Teatage korratavast õppetunni&#45; või näidisveast](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Küsige kursuse või seadistamise kohta spetsiaalses kanalis](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Küsimuste ja vastuste foorumid](https://docs.microsoft.com/answers/)

### Seotud dokumentatsioon

- [INSTALLATION.md](INSTALLATION.md) &#45; Seadistusjuhised
- [USAGE.md](USAGE.md) &#45; Õppekava kasutamine
- [CONTRIBUTING.md](CONTRIBUTING.md) &#45; Kuidas kaasa aidata
- [README.md](README.md) &#45; Projekti ülevaade

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->