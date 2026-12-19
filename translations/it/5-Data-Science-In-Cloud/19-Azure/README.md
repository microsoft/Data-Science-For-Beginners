# Data science nel cloud: Azure Machine Learning SDK v2

## Introduzione

Nella lezione 18 hai usato Azure Machine Learning Studio per descrivere un
esperimento di addestramento. Qui descrivi la stessa classica attività di classificazione tabellare in
Python. La piattaforma è sempre **Azure Machine Learning**, non un servizio di IA
diverso.

Inizia in locale: puoi convalidare i dati e creare oggetti SDK senza accedere
o spendere denaro. L'addestramento e la distribuzione facoltativa sono passaggi separati,
autorizzati esplicitamente. **I controlli offline non dimostrano che un processo cloud o un endpoint
funzioni.**

[Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Obiettivi di apprendimento

Collegherai le fasi di acquisizione, analisi e manutenzione del ciclo di vita agli
asset Azure ML con controllo delle versioni. Una versione è un'istantanea identificata da un nome che consente
di individuare gli input che hanno prodotto un risultato.

Al termine, saprai preparare una suddivisione che previene la fuga di dati, descrivere un processo AutoML
limitato, tracciare la derivazione di dati,/processo/ambiente/e modello e spiegare come testare e
rimuovere un endpoint gestito autenticato facoltativo.

## Fondamenti concettuali

Il valore target `DEATH_EVENT` indica **il decesso durante il follow-up tra i pazienti con insufficienza
cardiaca**. Non indica un infarto né l'insorgenza di un'insufficienza cardiaca. Questo
piccolo set di dati storico è a scopo didattico, non diagnostico, di triage o terapeutico.
La variabilità dei periodi di follow-up e la popolazione selezionata limitano la generalizzabilità.

Escludiamo `time` (la durata del follow-up) dai predittori perché non è nota al
momento di previsione di riferimento proposto. Rimuoverla non trasforma questo esercizio
in un modello clinico convalidato. Vedi [la lezione 18](../18-Low-Code/README.md) per
i significati delle funzionalità, l'attribuzione della fonte e le impostazioni corrispondenti in Studio.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Preparare l'ambiente locale

Usa l'ambiente Python del corso per i notebook. Installa il pacchetto aggiuntivo
[per il profilo cloud](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) in un ambiente isolato, non nell'
ambiente che esegue un'applicazione di produzione. Python 3.10–3.13 soddisfa questi
requisiti del pacchetto client; l'ambiente di addestramento AutoML gestito da remoto
è un ambiente diverso.

Le versioni pubbliche stabili verificate l' **11 dicembre 2026** sono
`azure-ai-ml==1.35.2` e `azure-identity==1.27.1`. “SDK v2” indica la generazione dell'API;
la `1.x` versione del pacchetto **non** lo rende SDK v1. Il percorso ritirato
`azureml.core`/`azureml-sdk` non viene usato. Non copiare i relativi esempi `AutoMLConfig`,
`AciWebservice` o `Model.deploy` in questo notebook.

Da `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Questi test creano e serializzano entità SDK effettive con la rete bloccata.
Inoltre rifiutano input di scoring malformati. Non eseguono l'autenticazione, non inviano
processi e non convalidano le autorizzazioni del servizio.

### Acquisire e preparare i dati

Scarica lo ZIP [UCI Heart Failure Clinical Records](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
ed estrailo `heart_failure_clinical_records_dataset.csv` in `artifacts/source`.
In alternativa, ottieni gli stessi byte dal [mirror Kaggle del corso](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Non caricare dati personali dei pazienti. I byte sorgente sono stati verificati rispetto a questo SHA-256:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Lo [script di preparazione](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) verifica questo checksum, le 13 colonne sorgente,
i valori numerici finiti, 299 righe e il conteggio dei target (203 zeri, 96 uni).
Un download diverso va esaminato, non accettato in silenzio come versione 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Crea 239 righe di addestramento e 60 di test, un file `MLTable` accanto a ciascun CSV,
`request.json` e `data-manifest.json`. Un MLTable descrive come leggere una tabella.
Ogni file converte esplicitamente `DEATH_EVENT` in un intero: il testo CSV non
dichiara i tipi di colonna e Studio rifiuta target decimali dedotti per la
classificazione. Questa istruzione di lettura non riscrive i valori CSV.
L'SDK carica la cartella solo se registri esplicitamente i dati.

La suddivisione usa il seed 42 all'interno di ciascuna classe target, con 19 casi positivi nel test.
Escludi questo set di test dalla selezione del modello. I CSV preparati contengono 11 predittori
di riferimento più il target; nessuno dei due include `time`.

### Aprire i notebook

Esegui [il notebook guidato](notebook.ipynb) dalla directory di questa lezione. Inizia
con input sintetici usati esclusivamente per testare il formato della richiesta, non per simulare
evidenze cliniche. Esegui [il notebook di riferimento](solution/notebook.ipynb) da `solution`;
individua esplicitamente l'helper principale e gli artefatti.

Tutte le opzioni cloud del notebook di riferimento sono disattivate per impostazione predefinita `False`. Lasciale disattivate finché non viene soddisfatto il
requisito seguente. Non usare “Esegui tutto” dopo aver abilitato le operazioni cloud.

## 2. Autorizzare un'esecuzione di addestramento ridotta

Usa un'area di lavoro Azure ML esistente e approvata esplicitamente. Concorda la sottoscrizione,
il gruppo di risorse, l'area geografica, le autorizzazioni approvate dall'amministratore, la quota CPU e il
budget monetario prima di accedere. Il notebook non crea aree di lavoro né
assegna ruoli. Chiedi all'amministratore solo le operazioni necessarie sull'area di lavoro: dati,/processi,
calcolo e, (se necessario,) operazioni sugli endpoint, non l'accesso Owner a livello di sottoscrizione.

Dopo l'autorizzazione, autenticati con Azure CLI sul tuo computer e seleziona
la sottoscrizione approvata. Il riferimento usa `AzureCliCredential` per
utilizzare deliberatamente quell'accesso invece di provare credenziali non correlate. Imposta
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` e
`AZUREML_TRAINING_SKU` nella shell locale. Questi identificatori sono configurazione,
non segreti; non inserire mai token o credenziali in un notebook.

La SKU è una scelta deliberata, da effettuare dopo aver verificato disponibilità regionale, memoria,
prezzo e quota. Una dimensione CPU come `Standard_DS3_v2` è un esempio, non una
garanzia di capacità o di prezzo fisso.

| Impostazione | Valore predefinito del corso | Motivo |
| --- | --- | --- |
| Nodi di addestramento | Minimo 0, massimo 1 | Riduce il calcolo di addestramento inattivo. |
| Riduzione in caso di inattività | 120 secondi | Evita un nodo minimo sempre attivo. |
| Concorrenza delle prove | 1 | Limita l'addestramento simultaneo. |
| Timeout AutoML / timeout della prova | 20 / 5 minuti | Limita la ricerca; non è garantito un modello utile. |
| Prove / fold di convalida | 3 / 3 | Ricerca ridotta con convalida incrociata solo sui dati di addestramento. |
| Ensemble / processi di interpretabilità | Disattivati inizialmente | Evita attività aggiuntive oltre il timeout principale. |
| Istanza di calcolo del notebook | Non richiesta | Orchestra in locale invece di noleggiare un'altra VM. |
| Distribuzione online | Disattivata | L'inferenza con risorse allocate può comportare costi anche quando è inattiva. |

I timeout non costituiscono un limite monetario: accodamento,/provisioning, archiviazione e pulizia possono
prolungare il tempo trascorso. Il riferimento annulla inoltre un processo di addestramento non terminato
dopo una finestra di monitoraggio locale di 30 minuti. Monitora Cost Management e il
processo in Studio; disconnettere il notebook non **significa** annullare il lavoro remoto.

## 3. Creare, esaminare e tracciare il processo

L'helper crea un processo senza inviarlo ad Azure. Inizia con un oggetto ridotto:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Il riferimento registra la cartella preparata come MLTable con versione esplicitamente indicata,
poi passa a questa funzione l'ID dell'asset restituito. Usa la classificazione
`AUC_weighted` e la convalida incrociata a tre fold. AUC misura l'ordinamento tra
soglie; non è una probabilità individuale calibrata né un'approvazione clinica.
Esamina anche il richiamo specifico per classe, la matrice di confusione e i limiti della popolazione.

Dopo un processo principale con stato **Completato** , usa la sezione **Modelli + processi secondari** di Studio per esaminare
la prova selezionata. Registra il nome esatto del processo secondario e una metrica principale finita
compresa tra 0 e 1. Non selezionare il modello esaminando i risultati del set di test tenuto da parte. Il
riferimento ti chiede intenzionalmente di esaminare quel processo secondario invece di introdurre un
secondo runtime AutoML/MLflow.

In **Output + log**, verifica che la `outputs/mlflow-model` cartella contenga
`MLmodel`, la firma del modello e il relativo `conda.yaml`. Il notebook registra
quella cartella, non un pickle ipotizzato, usando un nome e una versione del modello espliciti.
Quindi scarica il modello registrato tramite l'API degli asset del modello e verifica
la firma delle funzionalità, la posizione del file delle dipendenze e gli hash dei file senza
deserializzare il modello con unpickling. In questo modo evita anche `jobs.download()`, che al suo interno richiama
il recupero non supportato del processo secondario per alcune esecuzioni AutoML.
Verifica che il processo selezionato sia un processo secondario completato, elencato sotto questo processo principale.
Alcuni processi secondari AutoML sono elencabili tramite l'SDK ma non possono essere recuperati con
`jobs.get(child_name)`. Il riferimento usa l'elenco, non quel recupero
non supportato. Se l'elenco non include l'ambiente, copia da Studio il riferimento
con versione risolta **dell'ambiente** del processo selezionato in `REVIEWED_ENVIRONMENT_ID`.
. Non sostituirlo con una versione ipotizzata o un'etichetta `latest` .

Il riferimento cerca quella versione esatta dell'ambiente nel registro o nell'area di lavoro
corrente; un ID formalmente valido ma inesistente non è sufficiente.
Registra l'ID dell'ambiente risolto e la relativa provenienza insieme agli ID dei dati,
del processo principale, del processo secondario e del modello in `lineage.json`. Conserva la definizione dell'ambiente,
il codice di addestramento generato e i file delle dipendenze del modello insieme alle
prove dell'esecuzione. Non si afferma che il riferimento all'ambiente esaminato manualmente sia stato
dedotto automaticamente dall'SDK.

Il riferimento rifiuta di sovrascrivere un `lineage.json`esistente. Prima di avviare
un'altra esecuzione, completa e verifica la pulizia, quindi conserva la relativa ricevuta nella
directory delle prove, sotto il suo ID di esecuzione. Non eliminare mai una ricevuta incompleta per aggirare
questo controllo: ti permette di trovare le risorse dopo una sessione notebook non riuscita.

AutoML sceglie il proprio ambiente di addestramento gestito; fissare localmente la versione dell'SDK non
fissa quel runtime remoto. Non sostituirlo con un'immagine “latest” inventata.
Per una riproducibilità rigorosa del riaddestramento, esamina il codice di addestramento esportato e
l'ambiente risolto prima di creare un processo di comando separato.

## 4. Inferenza HTTPS gestita e pulizia facoltative

Il riferimento abbina un modello MLflow `python_function` registrato a un
[adattatore di scoring esplicito](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) e all'ambiente di addestramento
risolto. Per questo esempio AutoML, usa l'ambiente corrispondente curato da Microsoft e verifica
che supporti il modello esportato e il server di inferenza.
Non inventare un tag di immagine né installare pacchetti in una build di
contenitore non esaminata.

Questo è il percorso documentato di scoring personalizzato, non la generazione automatica
di un ambiente senza codice. L'adattatore carica una volta il modello verificato, legge i nomi delle funzionalità
dalla firma del modello, convalida le richieste e restituisce etichette di classe numeriche.
Non installa pacchetti. Fornire solo un ambiente di addestramento non
dimostra che un contenitore di inferenza generato automaticamente si avvierà.

Verifica la [riserva di quota per endpoint gestiti](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
e non solo il conteggio dei core di una singola VM. Per le SKU soggette alla riserva del 20% di istanze,
un'istanza richiede una quota per due dopo l'arrotondamento per eccesso. Una DS3_v2
DS3_v2 richiedeva quindi otto core disponibili della famiglia durante la convalida, non sei. Scegli
una SKU approvata che soddisfi sia i requisiti di memoria in esecuzione sia la quota effettiva;
non ignorare questo controllo né presumere che un'istanza più piccola funzioni sempre.

L'helper ricontrolla gli hash degli artefatti scaricati prima della distribuzione. Verifica la
firma del modello prima di inviare il JSON `input_data` preparato. L'involucro dello script di
scoring generato `Inputs` costituisce un **contratto** diverso.

Con quota di servizio approvata separatamente e/budget, imposta `AZUREML_SERVING_SKU` e
abilita la distribuzione. L'endpoint gestito usa l'autenticazione Microsoft Entra,
(`aad_token`)un'istanza e HTTPS. Anche l'identità chiamante necessita dell'autorizzazione appropriata per lo scoring
dell'endpoint. Non disabilitare la verifica TLS né stampare token bearer. Il notebook verifica un URI
di scoring HTTPS, richiama la distribuzione specifica e controlla un risultato compreso tra 0
e 1 per ogni input. Non garantisce/etichette specifiche. Le richieste con colonne mancanti devono fallire la convalida; Azure può
restituire direttamente HTTP 400
o 422, oppure HTTP 424 con un'intestazione di errore del modello che indica/422. Gli errori di autenticazione non costituiscono test riusciti di input malformati.
400/Quando la distribuzione non riesce, l'helper tenta di salvare localmente i log diagnostici
prima della pulizia. Mantienili riservati. Un errore di avvio del contenitore richiede una diagnosi
del runtime, non un'autenticazione più debole né la presunzione che la causa sia la quota.
Usa una sola volta le etichette tenute da parte per riportare accuratezza e richiamo specifico per classe,

includendo la baseline della classe maggioritaria e le ridotte dimensioni del set di test. Ripetere
l'ottimizzazione usando questo set di test lo trasformerebbe in un altro set di convalida. Le spiegazioni
facoltative del modello richiedono lavoro aggiuntivo e spiegano il modello adattato, non la causalità.
Esegui la pulizia esplicitamente confermata del riferimento anche in caso di errori. Elimina

solo l'endpoint e il cluster di addestramento con i nomi univoci e i tag di proprietà di questa esecuzione.
L'eliminazione dell'endpoint rimuove le sue distribuzioni. Conferma l'eliminazione
e controlla in Studio la presenza di processi in esecuzione, nodi e istanze di calcolo
create separatamente. Gli asset del modello, i
dati, i blob caricati, le immagini del registro e i log possono/rimanere e comportare costi. Archiviare un asset non elimina i byte archiviati.
Elimina un intero gruppo di risorse solo tramite una procedura di pulizia dedicata e
approvata separatamente, non tramite questo notebook.
La

eliminazione temporanea dell'area di lavoro Azure ML [può conservare i metadati e riservare per 14 giorni il nome di un'area di lavoro eliminata. La rimozione](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
di un gruppo di risorse non implica che il nome sia subito riutilizzabile. Per un'area di lavoro
temporanea autorizzata separatamente, esamina l'eliminazione definitiva
prima di **rimuovere** il relativo gruppo di risorse; non eliminare mai definitivamente un'area di lavoro
condivisa per aggirare un conflitto/di nomi
.

## Mettere insieme

Ora disponi di due tipi distinti di evidenze: controlli locali dello schema/dell’API e,
solo dopo l’esecuzione autorizzata, risultati del servizio in tempo reale. Registrali separatamente.
Tieni insieme l’hash del sorgente, gli hash delle suddivisioni derivate, l’asset esatto/l’ambiente/gli ID dei processi,
la metrica, la firma del modello, la forma della risposta e la ricevuta di pulizia.

L’11 dicembre 2026, i controlli isolati di Azure ML classico hanno completato la registrazione dei dati,
tutte e tre le prove AutoML con limiti, la registrazione del modello e la verifica di cinque
file del modello scaricati. L’adattatore di scoring esplicito è stato distribuito su un’istanza DS2_v2
con l’ambiente risolto e curato da Microsoft e ha restituito 60
previsioni numeriche tramite un endpoint HTTPS autenticato.

La precisione sul set di verifica è stata del **70%**, rispetto a una **68.3%** baseline della classe
maggioritaria. Il richiamo per la classe decesso era solo del **36.8%**; il richiamo per la classe non decesso era del
**85.4%**. L’AUC di convalida incrociata dell’addestramento, pari a **0.7738** è una metrica diversa
calcolata su righe diverse. Questi risultati su una coorte ridotta non costituiscono una convalida clinica.

Il primo controllo con richiesta malformata ha rivelato un errore nell’analisi degli errori dell’SDK, perché
l’adattatore restituiva una stringa di errore invece di un oggetto con un codice e un
messaggio. Dopo la correzione, una verifica successiva con limiti ha confermato sia l’invocazione dell’SDK
sia l’HTTPS autenticato diretto. Entrambi hanno restituito le stesse 60 previsioni
per un input valido. Le richieste con una colonna mancante e con un intero troppo grande hanno entrambe restituito
HTTP 424 con stato del modello 400 e un errore strutturato `InvalidRequest` Qui,
424 indica che il modello ha rifiutato l’input; si tratta di controlli di rifiuto previsti,
non di previsioni riuscite né di errori di autenticazione.

La verifica successiva ha riutilizzato il modello verificato e l’ambiente precompilato esatto senza
ripetere l’addestramento, e l’hash del codice sorgente dello scoring corrispondeva a quello dell’adattatore pubblicato. L’endpoint
e l’area di lavoro dedicata sono stati rimossi, verificando in modo indipendente l’assenza del gruppo di risorse.
I precedenti errori di avvio del contenitore e di quota di distribuzione
restano veri errori storici, non test negativi previsti.

Successivamente, una procedura guidata completa nel browser ha creato l’asset di addestramento versionato,
completato un processo con limiti inviato da Studio e ne ha esaminato le metriche,
la matrice di confusione, i cinque file MLflow e i metadati di runtime. Il modello vincitore
VotingEnsemble è stato registrato tramite Studio. La sua AUC di convalida incrociata era
**0.7644**; Non confondere questa esecuzione con il modello RandomForest addestrato con l’SDK e valutato sopra.
Consulta [la procedura dettagliata della lezione 18](../18-Low-Code/README.md#putting-it-together)
per la configurazione dell’interfaccia e l’interpretazione.

La procedura guidata avanzata dell’endpoint mostrava l’autenticazione Entra e lo scoring personalizzato,
ma il selettore degli ambienti curati non elencava la versione risolta del modello.
La pagina versionata del registro è rimasta accessibile. Un’alternativa approvata tramite SDK
ha distribuito quell’ambiente esatto e l’adattatore invariato con il modello
registrato tramite Studio. L’invocazione dell’SDK e l’HTTPS autenticato hanno restituito nuovamente
60 previsioni corrispondenti, ed entrambi i casi di input malformato hanno restituito HTTP 424 con
stato del modello 400 e `InvalidRequest`.

Per questo modello addestrato con Studio, la precisione sul set di verifica è stata del **71.67%** rispetto alla
stessa **68.33%** baseline. Il richiamo per la classe decesso era del **26.32%** e quello per la classe non decesso
era del **92.68%**. La precisione maggiore non significava che il riconoscimento della classe decesso fosse migliore.
Questi risultati appartengono all’esecuzione separata di VotingEnsemble,
non al precedente RandomForest addestrato con l’SDK. Non è stata calcolata alcuna AUC sul set di verifica a partire
dalle etichette di classe raccolte.

La scheda nativa **Test** di Studio è comparsa una volta completata la distribuzione. La sua
richiesta di una riga avviata dall’utente mostrava **Failed to test model: Network Error**,
sebbene la stessa richiesta fosse riuscita tramite HTTPS autenticato. L’inferenza nel browser
non è quindi verificata; il successo del servizio non annulla l’errore dell’interfaccia.
Non passare silenziosamente a un altro runtime, non disabilitare l’autenticazione né indebolire
le protezioni del browser. Conserva le ricevute di pulizia con ambito limitato per ogni esecuzione;
la fatturazione cloud finale non è ancora stata verificata.

## È il momento di esercitarsi

Completa il [compito](assignment.md). Senza accesso ad Azure, consegna i controlli locali
e una specifica del processo revisionata, indicando esplicitamente i passaggi in tempo reale come bloccati.
Sono evidenze utili, ma non dimostrano che il modello sia stato distribuito.

Confronta la tua spiegazione della classificazione e della valutazione con le
[lezioni sulla classificazione di ML for Beginners di Microsoft](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Questo materiale supplementare sul machine learning classico non sostituisce la piattaforma Azure ML.

Se in seguito vorrai creare applicazioni di IA generativa, il percorso
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
di Microsoft è un percorso di apprendimento facoltativo e separato. I suoi modelli e flussi di lavoro per le applicazioni
non sostituiscono l’esperimento classico di Azure ML SDK v2 di questa lezione.

## Procedura guidata della soluzione

Il [notebook di riferimento](solution/notebook.ipynb) separa preparazione, addestramento,
selezione,/registrazione, distribuzione e pulizia. Leggi la cella esplicativa
prima di abilitare ogni fase. L’helper è condiviso con il notebook guidato, quindi
lo schema del payload e le impostazioni sicure dei processi non possono divergere in modo indipendente.

I risultati locali attesi sono 239/righe di addestramento e 60/righe di verifica, senza colonne/successive del target
nelle richieste e test offline superati. I modelli vincitori, le metriche e le etichette delle previsioni in tempo reale
dipendono dall’esecuzione; gli errori e l’indisponibilità della quota devono essere segnalati.

## Verifica delle conoscenze

1. Perché escludere `time` riduce la perdita di informazioni al momento della previsione senza dimostrare la validità clinica?
2. Quali costi possono persistere dopo che un cluster di addestramento con minimo zero diventa inattivo?

## Riepilogo del capitolo

Hai collegato un contratto dei dati a un flusso di lavoro AutoML limitato e versionato e hai imparato
fin dove arrivano le evidenze locali. Nella prossima lezione, la lezione 20, vedrai come interrogare le evidenze
nelle applicazioni del mondo reale.

[Quiz post-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Fonti e revisione delle versioni

Revisionato l’11 dicembre 2026:

- [Cronologia delle release di Azure ML](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) e [Cronologia delle release di Azure Identity](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): versioni stabili attuali dei client indicate sopra; le voci non ancora rilasciate non sono destinate all’installazione.
- [Release di PyYAML](https://github.com/yaml/pyyaml/releases): il parser fissato legge i metadati esportati del modello con `safe_load`; il profilo non è un file di blocco completo delle dipendenze transitive.
- [Configurare AutoML con SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, classificazione e limiti.
- [Esempio ufficiale di AutoML tabulare](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): processi secondari e artefatti generati; il set di dati è diverso dal nostro.
- [Guida agli endpoint gestiti MLflow](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): modelli registrati, scoring senza codice e scoring personalizzato esplicito, e `input_data`.
- [Autenticazione degli endpoint](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) e [autorizzazioni dell’area di lavoro](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Avviso sul supporto di SDK v1](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): il supporto è terminato il 30 giugno 2026; ciò non significa che ogni processo v1 esistente abbia smesso di funzionare.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->