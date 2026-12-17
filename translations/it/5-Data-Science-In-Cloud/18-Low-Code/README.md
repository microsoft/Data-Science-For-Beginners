# Data science nel cloud: il modo low-code/no-code

## Introduzione

Hai fatto pratica con l'acquisizione, l'analisi e la comunicazione dei dati. Ora applica queste
stesse decisioni in **Azure Machine Learning Studio** per configurare un classico esperimento AutoML
tabellare. AutoML prova algoritmi e impostazioni; spetta comunque a te
decidere se i dati, l'obiettivo e la valutazione sono adeguati.

La preparazione locale può essere completata senza un account Azure. L'addestramento e
la distribuzione facoltativa usano risorse a pagamento e richiedono un'autorizzazione esplicita.
La creazione dei dati, l'addestramento con limiti, l'ispezione dei risultati e la registrazione del modello sono stati
verificati in un browser completo. Il serving facoltativo ha superato i controlli SDK e HTTPS,
ma il pannello Test del browser ha segnalato un errore di rete. La distribuzione e il
registro di convalida qui sotto spiegano questo limite. Le etichette dell'interfaccia possono variare; consulta le
guide ufficiali collegate e annota le differenze invece di procedere a tentoni con un'operazione
a pagamento.

[Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Obiettivi di apprendimento

Descriverai un problema di classificazione, esaminerai una risorsa dati con versione,
configurerai una piccola ricerca AutoML e interpreterai i risultati della convalida. Queste
competenze si applicano al flusso di lavoro Python SDK v2 della lezione 19 sulla stessa piattaforma.

Imparerai inoltre a distinguere l'addestramento dall'inferenza facoltativa e a conservare un
registro di pulizia. Un'azione dell'interfaccia riuscita non dimostra che un modello sia
sicuro o utile per la popolazione a cui è destinato.

## Fondamenti concettuali

Un **esperimento** raggruppa processi di addestramento correlati. Un **processo** è una specifica esecuzione,
e i relativi **processi secondari** sono le prove che testano modelli diversi. Una **risorsa
dati** identifica un set di dati e la sua versione, così da poter risalire agli input in seguito.

Il nostro esempio utilizza il set di dati storico Heart Failure Clinical Records.
`DEATH_EVENT` è il decesso durante il follow-up tra pazienti a cui era già stata diagnosticata un'insufficienza
cardiaca, non un infarto e non l'insorgenza di un'insufficienza cardiaca. È solo un esercizio
didattico, non un servizio di predizione medica. I periodi di follow-up variano, la
coorte è piccola e un esercizio di classificazione binaria non sostituisce l'analisi di sopravvivenza
né la convalida clinica.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Comprendere e preparare i dati

Inizia decidendo quali informazioni sarebbero disponibili al momento della predizione. Per questo
esercizio usiamo misurazioni di base ed escludiamo la durata del follow-up `time`.
Includere una misurazione che diventa nota solo in seguito è una **fuoriuscita di dati
al momento della predizione**: può migliorare l'aspetto dei risultati di convalida senza contribuire a una predizione reale.

Il CSV originale ha queste 13 colonne. Mantieni le colonne binarie numeriche come 0/1;
non convertirle arbitrariamente in stringhe o valori JSON booleani tra
l'addestramento e l'inferenza.

| Colonna | Significato / unità |
| --- | --- |
| `age` | Età in anni |
| `anaemia` | Diminuzione dei globuli rossi o dell'emoglobina, codificata come 0/1 |
| `creatinine_phosphokinase` | Livello dell'enzima CPK, mcg/L nella descrizione della fonte |
| `diabetes` | Indicatore di diabete, 0/1 |
| `ejection_fraction` | Percentuale di sangue espulsa dal cuore a ogni contrazione |
| `high_blood_pressure` | Indicatore di ipertensione, 0/1 |
| `platelets` | Piastrine, migliaia di piastrine/mL nella descrizione della fonte |
| `serum_creatinine` | Creatinina sierica, mg/dL |
| `serum_sodium` | Sodio sierico, mEq/L |
| `sex` | Codifica binaria del sesso della fonte; non dedurne una definizione esaustiva di genere |
| `smoking` | Indicatore di fumo, 0/1 |
| `time` | Periodo di follow-up in giorni; escludere dai predittori di base |
| `DEATH_EVENT` | Decesso durante il follow-up, 0/1; obiettivo, mai una variabile di input |

Usa il [set di dati UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([file ZIP scaricato](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
La [copia su Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
è una fonte alternativa solo se il CSV corrisponde al checksum qui sotto.
Mantieni l'attribuzione [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
e cita la fonte: Chicco e Jurman (2020), *Il machine learning può predire la
sopravvivenza di pazienti con insufficienza cardiaca usando solo la creatinina sierica e la frazione di
eiezione*. La coorte clinica originale è descritta nella
documentazione del set di dati collegata. Il titolo dell'articolo non costituisce un'approvazione clinica.

La fonte verificata contiene **299 righe: 203 valori target pari a zero e 96 pari a uno**. Il suo CSV ha
questo SHA-256:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Segui le [istruzioni di preparazione locale della lezione 19](../19-Azure/README.md#acquire-and-prepare-the-data)
per ottenere la suddivisione esatta in 239 righe di addestramento e/60 righe di test. Eseguire il piccolo script locale
è una preparazione facoltativa per questa lezione low-code, non un addestramento con Azure SDK.
Un insegnante può fornire le cartelle preparate e il manifest agli studenti che
preferiscono un percorso interamente basato sull'interfaccia utente. Non sostituire di nascosto con un
set di dati non verificato.

Carica solo la `artifacts/train` cartella. Contiene `records.csv`, con 11
predittori di base e `DEATH_EVENT`, e un file `MLTable` . `MLTable` è un piccolo
file di testo con istruzioni di lettura: indica il CSV e specifica il delimitatore,
la codifica, le intestazioni e il tipo intero di `DEATH_EVENT`. Il testo CSV non include
i tipi di colonna. Senza una conversione esplicita a intero, Studio può dedurre etichette decimali
e rifiutarle per la classificazione, anche se ogni valore è 0 o 1.
Il flusso di lavoro **Table (mltable)** di Studio richiede questo file insieme ai dati;
caricare solo il CSV non è sufficiente.

Verifica che questa cartella contenga solo quei due file e che `time` sia stato
rimosso dal CSV. Conserva `artifacts/test/records.csv` e `request.json` in locale
per la valutazione finale. Ci sono 19 casi di test positivi. Non caricare l'intera
cartella degli artefatti, che mescolerebbe le righe di addestramento e di test.

## 2. Configurare un piccolo esperimento in Studio

Prima di accedere a Studio, concorda l'uso di un'area di lavoro esistente, una sottoscrizione e un gruppo di/risorse,
un'area geografica, autorizzazioni approvate dall'amministratore, quota CPU, budget monetario
e responsabile della pulizia. Non creare un'area di lavoro né richiedere un ruolo Owner con ampi privilegi
solo per aggirare un errore di autorizzazione. Un'offerta di sottoscrizione o un credito non
garantiscono che questo esperimento sia gratuito.

Accedi a [Azure Machine Learning Studio](https://ml.azure.com) solo dopo aver ottenuto
l'approvazione. Il [tutorial ufficiale no-code](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
illustra le schermate di creazione del processo, ma utilizza un **set di dati diverso**. Alcuni degli
esempi di distribuzione di quella pagina descrivono ancora il serving con ACI/con l'autenticazione disabilitata;
non **usare qui quelle impostazioni**. La nostra distribuzione facoltativa segue invece la
guida aggiornata agli endpoint MLflow gestiti.

Usa un browser completo per l'accesso interattivo e completa da lì eventuali richieste di Windows Hello,
chiave di sicurezza o autenticazione a più fattori. Controlla **Profile** e **Switch
Directory** per verificare che il browser utilizzi l'account, la directory e la sottoscrizione approvati.
L'autenticazione di Azure CLI è separata: una sessione CLI funzionante non conferma
quale account stia utilizzando Studio.

1. Seleziona l'area di lavoro approvata. Vai a **Authoring → Automated ML → New
   Automated ML job**. La procedura guidata verificata raggruppa le impostazioni sotto **Training
   method**, **Basic settings**, **Task type & data**, **Task settings**,
   **Compute** e **Review**. Se viene richiesto un metodo, scegli l'addestramento automatizzato.
2. In **Basic settings**, assegna un nome all'esperimento, ad esempio `heart-failure-education`
   e al processo un nome univoco che annoterai.
3. In **Task type & data**, scegli **Classification**. Per una nuova risorsa,
   scegli **Create** e chiamala `heart-failure-baseline-studio`. Se il nome
   esiste già, lascia aperta la procedura guidata del processo e apri l'elenco **Data**
   dell'area di lavoro in un'altra scheda del browser. Seleziona la risorsa esistente e scegli
   **New version** anziché creare un duplicato con lo stesso nome. In entrambi i flussi, mantieni
   **Table (mltable)** come tipo, quindi scegli **From local files**.
4. Seleziona il datastore approvato, poi **Upload folder** e scegli solo
   `artifacts/train`. Il relativo file `MLTable` deve fare riferimento a `./records.csv` con delimitatore virgola,
   codifica UTF-8, intestazioni nella prima riga e conversione a intero per
   `DEATH_EVENT`; lo script di preparazione scrive queste impostazioni. Verifica che entrambi i
   file abbiano completato il caricamento, lasciando
   **Overwrite if already exists** disattivato. Questo flusso utilizza le `MLTable`
   istruzioni di lettura anziché una schermata separata per il formato CSV.
5. Esamina e crea la risorsa. Una nuova risorsa inizia dalla versione `1`; una correzione
   crea una nuova versione. Annotane il tipo, l'ID e la versione. Torna alla procedura guidata del processo,
   aggiorna **Refresh** l'elenco dei dati e seleziona nuovamente la risorsa in modo esplicito:
   il solo aggiornamento potrebbe mantenere la selezione precedente. Non sovrascrivere i file
   che supportano una versione precedente. Il nome distinto evita di confonderla con la risorsa MLTable della lezione 19.
   `heart-failure-baseline-train:1` Verifica che il file sorgente abbia 239 righe
   e 12 colonne numeriche, entrambe le classi target e nessun `time`, quindi controlla
   le colonne che Studio legge prima dell'addestramento.
6. Seleziona `DEATH_EVENT` come obiettivo e verifica che Studio indichi un tipo intero,
   non **Decimal**. Scegli **AUCWeighted** come metrica principale
   (Forma usata dall'SDK: `AUC_weighted`). Seleziona **k-fold cross validation** e imposta
   **Number of cross validations** su **3**. La modifica della selezione dei dati può
   reimpostare questo campo, quindi ricontrollalo prima dell'invio. Lascia **Test data** su
   **None**; non utilizzare il file di test messo da parte per la selezione del modello.
7. Apri **View additional configuration settings**. Deseleziona **Explain best
   model** e **Enable ensemble stacking**. Disattiva **Use all supported
   models**, quindi seleziona **LogisticRegression** e **RandomForest** in
   **Allowed models**. Lascia vuoto il campo facoltativo **Positive class label** per usare la
   selezione automatica. È un'impostazione del modello, non un campo di accesso: chiudi
   i suggerimenti del gestore password e rimuovi eventuali dati dell'account compilati automaticamente.
   Salva queste impostazioni. Annota un elenco di blocco equivalente se l'interfaccia
   propone invece questa opzione.
8. Espandi **Limits**. Imposta **Max trials** su **3**, **Max concurrent trials**
   su **1**, **Max nodes** su **1**, **Experiment timeout (minuti)** su **20**
   e **Iteration timeout (minuti)** su **15**. L'interfaccia di Studio verificata
   rifiuta timeout di iterazione inferiori a 15 minuti; non copiare in questo campo il
   limite di cinque minuti dell'esempio SDK. Controlla che non siano presenti messaggi di convalida
   in linea prima di continuare.
9. Seleziona un cluster di calcolo CPU **approvato**, con un minimo di **0**, e un massimo di **1** nodi,
   e imposta **120 secondi** prima della riduzione a zero quando è inattivo. Non usare un'istanza di
   calcolo sempre attiva né impostazioni predefinite serverless non verificate. Scegli lo SKU effettivo
   solo dopo aver verificato memoria, costo, capacità regionale e quota.
10. Esamina tutte le impostazioni prima di **Submit training job**. Se l'interfaccia attuale non consente di
    esprimere i limiti, interrompiti prima dell'invio e usa la configurazione esplicita di SDK v2
    della lezione 19 anziché accettare impostazioni predefinite senza limiti.

L'interfaccia di Studio verificata espone un'opzione di stacking, ma non un'opzione di voting
. Entrambi i metodi combinano modelli addestrati; disattivare solo lo stacking non
dimostra che il voting sia disattivato. Un processo con un ensemble di voting può aggiungere lavoro dopo le
prove di ricerca. Il profilo SDK della lezione 19 disattiva esplicitamente entrambi i metodi e
utilizza timeout di cinque minuti per le prove. Scegli il profilo adatto al budget
approvato, senza considerare identiche le due configurazioni.

Monitora il processo e i costi. Dopo un limite di 30 minuti di tempo trascorso, annulla in Studio un'esecuzione
non completata, verifica l'annullamento e poi esegui la pulizia. I timeout di ricerca non sono un
limite rigido di spesa: il provisioning, le spiegazioni e altre operazioni possono aumentare tempo
e costi. Un budget ridotto può legittimamente esaurirsi senza produrre un modello funzionante.

## 3. Esaminare i risultati, non solo la classifica

Quando il processo padre raggiunge lo stato **Completed**, apri **Models + child jobs** ed esamina
le **Metrics**. della prova selezionata. Registra gli ID dei processi padre e figlio, la versione dei dati di addestramento,
la versione dell'ambiente effettivamente utilizzata, la metrica e il metodo di convalida.
Esamina la matrice di confusione e il richiamo per classe, oltre ad AUC.

«Migliore» significa migliore tra le prove effettuate secondo questa metrica, non migliore in assoluto,
imparziale o clinicamente valido. Le spiegazioni delle caratteristiche descrivono il
comportamento del modello addestrato, non relazioni causali. Generare spiegazioni è un'attività facoltativa,
con budget separato.

Nella sezione **Outputs + logs**, del processo figlio selezionato, trova la cartella del modello MLflow
che contiene `MLmodel`, la relativa firma, `conda.yaml`, `python_env.yaml`,
`requirements.txt` e il modello salvato. Leggi i metadati dell'ambiente di esecuzione oltre ai
nomi delle caratteristiche: l'ambiente di esecuzione dell'addestramento è distinto dal tuo ambiente
Python locale.

Apri nella barra degli strumenti del processo figlio **More commands → Register model**. Seleziona l'output denominato
che contiene quella cartella, conferma il tipo **MLflow** e inserisci il nome e la versione del
modello. Controlla prima di fare clic su **Register**. Segui il collegamento di conferma e verifica che
il tipo e la versione del modello e il collegamento **Created by job** corrispondano al processo figlio selezionato.
Se mancano gli artefatti, esamina il processo invece di selezionare un altro
pickle casuale. Confronta con
[la guida ufficiale alla registrazione](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Distribuzione HTTPS facoltativa e pulizia

Puoi completare la lezione di formazione senza lasciare in esecuzione un servizio Web.
La distribuzione è facoltativa e ha quote/di autorizzazioni/e un limite di budget separati.
Le istanze online gestite possono generare costi anche quando non ricevono richieste.

Per provare l'inferenza, usa **Endpoint → Endpoint in tempo reale → Crea** e seleziona
il modello MLflow registrato. Scegli **Altre opzioni** anziché inviare subito
il pannello di distribuzione rapida: l'impostazione predefinita selezionata prevedeva tre istanze.
In **Endpoint**, scegli un nome univoco, **calcolo** gestito e **Microsoft Entra
basata su token (di Azure AD)** come autenticazione (`aad_token`). Verifica che l'identità con cui hai effettuato l'accesso disponga dell'autorizzazione per il punteggio. Esamina le impostazioni di distribuzione e di calcolo,
compreso che sia approvata esattamente una sola istanza di serving, prima di inviare qualsiasi richiesta.
La distribuzione senza codice di MLflow può generare un ambiente di scoring dal modello.

Esamina le dipendenze e le origini dei pacchetti approvate dalla tua organizzazione prima di
autorizzare una compilazione. La lezione 19 fornisce invece un ambiente risolto e selezionato da Microsoft
con un adattatore di scoring esplicito e verifica gli artefatti del modello
scaricati.
La procedura guidata avanzata, nel passaggio

Codice + ambiente **ha un'opzione** Personalizza ambiente **e script di scoring
. Per questo percorso esplicito, seleziona** l'adattatore di scoring della lezione 19
[e la versione esatta dell'ambiente selezionato e registrata per il modello. Non sostituirla con la versione](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) più recente del selettore. Nell'interfaccia verificata,
era elencato, ma
la ricerca della versione risolta per il modello `ai-ml-automl:65` non ha restituito risultati. La
pagina del registro delle versioni e il riferimento SDK erano ancora disponibili. Quando la versione o le impostazioni di autenticazione necessarie non sono disponibili nella procedura guidata, interrompi prima di `41` Distribuisci
e usa, previa approvazione, la configurazione SDK esplicita della lezione 19; non
disabilitare l'autenticazione né creare un ambiente sostitutivo non esaminato.
**Registra se la distribuzione è stata creata tramite Studio o SDK. Poi controlla** l'ambiente di serving effettivo e la firma del modello rispetto alla richiesta a 11 caratteristiche. Attendi che la distribuzione raggiunga lo stato
Completato

l'interfaccia verificata
non mostrava
Test **mentre la distribuzione era ancora in fase di creazione. Apri**; Test
seleziona esplicitamente la distribuzione desiderata e incolla l'esempio preparato **Questo esempio più breve mostra la stessa struttura con una riga:** La riga qui sopra è sintetica e mostra soltanto la forma. Non includere mai nella richiesta il target **né la durata del follow-up. Questo**,
formato `request.json`.
è compatibile con il serving senza codice di MLflow e con l'adattatore della lezione 19; altri script personalizzati possono richiedere un

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

formato diverso. Verifica che l'URI dell'endpoint inizi con
HTTPS `input_data` , mantieni attiva la verifica TLS e non
incollare credenziali in un notebook salvato.
Seleziona
Test **ed esamina la risposta effettiva. Se il pannello segnala**, Errore di rete
non considerare quel messaggio una previsione e non modificare

l'autenticazione, TLS o le protezioni del browser per farlo scomparire. Registra l'errore **del browser separatamente da eventuali controlli HTTPS autorizzati tramite SDK. Durante la** convalida, una richiesta di una riga dal set di test riservato è riuscita tramite
**HTTPS autenticato, ma la stessa richiesta in Studio mostrava**, Impossibile testare il modello: errore di rete
. Aspettati un'etichetta di classe per riga, non una
sequenza garantita. Uno zero/significa che il modello addestrato ha selezionato la classe «nessun decesso registrato durante il follow-up»;
non certifica che una persona sia al sicuro né che non avrà un infarto. Usa
una sola volta le etichette effettive del set di dati di test escluso dall'addestramento per riportare accuratezza, richiamo e una
**baseline della classe maggioritaria. Documenta l'incertezza invece di ottimizzare sul set di test finale.**.

Dopo il test, o dopo una distribuzione non riuscita, elimina `[true, false]` solo l'endpoint di questo esercizio
e le relative distribuzioni. Annulla i processi incompleti, elimina il cluster di training dedicato e arresta
ed elimina qualsiasi istanza di calcolo creata separatamente. Verifica che quei
nomi non siano presenti e che non siano in esecuzione nodi. Registra una conferma della pulizia. I dati caricati, gli asset del modello, l'archiviazione, le immagini del registro e i log possono continuare a generare costi;
archiviare gli asset non equivale a eliminare i relativi byte. L'eliminazione dell'intero gruppo di risorse

richiede una conferma separata che tutte le risorse appartengano a questo esercizio. **La conservazione con eliminazione temporanea di Azure ML può riservare il nome di un'area di lavoro rimossa; usa un**
nuovo nome per un nuovo esercizio temporaneo invece di recuperare o eliminare definitivamente un'area di lavoro di cui non hai verificato la titolarità.
Riunire il tutto/Studio e SDK v2 esprimono le stesse decisioni di ML, anche quando le rispettive procedure guidate per gli asset di dati sono diverse. Conserva insieme l'hash dei dati originali, il manifesto della suddivisione preparata, gli ID esatti degli asset,
le versioni, l'ambiente del processo, gli ID del modello, la valutazione e la pulizia.
L'11 dicembre 2026, la procedura guidata eseguita interamente nel browser ha caricato i dati di training preparati, creato una versione corretta dell'asset con target intero e inviato un unico processo Studio con limiti definiti. È stato completato in circa 12 minuti. La classifica conteneva due prove RandomForest e un VotingEnsemble vincitore, con AUC
ponderata
in convalida incrociata pari a 0,7644. Le metriche del vincitore, i file MLflow e i metadati di esecuzione
sono stati esaminati prima della registrazione tramite Studio.
La matrice di confusione grezza aggregava i tre fold di convalida. Le righe sono le
etichette reali e le colonne quelle previste:

## Classe reale

Prevista 0
Prevista 1
Per la classe 1, il/richiamo/è la frazione dei positivi effettivi individuati:/49.35%

, ovvero
Questo è un utile monito a non giudicare il
modello solo in base all'AUC. Questi conteggi descrivono le righe di convalida incrociata dei dati di training,
non il set di test di 60 righe tenuto da parte. Anche i rapporti calcolati sui conteggi aggregati
possono **0.7644**. differire dalle medie di Studio delle metriche calcolate per ciascun fold.
La procedura guidata dell'endpoint è stata esaminata separatamente: erano disponibili l'autenticazione Entra e uno script di scoring personalizzato, ma il runtime selezionato esatto non era elencato.

La procedura alternativa SDK approvata ha distribuito il modello registrato in Studio con l'adattatore del corso
e il runtime esatto. Sia l'invocazione SDK sia HTTPS autenticato hanno restituito

| le stesse 60 previsioni del set escluso dall'addestramento. Le richieste con colonne mancanti e interi troppo grandi | sono state rifiutate con HTTP 424 e stato del modello 400; non sono state conteggiate come previsioni. | Su quel set di dati di test intatto, l'accuratezza è stata del |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

71.67%, **rispetto a una baseline della classe maggioritaria del** 68.33%. Il richiamo della classe decesso è stato
`38 / (39 + 38)`26.32% **49.35%**. (5 su 19 casi);
il richiamo della classe non decesso è stato
92.68%
(38 su 41). Si tratta di righe e

metriche diverse dai risultati della convalida incrociata riportati sopra. Sono state
raccolte solo le etichette di classe, quindi non è stata calcolata l'AUC del set di test escluso dall'addestramento.
La scheda Test nativa è stata esaminata dopo la distribuzione. Una richiesta avviata dall'utente
ha mostrato
Impossibile testare il modello: errore di rete
, quindi l'inferenza dal browser resta

non verificata nonostante i controlli del servizio siano riusciti. Questo non significa che la **71.67%**, distribuzione sia avvenuta solo tramite l'interfaccia utente o che l'intero flusso tramite interfaccia sia riuscito. Per i risultati del modello distinto **68.33%**
addestrato tramite SDK, consulta la lezione 19. Quote, autorizzazioni, compatibilità dell'ambiente, distribuzione, costi e pulizia **26.32%** (del tuo caso devono comunque essere verificati; un);
controllo precedente non è una garanzia né una convalida clinica. **92.68%** (È il momento di esercitarsi)Completa il
compito
. Se non è disponibile l'accesso al cloud, invia

un contratto dei dati e un piano di configurazione annotato, indicando esplicitamente come bloccati i passaggi dal vivo; non inventare schermate o metriche.
Per ulteriori informazioni sull'apprendimento automatico classico, consulta il **programma didattico di Microsoft ML for Beginners sulla classificazione**, . Integra i concetti di valutazione senza modificare la piattaforma di questa lezione.
Per un argomento facoltativo distinto, esplora
Generative AI for Beginners di Microsoft
. Le lezioni sulle applicazioni di intelligenza artificiale generativa non sostituiscono l'esperimento di Azure ML Studio sull'apprendimento automatico classico
né aggiungono requisiti al compito.
Procedura dettagliata della soluzione

## Confronta la tua configurazione con la tabella e le impostazioni del processo con limiti definiti in

lezione 19 [. Il riferimento include verifiche locali delle richieste](assignment.md)e un flusso di lavoro Azure facoltativo con protezioni. Un algoritmo vincitore o una previsione diversi
non costituiscono di per sé un errore.
Verifica invece che il target

e le caratteristiche siano corretti, che il set di test sia rimasto escluso dall'addestramento,
[che le metriche siano finite, che la derivazione sia registrata e che la pulizia sia verificata. Quote mancanti](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
o un'esecuzione di training non riuscita vanno documentate con onestà.

Verifica delle conoscenze
[Perché una misurazione di follow-up dovrebbe essere esclusa da una previsione di baseline?](https://github.com/microsoft/generative-ai-for-beginners).
Perché un'AUC di convalida elevata non dimostra l'utilità clinica?
Riepilogo del capitolo

## Hai collegato le decisioni sul set di dati al flusso di lavoro AutoML di Studio e hai imparato a

distinguere un piccolo esperimento didattico da un sistema operativo. Nella
[prossima lezione esprimerai le stesse decisioni usando l'SDK v2 supportato.](../19-Azure/README.md)Quiz post-lezione
Ripasso e studio autonomo
Fonti consultate l'11 dicembre 2026:

Configurare AutoML/Endpoint MLflow gestiti e formato di input
Autenticare gli endpoint online
Set di dati UCI e attribuzione

## Le schermate meno recenti del repository sono illustrazioni storiche, non prove

1. del comportamento attuale dell'interfaccia. Non si intende affermare che Azure Container Instances sia stato ritirato;
2. il corso ora sceglie endpoint gestiti autenticati.

## Lezione

Lezione
Lezione
Lezione

[Lezione](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Lezione

Lezione

- [Lezione](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Lezione](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Lezione](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [Lezione](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Lezione
Lezione
Lezione

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->