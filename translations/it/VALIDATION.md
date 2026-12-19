# Convalida del corso in inglese

Il corso include esempi di riferimento eseguibili, esercizi per studenti deliberatamente incompleti
e attività che richiedono un browser, un foglio di calcolo, R o un account Azure.
Questi richiedono controlli diversi. Un'importazione Python riuscita o una compilazione JavaScript
non dimostra che tutte le lezioni funzionino.

Segui prima [INSTALLATION.md](INSTALLATION.md) . Usa un ambiente Python isolato
e il profilo delle dipendenze incluso nel repository. Il profilo locale è separato da quello dell'SDK
[di Azure Machine Learning](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Il percorso cloud resta incentrato sul machine learning classico su dati tabellari in Azure ML Studio
e SDK v2, non su una migrazione a un'altra piattaforma di IA.

## Ambito limitato all'inglese

`scripts/english-manifest.json` identifica la lezione in inglese e le relative fonti di distribuzione
. `scripts/python-assets.json` classifica i notebook per ruolo e requisiti di esecuzione. Includi il catalogo dei quiz in inglese scritto dagli autori sotto
; escludi ogni catalogo non inglese,
`quiz-app/src/assets/translations/en`l'albero delle traduzioni
nella directory radice,/annidato e le directory `translated_images`.
generate `artifacts` sono escluse, così l'output della convalida locale
non viene conteggiato come materiale sorgente del corso.

Non compilare i TODO degli studenti solo per ottenere un'esecuzione riuscita. Non correggere il
modulo HTML deliberatamente difettoso dell'attività preparatoria come se fosse la
soluzione di riferimento. Non modificare le sezioni di traduzione generate nei file radice.
Quando aggiungi una risorsa in inglese, aggiorna il relativo inventario e i controlli di accettazione.

## Esempi Python locali

Dalla directory radice del repository:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

I test degli esempi avviano gli script dalla directory radice del repository, dalla loro directory
e da una directory non correlata; verificano risultati significativi e sei file PNG
effettivi. Coprono anche l'output reindirizzato in Windows e i flussi di lavoro per gli uccelli nelle modalità
interattiva/e non interattiva. I file generati restano in una directory temporanea.

Il profilo bloccato è stato risolto su Windows/con Python 3.13; le dipendenze specifiche di Windows
sono contrassegnate di conseguenza. CI lo installa in ambienti Linux e Windows puliti
per la baseline didattica esatta CPython 3.13.5 e per le versioni correnti 3.12/e 3.13 di manutenzione.
La baseline meno recente non è una raccomandazione per gli aggiornamenti di sicurezza; consulta
[INSTALLATION.md](INSTALLATION.md). Registra la versione effettiva dell'interprete e il
risultato di ogni job, invece di dedurre la compatibilità da un'esecuzione locale diversa.
`requirements.in` documenta gli intervalli delle dipendenze dirette; chi si occupa della manutenzione dovrebbe risolvere
e testare deliberatamente le modifiche, anziché rimuovere i pin dall'intero ambiente per correggere
un singolo pacchetto. Questo profilo didattico fissa pandas alla versione 2.3. Un job Linux separato/con CPython 3.13.5
aggiorna solo pandas alla versione corrente della serie 3.x ed esegue gli stessi controlli
senza modificare il lockfile didattico. Riporta separatamente la versione effettiva di pandas e il
risultato di quel job.

## Notebook con kernel pulito

Per prima cosa convalida la struttura e indica il ruolo di ogni risorsa:

```console
python scripts/validate_notebooks.py
```

Esegui i notebook di riferimento Python locali sottoposti a revisione:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Usa `--only <path-fragment>` per un'esecuzione mirata. Il runner usa il kernel di questo interprete,
non un kernel Jupyter installato arbitrariamente dall'utente. Copia le risorse di supporto in una directory temporanea,
esegue il notebook dalla posizione dichiarata al suo interno,
limita la durata delle celle e salva i notebook eseguiti `notebook-results.json`
al di fuori del checkout. Non scrive mai gli output di esecuzione nelle fonti delle lezioni.

Gli errori imprevisti fanno fallire l'esecuzione. L'eccezione didattica intenzionale della lezione sulla
preparazione dei dati è identificata per cella e tipo di eccezione; ciò non autorizza
a consentire tutti gli errori. Le celle shell per l'installazione/vengono rifiutate nel percorso di esecuzione locale. Installa le dipendenze prima di eseguire le analisi.
Le celle shell per l'installazione sono rifiutate nel percorso di esecuzione locale. Installa le dipendenze prima di eseguire le analisi.

Indica **superato**, **fallito**, **bloccato**, **esercizio intenzionale**, oppure
**superamento strutturale** in modo accurato. Un superamento strutturale non costituisce prova di esecuzione.
Le voci dei notebook cloud e R restano bloccate nel runner Python finché non vengono superati i relativi
controlli separati. `--require-all` restituisce un esito negativo se una voce di riferimento è ancora bloccata; il normale comando locale
verifica deliberatamente solo l'ambito locale dichiarato.
I grafici, R, i database e gli esercizi

## Dopo aver eseguito un notebook di grafici, controllane i grafici oltre all'esito dell'esecuzione:

unità, etichette, aggregazione, legende, avvisi sui gruppi con pochi dati e conclusioni devono
corrispondere ai dati. La sola presenza di un'immagine non dimostra che un grafico sia corretto.
Segui la

guida R in inglese [in un ambiente R](3-Data-Visualization/R/README.md) reale. I risultati Python e le immagini storiche non convalidano il codice R. Esegui
gli esempi che non richiedono installazioni con
, poi esamina i grafici generati. `Rscript --vanilla`Convalida gli esempi SQL con fixture locali pulite e il database degli aeroporti fornito,

inclusi i conteggi attesi dei join. Gli esercizi con fogli di calcolo richiedono una vera
applicazione per fogli di calcolo o un motore di calcolo compatibile; l'integrità ZIP non
dimostra che formule o grafici siano corretti. Non abilitare le macro della cartella di lavoro solo
per esaminare una lezione sulle formule. Per le analisi a risposta aperta, segui la rubrica di ciascun esercizio
invece di pretendere conclusioni identiche da tutti gli studenti.
Ricalcolo e rendering dei fogli di calcolo

### Il controllo ripetibile dei fogli di calcolo richiede LibreOffice Calc e gli strumenti Poppler

installati
e (`pdftotext` . Usa copie usa e getta della cartella finanziaria della lezione 6 e della cartella di comunicazione della lezione 16: `pdftoppm`)Il runner rimuove i risultati memorizzati delle formule, chiede a Calc di ricalcolare e controlla
il profitto lordo e i calcoli delle medie. Modifica i valori di input in copie separate per

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

verificare che le formule e le serie dei grafici si aggiornino. Esegue inoltre il rendering dei grafici
di comunicazione in PDF e PNG e controlla le etichette attese. I rapporti e le cartelle di lavoro usa e getta si trovano in
; gli hash delle cartelle di lavoro sorgente
devono rimanere invariati.
Se il motore non è disponibile, viene restituito il codice di uscita 2 e il controllo è
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`bloccato
, non superato. Un controllo superato con Calc in modalità headless dimostra la compatibilità del calcolo e del rendering,

non il comportamento dell'interfaccia utente di Microsoft Excel. Registra separatamente una verifica guidata in Excel per inserire formule, **modificare i dati dei grafici e osservare i valori e le etichette risultanti.**, Cosmos DB per NoSQL
Il profilo Cosmos facoltativo è separato dall'ambiente Python locale:
Questi test unitari controllano le fixture, le restrizioni degli endpoint, la responsabilità della pulizia e
la gestione degli errori senza connettersi a un servizio. Non dimostrano che un

### Emulator o un account Azure funzioni.

Per un Emulator locale esistente, imposta

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

in privato e, se necessario, considera attendibile il suo certificato tramite
. Non disabilitare la verifica TLS. L'endpoint predefinito è
I test su Azure live richiedono inoltre un account dedicato, esplicitamente autorizzato, un

database e `COSMOS_KEY` e
container con chiave di partizione `COSMOS_CA_BUNDLE` . Effettua il provisioning tramite le API di gestione, usa autorizzazioni minime e circoscritte per il data plane e imposta
in privato sull'endpoint HTTPS di quell'account. Sostituisci i segnaposto qui sotto `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

con la sottoscrizione e il database di test verificati:
`dsbeg-validate-*` Il runner controlla sei persone, quattro persone sotto i 40 anni, dieci tweet e sei corrispondenze `dsbeg-validation-*` con Microsoft sensibili alle maiuscole e minuscole. Richiede HTTP 409 per un elemento duplicato `Persons` e HTTP 400 per una query non valida e verifica che i file delle fixture
`Tweets` non siano stati modificati. I rapporti escludono le credenziali e il testo grezzo degli errori del provider. `/id`L'helper cloud non effettua il provisioning né elimina l'account di test predisposto
e il database: il proprietario autorizzato del gruppo di risorse deve rimuovere tali risorse di test e verificare `COSMOS_ENDPOINT`
la pulizia, anche in caso di errore. Il percorso Emulator locale rimuove solo il proprio
database temporaneo. Le dipendenze o i flag di opt-in mancanti sono

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

bloccati,
non
superati. Le prove dell'SDK NoSQL live non costituiscono prove dell'interfaccia utente di Emulator.
Quiz in inglese, sito web e PDF

Installa le dipendenze della directory radice e dei quiz usando i rispettivi lockfile:/Usa i comandi di convalida in inglese elencati nella directory radice
per i controlli del
catalogo, dei link locali e del browser. Esegui i controlli di lint,
compilazione e comportamento del grafo della lezione 13 nelle directory iniziali e **della soluzione. È intenzionale che un progetto iniziale non abbia archi**, prima del completamento dell'esercizio; non lo è una soluzione di riferimento che assegna
un arco al carattere sbagliato.

## Per le modifiche a Markdown, esegui:

Il controllo di qualità usa l'inventario in inglese e include anche la radice

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

. Verifica la struttura delle intestazioni, i blocchi di codice con etichetta e chiusi correttamente, `package.json` le colonne delle tabelle, gli spazi necessari per blocchi leggibili, i link vuoti e gli obiettivi
locali/e le ancore. I blocchi di traduzione generati sono esclusi senza alterare
i numeri di riga indicati per il sorgente. Per il significato di una spiegazione, la descrizione accessibile di un grafico o un'affermazione/scientifica è comunque necessaria una revisione umana; un linter non può stabilire l'accuratezza dei fatti.
La suite di test Python introduttiva esegue inoltre i tre esempi revisionati
in modo indipendente e ne controlla i calcoli e il comportamento con input vuoti.

Non esegue comandi shell arbitrari copiati da Markdown.

```console
npm run test:markdown
npm run validate:markdown
```

I test di accettazione del browser includono il primo e l'ultimo quiz in inglese, ID non validi,
`AGENTS.md`punteggio, completamento, ricaricamento diretto e la base di distribuzione documentata. I controlli del sito web
includono la navigazione e immagini locali rappresentative. Preserva il comportamento non inglese
senza modificare il contenuto generato./I controlli di accettazione del PDF devono verificare tutti e 20 i capitoli, testi e immagini
rappresentativi e le destinazioni dei link, non solo una
firma. I link in un
PDF distribuito non devono esporre il percorso locale del checkout di uno sviluppatore. I PDF generati e le compilazioni di test isolate

non sono modifiche al sorgente: non inserirli nel commit. Il file tracciato esistente
è un'eccezione intenzionale: rigeneralo dalla fonte finale `study_guide.md` con
, senza mai copiare un bundle da un altro branch.

Controllo live di Azure Machine Learning
Esegui i/test offline della lezione 19
prima di richiedere un job cloud. Creano entità SDK reali senza accesso alla rete e convalidano lo schema
sorgente, la suddivisione deterministica e il payload di scoring. Non

dimostrano
autorizzazioni Azure, addestramento, registrazione del modello o inferenza. `%PDF-` Per l'accettazione live, scegli esplicitamente la sottoscrizione, l'area di lavoro, il gruppo di risorse
e l'area geografica, quindi verifica autorizzazioni, quota, disponibilità degli SKU e budget.
Usa un'esecuzione di test con tag univoci; zero nodi di addestramento minimi e uno massimo;
`quiz-app/dist` prove AutoML e durata limitate; inferenza HTTPS autenticata e di breve durata, se facoltativa.
Non riutilizzare l'endpoint di un'altra persona né allentare le policy dell'organizzazione per far superare `npm --prefix quiz-app run build`un test.

## Registra gli hash sorgente e derivati, le versioni di dati, modello e

ambiente, gli ID dei job padre [e figlio, le metriche di valutazione finite, la struttura della risposta di scoring e il comportamento previsto per input](5-Data-Science-In-Cloud/19-Azure/README.md)
non validi. Le previsioni non sono etichette garantite né consigli clinici. Verifica
il flusso corrente di Studio separatamente dall'orchestrazione tramite SDK.
L'adattatore di scoring della lezione viene eseguito in un ambiente remoto revisionato e versionato, **non nell'ambiente SDK locale. Verifica sia le previsioni valide sia una richiesta non valida** contro l'adattatore effettivamente distribuito. Il rifiuto previsto è HTTP 400

o HTTP 424 con l'intestazione di errore del modello che indica 400/422. Un errore di autenticazione,
un'eccezione di parsing dell'SDK o un HTTP 404 dopo la rimozione non dimostrano che
il contratto degli input funzioni. Acquisisci la risposta prima della pulizia e registra l'hash esatto
del sorgente di scoring, in modo che una successiva correzione locale non venga scambiata per un esito live positivo.
Annulla i job non completati, rimuovi solo le risorse di test autorizzate
e verifica la pulizia. Archiviazione, immagini e log potrebbero continuare a generare costi dopo l'arresto

delle risorse di calcolo. Elimina un intero gruppo di risorse solo se era stato dedicato esplicitamente a questa/esecuzione e la relativa eliminazione era stata approvata. Un obiettivo di spesa non è un limite di fatturazione/Azure imposto./Automazione delle pull request
Il workflow del curriculum in inglese viene eseguito per le modifiche alle lezioni in inglese, ai dati di supporto,
agli esempi, al codice di distribuzione e ai relativi controlli. I percorsi riservati alle traduzioni sono
esclusi, mentre il catalogo dei quiz in inglese scritto dagli autori è incluso esplicitamente.

Il workflow controlla Markdown e i link locali, i quiz, il comportamento del browser, le interazioni
con i grafi, la distribuzione dei PDF, gli esempi Python e i notebook con kernel pulito. Job separati
verificano R e i contratti offline dell'SDK di Azure. Il job dell'SDK installa e/422,
controlla i profili separati di ML e Cosmos ed esegue i test delle fixture e/dell'isolamento di Cosmos senza autenticazione. Un job Linux con versione bloccata
Python 3.13
installa il vero motore per fogli di calcolo e conserva le prove di ricalcolo e
rendering, inclusi i rapporti delle esecuzioni fallite.

I test del contratto del workflow e actionlint con checksum verificano l'automazione
stessa. Le Actions usano revisioni immutabili, il checkout non conserva le credenziali
e le autorizzazioni delle PR sono di sola lettura. Le normali esecuzioni delle PR non ricevono credenziali Azure
e non creano risorse cloud a pagamento. I test live su Azure e le verifiche guidate
autenticate nel portale restano controlli di accettazione autorizzati separatamente.

## Prove di completamento

Registra le versioni di interprete,
Node,
R,

browser e SDK, i comandi esatti, i risultati, le
asserzioni significative e gli impedimenti rimanenti nella pull request o nel rapporto di convalida.
Non inserire nel commit credenziali, URL privati dei pacchetti, configurazioni specifiche della sottoscrizione,
rumore dei notebook eseguiti o set di dati generati,
modelli./Tutte e 20 le lezioni devono avere un esito pratico revisionato e uno stato di convalida esplicito.
I controlli non disponibili per R, fogli di calcolo, Studio o cloud live restano impedimenti visibili
a qualsiasi dichiarazione secondo cui l'intero corso «funziona completamente», anche se CI ha esito positivo.

Controlla prima
frammento
frammento
frammento
frammento

## frammento

frammento/frammento/frammento/frammento/frammento
frammento
frammento
frammento/frammento

frammento
frammento
frammento

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->