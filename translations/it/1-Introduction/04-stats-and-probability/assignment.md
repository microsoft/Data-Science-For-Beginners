# Piccolo studio sul diabete

In questo compito lavoreremo con un piccolo set di dati di pazienti diabetici tratto da [qui](https://www4.stat.ncsu.edu/~boos/var.select/diabetes.html).

|   | AGE | SEX | BMI | BP | S1 | S2 | S3 | S4 | S5 | S6 | Y  |
|---|-----|-----|-----|----|----|----|----|----|----|----|----|
| 0 | 59 | 2 | 32.1 | 101. | 157 | 93.2 | 38.0 | 4. | 4.8598 | 87 | 151 |
| 1 | 48 | 1 | 21.6 | 87.0 | 183 | 103.2 | 70. | 3. | 3.8918 | 69 | 75 |
| 2 | 72 | 2 | 30.5 | 93.0 | 156 | 93.6 | 41.0 | 4.0 | 4. | 85 | 141 |
| ... | ... | ... | ... | ...| ...| ...| ...| ...| ...| ...| ... |

## Istruzioni

* Apri il [notebook del compito](assignment.ipynb) in un ambiente Jupyter Notebook
* Completa tutte le attività elencate nel notebook, ovvero:
   * [ ] Calcola la media e la varianza di tutti i valori
   * [ ] Crea boxplot di BMI, BP e Y in base alla categoria SEX registrata; non dedurre l’identità di genere da questo codice
   * [ ] Qual è la distribuzione delle variabili Age, Sex, BMI e Y?
   * [ ] Verifica la correlazione tra le diverse variabili e la progressione della malattia (Y)
   * [ ] Usa un test di Welch a due code per confrontare la media di Y tra le due categorie SEX registrate; riporta la statistica, il valore p e i limiti dell’analisi

Esegui dalla directory di questa lezione usando l’ambiente Python principale. Il set di dati incluso contiene **442 righe e 11 colonne**. Y è una misura quantitativa della progressione della malattia dopo un anno. SEX è una variabile categoriale, nonostante sia codificata numericamente, quindi la sua media aritmetica non rappresenta una quantità fisica significativa. S5 è il logaritmo dei trigliceridi sierici e S6 è la glicemia.

## Risultato di riferimento

Il [notebook della soluzione](solution/assignment.ipynb) viene eseguito dalla sua `solution` BMI e S5 presentano le correlazioni positive più forti con Y tra le caratteristiche. Il test di Welch restituisce un valore approssimativo di `p = 0.3674`: alla soglia prestabilita di 0,05, questo non costituisce una prova sufficiente di una differenza tra le medie di Y, ma non dimostra che le medie siano uguali né fornisce prove di causalità. I soli istogrammi non dimostrano l’appartenenza a una famiglia di distribuzioni. Questo esercizio osservazionale storico non costituisce un consiglio medico.
   
## Criteri di valutazione

Eccellente | Adeguato | Da migliorare
--- | --- | -- |
Tutte le attività richieste sono completate, illustrate graficamente e spiegate | La maggior parte delle attività è completata; mancano le spiegazioni o le conclusioni tratte dai grafici e/mancano i valori ottenuti | Sono completate solo attività di base, come il calcolo della media/della varianza e la creazione di grafici di base; non si traggono conclusioni dai dati

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->