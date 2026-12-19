# Profitti di Soda

## Istruzioni

Il [foglio di calcolo di Coca Cola Co](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) non contiene alcuni calcoli. Per prima cosa, apri una copia separata in Excel o LibreOffice Calc. In entrambi sono supportate le sottrazioni di base e le `AVERAGE` anche se la formattazione può variare. Lascia disattivate le macro: questo esercizio non ne richiede.

Il tuo compito è:

1. Calcolare i profitti lordi degli anni fiscali '15, '16, '17 e '18
    - Profitto lordo = Ricavi operativi netti - Costo del venduto
1. Calcolare la media di tutti i profitti lordi. Prova a farlo con una funzione.
    - Media = Somma dei profitti lordi divisa per il numero di anni fiscali (10)
    - Documentazione sulla funzione [AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Fonte dei dati: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Criteri di valutazione

Eccellente | Adeguato | Da migliorare
--- | --- | -- |
Tutti e quattro i profitti mancanti sono calcolati con formule, la media decennale fa riferimento a dieci profitti numerici e un risultato è verificato in modo indipendente | Profitti e media corretti, ma mancano le formule o una verifica indipendente | Anni mancanti, sottrazione errata o media calcolata sull'intervallo sbagliato |

## Metodo di riferimento

Per ogni colonna dell'anno fiscale, inserisci `=<revenue cell>-<cost cell>` nella riga Profitto lordo, quindi trascina la formula nelle quattro annualità mancanti. Usa `=AVERAGE(<ten gross-profit cells>)` per il riepilogo, verificando che l'intervallo contenga dieci numeri e non etichette o celle vuote. Seleziona una cella compilata per verificare che i riferimenti puntino a **lo stesso anno**. `SUM` di questi dieci profitti, divisi per 10, dovrebbe corrispondere a `AVERAGE`.

Nella cartella di lavoro inclusa, inserisci `=I4-I5` in `I6` e trascina la formula fino a `L6`. I profitti attesi (milioni di USD) sono **26,812**, **25,398**, **22,155**, e **20,086**. In `C8`, `=AVERAGE(C6:L6)` risulta **25,061.2 milioni di USD**. Verifica `=SUM(C6:L6)/10` in modo indipendente. Questi valori si riferiscono agli anni fiscali 2009–2018, non alle finanze attuali dell'azienda.

Salva una copia separata della cartella di lavoro completata e invia i quattro profitti, la media decennale, i riferimenti delle formule e uno screenshot o un'esportazione testuale accessibile. L'apertura corretta del contenitore ZIP non verifica che le formule siano state ricalcolate.

Per verifiche ripetibili da parte dei manutentori, esegui `python 2-Working-With-Data/tests/validate_spreadsheets.py` dalla directory principale del repository con LibreOffice Calc e Poppler (`pdftotext` e `pdftoppm`) installati. Il comando completa e ricalcola copie temporanee, modifica un valore dei ricavi per verificare che i risultati dipendenti si aggiornino e controlla separatamente l'esempio del grafico della lezione 16. I rapporti e gli artefatti renderizzati vengono salvati in `2-Working-With-Data/tests/artifacts/spreadsheets-*`. Questa verifica di Calc senza interfaccia grafica non garantisce la compatibilità con l'interfaccia di Excel né compila la cartella di lavoro originale dell'utente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->