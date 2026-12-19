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
Una considerazione fondamentale è <b>come archiviare</b> i dati, ovvero come strutturarli in modo da consentire un'elaborazione più rapida. Esistono diversi tipi di database che archiviano dati strutturati e non strutturati, che <a href="../../2-Working-With-Data/README.md">esamineremo nel nostro corso</a>.
</dd>
<dt>Big Data</dt>
<dd>
Spesso è necessario archiviare ed elaborare quantità molto grandi di dati con una struttura relativamente semplice. Esistono approcci e strumenti specifici per archiviare questi dati in modo distribuito su un cluster di computer ed elaborarli in modo efficiente.
</dd>
<dt>Apprendimento automatico</dt>
<dd>
Un modo per comprendere i dati è <b>costruire un modello</b> in grado di prevedere un risultato desiderato. Lo sviluppo di modelli a partire dai dati è chiamato <b>apprendimento automatico</b>. Potresti dare un'occhiata al nostro <a href="https://aka.ms/ml-beginners">Percorso di apprendimento automatico per principianti</a> per saperne di più.
</dd>
<dt>Intelligenza artificiale</dt>
<dd>
L'intelligenza artificiale (IA) sviluppa sistemi che svolgono compiti come il ragionamento, la percezione e l'elaborazione del linguaggio. Alcuni approcci utilizzano modelli appresi; altri utilizzano regole esplicite. L'apprendimento automatico è un'area dell'IA. Questi sistemi possono aiutare a estrarre informazioni strutturate da testi o immagini, ma le loro previsioni non dimostrano una comprensione simile a quella umana.
</dd>
<dt>Visualizzazione</dt>
<dd>
Grandi quantità di dati sono incomprensibili per una persona, ma, una volta create visualizzazioni utili usando quei dati, possiamo comprenderli meglio e trarre alcune conclusioni. Perciò è importante conoscere molti modi per visualizzare le informazioni: un argomento che tratteremo nella <a href="../../3-Data-Visualization/README.md">Sezione 3</a> del nostro corso. Tra i campi correlati figurano anche <b>l'infografica</b>, e <b>l'interazione uomo-computer</b> in generale. 
</dd>
</dl>

## Tipi di dati

Come abbiamo già accennato, i dati sono ovunque. È utile distinguere tra tipologie **strutturate** e **non strutturate** di dati. I dati strutturati seguono uno schema definito, spesso sotto forma di tabella o raccolta di tabelle. I contenuti non strutturati, come un testo o un'immagine, non seguono direttamente uno schema tabellare. **Di tipo semi-strutturato,** i dati utilizzano caratteristiche come campi denominati o tag senza necessariamente condividere un unico layout tabellare fisso. Un file può contenere una qualsiasi di queste rappresentazioni.

| Strutturati                                                                   | Semi-strutturati                                                                                | Non strutturati                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Elenco di persone con i relativi numeri di telefono                                      | Pagine di Wikipedia con link                                                                     | Testo dell’Enciclopedia Britannica        |
| Temperatura in tutte le stanze di un edificio, rilevata ogni minuto negli ultimi 20 anni | Raccolta di articoli scientifici in formato JSON con autori, data di pubblicazione e abstract | Condivisione di file con documenti aziendali     |
| Numero di visitatori che entrano in un edificio, suddiviso per ora                              | Pagine Internet                                                                                 | Immagini utilizzate con autorizzazione             |

## Dove trovare i dati

Esistono molte possibili fonti di dati e sarebbe impossibile elencarle tutte! Citiamo però alcune delle fonti più comuni da cui si possono ottenere dati:

* **Strutturati**
  - **Internet delle cose** (IoT), compresi i dati provenienti da diversi sensori, come quelli di temperatura o pressione, che forniscono molti dati utili. Ad esempio, se un edificio adibito a uffici è dotato di sensori IoT, possiamo controllare automaticamente il riscaldamento e l’illuminazione per ridurre al minimo i costi. 
  - **Sondaggi** che chiediamo agli utenti di compilare dopo un acquisto o dopo aver visitato un sito web.
  - **Analisi del comportamento** può, ad esempio, aiutarci a capire fino a che punto un utente esplora un sito e qual è il motivo tipico per cui lo abbandona.
* **Non strutturati**
  - **Testi** possono essere una ricca fonte di informazioni, come un punteggio complessivo di **sentiment**, oppure l’estrazione di parole chiave e del significato semantico.
  - **Immagini** o **video**. Un video di una telecamera di sorveglianza può essere usato per stimare il traffico sulla strada e avvisare le persone di potenziali ingorghi.
* **Semi-strutturati**
  - Server web **log**, come i record JSON, possono aiutare a contare le richieste alle diverse pagine. La sola data e ora di una richiesta non ci dice per quanto tempo qualcuno ha letto una pagina.
  - **Record dei social network** possono descrivere connessioni e interazioni. Non permettono di stabilire la personalità o le intenzioni di una persona. Raccogliete e analizzate dati personali solo per uno scopo appropriato e con il consenso necessario.

Conoscendo le diverse possibili fonti di dati, puoi provare a immaginare scenari in cui applicare le tecniche della Data Science per comprendere meglio la situazione e migliorare i processi aziendali. 

## Cosa si può fare con i dati

Nella Data Science ci concentriamo sulle seguenti fasi del percorso dei dati:

<dl>
<dt>1) Acquisizione dei dati</dt>
<dd>
Il primo passo consiste nel raccogliere i dati. In molti casi può essere un processo semplice, come quando i dati arrivano a un database da un'applicazione web, ma a volte è necessario ricorrere a tecniche speciali. Per esempio, i dati provenienti dai sensori IoT possono essere travolgenti ed è buona prassi usare endpoint di buffering, come IoT Hub, per raccogliere tutti i dati prima di elaborarli ulteriormente.
</dd>
<dt>2) Archiviazione dei dati</dt>
<dd>
Archiviare i dati può essere difficile, soprattutto quando si parla di big data. Per decidere come archiviare i dati, è opportuno prevedere in che modo si vorrà interrogarli in futuro. Esistono diversi modi per archiviare i dati:
<ul>
<li>Un database relazionale archivia una raccolta di tabelle e usa un linguaggio speciale, chiamato SQL, per interrogarle. In genere, le tabelle sono organizzate in gruppi diversi, chiamati schemi. Spesso è necessario convertire i dati dal formato originale affinché corrispondano allo schema.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> I sistemi possono archiviare documenti, coppie chiave-valore, grafi o altri modelli. Per esempio, Azure Cosmos DB for NoSQL archivia documenti JSON e supporta query simili a SQL. La convalida degli schemi, i join e i vincoli sulle relazioni variano a seconda del prodotto; uno schema flessibile non elimina la necessità di convalidare i dati.</li>
<li>Un <a href="https://en.wikipedia.org/wiki/Data_lake">lago di dati</a> può contenere dati strutturati, semi-strutturati e non strutturati, in forma originale o elaborata. Le raccolte di grandi dimensioni possono richiedere un'elaborazione distribuita. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, per esempio, è un formato orientato alle colonne per dati tabellari strutturati, spesso archiviati in un lago di dati.</li>
</ul>
</dd>
<dt>3) Elaborazione dei dati</dt>
<dd>
Questa è la parte più entusiasmante del percorso dei dati: consiste nel convertire i dati dal formato originale a un formato utilizzabile per la visualizzazione/l'addestramento del modello. Quando si ha a che fare con dati non strutturati, come testo o immagini, potrebbe essere necessario ricorrere a tecniche di intelligenza artificiale per estrarre <b>caratteristiche</b> dai dati, convertendoli così in una forma strutturata.
</dd>
<dt>4) Visualizzazione / Approfondimenti umani</dt>
<dd>
Spesso, per comprendere i dati, è necessario visualizzarli. Visualizzazioni diverse possono rivelare schemi, lacune o valori sorprendenti. Le tecniche statistiche aiutano a valutare ipotesi e quantificare associazioni, ma una correlazione osservata non dimostra un rapporto di causa-effetto.
</dd>
<dt>5) Addestramento di un modello predittivo</dt>
<dd>
Poiché l'obiettivo ultimo della scienza dei dati è poter prendere decisioni basate sui dati, si può ricorrere alle tecniche di <a href="http://github.com/microsoft/ml-for-beginners">apprendimento automatico</a> per creare un modello predittivo. In seguito, lo si può usare per fare previsioni su nuovi insiemi di dati con strutture simili.
</dd>
</dl>

Naturalmente, a seconda dei dati effettivi, alcune fasi potrebbero mancare (ad esempio, quando abbiamo già i dati nel database o non dobbiamo addestrare un modello), oppure alcune fasi potrebbero essere ripetute più volte (come l'elaborazione dei dati).

## Digitalizzazione e trasformazione digitale

Nell'ultimo decennio, molte aziende hanno iniziato a comprendere l'importanza dei dati nelle decisioni aziendali. Per applicare i principi della Data Science alla gestione di un'azienda, occorre innanzitutto raccogliere dati, cioè tradurre i processi aziendali in forma digitale. Questo processo è noto come **digitalizzazione**.  Applicare tecniche di Data Science a questi dati per orientare le decisioni può portare a notevoli aumenti della produttività (o persino a un cambio di direzione aziendale), in un processo chiamato **trasformazione digitale**.

Consideriamo un esempio. Supponiamo di avere un corso di Data Science (come questo) che teniamo online per gli studenti e di voler utilizzare la Data Science per migliorarlo. Come possiamo fare?

Possiamo iniziare chiedendoci: «Che cosa si può digitalizzare?». Il modo più semplice sarebbe misurare il tempo impiegato da ogni studente per completare ciascun modulo e valutare le conoscenze acquisite con un test a risposta multipla alla fine di ogni modulo. Calcolando la media dei tempi di completamento di tutti gli studenti, possiamo scoprire quali moduli causano maggiori difficoltà e lavorare per semplificarli.

> Si potrebbe obiettare che questo approccio non è ideale, perché i moduli possono avere lunghezze diverse. Probabilmente è più equo dividere il tempo per la lunghezza del modulo (espressa in numero di caratteri), e confrontare invece i valori così ottenuti.

Quando iniziamo ad analizzare i risultati dei test a scelta multipla, possiamo provare a determinare quali concetti gli studenti hanno difficoltà a comprendere e usare queste informazioni per migliorare i contenuti. Per farlo, dobbiamo progettare i test in modo che ogni domanda corrisponda a un determinato concetto o blocco di conoscenze.

Potremmo anche confrontare le modalità di completamento nelle diverse condizioni di apprendimento, ad esempio in base al tipo di dispositivo o alla disponibilità di uno spazio tranquillo per studiare, quando queste informazioni possono essere raccolte in modo appropriato. Il solo tempo di completamento non misura le capacità: l’esperienza pregressa, l’accessibilità, le interruzioni e la connettività possono influire. Prima di modificare il corso, abbinate queste misurazioni ai riscontri volontari degli studenti, invece di escluderli in base all’età o a un’altra categoria demografica.

## Obiettivi di apprendimento e prerequisiti

Descriverai il processo di data science, distinguerai un’osservazione da una conclusione giustificata e seguirai un esempio testuale dall’acquisizione alla visualizzazione. Non sono richieste conoscenze pregresse di statistica; una conoscenza di base di Python è utile per il notebook facoltativo. Usa la [guida di installazione principale](../../INSTALLATION.md).

Prima di raccogliere i dati, identifica uno scopo, le autorizzazioni e il periodo di conservazione. Un’analisi utile può concludersi con una visualizzazione chiara o una decisione; non è sempre necessario addestrare un modello predittivo.

## 🚀 Sfida

### Configurazione e risultato previsto

Segui la principale [guida di installazione](../../INSTALLATION.md) e installa i relativi requisiti prima di selezionare il kernel del notebook. Esegui ogni notebook dalla propria directory. Per impostazione predefinita è necessario accedere a Wikipedia in tempo reale; il notebook spiega come fornire un articolo HTML salvato con `WIKIPEDIA_HTML` quando non sei connesso. Un articolo non disponibile è un passaggio di acquisizione bloccato, non un’analisi completata con successo ma vuota.

Il notebook genera testo non vuoto dell'articolo, punteggi delle parole chiave, un grafico a barre e una nuvola di parole in `outputs` (oppure `COURSE_OUTPUT_DIR`). Non sovrascrive mai l'illustrazione tracciata. Il [notebook di riferimento](solution/notebook.ipynb) analizza l'apprendimento automatico; le classifiche dipendono dall'articolo recuperato. Confronta almeno tre frasi e spiega perché un punteggio delle parole chiave non è una conclusione scientifica.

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