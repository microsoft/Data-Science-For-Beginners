# Definizione dei Dati

|![ Sketchnote di [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/it/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Definizione dei Dati - _Sketchnote di [@nitya](https://twitter.com/nitya)_ |

I dati sono costituiti da fatti, osservazioni e misurazioni utilizzati per esplorare quesiti e supportare decisioni consapevoli. Un **punto dati** è una singola osservazione o un valore all'interno di un **insieme di dati**, una raccolta di dati correlati. Gli insiemi di dati hanno formati e strutture diversi a seconda della fonte e dello scopo. Ad esempio, i guadagni mensili potrebbero essere in un foglio di calcolo, mentre uno smartwatch potrebbe registrare misurazioni della frequenza cardiaca in JavaScript Object Notation (**JSON**), un formato di testo per valori denominati e oggetti nidificati. Un singolo insieme di dati può contenere diversi tipi di dati.

Questa lezione si concentra sull'identificare e classificare i dati in base alle loro caratteristiche e alle loro fonti.

## Obiettivi di apprendimento e prerequisiti

Dopo le lezioni introduttive, classificherai le rappresentazioni, distinguerai le quantità dai codici di categoria e spiegherai la differenza tra dati primari e secondari dal punto di vista di un ricercatore. Non è richiesta alcuna programmazione. Esercitati a motivare una classificazione invece di memorizzare le estensioni.

## [Quiz Pre-Lezione](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Come vengono Descritti i Dati

### Dati Grezzi

I dati grezzi sono dati conservati nella forma in cui sono stati raccolti, prima delle trasformazioni utilizzate per un’analisi. Possono già avere una struttura: l’esportazione CSV originale di un sensore è comunque costituita da dati grezzi. Prima di modificarli, esamina il formato di origine, le unità di misura e i valori mancanti, e conserva una copia originale. «Strutturati», «semistrutturati» e «non strutturati» descrivono l’organizzazione dei dati, non se siano stati analizzati.

### Dati Quantitativi

I dati quantitativi sono osservazioni numeriche all'interno di un dataset e generalmente possono essere analizzati, misurati e usati matematicamente. Alcuni esempi di dati quantitativi sono: la popolazione di un paese, l'altezza di una persona o i guadagni trimestrali di un'azienda. Con un'analisi aggiuntiva, i dati quantitativi potrebbero essere usati per scoprire tendenze stagionali dell'Indice di Qualità dell'Aria (AQI) o stimare la probabilità del traffico nelle ore di punta in un normale giorno lavorativo.

### Dati Qualitativi

I dati qualitativi descrivono categorie o qualità, anziché quantità. Le categorie possono essere registrate in modo oggettivo (il modello di un'auto) o in modo soggettivo (l'opinione di una persona). Un numero di telefono è un identificativo, non una quantità: calcolare la media dei numeri di telefono non ha alcun significato utile. Memorizza gli identificativi come stringhe per preservare gli zeri iniziali e i prefissi internazionali. I timestamp sono dati temporali: le differenze tra timestamp possono misurare durate. I commenti in testo libero sono contenuti qualitativi, ma non necessariamente un insieme fisso di categorie.

### Dati Strutturati

I dati strutturati seguono uno schema definito, comunemente organizzato in righe e colonne. Ogni colonna ha un significato preciso e un tipo previsto. Le regole di convalida aiutano a garantire valori utili: un campo per il numero di telefono potrebbe richiedere un prefisso internazionale e un numero adeguato di cifre, mentre il valore viene memorizzato come testo per preservare `+` e gli zeri iniziali. Una regola dovrebbe essere adeguata allo scopo e alle persone rappresentate, anziché presumere che il formato sia uguale in ogni paese.

Un vantaggio dei dati strutturati è che possono essere organizzati in modo tale da poter essere correlati ad altri dati strutturati. Tuttavia, poiché i dati sono progettati per essere organizzati in un modo specifico, modificare la loro struttura complessiva può richiedere molto sforzo. Per esempio, aggiungere una colonna di email al foglio clienti che non può essere vuota significa che devi capire come aggiungere questi valori alle righe esistenti dei clienti nel dataset. 

Esempi di dati strutturati: un foglio di calcolo organizzato in modo coerentemente tabellare, una tabella relazionale oppure transazioni bancarie esportate con uno schema fisso. Un numero di telefono è il valore di un campo, non una struttura di dataset; un estratto conto bancario scansionato è un’immagine, non una tabella, finché il suo contenuto non viene estratto.

### Dati Non Strutturati

I contenuti non strutturati non si adattano direttamente a una tabella fissa di campi. Tra gli esempi figurano il testo di un commento di un cliente, una registrazione audio o una fotografia. Questi file hanno comunque formati tecnici e regole di codifica; «non strutturato» non significa «privo di qualsiasi struttura».

Per analizzare questo contenuto come una tabella, puoi prima estrarre caratteristiche come il conteggio delle parole o le dimensioni delle immagini. Conserva il contenuto originale e documenta come hai ricavato tali caratteristiche. Un record di sensore con campi denominati per temperatura e pressione è solitamente strutturato o semi-strutturato, anche se alcuni valori sono mancanti o non validi.

Esempi di dati non strutturati: file di testo, messaggi di testo, file video

### Semi-strutturati

I dati semi-strutturati hanno caratteristiche che li rendono una combinazione di dati strutturati e non strutturati. Tipicamente non seguono un formato di righe e colonne ma sono organizzati in modo considerato strutturato e possono seguire un formato fisso o un insieme di regole. La struttura varia tra le fonti, da una gerarchia ben definita a qualcosa di più flessibile che permette un’integrazione facile di nuove informazioni. I metadati sono indicatori che aiutano a decidere come i dati sono organizzati e memorizzati e possono avere vari nomi, basati sul tipo di dati. Alcuni nomi comuni per i metadati sono tag, elementi, entità e attributi. Per esempio, un tipico messaggio email ha un soggetto, un corpo e un set di destinatari e può essere organizzato in base a chi o quando è stato inviato. 

Esempi di dati semistrutturati: HTML e JavaScript Object Notation annidato (JSON). Un CSV con colonne coerenti è normalmente costituito da dati tabulari strutturati; anche un documento JSON può essere conforme a uno schema rigido. Classifica la rappresentazione e i campi effettivi, non soltanto l’estensione del nome del file. Un singolo dataset può contenere insieme quantità numeriche, identificatori categoriali e commenti non strutturati.

## Fonti di Dati 

Una fonte di dati è il luogo in cui i dati sono stati generati o ottenuti. **Dati primari** sono raccolti direttamente per lo studio attuale del ricercatore; **dati secondari** sono stati raccolti in precedenza o da qualcun altro e vengono riutilizzati. La distinzione dipende da chi pone la domanda e dal motivo per cui i dati sono stati raccolti, non dal fatto che siano arrivati tramite un'API o un file. Le osservazioni sulla foresta pluviale possono essere primarie per il team di ricerca sul campo e secondarie per un altro team che le riutilizza.

I database sono una fonte comune e si basano su un sistema di gestione del database per ospitare e mantenere i dati, dove gli utenti usano comandi chiamati query per esplorare i dati. I file come fonti di dati possono essere file audio, immagine e video così come fogli di calcolo come Excel. Le fonti internet sono un luogo comune per ospitare dati, dove possono essere trovati database e file. Le Application Programming Interfaces, note anche come API, permettono ai programmatori di creare modi per condividere dati con utenti esterni attraverso internet, mentre il processo di web scraping estrae dati da una pagina web. Le [lezioni in Working with Data](../../../../../../../../../2-Working-With-Data) si concentrano su come usare varie fonti di dati. 

## Conclusione

In questa lezione abbiamo imparato:

- Che cosa sono i dati
- Come vengono descritti i dati
- Come i dati sono classificati e categorizzati
- Dove si possono trovare i dati

## 🚀 Sfida

Usa la funzione di ricerca di Kaggle [dei dataset](https://www.kaggle.com/datasets) per trovare 3–5 dataset. Controlla la licenza e i requisiti di accesso di ciascun dataset, quindi classifica i suoi contenuti effettivi:

- Quali campi sono quantitativi, qualitativi o temporali? Un dataset può includerli tutti e tre.
- I dati sono strutturati, non strutturati o semi-strutturati?

## [Quiz Post-Lezione](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Revisione & Studio Autonomo

- Questa unità Microsoft Learn, intitolata [Identificare i formati di dati](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) offre una dettagliata suddivisione di dati strutturati, semi-strutturati e non strutturati.

## Compito

[Classificare i Dataset](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->