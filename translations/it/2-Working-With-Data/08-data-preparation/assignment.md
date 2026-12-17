# Valutazione dei dati di un modulo

Un cliente ha testato un [piccolo modulo](../../../../2-Working-With-Data/08-data-preparation/index.html) per raccogliere alcuni dati di base sulla propria clientela. Ti ha sottoposto i risultati per convalidare i dati raccolti. Puoi aprire la `index.html` pagina nel browser per dare un’occhiata al modulo.

Ti è stato fornito un [insieme di dati di record CSV](../../../../data/form.csv) che contiene le voci inviate tramite il modulo e alcune visualizzazioni di base. Il cliente ha segnalato che alcune visualizzazioni sembrano errate, ma non sa bene come correggerle. Puoi esaminarlo nel [notebook dell’esercitazione](assignment.ipynb).

## Istruzioni

Usa le tecniche di questa lezione per formulare raccomandazioni sul modulo, in modo che raccolga informazioni accurate e coerenti. 

## Criteri di valutazione

Eccellente | Adeguato | Da migliorare
--- | --- | -- |
Individua gli stati incoerenti/i mesi e i problemi di convalida del modulo, propone correzioni accessibili, conserva i valori originali e spiega le voci mancanti/e ambigue | Individua almeno due problemi e suggerisce correzioni plausibili, ma senza prove o senza gestire le ambiguità | Considera ogni grafia distinta come una nuova categoria oppure elimina senza avvisare/i valori ipotizzati |

## Approccio di riferimento

L’HTML è un **esempio volutamente imperfetto**, non un modulo da usare in produzione. Esegui il notebook dell’esercitazione da questa directory usando l’ambiente Python principale; carica 10 righe e 3 colonne da `data/form.csv`.

Esamina i valori univoci di `state` e `birth_month` prima di procedere alla pulizia. Associa le abbreviazioni verificate e i nomi completi degli stati a un unico valore canonico, normalizza gli spazi/e le maiuscole/minuscole e convalida i mesi confrontandoli con un elenco noto. Conserva le colonne originali, segnala i valori non risolti e confronta i conteggi prima e/dopo le modifiche; il totale delle categorie, insieme alle voci mancanti, deve continuare a corrispondere a tutte e dieci le righe. Non inventare lo stato o il mese di nascita di una persona.

Consiglia etichette esplicite per i campi, formati chiari, controlli di selezione adeguati, accesso da tastiera e messaggi di errore utili. La convalida nel browser migliora il feedback, ma in un’applicazione reale deve essere ripetuta sul server. Raccogli solo le informazioni necessarie per uno scopo dichiarato. Consegna la mappatura, i grafici rivisti e tre raccomandazioni motivate sul modulo; non includere dati reali dei clienti.

## Riferimento per l’esercizio del notebook principale

Per il TODO finale separato in `notebook.ipynb`, la riga 13 deve conservare `customer_id=13` e `purchase_amount=150.00`, normalizzare il nome in `Diana Prince`, mappare `U.S.A.` a `USA`e contrassegnare l’età 250 come mancante in attesa di chiarimenti. Aggiungila con `pd.concat` e segnala per la revisione entrambe le corrispondenze del nome normalizzato; non scartare il nuovo acquisto e non presumere che i due record si riferiscano alla stessa persona. Una risposta completa spiega ogni trasformazione e conserva tutti e 13 gli ID.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->