# Introduzione all’etica dei dati

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/it/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Etica della scienza dei dati - _Sketchnote di [@nitya](https://twitter.com/nitya)_ |

---

Siamo tutti cittadini dei dati in un mondo datificato.

I mercati dei dati consentono alle organizzazioni di scambiare set di dati. In qualità di **sviluppatori di app**, possiamo integrare nelle esperienze utente informazioni basate sui dati e automazione basata su algoritmi, ma la disponibilità non implica autorizzazione, qualità o adeguatezza. Dobbiamo anche considerare i potenziali danni quando gli algoritmi vengono usati su larga scala.

Per gli **scienziati dei dati**, le raccolte estese di dati personali e comportamentali rendono possibile una profilazione dettagliata. Questi profili possono influenzare le decisioni senza che le persone capiscano come. Ciò solleva interrogativi in merito alla privacy, all’autonomia, al consenso informato e alla necessità stessa di raccogliere i dati. I principi qui presentati non dipendono da una specifica previsione sui volumi mondiali di dati.

L’etica dei dati è costituita da _necessarie linee guida_ per la scienza e l’ingegneria dei dati, che ci aiutano a ridurre al minimo i potenziali danni e le conseguenze indesiderate. La seguente illustrazione Gartner del 2020 è un esempio storico dell’interesse del settore per questi temi, non una previsione attuale.

![Il ciclo dell’hype dell’IA di Gartner - 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

In questa lezione esploreremo l’affascinante ambito dell’etica dei dati: dai concetti fondamentali e dalle sfide ai casi di studio e ai concetti di IA applicata, come la governance, che aiutano a stabilire una cultura etica nei team e nelle organizzazioni che lavorano con dati e IA.




## Obiettivi di apprendimento e prerequisiti

Partendo dal processo di scienza dei dati della lezione 01, individueremo le persone interessate, distingueremo le questioni etiche dagli accertamenti giuridici e proporremo misure di tutela pratiche. Non sono richiesti programmazione né un account. Gli esempi storici illustrano i principi; non costituiscono consulenza legale aggiornata.

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Definizioni di base

Iniziamo comprendendo la terminologia di base.

La parola «etica» deriva dalla [parola greca «ethikos»](https://en.wikipedia.org/wiki/Ethics) (e dalla sua radice «ethos») che significa _carattere o natura morale_. 

**L’etica** riguarda i valori condivisi e i principi morali che regolano il nostro comportamento nella società. L’etica non si basa sulle leggi, bensì su
norme ampiamente condivise su ciò che è «giusto e sbagliato». Tuttavia, le considerazioni etiche possono influenzare le iniziative di governance aziendale e le normative governative, che creano maggiori incentivi al rispetto delle regole.

**L’etica dei dati** è una [nuova branca dell’etica](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) che «studia e valuta i problemi morali relativi a _dati, algoritmi e pratiche correlate_". Qui, il termine **"dati"** si riferisce alle attività di generazione, registrazione, cura, elaborazione, diffusione, condivisione e utilizzo; **"algoritmi"** si riferisce all’IA, agli agenti, all’apprendimento automatico e ai robot; e **"pratiche"** si riferisce a temi quali innovazione responsabile, programmazione, hacking e codici etici».

**L’etica applicata** è l’ [applicazione pratica delle considerazioni morali](https://en.wikipedia.org/wiki/Applied_ethics). È il processo di indagine delle questioni etiche nelle _azioni, nei prodotti e nei processi del mondo reale_, e di adozione di misure correttive per mantenerli in linea con i nostri valori etici.

**La cultura etica** riguarda il [_rendere operativa_ l’etica applicata](https://hbr.org/2019/05/how-to-design-an-ethical-organization) per garantire che i nostri principi e le nostre pratiche etici siano adottati in modo coerente e scalabile in tutta l’organizzazione. Le culture etiche di successo definiscono principi etici validi per tutta l’organizzazione, offrono incentivi significativi al rispetto delle regole e rafforzano le norme etiche incoraggiando e promuovendo i comportamenti auspicati a ogni livello dell’organizzazione.


## Concetti di etica

In questa sezione parleremo di concetti come **valori condivisi** (principi) e **sfide etiche** (problemi) relativi all’etica dei dati, ed esamineremo **casi di studio** che aiutano a comprendere questi concetti in contesti reali.

### 1. Principi etici

Ogni strategia di etica dei dati inizia definendo i _principi etici_ : i «valori condivisi» che descrivono i comportamenti accettabili e guidano le azioni conformi nei nostri progetti di dati e IA. È possibile definirli a livello individuale o di team. Tuttavia, la maggior parte delle grandi organizzazioni li delinea in una _dichiarazione di intenti o in un quadro di IA etica_ definito a livello aziendale e applicato in modo coerente da tutti i team.

**Esempio:** La dichiarazione di intenti di Microsoft per un’ [IA responsabile](https://www.microsoft.com/en-us/ai/responsible-ai) afferma: _"Ci impegniamo a promuovere un’IA basata su principi etici che mettano le persone al primo posto"_ e individua i 6 principi etici descritti nel quadro seguente:

![IA responsabile in Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Esaminiamo brevemente questi principi. _Trasparenza_ e _responsabilità_ sono valori fondamentali su cui si basano gli altri principi: iniziamo quindi da qui:

* [**Responsabilità**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) rende i professionisti _responsabili_ delle proprie attività relative ai dati e all’IA e del rispetto di questi principi etici.
* [**La trasparenza**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) garantisce che le azioni relative ai dati e all’IA siano _comprensibili_ (interpretabili) dagli utenti, spiegando cosa c’è dietro alle decisioni e perché sono state prese.
* [**Equità**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) si concentra sul garantire che l’IA tratti _tutte le persone_ in modo equo, affrontando eventuali pregiudizi sociotecnici sistemici o impliciti presenti nei dati e nei sistemi.
* [**Affidabilità e sicurezza**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) garantiscono che l’IA si comporti _in modo coerente_ con i valori definiti, riducendo al minimo i potenziali danni o le conseguenze indesiderate.
* [**Privacy e sicurezza**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) riguardano la comprensione della provenienza dei dati e la fornitura agli utenti di _tutele della privacy dei dati e delle protezioni correlate_ .
* [**Inclusività**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) significa progettare soluzioni di IA con intenzionalità e adattarle per soddisfare _un’ampia gamma di esigenze umane_ e capacità.

> 🚨 Rifletti su quale potrebbe essere la tua dichiarazione di intenti in materia di etica dei dati. Esamina i quadri di riferimento sull’IA etica di altre organizzazioni: ecco alcuni esempi di [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles)e [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Quali valori condivisi hanno in comune? In che modo questi principi si rapportano al prodotto di IA o al settore in cui operano?

### 2. Sfide etiche

Una volta definiti i principi etici, il passo successivo consiste nel valutare le nostre attività relative ai dati e all’IA per verificare che siano in linea con quei valori condivisi. Considera le tue attività in due categorie: _raccolta dei dati_ e _progettazione degli algoritmi_. 

La raccolta dei dati probabilmente coinvolgerà **dati personali** o informazioni di identificazione personale ((PII)) riferite a persone viventi identificabili. Sono inclusi [diversi elementi di dati non personali](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) che _nel loro insieme_ identificano una persona. Le sfide etiche possono riguardare la _privacy dei dati_, _proprietà dei dati_, e temi correlati come il _consenso informato_ e i _diritti di proprietà intellettuale_ degli utenti.

La progettazione degli algoritmi comporta la raccolta e la cura di **set di dati**, da usare poi per addestrare e distribuire **modelli di dati** che prevedono risultati o automatizzano decisioni in contesti reali. Le sfide etiche possono derivare da _distorsioni nei set di dati_, _problemi di_ qualità dei dati, _iniquità_ e _rappresentazioni fuorvianti_ negli algoritmi, compresi alcuni problemi di natura sistemica.

In entrambi i casi, le sfide etiche evidenziano gli ambiti in cui le nostre azioni potrebbero entrare in conflitto con i valori condivisi. Per individuare, attenuare, ridurre al minimo o eliminare questi problemi, dobbiamo porci domande morali a cui rispondere «sì» o/«no» in relazione alle nostre azioni e, se necessario, adottare misure correttive. Esaminiamo alcune sfide etiche e le domande morali che sollevano:


#### 2.1 Proprietà dei dati

La raccolta dei dati spesso riguarda dati personali che possono identificare gli interessati. [La proprietà dei dati](https://permission.io/blog/data-ownership) riguarda il _controllo_ e i [_diritti degli utenti_](https://permission.io/blog/data-ownership) relativi alla creazione, all’elaborazione e alla diffusione dei dati. 

Le domande morali che dobbiamo porci sono: 

 * Chi è proprietario dei dati? (l’utente o l’organizzazione)
 * Quali diritti hanno gli interessati? (es.: accesso, cancellazione, portabilità)
 * Quali diritti hanno le organizzazioni? (es.: rettificare recensioni dannose degli utenti)

#### 2.2 Consenso informato

[Il consenso informato](https://legaldictionary.net/informed-consent/) definisce l’atto con cui gli utenti acconsentono a un’azione, (come la raccolta dei dati,) con una _piena consapevolezza_ dei fatti rilevanti, tra cui lo scopo, i potenziali rischi e le alternative. 

Ecco alcune domande da approfondire:

 * L’utente, ovvero (l’interessato,) ha dato il permesso di acquisire e utilizzare i dati?
 * L’utente ha compreso lo scopo per cui i dati sono stati acquisiti?
 * L’utente ha compreso i potenziali rischi legati alla propria partecipazione?

#### 2.3 Proprietà intellettuale

[La proprietà intellettuale](https://en.wikipedia.org/wiki/Intellectual_property) si riferisce a creazioni immateriali frutto dell’ingegno umano che possono _avere valore economico_ per individui o imprese. 

Ecco alcune domande da approfondire:

 * I dati raccolti avevano valore economico per un utente o un’impresa?
 * L’ **utente** detiene diritti di proprietà intellettuale su questi dati?
 * L’ **organizzazione** detiene diritti di proprietà intellettuale su questi dati?
 * Se questi diritti esistono, come li tuteliamo?

#### 2.4 Privacy dei dati

[La privacy dei dati](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) o privacy delle informazioni si riferisce alla tutela della riservatezza degli utenti e della loro identità in relazione alle informazioni di identificazione personale. 

Ecco alcune domande da approfondire:

 * I dati (personali) degli utenti sono protetti da attacchi informatici e fughe di dati?
 * I dati degli utenti sono accessibili solo agli utenti e nei contesti autorizzati?
 * L’anonimato degli utenti è tutelato quando i dati vengono condivisi o diffusi?
 * È possibile reidentificare qualcuno collegando questo set di dati ad altre informazioni?


#### 2.5 Diritto all’oblio

Il [diritto all’oblio](https://en.wikipedia.org/wiki/Right_to_be_forgotten) o [diritto alla cancellazione](https://www.gdpreu.org/right-to-be-forgotten/) offre agli utenti un’ulteriore protezione dei dati personali. In particolare, conferisce loro il diritto di richiedere la cancellazione o la rimozione dei dati personali dalle ricerche su Internet e da altri luoghi, _in circostanze specifiche_ consentendo loro di ricominciare da capo online, senza che le azioni passate vengano usate contro di loro.

Ecco alcune domande da approfondire:

 * Il sistema consente agli interessati di richiedere la cancellazione dei dati?
 * La revoca del consenso dell’utente dovrebbe attivare la cancellazione automatica?
 * I dati sono stati raccolti senza consenso o con mezzi illeciti?
 * Rispettiamo le normative governative sulla privacy dei dati?


#### 2.6 Distorsioni nei set di dati

Le distorsioni nei set di dati, o [distorsioni nella raccolta](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) riguardano la selezione di un _sottoinsieme non rappresentativo_ di dati per lo sviluppo degli algoritmi, con la possibilità di produrre risultati iniqui per gruppi diversi. Tra i tipi di distorsione figurano quelle di selezione o campionamento, da autoselezione e strumentali. 

Ecco alcune domande da approfondire:

 * Abbiamo reclutato un gruppo rappresentativo di interessati?
 * Abbiamo verificato la presenza di varie distorsioni nel set di dati raccolto o curato?
 * Possiamo attenuare o rimuovere le distorsioni individuate?

#### 2.7 Qualità dei dati

[La qualità dei dati](https://lakefs.io/data-quality-testing/) valuta la validità del set di dati curato usato per sviluppare gli algoritmi, verificando che le caratteristiche e i record soddisfino i requisiti di accuratezza e coerenza necessari per lo scopo dell’IA.

Ecco alcune domande da approfondire:

 * Abbiamo acquisito _caratteristiche_ valide per il nostro caso d’uso?
 * I dati sono stati acquisiti _in modo coerente_ da fonti diverse?
 * Il set di dati è _completo_ per condizioni o scenari diversi?
 * Le informazioni acquisite rispecchiano la realtà in modo _accurato_ ?

#### 2.8 Equità degli algoritmi

[L’equità degli algoritmi](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) verifica se la progettazione dell’algoritmo discrimina sistematicamente specifici sottogruppi di interessati, causando [potenziali danni](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) nella _distribuzione_ (quando a quel gruppo vengono negati o sottratti risorse) e nella _qualità del servizio_ (quando l’IA è meno accurata per alcuni sottogruppi che per altri.). 

Ecco alcune domande da approfondire:

 * Abbiamo valutato l’accuratezza del modello per sottogruppi e condizioni diversi?
 * Abbiamo esaminato attentamente il sistema per individuare potenziali danni, (ad esempio stereotipi?)?
 * Possiamo modificare i dati o riaddestrare i modelli per attenuare i danni individuati?

Esamina risorse come le [liste di controllo sull’equità dell’IA](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) per saperne di più.

#### 2.9 Rappresentazione fuorviante

[La rappresentazione fuorviante dei dati](https://www.sciencedirect.com/topics/computer-science/misrepresentation) consiste nel chiedersi se stiamo comunicando in modo ingannevole informazioni ricavate da dati riportati onestamente, al fine di sostenere una narrazione desiderata. 

Ecco alcune domande da approfondire:

 * Stiamo riportando dati incompleti o inesatti?
 * Stiamo visualizzando i dati in modo da indurre a conclusioni fuorvianti?
 * Stiamo usando tecniche statistiche selettive per manipolare i risultati?
 * Esistono spiegazioni alternative che potrebbero portare a una conclusione diversa?

#### 2.10 Libertà di scelta

L’ [illusione della libertà di scelta](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) si verifica quando le «architetture di scelta» dei sistemi usano algoritmi decisionali per spingere le persone verso un risultato preferito, dando però l’impressione di offrire loro opzioni e controllo. Questi [dark pattern](https://www.darkpatterns.org/) possono causare danni sociali ed economici agli utenti. Poiché le decisioni degli utenti incidono sui profili comportamentali, queste azioni possono influenzare le scelte future e amplificare o estendere l’impatto di tali danni.

Ecco alcune domande da approfondire:

 * L’utente ha compreso le implicazioni di quella scelta?
 * L’utente era consapevole delle (alternative) e dei pro e contro di ciascuna?
 * L’utente può revocare in seguito una scelta automatizzata o influenzata?

### 3. Casi di studio

Per contestualizzare queste sfide etiche nel mondo reale, è utile esaminare casi di studio che evidenziano i potenziali danni e le conseguenze per gli individui e la società quando simili violazioni etiche vengono ignorate. 

Ecco alcuni esempi:

| Sfida etica | Caso di studio  | 
|--- |--- |
| **Consenso informato** | 1972 - [Studio sulla sifilide di Tuskegee](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) - Agli uomini afroamericani che parteciparono allo studio fu promessa assistenza medica gratuita _ma furono ingannati_ dai ricercatori, che non li informarono della diagnosi né della disponibilità di cure. Molti partecipanti morirono e furono coinvolti anche i loro partner o figli; lo studio durò 40 anni. | 
| **Privacy dei dati** |  2007 - Il [premio dati di Netflix](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) fornì ai ricercatori _10 milioni di valutazioni di film anonimizzate di 50.000 clienti_ per contribuire a migliorare gli algoritmi di raccomandazione. Tuttavia, i ricercatori riuscirono a correlare i dati anonimizzati con dati identificativi personali presenti in _dataset esterni_ (ad es., i commenti su IMDb) — di fatto «de-anonimizzando» alcuni abbonati Netflix.|
| **Distorsione nella raccolta**  | 2013 - La città di Boston [sviluppò Street Bump](https://www.boston.gov/transportation/street-bump), un'app che permetteva ai cittadini di segnalare le buche, fornendo alla città dati migliori sulla rete stradale per individuare e risolvere i problemi. Tuttavia, [le persone appartenenti a fasce di reddito più basse avevano meno accesso ad auto e telefoni](https://hbr.org/2013/04/the-hidden-biases-in-big-data), rendendo invisibili nell'app i problemi della rete stradale che le riguardavano. Gli sviluppatori collaborarono con accademici per affrontare i problemi di _accesso equo e divario digitale_ in un'ottica di equità. |
| **Equità algoritmica** | 2018 - Lo studio [Gender Shades](http://gendershades.org/overview.html) ha misurato le differenze nei tassi di errore tra i gruppi valutati in base al tono della pelle e al genere binario nei classificatori commerciali. Nel 2019, reclami separati riguardanti l'Apple Card hanno sollevato dubbi sull'equità; l' [indagine del 2021 dell'autorità di regolamentazione di New York](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) non **ha** rilevato prove di discriminazione illecita, ma ha individuato carenze in materia di trasparenza e assistenza clienti. È importante distinguere tra un'accusa, una disparità misurata e una conclusione giuridica. |
| **Rappresentazione fuorviante dei dati** | 2020 - Il [Dipartimento della sanità pubblica della Georgia ha pubblicato grafici sul COVID-19](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) che sembravano fuorviare i cittadini sull'andamento dei casi confermati, ordinando sull'asse x i dati in modo non cronologico. Questo esempio illustra come si possano rappresentare i dati in modo fuorviante ricorrendo a espedienti di visualizzazione. |
| **Illusione della libera scelta** | 2020 - L'app didattica [ABCmouse ha pagato $10 milioni di dollari per risolvere una controversia con la FTC](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) in cui i genitori erano indotti a pagare abbonamenti che non potevano annullare. Questo esempio illustra l'uso di modelli ingannevoli nelle architetture di scelta, che spingono gli utenti verso scelte potenzialmente dannose. |
| **Privacy dei dati e diritti degli utenti** | 2021 - Le notizie sui [dati di oltre 530 milioni di utenti esposti su Facebook](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) hanno sollevato interrogativi in materia di notifica e trasparenza. Ciò non era la causa della distinta [2019 $sanzione di 5 miliardi di dollari della FTC per violazioni della privacy](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Occorre distinguere tra fatti documentati, conclusioni giuridiche e la propria valutazione etica. |

Vuoi approfondire altri casi di studio? Dai un'occhiata a queste risorse:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - dilemmi etici in diversi settori. 
* [corso di etica della scienza dei dati](https://www.coursera.org/learn/data-science-ethics#syllabus) - approfondimento su casi di studio fondamentali.
* [Casi in cui le cose sono andate storte](https://deon.drivendata.org/examples/) - elenco di controllo Deon con esempi

> 🚨 Ripensa ai casi di studio che hai incontrato: hai vissuto o subito un'esperienza simile di sfida etica nella tua vita? Ti viene in mente almeno un altro caso di studio che illustri una delle sfide etiche discusse in questa sezione?

## Etica applicata

Abbiamo parlato di concetti etici, sfide e casi di studio nel mondo reale. Ma da dove cominciamo ad _applicare_ principi e pratiche etiche ai nostri progetti? E come possiamo _rendere operative_ queste pratiche per migliorare la governance? Esploriamo alcune soluzioni concrete: 

### 1. Codici professionali

I codici professionali offrono alle organizzazioni un'opzione per «incentivare» i membri a sostenere i propri principi etici e la propria missione. I codici sono _linee guida morali_ per la condotta professionale, che aiutano dipendenti o membri a prendere decisioni in linea con i principi della loro organizzazione. La loro efficacia dipende dalla conformità volontaria dei membri; tuttavia, molte organizzazioni offrono premi e sanzioni aggiuntivi per motivare i membri a rispettarli.

Ecco alcuni esempi:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Codice etico
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) Codice di condotta (istituito nel 2013)
 * [Codice etico e di condotta professionale dell'ACM](https://www.acm.org/code-of-ethics) (in vigore dal 1993)

> 🚨 Fai parte di un'organizzazione professionale di ingegneria o di scienza dei dati? Visita il suo sito per verificare se definisce un codice etico professionale. Cosa rivela questo sui suoi principi etici? In che modo «incentiva» i membri a rispettare il codice?

### 2. Liste di controllo etiche

Mentre i codici professionali definiscono i comportamenti _eticamente corretti_ richiesti a chi esercita la professione, presentano [limiti noti](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) per quanto riguarda l'applicazione, soprattutto nei progetti su larga scala. Molti esperti di scienza dei dati, invece, [sostengono l'uso di liste di controllo](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), che possono **collegare i principi alle pratiche** in modo più deterministico e concreto. 

Le liste di controllo trasformano le domande in attività «sì/no» che possono essere rese operative e monitorate nell'ambito dei flussi di lavoro standard per il rilascio dei prodotti. 

Ecco alcuni esempi:

 * [Deon](https://deon.drivendata.org/) - una lista di controllo etica per i dati, di uso generale, elaborata sulla base di [raccomandazioni del settore](https://deon.drivendata.org/#checklist-citations) e dotata di uno strumento a riga di comando per una facile integrazione.
 * [Lista di controllo per l'audit della privacy](https://cyber.harvard.edu/ecommerce/privacyaudit.html) - offre indicazioni generali sulle pratiche di gestione delle informazioni, considerando i rischi giuridici e sociali.
 * [Lista di controllo per l'equità dell'IA](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) - elaborata da professionisti dell'IA per favorire l'adozione e l'integrazione di verifiche di equità nei cicli di sviluppo dell'IA.
 * [22 domande sull'etica dei dati e dell'IA](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) - quadro più aperto, strutturato per l'esplorazione iniziale delle questioni etiche nella progettazione, nell'implementazione e nei contesti organizzativi.

### 3. Normative etiche

L'etica consiste nel definire valori condivisi e fare la cosa giusta _volontariamente_. **La conformità** consiste nel _rispettare la legge_ nei casi e nei limiti in cui è prevista. **La governance** comprende in senso lato tutti i modi in cui le organizzazioni operano per far rispettare i principi etici e conformarsi alle leggi vigenti.

Oggi, all'interno delle organizzazioni, la governance assume due forme. In primo luogo, consiste nel definire i principi dell' **IA etica** e stabilire pratiche per rendere operativa la loro adozione in tutti i progetti dell'organizzazione legati all'IA. In secondo luogo, consiste nel rispettare tutte le **normative sulla protezione dei dati** vigenti nelle regioni in cui opera.

Ecco alcuni esempi di normative sulla protezione dei dati e sulla privacy:

 * `1974`, [Legge statunitense sulla privacy](https://www.justice.gov/opcl/privacy-act-1974) - disciplina la _raccolta, l'uso e la divulgazione._ di informazioni personali da parte del governo federale.
 * `1996`, [Legge statunitense sulla portabilità e responsabilità dell'assicurazione sanitaria (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) - tutela i dati sanitari personali.
 * `1998`, [Legge statunitense sulla protezione della privacy online dei minori (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) - tutela la privacy dei dati dei minori di 13 anni.
 * `2018`, [Regolamento generale sulla protezione dei dati (GDPR)](https://gdpr-info.eu/) - garantisce diritti agli utenti e tutela i dati e la privacy.
 * `2018`, [Legge californiana sulla privacy dei consumatori (CCPA)](https://www.oag.ca.gov/privacy/ccpa) garantisce ai consumatori maggiori _diritti_ sui propri (dati) personali.
 * `2021`, la legge cinese [sulla protezione delle informazioni personali](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) è stata approvata ed è entrata in vigore il 1º novembre 2021. Si tratta di una tappa storica, non di una sintesi di tutti gli obblighi attualmente vigenti. Verifica la legge e le indicazioni dell'autorità di regolamentazione applicabili alla tua giurisdizione e alla data pertinente.

> 🚨 L'Unione europea ha definito il GDPR (Regolamento generale sulla protezione dei dati) che ancora oggi è una delle normative sulla privacy dei dati più influenti. Sapevi che definisce anche [8 diritti degli utenti](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) per tutelare la privacy digitale e i dati personali dei cittadini? Scopri quali sono e perché sono importanti.


### 4. Cultura etica

È importante notare che persiste un divario intangibile tra _la conformità_ (— fare quanto basta per rispettare «la lettera della legge» —) e affrontare [problemi sistemici](https://www.coursera.org/learn/data-science-ethics/home/week/4) (come l'irrigidimento, l'asimmetria informativa e l'iniquità distributiva) che possono accelerare la strumentalizzazione dell'IA. 

Per affrontare questi problemi occorrono [approcci collaborativi per definire culture etiche](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) che creino legami emotivi e valori condivisi coerenti _all'interno delle organizzazioni_ del settore. Ciò richiede una maggiore diffusione di [culture dell'etica dei dati formalizzate](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) nelle organizzazioni, che consentano a _chiunque_ di [tirare il cordoncino Andon](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (per sollevare tempestivamente questioni etiche) e di rendere _le valutazioni etiche_ (ad es., nelle assunzioni) un criterio fondamentale per la composizione dei team nei progetti di IA.

---

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Ripasso e studio individuale 

I corsi e i libri aiutano a comprendere i concetti e le sfide fondamentali dell'etica, mentre i casi di studio e gli strumenti aiutano ad applicare pratiche etiche in contesti reali. Ecco alcune risorse da cui iniziare.

* [Machine Learning For Beginners](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) - lezione sull'equità di Microsoft.
* [Principi di IA responsabile](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) - percorso di apprendimento gratuito di Microsoft Learn.
* [Etica e scienza dei dati](https://resources.oreilly.com/examples/0636920203964) - ebook di O'Reilly (M. Loukides, H. Mason e altri)
* [Etica della scienza dei dati](https://www.coursera.org/learn/data-science-ethics#syllabus) - corso online dell'Università del Michigan.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - casi di studio dell'Università del Texas.

## Compito

[Scrivi un caso di studio sull'etica dei dati](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->