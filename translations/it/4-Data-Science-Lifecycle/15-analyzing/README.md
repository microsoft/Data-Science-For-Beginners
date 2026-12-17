# Il ciclo di vita della scienza dei dati: analyzing

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/it/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Ciclo di vita della scienza dei dati: analisi - _Schizzo di [@nitya](https://twitter.com/nitya)_ |

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Obiettivi di apprendimento e prerequisiti

Usa l'ambiente Python del corso e avvia il notebook nella
directory. Partendo dalle lezioni 7 e 14, riassumerai, campionerai e
interrogherai i dati; individuerai incongruenze e spiegherai perché gli schemi non
dimostrano di per sé un nesso causale né la rappresentatività.

La fase di analisi del ciclo di vita dei dati verifica se i dati disponibili possono fornire una risposta a una domanda. Potrebbe rivelare che sono necessarie prove aggiuntive o diverse. Questa fase può anche valutare se un modello affronta il problema previsto. Questa lezione si concentra sull'analisi esplorativa dei dati (EDA): tecniche per individuare caratteristiche, relazioni e limiti prima della modellazione.

 Useremo un set di dati di esempio tratto da [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) per mostrare come applicare queste tecniche con Python e la libreria Pandas. Il set di dati contiene il conteggio di alcune parole comuni presenti nelle email, le cui fonti sono anonime. Usa il [notebook](notebook.ipynb) in questa directory per seguire la lezione.

## Analisi esplorativa dei dati

Nella fase di acquisizione del ciclo di vita, i dati vengono raccolti e si definiscono i problemi e le domande da affrontare. Ma come facciamo a sapere se i dati possono contribuire al risultato finale? 
Ricorda che, quando acquisisce i dati, un data scientist può porsi le seguenti domande:

-   Ho dati sufficienti per risolvere questo problema?
-   La qualità dei dati è adeguata a questo problema?
-   Se grazie a questi dati scopro ulteriori informazioni, dovremmo valutare di modificare o ridefinire gli obiettivi?
L'analisi esplorativa dei dati è il processo che permette di conoscere i dati e può essere usata per rispondere a queste domande e individuare le difficoltà legate all'uso del set di dati. Vediamo alcune delle tecniche utilizzate a questo scopo.

## Profilazione dei dati, statistiche descrittive e Pandas

Come valutiamo se abbiamo dati sufficienti per risolvere questo problema? La profilazione dei dati può riassumere e raccogliere informazioni generali sul nostro set di dati mediante tecniche di statistica descrittiva. La profilazione ci aiuta a capire quali dati abbiamo a disposizione, mentre le statistiche descrittive ci aiutano a capire in che quantità sono disponibili. 

Nelle lezioni precedenti abbiamo usato il metodo di pandas [`describe()` metodo](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) per riassumere le colonne numeriche. Riporta il numero di valori non mancanti, i valori minimi e massimi, le medie, le deviazioni standard e i quantili. Questi riepiloghi aiutano a esaminare la copertura e i valori insoliti, ma non dimostrano di per sé che i dati siano sufficienti o rappresentativi.

## Campionamento e interrogazione

Esaminare tutto un set di dati di grandi dimensioni può richiedere molto tempo. Un campione è una selezione più ridotta che ci aiuta a esaminare i dati. Un campione più ampio e ben progettato può ridurre l'incertezza casuale, ma la sola dimensione non può correggere una distorsione di selezione. Per generalizzare a una popolazione, è necessario capire come sono state selezionate le osservazioni. Il notebook usa `random_state=42` così che l'ispezione di dieci righe sia ripetibile; questo non rende rappresentativa la fonte delle email sottostante.
Pandas include la [`sample()` funzione nella propria libreria](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) a cui puoi passare un argomento che specifica quanti campioni casuali vuoi ottenere e utilizzare. 

Le interrogazioni generali dei dati possono aiutarti a rispondere ad alcune domande e verificare alcune ipotesi. A differenza del campionamento, le interrogazioni permettono di controllare e concentrarsi su parti specifiche dei dati che suscitano domande. 
Il [`query()` metodo](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtra **le righe** usando una condizione. Nel notebook, `email_df.query("the < to")` seleziona le email in cui le occorrenze di “to” sono più numerose di quelle di “the”. La selezione delle colonne è un'operazione distinta, ad esempio `email_df[["the", "to"]]`.

## Esplorare con le visualizzazioni

Non devi aspettare che i dati siano completamente ripuliti e analizzati per iniziare a creare visualizzazioni. Anzi, una rappresentazione visiva durante l'esplorazione può aiutare a individuare schemi, relazioni e problemi nei dati. Inoltre, le visualizzazioni permettono di comunicare con chi non si occupa della gestione dei dati e offrono l'occasione di condividere e chiarire ulteriori domande che non sono state affrontate nella fase di acquisizione. Consulta la [sezione sulle visualizzazioni](../../3-Data-Visualization/README.md) per scoprire alcuni metodi molto diffusi di esplorazione visiva.

## Esplorare per individuare incongruenze

Tutti gli argomenti di questa lezione possono aiutare a individuare valori mancanti o incoerenti, ma pandas fornisce funzioni per verificare alcuni di questi casi. [isna() o isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) consentono di verificare la presenza di valori mancanti. Quando esplori questi valori nei dati, è importante indagare innanzitutto perché si sono presentati. Questo può aiutarti a decidere quali [azioni intraprendere per risolvere il problema](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Compito

[Esplorare per trovare risposte](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->