# Guida all'uso

Questa guida fornisce esempi e flussi di lavoro comuni per utilizzare il curriculum Data Science for Beginners.

## Indice

- [Come usare questo curriculum](#how-to-use-this-curriculum)
- [Lavorare con le lezioni](#working-with-lessons)
- [Lavorare con i notebook Jupyter](#working-with-jupyter-notebooks)
- [Usare l'applicazione dei quiz](#using-the-quiz-application)
- [Flussi di lavoro comuni](#common-workflows)
- [Suggerimenti per chi studia da autodidatta](#tips-for-self-learners)
- [Suggerimenti per gli insegnanti](#tips-for-teachers)

## Come usare questo curriculum

Questo curriculum è stato progettato per essere flessibile e può essere utilizzato in vari modi:

- **Apprendimento autonomo**: Segui le lezioni in autonomia, al tuo ritmo
- **Insegnamento in classe**: Usalo come corso strutturato con istruzione guidata
- **Gruppi di studio**: Impara insieme ai tuoi compagni
- **Formato workshop**: Sessioni di apprendimento intensive e di breve durata

## Lavorare con le lezioni

Ogni lezione segue una struttura coerente per massimizzare l'apprendimento:

### Struttura della lezione

1. **Quiz preliminare**: Verifica le tue conoscenze attuali
2. **Appunti illustrati** (Facoltativo): riepilogo visivo dei concetti chiave
3. **Video** (Facoltativo): contenuti video supplementari
4. **Lezione scritta**: Concetti fondamentali e spiegazioni
5. **Notebook Jupyter**: Esercizi pratici di programmazione
6. **Compito**: Metti in pratica ciò che hai imparato
7. **Quiz finale**: Consolida la tua comprensione

### Esempio di flusso di lavoro per una lezione

```bash
# 1. Navigate to the lesson directory
cd 1-Introduction/01-defining-data-science

# 2. Read the README.md
# Open README.md in your browser or editor

# 3. Take the pre-lesson quiz
# Click the quiz link in the README

# 4. Open the Jupyter notebook (if available)
jupyter lab

# 5. Complete the exercises in the notebook

# 6. Work on the assignment

# 7. Take the post-lesson quiz
```

## Lavorare con i notebook Jupyter

### Avviare Jupyter

```bash
# Activate your virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate  # On Windows

# Start Jupyter from the repository root
jupyter lab
```

### Eseguire le celle del notebook

1. **Esegui una cella**: Premi `Shift + Enter` oppure fai clic sul pulsante "Run"
2. **Esegui tutte le celle**: In JupyterLab, seleziona "Run" → "Run All Cells"
3. **Riavvia il kernel**: Seleziona "Kernel" → "Restart" se riscontri problemi

### Esempio: lavorare con i dati in un notebook

```python
# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Run this example from the repository root.
df = pd.read_csv('data/birds.csv')

# Explore the data
df.head()
df.info()
df.describe()

# Create a visualization
plt.figure(figsize=(10, 6))
df['Category'].value_counts().head(10).sort_values().plot.barh()
plt.title('Ten Most Common Bird Categories in the Dataset')
plt.xlabel('Number of species')
plt.ylabel('Category')
plt.tight_layout()
plt.show()
```

### Salvare il lavoro

- Jupyter salva automaticamente a intervalli regolari
- Salva manualmente: premi `Ctrl + S` (oppure `Cmd + S` su macOS)
- I tuoi progressi vengono salvati nel `.ipynb` file

## Usare l'applicazione dei quiz

### Eseguire l'app dei quiz in locale

```bash
# Navigate to quiz app directory
cd quiz-app

# Start the development server
npm run serve

# Open the address printed by Vite, normally http://localhost:5173
```

### Svolgere i quiz

1. I quiz preliminari sono collegati all'inizio di ogni lezione
2. I quiz finali sono collegati alla fine di ogni lezione
3. Ogni quiz contiene 3 domande
4. I quiz sono pensati per consolidare l'apprendimento, non per verificare ogni dettaglio

### Numerazione dei quiz

- I quiz sono numerati da 0 a 39 (40 quiz in totale)
- Ogni lezione ha in genere un quiz preliminare e uno finale
- Gli URL dei quiz includono il numero del quiz: `https://ff-quizzes.netlify.app/en/ds/quiz/0`

## Flussi di lavoro comuni

### Flusso di lavoro 1: percorso per principianti assoluti

```bash
# 1. Set up your environment (see INSTALLATION.md)

# 2. Start with Lesson 1
cd 1-Introduction/01-defining-data-science

# 3. For each lesson:
#    - Take pre-lesson quiz
#    - Read the lesson content
#    - Work through the notebook
#    - Complete the assignment
#    - Take post-lesson quiz

# 4. Progress through all 20 lessons sequentially
```

### Flusso di lavoro 2: apprendimento per argomento

Se ti interessa un argomento specifico:

```bash
# Example: Focus on Data Visualization
cd 3-Data-Visualization

# Explore lessons 9-13:
# - Lesson 9: Visualizing Quantities
# - Lesson 10: Visualizing Distributions
# - Lesson 11: Visualizing Proportions
# - Lesson 12: Visualizing Relationships
# - Lesson 13: Meaningful Visualizations
```

### Flusso di lavoro 3: apprendimento basato su progetti

```bash
# 1. Review the Data Science Lifecycle lessons (14-16)
cd 4-Data-Science-Lifecycle

# 2. Work through a real-world example (Lesson 20)
cd ../6-Data-Science-In-Wild/20-Real-World-Examples

# 3. Apply concepts to your own project
```

### Flusso di lavoro 4: data science basata sul cloud

```bash
# Learn about cloud data science (Lessons 17-19)
cd 5-Data-Science-In-Cloud

# 17: Introduction to Cloud Data Science
# 18: Low-Code ML Tools
# 19: Azure Machine Learning SDK v2
```

Questo percorso utilizza l'apprendimento automatico classico in Azure ML Studio e Azure ML
SDK v2. L'IA generativa è un argomento separato e facoltativo: usa
[IA generativa per principianti](https://github.com/microsoft/generative-ai-for-beginners)
per un'introduzione all'IA generativa e a Microsoft Foundry. Non è un
prerequisito per completare queste lezioni.

## Suggerimenti per chi studia da autodidatta

### Organizzati

```bash
# Create a learning journal
mkdir my-learning-journal

# For each lesson, create notes
echo "# Lesson 1 Notes" > my-learning-journal/lesson-01-notes.md
```

### Esercitati regolarmente

- Dedica del tempo specifico ogni giorno o ogni settimana
- Completa almeno una lezione a settimana
- Ripassa periodicamente le lezioni precedenti

### Partecipa alla community

- Unisciti al [canale Discord dedicato](https://aka.ms/foundry/discord)
- Condividi i tuoi progressi e fai domande

### Crea i tuoi progetti

Dopo aver completato le lezioni, applica i concetti a progetti personali:

```python
# Example: Analyze your own dataset
import pandas as pd

# Load your own data
my_data = pd.read_csv('my-project/data.csv')

# Apply techniques learned
# - Data cleaning (Lesson 8)
# - Exploratory data analysis (Lesson 7)
# - Visualization (Lessons 9-13)
# - Analysis (Lesson 15)
```

## Suggerimenti per gli insegnanti

### Preparazione della classe

1. Consulta [for-teachers.md](for-teachers.md) per indicazioni dettagliate
2. Scegli un ambiente condiviso, come Codespaces, e uno strumento supportato per la gestione dei compiti. GitHub Classroom è stato ritirato nell'agosto 2026; consulta [for-teachers.md](for-teachers.md).
3. Definisci un canale di comunicazione (Discord, Slack o Teams)

### Pianificazione delle lezioni

**Programma consigliato di 10 settimane:**

- **Settimane 1-2**: Introduzione (Lezioni 1-4)
- **Settimane 3-4**: Lavorare con i dati (Lezioni 5-8)
- **Settimane 5-6**: Visualizzazione dei dati (Lezioni 9-13)
- **Settimane 7-8**: Ciclo di vita della data science (Lezioni 14-16)
- **Settimana 9**: Data science nel cloud (Lezioni 17-19)
- **Settimana 10**: Applicazioni nel mondo reale e progetti finali (Lezione 20)

### Eseguire Docsify per l'accesso offline

```bash
# Serve documentation locally for classroom use
docsify serve

# Students can access at localhost:3000
# CDN assets, videos, external datasets and cloud services still need internet.
```

### Valutazione dei compiti

- Controlla i notebook degli studenti per verificare il completamento degli esercizi
- Verifica la comprensione attraverso i punteggi dei quiz
- Valuta i progetti finali utilizzando i principi del ciclo di vita della data science

### Creare i compiti

```python
# Example custom assignment template
"""
Assignment: [Topic]

Objective: [Learning goal]

Dataset: [Provide or have students find one]

Tasks:
1. Load and explore the dataset
2. Clean and prepare the data
3. Create at least 3 visualizations
4. Perform analysis
5. Communicate findings

Deliverables:
- Jupyter notebook with code and explanations
- Written summary of findings
"""
```

## Lavorare offline

### Scaricare le risorse

I set di dati locali inclusi e le librerie Python installate possono essere utilizzati senza una connessione di rete. Il sito della documentazione carica comunque risorse CDN, mentre i notebook remoti, i video, i quiz ospitati altrove e gli esercizi Azure hanno requisiti di rete distinti. Prima di dare per scontato che una copia clonata includa tutte le risorse, verifica in anticipo offline le attività didattiche che intendi svolgere.

```bash
# Clone the entire repository
git clone https://github.com/microsoft/Data-Science-For-Beginners.git

# Download datasets in advance
# Most datasets are included in the repository
```

### Eseguire la documentazione in locale

```bash
# Serve with Docsify
docsify serve

# Access at localhost:3000
```

### Eseguire l'app dei quiz in locale

```bash
cd quiz-app
npm run serve
```

## Accedere ai contenuti tradotti

Le traduzioni sono disponibili in oltre 40 lingue:

```bash
# Access translated lessons
cd translations/fr  # French
cd translations/es  # Spanish
cd translations/de  # German
# ... and many more
```

Ogni traduzione mantiene la stessa struttura della versione inglese.

## Risorse aggiuntive

### Prosegui con i curriculum Microsoft

- [Apprendimento automatico per principianti](https://github.com/microsoft/ML-For-Beginners): approfondisci la regressione classica, la classificazione, il clustering e la valutazione dei modelli dopo le lezioni sulla preparazione dei dati.
- [IA per principianti](https://github.com/microsoft/AI-For-Beginners): esplora le reti neurali, la visione artificiale e l'elaborazione del linguaggio dopo aver compreso il flusso di lavoro fondamentale dei dati.
- [Sviluppo web per principianti](https://github.com/microsoft/Web-Dev-For-Beginners): acquisisci competenze HTML, CSS e JavaScript prima di ampliare la visualizzazione interattiva della lezione 13.

Sono passaggi successivi facoltativi, non prerequisiti per tutte le lezioni. Il percorso cloud di questo corso continua a utilizzare **Azure Machine Learning** per l'apprendimento automatico classico su dati tabellari, con i flussi di lavoro aggiornati di Studio e SDK v2; non passa a un'altra piattaforma di IA.

### Continua a imparare

- [Microsoft Learn](https://docs.microsoft.com/learn/) - Percorsi di apprendimento aggiuntivi
- [Hub per gli studenti](https://docs.microsoft.com/learn/student-hub) - Risorse per gli studenti
- [Microsoft Foundry](https://aka.ms/foundry/forum) - Forum facoltativo della community IA, separato dal percorso di questo corso su Azure ML classico

### Curriculum correlati

- [IA per principianti](https://aka.ms/ai-beginners)
- [ML per principianti](https://aka.ms/ml-beginners)
- [Sviluppo web per principianti](https://aka.ms/webdev-beginners)
- [IA generativa per principianti](https://aka.ms/genai-beginners)

## Ottenere assistenza

- Consulta [TROUBLESHOOTING.md](TROUBLESHOOTING.md) per i problemi più comuni
- Cerca [Issue di GitHub](https://github.com/microsoft/Data-Science-For-Beginners/issues)
- Unisciti al nostro [Discord](https://aka.ms/ds4beginners/discord)
- Consulta [CONTRIBUTING.md](CONTRIBUTING.md) per segnalare problemi o contribuire

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->