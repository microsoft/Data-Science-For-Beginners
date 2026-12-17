# Registro delle modifiche

Questo registro documenta le modifiche rivolte agli studenti al curriculum di inglese e
ai controlli usati per mantenerlo. Se torni al corso, inizia dalla voce più
recente.

Per un percorso tra le lezioni, consulta la [guida allo studio](study_guide.md).
Per i comandi riproducibili e i limiti di ciascun controllo, consulta
[VALIDATION.md](VALIDATION.md). Una voce non ancora rilasciata non implica che le
modifiche siano già state unite o distribuite.

## Non ancora rilasciato

Le domande sul corso e sulla configurazione ora usano il
[canale Discord dedicato](https://aka.ms/foundry/discord).
Le segnalazioni di bug riproducibili e le richieste di funzionalità restano su GitHub Issues, mentre le segnalazioni di sicurezza
restano private, come descritto in `SECURITY.md`.

Queste correzioni successive per Studio e le note di convalida non erano incluse
nell'aggiornamento unificato qui sotto.

### Interventi successivi su Studio

- **Layout PDF**: Aggiunti margini laterali e mantenuti i titoli insieme ai relativi
  contenuti per migliorare la leggibilità del corso esportato.
- **Indicazioni per l'accesso a Studio**: Aggiunte indicazioni per l'accesso tramite browser a schermo intero e controlli
  per verificare che Studio utilizzi l'account approvato, invece di presumere che condivida l'identità
  della CLI.
- **Verifica delle prove di distribuzione**: Un controllo successivo sull'ambiente live ha confermato richieste valide
  e non valide tramite SDK e HTTPS autenticato, verificando anche la pulizia circoscritta. Le prove dell'interfaccia utente di Studio restano separate da questi
  controlli sul servizio live e dalle regressioni nella gestione degli errori offline.
  e dai controlli offline di regressione nella gestione degli errori.
- **Caricamento dei dati in Studio**: Corrette le istruzioni valide solo per CSV per l'attuale
  procedura guidata (mltable) . Caricare solo la cartella di training preparata, contenente
  il CSV e le relative `MLTable` istruzioni di lettura; mantenere i dati holdout in locale.
- **Schema della variabile target per la classificazione**: Ora l'helper di preparazione converte esplicitamente
  il tipo `DEATH_EVENT` in intero nelle istruzioni MLTable. Studio
  rifiutava le etichette decimali dedotte automaticamente, anche se i valori erano 0 e 1.
  La correzione preserva i byte del CSV e la suddivisione holdout; gli asset esistenti
  richiedono una nuova versione, anziché la sovrascrittura dei file sottostanti. Studio ha confermato
  la variabile target Integer corretta. La procedura guidata seleziona nuovamente anche gli asset aggiornati
  e ricontrolla i fold di convalida dopo aver modificato la selezione dei dati.
- **Limiti dei processi di Studio**: Documentati il timeout minimo di prova di 15 minuti dell'interfaccia
  e il relativo controllo separato per lo stacking. Le prove di cinque minuti dell'SDK e
  la disattivazione esplicita di entrambi i metodi ensemble definiscono un profilo diverso;
  né i timeout della ricerca né un cluster con minimo zero garantiscono un limite di spesa.
- **Esame dei risultati in Studio**: Le prove basate solo sulla navigazione sono state sostituite da un
  esperimento completato e inviato tramite browser, dall'interpretazione della matrice di confusione,
  dall'ispezione del runtime MLflow e dalla registrazione del modello. Le istruzioni di distribuzione avanzate
  ora distinguono il supporto Entra per/lo scoring personalizzato dalla disponibilità
  di una versione esatta dell'ambiente curato; una versione non elencata richiede il
  fallback esplicito dell'SDK, non un runtime più recente non verificato.
- **Prove del servizio di Studio**: Modello addestrato in Studio verificato tramite SDK
  e HTTPS autenticato, con richieste valide e non valide. Il pannello
  Test del browser mostrava invece un errore di rete; la procedura guidata registra questo percorso UI
  irrisolto senza sostenere che i controlli del servizio provino l'inferenza nel browser
  o suggerire un'autenticazione più debole.

## 2026-12-11

L'aggiornamento in inglese è stato unito il
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Mantiene la struttura esistente di 20 lezioni e il percorso classico di Azure Machine Learning,
aggiornando al contempo esempi, spiegazioni e convalida.

Le traduzioni e le sezioni di traduzione generate non rientrano in questo aggiornamento.
Gli esercizi esistenti per gli studenti restano esercizi: i TODO intenzionali non vengono compilati
solo per far superare i controlli automatici.

### Aggiunto

- **Una guida allo studio per principianti**: Un percorso di dieci settimane, tappe di verifica delle lezioni,
  esempi Python progressivi, spiegazioni delle esercitazioni e corsi Microsoft per principianti
  facoltativi come approfondimento.
- **Copertura esplicita della convalida**: Gli inventari distinguono i riferimenti eseguibili,
  le configurazioni degli esercizi, gli scheletri vuoti e i percorsi separati per/R Cloud.
  L'esecuzione dei notebook usa kernel nuovi e scrive i risultati al di fuori del
  checkout.
- **Controlli di regressione**: I test coprono gli script introduttivi, i fixture SQL locali,
  la statistica, la preparazione con pandas, i calcoli R, i grafici, i quiz, i percorsi del browser, il comportamento dei grafi, la generazione dei PDF e i contratti offline dell'SDK di Azure.
  e i contratti offline dell'SDK di Azure.
- **Controlli di qualità per Markdown e workflow**: I controlli in sola lingua inglese coprono la struttura dei documenti
  e i riferimenti locali. I controlli delle PR verificano anche i contratti dei workflow,
  la sintassi dei workflow e la pulizia del browser in caso di errore.
- **Controlli con un vero motore per fogli di calcolo**: Copie temporanee delle cartelle di lavoro vengono
  ricalcolate e i relativi grafici vengono renderizzati in un profilo CI Linux; i casi con input modificati
  rilevano risultati di formule e serie di grafici non aggiornati.
- **Convalida NoSQL facoltativa**: Un profilo separato dell'SDK Cosmos e un runner controllano
  le importazioni, le query e i casi di rifiuto della lezione. Le PR eseguono solo i controlli di isolamento del
  fixture/offline; i test live richiedono una
  destinazione dedicata autorizzata e un responsabile esplicito delle operazioni di pulizia.
- **Profili riproducibili**: I controlli Linux e Windows coprono Python 3.12, 3.13
  e la versione esatta 3.13.5 usata per l'insegnamento, con un controllo separato di compatibilità con pandas 3.
  La versione precedente esatta non è un invito a
  evitare gli aggiornamenti di sicurezza correnti.

### Modificato

- **Lezioni di Azure ML classico**: Il workflow obsoleto dell'SDK v1 è stato sostituito con
  client dell'SDK v2, input di dati versionati, processi AutoML con limiti e contratti degli endpoint autenticati. Sono stati mantenuti espliciti
  i permessi cloud, le quote, i limiti del runtime e le operazioni di pulizia.
  e le operazioni di pulizia.
- **Indicazioni per l'apprendimento**: Aggiornate le istruzioni di configurazione, risoluzione dei problemi e
  per gli insegnanti, includendo l'assenza di un Dev Container incluso nel repository,
  il comportamento attuale dello sviluppo dei quiz e i requisiti di rete di Docsify.
- **Contesto degli strumenti e dei servizi**: Distinte le risorse storiche e
  i servizi ritirati dai percorsi di apprendimento supportati. I materiali correlati sull'IA generativa
  sono un approfondimento facoltativo, non un sostituto del ML classico.
- **Indicazioni per i manutentori**: Aggiornate `AGENTS.md` per descrivere gli effettivi
  ambienti, i limiti della sola lingua inglese, gli inventari delle fonti e le responsabilità di convalida
  effettivi.

### Corretto

- **Analisi e preparazione**: Corrette le spiegazioni statistiche, gli esempi SQL,
  l'aggregazione con pandas,/il comportamento di imputazione, la gestione del calendario e i
  percorsi che dipendevano dalla directory iniziale del terminale. L'imputazione della media
  ora spiega correttamente le medie per colonna e le colonne completamente mancanti.
- **Interpretazione dei dati**: Distinti i conteggi delle specie dalla densità
  della popolazione, le categorie Quasi minacciata da quelle minacciate, l'associazione dalla
  causalità e il sentiment del testo dalle prove sullo stato mentale di una persona.
- **Visualizzazione e quiz**: Corrette le connessioni del grafo di riferimento,
  l'interpretazione dei grafici e le chiavi di risposta in inglese ambigue o errate,
  preservando gli identificatori dei quiz e lo stato iniziale intenzionale.
- **Distribuzione**: Sostituita la configurazione di routing deprecata di Static Web Apps,
  ricompilato l'output dei quiz tracciato e rafforzati i controlli dei/link nei PDF.
- **Inventario delle fonti**: Escluse le directory `artifacts` generate, affinché l'output della
  convalida locale non venga scambiato per materiale sorgente del curriculum.
- **Contratti del servizio**: Aggiunti un adattatore di scoring consapevole della firma del modello,
  risposte strutturate alle richieste non valide, metadati degli artefatti del modello verificati
  e attese limitate per le operazioni di Azure. Le prove live restano separate
  dai controlli offline di regressione nella gestione degli errori.

### Baseline di sicurezza e consolidamento

- **Prerequisito di sicurezza**: Questo lavoro include il precedente aggiornamento di sicurezza
  in [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  inclusa la `css-what` sovrascrittura. Tale aggiornamento è un prerequisito, non una nuova
  correzione di sicurezza introdotta da questo registro delle modifiche.
- **Sicurezza delle dipendenze Markdown**: Limitata la dipendenza matematica del validatore a
  KaTeX 0.18.2 con patch e aggiunti controlli di regressione per le impostazioni di trust ereditate,
  senza modificare il profilo di compatibilità frontend esistente.
- **Una sola PR di aggiornamento**: Miglioramenti complementari selezionati da
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  sono stati incorporati in #877. Il duplicato è stato chiuso preservandone il branch e la
  cronologia.
- **Correzioni dei contributori mantenute**: L'intento utile di
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  di @kmsudhir e
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  di @aman7052 è incluso nell'aggiornamento consolidato, compresa la spiegazione della media per colonna.
  Queste PR sono state chiuse dopo la revisione e la conferma, in quanto superate,
  preservandone i branch.

### Limiti della convalida

- **I controlli locali e i servizi live sono diversi**: Una compilazione riuscita o un
  test offline dell'SDK non dimostrano i permessi di Azure, la registrazione del modello,
  l'inferenza distribuita o l'interfaccia attuale di Studio.
- **Il comportamento dei fogli di calcolo e del browser va verificato eseguendoli**: La struttura della cartella di lavoro
  non prova che il ricalcolo sia avvenuto; una pagina del browser vuota caricata correttamente non prova
  che i percorsi e le interazioni del corso funzionino.
- **Le prove valgono per una specifica revisione**: Registra i comandi esatti, le versioni del software,
  i risultati e i controlli irrisolti per il commit testato. Usa le prove aggiornate
  della PR invece di considerare una vecchia esecuzione riuscita come prova
  per modifiche successive.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->