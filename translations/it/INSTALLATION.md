# Guida all'installazione

Questa guida ti aiuterà a configurare l'ambiente per lavorare con il programma Data Science for Beginners.

## Indice

- [Prerequisiti](#prerequisites)
- [Opzioni per iniziare rapidamente](#quick-start-options)
- [Installazione locale](#local-installation)
- [Verifica dell'installazione](#verify-your-installation)

## Prerequisiti

Prima di iniziare, dovresti avere:

- Una conoscenza di base della riga di comando/terminale
- Un account GitHub (gratuito)
- Una connessione Internet stabile per la configurazione iniziale

## Opzioni per iniziare rapidamente

### Opzione 1: GitHub Codespaces

GitHub Codespaces fornisce un ambiente di sviluppo nel browser. Questo repository non include una configurazione Dev Container personalizzata, quindi l'apertura di un Codespace **non** installa le dipendenze del corso.

1. Vai al [repository](https://github.com/microsoft/Data-Science-For-Beginners)
2. Fai clic sul menu a discesa **Code** (Codice)
3. Seleziona la scheda **Codespaces** (Codespaces)
4. Fai clic su **Create codespace on main**
5. Attendi l'inizializzazione dell'ambiente, quindi segui i passaggi da 3 a 5 qui sotto nel suo terminale.

Controlla la quota di Codespaces del tuo account e arresta il Codespace al termine. Lo sviluppo nel browser è comodo, ma l'uso di risorse oltre la quota potrebbe comportare dei costi.

### Opzione 2: sviluppo locale

Per lavorare sul tuo computer, segui le istruzioni dettagliate qui sotto.

## Installazione locale

### Passaggio 1: installa Git

Git è necessario per clonare il repository e tenere traccia delle modifiche.

**Windows:**

- Scarica da [git-scm.com](https://git-scm.com/download/win)
- Esegui il programma di installazione mantenendo le impostazioni predefinite

**macOS:**

- Installa tramite Homebrew: `brew install git`
- Oppure scarica da [git-scm.com](https://git-scm.com/download/mac)

**Linux:**

```bash
# Debian/Ubuntu
sudo apt-get update
sudo apt-get install git

# Fedora
sudo dnf install git

# Arch
sudo pacman -S git
```

### Passaggio 2: clona il repository

```bash
# Clone the repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Navigate to the directory
cd Data-Science-For-Beginners
```

### Passaggio 3: installa Python e Jupyter

La versione di riferimento riproducibile per l'insegnamento è **CPython 3.13.5**. Il profilo delle dipendenze del corso
supporta anche Python 3.12 e le versioni di manutenzione attuali di Python 3.13;
CI verifica queste versioni oltre alla versione di riferimento esatta su Linux e Windows.

**Nota sulla sicurezza:** La versione 3.13.5 è una patch precedente, non la versione più recente con aggiornamenti di sicurezza
. Non eseguire il downgrade di un ambiente già mantenuto solo per seguire le
lezioni. Per un nuovo ambiente di lavoro quotidiano, preferisci una patch 3.13 attualmente supportata; usa un ambiente
3.13.5 isolato quando devi riprodurre esattamente questa versione di riferimento didattica.
La [pagina della versione 3.13.5](https://www.python.org/downloads/release/python-3135/)
fornisce i programmi di installazione ufficiali.

Non combinare le dipendenze del corso con un vecchio ambiente Python globale.
Le lezioni su Azure Machine Learning hanno un ambiente separato e una lista di controllo
delle autorizzazioni in [lesson 19](5-Data-Science-In-Cloud/19-Azure/README.md).

**Windows:**

1. Scarica un programma di installazione supportato di Python 3.13 da [python.org](https://www.python.org/downloads/), oppure usa la versione di riferimento esatta indicata sopra.
2. Durante l'installazione, seleziona «Add Python to PATH»
3. Verifica l'installazione:

```bash
python --version
```

**macOS:**

```bash
# Homebrew installs a maintained 3.13 patch, not necessarily 3.13.5
brew install python@3.13

# Verify installation
python3.13 --version
```

**Linux:**

```bash
# Check your distribution's existing Python version
python3 --version
```

Se non rientra nell'intervallo supportato 3.12/3.13, installa un interprete supportato
seguendo le istruzioni della tua distribuzione o usando un gestore di versioni approvato.
Non sostituire Python del sistema operativo. Su macOS/Linux, usa il comando dell'interprete
verificato ( (ad esempio `python3.13`) ) invece di `python`
per creare l'ambiente virtuale qui sotto.

### Passaggio 4: configura l'ambiente Python

Si consiglia di usare un ambiente virtuale per mantenere isolate le dipendenze.

```bash
# From the repository root, create a virtual environment
python -m venv venv
```

**PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Prompt dei comandi:**

```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

Se l'attivazione di PowerShell è limitata dall'organizzazione, non modificare i criteri: usa `.\venv\Scripts\python.exe` anziché `python` nei comandi successivi.

### Passaggio 5: installa i pacchetti Python

Installa il profilo delle dipendenze incluso nel repository nel tuo ambiente virtuale:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

`requirements.in` elenca le dipendenze dirette; `requirements.txt` registra le versioni risolte. Mantieni la configurazione dei pacchetti della tua organizzazione fuori da questo repository. Non copiare token o indirizzi di registry privati nei file del progetto. Le lezioni su R richiedono un'installazione separata di R e i pacchetti elencati nella loro [guida alla configurazione](3-Data-Visualization/R/README.md); l'installazione dei pacchetti Python non installa R.

### Passaggio 6: installa Node.js e npm (per Quiz App)

Usa **Node.js 22.24 o una versione LTS successiva supportata che soddisfi i requisiti di ciascuna app `engines` richiesti**, con npm. Node è necessario per il quiz, il progetto web di visualizzazione e l'esportazione in PDF, ma non per gli script Python introduttivi.

**Windows/macOS:**

- Scarica da [nodejs.org](https://nodejs.org/) (Si consiglia la versione LTS)
- Esegui il programma di installazione

**Linux:**
Segui le [istruzioni ufficiali per l'installazione di Node.js](https://nodejs.org/en/download)
per la tua distribuzione o usa un gestore di versioni approvato. Verifica che la versione selezionata soddisfi i
requisiti del progetto `engines` ; la versione predefinita della distribuzione
potrebbe essere meno recente. Non inviare tramite pipe un download non verificato a una shell con privilegi elevati.

```bash
# Verify installation
node --version
npm --version
```

### Passaggio 7: installa le dipendenze di Quiz App

```bash
# Navigate to quiz app directory
cd quiz-app

# Install the exact locked dependencies
npm ci

# Return to root directory
cd ..
```

### Passaggio 8: installa Docsify (Facoltativo)

Per visualizzare la documentazione in locale:

```bash
npm install -g docsify-cli
```

L'hosting locale non equivale all'uso offline: le risorse CDN di Docsify, i video, i link esterni e i servizi cloud richiedono comunque l'accesso alla rete.

## Verifica dell'installazione

### Verifica Python e Jupyter

```bash
# Activate your virtual environment if not already activated
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Start JupyterLab
jupyter lab
```

Il browser dovrebbe aprirsi mostrando l'interfaccia di Jupyter. Apri il `.ipynb` file di una lezione e seleziona il kernel Python dell'ambiente virtuale. Riavvia il kernel prima di **Esegui tutto**. Segui le istruzioni della lezione relative alla directory di lavoro: molti notebook caricano i dati in base alla propria directory.

Dalla directory principale del repository, verifica gli esempi introduttivi:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python -m unittest discover -s scripts -p "test_*.py"
```

Consulta [VALIDATION.md](VALIDATION.md) per i limiti di validazione dei notebook in inglese, di R, del web e del cloud. Una verifica locale completata correttamente non convalida le operazioni Azure a pagamento.

### Verifica l'applicazione Quiz

```bash
# Navigate to quiz app
cd quiz-app

# Start development server
npm run serve
```

Apri l'indirizzo mostrato da Vite, normalmente `http://localhost:5173`. Se quella porta è occupata, Vite potrebbe selezionarne un'altra.

### Verifica il server della documentazione

```bash
# From the root directory of the repository
docsify serve
```

La documentazione dovrebbe essere disponibile all'indirizzo `http://localhost:3000`.

## Uso di VS Code

Installa le estensioni Python e Jupyter di VS Code, apri il repository e seleziona l'interprete all'interno di `venv`. Puoi usare gli stessi comandi descritti sopra per l'installazione locale.

Non è inclusa nel repository una configurazione `.devcontainer` . Se decidi di crearne una, installa lo stesso profilo delle dipendenze e verificalo prima di condividerlo con una classe; «Reopen in Container» da solo non configura completamente il corso.

## Passaggi successivi

- Esplora il [README.md](README.md) per una panoramica del programma
- Leggi [USAGE.md](USAGE.md) per i flussi di lavoro e gli esempi più comuni
- Consulta [TROUBLESHOOTING.md](TROUBLESHOOTING.md) se riscontri problemi
- Consulta [CONTRIBUTING.md](CONTRIBUTING.md) se vuoi contribuire

## Richiedere aiuto

Se riscontri problemi:

1. Consulta la [TROUBLESHOOTING.md](TROUBLESHOOTING.md) guida
2. Cerca tra le [GitHub Issues](https://github.com/microsoft/Data-Science-For-Beginners/issues)
3. Unisciti alla nostra [community Discord](https://aka.ms/ds4beginners/discord)
4. Apri una nuova issue con informazioni dettagliate sul problema

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->