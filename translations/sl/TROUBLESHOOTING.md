# Vodnik za odpravljanje težav

V tem vodniku so navedene rešitve za pogoste težave, na katere lahko naletite pri delu z učnim načrtom Data Science for Beginners.

## Kazalo vsebine

- [Težave s Pythonom in Jupyterjem](#python-and-jupyter-issues)
- [Težave s paketi in odvisnostmi](#package-and-dependency-issues)
- [Težave z zvezki Jupyter](#jupyter-notebook-issues)
- [Težave z aplikacijo za kvize](#quiz-application-issues)
- [Težave z Gitom in GitHubom](#git-and-github-issues)
- [Težave z dokumentacijo Docsify](#docsify-documentation-issues)
- [Težave s podatki in datotekami](#data-and-file-issues)
- [Težave z zmogljivostjo](#performance-issues)
- [Kje poiskati dodatno pomoč](#getting-additional-help)

## Težave s Pythonom in Jupyterjem

### Python ni najden ali je nameščena napačna različica

**Težava:** `python: command not found` ali napačna različica Pythona

**Rešitev:**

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

**Rešitev za Windows:**

1. Znova namestite Python s spletnega mesta [python.org](https://www.python.org/)
2. Med namestitvijo označite možnost »Add Python to PATH«
3. Znova zaženite terminal/ukazno vrstico

### Težave z aktiviranjem navideznega okolja

**Težava:** Navideznega okolja ni mogoče aktivirati

**Rešitev:**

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

**Preverite, ali je aktivacija uspela:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Težave z jedrom Jupyter

**Težava:** »Jedro ni najdeno« ali »Jedro se nenehno sesuva«

**Rešitev:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Težava:** V Jupyterju je uporabljena napačna različica Pythona

**Rešitev:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Težave s paketi in odvisnostmi

### Napake pri uvažanju

**Težava:** `ModuleNotFoundError: No module named 'pandas'` (ali drugih paketih)

**Rešitev:**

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

### Napake pri namestitvi s PIP-om

**Težava:** `pip install` namestitev se konča z napakami dovoljenj

**Rešitev:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Težava:** `pip install` namestitev se konča z napakami potrdila SSL

**Rešitev:**

Preverite sistemsko uro, nastavitve posredniškega strežnika in verigo potrdil. Če ste v upravljanem omrežju, se pri skrbniku pozanimajte o odobreni konfiguraciji paketov in potrdilu CA. Preverjanje potrdil naj ostane omogočeno; ne uporabite `--trusted-host` za obid neuspešnega preverjanja zaupanja. Naslovov zasebnih virov ali poverilnic ne kopirajte v datoteke učnega gradiva.

### Nezdružljive različice paketov

**Težava:** Nezdružljive različice paketov

**Rešitev:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Težave z zvezki Jupyter

### Jupyterja ni mogoče zagnati

**Težava:** `jupyter lab` ukaz ni najden

**Rešitev:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Zvezka ni mogoče naložiti ali shraniti

**Težava:** »Zvezka ni bilo mogoče naložiti« ali napake pri shranjevanju

**Rešitev:**

1. Preverite dovoljenja za datoteko

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Preverite, ali je datoteka poškodovana

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Shranite kopijo svojega dela, nato zaprite in znova odprite JupyterLab. Če datoteka sama ni veljaven JSON, brisanje predpomnilnika brskalnika ne bo odpravilo težave; primerjajte jo z izvirno različico v repozitoriju, ne da bi prepisali neshranjeno delo.

### Celice ni mogoče izvesti

**Težava:** Celica obstane pri »In [*]« ali se izvaja zelo dolgo

**Rešitev:**

1. **Prekinite izvajanje jedra**: Kliknite gumb »Interrupt« ali pritisnite `I, I`
2. **Znova zaženite jedro**: Meni Kernel → Restart
3. **Preverite, ali gre za neskončno zanko** v svoji kodi
4. **Počistite izhod**: Cell → All Output → Clear

### Grafi niso prikazani

**Težava:** `matplotlib` grafi se v zvezku ne prikažejo

**Rešitev:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Izbirni interaktivni grafi:** namestite združljivo `ipympl` zaledno komponento v svojem okolju, preden uporabite naslednjo magično funkcijo, ki je na voljo samo v zvezku. Standardna preverjanja v učnem gradivu uporabljajo statične grafe in tega ne zahtevajo.

```python
%matplotlib widget
```

## Težave z aplikacijo za kvize

### Ukaz npm ci ne deluje

**Težava:** napake med izvajanjem `npm ci`

**Rešitev:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Ohranite datoteko zaklepa, vključeno v repozitorij. Ne izbrišite je in ne uporabite `--legacy-peer-deps` za prikrivanje spora med odvisnostmi. Če je napaka povezana s preverjanjem pristnosti ali omrežjem, uporabite nastavitev paketov, ki jo je odobrila vaša organizacija. V zahtevo za podporo vključite natančno napako in različice izvajalnega okolja, vendar odstranite žetone in podrobnosti zasebnih gostiteljev.

### Aplikacije za kvize ni mogoče zagnati

**Težava:** `npm run serve` se ne zažene

**Rešitev:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Vrata so že v uporabi

**Težava:** Privzeta vrata aplikacije za kvize, 5173, so že v uporabi.

**Rešitev:** Uporabite naslov, ki ga izpiše Vite; morda bo izbral druga vrata. Lahko pa izrecno izberete nezasedena vrata. Ne zaustavljajte nepovezane aplikacije zgolj zato, da sprostite vrata.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Kviz se ne naloži ali prikaže prazno stran

**Težava:** Aplikacija za kvize se naloži, vendar prikaže prazno stran

**Rešitev:**

1. V konzoli brskalnika preverite, ali so prikazane napake (F12)
2. Počistite predpomnilnik in piškotke brskalnika
3. Poskusite uporabiti drug brskalnik
4. Preverite, ali je JavaScript omogočen
5. Preverite, ali prikaz motijo zaviralniki oglasov

```bash
# Rebuild the app
npm run build
npm run serve
```

## Težave z Gitom in GitHubom

### Git ni prepoznan

**Težava:** `git: command not found`

**Rešitev:**

**Windows:**

- Namestite Git s spletnega mesta [git-scm.com](https://git-scm.com/)
- Po namestitvi znova zaženite terminal

**macOS:**

> **Opomba:** Če Homebrew še nimate nameščenega, najprej upoštevajte navodila na [https://brew.sh/](https://brew.sh/) za njegovo namestitev.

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

### Kloniranje ne uspe

**Težava:** `git clone` kloniranje se konča z napakami preverjanja pristnosti

**Rešitev:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Dostop je zavrnjen (publickey)

**Težava:** Preverjanje pristnosti s ključem SSH ne uspe

**Rešitev:**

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

## Težave z dokumentacijo Docsify

### Ukaz Docsify ni najden

**Težava:** `docsify: command not found`

**Rešitev:**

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

### Dokumentacija se ne naloži

**Težava:** Docsify streže vsebino, vendar se ta ne naloži

**Rešitev:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Slike niso prikazane

**Težava:** Pri slikah je prikazana ikona nedelujoče povezave

**Rešitev:**

1. Preverite, ali so poti do slik relativne
2. Preverite, ali so slikovne datoteke v repozitoriju
3. Počistite predpomnilnik brskalnika
4. Preverite, ali se končnice datotek ujemajo (v nekaterih sistemih je razlikovanje med velikimi in malimi črkami pomembno)

## Težave s podatki in datotekami

### Napake zaradi manjkajoče datoteke

**Težava:** `FileNotFoundError` pri nalaganju podatkov

**Rešitev:**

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

### Napake pri branju datotek CSV

**Težava:** Napake pri branju datotek CSV

**Rešitev:**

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

### Napake zaradi pomanjkanja pomnilnika pri velikih naborih podatkov

**Težava:** `MemoryError` pri nalaganju velikih datotek

**Rešitev:**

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

## Težave z zmogljivostjo

### Zvezek deluje počasi

**Težava:** Zvezki se izvajajo zelo počasi

**Rešitev:**

1. **Znova zaženite jedro in počistite izhod**
   - Kernel → Restart & Clear Output

2. **Zaprite zvezke, ki jih ne uporabljate**

3. **Optimizirajte kodo:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Vzorčite velike nabore podatkov:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Brskalnik se sesuje

**Težava:** Brskalnik se sesuje ali se ne odziva

**Rešitev:**

1. Zaprite zavihke, ki jih ne uporabljate
2. Počistite predpomnilnik brskalnika
3. Povečajte količino pomnilnika, ki je na voljo brskalniku (Chrome: `chrome://settings/system`)
4. Namesto tega uporabite JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Kje poiskati dodatno pomoč

### Preden zaprosite za pomoč

1. Oglejte si ta vodnik za odpravljanje težav
2. Preiščite [težave na GitHubu](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Oglejte si [INSTALLATION.md](INSTALLATION.md) in [USAGE.md](USAGE.md)
4. Poskusite poiskati sporočilo o napaki v spletu

### Kako zaprositi za pomoč

Ko ustvarite prijavo ali zaprosite za pomoč, navedite:

1. **Operacijski sistem**: Windows, macOS ali Linux (katero distribucijo)
2. **Različico Pythona**: Zaženite `python --version`
3. **Sporočilo o napaki**: Kopirajte celotno sporočilo o napaki
4. **Korake za ponovitev težave**: Kaj ste naredili, preden je prišlo do napake
5. **Kaj ste že poskusili**: Rešitve, ki ste jih že preizkusili

**Primer:**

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

### Viri skupnosti

- **Težave na GitHubu**: [Prijavite napako v učni lekciji ali vzorčnem primeru, ki jo je mogoče ponoviti](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Vprašanja o tečaju ali nastavitvi zastavite v namenskem kanalu](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [forumi z vprašanji in odgovori](https://docs.microsoft.com/answers/)

### Povezana dokumentacija

- [INSTALLATION.md](INSTALLATION.md) – navodila za namestitev
- [USAGE.md](USAGE.md) – kako uporabljati učni načrt
- [CONTRIBUTING.md](CONTRIBUTING.md) – kako prispevati
- [README.md](README.md) – pregled projekta

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->