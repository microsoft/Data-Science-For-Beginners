# Visualizzare le quantità

|![Sketchnote che riassume i modi per visualizzare le quantità](../../../../../translated_images/it/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualizzare le quantità - _Sketchnote di [@nitya](https://twitter.com/nitya)_ |

In questa lezione userai R per confrontare misurazioni e conteggiare categorie in un dataset di specie di uccelli del Minnesota. Ognuna delle 443 righe descrive una specie, non un singolo uccello né un censimento della popolazione. Inoltre, esaminerai le misurazioni sospette, invece di dare per scontato che un dataset preparato sia privo di errori.

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Osservare l'apertura alare con ggplot2

Un'ottima libreria per creare grafici semplici e sofisticati di vari tipi è [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). In generale, il processo di rappresentazione grafica dei dati con queste librerie consiste nell'individuare le parti del dataframe da analizzare, applicare le eventuali trasformazioni necessarie, assegnare i valori agli assi x e y, decidere quale tipo di grafico mostrare e infine visualizzarlo.

`ggplot2` segue la [Grammatica dei grafici](https://en.wikipedia.org/wiki/Ggplot2): un modo per descrivere un grafico come dati, mappature visive e livelli. Una **mappatura estetica** collega una colonna a una proprietà visiva, come la posizione orizzontale o il colore. Una **geometria** specifica i segni da disegnare, come punti, linee o barre.

> ✅ Grafico = dati + estetiche + geometria
>
> - I dati si riferiscono al dataset
> - Le estetiche indicano le variabili da analizzare (variabili x e y)
> - La geometria si riferisce al tipo di grafico (grafico a linee, grafico a barre ecc.)

Scegli la geometria migliore (tipo di grafico) in base ai tuoi dati e alla storia che vuoi raccontare con il grafico. 

> - Per analizzare le tendenze nel tempo: grafico a linee
> - Per confrontare i valori delle categorie: grafico a barre o a colonne
> - Per mostrare come le parti si rapportano al tutto: grafico a torta
> - Per mostrare la distribuzione di una variabile numerica: istogramma o box plot
> - Per mostrare le relazioni tra due misurazioni: diagramma di dispersione

✅ Puoi anche consultare questa [scheda di riferimento](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) descrittiva per ggplot2.

## Creare un grafico a linee dei valori dell'apertura alare degli uccelli

Apri la console di R con la cartella di questa lezione impostata come directory di lavoro e importa il dataset. Prima di iniziare, prepara R con `ggplot2` e `dplyr` usando la fonte di pacchetti approvata dal tuo istituto. Nessun esempio installa pacchetti; consulta le [istruzioni per la convalida di R](../README.md).
> Nota: il dataset è archiviato nella directory principale di questo repository, nella `/data` cartella.

Importiamo il dataset e diamo un'occhiata alle prime righe. La funzione `head()` di R mostra sei righe per impostazione predefinita; la tabella qui sotto è un estratto di cinque righe.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Le prime righe dei dati contengono sia testo sia numeri:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Anatra fischiatrice ventre nero | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Anatra fischiatrice fulva       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Oca delle nevi                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Oca di Ross                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Oca zamperosee  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Rappresentiamo graficamente i valori massimi dell'apertura alare. Le lunghezze e le aperture alari sono espresse in centimetri (cm), mentre la massa corporea è espressa in grammi (g), e i valori sospetti verranno esaminati più avanti.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Qui carichi il pacchetto `ggplot2` già installato con `library("ggplot2")`. `ggplot()` specifica il dataset e le variabili degli assi; `geom_line()` aggiunge una linea. I nomi degli uccelli non costituiscono una serie temporale, quindi questa prima linea serve a esplorare i valori, non è una prova di una tendenza.

![Grafico a linee dell'apertura alare massima](../../../../../translated_images/it/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Che cosa noti subito? Sembra esserci almeno un valore anomalo: che apertura alare notevole! Un'apertura alare superiore a 2000 centimetri equivale a più di 20 metri: svolazzano pterodattili per il Minnesota? Approfondiamo.

Potresti ordinare le misurazioni in Excel per individuare questi valori insoliti. Qui, continua a esaminarli direttamente nel grafico; non correggerli senza aver controllato la fonte e le unità di misura.

Aggiungi etichette all'asse x per mostrare di quali uccelli si tratta:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Specifichiamo l'angolo in `theme` e specifichiamo le etichette degli assi x e y in `xlab()` e `ylab()` rispettivamente. La funzione `ggtitle()` assegna un nome al grafico/grafico.

![Grafico a linee dell'apertura alare massima migliorato](../../../../../translated_images/it/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Anche ruotando le etichette di 45 gradi, ce ne sono troppe per riuscire a leggerle. Proviamo un'altra strategia: etichettiamo solo i valori anomali e inseriamo le etichette all'interno del grafico. Puoi usare un diagramma di dispersione per fare più spazio alle etichette:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Che cosa sta succedendo qui? Hai usato la funzione `geom_point()` per rappresentare i punti del diagramma di dispersione. In questo modo, hai aggiunto etichette per gli uccelli che avevano `MaxWingspan > 500` e hai anche nascosto le etichette sull'asse x per rendere il grafico meno affollato. 

Che cosa scopri?

![Diagramma di dispersione dell'apertura alare massima](../../../../../translated_images/it/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filtra i dati

L'aquila calva e il falco della prateria hanno aperture alari registrate insolitamente grandi. Un **valore anomalo** è un valore molto distante dalla maggior parte degli altri; potrebbe indicare un'incongruenza nelle unità di misura, un errore di registrazione o un'osservazione autentica. Il grafico, da solo, non ci permette di stabilire quale sia il caso. Crea un dataframe separato con aperture alari inferiori a 500 cm per confrontare i valori rimanenti:

```r
birds_filtered <- subset(birds, MaxWingspan < 500)

ggplot(data=birds_filtered, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  ylab("Wingspan (CM)") +
  xlab("Birds") +
  ggtitle("Max Wingspan in Centimeters") + 
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) +
  theme(axis.text.x=element_blank(), axis.ticks.x=element_blank())
```

Abbiamo creato un dataframe separato `birds_filtered` per questa illustrazione dell'apertura alare. Conserva i dati `birds` originali per i conteggi e le altre misurazioni: un'apertura alare sospetta non invalida la categoria o la massa di un uccello. Prima di correggere o rimuovere un'osservazione, verifica le unità di misura consultando la fonte.

![Diagramma di dispersione dell'apertura alare massima migliorato](../../../../../translated_images/it/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Ora che è più facile confrontare le aperture alari rimanenti, torna al dataset completo per esaminare altri aspetti.

Sebbene i grafici a linee e i diagrammi di dispersione possano mostrare informazioni sui valori dei dati e sulle loro distribuzioni, vogliamo riflettere sui valori intrinseci di questo dataset. Potresti creare visualizzazioni per rispondere alle seguenti domande quantitative:

> - Quante specie elencate appartengono a ciascuna categoria di uccelli?
> - Quante specie elencate hanno ciascuno stato di conservazione registrato?
> - Quante specie elencate appartengono a ciascun genere o ordine (gruppi di classificazione biologica)?

## Esplorare i grafici a barre

I grafici a barre sono pratici quando occorre mostrare raggruppamenti di dati. Esploriamo le categorie di uccelli presenti in questo dataset per scoprire quale sia la più comune in termini di numero.
Contiamo le specie nel dataset originale. Non sommare lunghezze, masse e aperture alari: non è significativo sommare valori espressi in unità di misura diverse.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

La funzione [dplyr `count()` restituisce](https://dplyr.tidyverse.org/reference/count.html) una riga per categoria. `geom_col()` usa questi conteggi come altezze delle barre. La loro somma corrisponde a tutte le 443 specie.

I nomi delle categorie affollano l'asse orizzontale. Possiamo renderli più leggibili senza modificare i conteggi.

Dato che le categorie sono numerose, disponi le relative etichette sull'asse verticale e usa barre orizzontali:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` conta le righe per ciascuna categoria e `sort = TRUE` ordina i conteggi dal più grande al più piccolo. Impostare i livelli del fattore mantiene questo ordine delle categorie nel grafico. `coord_flip()` scambia gli assi per ottenere barre orizzontali.

![Lunghezze per categoria](../../../../../translated_images/it/category-length.7e34c296690e85d6.webp)

La categoria Ducks,/Geese,/Waterfowl comprende il maggior numero di specie elencate: 45. Questo non significa che in Minnesota contenga il maggior numero di singoli uccelli; il dataset non misura l'abbondanza. Includi `birds_count` anche una tabella accanto al grafico, così i lettori possono recuperare i valori esatti senza doverli stimare dall'immagine.

✅ Prova a eseguire altri conteggi su questo dataset. C'è qualcosa che ti sorprende?

## Confrontare i dati

Puoi provare diversi confronti tra gruppi di dati creando nuovi assi. Prova a confrontare MaxLength di un uccello in base alla sua categoria:

```r
birds_grouped <- birds %>%
  group_by(Category) %>%
  summarise(
  MaxLength = max(MaxLength, na.rm = T),
  MinLength = min(MinLength, na.rm = TRUE),
  .groups = "drop"
           ) %>%
  arrange(Category)
  
ggplot(birds_grouped,aes(Category,MaxLength))+geom_bar(stat="identity")+coord_flip()
```

Riepiloghiamo i dati `birds` originali raggruppandoli `Category`: la lunghezza massima più grande e la lunghezza minima più piccola in ciascuna categoria, in centimetri. Questi due estremi possono appartenere a specie diverse: non rappresentano l'intervallo di lunghezza di un singolo uccello.

![Confronto dei dati](../../../../../translated_images/it/comparingdata.f486a450d61c7ca5.webp)

Confronta i valori con ciò che ti aspetti da questi uccelli, ma controlla la tabella prima di accettare il risultato. Un grafico plausibile non dimostra che le misurazioni sottostanti siano corrette.

Puoi creare visualizzazioni a barre più interessanti sovrapponendo i dati. Sovrapponiamo la lunghezza minima e quella massima per una determinata categoria di uccelli:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![Valori sovrapposti](../../../../../translated_images/it/superimposed-values.5363f0705a1da416.webp)

La barra blu mostra la lunghezza massima registrata più grande della categoria; quella arancione mostra la lunghezza minima registrata più piccola. Sono sovrapposte, non sommate. Riporta questi valori in una tabella e spiega i colori, così i lettori non dovranno indovinare il significato delle due barre.

## 🚀 Sfida

Questo dataset sugli uccelli offre una grande quantità di informazioni sulle diverse tipologie di uccelli presenti in un determinato ecosistema. Cerca in rete altri dataset dedicati agli uccelli. Esercitati a creare grafici e diagrammi su questi uccelli per scoprire fatti che non conoscevi.

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Ripasso e studio autonomo

Hai usato `ggplot2` per visualizzare le quantità. Per esercitarti facoltativamente, esplora un'altra libreria di visualizzazione, come [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) o [Plotly](https://github.com/plotly/plotly.R#readme), e confronta come rappresenta gli stessi dati.

## Compito

[Linee, diagrammi di dispersione e barre](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->