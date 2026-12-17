# Visualizzare le relazioni: tutto About Honey 🍯

|![ Sketchnota di [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/it/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualizzare le relazioni - _Appunti illustrati di [@nitya](https://twitter.com/nitya)_ |

Continuando con gli esempi incentrati sulla natura, esplora le relazioni tra produzione di miele, numero di colonie, resa e prezzo usando un set di dati ricavato dal [Dipartimento dell’Agricoltura degli Stati Uniti](https://www.nass.usda.gov/About_NASS/index.php). Le righe descrivono stati e anni, non varietà di miele.

Il set di dati contiene 626 osservazioni per stato/e anno, dal 1998 al 2012. Le colonne riportano il numero di colonie, la resa per colonia, la produzione totale, le scorte, il prezzo per libbra e il valore della produzione. Non tutti gli stati sono presenti in ogni anno.

Puoi chiederti come variano produzione e prezzo all’interno di uno stato oppure confrontare la resa per colonia tra stati. Il periodo coincide con le segnalazioni della [sindrome dello spopolamento degli alveari](https://npic.orst.edu/envir/ccd.html), ma questo set di dati non contiene misure dirette di tale sindrome, delle malattie o della salute delle singole api.

## [Quiz prima della lezione](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Usa ggplot2 `geom_point()` e `geom_line()` per esplorare le [relazioni statistiche](https://ggplot2.tidyverse.org/). Inizia con le singole osservazioni, poi riepiloga esplicitamente i valori necessari per una linea annuale.

## Grafici a dispersione

Usa un grafico a dispersione per mostrare come è cambiato anno dopo anno il prezzo del miele per stato. ggplot2, usando `ggplot` e `geom_point`, raggruppa comodamente i dati per stato e visualizza i punti per dati sia categorici sia numerici. 

Iniziamo importando i dati:

Avvia R nella directory della lezione con `ggplot2` già installato; consulta la [guida alla configurazione e alla convalida di R](../README.md). Le 626 osservazioni riguardano 44 stati segnalanti nel periodo 1998–2012, con una copertura variabile di anno in anno. La produzione è misurata in libbre, la resa in libbre per colonia e i prezzi in USD nominali per libbra (non adeguati all’inflazione). Questo set di dati storico non consente di stabilire le cause dei cambiamenti nella salute delle api né di descrivere le condizioni attuali.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Noterai che i dati sul miele includono diverse colonne interessanti, tra cui anno e prezzo per libbra. Esploriamo questi dati raggruppandoli per stato degli Stati Uniti:

| stato | numero di colonie | resa per colonia | produzione totale | scorte   | prezzo per libbra | valore della produzione | anno |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Crea un semplice grafico a dispersione per mostrare la relazione tra il prezzo del miele per libbra e lo stato degli Stati Uniti da cui proviene. Rendi l’asse `y` abbastanza alto da mostrare tutti gli stati:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![grafico a dispersione 1](../../../../../translated_images/it/scatter1.86b8900674d88b26.webp)

Ora associa l’anno a una scala cromatica continua per indicare quando è stata registrata ciascuna osservazione:

> ✅ Scopri le scale [viridis](https://ggplot2.tidyverse.org/reference/scale_viridis.html), progettate per rimanere efficaci nelle forme più comuni di deficit della visione dei colori.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![grafico a dispersione 2](../../../../../translated_images/it/scatter2.4d1cbc693bad20e2.webp)

Controlla i valori effettivi di uno stato, invece di affidarti soltanto ai colori. In Arizona, il prezzo nominale è più alto alla fine del periodo che all’inizio, ma non aumenta ogni anno. Affianca il grafico alla tabella, che consente di consultare i valori esatti in modo accessibile:

| stato | numero di colonie | resa per colonia | produzione totale | scorte  | prezzo per libbra | valore della produzione | anno |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Un altro modo per codificare l’anno è usare la dimensione dei punti. I punti più grandi rappresentano gli anni più recenti, non prezzi più alti; la posizione orizzontale continua a indicare il prezzo. Mantieni la legenda delle dimensioni per distinguere queste codifiche.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Puoi vedere che i punti aumentano gradualmente di dimensione.

![grafico a dispersione 3](../../../../../translated_images/it/scatter3.722d21e6f20b3ea2.webp)

I cambiamenti nella produzione potrebbero contribuire a spiegare l’andamento dei prezzi? È una domanda da indagare, non una conclusione. Questi dati da soli non permettono di distinguere gli effetti di offerta, domanda, inflazione, cambiamenti nella raccolta dei dati o fattori ambientali. Inizia confrontando i riepiloghi annuali.

## Grafici a linee

Domanda: il prezzo del miele per libbra aumenta chiaramente di anno in anno? Il modo più semplice per scoprirlo è creare un unico grafico a linee:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` è la media non ponderata dei prezzi degli stati segnalanti, non un prezzo nazionale ponderato. `totalprod` e `numcol` sono i totali degli stati segnalanti; `yieldpercol` è la produzione totale divisa per il numero totale di colonie. `geom_line()` collega questi riepiloghi annuali espliciti senza applicare smoothing né una banda di confidenza. Un intervallo attorno alle medie degli stati non misurerebbe l’incertezza relativa a un totale nazionale.

Nel complesso, il prezzo medio degli stati aumenta nell’intero periodo, ma non ogni anno. Per esempio, passa da circa $1.37/per libbra nel 2002 a $1.49/per libbra nel 2003, per poi scendere a $1.28/per libbra nel 2004. Anche il numero di stati segnalanti passa da 44 a 41 nel 2004.

![grafico a linee 1](../../../../../translated_images/it/line1.299b576fbb2a59e6.webp)

La produzione di miele degli stati segnalanti è aumentata o diminuita dal 2002 al 2003? Confronta i totali annuali:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![grafico a linee 2](../../../../../translated_images/it/line2.3b18fcda7176ceba.webp)

La produzione aumenta da 171.265.000 lb nel 2002 a 181.372.000 lb nel 2003, con 44 stati segnalanti in entrambi gli anni. In quell’intervallo sono aumentate sia la produzione sia il prezzo medio degli stati; una semplice spiegazione del tipo «meno produzione significa prezzo più alto» non descrive questo confronto.

Questo confronto non identifica la causa della variazione del prezzo. Esamina ora le osservazioni a livello statale per vedere quali andamenti sono nascosti dai totali annuali.

## Griglie di facet

Una **griglia di facet** ripete lo stesso grafico in pannelli separati per gruppi di osservazioni (in questo caso, un anno per pannello). Usa le stesse variabili e scale sugli assi per facilitare i confronti. ggplot2 rappresenta ogni osservazione di stato/e anno come un punto; non unire stati diversi con una linea, perché non hanno un ordine naturale lungo questo asse.

Crea una griglia di facet usando `facet_wrap` come consigliato dalla [documentazione di ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

In questa visualizzazione puoi confrontare, fianco a fianco, la resa per colonia e il numero di colonie di anno in anno, impostando a 3 il numero di colonne prima di andare a capo:

![griglia di facet](../../../../../translated_images/it/facet.491ad90d61c2a7cc.webp)

Cerca gli stati con un numero di colonie o rese insolitamente elevati e verifica nella tabella i punti che ti interessano. Pannelli simili non dimostrano che le condizioni siano rimaste invariate.

## Grafici a linee con doppio asse

Un **grafico a linee con doppio asse** condivide un asse orizzontale, ma assegna a ciascuna serie una scala verticale separata. Le funzioni di R `par()` e `plot()` permettono di confrontare il numero totale di colonie con la resa per colonia, che hanno unità diverse. Leggi ciascuna linea usando il proprio asse etichettato:


```r
old_par <- par(mar=c(5, 4, 4, 4) + 0.3)
plot(annual$year, annual$numcol, col="blue", type="l",
     xlab="Year", ylab="Reporting-state colonies")
par(new=TRUE)
plot(annual$year, annual$yieldpercol, col="red", type="l",
     axes=FALSE, xlab="", ylab="")
axis(side=4, at=pretty(range(annual$yieldpercol)))
mtext("Colony-weighted yield (lb)", side=4, line=3)
legend("topright", c("Total colonies", "Weighted yield"), col=c("blue", "red"), lty=1)
par(old_par)
```

![grafici sovrapposti](../../../../../translated_images/it/dual-line.fc4665f360a54018.webp)

I doppi assi usano scale scelte indipendentemente; le intersezioni delle linee non implicano valori uguali né un rapporto di causalità. In alternativa, prova a disporre grafici separati uno sopra l’altro, allineandoli verticalmente. Le immagini storiche qui sopra precedono i totali espliciti e i grafici a dispersione suddivisi in facet: interpreta il codice attuale, il periodo 1998–2012 e la copertura variabile degli stati segnalanti, non la salute delle api oggi.

Forza, api, forza!

🐝❤️

## 🚀 Sfida

In questa lezione hai imparato qualcosa in più sugli altri usi dei grafici a dispersione e delle griglie di grafici a linee, comprese le griglie di facet. Mettiti alla prova creando una griglia di facet con un set di dati diverso, magari uno già usato prima di queste lezioni. Nota quanto tempo occorre per crearla e fai attenzione al numero di griglie da disegnare con queste tecniche.

## [Quiz dopo la lezione](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Ripasso e studio autonomo

I grafici a linee possono essere semplici o piuttosto complessi. Leggi qualcosa nella [documentazione di ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) sui diversi modi per crearli. Prova ad arricchire i grafici a linee realizzati in questa lezione con altri metodi descritti nella documentazione.

## Compito

[Immergiti nell’alveare](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->