# Introduzione alla scienza dei dati in the Cloud

|![ Sketchnote di [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/it/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| La scienza dei dati nel cloud: introduzione - _Sketchnote di [@nitya](https://twitter.com/nitya)_ |


In questa lezione imparerai i principi fondamentali del cloud, poi scoprirai perché può essere interessante usare i servizi cloud per eseguire i tuoi progetti di data science e vedremo alcuni esempi di progetti di data science eseguiti nel cloud. 


## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Che cos’è il cloud?

Il cloud, o cloud computing, consiste nell’erogazione via Internet di un’ampia gamma di servizi informatici ospitati su un’infrastruttura, con pagamento in base al consumo. I servizi includono soluzioni come archiviazione, database, rete, software, analisi e servizi intelligenti. 

In genere distinguiamo i cloud pubblici, privati e ibridi nel modo seguente: 

* Cloud pubblico: un cloud pubblico è di proprietà e gestione di un fornitore di servizi cloud di terze parti, che mette le proprie risorse di calcolo a disposizione del pubblico tramite Internet. 
* Cloud privato: si riferisce alle risorse di cloud computing utilizzate esclusivamente da una singola azienda o organizzazione, con servizi e infrastruttura gestiti su una rete privata. 
* Cloud ibrido: collega l’infrastruttura di un cloud privato o locale ai servizi di un cloud pubblico, consentendo alle organizzazioni di scegliere dove collocare i diversi carichi di lavoro e dati.

La maggior parte dei servizi di cloud computing rientra in tre categorie: Infrastructure as a Service (IaaS), Platform as a Service (PaaS) e Software as a Service (SaaS).

* Infrastructure as a Service (IaaS): gli utenti noleggiano un’infrastruttura IT, come server e macchine virtuali (VM), archiviazione, reti e sistemi operativi 
* Platform as a Service (PaaS): gli utenti noleggiano un ambiente per sviluppare, testare, distribuire e gestire applicazioni software. Non devono preoccuparsi di configurare o gestire l’infrastruttura sottostante di server, archiviazione, rete e database necessaria per lo sviluppo. 
* Software as a Service (SaaS): gli utenti accedono alle applicazioni software tramite Internet, su richiesta e in genere con un abbonamento. Non devono preoccuparsi dell’hosting e della gestione dell’applicazione software, dell’infrastruttura sottostante o della manutenzione, come gli aggiornamenti del software e l’applicazione delle patch di sicurezza. 

Alcuni dei maggiori fornitori di servizi cloud sono Amazon Web Services, Google Cloud Platform e Microsoft Azure.

La responsabilità è condivisa: anche quando un provider gestisce i server e gli aggiornamenti del software
, restano comunque a tuo carico le autorizzazioni appropriate per i dati, i controlli di accesso,
le decisioni di configurazione e conservazione. Il pagamento in base al consumo non è un limite di spesa.
L’archiviazione e un endpoint di inferenza predisposto possono continuare a generare costi anche quando non è in esecuzione alcun processo di
addestramento.

## Perché scegliere il cloud per la data science? 

Gli sviluppatori e i professionisti IT scelgono di lavorare con il cloud per molti motivi, tra cui i seguenti:

* Innovazione: puoi potenziare le tue applicazioni integrando direttamente al loro interno servizi innovativi creati dai fornitori di servizi cloud.
* Flessibilità: paghi solo i servizi di cui hai bisogno e puoi scegliere tra un’ampia gamma di servizi. In genere paghi in base al consumo e adatti i servizi alle tue esigenze in evoluzione. 
* Budget: non devi effettuare investimenti iniziali per acquistare hardware e software, allestire e gestire data center locali; puoi semplicemente pagare ciò che utilizzi. 
* Scalabilità: le tue risorse possono adattarsi alle esigenze del progetto; le tue applicazioni possono quindi utilizzare più o meno potenza di calcolo, archiviazione e larghezza di banda, adeguandosi in qualsiasi momento ai fattori esterni. 
* Produttività: puoi concentrarti sulla tua attività invece di dedicare tempo a compiti che possono essere gestiti da altri, come la gestione dei data center. 
* Affidabilità: il cloud computing offre diversi modi per eseguire continuamente il backup dei dati e puoi predisporre piani di ripristino di emergenza per garantire la continuità della tua attività e dei tuoi servizi, anche in tempi di crisi.
* Sicurezza: puoi usufruire di criteri, tecnologie e controlli che rafforzano la sicurezza del tuo progetto. 

 Questi sono alcuni dei motivi più comuni per cui le persone scelgono di utilizzare i servizi cloud. Ora che abbiamo capito meglio che cos’è il cloud e quali sono i suoi principali vantaggi, analizziamo più da vicino il lavoro dei data scientist e degli sviluppatori che lavorano con i dati e vediamo come il cloud può aiutarli ad affrontare alcune delle sfide che potrebbero incontrare: 

* Archiviare grandi quantità di dati: invece di acquistare, gestire e proteggere server di grandi dimensioni, puoi archiviare i dati direttamente nel cloud, usando soluzioni come Azure Cosmos DB, Azure SQL Database e Azure Data Lake Storage.
* Eseguire l’integrazione dei dati: l’integrazione dei dati è una parte essenziale della data science, che consente di passare dalla raccolta dei dati all’azione. Grazie ai servizi di integrazione dei dati offerti nel cloud, puoi raccogliere, trasformare e integrare dati provenienti da diverse fonti in un unico data warehouse, usando Data Factory. 
* Elaborare i dati: l’elaborazione di grandi quantità di dati richiede molta potenza di calcolo e non tutti hanno accesso a macchine abbastanza potenti. Per questo molti scelgono di sfruttare direttamente l’enorme potenza di calcolo del cloud per eseguire e distribuire le proprie soluzioni. 
* Usare i servizi di analisi dei dati: servizi cloud come Azure Synapse Analytics, Azure Stream Analytics e Azure Databricks ti aiutano a trasformare i dati in informazioni utili su cui agire. 
* Usare servizi di machine learning e di intelligenza dei dati: invece di partire da zero, puoi usare gli algoritmi di machine learning offerti dal provider cloud, con servizi come AzureML. Puoi anche usare servizi cognitivi come la conversione da voce a testo, la sintesi vocale, la visione artificiale e altro ancora.

## Obiettivi di apprendimento e prerequisiti

Basarsi sul ciclo di vita dei dati per spiegare quando il calcolo remoto e l’archiviazione/sono utili,
confrontare le responsabilità e i costi dei servizi cloud e stabilire quando è sufficiente un’analisi locale. Questa è una lezione di lettura e
ricerca: non sono richiesti account, distribuzioni/o risorse a pagamento. Le due lezioni successive restano incentrate su Azure Machine
Learning per il machine learning classico su dati tabellari.
sono previste.

## Esempi di data science nel cloud 

Rendiamo il discorso più concreto esaminando un paio di scenari. 
 
### Analisi del sentiment in tempo reale sui social media

Questa è un’illustrazione storica di un’architettura, non un esercizio eseguibile. Alla data della
revisione del corso (11 dicembre 2026), i dati in tempo reale di X/Twitter richiedono separatamente l’accesso API
verificato, oltre a decisioni relative ai termini, alla privacy/e al consenso. Anche le risorse di streaming di Azure
possono comportare costi. Non predisporle per l’attività di ricerca di questa lezione
; per illustrare la progettazione, usa un campione statico con licenza appropriata.

Cominceremo con uno scenario comunemente studiato da chi si avvicina al machine learning: l’analisi del sentiment sui social media in tempo reale. 

Immagina di gestire un sito web di notizie e di voler sfruttare i dati in tempo reale per capire quali contenuti potrebbero interessare ai tuoi lettori. Per scoprirlo, puoi creare un programma che esegue un’analisi del sentiment in tempo reale sui post di Twitter relativi ad argomenti pertinenti per i tuoi lettori. 

Gli indicatori chiave da esaminare sono il volume di tweet su argomenti specifici ((hashtag)) e il sentiment, determinato con strumenti di analisi che valutano il sentiment relativo agli argomenti specificati. 

I passaggi necessari per realizzare questo progetto sono i seguenti: 

* Creare un hub eventi per lo streaming dei dati in ingresso, che raccolga i dati da Twitter 
* Configurare e avviare un’applicazione client Twitter, che richiama le API di streaming di Twitter 
* Creare un processo di Stream Analytics 
* Specificare l’input e la query del processo 
* Creare un sink di output e specificare l’output del processo 
* Avviare il processo 

Per visualizzare l’intero processo, consulta la [documentazione](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Analisi di articoli scientifici

Vediamo un altro esempio di progetto realizzato da [Dmitry Soshnikov](http://soshnikov.com), uno degli autori di questo programma di studi. 

Dmitry ha creato uno strumento che analizza articoli scientifici sul COVID. Esaminando questo progetto, vedrai come creare uno strumento che estrae conoscenze dagli articoli scientifici, ricava informazioni utili e aiuta i ricercatori a esplorare in modo efficiente grandi raccolte di articoli.

Vediamo i diversi passaggi utilizzati: 

* Estrazione e pre-elaborazione delle informazioni con [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Uso di [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) per parallelizzare l’elaborazione
* Archiviazione e interrogazione delle informazioni con [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Creazione di un dashboard interattivo per esplorare e visualizzare i dati con Power BI

Per vedere il processo completo, visita il [blog di Dmitry](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Come puoi vedere, possiamo sfruttare i servizi cloud in molti modi per svolgere attività di data science. 

## Nota a piè di pagina

Fonti:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Quiz post-lezione

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Compito

[Ricerca di mercato](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->