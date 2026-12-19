# Breve introduzione alla statisticacs and Probability

|![ Ssketchnote di [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/it/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statistica e probabilità - _Sketchnote di [@nitya](https://twitter.com/nitya)_ |

La teoria della statistica e delle probabilità sono due aree della matematica strettamente correlate e molto rilevanti per la scienza dei dati. È possibile lavorare con i dati senza una conoscenza approfondita della matematica, ma è comunque meglio conoscere almeno alcuni concetti di base. Qui presenteremo una breve introduzione che ti aiuterà a iniziare.

[![Video introduttivo](../../../../translated_images/it/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Obiettivi didattici e prerequisiti

Usa medie e grafici per riassumere i dati, interpreta con cautela gli intervalli di confidenza e i valori p e distingui la correlazione lineare dalla causalità. Per la lettura bastano una conoscenza della lezione 03 e le nozioni di aritmetica di base. Per esercitarti con Python, segui la [guida all’installazione](../../INSTALLATION.md) e avvia il notebook principale da questa directory (l’esercitazione di riferimento da `solution`).

## [Quiz preliminare](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Probabilità e variabili casuali

**La probabilità** è un numero compreso tra 0 e 1 che esprime quanto è probabile che si verifichi un **evento** . È definita come il numero di esiti favorevoli (che portano al verificarsi dell’evento), diviso per il numero totale di esiti, supponendo che tutti gli esiti siano ugualmente probabili. Per esempio, quando lanciamo un dado, la probabilità di ottenere un numero pari è 3/6 = 0.5.

Quando parliamo di eventi, usiamo **variabili casuali**. Per esempio, la variabile casuale che rappresenta il numero ottenuto lanciando un dado può assumere valori da 1 a 6. L’insieme dei numeri da 1 a 6 è detto **spazio campionario**. Possiamo parlare della probabilità che una variabile casuale assuma un certo valore, per esempio P(X=3)=1/6.

La variabile casuale dell’esempio precedente è detta **discreta**, perché ha uno spazio campionario numerabile, cioè i suoi valori sono distinti ed elencabili. In alcuni casi lo spazio campionario è un intervallo di numeri reali, o l’intero insieme dei numeri reali. Queste variabili sono dette **continue**. Un buon esempio è l’orario di arrivo dell’autobus.

## Distribuzione di probabilità

Nel caso delle variabili casuali discrete, è facile descrivere la probabilità di ciascun evento tramite una funzione P(X). Per ogni valore *s* dello spazio campionario *S* essa assegna un numero da 0 a 1, in modo che la somma di tutti i valori di P(X=s) per tutti gli eventi sia uguale a 1.

La distribuzione discreta più nota è la **distribuzione uniforme**, in cui lo spazio campionario contiene N elementi, ciascuno con probabilità pari a 1/N. 

È più difficile descrivere la distribuzione di probabilità di una variabile continua, i cui valori sono estratti da un certo intervallo [a,b], oppure dall’intero insieme dei numeri reali &Ropf;. Consideriamo l’orario di arrivo dell’autobus. In effetti, la probabilità che l’autobus arrivi a un orario esatto *t*, è pari a 0!

> Ora sai che gli eventi con probabilità 0 si verificano, e anche molto spesso! almeno ogni volta che arriva l’autobus!

Possiamo parlare soltanto della probabilità che una variabile ricada in un determinato intervallo di valori, ad esempio P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). In questo caso, la distribuzione di probabilità è descritta da una **funzione di densità di probabilità** p(x), tale che

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/it/probability-density.a8aad29f17a14afb.webp)
  
L’analogo continuo della distribuzione uniforme è detto **uniforme continua**, ed è definito su un intervallo finito. La probabilità che il valore X ricada in un intervallo di lunghezza l è proporzionale a l e cresce fino a 1.

Un’altra distribuzione importante è la **distribuzione normale**, di cui parleremo più in dettaglio qui sotto.

## Media, varianza e deviazione standard

Supponiamo di osservare n valori di una variabile casuale X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. La loro **media** (o **media aritmetica**) è (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. La media della popolazione è detta anche **valore atteso**, e si indica con **E**(X). In base ad adeguate ipotesi sul campionamento, la media campionaria si avvicina a questo valore atteso man mano che il campione cresce; riprenderemo queste ipotesi nella legge dei grandi numeri.

> Si può dimostrare che, per qualsiasi distribuzione discreta con valori {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} e probabilità corrispondenti p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, il valore atteso è pari a E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Per individuare quanto sono dispersi i valori, possiamo calcolare la varianza &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, dove &mu; è la media della sequenza. Il valore &sigma; è detto **deviazione standard**, e &sigma;<sup>2</sup> è detta **varianza**.

Questa formula descrive la varianza dei valori osservati (predefinita di NumPy). Quando si stima la varianza della popolazione a partire da un campione, si usa la varianza campionaria con denominatore `n - 1`; pandas `var()` e `std()` usano questa convenzione per impostazione predefinita. La varianza ha unità al quadrato; la deviazione standard ha le unità originali.

## Moda, mediana e quartili

A volte la media non rappresenta adeguatamente un valore «tipico»: alcune osservazioni estreme possono spostarla in modo significativo. La **mediana** è il valore centrale dopo aver ordinato i dati; se il numero di osservazioni è pari, di solito si calcola la media dei due valori centrali. Almeno metà delle osservazioni è minore o uguale a essa e almeno metà è maggiore o uguale, inclusi i valori uguali.

Per comprendere la distribuzione dei dati, è utile parlare di **quartili**:

* Il primo quartile, o Q1, è un valore al di sotto del quale si trova il 25% dei dati
* Il terzo quartile, o Q3, è un valore al di sotto del quale si trova il 75% dei dati

Possiamo rappresentare graficamente la relazione tra mediana e quartili in un diagramma chiamato **diagramma a scatola e baffi**:

<img src="../../../../translated_images/it/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Calcoliamo anche l’ **intervallo interquartile** IQR=Q3-Q1 e i cosiddetti **valori anomali** : valori che si trovano al di fuori dei limiti [Q1-1.5*IQR,Q3+1.5*IQR].

La **moda** è il valore osservato più frequentemente ed è utile per i dati categorici, come i colori preferiti. Se il rosso è codificato come 1 e il blu come 2, la media di questi codici non rappresenta un colore preferito significativo: i codici sono etichette arbitrarie. La moda è il colore più popolare. Se due o più colori hanno la frequenza massima, ci sono più mode.

## Dati del mondo reale

Quando analizziamo dati del mondo reale, spesso non si tratta di variabili casuali in senso stretto, perché non conduciamo esperimenti il cui risultato è sconosciuto. Per esempio, consideriamo una squadra di giocatori di baseball e i loro dati fisici, come altezza, peso ed età. Questi numeri non sono propriamente casuali, ma possiamo comunque applicare gli stessi concetti matematici. Per esempio, una sequenza di pesi di persone può essere considerata una sequenza di valori estratti da una variabile casuale. Di seguito è riportata la sequenza dei pesi di giocatori di baseball reali provenienti dalla [Major League Baseball](http://mlb.mlb.com/index.jsp), estratti da [questo set di dati](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (per comodità, sono mostrati solo i primi 20 valori):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Nota**: Per vedere un esempio di utilizzo di questo set di dati, consulta il [notebook correlato](notebook.ipynb). Nel corso della lezione sono presenti anche diversi esercizi, che puoi svolgere aggiungendo del codice a quel notebook. Se non sai come lavorare con i dati, non preoccuparti: più avanti riprenderemo l’argomento usando Python. Se non sai come eseguire codice in Jupyter Notebook, consulta [questo articolo](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Ecco il diagramma a scatola e baffi che mostra media, mediana e quartili dei nostri dati:

![Diagramma a scatola e baffi dei pesi](../../../../translated_images/it/weight-boxplot.1dbab1c03af26f8a.webp)

Poiché i nostri dati contengono informazioni sui diversi **ruoli**, dei giocatori, possiamo anche creare un diagramma a scatola e baffi per ciascun ruolo: ci aiuterà a capire come variano i valori dei parametri tra i ruoli. Questa volta considereremo l’altezza:

![Diagramma a scatola e baffi per ruolo](../../../../translated_images/it/boxplot_byrole.036b27a1c3f52d42.webp)

Questo diagramma suggerisce che, in questo campione, i prima base sono in media più alti dei seconda base. In seguito verificheremo la differenza in modo più formale, esplicitando le ipotesi e i limiti di questo confronto.

> Un modello probabilistico può aiutarci a ragionare sulle osservazioni, ma dobbiamo considerare come sono stati raccolti i dati. I record possono essere dipendenti o non rappresentativi. L’applicazione di un metodo statistico, da sola, non rende affidabile una previsione.

Per vedere com’è distribuito il nostro insieme di dati, possiamo tracciare un grafico chiamato **istogramma**. L’asse X rappresenta diversi intervalli di peso (i cosiddetti **intervalli**), mentre l’asse verticale mostra quante volte il campione della nostra variabile casuale è ricaduto in un determinato intervallo. 

![Istogramma dei dati del mondo reale](../../../../translated_images/it/weight-histogram.bfd00caf7fc30b14.webp)

Da questo istogramma si vede che tutti i valori sono concentrati attorno a un certo peso medio e che, più ci si allontana da quel peso, meno spesso si incontrano valori simili. In altre parole, è molto improbabile che il peso di un giocatore di baseball sia molto diverso dal peso medio. La varianza dei pesi indica quanto è probabile che i pesi si discostino dalla media.

> Una popolazione diversa, come quella degli studenti universitari, può avere una media e una varianza diverse **e una forma diversa**. Un modello addestrato sui giocatori di baseball non è automaticamente adatto a quella popolazione. Per questo è importante esaminare chi è rappresentato in un set di dati.
>
## Distribuzione normale

La distribuzione dei pesi che abbiamo visto sopra è molto comune e molte misurazioni del mondo reale seguono lo stesso tipo di distribuzione, ma con media e varianza diverse. Questa distribuzione è detta **distribuzione normale**, e svolge un ruolo molto importante in statistica.

La distribuzione normale è un’approssimazione utile per alcune misurazioni, non una regola valida per tutte. Dopo aver verificato che l’approssimazione sia adeguata, possiamo simulare i pesi usando la media e la deviazione standard osservate:

```python
samples = np.random.normal(mean,std,1000)
``` 

Tracciando l’istogramma dei campioni generati, vedremo un’immagine molto simile a quella mostrata sopra. Aumentando il numero di campioni e il numero di intervalli, possiamo ottenere un’immagine della distribuzione normale più vicina a quella ideale:

![Distribuzione normale con media=0 e dev. standard=1](../../../../translated_images/it/normal-histogram.dfae0d67c202137d.webp)

*Distribuzione normale con media=0 e dev. standard=1*

## Intervalli di confidenza

Quando parliamo dei pesi dei giocatori di baseball, supponiamo che esista una certa **variabile casuale W** che corrisponde alla distribuzione di probabilità ideale dei pesi di tutti i giocatori di baseball (la cosiddetta **popolazione**). La nostra sequenza di pesi corrisponde a un sottoinsieme di tutti i giocatori di baseball, che chiamiamo **campione**. Una domanda interessante è: possiamo conoscere i parametri della distribuzione di W, cioè la media e la varianza della popolazione?

La risposta più semplice sarebbe calcolare la media e la varianza del nostro campione. Tuttavia, può succedere che il campione casuale non rappresenti accuratamente l’intera popolazione. Perciò ha senso parlare di **intervallo di confidenza**.

> Un **intervallo di confidenza del 95%** è prodotto da una procedura che, in circa il 95% dei campioni indipendenti ripetuti, includerebbe la media fissa della popolazione, date le ipotesi del modello. Non significa che il 95% dei giocatori ricada nell’intervallo, né che un intervallo già calcolato abbia una probabilità del 95% di contenere la media.

In campioni ripetuti, la media campionaria e gli estremi dell’intervallo variano; la media della popolazione &mu; no. Sono necessari un processo di campionamento rappresentativo e ipotesi di indipendenza adeguate. Un intervallo stretto non può correggere un campionamento distorto.

Il notebook usa un **intervallo t di Student**. Per osservazioni indipendenti e distribuite normalmente, la media campionaria standardizzata usando la deviazione standard stimata segue una distribuzione t di Student. Per altre popolazioni può essere un’approssimazione; valuta la dimensione del campione, l’asimmetria e la dipendenza.

> **Curiosità**: La distribuzione t di Student prende il nome dal matematico William Sealy Gosset, che pubblicò il suo articolo usando lo pseudonimo «Student». Lavorava nel birrificio Guinness e, secondo una delle versioni, il suo datore di lavoro non voleva che il pubblico sapesse che usavano test statistici per determinare la qualità delle materie prime.

Per un livello di confidenza p, prendi il quantile positivo `(1+p)/2` A della distribuzione t di Student con `n-1` gradi di libertà. L'intervallo è X&pm;A*D/&radic;n, dove X è la media campionaria e D è la deviazione standard campionaria.

> **Nota**: Omettiamo anche la trattazione di un concetto importante, quello dei [gradi di libertà](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), importante in relazione alla distribuzione t di Student. Per approfondire questo concetto, puoi consultare testi di statistica più completi.

Un esempio di calcolo degli intervalli di confidenza per pesi e altezze è disponibile nei [notebook di accompagnamento](notebook.ipynb).

| p | Media del peso |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

I pesi sono espressi in libbre e le altezze in pollici. Il file TSV incluso contiene **prima l'altezza e poi il peso**. Omettiamo l'unico peso mancante invece di inventare un valore basandoci sul giocatore precedente; per questi intervalli vengono usati 1.033 pesi osservati.

Nota che maggiore è il livello di confidenza, più ampio è l'intervallo di confidenza. 

## Verifica delle ipotesi 

Nel nostro insieme di dati sui giocatori di baseball, ci sono diversi ruoli, che possono essere riassunti come segue (consulta il [notebook di accompagnamento](notebook.ipynb) per vedere come si calcola questa tabella):

| Ruolo | Altezza | Peso | Conteggio |
|------|--------|--------|-------|
| Catcher | 72.723684 | 204.328947 | 76 |
| Designated_Hitter | 74.222222 | 220.888889 | 18 |
| First_Baseman | 74.000000 | 213.109091 | 55 |
| Outfielder | 73.010309 | 199.113402 | 194 |
| Relief_Pitcher | 74.374603 | 203.517460 | 315 |
| Second_Baseman | 71.362069 | 184.344828 | 58 |
| Shortstop | 71.903846 | 182.923077 | 52 |
| Starting_Pitcher | 74.719457 | 205.163636 | 221 |
| Third_Baseman | 73.044444 | 200.955556 | 45 |

Possiamo notare che l'altezza media dei giocatori di prima base è maggiore di quella dei giocatori di seconda base. Potremmo quindi essere tentati di concludere che **i giocatori di prima base sono più alti di quelli di seconda base**.

> Questa affermazione è detta **ipotesi**, perché non sappiamo se sia effettivamente vera o meno.

Tuttavia, non è sempre ovvio se possiamo giungere a questa conclusione. Dalla discussione precedente sappiamo che a ogni media è associato un intervallo di confidenza e che, quindi, questa differenza potrebbe essere semplicemente un errore statistico. Ci serve un metodo più formale per verificare la nostra ipotesi.

Calcoliamo separatamente gli intervalli di confidenza per le altezze dei giocatori di prima e di seconda base:

| Livello di confidenza | Giocatori di prima base | Giocatori di seconda base |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Gli intervalli mostrati non si sovrappongono, il che suggerisce una differenza. Confrontare intervalli separati non equivale a verificare una differenza, e nessuno dei due approcci dimostra un'affermazione valida per ogni giocatore o per l'intera popolazione.

Più formalmente, il problema che stiamo affrontando consiste nel verificare se **due distribuzioni di probabilità sono uguali**, o almeno se hanno gli stessi parametri. A seconda della distribuzione, dobbiamo usare test diversi. Se sappiamo che le nostre distribuzioni sono normali, possiamo applicare il **[test t di Student](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Qui usiamo il **test t di Welch per due campioni**, che non presuppone varianze uguali nella popolazione. La sua ipotesi nulla è che le medie delle altezze delle due popolazioni siano uguali. La statistica t esprime la differenza osservata tra le medie in rapporto al relativo errore standard stimato.

Il metodo di SciPy `ttest_ind(..., equal_var=False)` restituisce una statistica t e un valore p a due code. Il valore p è la probabilità, **supponendo vera l'ipotesi nulla e valide le assunzioni del test,**, di ottenere un risultato almeno altrettanto estremo di quello osservato. Non è la probabilità che l'ipotesi nulla sia vera. Scegli un livello di significatività prima di effettuare il test e riporta la differenza in pollici oltre al valore p.

Per esempio, il confronto tra le altezze dei giocatori di prima e di seconda base dà i seguenti risultati: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Il valore p basso costituisce un'evidenza contro l'uguaglianza delle altezze medie, date le assunzioni del test. In questo campione, i giocatori di prima base sono in media circa 2,64 pollici più alti. Questo confronto osservazionale non dimostra che il ruolo causi una differenza di altezza.

Esistono anche altri tipi di ipotesi che potremmo voler verificare, per esempio:

* Valutare se i dati osservati sono compatibili con una distribuzione specificata; non rifiutarla non dimostra che quella distribuzione sia corretta.
* Verificare una media della popolazione rispetto a un valore specificato
* Confrontare le medie di più campioni (ad esempio, qual è la differenza nei livelli di felicità tra i diversi gruppi di età)

## Legge dei grandi numeri e teorema del limite centrale

Il **teorema del limite centrale** spiega perché si ricorre ad approssimazioni normali per le medie. Per osservazioni indipendenti e identicamente distribuite, con media finita &mu; e varianza positiva finita &sigma;<sup>2</sup>, la media campionaria standardizzata tende a una distribuzione normale all'aumentare di N. Per N sufficientemente grande, la media campionaria `(X₁ + ... + Xₙ)/N` è approssimativamente normale, con media &mu; e varianza &sigma;<sup>2</sup>/N.

> Questo riguarda la distribuzione delle medie campionarie ottenute ripetendo il campionamento, non la distribuzione delle osservazioni originali. Non si applica a osservazioni dipendenti arbitrarie o a distribuzioni con varianza infinita, salvo condizioni aggiuntive.

La **legge dei grandi numeri** è un risultato distinto: sotto ipotesi adeguate, la media campionaria si avvicina arbitrariamente a &mu; all'aumentare della dimensione del campione. Non garantisce un'uguaglianza esatta in un campione finito.

## Covarianza e correlazione

Uno degli obiettivi della scienza dei dati è trovare relazioni tra i dati. Diciamo che due sequenze sono **correlate** quando mostrano un comportamento simile nello stesso momento, cioè quando entrambe/salgono o scendono simultaneamente, oppure quando una sequenza sale mentre l'altra scende, e viceversa. In altre parole, sembra esserci una relazione tra le due sequenze.

> La correlazione, da sola, non dimostra l'esistenza di una relazione causale. Variabili confondenti, effetti di selezione e casualità possono produrre un'associazione. Prima di interpretare una correlazione, rappresenta i dati graficamente ed esamina come sono stati raccolti.

 Matematicamente, il concetto principale che descrive la relazione tra due variabili casuali è la **covarianza**, che si calcola così: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Calcoliamo lo scarto di entrambe le variabili rispetto ai rispettivi valori medi e poi moltiplichiamo questi scarti. Se entrambe le variabili si discostano nello stesso senso, il prodotto sarà sempre positivo e la somma darà una covarianza positiva. Se gli scarti delle due variabili sono in opposizione (cioè una scende sotto la media mentre l'altra sale sopra la media), otterremo sempre numeri negativi, la cui somma darà una covarianza negativa. Se gli scarti non sono dipendenti, la loro somma sarà approssimativamente zero.

La covarianza dipende dalle unità di misura. Dividendo per entrambe le deviazioni standard si ottiene la **correlazione di Pearson**, compresa tra -1 e 1 quando entrambe le variabili hanno varianza diversa da zero. I valori 1 e -1 indicano relazioni lineari positive e negative perfette; 0 indica l'assenza di una relazione lineare, **non l'indipendenza**. Per esempio, X e X² possono avere correlazione zero per una distribuzione simmetrica di X pur essendo dipendenti.

**Esempio**: Possiamo calcolare la correlazione tra pesi e altezze dei giocatori di baseball usando l'insieme di dati menzionato sopra:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Otteniamo così una **matrice di correlazione** come questa:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> In una matrice di correlazione C, C<sub>ij</sub> è la correlazione tra le variabili S<sub>i</sub> e S<sub>j</sub>. Gli elementi sulla diagonale sono 1 quando la variabile ha varianza diversa da zero e un numero sufficiente di osservazioni valide. Le colonne costanti o con un numero insufficiente di osservazioni possono invece dare valori (`NaN`) non definiti.

Nel nostro caso, il valore 0,53 indica che esiste una certa correlazione tra il peso e l'altezza di una persona. Possiamo anche tracciare un diagramma a dispersione di un valore rispetto all'altro per osservare visivamente la relazione:

![Relazione tra peso e altezza](../../../../translated_images/it/weight-height-relationship.3f06bde4ca2aba99.webp)

> Altri esempi di correlazione e covarianza si trovano nel [notebook di accompagnamento](notebook.ipynb).

## Conclusione

In questa sezione abbiamo imparato:

* le proprietà statistiche di base dei dati, come media, varianza, moda e quartili
* le diverse distribuzioni di variabili casuali, inclusa la distribuzione normale
* come trovare la correlazione tra diverse proprietà
* come usare i test statistici per valutare le evidenze a sostegno di ipotesi, senza presentarle come prove
* come calcolare gli intervalli di confidenza per una variabile casuale a partire da un campione di dati

Anche se questo non è certo un elenco esaustivo degli argomenti di probabilità e statistica, dovrebbe essere sufficiente per offrirti un buon punto di partenza per questo corso.

## 🚀 Sfida

Usa il codice di esempio nel notebook per verificare altre ipotesi: 

1. I giocatori di prima base sono più anziani di quelli di seconda base
2. I giocatori di prima base sono più alti di quelli di terza base
3. Gli interbase sono più alti dei giocatori di seconda base

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Ripasso e studio autonomo

La probabilità e la statistica sono argomenti così vasti da meritare un corso a sé. Se ti interessa approfondire la teoria, puoi proseguire la lettura con alcuni dei seguenti libri:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) della New York University ha preparato ottimi appunti delle lezioni [Probabilità e statistica per la scienza dei dati](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (disponibile online)
1. [Peter e Andrew Bruce. Statistica pratica per data scientist.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[codice di esempio in R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statistica per la scienza dei dati](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[codice di esempio in R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Compito

[Piccolo studio sul diabete](assignment.md)

## Riconoscimenti

Questa lezione è stata realizzata con ♥️ da [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->