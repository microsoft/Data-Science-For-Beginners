# Lavorare con i dati: non relazionalil Data

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/it/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Lavorare con i dati NoSQL - _Sketchnote di [@nitya](https://twitter.com/nitya)_ |

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/10)

I dati non si limitano ai database relazionali. Questa lezione si concentra sui dati non relazionali e presenta le basi dei fogli di calcolo e di NoSQL.

## Obiettivi di apprendimento e prerequisiti

Partendo dalla lezione 05, confronteremo cartelle di lavoro tabulari con documenti JSON, calcoleremo i profitti usando riferimenti di cella e filtreremo i campi dei documenti. Per l'esercizio con il foglio di calcolo servono Excel o LibreOffice Calc. L'esercizio facoltativo con Cosmos DB in locale ha requisiti specifici per piattaforma indicati di seguito e non richiede un abbonamento Azure.

## Fogli di calcolo

I fogli di calcolo sono un modo familiare per archiviare ed esplorare i dati senza dover prima configurare un database. In questa lezione imparerai i loro componenti di base, le formule e le funzioni. Gli esempi usano Microsoft Excel; altre applicazioni per fogli di calcolo spesso offrono funzionalità simili con nomi diversi.

![Una cartella di lavoro vuota di Microsoft Excel con due fogli di lavoro](../../../../translated_images/it/parts-of-spreadsheet.120711c82aa18a45.webp)

Un foglio di calcolo è un file, accessibile nel file system di un computer, dispositivo o sistema di file basato sul cloud. Il software può essere basato su browser oppure un'applicazione da installare sul computer o scaricare come app. In Excel questi file sono chiamati anche **cartelle di lavoro** e questa terminologia verrà usata per il resto della lezione.

Una cartella di lavoro contiene uno o più **fogli di lavoro**, ciascuno identificato da una scheda. Un foglio di lavoro contiene **celle**, che contengono valori o formule. Una cella è l'intersezione di una riga e di una colonna: le colonne sono contrassegnate da lettere e le righe da numeri. Per esempio, `B3` è la cella della colonna B, riga 3. Le celle di intestazione descrivono il significato dei valori di una riga o colonna.

Per mettere in pratica questi concetti, useremo l'esempio di inventario incluso, distribuito originariamente tramite [Microsoft Templates](https://templates.office.com/).

### Gestione di un inventario 

Il file del foglio di calcolo denominato "InventoryExample" è un foglio di calcolo formattato con gli articoli di un inventario e contiene tre fogli di lavoro, le cui schede sono denominate "Inventory List", "Inventory Pick List" e "Bin Lookup". La riga 4 del foglio di lavoro Inventory List è l'intestazione, che descrive il valore di ogni cella della colonna di intestazione.

Apri una copia di `InventoryExample.xltm` in Excel con **le macro disabilitate**. L'esercizio di lettura delle formule non richiede VBA. In LibreOffice Calc, esamina le formule, ma aspettati alcune differenze di formattazione; né il caricamento del file né la visualizzazione di un valore memorizzato nella cache verificano il ricalcolo.

![Una formula evidenziata in un esempio di elenco di inventario in Microsoft Excel](../../../../translated_images/it/formula-excel.ad1068c220892f5e.webp)

In alcuni casi, il valore di una cella dipende dai valori di altre celle. Il foglio di calcolo Inventory List tiene traccia del costo di ogni articolo dell'inventario, ma cosa succede se vogliamo conoscere il valore complessivo di tutto l'inventario? [**Le formule**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) eseguono operazioni sui dati delle celle e, in questo esempio, vengono usate per calcolare il costo dell'inventario. Questo foglio di calcolo usa una formula nella colonna Inventory Value per calcolare il valore di ciascun articolo moltiplicando la quantità sotto l'intestazione QTY per il costo nelle celle sotto l'intestazione COST. Facendo doppio clic su una cella o evidenziandola, verrà visualizzata la formula. Noterai che le formule iniziano con un segno di uguale, seguito dal calcolo o dall'operazione. 

![Una funzione evidenziata in un esempio di elenco di inventario in Microsoft Excel](../../../../translated_images/it/function-excel.be2ae4feddc10ca0.webp)

Per sommare la colonna Inventory Value, usa la funzione [**SUM**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Una funzione è un calcolo denominato; i suoi **argomenti** sono i valori o gli intervalli di celle che utilizza. Per esempio, `=SUM(D5:D10)` somma i valori delle celle da D5 a D10. Nell'esempio di inventario, esamina la formula in `B3` per vedere quali celle del valore dell'inventario concorrono al totale.

## NoSQL

NoSQL è un termine generico che indica i diversi modi di archiviare dati non relazionali e può essere interpretato come "non-SQL", "non relazionale" o "non solo SQL". Questi tipi di sistemi di database si possono suddividere in 4 categorie.

![Rappresentazione grafica di un archivio chiave-valore che mostra 4 chiavi numeriche univoche associate a 4 valori diversi](../../../../translated_images/it/kv-db.e8f2b75686bbdfcb.webp)
> Fonte: [Michał Białecki Blog](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[I database](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) chiave-valore abbinano chiavi univoche, ovvero identificatori univoci associati a un valore. Queste coppie vengono archiviate usando una [tabella hash](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) con una funzione hash appropriata.


![Rappresentazione grafica di un archivio a grafo che mostra le relazioni tra persone, i loro interessi e i luoghi](../../../../translated_images/it/graph-db.d13629152f79a9da.webp)
> Fonte: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[I database a grafo](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) descrivono le relazioni tra i dati e sono rappresentati come raccolte di nodi e archi. Un nodo rappresenta un'entità, qualcosa che esiste nel mondo reale, come uno studente o un estratto conto bancario. Gli archi rappresentano la relazione tra due entità. Ogni nodo e arco ha proprietà che forniscono informazioni aggiuntive sui nodi e sugli archi.

![Rappresentazione grafica di un archivio colonnare che mostra un database clienti con due famiglie di colonne denominate Identity e Contact Info](../../../../translated_images/it/columnar-db.ffcfe73c3e9063a8.webp)

[Gli archivi](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) colonnari organizzano i dati in colonne e righe, come una struttura dati relazionale, ma ogni colonna è suddivisa in gruppi chiamati famiglie di colonne, in cui tutti i dati di una colonna sono correlati e possono essere recuperati e modificati come un'unica unità. 


### Archivi di documenti con Azure Cosmos DB 

[Gli archivi](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) di documenti si basano sul concetto di archivio chiave-valore e sono composti da una serie di campi e oggetti. In questa sezione esploreremo i database di documenti con l'emulatore Cosmos DB. 

Azure Cosmos DB for NoSQL archivia documenti JSON e supporta un linguaggio di query simile a SQL. `SELECT` e `WHERE` sarà familiare dalla [lezione precedente](../05-relational-databases/README.md), ma non si tratta dello stesso dialetto SQL né dello stesso modello relazionale. Per esempio, i join di Cosmos DB operano all'interno di un elemento, non tra contenitori come avviene tra tabelle nei join relazionali. Useremo l'emulatore Cosmos DB locale per esercitarci con l'importazione di documenti e le query.

Un documento è una raccolta di campi e valori di oggetti, in cui i campi descrivono ciò che rappresenta il valore dell'oggetto. Di seguito è riportato un esempio di documento.

```json
{
    "firstname": "Eva",
    "age": 44,
    "id": "8c74a315-aebf-4a16-bb38-2430a9896ce5",
    "_rid": "bHwDAPQz8s0BAAAAAAAAAA==",
    "_self": "dbs/bHwDAA==/colls/bHwDAPQz8s0=/docs/bHwDAPQz8s0BAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f95-010a691e01d7\"",
    "_attachments": "attachments/",
    "_ts": 1630544034
}
```

I campi di interesse in questo documento sono: `firstname`, `id`, e `age`. Gli altri campi con i trattini bassi sono stati generati da Cosmos DB.

#### Esplorare i dati con l'emulatore Cosmos DB

Usa localmente l'emulatore **Azure Cosmos DB for NoSQL** , non un account Azure a pagamento. La [guida ufficiale alla configurazione](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) fornisce un programma di installazione per Windows (Windows 10 a 64 bit/11 o Windows Server 2019, installazione con privilegi amministrativi, almeno 2 GB di RAM e 10 GB di spazio su disco). Segui la guida per avviare l'emulatore e aprire Esplora dati locale. Installalo solo su un computer per il quale hai l'autorizzazione a modificare i certificati e le regole del firewall.

Gli utenti/di Linux e macOS dovrebbero consultare le [varianti dell'emulatore e le relative limitazioni](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) e la [documentazione dell'emulatore Linux](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), invece di presumere che le istruzioni per Windows funzionino senza modifiche. Le varianti differiscono per piattaforme e funzionalità supportate. Segui le istruzioni per l'importazione dei certificati; non disabilitare la convalida TLS. Queste istruzioni sono state riviste nel dicembre 2026; l'interfaccia dell'emulatore non è stata verificata durante questo aggiornamento.

L'emulatore avvia una finestra del browser, in cui la vista Explorer consente di esplorare i documenti.

![La vista Explorer dell'emulatore Cosmos DB](../../../../translated_images/it/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Crea un database locale denominato `SampleDB` e un contenitore denominato `Persons` con la chiave di partizione `/id`. Un contenitore contiene documenti. Per rendere riproducibili i risultati, usa i sei record inclusi in `PersonsData.json`, **non** un insieme di dati “Start with Sample” che può variare a seconda della versione. Con **New Item**, incolla un oggetto alla volta e aggiungi una stringa univoca `id` (`"person-1"` fino a `"person-6"`), poi salva. Non copiare l'array JSON esterno come singolo elemento. Se usi un'interfaccia di caricamento in blocco, verifica che importi sei documenti distinti e generi o mantenga ID stringa univoci.

![Esplorazione dei dati di esempio nell'emulatore Cosmos DB](../../../../translated_images/it/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Eseguire query sui dati dei documenti con l'emulatore Cosmos DB

Possiamo anche eseguire query sui dati di esempio facendo clic sul nuovo pulsante SQL Query, il (secondo pulsante da sinistra).

`SELECT * FROM c` restituisce tutti i documenti nel contenitore. Aggiungiamo una clausola where e troviamo tutte le persone con meno di 40 anni.

`SELECT * FROM c where c.age < 40`

 ![Esecuzione di una query SELECT sui dati di esempio nell'emulatore Cosmos DB per trovare i documenti con un valore del campo age inferiore a 40](../../../../translated_images/it/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Con le sei persone incluse, la query restituisce **quattro** documenti: Christophe, Prema, Arthur e Zoe. Lo screenshot meno recente mostra dati di esempio diversi; i risultati dovrebbero corrispondere ai record inclusi.

#### JSON e documenti

JSON rappresenta oggetti, array e valori primitivi. Il `PersonsData.json` file contiene i sei oggetti usati sopra. Verifica gli ID stringa univoci e la chiave di partizione prima dell'importazione; una risposta JSON non è automaticamente un elemento valido del database.

Potrebbe essere necessario preparare la risposta JSON di un'API prima che diventi un elemento del database: controllane la struttura, l'identificatore, la chiave di partizione e i campi riservati. L'esempio storico seguente rappresenta un tweet recuperato dall'account Twitter di Microsoft e archiviato come documento.

```json
{
    "created_at": "2021-08-31T19:03:01.000Z",
    "id": "1432780985872142341",
    "text": "Blank slate. Like this tweet if you’ve ever painted in Microsoft Paint before. https://t.co/cFeEs8eOPK",
    "_rid": "dhAmAIUsA4oHAAAAAAAAAA==",
    "_self": "dbs/dhAmAA==/colls/dhAmAIUsA4o=/docs/dhAmAIUsA4oHAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f84-a0958ad901d7\"",
    "_attachments": "attachments/",
    "_ts": 1630537000
}
```

I campi di interesse in questo documento sono: `created_at`, `id`, e `text`.

Si tratta di un'istantanea storica di Twitter del **2021**, , non di un'istruzione a chiamare oggi l'API di X/Twitter. Non è necessario un account API. Quando importi gli oggetti tweet forniti, mantieni le relative stringhe `id`, `text` e `created_at`; ometti i campi generati da Cosmos `_rid`, `_self`, `_etag`, `_attachments` e `_ts` . L'emulatore genera i propri metadati.

## 🚀 Sfida


Usa i dieci record storici in `TwitterData.json` in un contenitore separato:

1. Crea una copia di lavoro separata del file JSON. Per ogni oggetto, mantieni `id`, `text` e `created_at`; rimuovi i campi generati da Cosmos elencati sopra.
1. Seleziona **New Container**, , scegli il `SampleDB` database esistente e assegna un nome al contenitore `Tweets`.
1. Imposta la chiave di partizione su `/id`. Verifica di usare l' **emulatore locale**, , non un account Azure a pagamento.
1. Apri `Tweets` e usa **Upload Item** per importare la copia ripulita. Se la variante dell'emulatore in uso non supporta il caricamento in blocco, usa **New Item** per ogni oggetto.
1. Esegui `SELECT * FROM c` e verifica la presenza di **dieci elementi distinti**, , ciascuno con la propria stringa univoca originale `id`. Non salvare l'array esterno come singolo elemento.

Prova a eseguire alcune query select per trovare i documenti che contengono Microsoft nel campo text. Suggerimento: prova a usare la parola chiave [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Query di riferimento: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Rispetta le maiuscole e le minuscole mostrate qui: sei dei dieci oggetti tweet forniti contengono `Microsoft`. Se l'emulatore non è disponibile, puoi comunque esaminare il JSON e applicare un filtro Python equivalente (`'Microsoft' in item['text']`) per comprendere i dati, ma questo **non convalida** l'esecuzione delle query Cosmos.

### Convalida facoltativa in fase di esecuzione

Lo script di supporto del manutentore [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) esegue queste importazioni e query su un endpoint **NoSQL** già in esecuzione. In modalità emulatore crea un database di convalida con un nome univoco, controlla le chiavi di partizione e i cicli di andata e ritorno dei documenti, quindi elimina solo quel database. Verifica inoltre che un elemento duplicato venga rifiutato con HTTP 409 e una query non valida con HTTP 400. Non installa un emulatore, non configura un account Azure e non convalida l'interfaccia di Esplora dati. `/id` Dalla radice del repository, installa le dipendenze facoltative in un ambiente isolato:

Prima di eseguirlo, fornisci

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

in modo riservato tramite l'ambiente e imposta `COSMOS_KEY` sull'endpoint HTTPS dell'emulatore `COSMOS_ENDPOINT` il valore predefinito è (. Segui le istruzioni ufficiali per l'importazione dei certificati; `https://localhost:8081/`)può puntare a un bundle di certificati PEM attendibili. Non disabilitare mai la verifica TLS e non eseguire il commit delle chiavi. I conteggi previsti sono `COSMOS_CA_BUNDLE` 6 persone, 4 con meno di 40 anni, 10 tweet e 6 corrispondenze case-sensitive per Microsoft **. Dipendenze o configurazioni mancanti segnalano una verifica bloccata, non superata.**. Missing dependencies or configuration report a blocked check, not a pass.

I test nel cloud costituiscono un percorso separato per i manutentori, esplicitamente autorizzato, e utilizzano **l'autenticazione Microsoft Entra senza chiavi**, non `COSMOS_KEY`. `dsbeg-validate-*` account NoSQL, un `dsbeg-validation-*` database e `Persons`/`Tweets` contenitori vuoti con chiave di partizione `/id` tramite le API di gestione di Azure. Le autorizzazioni del piano dati di Entra non sostituiscono le autorizzazioni di gestione necessarie per creare database e contenitori. Segui le indicazioni sui [ruoli nativi del piano dati di Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), limitando il ruolo predefinito Collaboratore dati a quel database dedicato.

Dopo aver verificato l'identità CLI con cui hai effettuato l'accesso e la sottoscrizione, fornisci privatamente l'endpoint ed esegui:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

In questa modalità, lo strumento ausiliario importa e interroga i dati; non crea né elimina il database predisposto. Il proprietario della risorsa deve eliminare l'account dedicato/e il relativo gruppo di risorse seguendo un `finally` percorso di pulizia e verificare in modo indipendente che non siano più presenti, anche se la convalida non riesce. Un resoconto API positivo non certifica che la pulizia sia stata eseguita. Non concedere mai autorizzazioni estese all'intera sottoscrizione per questo controllo.

I test nel cloud possono comportare costi e il loro esito non dimostra che l'emulatore locale o la sua interfaccia funzionino. Le normali richieste pull non devono effettuare il provisioning di risorse cloud né ricevere credenziali Azure. Possono eseguire i test con fixture della libreria standard e di isolamento, usando `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Quiz di fine lezione](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Ripasso e studio individuale

- A questo foglio di calcolo sono state aggiunte alcune opzioni di formattazione e funzionalità che questa lezione non tratta. Microsoft dispone di un'ampia [raccolta di documentazione e video](https://support.microsoft.com/excel) su Excel, se ti interessa approfondire.

- Questa documentazione architetturale descrive le caratteristiche dei diversi tipi di dati non relazionali: [Dati non relazionali e NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB è un database non relazionale basato sul cloud che può anche archiviare i diversi tipi NoSQL menzionati in questa lezione. Scopri di più su questi tipi in questo [modulo Microsoft Learn su Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Compito

[Profitti di Soda](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->