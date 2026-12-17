# Pianificare e valutare un esperimento di classificazione low-code

## Istruzioni

Usa il dataset della lezione o proponi un dataset tabellare con licenza e non privato.
Descrivi il target, il momento della previsione e la fonte,/la licenza, i tipi di colonne e i rischi di
leakage. Prepara dati separati per l'addestramento e il test finale e giustifica una
metrica di valutazione e una baseline semplice.

Configura (oppure, se non hai accesso, documenta) un job AutoML limitato in Azure ML Studio:
dati con versione, minimo di zero/e massimo di un nodo di addestramento, una prova simultanea e
limiti di tempo e/di prove espliciti. L'esecuzione effettiva richiede workspace, ruoli, quota e budget approvati. Registra gli ID effettivi dei
dati, del/modello, dell'/ambiente e del/job e le metriche solo
se hai eseguito il job; altrimenti contrassegna questi passaggi come **bloccati**.

La distribuzione gestita tramite HTTPS è facoltativa e ha un budget separato. Se la esegui,
controlla la forma della risposta a una richiesta autenticata/e la gestione degli input malformati, valuta
il holdout finale senza ripetere l'ottimizzazione e verifica che la pulizia sia limitata all'ambito previsto. Spiega perché il
modello non è uno strumento clinico. Non affermare che un particolare algoritmo o una determinata etichetta siano
garantiti.

## Rubrica

| Criterio | Eccellente | Adeguato | Da migliorare |
| --- | --- | --- | --- |
| Contratto dei dati | Cita la licenza,/la fonte, verifica lo schema e le versioni, spiega il momento della previsione e le fughe di dati escluse. | Definisce il target e verifica la maggior parte delle colonne. | Non documenta la provenienza o include una fuga di dati dal/target futuro. |
| Esperimento | Impostazioni riproducibili e limitate, validazione giustificata,/holdout e baseline; documenta le evidenze dell'esecuzione o gli impedimenti espliciti. | Descrive le impostazioni principali, ma non considera alcuni limiti o evidenze. | Usa impostazioni predefinite non controllate o inventa un'esecuzione riuscita. |
| Interpretazione | Spiega la metrica, lo squilibrio, l'incertezza e le spiegazioni non causali. | Riporta i risultati con una limitazione. | Considera la vittoria in una classifica come prova della sicurezza nel mondo reale. |
| Operazioni | La distribuzione facoltativa è autorizzata; la pulizia limitata all'ambito previsto e i costi residui sono documentati, oppure pianificati onestamente ma non eseguiti. | Include la pulizia, ma trascura alcune risorse. | Lascia risorse in esecuzione senza rendicontarle o propone una cancellazione generalizzata. |

## Approfondimenti facoltativi

Leggi il corso di Microsoft [IA generativa per principianti](https://github.com/microsoft/generative-ai-for-beginners)
per confrontare la generazione di contenuti con la previsione di un target di classificazione tabellare.
Questo argomento separato non viene valutato qui e non richiede ulteriori distribuzioni;
concentra questo compito su Azure ML Studio classico.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->