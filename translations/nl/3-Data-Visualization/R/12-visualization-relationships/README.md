# Relaties visualiseren: alles over honing 🍯

|![ Sketchnote van [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/nl/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Relaties visualiseren - _Sketchnote van [@nitya](https://twitter.com/nitya)_ |

Bekijk, in aansluiting op onze voorbeelden rond de natuur, de relaties tussen honingproductie, het aantal kolonies, de opbrengst en de prijs met behulp van een dataset die is afgeleid van het [Amerikaanse ministerie van Landbouw](https://www.nass.usda.gov/About_NASS/index.php). De rijen beschrijven staten en jaren, geen honingsoorten.

De dataset bevat 626 waarnemingen van rapporterende staten per/jaar uit 1998–2012. De kolommen bevatten het aantal kolonies, de opbrengst per kolonie, de totale productie, de voorraden, de prijs per pond en de productiewaarde. Niet elke staat komt in elk jaar voor.

Je kunt nagaan hoe de productie en prijs binnen een staat variëren, of de opbrengst per kolonie tussen staten vergelijken. De periode overlapt met meldingen van [colonie-instortingssyndroom](https://npic.orst.edu/envir/ccd.html), maar deze dataset bevat geen directe metingen van dat syndroom, ziekten of de gezondheid van individuele bijen.

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Gebruik de functies van ggplot2 `geom_point()` en `geom_line()` om [statistische verbanden](https://ggplot2.tidyverse.org/)te onderzoeken. Begin met afzonderlijke waarnemingen en vat daarna expliciet de waarden samen die nodig zijn voor een jaarlijkse lijn.

## Spreidingsdiagrammen

Gebruik een spreidingsdiagram om per staat te laten zien hoe de honingprijs jaar na jaar is veranderd. ggplot2 groepeert de gegevens per staat met `ggplot` en `geom_point`en geeft gemakkelijk gegevenspunten weer voor zowel categorische als numerieke gegevens. 

Laten we beginnen met het importeren van de gegevens:

Start R in de lesmap, met `ggplot2` al geïnstalleerd; zie de [handleiding voor het instellen en valideren van R](../README.md). De 626 waarnemingen omvatten 44 rapporterende staten in 1998–2012, met een wisselende dekking per jaar. De productie wordt gemeten in ponden, de opbrengst in ponden per kolonie en de prijzen in nominale USD per pond (niet gecorrigeerd voor inflatie). Deze historische dataset kan geen oorzaken van veranderingen in de bijengezondheid vaststellen en beschrijft de huidige omstandigheden niet.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Je ziet dat de honinggegevens verschillende interessante kolommen bevatten, waaronder het jaar en de prijs per pond. Laten we deze gegevens per Amerikaanse staat groeperen en bekijken:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Maak een eenvoudig spreidingsdiagram om het verband weer te geven tussen de prijs per pond honing en de staat van herkomst in de VS. Maak de `y` as hoog genoeg om alle staten weer te geven:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![spreidingsdiagram 1](../../../../../translated_images/nl/scatter1.86b8900674d88b26.webp)

Koppel nu het jaar aan een doorlopende kleurschaal om te laten zien wanneer elke waarneming is vastgelegd:

> ✅ Lees meer over de perceptueel uniforme [viridis-kleurschalen](https://ggplot2.tidyverse.org/reference/scale_viridis.html), die bruikbaar blijven bij veelvoorkomende vormen van kleurenblindheid.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![spreidingsdiagram 2](../../../../../translated_images/nl/scatter2.4d1cbc693bad20e2.webp)

Controleer de daadwerkelijke waarden van een staat in plaats van alleen op de kleuren af te gaan. De nominale prijs in Arizona is aan het einde van de periode hoger dan aan het begin, maar stijgt niet elk jaar. Houd de tabel naast de grafiek als toegankelijke manier om exacte waarden terug te vinden:

| state | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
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


Een andere manier om het jaar weer te geven is met de grootte van de punten. Grotere punten staan voor latere jaren, niet voor hogere prijzen; de horizontale positie geeft nog steeds de prijs weer. Laat de legenda voor de grootte staan om deze coderingen uit elkaar te houden.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Je ziet dat de punten geleidelijk groter worden.

![spreidingsdiagram 3](../../../../../translated_images/nl/scatter3.722d21e6f20b3ea2.webp)

Zouden veranderingen in de productie prijspatronen kunnen helpen verklaren? Dit is een vraag om te onderzoeken, geen conclusie. Op basis van deze gegevens alleen kunnen we effecten van vraag, aanbod, inflatie, veranderingen in rapportage of omgevingsfactoren niet van elkaar onderscheiden. Begin met het vergelijken van jaarlijkse samenvattingen.

## Lijndiagrammen

Vraag: is er jaar na jaar een duidelijke stijging van de honingprijs per pond? Dat kun je het eenvoudigst achterhalen door één lijndiagram te maken:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` is het ongewogen gemiddelde van de prijzen in rapporterende staten, geen gewogen nationale prijs. `totalprod` en `numcol` zijn totalen voor rapporterende staten; `yieldpercol` is de totale productie gedeeld door het totale aantal kolonies. `geom_line()` verbindt deze expliciete jaarlijkse samenvattingen zonder afvlakking of betrouwbaarheidsband. Een interval rond gemiddelden van staten zou geen onzekerheid over een nationaal totaal weergeven.

De gemiddelde prijs per staat stijgt over het algemeen gedurende de hele periode, maar niet elk jaar. De prijs stijgt bijvoorbeeld van ongeveer $1.37/per pond in 2002 naar $1.49/per pond in 2003 en daalt vervolgens naar $1.28/per pond in 2004. Ook verandert het aantal rapporterende staten in 2004 van 44 naar 41.

![lijndiagram 1](../../../../../translated_images/nl/line1.299b576fbb2a59e6.webp)

Is de honingproductie in rapporterende staten tussen 2002 en 2003 gestegen of gedaald? Vergelijk de jaarlijkse totalen:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![lijndiagram 2](../../../../../translated_images/nl/line2.3b18fcda7176ceba.webp)

De productie stijgt van 171.265.000 lb in 2002 naar 181.372.000 lb in 2003, met in beide jaren 44 rapporterende staten. Zowel de productie als de gemiddelde prijs per staat steeg in die periode; een eenvoudige verklaring als ‘minder productie betekent een hogere prijs’ beschrijft deze vergelijking niet.

Deze vergelijking stelt de oorzaak van de prijsverandering niet vast. Bekijk vervolgens de waarnemingen per staat om te zien welke patronen door de jaarlijkse totalen verborgen blijven.

## Facetrasters

Een **facetraster** herhaalt dezelfde grafiek in afzonderlijke panelen voor groepen waarnemingen (hier één jaar per paneel). Gebruik dezelfde asvariabelen en schalen om vergelijken eenvoudiger te maken. ggplot2 tekent elke waarneming van een staat/jaar als een punt; verbind verschillende staten niet met een lijn, omdat ze langs deze as geen natuurlijke volgorde hebben.

Maak een facetraster met `facet_wrap` zoals aanbevolen in de [documentatie van ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

In deze visualisatie kun je de opbrengst per kolonie en het aantal kolonies per jaar naast elkaar vergelijken, met een raster waarbij de kolommen op 3 worden afgebroken:

![facetraster](../../../../../translated_images/nl/facet.491ad90d61c2a7cc.webp)

Let op staten met opvallend hoge aantallen kolonies of opbrengsten en controleer interessante punten aan de hand van de tabel. Panelen die op elkaar lijken, bewijzen niet dat de omstandigheden onveranderd zijn.

## Grafieken met twee lijnen

Een **lijndiagram met twee assen** gebruikt één horizontale as, maar geeft elke reeks een eigen verticale schaal. De functies `par()` en `plot()` van R laten je het totale aantal kolonies vergelijken met de opbrengst per kolonie, die verschillende eenheden hebben. Lees elke lijn af aan de hand van de bijbehorende gelabelde as:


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

![over elkaar geplaatste grafieken](../../../../../translated_images/nl/dual-line.fc4665f360a54018.webp)

Bij dubbele assen worden de schalen onafhankelijk van elkaar gekozen; waar lijnen elkaar kruisen, betekent dat niet dat de waarden gelijk zijn of dat er een oorzakelijk verband is. Probeer als alternatief afzonderlijke, verticaal uitgelijnde grafieken. De historische afbeeldingen hierboven dateren van vóór de expliciete totalen en facetten van spreidingsdiagrammen: interpreteer de huidige code, de periode 1998–2012 en de wisselende dekking van rapporterende staten, niet de huidige bijengezondheid.

Vooruit, bijen, vooruit!

🐝❤️

## 🚀 Uitdaging

In deze les heb je meer geleerd over andere toepassingen van spreidingsdiagrammen en lijnrasters, waaronder facetrasterdiagrammen. Daag jezelf uit om een facetraster te maken met een andere dataset, misschien een dataset die je vóór deze lessen hebt gebruikt. Let op hoe lang het duurt om ze te maken en waarom je goed moet nadenken over het aantal rasters dat je met deze technieken wilt tekenen.

## [Quiz na afloop van de les](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Herhaling en zelfstudie

Lijndiagrammen kunnen eenvoudig of behoorlijk complex zijn. Lees wat meer in de [documentatie van ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) over de verschillende manieren waarop je ze kunt maken. Probeer de lijndiagrammen die je in deze les hebt gemaakt te verbeteren met andere methoden uit de documentatie.

## Opdracht

[Duik in de bijenkorf](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->