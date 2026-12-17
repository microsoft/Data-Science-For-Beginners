# AGENTS.md

## Panoramica del progetto

Data Science for Beginners è un programma completo di 10 settimane e 20 lezioni, creato dai Microsoft Azure Cloud Advocates. Il repository è una risorsa didattica che insegna i concetti fondamentali della data science attraverso lezioni basate su progetti, con notebook Jupyter, quiz interattivi ed esercitazioni pratiche.

Usa [study_guide.md](study_guide.md) per il percorso di apprendimento,
[INSTALLATION.md](INSTALLATION.md) per gli ambienti supportati,
[VALIDATION.md](VALIDATION.md) per i controlli di accettazione e
[CHANGELOG.md](CHANGELOG.md) per la cronologia degli aggiornamenti in inglese.

**Tecnologie principali:**

- **Notebook Jupyter**: Principale strumento didattico, basato su Python 3
- **Librerie Python**: pandas, numpy, matplotlib per l'analisi e la visualizzazione dei dati
- **Vue.js 3 e Vite**: Applicazione per i quiz (cartella quiz-app)
- **Docsify**: Hosting locale della documentazione; le risorse CDN richiedono comunque l'accesso alla rete
- **Node.js/npm**: Gestione dei pacchetti per i componenti JavaScript
- **Markdown**: Tutti i contenuti delle lezioni e la documentazione
- **R e SQL**: Esempi separati in R ed esercitazioni locali sui dati relazionali
- **Azure Machine Learning SDK v2**: Machine learning classico su dati tabellari; sono necessari un ambiente Python separato e la convalida con il servizio attivo

**Architettura:**

- Repository didattico multilingue con traduzioni estese
- Organizzato in moduli di lezione (da 1-Introduction a 6-Data-Science-In-Wild)
- Ogni lezione include un README, notebook, esercitazioni e quiz
- Applicazione autonoma per i quiz in Vue.js per le verifiche/prima e dopo la lezione
- GitHub Codespaces può essere usato dopo la configurazione documentata; non è presente una configurazione Dev Container nel repository

## Ambito e sicurezza

Per gli interventi sul programma in inglese, modifica le fonti originali, non le
traduzioni. `scripts/english-manifest.json` definisce l'inventario delle fonti.
Include `quiz-app/src/assets/translations/en` come eccezione esplicita all'esclusione delle
directory di traduzione.

- Mantieni inalterati tutti gli altri alberi di traduzione, i notebook localizzati e i blocchi
  CO-OP TRANSLATOR generati nei documenti radice.
- Mantieni l'ordine delle 20 lezioni, gli identificatori dei quiz e i TODO intenzionali per gli studenti.
  Non trasformare un esercizio in una soluzione completa per ottenere test tutti verdi.
- Mantieni Azure Machine Learning classico nelle lezioni 18-19. I relativi curricula Foundry o di
  IA generativa sono estensioni facoltative, non piattaforme sostitutive.
- Non includere nei commit credenziali, configurazioni specifiche dell'account, set di dati generati da un test,
  download di modelli né output di notebook eseguiti.
- Usa solo risorse Azure esplicitamente autorizzate. Scegli l'account, la
  sottoscrizione, l'area e la proprietà delle risorse prima di un test attivo; non
  indebolire l'autenticazione, i criteri o le impostazioni delle risorse condivise per farlo passare.

## Comandi di configurazione

### Configurazione del repository

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Configurazione dell'ambiente Python

Il profilo didattico locale supporta Python 3.12 e 3.13. CI verifica anche la
baseline esatta di CPython 3.13.5; è un riferimento meno recente per la riproducibilità, non una
raccomandazione a evitare le patch di sicurezza successive. Non mescolare i profili delle dipendenze locali e di Azure
ML.

In PowerShell è possibile usare un ambiente senza modificare i criteri di attivazione:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Per le altre shell, segui le istruzioni di attivazione in `INSTALLATION.md`.
I comandi seguenti presuppongono che l'ambiente previsto sia attivo; in caso contrario, usa il percorso
completo dell'interprete. Considera `requirements.in` come specifica delle dipendenze
dirette e `requirements.txt` come profilo risolto. Verifica le modifiche alle dipendenze invece di sostituire le versioni
bloccate con installazioni `latest` senza limiti di versione.

### Configurazione dell'applicazione per i quiz

```bash
# Navigate to quiz app
cd quiz-app

# Restore the checked-in dependency versions
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Run automated quiz checks
npm test

# Run lint checks
npm run lint
```

Usa una versione di Node.js che soddisfi il campo `engines` del progetto. L'URL di sviluppo di Vite
è normalmente `http://localhost:5173`; se la porta è occupata, usa l'indirizzo mostrato
dal server.

### Server di documentazione Docsify

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Configurazione dei progetti di visualizzazione

Per progetti di visualizzazione come meaningful-visualizations (lezione 13):

```powershell
# Navigate to starter or solution folder
cd 3-Data-Visualization\13-meaningful-visualizations\starter

# Restore dependencies
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Lint files
npm run lint
```

La lezione 13 usa deliberatamente la build di compatibilità di Vue per il componente
grafico esistente. Mantieni le versioni di `vue` e `@vue/compat` allineate ed esegui test sul comportamento del grafico
dopo le modifiche alle dipendenze o ai componenti.

## Flusso di lavoro di sviluppo

### Uso dei notebook Jupyter

1. Avvia Jupyter dalla radice del repository: `jupyter notebook`
2. Spostati nella cartella della lezione desiderata
3. Apri i `.ipynb` file per svolgere gli esercizi
4. Segui la directory di lavoro dichiarata nel notebook e i percorsi dei dati di supporto
5. La maggior parte dei notebook usa pandas, numpy e matplotlib: assicurati che siano installati

### Struttura delle lezioni

Ogni lezione contiene in genere:

- `README.md` - Contenuto principale della lezione, con teoria ed esempi
- `notebook.ipynb` - Esercizi pratici con notebook Jupyter
- `assignment.ipynb` oppure `assignment.md` - Esercitazioni
- `solution/` cartella - Notebook e codice delle soluzioni
- `images/` cartella - Materiali visivi di supporto

### Sviluppo dell'applicazione per i quiz

- Applicazione Vue.js 3 con ricaricamento a caldo tramite Vite durante lo sviluppo
- Quiz archiviati in `quiz-app/src/assets/translations/`
- Ogni lingua ha la propria cartella di traduzione (en, fr, es, ecc.)
- La numerazione dei quiz parte da 0 e arriva a 39 (40 quiz in totale)

### Aggiunta di traduzioni

- Le traduzioni vanno nella cartella `translations/` nella radice del repository
- Ogni lingua riproduce la struttura completa delle lezioni in inglese
- La configurazione di Co-op Translator inclusa nel repository si trova in
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, non è un flusso di lavoro attivo.
  Verifica il processo di traduzione dei responsabili della manutenzione prima di rigenerare i contenuti.
- Le modifiche alle traduzioni sono un'attività separata: leggi il file `AGENTS.md`
  di quella lingua e mantieni la struttura generata. Non includerle in un aggiornamento
  limitato all'inglese.

## Istruzioni per i test

### Test dell'applicazione per i quiz

```bash
cd quiz-app

# Run lint checks
npm run lint

# Check quiz catalog, scoring and routing behavior
npm test

# Test build process
npm run build

# Manual testing: Start dev server and verify quiz functionality
npm run serve
```

### Test dei notebook

- Esegui `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` dalla radice del repository; la directory di output deve trovarsi fuori dalla copia di lavoro
- Mantieni aggiornato l'inventario delle risorse in inglese in `scripts/python-assets.json` current
- Mantieni i TODO intenzionali per gli studenti e le eccezioni didattiche definite in modo circoscritto
- Verifica che i file di dati siano accessibili e che gli output vengano generati correttamente
- Verifica che le visualizzazioni vengano renderizzate correttamente
- Esegui `python -m unittest discover -s scripts -p "test_*.py"` per gli esempi introduttivi e le protezioni del runner
- Convalida separatamente i percorsi di R, fogli di calcolo, browser e Azure attivo; vedi `VALIDATION.md`
- Il runner locale dei notebook segnala gli asset dei profili separati come bloccati anziché
  eseguire servizi a pagamento. Il normale esito positivo nell'ambito locale non è un
  superamento dell'intero corso. Usare `--require-all` solo quando tutti i profili richiesti sono
  disponibili.

### Test di fogli di calcolo e database

Eseguire le regressioni degli helper locali per database e fogli di calcolo dalla radice del repository
:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Il secondo comando richiede LibreOffice Calc e Poppler. Ricalcola copie
temporanee di cartelle di lavoro e genera i grafici; se i motori non sono disponibili, i test risultano bloccati,
non superati. Il workflow in inglese esegue questo controllo in un unico profilo Linux e
ne conserva le evidenze. Una procedura guidata dell'interfaccia di Excel è un controllo separato.

La convalida di Cosmos è facoltativa e distinta dal profilo Python locale. Il relativo
helper non crea un account Azure. Verificare prima l'identità selezionata e la
destinazione di test dedicata, usare i privilegi minimi necessari e assegnare esplicitamente
la responsabilità della pulizia. Non eseguire test cloud a pagamento né flussi di accesso al portale dai
normali job delle pull request.

Il job SDK offline installa e verifica entrambi i profili ML e Cosmos, quindi
esegue i test di contratto e isolamento senza autenticazione. Il serving ML dal vivo
usa l'adattatore di scoring della lezione in un ambiente remoto revisionato e con versione;
il profilo SDK locale non è quell'ambiente di serving. Registrare le risposte HTTP valide ed
errate effettivamente ricevute prima della pulizia, non solo le eccezioni lato client.

### Test della documentazione

Dalla radice del repository:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Questi controlli usano l'inventario in inglese, preservano i blocchi di traduzione generati
e verificano le destinazioni e gli ancoraggi locali. I controlli Markdown includono anche la radice
`AGENTS.md`. Non dimostrano che ogni URL esterno o servizio ospitato sia
disponibile. Esaminare il documento renderizzato destinato agli studenti dopo modifiche sostanziali
al layout o ai contenuti.

Usare `npm run test:browser` per il vero/flusso del quiz, non solo una pagina
del browser vuota. La lezione 13 ha test separati per il browser dei grafi. Se opportuno,
usare `PUPPETEER_EXECUTABLE_PATH` oppure
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` per selezionare un browser supportato installato.
Mantenere attiva la sandbox e arrestare solo i processi creati dal test.

### Automazione delle pull request

`.github/workflows/english-curriculum-validation.yml` è il workflow principale di
accettazione multipiattaforma. `.github/workflows/curriculum-build-validation.yml`
e `.github/workflows/codeql.yml` forniscono controlli complementari di compilazione e/sicurezza.
Quando possibile, estendere i job esistenti anziché duplicare controlli costosi.

- Mantenere i normali controlli delle pull request riproducibili, senza privilegi e privi di
  credenziali Azure o di provisioning a pagamento.
- Fissare le versioni delle action di terze parti secondo le prassi già adottate nel repository.
  Non eseguire codice delle pull request con un `pull_request_target`
  token con privilegi.
- Caricare diagnostica utile in caso di errore, senza credenziali né dettagli di configurazione
  privati. Un runtime ignorato o bloccato non equivale a un runtime superato.
- Aggiungere test di regressione direttamente correlati quando si corregge un comportamento. Riportare la
  revisione effettivamente testata, l'ambiente e il risultato del comando.

### Controlli di qualità del codice

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Linee guida di stile del codice

### Python (Notebook Jupyter)

- Seguire le linee guida di stile PEP 8 per il codice Python
- Usare nomi di variabili chiari che descrivano i dati analizzati
- Inserire celle Markdown con spiegazioni prima delle celle di codice
- Mantenere le celle di codice focalizzate su un singolo concetto o operazione
- Usare pandas per la manipolazione dei dati e matplotlib per la visualizzazione
- Schema comune per le importazioni:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Seguire i pattern e le best practice esistenti per i componenti Vue.js 3
- Configurazione ESLint in `quiz-app/eslint.config.js`
- Usare componenti Vue a file singolo (file .vue)
- Mantenere un'architettura basata su componenti
- Eseguire `npm run lint` prima di eseguire il commit delle modifiche

### Documentazione Markdown

- Usare una gerarchia chiara di intestazioni (# ## ### ecc.)
- Includere blocchi di codice con gli identificatori del linguaggio
- Aggiungere testo alternativo alle immagini
- Collegare lezioni e risorse correlate
- Mantenere una lunghezza delle righe ragionevole per facilitarne la lettura
- Definire i nuovi termini tecnici, spiegare perché un esempio è utile e collegarlo
  al concetto precedente. Preferire un linguaggio chiaro e incoraggiante a promesse
  di accuratezza o risultati garantiti.
- Nelle nuove guide didattiche, introdurre le sezioni prima degli elenchi o del codice. Sviluppare gli esempi di codice
  partendo da una base semplice, aggiungendo un'idea alla volta e arrivando a un'operazione
  riutilizzabile; spiegare l'output e gli errori più probabili.
- Preservare gli ancoraggi utili delle intestazioni. Contrassegnare chiaramente pseudocodice e materiale storico
  e mantenere allineate le righe delle tabelle alle definizioni delle colonne.
- Aggiornare `study_guide.md` e `CHANGELOG.md` quando una modifica influisce sul percorso
  o sull'esperienza didattica supportata.

### Organizzazione dei file

- Contenuti delle lezioni in cartelle numerate (01-defining-data-science, ecc.)
- Soluzioni in `solution/` sottocartelle dedicate
- Le traduzioni rispecchiano la struttura inglese nella `translations/` cartella
- Conservare i file di dati in `data/` cartelle specifiche della lezione oppure

## Compilazione e distribuzione

### Distribuzione dell'applicazione dei quiz

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Distribuzione con Azure Static Web Apps

L'app quiz-app può essere distribuita su Azure Static Web Apps:

1. Creare una risorsa Azure Static Web App
2. Collegare il repository GitHub
3. Configurare le impostazioni di compilazione:
   - Percorso dell'app: `quiz-app`
   - Percorso di output: `dist`
4. Configurare separatamente il workflow di hosting e verificare un deep link distribuito

I workflow di convalida non configurano direttamente l'hosting di produzione.
Usare `public/staticwebapp.config.json`; `routes.json` deprecato non è la configurazione
supportata. Il file esistente tracciato `quiz-app/dist` è un'eccezione intenzionale alla regola degli output generati: ricostruirlo dalle modifiche finali al sorgente,
non copiare mai un bundle con hash da un altro branch.
never copy a hashed bundle from another branch.

### Sito della documentazione

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Questo repository non include una configurazione del dev container
- Seguire `INSTALLATION.md` nell'ambiente Codespaces disponibile
- Aprire il repository in un Codespace tramite l'interfaccia di GitHub
- Installare esplicitamente le dipendenze Python e JavaScript fissate

## Linee guida per le pull request

### Prima dell'invio

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Formato del titolo della PR

- Usare titoli chiari e descrittivi
- Formato: `[Component] Brief description`
- Esempi:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Controlli obbligatori

- Assicurarsi che tutto il codice venga eseguito senza errori
- Verificare che i notebook di riferimento e le celle di configurazione degli esercizi dichiarate vengano eseguiti;
  preservare gli esercizi intenzionali e le eccezioni didattiche dichiarate in modo circoscritto
- Verificare che le app Vue.js vengano compilate correttamente
- Verificare che i link della documentazione funzionino
- Testare l'applicazione dei quiz se è stata modificata
- Verificare che le traduzioni generate non correlate/rimangano invariate
- Controllare separatamente i gate pertinenti per R, database, fogli di calcolo, browser e cloud;
  documentare i controlli non disponibili invece di affermare che un'esecuzione locale con esito positivo
  dimostri il corretto funzionamento dell'intero corso

### Linee guida per i contributi

- Seguire lo stile e i pattern del codice esistente
- Aggiungere commenti esplicativi per la logica complessa
- Aggiornare la documentazione pertinente
- Verifica le modifiche in diversi moduli di lezione, se applicabile
- Esamina il file CONTRIBUTING.md

## Note aggiuntive

### Librerie comuni utilizzate

- **pandas**: Manipolazione e analisi dei dati
- **numpy**: Calcolo numerico
- **matplotlib**: Visualizzazione e rappresentazione grafica dei dati
- **seaborn**: Visualizzazione statistica dei dati (alcune lezioni)
- **scikit-learn**: Apprendimento automatico (lezioni avanzate)

### Lavorare con i file di dati

- File di dati che si trovano nella `data/` cartella o nelle directory specifiche delle lezioni
- La maggior parte dei notebook si aspetta di trovare i file di dati in percorsi relativi
- Il formato di dati principale è CSV
- Alcune lezioni usano JSON per esempi di dati non relazionali

### Supporto multilingue

- Oltre 40 traduzioni linguistiche con le indicazioni di Co-op Translator nel repository
- Il file YAML di Co-op Translator è un modello/riferimento in
  `.github/PULL_REQUEST_TEMPLATE/`; non viene eseguito da quella directory
- Traduzioni nella `translations/` cartella con i codici delle lingue
- Traduzioni dei quiz nella `quiz-app/src/assets/translations/`

### Opzioni dell'ambiente di sviluppo

1. **Sviluppo locale**: Installare Python, Jupyter e Node.js localmente
2. **GitHub Codespaces**: Sviluppo ospitato nel browser con la configurazione esplicita del corso
3. **Container personalizzati**: Ambienti gestiti dai contributori; non è disponibile una configurazione Dev Container
4. **Altri ambienti per notebook**: Ambienti facoltativi che richiedono verifiche specifiche delle dipendenze e dell'esecuzione

### Linee guida per i contenuti delle lezioni

- Ogni lezione è autonoma, ma si basa sui concetti precedenti
- I quiz preliminari alle lezioni verificano le conoscenze pregresse
- I quiz al termine delle lezioni consolidano l'apprendimento
- Gli esercizi offrono opportunità di pratica
- Gli schemi illustrati offrono riepiloghi visivi

### Risoluzione dei problemi più comuni

**Problemi con il kernel di Jupyter:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Errori di installazione di npm:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Errori di importazione nei notebook:**

- Verificare che tutte le librerie necessarie siano installate
- Per il profilo del corso locale, usare Python 3.12 o 3.13; Azure ML usa un profilo di dipendenze separato
- Assicurarsi che l'ambiente virtuale sia attivato

**Docsify non si carica:**

- Verificare di eseguire il server dalla directory radice del repository
- Verificare che `index.html` esista
- Assicurarsi di avere un accesso di rete adeguato (porta 3000)

### Considerazioni sulle prestazioni

- Il caricamento di grandi set di dati nei notebook può richiedere tempo
- Il rendering di visualizzazioni complesse può essere lento
- Il server di sviluppo di Vue.js consente il ricaricamento a caldo per iterare rapidamente
- Le build di produzione sono ottimizzate e minificate

### Note sulla sicurezza

- Non eseguire il commit di dati sensibili o credenziali
- Preferire il percorso documentato per l'autenticazione Azure senza chiavi. Non inserire
  identità degli account, credenziali, origini di pacchetti private o stringhe di
  connessione negli esempi, negli screenshot, nei risultati dei notebook o nei report pubblici.
- Le lezioni relative ad Azure potrebbero richiedere le credenziali di un account Azure
- Mantenere aggiornate le dipendenze per applicare le patch di sicurezza

## Contribuire alle traduzioni

- Seguire il processo di traduzione dei responsabili del progetto; non attivare né modificare
  l'automazione delle traduzioni nell'ambito di un aggiornamento limitato ai contenuti in inglese
- Le correzioni manuali per migliorare l'accuratezza delle traduzioni sono benvenute
- Seguire la struttura esistente delle cartelle delle traduzioni
- Aggiornare i link dei quiz includendo il parametro della lingua: `?loc=fr`
- Verificare che le lezioni tradotte vengano visualizzate correttamente

## Risorse correlate

- Programma didattico principale: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Hub degli studenti: https://learn.microsoft.com/training/student-hub/
- Canale Discord dedicato: https://aka.ms/foundry/discord
- Altri programmi didattici Microsoft: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Manutenzione del progetto

- Aggiornamenti regolari per mantenere i contenuti aggiornati
- I contributi della community sono benvenuti
- Problemi tracciati su GitHub
- Le PR sono esaminate dai responsabili del programma didattico
- Revisioni e aggiornamenti mensili dei contenuti

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->