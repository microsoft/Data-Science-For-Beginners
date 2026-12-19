# Valutazione di un set di dati

Un cliente si è rivolto al tuo team per chiedere aiuto nell'analisi delle abitudini di spesa stagionali dei passeggeri dei taxi a New York.

Vuole sapere: **I passeggeri dei taxi gialli a New York lasciano mance più alte agli autisti in inverno o in estate?**

Il tuo team si trova nella fase di [Acquisizione](README.md#capturing) del ciclo di vita della data science e sei responsabile della gestione del set di dati. Ti sono stati forniti un notebook e [dati](../../../../data/taxi.csv) da esplorare.

In questa directory è presente un [notebook](notebook.ipynb) che usa Python per caricare i dati delle corse dei taxi gialli dalla [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Puoi anche aprire il file dei dati dei taxi con un editor di testo o un programma per fogli di calcolo come Excel.

## Istruzioni

- Valuta se i dati di questo set possono aiutare a rispondere alla domanda.
- Esplora il catalogo [NYC Open Data](https://data.cityofnewyork.us/browse). Individua un altro set di dati che potrebbe aiutare a rispondere alla domanda del cliente.
- Scrivi tre domande che porresti al cliente per chiarire il problema.

Consulta il [dizionario dei dati](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) e la [guida utente](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) per ulteriori informazioni.

## Griglia di valutazione

| Criterio | Eccellente | Adeguato | Da migliorare |
| --- | --- | --- | --- |
| Idoneità dei dati | Controlla le date, le unità, i valori mancanti e il campione di 200 righe; distingue questo campione dall'insieme di tutte le corse a New York. Spiega che le mance registrate non includono quelle in contanti. | Controlla le date e le colonne pertinenti; individua almeno una limitazione. | Presume che il campione rappresenti tutte le corse senza verificarlo. |
| Ulteriori evidenze | Cita un altro set di dati e spiega le chiavi di collegamento, la copertura e in che modo aiuterebbe a rispondere alla domanda. | Individua un set di dati pertinente e ne spiega lo scopo. | Non fornisce alcuna fonte o alcun collegamento con la domanda. |
| Domande per le parti interessate | Pone tre domande distinte per chiarire cosa significhi «di più» in termini di (importo o percentuale), popolazione/, periodo di tempo e decisione da prendere. | Pone tre domande pertinenti, in parte sovrapposte. | Pone meno di tre domande pertinenti. |
| Conclusione | Motiva se siano necessarie ulteriori evidenze senza sostenere che esista un effetto stagionale causale. | Formula una conclusione indicando una limitazione. | Indica senza fondamento quale stagione sia quella con le mance più alte. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->