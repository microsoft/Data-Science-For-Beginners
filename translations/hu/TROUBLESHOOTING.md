# Hibaelhárítási útmutató

Ez az útmutató megoldásokat kínál azokra a gyakori problémákra, amelyekkel a Data Science for Beginners tananyag használata során találkozhatsz.

## Tartalomjegyzék

- [Python- és Jupyter-problémák](#python-and-jupyter-issues)
- [Csomagokkal és függőségekkel kapcsolatos problémák](#package-and-dependency-issues)
- [Jupyter Notebook-problémák](#jupyter-notebook-issues)
- [Kvízalkalmazással kapcsolatos problémák](#quiz-application-issues)
- [Git- és GitHub-problémák](#git-and-github-issues)
- [Docsify-dokumentációval kapcsolatos problémák](#docsify-documentation-issues)
- [Adat- és fájlproblémák](#data-and-file-issues)
- [Teljesítményproblémák](#performance-issues)
- [További segítség kérése](#getting-additional-help)

## Python- és Jupyter-problémák

### A Python nem található, vagy nem megfelelő verzió van telepítve

**Probléma:** `python: command not found` vagy nem megfelelő Python-verzió

**Megoldás:**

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

**Windows-megoldás:**

1. Telepítsd újra a Pythont innen: [python.org](https://www.python.org/)
2. Telepítés közben jelöld be az „Add Python to PATH” lehetőséget
3. Indítsd újra a terminált/parancssort

### Problémák a virtuális környezet aktiválásával

**Probléma:** A virtuális környezet nem aktiválható

**Megoldás:**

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

**Az aktiválás ellenőrzése:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Jupyter-kernellel kapcsolatos problémák

**Probléma:** „A kernel nem található” vagy „A kernel folyamatosan leáll”

**Megoldás:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Probléma:** Nem megfelelő Python-verzió a Jupyterben

**Megoldás:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Csomagokkal és függőségekkel kapcsolatos problémák

### Importálási hibák

**Probléma:** `ModuleNotFoundError: No module named 'pandas'` (vagy más csomagok)

**Megoldás:**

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

### A pip telepítése sikertelen

**Probléma:** `pip install` jogosultsági hibákkal leáll

**Megoldás:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Probléma:** `pip install` SSL-tanúsítványhibákkal leáll

**Megoldás:**

Ellenőrizd a rendszerórát, a proxybeállításokat és a tanúsítványláncot. Felügyelt hálózaton kérd el a rendszergazdától a jóváhagyott csomagbeállítást és a CA-tanúsítványt. Hagyd bekapcsolva a tanúsítvány-ellenőrzést; ne használd `--trusted-host` a sikertelen megbízhatósági ellenőrzés megkerülésére. Ne másolj privát csomagforrás-címeket vagy hitelesítő adatokat a kurzus fájljaiba.

### Csomagverzió-ütközések

**Probléma:** Nem kompatibilis csomagverziók

**Megoldás:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Jupyter Notebook-problémák

### A Jupyter nem indul el

**Probléma:** `jupyter lab` parancs nem található

**Megoldás:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### A notebook nem töltődik be vagy nem menthető

**Probléma:** „A notebook betöltése sikertelen” vagy mentési hibák

**Megoldás:**

1. Ellenőrizd a fájl jogosultságait

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Ellenőrizd, hogy nem sérült-e a fájl

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Mentsd el a munkád egy másolatát, majd zárd be és nyisd meg újra a JupyterLabet. Ha maga a fájl érvénytelen JSON, a böngésző gyorsítótárának törlése nem javítja meg; a mentetlen munkád felülírása nélkül hasonlítsd össze az eredeti adattárban lévő verzióval.

### A cella nem fut le

**Probléma:** A cella „In [*]” állapotban ragadt vagy nagyon sokáig fut

**Megoldás:**

1. **Szakítsd meg a kernel futását**: Kattints az „Interrupt” gombra, vagy nyomd meg a `I, I`
2. **Indítsd újra a kernelt**: Kernel menü → Újraindítás
3. **Ellenőrizd, hogy nincs-e végtelen ciklus** a kódodban
4. **Töröld a kimenetet**: Cella → Összes kimenet → Kimenet törlése

### A diagramok nem jelennek meg

**Probléma:** `matplotlib` a diagramok nem jelennek meg a notebookban

**Megoldás:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Interaktív diagramok (nem kötelező):** telepítsd a kompatibilis `ipympl` háttérrendszert a környezetedbe az alábbi, kizárólag notebookban használható magic parancs alkalmazása előtt. A kurzus szokásos ellenőrzései statikus diagramokat használnak, és nincs szükségük erre.

```python
%matplotlib widget
```

## A kvízalkalmazással kapcsolatos problémák

### Az npm ci nem fut le

**Probléma:** Hibák a futtatás során `npm ci`

**Megoldás:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Tartsd meg a verziókezelésben tárolt zárolófájlt. Ne töröld, és ne használd a `--legacy-peer-deps` függőségi ütközés elrejtésére. Ha a hiba hitelesítéssel vagy hálózattal kapcsolatos, használd a szervezeted által jóváhagyott csomagbeállítást. Segítségkéréskor add meg a pontos hibaüzenetet és a futtatókörnyezet verzióit, de távolítsd el a tokeneket és a privát gépekre utaló adatokat.

### A kvízalkalmazás nem indul el

**Probléma:** `npm run serve` nem fut le

**Megoldás:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### A port már használatban van

**Probléma:** A kvízalkalmazás alapértelmezett portja, az 5173-as, már használatban van.

**Megoldás:** Használd a Vite által megjelenített címet, amelyhez másik portot is választhat, vagy válassz ki kifejezetten egy szabad portot. Ne állíts le egy másik alkalmazást csak azért, hogy felszabadíts egy portot.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### A kvíz nem töltődik be, vagy üres az oldal

**Probléma:** A kvízalkalmazás betöltődik, de üres oldalt jelenít meg

**Megoldás:**

1. Ellenőrizd a böngésző konzolját, hogy van-e benne hiba (F12)
2. Töröld a böngésző gyorsítótárát és a cookie-kat
3. Próbálj ki egy másik böngészőt
4. Ellenőrizd, hogy engedélyezve van-e a JavaScript
5. Ellenőrizd, hogy nem akadályozzák-e hirdetésblokkolók a működést

```bash
# Rebuild the app
npm run build
npm run serve
```

## Git- és GitHub-problémák

### A Git nem ismerhető fel

**Probléma:** `git: command not found`

**Megoldás:**

**Windows:**

- Telepítsd a Gitet innen: [git-scm.com](https://git-scm.com/)
- A telepítés után indítsd újra a terminált

**macOS:**

> **Megjegyzés:** Ha nincs telepítve a Homebrew, először kövesd az itt található útmutatót: [https://brew.sh/](https://brew.sh/) a telepítéséhez.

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

### A klónozás sikertelen

**Probléma:** `git clone` hitelesítési hibával leáll

**Megoldás:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Hozzáférés megtagadva (publickey)

**Probléma:** Az SSH-kulcsos hitelesítés sikertelen

**Megoldás:**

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

## Docsify-dokumentációval kapcsolatos problémák

### A Docsify parancs nem található

**Probléma:** `docsify: command not found`

**Megoldás:**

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

### A dokumentáció nem töltődik be

**Probléma:** A Docsify kiszolgál, de a tartalom nem töltődik be

**Megoldás:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### A képek nem jelennek meg

**Probléma:** A képek helyén hibás hivatkozást jelző ikon látható

**Megoldás:**

1. Ellenőrizd, hogy a kép elérési útja relatív-e
2. Győződj meg arról, hogy a képfájlok megtalálhatók az adattárban
3. Töröld a böngésző gyorsítótárát
4. Ellenőrizd, hogy a fájlkiterjesztések egyeznek-e (egyes rendszereken megkülönböztetik a kis- és nagybetűket)

## Adat- és fájlproblémák

### Fájl nem található hiba

**Probléma:** `FileNotFoundError` adatok betöltésekor

**Megoldás:**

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

### CSV-beolvasási hibák

**Probléma:** Hibák a CSV-fájlok beolvasásakor

**Megoldás:**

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

### Memóriahibák nagy adathalmazok esetén

**Probléma:** `MemoryError` nagy fájlok betöltésekor

**Megoldás:**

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

## Teljesítményproblémák

### Lassú notebook-működés

**Probléma:** A notebookok nagyon lassan futnak

**Megoldás:**

1. **Indítsd újra a kernelt, és töröld a kimenetet**
   - Kernel → Újraindítás és kimenet törlése

2. **Zárd be a nem használt notebookokat**

3. **Optimalizáld a kódot:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Használj mintát a nagy adathalmazokból:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### A böngésző összeomlik

**Probléma:** A böngésző összeomlik vagy nem reagál

**Megoldás:**

1. Zárd be a nem használt lapokat
2. Töröld a böngésző gyorsítótárát
3. Növeld a böngésző számára elérhető memóriát (Chrome: `chrome://settings/system`)
4. Használd inkább a JupyterLabet:

```bash
pip install jupyterlab
jupyter lab
```

## További segítség kérése

### Mielőtt segítséget kérsz

1. Nézd át ezt a hibaelhárítási útmutatót
2. Keress rá a [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Ellenőrizd az [INSTALLATION.md](INSTALLATION.md) és a [USAGE.md](USAGE.md)
4. Próbálj rákeresni a hibaüzenetre az interneten

### Hogyan kérj segítséget

Hiba bejelentésekor vagy segítségkéréskor add meg a következőket:

1. **Operációs rendszer**: Windows, macOS vagy Linux (és a disztribúció)
2. **Python-verzió**: Futtasd ezt: `python --version`
3. **Hibaüzenet**: Másold be a teljes hibaüzenetet
4. **A hiba előidézésének lépései**: Mit csináltál a hiba bekövetkezése előtt
5. **Amit már megpróbáltál**: Az eddig kipróbált megoldások

**Példa:**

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

### Közösségi források

- **GitHub Issues**: [Jelents be egy reprodukálható tananyag- vagy példakódhibát](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Tedd fel a kurzussal vagy a beállítással kapcsolatos kérdéseidet a megfelelő csatornán](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Kérdések és válaszok fórumai](https://docs.microsoft.com/answers/)

### Kapcsolódó dokumentáció

- [INSTALLATION.md](INSTALLATION.md) - Telepítési útmutató
- [USAGE.md](USAGE.md) - A tananyag használata
- [CONTRIBUTING.md](CONTRIBUTING.md) - Közreműködés a projektben
- [README.md](README.md) - A projekt áttekintése

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->