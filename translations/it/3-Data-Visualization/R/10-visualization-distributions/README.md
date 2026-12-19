# Visualizzare le distribuzioni

|![Sketchnote che riassume le distribuzioni e gli istogrammi](../../../../../translated_images/it/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualizzare le distribuzioni - _Sketchnote di [@nitya](https://twitter.com/nitya)_ |

Nella lezione precedente hai esaminato i valori sospetti dell’apertura alare e confrontato le categorie di uccelli in base alla lunghezza. Qui esplorerai la distribuzione delle misurazioni tra le specie elencate. Un valore sospetto merita di essere esaminato; un valore anomalo non è automaticamente un errore.

## [Quiz prima della lezione](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Esplora il dataset degli uccelli

Un altro modo per approfondire i dati consiste nell’osservarne la distribuzione, ovvero il modo in cui i dati sono organizzati lungo un asse. Per esempio, potresti voler conoscere la distribuzione generale, in questo dataset, dell’apertura alare massima o della massa corporea massima degli uccelli del Minnesota. 

Avvia R nella directory di questa lezione con `ggplot2` già installato (consulta la [guida alla configurazione e alla convalida di R](../README.md)). Per gli istogrammi della massa corporea, mantieni tutti gli uccelli: il filtro della lezione 09, che include solo i dati sull’apertura alare, non si applica alla massa.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Nome                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Anatra fischiatrice ventre nero | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Anatra fischiatrice fulva       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Oca delle nevi                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Oca di Ross                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Oca zamperosee maggiore  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

In generale, puoi osservare rapidamente la distribuzione dei dati usando un grafico a dispersione, come abbiamo fatto nella lezione precedente:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![lunghezza massima per ordine](../../../../../translated_images/it/max-length-per-order.e5b283d952c78c12.webp)

Ogni punto rappresenta la lunghezza massima di una specie, espressa in centimetri e raggruppata per ordine biologico. Per vedere quante specie rientrano in ciascun intervallo di una misurazione, usa un istogramma.

## Lavorare con gli istogrammi

Un **istogramma** suddivide i valori numerici in intervalli chiamati **classi**, e poi conta le osservazioni in ciascun intervallo. A differenza di un grafico a barre con categorie denominate, il suo asse orizzontale segue una scala numerica. In ggplot2, `geom_histogram()` disegna queste barre. Qui, ogni riga conta una specie, non un singolo uccello.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribuzione sull’intero dataset](../../../../../translated_images/it/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

La maggior parte delle specie elencate ha una massa corporea massima inferiore a 2.000 g. Prova a usare 30 classi invece di 10 per vedere più dettagli. La scelta delle classi modifica la visualizzazione, non le osservazioni sottostanti:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribuzione con 30 classi](../../../../../translated_images/it/distribution-30bins.6a3921ea7a421bf7.webp)

La distribuzione completa è **asimmetrica a destra**: la maggior parte delle osservazioni si trova nella parte bassa, con una lunga coda verso le masse maggiori. Per studiare le specie più piccole, seleziona un sottoinsieme, ma descrivi chiaramente il filtro: il nuovo grafico non rappresenterà più tutte le specie.

Filtra i dati per includere solo gli uccelli la cui massa corporea massima è maggiore di 1 e minore di 60 grammi, e mostra 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![istogramma filtrato](../../../../../translated_images/it/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Per tornare a tutte le 443 specie, usa `data=birds` anziché `data=birds_filtered_1`. Mantieni `aes(x=MaxBodyMass)` per selezionare la stessa misurazione.

Puoi anche provare alcuni miglioramenti per i colori e le etichette dell’istogramma:

Un **istogramma 2D** suddivide due assi numerici in classi rettangolari. Il colore di ciascun rettangolo indica quante osservazioni rientrano in quella coppia di intervalli. Confronta la massa corporea massima in grammi con la lunghezza massima in centimetri:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

La scala cromatica indica il numero di specie, non l’intensità di una correlazione. Esamina dove si concentrano le osservazioni, poi verifica se la relazione apparente persiste con diverse scelte delle classi.

![grafico 2D](../../../../../translated_images/it/2d-plot.c504786f439bd7eb.webp)

Di norma, gli istogrammi funzionano bene con i dati numerici. E se volessi visualizzare le distribuzioni in base a dati testuali? 

## Esplora le distribuzioni dei dati testuali nel dataset 

Questo dataset contiene anche informazioni utili sulla categoria degli uccelli, sul genere, sulla specie e sulla famiglia, oltre che sul loro stato di conservazione. Approfondiamo queste informazioni. Qual è la distribuzione degli uccelli in base al loro stato di conservazione?

> ✅ Nel dataset vengono usati diversi acronimi per descrivere lo stato di conservazione. Questi acronimi provengono dalle [categorie della Lista Rossa IUCN](https://www.iucnredlist.org/), un’organizzazione che cataloga lo stato delle specie.
> 
> - CR: in pericolo critico
> - EN: in pericolo
> - EX: estinto
> - LC: a rischio minimo
> - NT: prossimo alla minaccia
> - VU: vulnerabile

Raggruppa le aperture alari minime per stato di conservazione, usando gli stessi limiti per le classi. Un istogramma impilato somma i conteggi in verticale; uno sovrapposto disegna barre trasparenti una sopra l’altra senza sommarne le altezze. Mantieni i codici di stato originali e associa le etichette in base al nome, non all’ordine casuale.

```r
status_labels <- c(EX="Extinct", CR="Critically Endangered", EN="Endangered",
                   NT="Near Threatened", VU="Vulnerable", LC="Least Concern")
status_colors <- c(EX="red", CR="orange", EN="gold", NT="green", VU="blue", LC="grey")
bin_edges <- seq(min(birds_filtered_1$MinWingspan), max(birds_filtered_1$MinWingspan), length.out=21)
ggplot(data=birds_filtered_1, aes(x = MinWingspan, fill = ConservationStatus)) +
  geom_histogram(position="stack", breaks=bin_edges) +
  scale_fill_manual(name="Conservation status", values=status_colors, labels=status_labels) +
  labs(x="Minimum wingspan (cm)", y="Number of species")
```

![apertura alare e riepilogo dello stato di conservazione](../../../../../translated_images/it/wingspan-conservation-collation.4024e9aa6910866a.webp)

Il sottoinsieme di 193 specie contiene LC=179, NT=10, VU=3 ed EN=1. I conteggi grezzi riflettono soprattutto il gruppo LC; non dimostrano che l’apertura alare predica lo stato di conservazione. Le immagini storiche mostrano versioni precedenti; usa le etichette e i totali delle classi comuni del codice attuale.

## Grafici di densità

Una **stima della densità kernel (KDE)** traccia una stima smussata di una distribuzione numerica. L’asse verticale rappresenta la densità di probabilità, non un conteggio: l’area sotto una curva normalizzata è pari a 1. Questo concetto non ha a che fare con la densità della popolazione di uccelli, che richiederebbe il conteggio dei singoli uccelli per unità di area.

Usa `geom_density()` per stimare la distribuzione dell’apertura alare minima:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![grafico di densità](../../../../../translated_images/it/density-plot.675ccf865b76c690.webp)

La curva riassume le stesse osservazioni dell’apertura alare minima dell’istogramma, ma la sua altezza non è direttamente confrontabile con il conteggio di una barra. Lo smussamento può nascondere strutture o estendersi oltre i limiti validi della misurazione. Ora stima la distribuzione della massa corporea massima a partire dalle relative osservazioni:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![densità della massa corporea](../../../../../translated_images/it/bodymass-smooth.d31ce526d82b0a1f.webp)

La **larghezza di banda** controlla lo smussamento. Un valore più piccolo `adjust` mostra più variazioni locali; un valore più grande smussa maggiormente. Nessuna delle due impostazioni è automaticamente più accurata:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![massa corporea meno smussata](../../../../../translated_images/it/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Leggi i parametri disponibili per questo tipo di grafico e fai qualche prova!

Confronta le distribuzioni della massa corporea per ordine biologico. La curva di ciascun gruppo ha area 1, quindi confronti le forme anziché le dimensioni dei gruppi. Affianca al grafico una tabella dei conteggi per mostrare quanti dati supportano ciascuna curva:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Le curve di densità vengono tracciate solo per i gruppi con almeno cinque osservazioni variabili. Questa precauzione didattica evita di adattare una curva smussata a una singola osservazione; non costituisce una garanzia statistica. Esamina i gruppi piccoli con i punti.
![massa corporea per ordine](../../../../../translated_images/it/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Sfida

Cerca esempi di istogrammi usati in un altro campo. Quale misurazione viene rappresentata, che cosa conta ogni classe e in che modo la larghezza delle classi influenza l’interpretazione? Un grafico più complesso non è automaticamente più utile.

## [Quiz dopo la lezione](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Ripasso e studio individuale

Hai usato `ggplot2` per confrontare distribuzioni numeriche. Per esercitarti ancora, esplora `geom_density_2d()`, che traccia curve di livello della densità stimata per due variabili numeriche. Leggi [la documentazione](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) e confronta le curve con un grafico a dispersione delle stesse osservazioni.

## Compito

[Metti in pratica le tue competenze](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->