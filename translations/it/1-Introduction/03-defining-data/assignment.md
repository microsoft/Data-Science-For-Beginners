# Classificazione dei set di dati

## Istruzioni

Segui le indicazioni di questo compito per identificare e classificare i dati con uno dei seguenti tipi per ciascuna categoria:

**Tipi di struttura**: Strutturati, semistrutturati o non strutturati

**Tipi di valore**: Qualitativi o quantitativi 

**Tipi di fonte**: Primaria o secondaria

Indica la prospettiva adottata e quali campi classifichi. Fornisci una motivazione di una frase per ogni scelta; sono benvenute classificazioni diverse per campi misti e alternative difendibili. La sola estensione di un file non determina la risposta.

1. Un'azienda è stata acquisita e ora ha una società madre. I data scientist hanno ricevuto dalla società madre un foglio di calcolo con i numeri di telefono dei clienti. 

Tipo di struttura:

Tipo di valore: 

Tipo di fonte: 

---

2. Uno smartwatch ha raccolto dati sulla frequenza cardiaca di chi lo indossa e i dati grezzi sono in formato JSON.

Tipo di struttura:

Tipo di valore: 

Tipo di fonte: 

---

3. Un'indagine sul morale dei dipendenti in un luogo di lavoro, archiviata in un file CSV. 

Tipo di struttura:

Tipo di valore: 

Tipo di fonte: 

---

4. Gli astrofisici consultano un database di galassie raccolto da una sonda spaziale. I dati contengono il numero di pianeti in ciascuna galassia.

Tipo di struttura:

Tipo di valore: 

Tipo di fonte: 

---

5. Un'app di finanza personale usa API per connettersi ai conti finanziari di un utente e calcolarne il patrimonio netto. L'utente può vedere tutte le transazioni disposte in righe e colonne, in un formato simile a un foglio di calcolo.

Tipo di struttura:

Tipo di valore: 

Tipo di fonte: 

## Rubrica di valutazione

Eccellente | Adeguato | Da migliorare
--- | --- | -- |
Classifica tutti e cinque gli scenari, spiega i tipi di campo e la prospettiva dell'analista e motiva le eventuali ambiguità | Fornisce classificazioni difendibili e motivazioni per almeno tre scenari | Fornisce etichette non motivate o tratta meno di tre scenari |

## Ragionamenti di riferimento

1. **Numeri di telefono dei clienti**: foglio di calcolo strutturato; identificatori qualitativi; dati secondari per gli analisti che li ricevono. Non è significativo eseguire operazioni aritmetiche sui numeri di telefono.
2. **Rilevazioni dell'orologio**: JSON semistrutturato (o strutturato se viene applicato uno schema fisso); frequenza cardiaca quantitativa più timestamp temporali; dati primari per chi li indossa e raccoglie le rilevazioni per questo studio, secondari per un ricercatore che li riutilizza.
3. **Indagine sul morale**: CSV strutturato; categorie ordinali per le scale di valutazione e testo libero qualitativo. I punteggi richiedono un'analisi motivata, anziché presumere che le distanze tra le categorie siano uguali. Dati primari per il team che conduce l'indagine; secondari quando vengono riutilizzati.
4. **Database delle galassie**: tabella strutturata; conteggi quantitativi e identificatori qualitativi delle galassie; dati primari per lo studio della missione che li ha raccolti, secondari per altri analisti. Stabilire se le misurazioni supportino davvero i conteggi di pianeti indicati è una questione distinta di qualità dei dati.
5. **App finanziaria**: tabella strutturata di transazioni contenente importi quantitativi, identificatori qualitativi dei conti e date temporali. Di solito sono dati secondari per l'analisi dell'app, perché le transazioni sono state raccolte dalla banca.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->