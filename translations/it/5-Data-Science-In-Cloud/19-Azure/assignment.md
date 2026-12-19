# Un esperimento riproducibile con Azure ML SDK v2

## Istruzioni

Usa i dati sull'insufficienza cardiaca della lezione oppure proponi un altro dataset tabellare autorizzato per la
classificazione, con una variabile obiettivo esplicita e un momento di previsione definito. Non usare
cartelle cliniche private. Prepara un dizionario dei dati, la fonte, la/licenza,/somma di controllo,
suddivisione/in training e test e una motivazione per l'esclusione delle fughe di dati.

Esegui i test locali dello schema e del/payload e crea un job AutoML con SDK v2, specificando
esplicitamente le versioni dei dati, la metrica di validazione e i limiti di/tempo di calcolo.
Spiega come lo confronteresti con una baseline semplice. Non usare il set di test finale
per la selezione del modello.

Solo con workspace, autorizzazioni, quota e budget approvati, esegui il training e
registra il modello selezionato. Registra gli hash della suddivisione dei dati di origine,/la versione dei dati, gli ID dei job padre
e figlio, la versione dell'ambiente risolta, la metrica e la versione del modello.
La distribuzione HTTPS gestita, facoltativa, richiede un'approvazione separata del budget, controlli validi di
richiesta/e risposta e prove di pulizia circoscritta. Spiega i limiti del modello;
non dichiarare che si tratta di un sistema di previsione clinica o che le etichette sono garantite.

Se non hai accesso, invia le prove locali e contrassegna ogni passaggio in tempo reale come **bloccato**.
Una consegna offline onesta può soddisfare i criteri di valutazione didattica; non equivale all'
accettazione sul cloud. Confronta il tuo lavoro con [la soluzione di riferimento](solution/notebook.ipynb).

## Rubrica

| Criterio | Eccellente | Adeguato | Da migliorare |
| --- | --- | --- | --- |
| Dati/progettazione della valutazione | Indica la licenza e la somma di controllo; motiva le caratteristiche, il momento di previsione, la suddivisione, la metrica e la baseline. | Definisce la variabile obiettivo e la suddivisione, indicando alcuni limiti. | Presenta fughe della variabile obiettivo,/informazioni future o non documenta la provenienza. |
| SDK/riproducibilità | Usa SDK v2, versioni esplicite e controlli offline dello schema e dell'/API superati; registra la derivazione del modello in esecuzione o indica chiaramente i passaggi bloccati. | Crea un job valido e registra la maggior parte degli input. | Usa API obsolete o dichiara superati passaggi non eseguiti. |
| Interpretazione | Spiega l'incertezza, lo squilibrio tra classi e l'uso del set di controllo senza garantire risultati. | Riporta i risultati con una nota sui limiti. | Considera le metriche di ranking una prova di validità clinica o di causalità. |
| Costi/operazioni | Usa training a costo zero, ricerca con limiti, servizio facoltativo e ricevuta di pulizia circoscritta (oppure un piano esplicito di pulizia non eseguito). | Descrive il calcolo e la pulizia, ma non considera i costi residui. | Non tiene conto delle risorse a pagamento lasciate attive o propone una cancellazione indiscriminata. |

## Approfondimenti facoltativi

Il corso di Microsoft [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
propone un percorso separato per la creazione di applicazioni. Come esercizio di lettura non valutato,
confronta le domande di valutazione del corso con le metriche di questo compito di classificazione e con il
set di test tenuto da parte. Non sostituire il flusso di lavoro Azure ML SDK v2 né distribuire
risorse aggiuntive per questo confronto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->