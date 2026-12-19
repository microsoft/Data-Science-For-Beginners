# Ghid de depanare

Acest ghid oferă soluții pentru problemele frecvente pe care le puteți întâmpina în timp ce lucrați cu programa Data Science for Beginners.

## Cuprins

- [Probleme cu Python și Jupyter](#python-and-jupyter-issues)
- [Probleme cu pachetele și dependențele](#package-and-dependency-issues)
- [Probleme cu notebookurile Jupyter](#jupyter-notebook-issues)
- [Probleme cu aplicația de teste](#quiz-application-issues)
- [Probleme cu Git și GitHub](#git-and-github-issues)
- [Probleme cu documentația Docsify](#docsify-documentation-issues)
- [Probleme cu datele și fișierele](#data-and-file-issues)
- [Probleme de performanță](#performance-issues)
- [Cum puteți obține ajutor suplimentar](#getting-additional-help)

## Probleme cu Python și Jupyter

### Python nu este găsit sau are o versiune greșită

**Problemă:** `python: command not found` sau o versiune greșită de Python

**Soluție:**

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

**Soluție pentru Windows:**

1. Reinstalați Python de pe [python.org](https://www.python.org/)
2. În timpul instalării, bifați „Add Python to PATH”
3. Reporniți terminalul/linia de comandă

### Probleme la activarea mediului virtual

**Problemă:** Mediul virtual nu se activează

**Soluție:**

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

**Verificați activarea:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Probleme cu kernelul Jupyter

**Problemă:** „Kernelul nu a fost găsit” sau „Kernelul se oprește în mod repetat”

**Soluție:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Problemă:** Versiune greșită de Python în Jupyter

**Soluție:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Probleme cu pachetele și dependențele

### Erori la import

**Problemă:** `ModuleNotFoundError: No module named 'pandas'` (sau alte pachete)

**Soluție:**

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

### Eșecuri la instalarea cu pip

**Problemă:** `pip install` eșuează din cauza erorilor de permisiune

**Soluție:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Problemă:** `pip install` eșuează din cauza erorilor de certificat SSL

**Soluție:**

Verificați ceasul sistemului, setările proxy și lanțul de certificate. Într-o rețea administrată, solicitați administratorului configurația de pachete aprobată și certificatul CA. Păstrați activată verificarea certificatelor; nu folosiți `--trusted-host` pentru a ocoli o verificare de încredere eșuată. Nu copiați adresele feedurilor private sau datele de autentificare în fișierele cursului.

### Conflicte între versiunile pachetelor

**Problemă:** Versiuni incompatibile ale pachetelor

**Soluție:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Probleme cu notebookurile Jupyter

### Jupyter nu pornește

**Problemă:** `jupyter lab` comanda nu a fost găsită

**Soluție:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Notebookul nu se încarcă sau nu se salvează

**Problemă:** „Notebookul nu s-a putut încărca” sau erori la salvare

**Soluție:**

1. Verificați permisiunile fișierului

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Verificați dacă fișierul este corupt

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Închideți și redeschideți JupyterLab după ce salvați o copie a lucrării. Dacă fișierul în sine nu este un JSON valid, golirea memoriei cache a browserului nu îl va repara; comparați-l cu versiunea originală din depozit fără a suprascrie lucrările nesalvate.

### Celula nu se execută

**Problemă:** Celula s-a blocat la „In [*]” sau durează o veșnicie

**Soluție:**

1. **Întrerupeți kernelul**: Faceți clic pe butonul „Interrupt” sau apăsați `I, I`
2. **Reporniți kernelul**: Meniul Kernel → Restart
3. **Verificați dacă există bucle infinite** în codul dvs.
4. **Ștergeți rezultatul**: Cell → All Output → Clear

### Graficele nu sunt afișate

**Problemă:** `matplotlib` graficele nu apar în notebook

**Soluție:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Grafice interactive opționale:** instalați pachetul compatibil `ipympl` în mediul dvs. înainte de a folosi următoarea comandă magică, disponibilă doar în notebook. Verificările standard ale cursului folosesc grafice statice și nu necesită acest pachet.

```python
%matplotlib widget
```

## Probleme cu aplicația de teste

### npm ci eșuează

**Problemă:** Erori în timpul `npm ci`

**Soluție:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Păstrați fișierul lock inclus în depozit. Nu îl ștergeți și nu folosiți `--legacy-peer-deps` pentru a ascunde un conflict între dependențe. Dacă eroarea ține de autentificare sau de rețea, folosiți configurația de pachete aprobată de organizația dvs. Includeți eroarea exactă și versiunile mediului de execuție într-o solicitare de asistență, dar eliminați tokenurile și detaliile despre gazdele private.

### Aplicația de teste nu pornește

**Problemă:** `npm run serve` eșuează

**Soluție:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Portul este deja utilizat

**Problemă:** Portul implicit al aplicației de teste, 5173, este deja utilizat.

**Soluție:** Folosiți adresa afișată de Vite, care poate alege un alt port, sau selectați explicit un port neutilizat. Nu opriți o aplicație fără legătură doar pentru a elibera un port.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Testul nu se încarcă sau pagina este goală

**Problemă:** Aplicația de teste se încarcă, dar afișează o pagină goală

**Soluție:**

1. Verificați consola browserului pentru erori (F12)
2. Ștergeți memoria cache și cookie-urile browserului
3. Încercați un alt browser
4. Asigurați-vă că JavaScript este activat
5. Verificați dacă blocatoarele de reclame cauzează probleme

```bash
# Rebuild the app
npm run build
npm run serve
```

## Probleme cu Git și GitHub

### Git nu este recunoscut

**Problemă:** `git: command not found`

**Soluție:**

**Windows:**

- Instalați Git de pe [git-scm.com](https://git-scm.com/)
- Reporniți terminalul după instalare

**macOS:**

> **Notă:** Dacă nu aveți Homebrew instalat, urmați instrucțiunile de la [https://brew.sh/](https://brew.sh/) pentru a-l instala mai întâi.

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

### Clonarea eșuează

**Problemă:** `git clone` eșuează cu erori de autentificare

**Soluție:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Permisiune refuzată (publickey)

**Problemă:** Autentificarea cu cheia SSH eșuează

**Soluție:**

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

## Probleme cu documentația Docsify

### Comanda Docsify nu a fost găsită

**Problemă:** `docsify: command not found`

**Soluție:**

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

### Documentația nu se încarcă

**Problemă:** Docsify pornește, dar conținutul nu se încarcă

**Soluție:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Imaginile nu sunt afișate

**Problemă:** Imaginile sunt indicate ca legături întrerupte

**Soluție:**

1. Verificați dacăile către imagini sunt relative
2. Asigurați-vă că fișierele imagine există în depozit
3. Ștergeți memoria cache a browserului
4. Verificați dacă extensiile fișierelor corespund (literele mari și mici contează pe unele sisteme)

## Probleme cu datele și fișierele

### Erori de tipul „Fișierul nu a fost găsit”

**Problemă:** `FileNotFoundError` la încărcarea datelor

**Soluție:**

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

### Erori la citirea CSV

**Problemă:** Erori la citirea fișierelor CSV

**Soluție:**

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

### Erori de memorie cu seturi mari de date

**Problemă:** `MemoryError` la încărcarea fișierelor mari

**Soluție:**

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

## Probleme de performanță

### Performanță lentă a notebookurilor

**Problemă:** Notebookurile rulează foarte lent

**Soluție:**

1. **Reporniți kernelul și ștergeți rezultatul**
   - Kernel → Restart & Clear Output

2. **Închideți notebookurile neutilizate**

3. **Optimizați codul:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Eșantionați seturile mari de date:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Browserul se blochează

**Problemă:** Browserul se blochează sau nu mai răspunde

**Soluție:**

1. Închideți filele neutilizate
2. Ștergeți memoria cache a browserului
3. Măriți memoria disponibilă pentru browser (Chrome: `chrome://settings/system`)
4. Folosiți JupyterLab în schimb:

```bash
pip install jupyterlab
jupyter lab
```

## Cum puteți obține ajutor suplimentar

### Înainte de a cere ajutor

1. Consultați acest ghid de depanare
2. Căutați în [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Consultați [INSTALLATION.md](INSTALLATION.md) și [USAGE.md](USAGE.md)
4. Încercați să căutați online mesajul de eroare

### Cum să cereți ajutor

Când creați o problemă sau cereți ajutor, includeți:

1. **Sistemul de operare**: Windows, macOS sau Linux (și distribuția)
2. **Versiunea Python**: Rulați `python --version`
3. **Mesajul de eroare**: Copiați mesajul de eroare complet
4. **Pașii pentru reproducerea erorii**: Ce ați făcut înainte să apară eroarea
5. **Ce ați încercat**: Soluțiile pe care le-ați încercat deja

**Exemplu:**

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

### Resurse ale comunității

- **GitHub Issues**: [Raportați o problemă reproductibilă la o lecție sau la un exemplu](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Adresați întrebări despre curs sau configurare pe canalul dedicat](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Forumuri de întrebări și răspunsuri](https://docs.microsoft.com/answers/)

### Documentație asociată

- [INSTALLATION.md](INSTALLATION.md) - Instrucțiuni de configurare
- [USAGE.md](USAGE.md) - Cum se folosește programa
- [CONTRIBUTING.md](CONTRIBUTING.md) - Cum puteți contribui
- [README.md](README.md) - Prezentarea generală a proiectului

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->