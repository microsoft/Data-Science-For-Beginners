# Guida alla risoluzione dei problemi

Questa guida offre soluzioni ai problemi comuni che potresti incontrare mentre lavori al programma Data Science for Beginners.

## Indice

- [Problemi con Python e Jupyter](#python-and-jupyter-issues)
- [Problemi con pacchetti e dipendenze](#package-and-dependency-issues)
- [Problemi con i notebook Jupyter](#jupyter-notebook-issues)
- [Problemi con l'applicazione dei quiz](#quiz-application-issues)
- [Problemi con Git e GitHub](#git-and-github-issues)
- [Problemi con la documentazione Docsify](#docsify-documentation-issues)
- [Problemi con dati e file](#data-and-file-issues)
- [Problemi di prestazioni](#performance-issues)
- [Come ottenere ulteriore assistenza](#getting-additional-help)

## Problemi con Python e Jupyter

### Python non trovato o versione errata

**Problema:** `python: command not found` o versione errata di Python

**Soluzione:**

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

**Soluzione per Windows:**

1. Reinstalla Python da [python.org](https://www.python.org/)
2. Durante l'installazione, seleziona «Add Python to PATH»
3. Riavvia il terminale/prompt dei comandi

### Problemi di attivazione dell'ambiente virtuale

**Problema:** L'ambiente virtuale non si attiva

**Soluzione:**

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

**Verifica l'attivazione:**

```bash
# Your prompt should show (venv)
# Check Python location
python -c "import sys; print(sys.executable)"  # Should point to venv
```

### Problemi con il kernel di Jupyter

**Problema:** «Kernel non trovato» o «Il kernel continua a bloccarsi»

**Soluzione:**

```bash
# Reinstall kernel
python -m ipykernel install --user --name=datascience --display-name="Python (Data Science)"

# Or use the default kernel
python -m ipykernel install --user

# Restart Jupyter
jupyter lab
```

**Problema:** Versione errata di Python in Jupyter

**Soluzione:**

```bash
# Install Jupyter in your virtual environment
source venv/bin/activate  # Activate first
python -m pip install -r requirements.txt

# Register the kernel
python -m ipykernel install --user --name=venv --display-name="Python (venv)"

# In Jupyter, select Kernel -> Change kernel -> Python (venv)
```

## Problemi con pacchetti e dipendenze

### Errori di importazione

**Problema:** `ModuleNotFoundError: No module named 'pandas'` (o altri pacchetti)

**Soluzione:**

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

### Errori di installazione con pip

**Problema:** `pip install` non riesce a installare a causa di errori di autorizzazione

**Soluzione:**

```bash
# Use --user flag
pip install --user package-name

# Or use virtual environment (recommended)
python -m venv venv
source venv/bin/activate
pip install package-name
```

**Problema:** `pip install` non riesce a installare a causa di errori del certificato SSL

**Soluzione:**

Controlla l'orologio di sistema, le impostazioni del proxy e la catena dei certificati. Se usi una rete gestita, chiedi all'amministratore la configurazione dei pacchetti approvata e il certificato CA. Mantieni attiva la verifica dei certificati; non usare `--trusted-host` per aggirare un controllo di attendibilità non riuscito. Non copiare indirizzi di feed privati o credenziali nei file del corso.

### Conflitti tra versioni dei pacchetti

**Problema:** Versioni dei pacchetti incompatibili

**Soluzione:**

```bash
# Create fresh virtual environment
python -m venv venv-new
source venv-new/bin/activate  # or venv-new\Scripts\activate on Windows

# Install the course's resolved profile from the repository root
python -m pip install -r requirements.txt
python -m pip check
```

## Problemi con i notebook Jupyter

### Jupyter non si avvia

**Problema:** `jupyter lab` comando non trovato

**Soluzione:**

```bash
# Install the course environment
python -m pip install -r requirements.txt

# Or use python -m
python -m jupyter lab
```

### Il notebook non si carica o non viene salvato

**Problema:** «Impossibile caricare il notebook» o errori durante il salvataggio

**Soluzione:**

1. Controlla le autorizzazioni del file

```bash
# Make sure you have write permissions
ls -l notebook.ipynb
chmod 644 notebook.ipynb  # If needed
```

2. Verifica che il file non sia danneggiato

```bash
# Try opening in text editor to check JSON structure
# Copy content to new notebook if corrupted
```

3. Dopo aver salvato una copia del tuo lavoro, chiudi e riapri JupyterLab. Se il file non contiene JSON valido, svuotare la cache del browser non lo riparerà; confrontalo con la versione originale nel repository senza sovrascrivere il lavoro non salvato.

### La cella non viene eseguita

**Problema:** Cella bloccata su «In [*]» o impiega un'eternità

**Soluzione:**

1. **Interrompi il kernel**: Fai clic sul pulsante «Interrompi» oppure premi `I, I`
2. **Riavvia il kernel**: Menu Kernel → Riavvia
3. **Verifica la presenza di cicli infiniti** nel codice
4. **Cancella l'output**: Cella → Tutto l'output → Cancella

### I grafici non vengono visualizzati

**Problema:** `matplotlib` i grafici non vengono mostrati nel notebook

**Soluzione:**

```python
# Add magic command at the top of notebook
%matplotlib inline

import matplotlib.pyplot as plt

# Create plot
plt.plot([1, 2, 3, 4])
plt.show()  # Make sure to call show()
```

**Grafici interattivi facoltativi:** installa il `ipympl` backend compatibile nel tuo ambiente prima di usare la seguente magic, disponibile solo nei notebook. I controlli standard del corso usano grafici statici e non ne hanno bisogno.

```python
%matplotlib widget
```

## Problemi con l'applicazione dei quiz

### npm ci non riesce

**Problema:** Errori durante `npm ci`

**Soluzione:**

```bash
# Check the supported Node/npm versions first
node --version
npm --version
cd quiz-app
npm ci
```

Mantieni il file di lock incluso nel repository. Non eliminarlo né usare `--legacy-peer-deps` per nascondere un conflitto tra dipendenze. Se l'errore riguarda l'autenticazione o la rete, usa la configurazione dei pacchetti approvata dalla tua organizzazione. In una richiesta di assistenza, includi l'errore esatto e le versioni dell'ambiente di esecuzione, ma rimuovi i token e i dettagli degli host privati.

### L'app dei quiz non si avvia

**Problema:** `npm run serve` non riesce

**Soluzione:**

```bash
# Check Node.js version
node --version  # Check quiz-app/package.json engines; Node 22.24 is a course baseline

# Reinstall dependencies
cd quiz-app
npm ci

# Try different port
npm run serve -- --port 5174
```

### Porta già in uso

**Problema:** La porta predefinita dell'app dei quiz, 5173, è già in uso.

**Soluzione:** Usa l'indirizzo indicato da Vite, che potrebbe selezionare un'altra porta, oppure scegli esplicitamente una porta libera. Non terminare un'applicazione non correlata solo per liberare una porta.

```bash
# From quiz-app
npm run serve -- --port 5174
```

### Il quiz non si carica o mostra una pagina vuota

**Problema:** L'app del quiz si carica ma mostra una pagina vuota

**Soluzione:**

1. Controlla gli errori nella console del browser (F12)
2. Svuota la cache e i cookie del browser
3. Prova un altro browser
4. Assicurati che JavaScript sia abilitato
5. Verifica che gli ad blocker non stiano causando interferenze

```bash
# Rebuild the app
npm run build
npm run serve
```

## Problemi con Git e GitHub

### Git non riconosciuto

**Problema:** `git: command not found`

**Soluzione:**

**Windows:**

- Installa Git da [git-scm.com](https://git-scm.com/)
- Riavvia il terminale dopo l'installazione

**macOS:**

> **Nota:** Se non hai installato Homebrew, segui le istruzioni disponibili all'indirizzo [https://brew.sh/](https://brew.sh/) per installarlo prima.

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

### Clonazione non riuscita

**Problema:** `git clone` non riesce a causa di errori di autenticazione

**Soluzione:**

```bash
# Use HTTPS URL
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# If you have 2FA enabled on GitHub, use Personal Access Token
# Create token at: https://github.com/settings/tokens
# Use token as password when prompted
```

### Autorizzazione negata (publickey)

**Problema:** L'autenticazione con chiave SSH non riesce

**Soluzione:**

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

## Problemi con la documentazione Docsify

### Comando Docsify non trovato

**Problema:** `docsify: command not found`

**Soluzione:**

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

### La documentazione non si carica

**Problema:** Docsify avvia il server, ma i contenuti non si caricano

**Soluzione:**

```bash
# Ensure you're in the repository root
cd Data-Science-For-Beginners

# Check for index.html
ls index.html

# Serve with specific port
docsify serve --port 3000

# Check browser console for errors (F12)
```

### Le immagini non vengono visualizzate

**Problema:** Le immagini mostrano l'icona di un collegamento non funzionante

**Soluzione:**

1. Verifica che i percorsi delle immagini siano relativi
2. Assicurati che i file immagine siano presenti nel repository
3. Svuota la cache del browser
4. Verifica che le estensioni dei file corrispondano (distinzione tra maiuscole e minuscole su alcuni sistemi)

## Problemi con dati e file

### Errori di file non trovato

**Problema:** `FileNotFoundError` durante il caricamento dei dati

**Soluzione:**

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

### Errori di lettura dei file CSV

**Problema:** Errori durante la lettura dei file CSV

**Soluzione:**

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

### Errori di memoria con grandi insiemi di dati

**Problema:** `MemoryError` durante il caricamento di file di grandi dimensioni

**Soluzione:**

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

## Problemi di prestazioni

### Notebook lento

**Problema:** I notebook vengono eseguiti molto lentamente

**Soluzione:**

1. **Riavvia il kernel e cancella l'output**
   - Kernel → Riavvia e cancella l'output

2. **Chiudi i notebook non utilizzati**

3. **Ottimizza il codice:**

```python
# Use vectorized operations instead of loops
# Bad:
result = []
for x in data:
    result.append(x * 2)

# Good:
result = data * 2  # NumPy/Pandas vectorization
```

4. **Usa un campione dei grandi insiemi di dati:**

```python
# Work with sample during development
df_sample = df.sample(n=min(1000, len(df)), random_state=42)
```

### Il browser si blocca

**Problema:** Il browser si blocca o non risponde

**Soluzione:**

1. Chiudi le schede non utilizzate
2. Svuota la cache del browser
3. Aumenta la memoria del browser (Chrome: `chrome://settings/system`)
4. Usa invece JupyterLab:

```bash
pip install jupyterlab
jupyter lab
```

## Come ottenere ulteriore assistenza

### Prima di chiedere aiuto

1. Consulta questa guida alla risoluzione dei problemi
2. Cerca [Problemi su GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Consulta [INSTALLATION.md](INSTALLATION.md) e [USAGE.md](USAGE.md)
4. Prova a cercare online il messaggio di errore

### Come chiedere aiuto

Quando apri una segnalazione o chiedi aiuto, includi:

1. **Sistema operativo**: Windows, macOS o Linux (e la relativa distribuzione)
2. **Versione di Python**: Esegui `python --version`
3. **Messaggio di errore**: Copia il messaggio di errore completo
4. **Passaggi per riprodurre il problema**: Cosa hai fatto prima che si verificasse l'errore
5. **Cosa hai provato**: Le soluzioni che hai già tentato

**Esempio:**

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

### Risorse della community

- **Problemi su GitHub**: [Segnala un problema riproducibile di una lezione o di un esempio](https://github.com/microsoft/Data-Science-For-Beginners/issues/new)
- **Discord**: [Poni domande sul corso o sulla configurazione nel canale dedicato](https://aka.ms/foundry/discord)
- **Microsoft Learn**: [Forum di domande e risposte](https://docs.microsoft.com/answers/)

### Documentazione correlata

- [INSTALLATION.md](INSTALLATION.md) - Istruzioni di configurazione
- [USAGE.md](USAGE.md) - Come usare il programma didattico
- [CONTRIBUTING.md](CONTRIBUTING.md) - Come contribuire
- [README.md](README.md) - Panoramica del progetto

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->