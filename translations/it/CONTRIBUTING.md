# Contribuire a Data Science for Beginners

Grazie per l’interesse dimostrato nel contribuire al curriculum Data Science for Beginners! Accogliamo con piacere i contributi della community.

## Indice

- [Codice di condotta](#code-of-conduct)
- [Come posso contribuire?](#how-can-i-contribute)
- [Per iniziare](#getting-started)
- [Linee guida per i contributi](#contribution-guidelines)
- [Procedura per le pull request](#pull-request-process)
- [Linee guida di stile](#style-guidelines)
- [Accordo di licenza per i contributori](#contributor-license-agreement)

## Codice di condotta

Questo progetto ha adottato il [Codice di condotta Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/).
Per ulteriori informazioni, consulta le [FAQ sul Codice di condotta](https://opensource.microsoft.com/codeofconduct/faq/)
oppure contatta [opencode@microsoft.com](mailto:opencode@microsoft.com) per ulteriori domande o commenti.

## Come posso contribuire?

### Segnalare bug

Per domande sul corso o sulla configurazione, chiedi nel
[canale Discord dedicato](https://aka.ms/foundry/discord).
Per segnalare un bug riproducibile in una lezione o in un esempio, controlla le
[issue](https://github.com/microsoft/Data-Science-For-Beginners/issues) esistenti per evitare duplicati.
Se non sai se il problema sia un bug, chiedi su Discord e descrivi i tentativi che hai fatto.
Quando crei una segnalazione di bug, includi quanti più dettagli possibile:

- **Usa un titolo chiaro e descrittivo**
- **Descrivi i passaggi esatti per riprodurre il problema**
- **Fornisci esempi specifici** (frammenti di codice, screenshot)
- **Descrivi il comportamento osservato e quello che ti aspettavi**
- **Includi i dettagli del tuo ambiente** (sistema operativo, versione di Python, browser)

Non includere credenziali o dati privati nelle segnalazioni o negli screenshot. Segnala eventuali vulnerabilità di
sicurezza in privato, come descritto in [SECURITY.md](SECURITY.md).

### Proporre miglioramenti

Le proposte di miglioramento sono benvenute! Quando proponi un miglioramento:

- **Usa un titolo chiaro e descrittivo**
- **Descrivi nel dettaglio il miglioramento proposto**
- **Spiega perché questo miglioramento sarebbe utile**
- **Se pertinente, indica eventuali funzionalità simili in altri progetti**

### Contribuire alla documentazione

I miglioramenti alla documentazione sono sempre apprezzati:

- **Correggi refusi ed errori grammaticali**
- **Rendi le spiegazioni più chiare**
- **Aggiungi la documentazione mancante**
- **Aggiorna le informazioni non più attuali**
- **Aggiungi esempi o casi d’uso**

### Contribuire al codice

Accogliamo contributi al codice, tra cui:

- **Nuove lezioni o esercizi**
- **Correzioni di bug**
- **Miglioramenti ai notebook esistenti**
- **Nuovi set di dati o esempi**
- **Miglioramenti all’applicazione dei quiz**

## Per iniziare

### Prerequisiti

Prima di contribuire, assicurati di avere:

1. Un account GitHub
2. Git installato sul tuo sistema
3. Python 3.12 o 3.13 e l’ambiente `requirements.txt` principale per le lezioni Python in locale
4. Node.js e npm (per contribuire all’app dei quiz)
5. Familiarità con la struttura del curriculum

Consulta [INSTALLATION.md](INSTALLATION.md) per istruzioni dettagliate sulla configurazione.

### Crea un fork e clonalo

1. **Crea un fork del repository** su GitHub
2. **Clona il tuo fork** in locale:
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Aggiungi il remote upstream**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Crea un branch

Crea un nuovo branch per il tuo lavoro:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Convenzioni per i nomi dei branch:

- `feature/` - Nuove funzionalità o lezioni
- `fix/` - Correzioni di bug
- `docs/` - Modifiche alla documentazione
- `refactor/` - Refactoring del codice

## Linee guida per i contributi

### Per i contenuti delle lezioni

Quando contribuisci a una lezione o ne modifichi una esistente:

1. **Segui la struttura esistente**:
   - README.md con i contenuti della lezione
   - Notebook Jupyter con esercizi
   - Compito (se pertinente)
   - Link ai quiz preliminari e successivi

2. **Includi questi elementi**:
   - Obiettivi di apprendimento chiari
   - Spiegazioni passo passo
   - Esempi di codice commentati
   - Esercizi pratici
   - Link ad altre risorse

3. **Assicurati che i contenuti siano accessibili**:
   - Usa un linguaggio chiaro e semplice
   - Aggiungi testo alternativo alle immagini
   - Includi commenti nel codice
   - Considera diversi stili di apprendimento

### Per i notebook Jupyter

1. **Cancella tutti gli output** prima di eseguire il commit:
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **Includi celle Markdown** con le spiegazioni

3. **Usa una formattazione uniforme**:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. **Verifica completamente il notebook** prima di inviarlo

### Per il codice Python

Segui le linee guida di stile [PEP 8](https://www.python.org/dev/peps/pep-0008/) :

```python
# Good practices
import pandas as pd

def calculate_mean(data):
    """Calculate the mean of a dataset.
    
    Args:
        data (list): List of numerical values
        
    Returns:
        float: Mean of the dataset
    """
    return sum(data) / len(data)
```

### Per i contributi all’app dei quiz

Quando modifichi l’applicazione dei quiz:

1. **Esegui i test in locale**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Esegui il linter**:
   ```bash
   npm run lint
   ```

3. **Verifica che la compilazione vada a buon fine**:
   ```bash
   npm run build
   ```

4. **Segui la guida di stile di Vue.js** e le convenzioni esistenti

### Per le traduzioni

Quando aggiungi o aggiorni traduzioni:

1. Segui la struttura della `translations/` cartella
2. Usa il codice della lingua come nome della cartella (ad es., `fr` per il francese)
3. Mantieni la stessa struttura di file della versione inglese
4. Aggiorna i link dei quiz per includere il parametro della lingua: `?loc=fr`
5. Verifica tutti i link e la formattazione

## Procedura per le pull request

### Prima dell’invio

1. **Aggiorna il tuo branch** con le modifiche più recenti:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Verifica le tue modifiche**:
   - Esegui tutti i notebook modificati
   - Verifica l’app dei quiz, se è stata modificata
   - Controlla che tutti i link funzionino
   - Controlla ortografia e grammatica

3. **Esegui il commit delle modifiche**:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   Scrivi messaggi di commit chiari:
   - Usa il presente ("Add feature" e non "Added feature")
   - Usa l’imperativo ("Move cursor to..." e non "Moves cursor to...")
   - Limita la prima riga a 72 caratteri
   - Fai riferimento a issue e pull request, se pertinente

4. **Esegui il push sul tuo fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

### Creare la pull request

1. Vai al [repository](https://github.com/microsoft/Data-Science-For-Beginners)
2. Fai clic su "Pull requests" → "New pull request"
3. Fai clic su "compare across forks"
4. Seleziona il tuo fork e il branch
5. Fai clic su "Create pull request"

### Formato del titolo della PR

Usa titoli chiari e descrittivi, seguendo questo formato:

```text
[Component] Brief description
```

Esempi:

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### Descrizione della PR

Includi nella descrizione della PR:

- **Cosa**: Quali modifiche hai apportato?
- **Perché**: Perché queste modifiche sono necessarie?
- **Come**: Come hai implementato le modifiche?
- **Test**: Come hai verificato le modifiche?
- **Screenshot**: Includi screenshot per le modifiche visive
- **Issue correlate**: Link alle issue correlate (ad es., "Fixes #123")

### Procedura di revisione

1. **I controlli automatici** verranno eseguiti sulla tua PR
2. **I responsabili del progetto esamineranno** il tuo contributo
3. **Applica i suggerimenti** inviando ulteriori commit
4. Una volta approvata, una persona responsabile del progetto **unirà** la tua PR

### Dopo l’unione della PR

1. Elimina il tuo branch:
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. Aggiorna il tuo fork:
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Linee guida di stile

### Markdown

- Usa livelli di intestazione coerenti
- Inserisci righe vuote tra le sezioni
- Usa blocchi di codice con l’indicazione del linguaggio:
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- Aggiungi testo alternativo alle immagini: `![Alt text](image.png)`
- Mantieni una lunghezza ragionevole delle righe (circa 80-100 caratteri)

### Python

- Segui la guida di stile PEP 8
- Usa nomi di variabili significativi
- Aggiungi docstring alle funzioni
- Includi annotazioni di tipo quando opportuno:
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Segui le convenzioni esistenti per i componenti Vue.js 3
- Usa la configurazione ESLint fornita
- Scrivi componenti modulari e riutilizzabili
- Aggiungi commenti per la logica complessa

### Organizzazione dei file

- Tieni insieme i file correlati
- Usa nomi di file descrittivi
- Segui la struttura delle directory esistente
- Non includere file non necessari nei commit (.DS_Store, .pyc, node_modules, ecc.)

## Accordo di licenza per i contributori

Questo progetto accoglie contributi e suggerimenti. Per la maggior parte dei contributi è necessario
accettare un Contributor License Agreement (CLA) che dichiari di avere il diritto di
e di concederci effettivamente i diritti di usare il tuo contributo. Per i dettagli, visita
https://cla.microsoft.com.

Quando invii una pull request, un bot CLA stabilirà automaticamente se devi
fornire un CLA e contrassegnerà la PR di conseguenza (ad es., con un’etichetta o un commento). Ti basterà seguire le
istruzioni fornite dal bot. Dovrai farlo una sola volta per tutti i repository che utilizzano il nostro CLA.

## Domande?

Per ricevere aiuto sul corso o sulla configurazione, chiedi nel
[canale Discord dedicato](https://aka.ms/foundry/discord).
Consulta [SUPPORT.md](SUPPORT.md) per le guide alla configurazione e le
istruzioni per segnalare bug riproducibili o richiedere funzionalità.

## Grazie!

I tuoi contributi migliorano questo curriculum per tutti. Grazie per aver dedicato del tempo a contribuire!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->