# Sprievodca riešením problémov

Tento sprievodca ponúka riešenia bežných problémov, s ktorými sa môžete stretnúť pri práci s učebnými materiálmi Data Science for Beginners.

## Obsah

- [Problémy s Pythonom a Jupyterom](#python-and-jupyter-issues)
- [Problémy s balíkmi a závislosťami](#package-and-dependency-issues)
- [Problémy s poznámkovými blokmi Jupyter](#jupyter-notebook-issues)
- [Problémy s kvízovou aplikáciou](#quiz-application-issues)
- [Problémy s Gitom a GitHubom](#git-and-github-issues)
- [Problémy s dokumentáciou Docsify](#docsify-documentation-issues)
- [Problémy s údajmi a súbormi](#data-and-file-issues)
- [Problémy s výkonom](#performance-issues)
- [Ako získať ďalšiu pomoc](#getting-additional-help)

## Problémy s Pythonom a Jupyterom

### Python sa nenašiel alebo má nesprávnu verziu

**Problém:** `python: command not found` alebo nesprávna verzia Pythonu

**Riešenie:**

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

**Riešenie pre Windows:**

1. Znova nainštalujte Python zo stránky [python.org](https://www.python.org/)
2. Počas inštalácie začiarknite možnosť „Add Python to PATH“
3. Reštartujte terminál/príkazový riadok

### Problémy s aktiváciou virtuálneho prostredia

**Problém:** Virtuálne prostredie sa nedá aktivovať

**Riešenie:**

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

**Overenie aktivácie:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Problémy s kernelom Jupyter

**Problém:** „Kernel sa nenašiel“ alebo „Kernel stále zlyháva“

**Riešenie:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Problém:** V Jupyteri je nesprávna verzia Pythonu

**Riešenie:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Problémy s balíkmi a závislosťami

### Chyby pri importe

**Problém:** `ModuleNotFoundError: No module named 'pandas'` (alebo iné balíky)

**Riešenie:**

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

### Zlyhania inštalácie pomocou pip

**Problém:** `pip install` zlyhá s chybami oprávnení

**Riešenie:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Problém:** `pip install` zlyhá s chybami certifikátu SSL

**Riešenie:**

Skontrolujte systémový čas, nastavenia proxy servera a reťazec certifikátov. V spravovanej sieti požiadajte správcu o schválené nastavenie balíkov a certifikát CA. Overovanie certifikátov ponechajte zapnuté; nepoužívajte `--trusted-host` na obídenie neúspešnej kontroly dôveryhodnosti. Nekopírujte adresy súkromných zdrojov balíkov ani prihlasovacie údaje do súborov kurzu.

### Konflikty verzií balíkov

**Problém:** Nekompatibilné verzie balíkov

**Riešenie:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Problémy s poznámkovými blokmi Jupyter

### Jupyter sa nespustí

**Problém:** `jupyter lab` príkaz sa nenašiel

**Riešenie:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Poznámkový blok sa nenačíta alebo neuloží

**Problém:** „Nepodarilo sa načítať poznámkový blok“ alebo chyby pri ukladaní

**Riešenie:**

1. Skontrolujte oprávnenia k súboru

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Skontrolujte, či súbor nie je poškodený

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Po uložení kópie svojej práce zatvorte a znova otvorte JupyterLab. Ak súbor nie je platným JSON, vymazanie vyrovnávacej pamäte prehliadača ho neopraví; porovnajte ho s pôvodnou verziou v repozitári bez toho, aby ste prepísali neuloženú prácu.

### Bunku sa nedarí spustiť

**Problém:** Bunka uviazla na „In [*]“ alebo jej spustenie trvá večnosť

**Riešenie:**

1. **Prerušte kernel**: Kliknite na tlačidlo „Interrupt“ alebo stlačte `I, I`
2. **Reštartujte kernel**: Ponuka Kernel → Restart
3. **Skontrolujte nekonečné cykly** vo svojom kóde
4. **Vymažte výstup**: Cell → All Output → Clear

### Grafy sa nezobrazujú

**Problém:** `matplotlib` grafy sa v poznámkovom bloku nezobrazujú

**Riešenie:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Voliteľné interaktívne grafy:** nainštalujte kompatibilný `ipympl` backend vo svojom prostredí pred použitím nasledujúceho príkazu magic určeného len pre poznámkové bloky. Štandardné kontroly kurzu používajú statické grafy a tento backend nevyžadujú.

```python
%matplotlib widget
```

## Problémy s kvízovou aplikáciou

### Príkaz npm ci zlyhá

**Problém:** Chyby počas spúšťania `npm ci`

**Riešenie:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Ponechajte súbor lockfile, ktorý je súčasťou repozitára. Neodstraňujte ho ani nepoužívajte `--legacy-peer-deps` na skrytie konfliktu závislostí. Ak chyba súvisí s overením totožnosti alebo sieťou, použite schválené nastavenie balíkov vo svojej organizácii. Do žiadosti o podporu uveďte presnú chybu a verzie prostredia, ale odstráňte tokeny a podrobnosti o súkromných hostiteľoch.

### Kvízová aplikácia sa nespustí

**Problém:** `npm run serve` zlyhá

**Riešenie:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Port sa už používa

**Problém:** Predvolený port kvízovej aplikácie 5173 sa už používa.

**Riešenie:** Použite adresu vypísanú nástrojom Vite, ktorý môže zvoliť iný port, alebo výslovne vyberte nepoužívaný port. Neukončujte nesúvisiacu aplikáciu len preto, aby ste uvoľnili port.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Kvíz sa nenačíta alebo zobrazuje prázdnu stránku

**Problém:** Kvízová aplikácia sa načíta, ale zobrazuje prázdnu stránku

**Riešenie:**

1. Skontrolujte chyby v konzole prehliadača (F12)
2. Vymažte vyrovnávaciu pamäť a súbory cookie prehliadača
3. Skúste iný prehliadač
4. Skontrolujte, či je povolený JavaScript
5. Skontrolujte, či zobrazenie neblokujú blokovače reklám

```bash
# Rebuild the app
npm run build
npm run serve
```

## Problémy s Gitom a GitHubom

### Git sa nerozpoznáva

**Problém:** `git: command not found`

**Riešenie:**

**Windows:**

- Nainštalujte Git zo stránky [git-scm.com](https://git-scm.com/)
- Po inštalácii reštartujte terminál

**macOS:**

> **Poznámka:** Ak nemáte nainštalovaný Homebrew, najprv ho nainštalujte podľa pokynov na stránke [https://brew.sh/](https://brew.sh/) .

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

### Klonovanie zlyhá

**Problém:** `git clone` zlyhá s chybami overenia totožnosti

**Riešenie:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Prístup zamietnutý (publickey)

**Problém:** Overenie totožnosti pomocou kľúča SSH zlyhá

**Riešenie:**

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

## Problémy s dokumentáciou Docsify

### Príkaz Docsify sa nenašiel

**Problém:** `docsify: command not found`

**Riešenie:**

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

### Dokumentácia sa nenačíta

**Problém:** Docsify sa spustí, ale obsah sa nenačíta

**Riešenie:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Obrázky sa nezobrazujú

**Problém:** Pri obrázkoch sa zobrazuje ikona nefunkčného odkazu

**Riešenie:**

1. Skontrolujte, či sú cesty k obrázkom relatívne
2. Skontrolujte, či sa súbory obrázkov nachádzajú v repozitári
3. Vymažte vyrovnávaciu pamäť prehliadača
4. Skontrolujte, či sa prípony súborov zhodujú (v niektorých systémoch sa rozlišujú veľké a malé písmená)

## Problémy s údajmi a súbormi

### Chyby: súbor sa nenašiel

**Problém:** `FileNotFoundError` pri načítavaní údajov

**Riešenie:**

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

### Chyby pri čítaní súborov CSV

**Problém:** Chyby pri čítaní súborov CSV

**Riešenie:**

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

### Chyby pamäte pri veľkých súboroch údajov

**Problém:** `MemoryError` pri načítavaní veľkých súborov

**Riešenie:**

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

## Problémy s výkonom

### Poznámkový blok pracuje pomaly

**Problém:** Poznámkové bloky sa spúšťajú veľmi pomaly

**Riešenie:**

1. **Reštartujte kernel a vymažte výstup**
   - Kernel → Restart & Clear Output

2. **Zatvorte nepoužívané poznámkové bloky**

3. **Optimalizujte kód:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Použite vzorku veľkého súboru údajov:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Prehliadač zlyháva

**Problém:** Prehliadač zlyháva alebo prestane reagovať

**Riešenie:**

1. Zatvorte nepoužívané karty
2. Vymažte vyrovnávaciu pamäť prehliadača
3. Zvýšte pamäť prehliadača (Chrome: `chrome://settings/system`)
4. Namiesto toho použite JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Ako získať ďalšiu pomoc

### Skôr než požiadate o pomoc

1. Pozrite si tohto sprievodcu riešením problémov
2. Vyhľadajte [problémy na GitHube](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Pozrite si súbory [INSTALLATION.md](INSTALLATION.md) a [USAGE.md](USAGE.md)
4. Skúste vyhľadať chybové hlásenie na internete

### Ako požiadať o pomoc

Pri vytváraní problému alebo žiadosti o pomoc uveďte:

1. **Operačný systém**: Windows, macOS alebo Linux (akú distribúciu)
2. **Verzia Pythonu**: Spustite `python --version`
3. **Chybové hlásenie**: Skopírujte celé chybové hlásenie
4. **Postup na zopakovanie problému**: Čo ste urobili predtým, než sa chyba vyskytla
5. **Čo ste už vyskúšali**: Riešenia, ktoré ste už vyskúšali

**Príklad:**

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

### Zdroje komunity

- **Problémy na GitHube**: [Nahláste chybu lekcie alebo ukážky, ktorú možno zopakovať](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Otázky o kurze alebo nastavení položte v príslušnom kanáli](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Fóra s otázkami a odpoveďami](https://docs.microsoft.com/answers/)

### Súvisiaca dokumentácia

- [INSTALLATION.md](INSTALLATION.md) - Pokyny na nastavenie
- [USAGE.md](USAGE.md) - Ako používať učebné materiály
- [CONTRIBUTING.md](CONTRIBUTING.md) - Ako prispievať
- [README.md](README.md) - Prehľad projektu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->