# Lavorare con i dati: preparazione dei datiion

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/it/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Preparazione dei dati - _Disegno di [@nitya](https://twitter.com/nitya)_ |

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/14)



A seconda della fonte, i dati grezzi possono contenere alcune incongruenze che creano difficoltà nell'analisi e nella modellazione. In altre parole, questi dati possono essere classificati come «sporchi» e dovranno essere ripuliti. Questa lezione si concentra sulle tecniche per pulire e trasformare i dati, affrontando i problemi causati da dati mancanti, imprecisi o incompleti. Gli argomenti trattati in questa lezione utilizzano Python e la libreria Pandas e saranno [illustrati nel notebook](notebook.ipynb) in questa directory.

Usa i requisiti Python della directory principale ed esegui il codice dalla directory di questa lezione. Il notebook genera intenzionalmente un errore `TypeError` quando si somma un array contenente `None`; leggi la spiegazione, quindi prosegui con la cella successiva. Questa singola cella è contrassegnata `raises-exception` per una convalida limitata. Le celle di esercitazione contenenti solo commenti e l'ultimo TODO sono attività per gli studenti, non soluzioni già completate.

Assegna esplicitamente le colonne compilate, ad esempio `df['age'] = df['age'].fillna(df['age'].median())`. Non usare `df['age'].fillna(..., inplace=True)`: modificare una Series selezionata non aggiorna in modo affidabile l'oggetto padre, soprattutto con Copy-on-Write di pandas. Il riempimento in avanti e/all'indietro utilizza `.ffill()` e `.bfill()`; usalo solo quando l'ordine delle righe ha una relazione significativa.

Per i quasi duplicati, `.str.strip()` rimuove solo gli spazi alle estremità; `.str.replace(r'\s+', ' ', regex=True).str.strip()` elimina anche gli spazi ripetuti all'interno. I nomi corrispondenti sono candidati da esaminare, **non identificativi univoci delle persone**. Il notebook segnala i candidati e conserva gli ID distinti e i record degli acquisti, invece di eliminare persone senza avvisare.

## Obiettivi di apprendimento e prerequisiti

Dopo la lezione 07, saprai esaminare i valori mancanti, scegliere e motivare una strategia di pulizia e distinguere un record duplicato da un possibile nome condiviso. L'ambiente Python principale fornisce le librerie; non è necessario alcun account di servizio. Conserva i valori originali e spiega ogni trasformazione affinché un'altra persona possa verificare le tue decisioni.

## L'importanza della pulizia dei dati

- **Facilità d'uso e riutilizzo**: Quando i dati sono organizzati e normalizzati correttamente, è più facile cercarli, usarli e condividerli con altri.

- **Coerenza**: La data science richiede spesso di lavorare con più di un dataset, che devono essere uniti anche se provengono da fonti diverse. Assicurarsi che ogni dataset adotti una standardizzazione comune garantisce che i dati restino utili anche dopo essere stati uniti in un unico dataset.

- **Qualità del modello**: Una pulizia adeguata può migliorare la qualità del modello; imputazioni o eliminazioni ingiustificate possono anche introdurre distorsioni. Adatta le procedure di preprocessing apprese solo sui dati di addestramento e valutane l'effetto, invece di presumere che ogni passaggio di pulizia sia utile.

## Obiettivi e strategie comuni per la pulizia

- **Esplorazione di un dataset**: L'esplorazione dei dati, trattata in una [lezione successiva](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) può aiutarti a individuare i dati da ripulire. Osservare visivamente i valori di un dataset può aiutarti a farti un'idea di come saranno gli altri dati o a individuare problemi che possono essere risolti. L'esplorazione può includere interrogazioni di base, visualizzazioni e campionamento.

-  **Formattazione**: A seconda della fonte, i dati possono presentare incongruenze nel modo in cui sono formattati. Ciò può creare problemi nella ricerca e nella rappresentazione dei valori, che pur essendo presenti nel dataset non vengono rappresentati correttamente nelle visualizzazioni o nei risultati delle query. I problemi di formattazione più comuni riguardano gli spazi, le date e i tipi di dati. La risoluzione dei problemi di formattazione spetta in genere a chi utilizza i dati. Per esempio, gli standard per la rappresentazione di date e numeri possono variare da un paese all'altro. 

- **Duplicati**: Le righe ripetute possono essere dovute a un'importazione ripetuta per errore, a un evento ripetuto legittimo o a un join uno-a-molti. Prima di eliminare qualsiasi cosa, definisci che cosa rappresenta un singolo record. Controlla gli identificativi e i totali per distinguere i record duplicati dai valori ripetuti.

- **Dati mancanti**: I dati mancanti possono causare imprecisioni e risultati deboli o distorti. A volte è possibile risolvere il problema ricaricando i dati, compilando i valori mancanti con calcoli e codice, per esempio in Python, oppure semplicemente eliminando il valore e i dati corrispondenti. I dati possono mancare per numerosi motivi e le azioni intraprese per risolvere il problema possono dipendere da come e perché sono andati persi. 

## Esplorazione delle informazioni di un DataFrame
>
> **Obiettivo di apprendimento:** Al termine di questa sottosezione, dovresti saper trovare informazioni generali sui dati archiviati nei DataFrame di pandas.

Una volta caricati i dati in pandas, molto probabilmente saranno in un DataFrame(consulta la [lezione](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) precedente per una panoramica dettagliata). Tuttavia, se il dataset nel tuo DataFrame ha 60.000 righe e 400 colonne, come puoi iniziare a farti un'idea di ciò che hai davanti? Fortunatamente, [pandas](https://pandas.pydata.org/) offre alcuni strumenti pratici per esaminare rapidamente le informazioni generali su un DataFrame, oltre alle prime e alle ultime righe.

Per esplorare queste funzionalità, importeremo la libreria Python scikit-learn e useremo un dataset iconico: il **dataset Iris**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |lunghezza del sepalo (cm)|larghezza del sepalo (cm)|lunghezza del petalo (cm)|larghezza del petalo (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Per cominciare, il `info()` metodo viene usato per stampare un riepilogo dei contenuti presenti in un `DataFrame`. Diamo un'occhiata a questo dataset per vedere cosa contiene:

```python
iris_df.info()
```

```text
RangeIndex: 150 entries, 0 to 149
Data columns (total 4 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   sepal length (cm)  150 non-null    float64
 1   sepal width (cm)   150 non-null    float64
 2   petal length (cm)  150 non-null    float64
 3   petal width (cm)   150 non-null    float64
dtypes: float64(4)
memory usage: 4.8 KB
```

Da queste informazioni, sappiamo che il dataset *Iris* contiene 150 elementi distribuiti in quattro colonne, senza valori nulli. Tutti i dati sono memorizzati come numeri in virgola mobile a 64 bit.

- **DataFrame.head()**: Poi, per controllare il contenuto effettivo del `DataFrame`, usiamo il `head()` metodo. Vediamo come appaiono le prime righe del nostro `iris_df` :

```python
iris_df.head()
```

```text
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2
```

- **DataFrame.tail()**: Al contrario, per controllare le ultime righe del `DataFrame`, usiamo il `tail()` metodo:

```python
iris_df.tail()
```

```text
     sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
145                6.7               3.0                5.2               2.3
146                6.3               2.5                5.0               1.9
147                6.5               3.0                5.2               2.0
148                6.2               3.4                5.4               2.3
149                5.9               3.0                5.1               1.8
```

> **In sintesi:** Anche solo osservando i metadati di un DataFrame o i primi e gli ultimi valori, puoi farti subito un'idea delle dimensioni, della forma e del contenuto dei dati con cui stai lavorando.

## Gestione dei dati mancanti
>
> **Obiettivo di apprendimento:** Al termine di questa sottosezione, dovresti sapere come sostituire o rimuovere i valori nulli dai DataFrame.

Molti dataset contengono valori mancanti. Il modo in cui li gestisci può influire sia sull'analisi sia sulle decisioni che ne derivano.

Un indicatore che hai già visto è `NaN`, ovvero Not a Number. È un valore speciale in virgola mobile che pandas usa comunemente per rappresentare un'osservazione numerica mancante.

L'indicatore dei valori mancanti dipende dal dtype: le colonne in virgola mobile usano comunemente `NaN`, le colonne datetime usano `NaT`, mentre i tipi nullable di pandas possono usare `pd.NA`. Python `None` può comparire anche nelle colonne object oppure essere convertito nell'indicatore dei valori mancanti della colonna. Usa `isna()`/`notna()` invece di confrontare direttamente i valori con questi indicatori e controlla il dtype prima di scegliere un'operazione.

Esplora `NaN` e `None` nel [notebook](notebook.ipynb)di questa lezione. L'esempio intenzionale `TypeError` illustra un array di oggetti NumPy, non il comportamento di tutte le riduzioni pandas.

- **Rilevamento dei valori nulli**: In `pandas`, i metodi `isnull()` e `notnull()` sono i principali strumenti per rilevare i dati nulli. Entrambi restituiscono maschere booleane sui tuoi dati. Useremo `numpy` per i `NaN` valori:

```python
import numpy as np

example1 = pd.Series([0, np.nan, '', None])
example1.isnull()
```

```text
0    False
1     True
2    False
3     True
dtype: bool
```

Osserva attentamente l'output. Zero è un numero valido, non un valore mancante. Anche la stringa vuota `''` viene considerata un valore presente in questo caso. Se la fonte usa una stringa vuota per indicare «sconosciuto», documenta questa convenzione e convertila esplicitamente in un indicatore di valore mancante prima dell'analisi.

Ora invertiamo il ragionamento e usiamo questi metodi in un modo più simile a quello pratico. Puoi usare direttamente le maschere booleane come ``Series`` o ``DataFrame`` indice, il che può essere utile quando si vuole lavorare con valori mancanti (o presenti) specifici.

> **In sintesi**: Sia il metodo `isnull()` sia il metodo `notnull()` producono risultati simili quando li usi nelle `DataFrame`: mostrano i risultati e il relativo indice, aiutandoti moltissimo a orientarti tra i dati.

- **Eliminazione dei valori nulli**: pandas può rimuovere le voci mancanti da una `Series` oppure righe e colonne da un `DataFrame`. La sola dimensione del dataset non giustifica l'eliminazione: considera prima perché mancano i valori e se la rimozione potrebbe distorcere i risultati. Per vedere l'operazione, torna a `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Prima di riassegnare il risultato, `example1.dropna()` seleziona gli stessi valori di `example1[example1.notnull()]`. Assegnando il risultato, sostituiamo la nostra variabile con la Series filtrata; le etichette di indice rimanenti sono ancora 0 e 2.

Poiché le `DataFrame`s hanno due dimensioni, offrono più opzioni per eliminare i dati.

```python
example2 = pd.DataFrame([[1,      np.nan, 7], 
                         [2,      5,      8], 
                         [np.nan, 6,      9]])
example2
```

|      | 0 | 1 | 2 |
|------|---|---|---|
|0     |1.0|NaN|7  |
|1     |2.0|5.0|8  |
|2     |NaN|6.0|9  |

(Hai notato che pandas ha convertito due delle colonne in numeri in virgola mobile per poter contenere i valori `NaN`?)

Non puoi eliminare un singolo valore da un `DataFrame`, quindi devi eliminare intere righe o colonne. A seconda dell'operazione che devi svolgere, potresti voler fare l'una o l'altra cosa; per questo pandas offre entrambe le opzioni. Poiché nella data science le colonne rappresentano in genere variabili e le righe osservazioni, è più probabile che tu elimini righe di dati; l'impostazione predefinita di `dropna()` elimina tutte le righe che contengono valori nulli:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Se necessario, puoi eliminare i valori NA dalle colonne. Per farlo, usa `axis=1` :

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Tieni presente che questa operazione può eliminare molti dati che potresti voler conservare, soprattutto nei dataset più piccoli. E se volessi eliminare solo le righe o le colonne che contengono molti valori nulli, o addirittura solo quelle in cui sono tutti nulli? Puoi specificare queste impostazioni in `dropna` con i parametri `how` e `thresh` .

Per impostazione predefinita, `how='any'`. Usa `help(example2.dropna)` per esaminare le opzioni disponibili. Impostando `how='all'` si eliminano solo le righe o le colonne in cui tutti i valori sono mancanti. Aggiungiamo al nostro esempio una colonna interamente vuota:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Il parametro `thresh` offre un controllo più preciso: imposti il numero di valori *non nulli* che una riga o una colonna deve contenere per essere mantenuta:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

In questo caso, la prima e l'ultima riga sono state eliminate perché contengono solo due valori non nulli.

- **Riempire i valori nulli**: In base al dataset, a volte può avere più senso riempire i valori nulli con valori validi invece di eliminarli. Potresti usare `isnull` per farlo sul posto, ma può essere laborioso, soprattutto se hai molti valori da riempire. Poiché si tratta di un'operazione molto comune nella data science, pandas fornisce `fillna`, che restituisce una copia di `Series` o `DataFrame` con i valori mancanti sostituiti da uno a tua scelta. Creiamo un altro esempio `Series` per vedere come funziona nella pratica.

```python
example3 = pd.Series([1, np.nan, 2, None, 3], index=list('abcde'))
example3
```

```text
a    1.0
b    NaN
c    2.0
d    NaN
e    3.0
dtype: float64
```

Puoi riempire tutte le voci nulle con un unico valore, ad esempio `0`:

```python
example3.fillna(0)
```

```text
a    1.0
b    0.0
c    2.0
d    0.0
e    3.0
dtype: float64
```

Puoi **riempire in avanti** i valori nulli, ovvero usare l'ultimo valore valido per riempire un valore nullo:

```python
example3.ffill()
```

```text
a    1.0
b    1.0
c    2.0
d    2.0
e    3.0
dtype: float64
```

Puoi anche **riempire all'indietro** per propagare all'indietro il valore valido successivo e riempire un valore nullo:

```python
example3.bfill()
```

```text
a    1.0
b    2.0
c    2.0
d    3.0
e    3.0
dtype: float64
```

Per un `DataFrame`, puoi specificare un `axis` lungo il quale riempire i valori mancanti. Usiamo `example2` di nuovo:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Nota che quando un valore precedente non è disponibile per il riempimento in avanti, il valore nullo rimane.

Questa è una dimostrazione meccanica, non un consiglio di copiare valori tra colonne non correlate. Sarebbe privo di significato riempire una temperatura mancante usando il valore di una colonna vicina relativa alla popolazione. Usa il riempimento in avanti solo quando l'ordinamento e il significato delle osservazioni lo giustificano.

> **Punto chiave:** Esistono diversi modi per gestire i valori mancanti nei tuoi dataset. La strategia specifica che utilizzi (rimuoverli, sostituirli o persino il modo in cui li sostituisci) dovrebbe essere determinata dalle caratteristiche di quei dati. Più lavori con i dataset e interagisci con essi, più svilupperai una capacità di gestire i valori mancanti.

## Rimozione dei dati duplicati

> **Obiettivo di apprendimento:** Al termine di questa sezione, dovresti essere in grado di identificare e rimuovere i valori duplicati dai DataFrame.

Oltre ai dati mancanti, spesso incontrerai dati duplicati nei dataset del mondo reale. Fortunatamente, `pandas` offre un modo semplice per rilevare e rimuovere le voci duplicate.

- **Identificazione dei duplicati: `duplicated`**: Puoi individuare facilmente i valori duplicati usando il `duplicated` metodo in pandas, che restituisce una maschera booleana che indica se una voce in un `DataFrame` è un duplicato di una voce precedente. Creiamo un altro esempio `DataFrame` per vedere come funziona.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |lettere|numeri|
|------|-------|-------|
|0     |A      |1      |
|1     |B      |2      |
|2     |A      |1      |
|3     |B      |3      |
|4     |B      |3      |

```python
example4.duplicated()
```

```text
0    False
1    False
2     True
3    False
4     True
dtype: bool
```

- **Rimozione dei duplicati: `drop_duplicates`:** restituisce semplicemente una copia dei dati in cui tutti i valori `duplicated` sono `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Sia `duplicated` sia `drop_duplicates` considerano per impostazione predefinita tutte le colonne, ma puoi specificare che esaminino solo un sottoinsieme di colonne nel tuo `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Punto chiave:** Esamina i record duplicati prima di rimuoverli. Transazioni, misurazioni o nomi condivisi ripetuti possono essere legittimi. Definisci la chiave del record e verifica l'effetto sui totali; documenta le eventuali righe rimosse.


## 🚀 Sfida

Tutti i materiali trattati sono forniti come [Notebook Jupyter](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Inoltre, dopo ogni sezione sono presenti degli esercizi: prova a svolgerli!

## [Quiz dopo la lezione](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Ripasso e studio autonomo

Esistono molti modi per scoprire come preparare i dati per l'analisi e la modellazione; la pulizia dei dati è un passaggio importante e pratico. Prova queste sfide di Kaggle per esplorare tecniche non trattate in questa lezione.

- [Sfida sulla pulizia dei dati: analisi delle date](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Sfida sulla pulizia dei dati: ridimensionamento e normalizzazione](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Compito

[Valutazione dei dati da un modulo](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->