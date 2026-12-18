# Průvodce řešením problémů

Tento průvodce nabízí řešení běžných problémů, se kterými se můžete setkat při práci s učební osnovou Data Science for Beginners.

## Obsah

- [Problémy s Pythonem a Jupyterem](#python-and-jupyter-issues)
- [Problémy s balíčky a závislostmi](#package-and-dependency-issues)
- [Problémy s Jupyter Notebookem](#jupyter-notebook-issues)
- [Problémy s kvízovou aplikací](#quiz-application-issues)
- [Problémy s Gitem a GitHubem](#git-and-github-issues)
- [Problémy s dokumentací Docsify](#docsify-documentation-issues)
- [Problémy s daty a soubory](#data-and-file-issues)
- [Problémy s výkonem](#performance-issues)
- [Kde získat další pomoc](#getting-additional-help)

## Problémy s Pythonem a Jupyterem

### Python nebyl nalezen nebo má nesprávnou verzi

**Problém:** `python: command not found` nebo nesprávná verze Pythonu

**Řešení:**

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

**Řešení pro Windows:**

1. Znovu nainstalujte Python ze stránek [python.org](https://www.python.org/)
2. Během instalace zaškrtněte možnost „Add Python to PATH“
3. Restartujte terminál/příkazový řádek

### Problémy s aktivací virtuálního prostředí

**Problém:** Virtuální prostředí se nedaří aktivovat

**Řešení:**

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

**Ověření aktivace:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Problémy s jádrem Jupyteru

**Problém:** „Jádro nebylo nalezeno“ nebo „Jádro stále padá“

**Řešení:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Problém:** Jupyter používá nesprávnou verzi Pythonu

**Řešení:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Problémy s balíčky a závislostmi

### Chyby při importu

**Problém:** `ModuleNotFoundError: No module named 'pandas'` (nebo jiných balíčků)

**Řešení:**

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

### Chyby při instalaci pomocí pip

**Problém:** `pip install` selže kvůli chybám oprávnění

**Řešení:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Problém:** `pip install` selže kvůli chybám certifikátu SSL

**Řešení:**

Zkontrolujte systémové hodiny, nastavení proxy a řetězec certifikátů. Pokud používáte spravovanou síť, požádejte správce o schválenou konfiguraci balíčků a certifikát CA. Ověřování certifikátů ponechte zapnuté; nepoužívejte `--trusted-host` k obejití neúspěšného ověření důvěryhodnosti. Do souborů kurzu nekopírujte adresy soukromých zdrojů balíčků ani přihlašovací údaje.

### Konflikty verzí balíčků

**Problém:** Nekompatibilní verze balíčků

**Řešení:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Problémy s Jupyter Notebookem

### Jupyter se nespustí

**Problém:** `jupyter lab` příkaz nebyl nalezen

**Řešení:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebook se nenačte nebo neuloží

**Problém:** „Notebook se nepodařilo načíst“ nebo chyby při ukládání

**Řešení:**

1. Zkontrolujte oprávnění k souboru

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Zkontrolujte, zda není soubor poškozený

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Po uložení kopie své práce JupyterLab zavřete a znovu otevřete. Pokud samotný soubor neobsahuje platný JSON, vymazání mezipaměti prohlížeče ho neopraví; porovnejte ho s původní verzí v repozitáři, ale nepřepisujte neuloženou práci.

### Buňku nelze spustit

**Problém:** Buňka uvázla na „In [*]“ nebo její spuštění trvá věčnost

**Řešení:**

1. **Přerušte běh jádra**: Klikněte na tlačítko „Interrupt“ nebo stiskněte `I, I`
2. **Restartujte jádro**: Nabídka Kernel → Restart
3. **Zkontrolujte, zda nedošlo k nekonečné smyčce** ve vašem kódu
4. **Vymažte výstup**: Cell → All Output → Clear

### Grafy se nezobrazují

**Problém:** `matplotlib` grafy se v notebooku nezobrazují

**Řešení:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Volitelné interaktivní grafy:** nainstalujte kompatibilní `ipympl` backend do svého prostředí, než použijete následující příkaz magic, který funguje pouze v notebooku. Standardní kontroly kurzu používají statické grafy a tento backend nepotřebují.

```python
%matplotlib widget
```

## Problémy s kvízovou aplikací

### Příkaz npm ci selže

**Problém:** Chyby během příkazu `npm ci`

**Řešení:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Ponechte soubor lockfile, který je součástí repozitáře. Nemažte ho ani nepoužívejte `--legacy-peer-deps` k zakrytí konfliktu závislostí. Pokud chyba souvisí s ověřením nebo sítí, použijte schválené nastavení balíčků vaší organizace. V žádosti o podporu uveďte přesnou chybu a verze běhového prostředí, ale odstraňte tokeny a podrobnosti o soukromých hostitelích.

### Kvízová aplikace se nespustí

**Problém:** `npm run serve` selže

**Řešení:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Port se již používá

**Problém:** Výchozí port kvízové aplikace, 5173, se již používá.

**Řešení:** Použijte adresu vypsanou nástrojem Vite, který může zvolit jiný port, nebo výslovně vyberte volný port. Neukončujte nesouvisející aplikaci jen proto, abyste uvolnili port.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Kvíz se nenačte nebo se zobrazí prázdná stránka

**Problém:** Kvízová aplikace se načte, ale zobrazí prázdnou stránku

**Řešení:**

1. Zkontrolujte chyby v konzoli prohlížeče (F12)
2. Vymažte mezipaměť a soubory cookie prohlížeče
3. Vyzkoušejte jiný prohlížeč
4. Zkontrolujte, zda je povolen JavaScript
5. Zkontrolujte, zda problém nezpůsobují blokátory reklam

```bash
# Rebuild the app
npm run build
npm run serve
```

## Problémy s Gitem a GitHubem

### Git nebyl rozpoznán

**Problém:** `git: command not found`

**Řešení:**

**Windows:**

- Nainstalujte Git ze stránek [git-scm.com](https://git-scm.com/)
- Po instalaci restartujte terminál

**macOS:**

> **Poznámka:** Pokud nemáte nainstalovaný Homebrew, nejprve ho nainstalujte podle pokynů na stránce [https://brew.sh/](https://brew.sh/) .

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

### Klonování selže

**Problém:** `git clone` selže kvůli chybám ověřování

**Řešení:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Přístup odepřen (publickey)

**Problém:** Ověření pomocí klíče SSH selže

**Řešení:**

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

## Problémy s dokumentací Docsify

### Příkaz Docsify nebyl nalezen

**Problém:** `docsify: command not found`

**Řešení:**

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

### Dokumentace se nenačítá

**Problém:** Docsify dokumentaci zobrazí, ale její obsah se nenačte

**Řešení:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Obrázky se nezobrazují

**Problém:** U obrázků se zobrazuje ikona nefunkčního odkazu

**Řešení:**

1. Zkontrolujte, zda jsou cesty k obrázkům relativní
2. Ověřte, že soubory obrázků v repozitáři existují
3. Vymažte mezipaměť prohlížeče
4. Ověřte, že přípony souborů odpovídají (v některých systémech se rozlišují velká a malá písmena)

## Problémy s daty a soubory

### Chyby „Soubor nebyl nalezen“

**Problém:** `FileNotFoundError` při načítání dat

**Řešení:**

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

### Chyby při čtení souborů CSV

**Problém:** Chyby při čtení souborů CSV

**Řešení:**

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

### Chyby paměti u velkých datových sad

**Problém:** `MemoryError` při načítání velkých souborů

**Řešení:**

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

## Problémy s výkonem

### Pomalý běh notebooku

**Problém:** Notebooky běží velmi pomalu

**Řešení:**

1. **Restartujte jádro a vymažte výstup**
   - Kernel → Restart & Clear Output

2. **Zavřete nepoužívané notebooky**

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

4. **Vzorkujte velké datové sady:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Prohlížeč padá

**Problém:** Prohlížeč padá nebo přestává reagovat

**Řešení:**

1. Zavřete nepoužívané karty
2. Vymažte mezipaměť prohlížeče
3. Zvyšte množství paměti dostupné prohlížeči (Chrome: `chrome://settings/system`)
4. Místo toho použijte JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Kde získat další pomoc

### Než požádáte o pomoc

1. Projděte si tohoto průvodce řešením problémů
2. Prohledejte [problémy na GitHubu](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Projděte si soubory [INSTALLATION.md](INSTALLATION.md) a [USAGE.md](USAGE.md)
4. Zkuste vyhledat chybovou zprávu na internetu

### Jak požádat o pomoc

Při vytváření požadavku nebo žádosti o pomoc uveďte:

1. **Operační systém**: Windows, macOS nebo Linux (včetně distribuce)
2. **Verze Pythonu**: Spusťte `python --version`
3. **Chybová zpráva**: Zkopírujte úplnou chybovou zprávu
4. **Postup pro reprodukci**: Co jste udělali před výskytem chyby
5. **Co jste již vyzkoušeli**: Řešení, která jste už zkusili

**Příklad:**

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

- **Problémy na GitHubu**: [Nahlaste reprodukovatelnou chybu lekce nebo ukázky](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Dotazy ke kurzu nebo nastavení pokládejte ve vyhrazeném kanálu](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Fóra otázek a odpovědí](https://docs.microsoft.com/answers/)

### Související dokumentace

- [INSTALLATION.md](INSTALLATION.md) – pokyny k nastavení
- [USAGE.md](USAGE.md) – jak používat učební osnovu
- [CONTRIBUTING.md](CONTRIBUTING.md) – jak přispívat
- [README.md](README.md) – přehled projektu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->