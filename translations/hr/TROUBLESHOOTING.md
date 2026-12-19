# Vodič za otklanjanje poteškoća

Ovaj vodič nudi rješenja za česte probleme na koje možete naići tijekom rada s nastavnim programom Data Science for Beginners.

## Sadržaj

- [Problemi s Pythonom i Jupyterom](#python-and-jupyter-issues)
- [Problemi s paketima i ovisnostima](#package-and-dependency-issues)
- [Problemi s Jupyterovim bilježnicama](#jupyter-notebook-issues)
- [Problemi s aplikacijom za kvizove](#quiz-application-issues)
- [Problemi s Gitom i GitHubom](#git-and-github-issues)
- [Problemi s dokumentacijom Docsify](#docsify-documentation-issues)
- [Problemi s podacima i datotekama](#data-and-file-issues)
- [Problemi s performansama](#performance-issues)
- [Potražite dodatnu pomoć](#getting-additional-help)

## Problemi s Pythonom i Jupyterom

### Python nije pronađen ili je instalirana pogrešna verzija

**Problem:** `python: command not found` ili je instalirana pogrešna verzija Pythona

**Rješenje:**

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

**Rješenje za Windows:**

1. Ponovno instalirajte Python s web-mjesta [python.org](https://www.python.org/)
2. Tijekom instalacije označite „Add Python to PATH”
3. Ponovno pokrenite terminal/naredbeni redak

### Problemi s aktivacijom virtualnog okruženja

**Problem:** Virtualno okruženje ne može se aktivirati

**Rješenje:**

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

**Provjerite je li aktivirano:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Problemi s jezgrom Jupytera

**Problem:** „Jezgra nije pronađena” ili „Jezgra se stalno ruši”

**Rješenje:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Problem:** U Jupyteru je pogrešna verzija Pythona

**Rješenje:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Problemi s paketima i ovisnostima

### Pogreške pri uvozu

**Problem:** `ModuleNotFoundError: No module named 'pandas'` (ili drugih paketa)

**Rješenje:**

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

### Neuspjela instalacija pomoću Pipa

**Problem:** `pip install` ne uspijeva zbog pogrešaka s dozvolama

**Rješenje:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Problem:** `pip install` ne uspijeva zbog pogrešaka sa SSL certifikatima

**Rješenje:**

Provjerite sistemski sat, postavke proxy poslužitelja i lanac certifikata. Ako ste na mreži kojom se upravlja, zatražite od administratora odobrene postavke paketa i CA certifikat. Neka provjera certifikata ostane uključena; nemojte koristiti `--trusted-host` za zaobilaženje neuspjele provjere pouzdanosti. Nemojte kopirati adrese privatnih repozitorija ni vjerodajnice u datoteke kolegija.

### Sukobi među verzijama paketa

**Problem:** Nekompatibilne verzije paketa

**Rješenje:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Problemi s Jupyterovim bilježnicama

### Jupyter se ne pokreće

**Problem:** `jupyter lab` naredba nije pronađena

**Rješenje:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Bilježnica se ne učitava ili ne sprema

**Problem:** „Bilježnicu nije moguće učitati” ili pogreške pri spremanju

**Rješenje:**

1. Provjerite dozvole za datoteku

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Provjerite je li datoteka oštećena

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Zatvorite i ponovno otvorite JupyterLab nakon što spremite kopiju svojeg rada. Ako sama datoteka nije valjan JSON, brisanje predmemorije preglednika neće je popraviti; usporedite je s izvornom verzijom iz repozitorija, a da pritom ne prebrišete nespremljeni rad.

### Ćelija se ne izvršava

**Problem:** Ćelija je zaglavljena na „In [*]” ili se izvršava beskonačno dugo

**Rješenje:**

1. **Prekinite rad jezgre**: Kliknite gumb „Interrupt” ili pritisnite `I, I`
2. **Ponovno pokrenite jezgru**: Izbornik Kernel → Restart
3. **Provjerite postoje li beskonačne petlje** u svojem kodu
4. **Očistite izlaz**: Cell → All Output → Clear

### Grafikoni se ne prikazuju

**Problem:** `matplotlib` grafikoni se ne prikazuju u bilježnici

**Rješenje:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Neobavezni interaktivni grafikoni:** instalirajte kompatibilni `ipympl` pozadinski sustav u svojem okruženju prije korištenja sljedeće magične naredbe, koja vrijedi samo za bilježnice. Standardne provjere kolegija koriste statične grafikone i ne zahtijevaju ga.

```python
%matplotlib widget
```

## Problemi s aplikacijom za kvizove

### Naredba npm ci ne uspijeva

**Problem:** Pogreške tijekom `npm ci`

**Rješenje:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Zadržite datoteku zaključavanja uključenu u repozitorij. Nemojte je brisati ni koristiti `--legacy-peer-deps` za prikrivanje sukoba ovisnosti. Ako je pogreška povezana s autentifikacijom ili mrežom, koristite odobrene postavke paketa svoje organizacije. U zahtjev za podršku uključite točnu pogrešku i verzije okruženja, ali uklonite tokene i pojedinosti o privatnim poslužiteljima.

### Aplikacija za kvizove ne pokreće se

**Problem:** `npm run serve` ne uspijeva

**Rješenje:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Priključak je već u upotrebi

**Problem:** Zadani priključak aplikacije za kvizove, 5173, već je u upotrebi.

**Rješenje:** Koristite adresu koju ispiše Vite, koji može odabrati drugi priključak, ili izričito odaberite slobodan priključak. Nemojte zaustavljati nepovezanu aplikaciju samo da biste oslobodili priključak.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Kviz se ne učitava ili je stranica prazna

**Problem:** Aplikacija za kvizove učitava se, ali prikazuje praznu stranicu

**Rješenje:**

1. Provjerite ima li pogrešaka u konzoli preglednika (F12)
2. Očistite predmemoriju i kolačiće preglednika
3. Pokušajte s drugim preglednikom
4. Provjerite je li JavaScript omogućen
5. Provjerite ometaju li rad blokatori oglasa

```bash
# Rebuild the app
npm run build
npm run serve
```

## Problemi s Gitom i GitHubom

### Git nije prepoznat

**Problem:** `git: command not found`

**Rješenje:**

**Windows:**

- Instalirajte Git s web-mjesta [git-scm.com](https://git-scm.com/)
- Nakon instalacije ponovno pokrenite terminal

**macOS:**

> **Napomena:** Ako nemate instaliran Homebrew, slijedite upute na [https://brew.sh/](https://brew.sh/) da biste ga najprije instalirali.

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

### Kloniranje ne uspijeva

**Problem:** `git clone` ne uspijeva zbog pogrešaka pri autentifikaciji

**Rješenje:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Pristup je odbijen (publickey)

**Problem:** Autentifikacija SSH ključem ne uspijeva

**Rješenje:**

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

## Problemi s dokumentacijom Docsify

### Naredba Docsify nije pronađena

**Problem:** `docsify: command not found`

**Rješenje:**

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

### Dokumentacija se ne učitava

**Problem:** Docsify poslužuje sadržaj, ali on se ne učitava

**Rješenje:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Slike se ne prikazuju

**Problem:** Uz slike se prikazuje ikona neispravne poveznice

**Rješenje:**

1. Provjerite jesu li putanje do slika relativne
2. Provjerite postoje li slikovne datoteke u repozitoriju
3. Očistite predmemoriju preglednika
4. Provjerite odgovaraju li datotečni nastavci (u nekim sustavima razlikuju se velika i mala slova)

## Problemi s podacima i datotekama

### Pogreške „Datoteka nije pronađena”

**Problem:** `FileNotFoundError` pri učitavanju podataka

**Rješenje:**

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

### Pogreške pri čitanju CSV-a

**Problem:** Pogreške pri čitanju CSV datoteka

**Rješenje:**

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

### Pogreške s memorijom pri radu s velikim skupovima podataka

**Problem:** `MemoryError` pri učitavanju velikih datoteka

**Rješenje:**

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

## Problemi s performansama

### Spor rad bilježnice

**Problem:** Bilježnice se izvršavaju vrlo sporo

**Rješenje:**

1. **Ponovno pokrenite jezgru i očistite izlaz**
   - Kernel → Restart & Clear Output

2. **Zatvorite bilježnice koje ne koristite**

3. **Optimizirajte kod:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Uzmite uzorke iz velikih skupova podataka:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Preglednik se ruši

**Problem:** Preglednik se ruši ili prestaje reagirati

**Rješenje:**

1. Zatvorite kartice koje ne koristite
2. Očistite predmemoriju preglednika
3. Povećajte količinu memorije dostupne pregledniku (Chrome: `chrome://settings/system`)
4. Umjesto toga koristite JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Potražite dodatnu pomoć

### Prije nego što zatražite pomoć

1. Provjerite ovaj vodič za otklanjanje poteškoća
2. Pretražite [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Pregledajte [INSTALLATION.md](INSTALLATION.md) i [USAGE.md](USAGE.md)
4. Pokušajte pretražiti poruku o pogrešci na internetu

### Kako zatražiti pomoć

Prilikom otvaranja problema ili traženja pomoći navedite:

1. **Operacijski sustav**: Windows, macOS ili Linux (koju distribuciju)
2. **Verzija Pythona**: Pokrenite `python --version`
3. **Poruka o pogrešci**: Kopirajte cijelu poruku o pogrešci
4. **Koraci za ponavljanje problema**: Što ste učinili prije nego što se pojavila pogreška
5. **Što ste pokušali**: Rješenja koja ste već isprobali

**Primjer:**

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

### Resursi zajednice

- **GitHub Issues**: [Prijavite ponovljivu pogrešku u lekciji ili primjeru](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Pitanja o kolegiju ili postavljanju okruženja postavite na predviđenom kanalu](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Forumi za pitanja i odgovore](https://docs.microsoft.com/answers/)

### Povezana dokumentacija

- [INSTALLATION.md](INSTALLATION.md) - Upute za postavljanje
- [USAGE.md](USAGE.md) - Kako koristiti nastavni program
- [CONTRIBUTING.md](CONTRIBUTING.md) - Kako doprinijeti
- [README.md](README.md) - Pregled projekta

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->