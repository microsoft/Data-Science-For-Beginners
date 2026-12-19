# Esplorare alla ricerca di risposte

Questa è la continuazione dell’ [esercizio](../14-Introduction/assignment.md)della lezione precedente, in cui abbiamo dato una breve occhiata al set di dati. Ora lo esamineremo più a fondo.

Ancora una volta, la domanda a cui il cliente vuole una risposta è: **I passeggeri dei taxi gialli di New York lasciano ai conducenti mance più alte in inverno o in estate??**

Il tuo team si trova nella fase di [Analisi](README.md) del ciclo di vita della Data Science, in cui è responsabile dell’analisi esplorativa dei dati del set di dati. Ti sono stati forniti un notebook e un set di dati contenente 200 corse in taxi effettuate a gennaio e luglio 2019.

## Istruzioni

In questa directory trovi un [notebook](assignment.ipynb) e i dati della [Commissione taxi e limousine](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Consulta il [dizionario del set di dati](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) e la [guida per gli utenti](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) per ulteriori informazioni sui dati.


Usa alcune delle tecniche di questa lezione per svolgere la tua analisi esplorativa dei dati (EDA) nel notebook (aggiungi celle, se vuoi) e rispondi alle seguenti domande:

- Quali altri fattori presenti nei dati potrebbero influire sull’importo della mancia?
- Quali colonne probabilmente non saranno necessarie per rispondere alle domande del cliente?
- In base a quanto fornito finora, i dati sembrano offrire prove di un comportamento stagionale nel lasciare la mancia?


## Rubrica di valutazione

| Criterio | Eccellente | Adeguato | Da migliorare |
| --- | --- | --- | --- |
| Analisi riproducibile | Il notebook viene eseguito da questa directory; controlla le 200 righe, le date, i valori mancanti e le unità di misura, e documenta eventuali filtri applicati. | Il codice viene eseguito e include riepiloghi di base. | I risultati non sono riproducibili o i filtri non sono spiegati. |
| Confronti | Confronta gennaio e luglio usando riepiloghi e un grafico con etichette; distingue l’importo della mancia dalla percentuale della mancia e gestisce esplicitamente le tariffe pari a zero. | Effettua un confronto con etichette usando un riepilogo adeguato. | Confronta quantità non compatibili o non specifica chiaramente le unità di misura. |
| Distorsioni e fattori confondenti | Esamina il tipo di pagamento (le mance in contanti non vengono registrate), le tariffe/la durata delle corse e il campione ridotto e non rappresentativo. | Spiega almeno un fattore confondente pertinente o un limite del campionamento. | Considera la correlazione come prova che la stagione determina il comportamento relativo alle mance. |
| Risposta | Risponde a tutte e tre le domande fornendo prove e indicando l’incertezza; «prove insufficienti» è una risposta accettabile. | Risponde alle domande fornendo qualche prova. | Impone una conclusione a favore dell’inverno/o dell’estate senza supporto. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->