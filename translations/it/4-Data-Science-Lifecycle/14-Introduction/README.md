# Introduzione alla scienza dei dati Lifecycle

|![ Sketchnote di [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/it/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Introduzione al ciclo di vita della scienza dei dati - _Sketchnote di [@nitya](https://twitter.com/nitya)_ |

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Obiettivi di apprendimento e prerequisiti

Sviluppa quanto appreso nelle lezioni 1–8: distingui le decisioni di acquisizione, elaborazione e manutenzione;
formula domande misurabili per gli stakeholder e valuta se un set di dati consente di rispondere
a tali domande. L’esercizio utilizza il file CSV dei taxi incluso nel corso e le basi di pandas apprese nella lezione 7
(oppure un programma per visualizzare fogli di calcolo). Non è necessario un account cloud.

A questo punto probabilmente avrai capito che la scienza dei dati è un processo. Questo processo può essere suddiviso in 5 fasi:

- Acquisizione
- Elaborazione
- Analisi
- Comunicazione
- Manutenzione


Questa lezione si concentra su 3 parti del ciclo di vita: acquisizione, elaborazione e manutenzione.

![Diagramma del ciclo di vita della scienza dei dati](../../../../translated_images/it/data-science-lifecycle.a1e362637503c4fb.webp)
> Foto di [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Acquisizione

Prima di iniziare l’esercizio, usa l’ambiente Python del corso e apri
`notebook.ipynb` con questa directory della lezione come directory di lavoro. Non serve un account
Azure: l’esempio dei taxi è già incluso nel repository.

La prima fase del ciclo di vita è molto importante, perché le fasi successive dipendono da essa. In pratica, combina due fasi in una: acquisire i dati e definire lo scopo e i problemi da affrontare. 
Definire gli obiettivi del progetto richiede una comprensione più approfondita del problema o della domanda. Per prima cosa, dobbiamo individuare e coinvolgere le persone che hanno bisogno di risolvere il problema. Potrebbero essere stakeholder aziendali o sponsor del progetto, che possono aiutare a identificare chi o che cosa trarrà beneficio dal progetto, nonché che cosa serve e perché. Un obiettivo ben definito dovrebbe essere misurabile e quantificabile, così da stabilire un risultato accettabile. 

Domande che potrebbe porsi un data scientist:

-	Questo problema è già stato affrontato? Che cosa è stato scoperto?
-	Lo scopo e l’obiettivo sono chiari a tutte le persone coinvolte?
-	Ci sono ambiguità? Come si possono ridurre?
-	Quali sono i vincoli?
-	Come potrebbe essere il risultato finale?
-	Quante risorse (in termini di tempo, persone e capacità di calcolo,) sono disponibili?

Il passo successivo consiste nell’individuare e raccogliere i dati necessari per raggiungere gli obiettivi definiti e infine esplorarli. In questa fase di acquisizione, i data scientist devono anche valutare la quantità e la qualità dei dati. È necessaria un’esplorazione preliminare dei dati per verificare che quelli acquisiti consentano di raggiungere il risultato desiderato.  

Domande che un data scientist potrebbe porsi sui dati:

-	Quali dati ho già a disposizione?
-	A chi appartengono questi dati?
-	Quali sono i problemi legati alla privacy? 
-	Ho dati sufficienti per risolvere questo problema?
-	La qualità dei dati è adeguata per questo problema?
-	Se dai dati ricavo ulteriori informazioni, dovremmo valutare la possibilità di modificare o ridefinire gli obiettivi?

## Elaborazione

La fase di elaborazione del ciclo di vita si concentra sull’individuazione di schemi nei dati e sulla modellazione. Alcune tecniche utilizzate in questa fase richiedono metodi statistici per individuare gli schemi. In genere, per una persona sarebbe un compito laborioso da svolgere su un set di dati di grandi dimensioni, quindi ci si affida ai computer per eseguire il lavoro più pesante e accelerare il processo. In questa fase si incontrano anche la scienza dei dati e il machine learning. Come hai appreso nella prima lezione, il machine learning è il processo di creazione di modelli per comprendere i dati. I modelli rappresentano le relazioni tra le variabili nei dati e aiutano a prevedere i risultati.

Le tecniche più comuni usate in questa fase sono trattate nel programma ML for Beginners. Segui i link per saperne di più:

- [Classificazione](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): organizzare i dati in categorie per utilizzarli in modo più efficiente.
- [Clustering](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): raggruppare i dati in gruppi simili.
- [Regressione](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): determinare le relazioni tra le variabili per prevedere o stimare i valori.

## Manutenzione

Nel diagramma del ciclo di vita, potresti aver notato che la manutenzione si colloca tra l’acquisizione e l’elaborazione. La manutenzione è un processo continuo di gestione, archiviazione e protezione dei dati durante un progetto e va tenuta in considerazione per tutta la sua durata. 

### Archiviazione dei dati

Le scelte su come e dove archiviare i dati possono influire sui costi di archiviazione e sulle prestazioni, come la velocità di accesso ai dati. È improbabile che queste decisioni vengano prese da un data scientist da solo, ma potrebbe dover scegliere come lavorare con i dati in base al modo in cui sono archiviati.

Ecco alcuni aspetti dei moderni sistemi di archiviazione dei dati che possono influenzare queste scelte: 

**In locale, fuori sede o nel cloud pubblico o privato**

**In locale** significa ospitare e gestire i dati su un’infrastruttura presso la sede della tua organizzazione; **fuori sede** significa ospitarli altrove. I provider di cloud pubblico condividono l’infrastruttura sottostante tra i clienti, separandone logicamente le risorse. È comunque necessario scegliere regioni appropriate, controlli di accesso, impostazioni di conservazione e misure di protezione dei dati: usare il cloud non elimina queste responsabilità. Un cloud privato è destinato a una sola organizzazione e può essere ospitato in sede o fuori sede. Approfondirai queste opzioni nelle [lezioni sul cloud](../../5-Data-Science-In-Cloud/README.md).

**Dati freddi e caldi**

Quando addestri i tuoi modelli, potresti aver bisogno di più dati di addestramento. Se sei soddisfatto del modello, arriveranno altri dati che gli consentiranno di svolgere il proprio compito. In ogni caso, i costi di archiviazione e accesso ai dati aumentano man mano che se ne accumulano di più. Separare i dati usati raramente, detti dati freddi, da quelli consultati spesso, detti dati caldi, può essere una soluzione di archiviazione meno costosa, tramite servizi hardware o software. Se occorre accedere ai dati freddi, il recupero potrebbe richiedere un po’ più di tempo rispetto ai dati caldi.

### Gestione dei dati

Lavorando con i dati, potresti scoprire che alcuni devono essere puliti utilizzando tecniche trattate nella lezione dedicata alla [preparazione dei dati](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) per creare modelli accurati. Quando arrivano nuovi dati, potrebbero essere necessari alcuni degli stessi strumenti per mantenere costante la qualità. Alcuni progetti prevedono l’uso di uno strumento automatizzato per la pulizia, l’aggregazione e la compressione dei dati prima che vengano spostati nella loro destinazione finale. Azure Data Factory è un esempio di questo tipo di strumenti.

### Protezione dei dati

Uno degli obiettivi principali della protezione dei dati è garantire che chi ci lavora possa controllare quali dati vengono raccolti e in quale contesto vengono utilizzati. Proteggere i dati significa limitare l’accesso alle sole persone che ne hanno bisogno, rispettare le leggi e i regolamenti locali e mantenere standard etici, come illustrato nella [lezione sull’etica](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Ecco alcune misure di sicurezza che un team potrebbe adottare:

- Verificare che tutti i dati siano crittografati
- Informare i clienti su come vengono utilizzati i loro dati
- Revocare l’accesso ai dati a chi ha lasciato il progetto 
- Consentire solo a determinati membri del progetto di modificare i dati


## 🚀 Sfida

Esistono molte versioni del ciclo di vita della scienza dei dati. I nomi e il numero di fasi possono variare, ma tutte includono gli stessi processi descritti in questa lezione.

Esplora il [ciclo di vita del Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) e il [processo standard intersettoriale per il data mining](https://www.datascience-pm.com/crisp-dm-2/). Indica 3 somiglianze e differenze tra i due.

|Team Data Science Process (TDSP)|Processo standard intersettoriale per il data mining (CRISP-DM)|
|--|--|
|![Ciclo di vita della scienza dei dati del team](../../../../translated_images/it/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Immagine della Data Science Process Alliance](../../../../translated_images/it/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Immagine di [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Immagine di [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Ripasso e studio autonomo

L’applicazione del ciclo di vita della scienza dei dati coinvolge diversi ruoli e attività, alcuni dei quali possono concentrarsi su parti specifiche di ciascuna fase. Il Team Data Science Process offre alcune risorse che spiegano i tipi di ruoli e attività che si possono incontrare in un progetto.

* [Ruoli e attività del Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Eseguire attività di scienza dei dati: esplorazione, modellazione e distribuzione](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Esercizio

[Valutazione di un set di dati](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->