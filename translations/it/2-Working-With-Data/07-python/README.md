# Lavorare con i Dati: Python e la Libreria Pandas

| ![ Sketchnote di [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/it/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Lavorare con Python - _Sketchnote di [@nitya](https://twitter.com/nitya)_                 |

[![Video introduttivo](../../../../translated_images/it/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Mentre i database offrono modi molto efficienti per memorizzare i dati e interrogarli usando linguaggi di query, il modo più flessibile di elaborare i dati è scrivere il proprio programma per manipolare i dati. In molti casi, effettuare una query su un database sarebbe un modo più efficace. Tuttavia, in alcuni casi, quando è necessaria un’elaborazione dei dati più complessa, non può essere fatta facilmente con SQL.
L’elaborazione dei dati può essere programmata in qualsiasi linguaggio di programmazione, ma ci sono alcuni linguaggi che sono di livello più alto rispetto al lavoro con i dati. Gli scienziati dei dati tipicamente preferiscono uno dei seguenti linguaggi:

* **[Python](https://www.python.org/)**, un linguaggio di programmazione general-purpose, spesso considerato una delle migliori opzioni per i principianti grazie alla sua semplicità. Python dispone di molte librerie aggiuntive che possono aiutarti a risolvere numerosi problemi pratici, come estrarre i tuoi dati da un archivio ZIP o convertire un'immagine in scala di grigi. Oltre che per la data science, Python viene spesso utilizzato anche per lo sviluppo web. 
* **[R](https://www.r-project.org/)** è un linguaggio e un ambiente di programmazione progettato per il calcolo statistico e la grafica. Il suo repository di pacchetti CRAN offre molti strumenti per l'analisi.
* **[Julia](https://julialang.org/)** è un linguaggio general-purpose progettato per il calcolo numerico ad alte prestazioni. Le prestazioni dipendono dall'implementazione e dal carico di lavoro, non solo dal linguaggio.

In questa lezione, ci concentreremo sull’uso di Python per semplici elaborazioni di dati. Presumiamo una conoscenza di base del linguaggio. Se vuoi un tour più approfondito di Python, puoi fare riferimento a una delle seguenti risorse:

* [Impara Python in modo divertente con Turtle Graphics e Frattali](https://github.com/shwars/pycourse) - Corso rapido introduttivo su GitHub alla programmazione Python
* [Fai i tuoi primi passi con Python](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Percorso di apprendimento su [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

I dati possono presentarsi in molte forme. In questa lezione considereremo tre forme di dati - **dati tabellari**, **testo** e **immagini**.

Ci concentreremo su alcuni esempi di elaborazione dati, invece di fornire una panoramica completa di tutte le librerie correlate. Questo ti permetterà di capire l’idea principale di ciò che è possibile, e ti lascerà con la comprensione di dove trovare soluzioni ai tuoi problemi quando ne avrai bisogno.

> **Consiglio più utile**. Quando devi eseguire una certa operazione sui dati che non sai come fare, prova a cercarla su internet. [Stackoverflow](https://stackoverflow.com/) solitamente contiene molti esempi di codice utile in Python per molti compiti tipici.



## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Obiettivi di apprendimento e prerequisiti

Allineerai le Series per indice, filtrerai e raggrupperai i DataFrame, gestirai conteggi indicizzati nel tempo ed estrarrai semplici co-occorrenze di termini. Python di base e i requisiti nella directory principale sono prerequisiti. Esegui i notebook dalla directory di questa lezione; usa gli input storici/sintetici locali prima di provare dati esterni facoltativi.

## Dati Tabellari e Dataframe

Hai già incontrato dati tabellari quando abbiamo parlato di database relazionali. Quando hai molti dati, contenuti in molte tabelle diverse collegate, ha sicuramente senso usare SQL per lavorarci. Tuttavia, ci sono molti casi in cui abbiamo una tabella di dati e abbiamo bisogno di ottenere qualche **comprensione** o **intuizione** su questi dati, come la distribuzione, la correlazione tra valori, ecc. In data science, ci sono molti casi in cui dobbiamo effettuare alcune trasformazioni dei dati originali, seguiti da visualizzazioni. Entrambi questi passaggi possono essere facilmente fatti usando Python.

Ci sono due librerie molto utili in Python che possono aiutarti a gestire i dati tabellari:

* **[Pandas](https://pandas.pydata.org/)** ti permette di manipolare i cosiddetti **DataFrame**, che sono analoghi alle tabelle relazionali. Puoi avere colonne nominate e eseguire diverse operazioni su righe, colonne e dataframe in generale.
* **[Numpy](https://numpy.org/)** è una libreria per lavorare con **tensori**, cioè **array** multidimensionali. L’array contiene valori dello stesso tipo sottostante, ed è più semplice del dataframe, ma offre più operazioni matematiche e crea meno overhead.

Ci sono anche un paio di altre librerie di cui dovresti sapere:

* **[Matplotlib](https://matplotlib.org/)** è una libreria usata per la visualizzazione dei dati e la creazione di grafici
* **[SciPy](https://www.scipy.org/)** è una libreria con alcune funzioni scientifiche aggiuntive. Ci siamo già imbattuti in questa libreria parlando di probabilità e statistica

Ecco un pezzo di codice che tipicamente useresti per importare queste librerie all’inizio del tuo programma Python:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas è incentrato su pochi concetti base.

### Serie

**Series** è una sequenza di valori, simile a una lista o a un array numpy. La differenza principale è che le series hanno anche un **indice** e quando operiamo sulle series (ad esempio, aggiungendole), l’indice viene preso in considerazione. L’indice può essere semplice come il numero intero di riga (è l’indice usato di default quando si crea una serie da una lista o array), oppure può avere una struttura complessa, come un intervallo di date.

> **Nota**: C’è un codice introduttivo di Pandas nel notebook allegato [`notebook.ipynb`](notebook.ipynb). Qui accenniamo solo alcuni esempi e sei sicuramente invitato a consultare il notebook completo.

Considera un esempio: vogliamo analizzare le vendite del nostro negozio di gelati. Generiamo una serie di numeri di vendite (numero di articoli venduti ogni giorno) per un certo periodo di tempo:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Grafico Serie Temporali](../../../../translated_images/it/timeseries-1.80de678ab1cf727e.webp)

Ora supponiamo che ogni settimana organizziamo una festa per amici, e portiamo 10 confezioni extra di gelati per la festa. Possiamo creare un’altra serie, indicizzata per settimana, per dimostrarlo:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Quando sommiamo due series insieme, otteniamo il numero totale:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Grafico Serie Temporali](../../../../translated_images/it/timeseries-2.aae51d575c55181c.webp)

> **Nota** che `items_sold + additional_items` produrrebbe `NaN` (*Non è un numero*) nelle date mancanti in `additional_items`. pandas allinea le due Series in base alle etichette delle date. In questo caso `fill_value=0` è appropriato perché l’assenza di una voce settimanale significa zero confezioni aggiuntive, non un numero di vendite sconosciuto.

Con le serie temporali possiamo anche **riesaminare** la serie con intervalli di tempo diversi. Per esempio, supponiamo di voler calcolare il volume medio di vendite mensilmente. Possiamo usare il seguente codice:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Medie Serie Temporali Mensili](../../../../translated_images/it/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

Un DataFrame è essenzialmente una collezione di series con lo stesso indice. Possiamo combinare varie series in un unico DataFrame:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Questo creerà una tabella orizzontale come questa:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

Possiamo anche usare series come colonne, e specificare i nomi delle colonne usando un dizionario:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Questo ci darà una tabella come questa:

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | I      |
| 1   | 2   | like   |
| 2   | 3   | to     |
| 3   | 4   | use    |
| 4   | 5   | Python |
| 5   | 6   | and    |
| 6   | 7   | Pandas |
| 7   | 8   | very   |
| 8   | 9   | much   |

**Nota** che possiamo ottenere anche questo layout di tabella trasponendo la tabella precedente, per esempio scrivendo

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Qui `.T` significa l’operazione di trasposizione del DataFrame, cioè scambiare righe e colonne, e l’operazione `rename` ci permette di rinominare le colonne per corrispondere all’esempio precedente.

Ecco alcune tra le operazioni più importanti che possiamo eseguire sui DataFrame:

**Selezione di colonne**. Possiamo selezionare singole colonne scrivendo `df['A']` - questa operazione restituisce una Series. Possiamo anche selezionare un sottoinsieme di colonne in un altro DataFrame scrivendo `df[['B','A']]` - questo restituisce un altro DataFrame.

**Filtrare** solo certe righe in base a criteri. Per esempio, per lasciare solo le righe con colonna `A` maggiore di 5, possiamo scrivere `df[df['A']>5]`.

> **Nota**: Il modo in cui funziona il filtraggio è il seguente. L’espressione `df['A']<5` restituisce una series booleana, che indica se l’espressione è `True` o `False` per ogni elemento della series originale `df['A']`. Quando la series booleana è usata come indice, restituisce un sottoinsieme di righe nel DataFrame. Perciò non è possibile usare arbitrarie espressioni booleane Python, ad esempio scrivere `df[df['A']>5 and df['A']<7]` sarebbe sbagliato. Invece, dovresti usare l’operazione speciale `&` sulle series booleane, scrivendo `df[(df['A']>5) & (df['A']<7)]` (*le parentesi sono importanti qui*).

**Creare nuove colonne calcolabili**. Possiamo facilmente creare nuove colonne calcolabili per il nostro DataFrame usando espressioni intuitive come questa:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Questo esempio calcola la divergenza di A dal suo valore medio. Ciò che succede effettivamente è che stiamo calcolando una series, e poi assegnando questa series a sinistra, creando un’altra colonna. Perciò non possiamo usare operazioni incompatibili con le series, per esempio, il codice qui sotto è sbagliato:

```python
# Codice errato -> df['ADescr'] = "Low" se df['A'] < 5 altrimenti "Hi"
df['LenB'] = len(df['B']) # <- Risultato errato
``` 

Questo ultimo esempio, pur essendo sintatticamente corretto, dà un risultato sbagliato, perché assegna la lunghezza della series `B` a tutti i valori nella colonna, e non la lunghezza degli elementi individuali come volevamo.

Se dobbiamo calcolare espressioni complesse come questa, possiamo usare la funzione `apply`. L’ultimo esempio può essere scritto come segue:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# o
df['LenB'] = df['B'].apply(len)
```

Dopo le operazioni sopra, otterremo il seguente DataFrame:

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | I      | -4.0 | 1    |
| 1   | 2   | like   | -3.0 | 4    |
| 2   | 3   | to     | -2.0 | 2    |
| 3   | 4   | use    | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | and    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | very   | 3.0  | 4    |
| 8   | 9   | much   | 4.0  | 4    |

**Selezionare righe in base ai numeri** può essere fatto usando la struttura `iloc`. Per esempio, per selezionare le prime 5 righe del DataFrame:

```python
df.iloc[:5]
```

**Raggruppare** è spesso usato per ottenere un risultato simile alle *pivot table* in Excel. Supponiamo di voler calcolare il valore medio della colonna `A` per ogni valore dato di `LenB`. Allora possiamo raggruppare il nostro DataFrame per `LenB` e chiamare `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Se abbiamo bisogno di calcolare la media e il numero di elementi nel gruppo, possiamo usare una funzione più complessa `aggregate`:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Questo ci dà la seguente tabella:

| LenB | Count | Media    |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Ottenere Dati

Abbiamo visto come costruire Series e DataFrame a partire da oggetti Python. I dati possono provenire anche da un file CSV. Dalla directory di questa lezione, carica il dataset honey incluso con:

```python
df = pd.read_csv('../../data/honey.csv')
```

Vedremo altri esempi di caricamento di dati, inclusi quelli presi da siti web esterni, nella sezione "Challenge"


### Stampa e Grafici

Un Data Scientist deve spesso esplorare i dati, quindi è importante poterli visualizzare. Quando il DataFrame è grande, molte volte vogliamo solo assicurarci di fare tutto correttamente stampando le prime righe. Questo si può fare chiamando `df.head()`. Se lo esegui da Jupyter Notebook, il DataFrame verrà stampato in una bella forma tabellare.

Abbiamo anche visto l’uso della funzione `plot` per visualizzare alcune colonne. Mentre `plot` è molto utile per molti compiti e supporta diversi tipi di grafici tramite il parametro `kind=`, puoi sempre usare la libreria `matplotlib` grezza per tracciare qualcosa di più complesso. Tratteremo la visualizzazione dei dati in dettaglio in lezioni di corso separate.

Questa panoramica copre i concetti più importanti di Pandas, tuttavia la libreria è molto ricca e non c’è limite a ciò che puoi fare con essa! Applichiamo ora queste conoscenze per risolvere un problema specifico.

## 🚀 Challenge 1: Analisi della diffusione del COVID

Per prima cosa, esplora **i casi storici di COVID-19 segnalati**, utilizzando l'istantanea di Johns Hopkins CSSE inclusa nel pacchetto, che copre **dal 22 gennaio al 15 giugno 2020**. Il [repository upstream](https://github.com/CSSEGISandData/COVID-19) ha interrotto gli aggiornamenti quotidiani il 10 marzo 2023. Si tratta di conteggi segnalati, non del totale delle infezioni né di dati di sorveglianza aggiornati. Il notebook stampa il proprio intervallo di date e legge la tabella locale della popolazione, quindi l'analisi predefinita funziona offline.

Poiché vogliamo mostrare come gestire i dati, ti invitiamo ad aprire [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) e leggerlo dall'inizio alla fine. Puoi anche eseguire le celle e provare le sfide che abbiamo lasciato alla fine.

![Diffusione COVID](../../../../translated_images/it/covidspread.f3d131c4f1d260ab.webp)

> Se non sai come eseguire codice in Jupyter Notebook, dai un'occhiata a [questo articolo](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Lavorare con dati non strutturati

Sebbene i dati molto spesso arrivino in forma tabellare, in alcuni casi dobbiamo gestire dati meno strutturati, per esempio testo o immagini. In questo caso, per applicare le tecniche di elaborazione dati viste sopra, dobbiamo in qualche modo **estrarre** dati strutturati. Ecco alcuni esempi:

* Estrazione di parole chiave dal testo e analisi della frequenza con cui compaiono
* Utilizzo di reti neurali per estrarre informazioni sugli oggetti presenti nell'immagine
* Estrazione delle dimensioni dell'immagine o delle etichette degli oggetti, verificando autorizzazioni e incertezza

## 🚀 Challenge 2: Analisi dei documenti COVID

Esercitati nell’elaborazione del testo usando otto **abstract inventati** incorporati nel notebook. Questo piccolo insieme di dati di prova, con licenza del repository, rende l’esercizio predefinito riproducibile senza dover scaricare grandi quantità di dati. Non è un corpus biomedico reale e non può supportare raccomandazioni terapeutiche.

Il percorso opzionale con dati reali utilizza il [dataset CORD-19](https://github.com/allenai/cord19). La sua pubblicazione finale è avvenuta il **2 giugno 2022**, con oltre un milione di articoli indicizzati secondo i suoi curatori. Ottieni `metadata.csv` dalle istruzioni ufficiali per il rilascio o da Kaggle (potrebbe essere necessaria la registrazione), esamina le licenze del dataset e dei singoli articoli e imposta `CORD19_METADATA` su un percorso locale a un file CSV. Registra l'URL della fonte, la data di rilascio, la dimensione in byte e il digest SHA-256. L'archivio completo finale è indicato come **18.7 GB**; evita di scaricare i testi integrali solo per ottenere i metadati. Non viene avviato automaticamente alcun download esterno.

Entrambi i percorsi richiedono `abstract` e `publish_time` colonne. Gli abstract mancanti diventano testo vuoto; le date non analizzabili vengono segnalate ed escluse dalle analisi per data, non da tutti i conteggi dei termini. Il notebook conta le menzioni di parole intere e produce una **matrice di co-occorrenza non negativa 11 × 7**. La co-menzione non dimostra che un farmaco tratti una condizione; contano la negazione, il bias di pubblicazione e i volumi di pubblicazione variabili. I conteggi di gennaio non vengono cancellati per rendere più uniformi i grafici.

Apri [`notebook-papers.ipynb`](notebook-papers.ipynb) e leggilo dall'inizio alla fine. Puoi anche eseguire le celle e provare le sfide che abbiamo lasciato alla fine.

![Trattamento Medico COVID](../../../../translated_images/it/covidtreat.b2ba59f57ca45fbc.webp)

## Elaborazione di dati di immagini

Recentemente sono stati sviluppati modelli AI molto potenti che ci permettono di comprendere le immagini. Ci sono molti compiti che possono essere risolti usando reti neurali pre-addestrate o servizi cloud. Alcuni esempi includono:

* **Classificazione delle immagini** assegna un'immagine a una categoria predefinita.
* **Rilevamento degli oggetti** localizza gli oggetti e ne predice le categorie.
* **Rilevamento dei volti** individua i volti; è diverso dall'identificazione di una persona e non determina la sua emozione, identità di genere o età.

Questi sono concetti facoltativi, non un requisito per predisporre un servizio cloud. Le [lezioni di computer vision di AI for Beginners](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) forniscono un percorso concettuale complementare. Questo corso mantiene la data science classica e Azure Machine Learning per i successivi esercizi sul cloud.

**Nota di servizio (verificata a dicembre 2026):** La Face API, la cui [documentazione degli attributi](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) afferma che le funzionalità relative alle emozioni e al genere sono state ritirate e quelle relative all'età sono limitate. Non seguire workshop precedenti che promettono inferenze senza restrizioni. Consulta la [panoramica attuale](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) e [normativa sull'accesso limitato](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) prima di prendere in considerazione un servizio biometrico. Le funzionalità di riconoscimento sono soggette a requisiti di idoneità e approvazione. Ottieni il consenso appropriato, riduci al minimo la conservazione dei dati ed evita di dedurre gli stati interiori delle persone dal loro aspetto.

## Conclusione

Che tu abbia dati strutturati o non strutturati, usando Python puoi eseguire tutti i passaggi relativi all'elaborazione e alla comprensione dei dati. Probabilmente è il modo più flessibile di processare dati, ed è per questo che la maggior parte dei data scientist usa Python come strumento primario. Imparare Python a fondo è probabilmente una buona idea se sei serio nel tuo percorso in data science!

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Revisione e studio autonomo

**Libri**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Risorse online**

* Ufficiale [10 minuti per Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) tutorial
* [Documentazione sulla visualizzazione di Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [ML per principianti: preparazione dei dati per la regressione](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) collega queste tabelle e questi grafici alla previsione classica; è materiale supplementare, non sostituisce questa lezione.

### Configurazione e risultati di riferimento

Consulta la [guida di installazione](../../INSTALLATION.md) principale e i requisiti, quindi esegui i notebook Python da questa directory della lezione. Nessun notebook installa pacchetti. L’esempio di raggruppamento di base seleziona esplicitamente le colonne numeriche `A` e `DivA` colonne esplicitamente; i conteggi dei gruppi sommano a nove. `ME` è la frequenza di ricampionamento di fine mese. I percorsi COVID e synthetic-papers non richiedono una connessione di rete.

Il [notebook R](R/notebook.ipynb) utilizza un kernel R e i `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, e `repr` pacchetti. Avvialo da `R`; utilizza dati generati e non viene convalidato da un'esecuzione Python. Installa le dipendenze R al di fuori del notebook seguendo le istruzioni del tuo ambiente R.

Con `Rscript` e quei sei pacchetti già disponibili, esegui il controllo di convalida senza installazione dalla directory principale del repository:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Il runner usa solo la libreria standard di Python per estrarre ogni cella di codice R senza modificarla, quindi invoca `Rscript --vanilla` con la directory di questo notebook `R` come directory di lavoro. Controlla le date degli anni bisestili, 52 aggiunte di domenica, la gestione dei valori mancanti, le medie mensili, le medie dei gruppi/conteggi e cinque grafici PDF di una pagina. Le espressioni ggplot visibili vengono stampate esplicitamente, riproducendo il comportamento di visualizzazione del notebook. Non completa mai gli esercizi, installa pacchetti né modifica il notebook.

Gli artefatti vengono archiviati in una directory univoca all'interno di `2-Working-With-Data/tests/artifacts`; usa `--output-dir <directory>` per scegliere un'altra directory radice per gli artefatti. La mancanza di R o dei pacchetti segnala **BLOCCATO** con uno stato diverso da zero, non come esito positivo. L'esecuzione ha un timeout di 180 secondi. I test strutturali possono essere eseguiti senza R usando `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, ma **non** dimostrano che gli esempi R vengono eseguiti.

**Imparare Python**

* [Impara Python in modo divertente con Turtle Graphics e Frattali](https://github.com/shwars/pycourse)
* [Fai i tuoi primi passi con Python](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Percorso di apprendimento su [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Compito

[Esegui uno studio dati più dettagliato per le sfide sopra](assignment.md)

## Crediti

Questa lezione è stata scritta con ♥️ da [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->