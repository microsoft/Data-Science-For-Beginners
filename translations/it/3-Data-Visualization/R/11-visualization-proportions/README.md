# Visualizzare le proporzioni

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/it/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualizzare le proporzioni - _Schizzo di [@nitya](https://twitter.com/nitya)_ |

In questa lezione visualizzerai **le proporzioni**: conteggi delle categorie divisi per il numero totale di osservazioni. Il dataset di funghi Agaricus/Lepiota contiene 8.124 campioni ipotetici con 23 colonne. Il numero di righe non corrisponde al conteggio di specie distinte né a una stima della loro abbondanza in natura.

Questi campioni servono per imparare ad analizzare i dati, non per decidere se un fungo vero sia sicuro da mangiare. Confronterai tre modi per rappresentare le parti di un insieme:

- Grafici a torta 🥧
- Grafici ad anello 🍩
- Grafici a waffle 🧇

> 💡 Usa gli esempi con ggplot2 di questa lezione per esplorare il dataset dei funghi. Il repository di Microsoft [Charticulator](https://github.com/microsoft/charticulator) è archiviato; i relativi tutorial storici non sono un percorso di apprendimento necessario né mantenuto.

## [Quiz prima della lezione](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Impara a conoscere i tuoi funghi 🍄

Avvia R nella directory di questa lezione con `ggplot2` e `dplyr` già installato; consulta la [guida alla configurazione e alla convalida di R](../README.md). Questi campioni ipotetici di funghi servono per imparare l'analisi, non a identificarli in sicurezza o a determinarne la commestibilità. Importiamoli:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Viene stampata una tabella con dati interessanti da analizzare:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Le colonne descrivono le categorie usando del testo. Per tracciare le proporzioni, conta le righe in ciascuna categoria; non occorre assegnare numeri arbitrari ai nomi delle categorie. `names()` elenca i nomi delle colonne, non i relativi tipi di dato. Per impostazione predefinita, `read.csv()` sostituisce i trattini nei nomi delle colonne con punti, perciò il codice usa `cap.color` anziché `cap-color`:

```r
names(mushrooms)
```

Il risultato è:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

Raggruppa le righe in base alla colonna `class` poi usa `n()` per contare i campioni in ciascun gruppo:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Stampa il nuovo riepilogo `grouped`; le righe originali in `mushrooms` restano disponibili:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Se segui l'ordine presentato in questa tabella per creare le etichette delle categorie, puoi realizzare un grafico a torta. 

## Torte!

Un **grafico a torta** divide un cerchio in spicchi proporzionali ai conteggi. Le due classi costituiscono l'intero insieme di 8.124 campioni: il 51,8% è commestibile e il 48,2% è velenoso. Tieni la tabella accanto al grafico, così i lettori non dovranno stimare i valori in base all'ampiezza degli spicchi.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Ecco un grafico a torta che mostra le proporzioni dei dati in base a queste due classi di funghi. È piuttosto importante che l'ordine delle etichette sia corretto, soprattutto in questo caso: assicurati quindi di verificare l'ordine con cui viene creata la matrice delle etichette!

![grafico a torta](../../../../../translated_images/it/pie1-wb.685df063673751f4.webp)

## Grafici ad anello!

Un grafico a torta un po' più interessante dal punto di vista visivo è il grafico ad anello, ovvero un grafico a torta con un foro al centro. Osserviamo i dati usando questo metodo.

Dai un'occhiata ai diversi habitat in cui crescono i funghi:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Il risultato è:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Qui raggruppi i dati in base all'habitat. Le categorie elencate sono 7, quindi usale come etichette per il grafico ad anello:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![grafico ad anello](../../../../../translated_images/it/donut-wb.34e6fb275da9d834.webp)

Questo codice usa solo ggplot2: una colonna impilata diventa un anello usando le coordinate polari. Le etichette provengono dalla stessa colonna habitat dei conteggi.

Con sette categorie, un grafico a barre orizzontali con etichette è spesso più facile da confrontare rispetto agli spicchi. Tieni la tabella dei conteggi per habitat accanto a uno dei due grafici, così i valori restano consultabili senza dover fare affidamento sui colori.

Ora che sai come raggruppare i dati e visualizzarli con un grafico a torta o ad anello, puoi esplorare altri tipi di grafici. Prova un grafico a waffle, un altro modo per esaminare le quantità.

## Grafici a waffle!

Un grafico a waffle rappresenta le proporzioni con una griglia di quadrati. Possiamo crearlo con ggplot2, già caricato, senza installare un altro pacchetto durante l'analisi.

Seleziona un segmento dei dati da raggruppare:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Crea un grafico a waffle generando le etichette e poi raggruppando i dati:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

Il metodo dei resti maggiori parte da un numero intero di riquadri, poi assegna quelli rimanenti alle frazioni più grandi. I 1.000 riquadri totalizzano il 100%; per ogni categoria la differenza rispetto alla sua quota esatta è inferiore a un riquadro. I nomi dei colori sono associati alle categorie, non a un ordine presunto.

![grafico a waffle](../../../../../translated_images/it/waffle.aaa75c5337735a6e.webp)

Hai sperimentato tre modi per rappresentare le parti di un insieme. Prima di sceglierne uno, verifica che le categorie non si sovrappongano e che i loro conteggi sommino al totale dichiarato. Mantieni disponibili i conteggi esatti e usa un grafico a barre quando i confronti precisi sono più importanti della rappresentazione delle parti rispetto al tutto.

## 🚀 Sfida

Usa ggplot2 per confrontare gli stessi conteggi delle categorie con un grafico a torta e un grafico a barre. Mantieni coerenti le etichette e i colori delle categorie, e spiega quale grafico rende più facile confrontare differenze ridotte.

## [Quiz dopo la lezione](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Ripasso e studio autonomo

A volte non è ovvio quando usare un grafico a torta, ad anello o a waffle. Ecco alcuni articoli da leggere sull'argomento:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Fai qualche ricerca per trovare altre informazioni su questa scelta non semplice.

## Compito

[Prova in Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->