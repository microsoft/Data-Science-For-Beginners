# Visualizzazioni con R

Le alternative in R in inglese coprono le lezioni 09–12 con gli stessi dataset inclusi nel percorso Python. La lezione 13 usa il [progetto di rete JavaScript condiviso](../13-meaningful-visualizations/README.md), non un'applicazione R separata.

Prepara un'installazione di R attualmente supportata con **ggplot2 4.0 o versioni successive** e **dplyr 1.1 o versioni successive** prima di iniziare. Usa la procedura per i pacchetti del mirror CRAN approvato dalla tua organizzazione/; gli esempi di analisi non installano mai pacchetti né scaricano dati. Per questi esempi non servono tidyverse, lubridate, colorspace, webr o waffle.

## Eseguire una lezione

Imposta la directory di lavoro di R sulla directory che contiene il README di quella lezione (per esempio `3-Data-Visualization/R/09-visualization-quantities`). Esegui i relativi `r` blocchi di codice in ordine in una nuova sessione R. I percorsi dei dati, come `../../../data/birds.csv` sono relativi a quella directory. Le immagini illustrative esistenti sono storiche; il codice definisce le etichette, l'aggregazione e la semantica dei grafici attuali.

I pacchetti richiesti possono essere verificati senza installare nulla:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Convalidare gli esempi in inglese

Dalla radice del repository, con Python e `Rscript` nel PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Il runner estrae solo i blocchi R delimitati da fence nei README delle quattro lezioni in inglese ed esegue ogni sequenza in un **nuovo** `Rscript --vanilla` processo, stampa gli oggetti ggplot in un PDF e controlla i totali dei dataset e l'aggregazione. Non esegue mai fence di shell/installazione né contenuti localizzati. Gli script, i PDF e i log vengono scritti nella directory ignorata `3-Data-Visualization/artifacts/r`; nessun notebook sorgente o immagine illustrativa viene sovrascritto.

Un runtime R mancante o un pacchetto mancante costituisce una **condizione di convalida non superata**, e non un esito positivo. Esegui questo comando su una macchina con R per verificare le modifiche; i test dei notebook Python o di JavaScript non convalidano R. Consulta il [record di convalida](../../VALIDATION.md) per distinguere tra disponibilità locale del runtime e completamento delle esecuzioni CI per R.

## Esercitazioni e risultati attesi

- [09: Quantità](09-visualization-quantities/README.md): 443 record di specie di uccelli; i conteggi per categoria totalizzano 443. Mantieni nel sorgente le osservazioni sospette relative all'apertura alare.
- [10: Distribuzioni](10-visualization-distributions/README.md): 193 record di specie nel sottoinsieme da 1–60 g; intervalli comuni ed etichette accurate dei conteggi.
- [11: Proporzioni](11-visualization-proportions/README.md): 8.124 osservazioni di funghi; 4.208 commestibili e 3.916 velenosi. Un grafico waffle da 1.000 tessere usa arrotondamenti espliciti.
- [12: Relazioni](12-visualization-relationships/README.md): 626 osservazioni di miele per stato-/anno; i totali e la resa ponderata per colonia sono distinti dalla media non ponderata dei prezzi statali.
- [13: Visualizzazioni significative](13-meaningful-vizualizations/README.md): esercizio e compito sul grafo condiviso.

I compiti restano a carico degli studenti. L'attività Excel è un esercizio manuale di revisione dei grafici; eseguire questi controlli non la completa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->