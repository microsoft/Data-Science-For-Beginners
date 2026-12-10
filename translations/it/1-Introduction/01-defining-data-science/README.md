# Definizione di Data Science

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/it/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Definizione di Data Science - _Sketchnote di [@nitya](https://twitter.com/nitya)_               |

---

[![Video sulla definizione di Data Science](../../../../translated_images/it/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Quiz preliminare alla lezione](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Che cosa sono i dati?
Nella vita quotidiana siamo costantemente circondati dai dati. Il testo che stai leggendo è costituito da dati. Anche l'elenco dei numeri di telefono dei tuoi amici nello smartphone è costituito da dati, così come l'ora visualizzata sul tuo orologio. Come esseri umani, operiamo naturalmente con i dati quando contiamo il denaro che abbiamo o scriviamo lettere ai nostri amici.

Tuttavia, i dati sono diventati molto più importanti con la creazione dei computer. Il ruolo principale dei computer è eseguire calcoli, ma per farlo hanno bisogno di dati. Dobbiamo quindi capire come i computer memorizzano ed elaborano i dati.

Con l'avvento di Internet, il ruolo dei computer come dispositivi per la gestione dei dati è cresciuto. Se ci pensi, oggi usiamo sempre più i computer per elaborare e comunicare dati, anziché per eseguire calcoli veri e propri. Quando scriviamo un'e-mail a un amico o cerchiamo informazioni su Internet, in sostanza creiamo, memorizziamo, trasmettiamo e manipoliamo dati.
> Ricordi l'ultima volta che hai usato un computer per eseguire davvero un calcolo? 

## Che cos'è la Data Science?

Su [Wikipedia](https://en.wikipedia.org/wiki/Data_science), **Data Science** è definita come *un campo scientifico che utilizza metodi scientifici per estrarre conoscenze e informazioni utili da dati strutturati e non strutturati e applicarle a un'ampia gamma di ambiti applicativi*. 

Questa definizione mette in evidenza i seguenti aspetti importanti della Data Science:

* L'obiettivo principale della Data Science è **estrarre conoscenza** dai dati, in altre parole **comprendere** i dati, individuare relazioni nascoste e costruire un **modello**.
* La Data Science utilizza **metodi scientifici**, come la probabilità e la statistica. Infatti, quando il termine *Data Science* fu introdotto per la prima volta, alcuni sostenevano che fosse solo un nuovo nome alla moda per la statistica. Oggi è evidente che il campo è molto più ampio.    
* La conoscenza acquisita dovrebbe essere applicata per produrre **informazioni utilizzabili**, cioè informazioni pratiche che si possono applicare a situazioni aziendali reali.
* Dovremmo essere in grado di operare sia su dati **strutturati** che **non strutturati** . Torneremo a parlare dei diversi tipi di dati più avanti nel corso.
* **L'ambito applicativo** è un concetto importante e i data scientist hanno spesso bisogno di almeno un certo grado di competenza nel settore del problema, ad esempio finanza, medicina, marketing, ecc.

> Un altro aspetto importante della Data Science è che studia come raccogliere, memorizzare ed elaborare i dati con i computer. Mentre la statistica fornisce le basi matematiche, la Data Science applica concetti matematici per ricavare effettivamente informazioni dai dati.

Uno dei modi (attribuito a [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) di vedere la Data Science è considerarla un paradigma scientifico a sé:
* **Empirico**, in cui ci si basa principalmente su osservazioni e risultati di esperimenti
* **Teorico**, in cui nuovi concetti emergono dalle conoscenze scientifiche esistenti
* **Computazionale**, in cui si scoprono nuovi principi sulla base di esperimenti computazionali
* **Basato sui dati**, fondato sulla scoperta di relazioni e schemi nei dati  

## Altri campi correlati

Poiché i dati sono onnipresenti, anche la Data Science è un campo ampio che tocca molte altre discipline.

<dl>
<dt>Database</dt>
<dd>
Una considerazione fondamentale riguarda <b>come memorizzare</b> i dati, cioè come strutturarli in modo da consentirne un'elaborazione più rapida. Esistono diversi tipi di database che memorizzano dati strutturati e non strutturati, che <a href="../../2-Working-With-Data/README.md">esamineremo nel nostro corso</a>.
</dd>
<dt>Big Data</dt>
<dd>
Spesso dobbiamo memorizzare ed elaborare quantità molto grandi di dati con una struttura relativamente semplice. Esistono approcci e strumenti specifici per memorizzare tali dati in modo distribuito su un cluster di computer ed elaborarli efficientemente.
</dd>
<dt>Machine Learning</dt>
<dd>
Un modo per comprendere i dati è <b>costruire un modello</b> che sia in grado di prevedere un risultato desiderato. Lo sviluppo di modelli a partire dai dati è chiamato <b>machine learning</b>. Per saperne di più, puoi consultare il nostro <a href="https://aka.ms/ml-beginners">Machine Learning for Beginners</a> , un percorso formativo dedicato all'argomento.
</dd>
<dt>Intelligenza artificiale</dt>
<dd>
L'intelligenza artificiale (AI) si basa anch'essa sui dati e comporta la costruzione di modelli molto complessi che imitano i processi di pensiero umani. Il machine learning è un settore dell'AI. I metodi di AI spesso ci permettono di trasformare dati non strutturati (ad esempio il linguaggio naturale) in informazioni strutturate.
</dd>
<dt>Visualizzazione</dt>
<dd>
Grandi quantità di dati sono incomprensibili per un essere umano, ma creando visualizzazioni utili possiamo interpretarli meglio e trarre conclusioni. È quindi importante conoscere diversi modi di visualizzare le informazioni: un argomento che tratteremo nella <a href="../../3-Data-Visualization/README.md">Sezione 3</a> del nostro corso. Tra i campi correlati rientrano anche <b>l'infografica</b>e <b>l'interazione uomo-computer</b> in generale. 
</dd>
</dl>

## Tipi di dati

Come abbiamo già detto, i dati sono ovunque. Dobbiamo solo acquisirli nel modo giusto!  È utile distinguere tra dati **strutturati** e **non strutturati** . I primi sono solitamente rappresentati in una forma ben strutturata, spesso come una o più tabelle, mentre i secondi sono semplicemente una raccolta di file. A volte possiamo parlare anche di dati **semi-strutturati** , che presentano una qualche forma di struttura, la quale può variare notevolmente.

| Strutturati                                                                   | Semi-strutturati                                                                                | Non strutturati                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Elenco di persone con i relativi numeri di telefono                                      | Pagine di Wikipedia con collegamenti                                                                     | Testo dell'Encyclopedia Britannica        |
| Temperatura di tutte le stanze di un edificio, rilevata ogni minuto negli ultimi 20 anni | Raccolta di articoli scientifici in formato JSON con autori, data di pubblicazione e abstract | Condivisione di file con documenti aziendali     |
| Dati sull'età e sul genere di tutte le persone che entrano nell'edificio                  | Pagine Internet                                                                                 | Flusso video grezzo di una telecamera di sorveglianza |

## Dove trovare i dati

Esistono molte possibili fonti di dati e sarebbe impossibile elencarle tutte! Citiamo però alcune delle fonti più comuni da cui si possono ottenere dati:

* **Strutturati**
  - **Internet of Things** (IoT), che comprende i dati provenienti da diversi sensori, come quelli di temperatura o pressione, fornisce molti dati utili. Ad esempio, se un edificio per uffici è dotato di sensori IoT, possiamo controllare automaticamente il riscaldamento e l'illuminazione per ridurre al minimo i costi. 
  - **Sondaggi** che chiediamo agli utenti di compilare dopo un acquisto o dopo aver visitato un sito web.
  - **L'analisi del comportamento** può, ad esempio, aiutarci a capire quanto un utente esplori un sito e quale sia il motivo tipico per cui lo abbandona.
* **Non strutturati**
  - **I testi** possono essere una ricca fonte di informazioni, come un **punteggio complessivo del sentiment**, , oppure si possono estrarre parole chiave e significati semantici.
  - **Immagini** o **video**. Il video di una telecamera di sorveglianza può essere utilizzato per stimare il traffico stradale e informare le persone di potenziali ingorghi.
  - Del server web, i **log** possono essere utilizzati per capire quali pagine del nostro sito vengono visitate più spesso e per quanto tempo.
* Semi-strutturati
  - **I grafi dei social network** possono essere ottime fonti di dati sulla personalità degli utenti e sulla loro potenziale efficacia nel diffondere informazioni.
  - Quando abbiamo un insieme di fotografie di una festa, possiamo provare a estrarre dati sulle **dinamiche di gruppo** costruendo un grafo delle persone che si fotografano insieme.

Conoscendo le diverse possibili fonti di dati, puoi provare a immaginare scenari in cui applicare le tecniche della Data Science per comprendere meglio la situazione e migliorare i processi aziendali. 

## Cosa si può fare con i dati

Nella Data Science ci concentriamo sulle seguenti fasi del percorso dei dati:

<dl>
<dt>1) Acquisizione dei dati</dt>
<dd>
Il primo passo è raccogliere i dati. Sebbene in molti casi possa essere un processo semplice, come quando i dati arrivano a un database da un'applicazione web, a volte è necessario utilizzare tecniche particolari. Ad esempio, i dati provenienti dai sensori IoT possono essere presenti in quantità eccessiva ed è buona norma utilizzare endpoint di buffering come IoT Hub per raccoglierli tutti prima di procedere all'elaborazione.
</dd>
<dt>2) Archiviazione dei dati</dt>
<dd>
Archiviare i dati può essere impegnativo, soprattutto quando si parla di big data. Nel decidere come memorizzarli, è opportuno prevedere in che modo si vorranno interrogare in futuro. Esistono diversi modi per archiviare i dati:
<ul>
<li>Un database relazionale memorizza un insieme di tabelle e utilizza un linguaggio specifico chiamato SQL per interrogarle. In genere le tabelle sono organizzate in gruppi diversi chiamati schemi. In molti casi dobbiamo convertire i dati dalla loro forma originale per adattarli allo schema.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">Un NoSQL</a> database, come <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, non impone schemi ai dati e consente di memorizzare dati più complessi, ad esempio documenti JSON gerarchici o grafi. Tuttavia, i database NoSQL non dispongono delle ampie funzionalità di interrogazione di SQL e non possono imporre l'integrità referenziale, cioè le regole che definiscono come i dati sono strutturati nelle tabelle e ne regolano le relazioni.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Data Lake</a> è un sistema di archiviazione usato per grandi raccolte di dati grezzi e non strutturati. I data lake vengono spesso utilizzati con i big data, quando tutti i dati non possono risiedere su una sola macchina e devono essere memorizzati ed elaborati da un cluster di server. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> è il formato di dati spesso utilizzato insieme ai big data.</li> 
</ul>
</dd>
<dt>3) Elaborazione dei dati</dt>
<dd>
Questa è la parte più entusiasmante del percorso dei dati: consiste nel convertirli dalla forma originale a una forma utilizzabile per la visualizzazione/l'addestramento di modelli. Quando si trattano dati non strutturati come testi o immagini, può essere necessario utilizzare alcune tecniche di AI per estrarre <b>caratteristiche</b> dai dati, convertendoli così in forma strutturata.
</dd>
<dt>4) Visualizzazione / Interpretazione umana</dt>
<dd>
Spesso, per comprendere i dati, dobbiamo visualizzarli. Avendo a disposizione diverse tecniche di visualizzazione, possiamo trovare la rappresentazione giusta per ricavare informazioni. Spesso un data scientist deve «giocare con i dati», visualizzandoli più volte e cercando possibili relazioni. Possiamo anche usare tecniche statistiche per verificare un'ipotesi o dimostrare una correlazione tra diversi elementi dei dati.   
</dd>
<dt>5) Addestramento di un modello predittivo</dt>
<dd>
Poiché l'obiettivo finale della Data Science è poter prendere decisioni basate sui dati, possiamo utilizzare le tecniche di <a href="http://github.com/microsoft/ml-for-beginners">Machine Learning</a> per costruire un modello predittivo. Possiamo poi usarlo per effettuare previsioni su nuovi set di dati con strutture simili.
</dd>
</dl>

Naturalmente, a seconda dei dati effettivi, alcune fasi potrebbero mancare (ad esempio, quando abbiamo già i dati nel database o non dobbiamo addestrare un modello), oppure alcune fasi potrebbero essere ripetute più volte (come l'elaborazione dei dati).

## Digitalizzazione e trasformazione digitale

Nell'ultimo decennio, molte aziende hanno iniziato a comprendere l'importanza dei dati nelle decisioni aziendali. Per applicare i principi della Data Science alla gestione di un'azienda, occorre innanzitutto raccogliere dati, cioè tradurre i processi aziendali in forma digitale. Questo processo è noto come **digitalizzazione**.  Applicare tecniche di Data Science a questi dati per orientare le decisioni può portare a notevoli aumenti della produttività (o persino a un cambio di direzione aziendale), in un processo chiamato **trasformazione digitale**.

Consideriamo un esempio. Supponiamo di avere un corso di Data Science (come questo) che teniamo online per gli studenti e di voler utilizzare la Data Science per migliorarlo. Come possiamo fare?

Possiamo iniziare chiedendoci: «Che cosa si può digitalizzare?». Il modo più semplice sarebbe misurare il tempo impiegato da ogni studente per completare ciascun modulo e valutare le conoscenze acquisite con un test a risposta multipla alla fine di ogni modulo. Calcolando la media dei tempi di completamento di tutti gli studenti, possiamo scoprire quali moduli causano maggiori difficoltà e lavorare per semplificarli.

> Si potrebbe obiettare che questo approccio non è ideale, perché i moduli possono avere lunghezze diverse. Probabilmente è più equo dividere il tempo per la lunghezza del modulo (espressa in numero di caratteri), e confrontare invece i valori così ottenuti.

Quando iniziamo ad analizzare i risultati dei test a scelta multipla, possiamo provare a determinare quali concetti gli studenti hanno difficoltà a comprendere e usare queste informazioni per migliorare i contenuti. Per farlo, dobbiamo progettare i test in modo che ogni domanda corrisponda a un determinato concetto o blocco di conoscenze.

Se vogliamo approfondire ulteriormente, possiamo rappresentare il tempo impiegato per ciascun modulo in funzione della fascia d’età degli studenti. Potremmo scoprire che per alcune fasce d’età occorre un tempo eccessivamente lungo per completare il modulo, oppure che gli studenti lo abbandonano prima di averlo completato. Questo può aiutarci a fornire raccomandazioni sull’età più adatta per il modulo e a ridurre l’insoddisfazione delle persone dovuta ad aspettative errate.

## 🚀 Sfida

In questa sfida, cercheremo concetti pertinenti al campo della Data Science analizzando dei testi. Prenderemo un articolo di Wikipedia sulla Data Science, scaricheremo ed elaboreremo il testo, quindi creeremo una nuvola di parole come questa:

![Nuvola di parole per la Data Science](../../../../translated_images/it/ds_wordcloud.664a7c07dca57de0.webp)

Visita [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') per consultare il codice. Puoi anche eseguire il codice e vedere in tempo reale come effettua tutte le trasformazioni dei dati. 

> Se non sai come eseguire il codice in un Jupyter Notebook, dai un’occhiata a [questo articolo](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Compiti

* **Attività 1**: Modifica il codice qui sopra per individuare concetti correlati ai campi dei **Big Data** e del **Machine Learning**
* **Attività 2**: [Rifletti sugli scenari della Data Science](assignment.md)

## Riconoscimenti

Questa lezione è stata realizzata con ♥️ da [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->