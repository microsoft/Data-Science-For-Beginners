# Hoeveelheden visualiseren

|![Sketchnote met een samenvatting van manieren om hoeveelheden te visualiseren](../../../../../translated_images/nl/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Hoeveelheden visualiseren - _Sketchnote door [@nitya](https://twitter.com/nitya)_ |

In deze les gebruik je R om metingen te vergelijken en categorieën te tellen in een dataset met vogelsoorten uit Minnesota. Elk van de 443 rijen beschrijft een soort, niet een individuele vogel of een populatieonderzoek. Je onderzoekt ook verdachte metingen in plaats van ervan uit te gaan dat een voorbereide dataset foutloos is.

## [Quiz vóór de les](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Vleugelspanwijdte bekijken met ggplot2

Een uitstekende bibliotheek voor het maken van zowel eenvoudige als geavanceerde grafieken en diagrammen van allerlei soorten is [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). In grote lijnen bestaat het proces van gegevens in deze bibliotheken plotten uit het bepalen welke onderdelen van je dataframe je wilt gebruiken, de benodigde transformaties op die gegevens uitvoeren, de waarden voor de x- en y-as toewijzen, beslissen welk type plot je wilt weergeven en de plot vervolgens tonen.

`ggplot2` volgt de [Grammar of Graphics](https://en.wikipedia.org/wiki/Ggplot2): een manier om een diagram te beschrijven als gegevens, visuele toewijzingen en lagen. Een **esthetische toewijzing** koppelt een kolom aan een visuele eigenschap, zoals de horizontale positie of kleur. Een **geometrie** bepaalt welke markeringen worden getekend, zoals punten, lijnen of staven.

> ✅ Plot = gegevens + esthetiek + geometrie
>
> - Gegevens verwijzen naar de dataset
> - Esthetiek geeft aan welke variabelen worden bestudeerd (x- en y-variabelen)
> - Geometrie verwijst naar het type plot (lijndiagram, staafdiagram enz.)

Kies de meest geschikte geometrie (type plot) op basis van je gegevens en het verhaal dat je met de plot wilt vertellen. 

> - Trends in de tijd analyseren: lijn
> - Categoriewaarden vergelijken: staaf of kolom
> - Laten zien hoe delen zich tot het geheel verhouden: cirkel
> - Een numerieke verdeling weergeven: histogram of boxplot
> - Verbanden tussen twee metingen weergeven: spreidingsdiagram

✅ Bekijk ook deze beschrijvende [spiekbrief](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) voor ggplot2.

## Maak een lijndiagram van de vleugelspanwijdten van vogels

Open de R-console met de map van deze les als werkmap en importeer de dataset. Bereid R voordat je begint voor met `ggplot2` en `dplyr` via de door je instelling goedgekeurde pakketbron. In de voorbeelden worden geen pakketten geïnstalleerd; zie de [instructies voor R-validatie](../README.md).
> Opmerking: de dataset staat in de hoofdmap van deze repo, in de `/data` map.

Laten we de dataset importeren en de eerste rijen bekijken. R's `head()` toont standaard zes rijen; de tabel hieronder is een fragment van vijf rijen.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

De eerste rijen van de gegevens bevatten zowel tekst als getallen:

|      | Naam                         | Wetenschappelijke naam         | Categorie              | Orde        | Familie   | Geslacht       | Beschermingsstatus | Minimale lengte | Maximale lengte | Minimale lichaamsmassa | Maximale lichaamsmassa | Minimale vleugelspanwijdte | Maximale vleugelspanwijdte |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Zwarte fluiteend | Dendrocygna autumnalis | Eenden/Ganzen/Watervogels | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Bruine fluiteend       | Dendrocygna bicolor    | Eenden/Ganzen/Watervogels | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Sneeuwgans                   | Anser caerulescens     | Eenden/Ganzen/Watervogels | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross' gans                 | Anser rossii           | Eenden/Ganzen/Watervogels | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Witvoorhoofdgans  | Anser albifrons        | Eenden/Ganzen/Watervogels | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Laten we de maximale vleugelspanwijdten plotten. Lengte en vleugelspanwijdte worden uitgedrukt in centimeters (cm), en lichaamsmassa in gram (g). Verdachte waarden worden hieronder onderzocht.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Hier laad je het reeds geïnstalleerde `ggplot2` pakket met `library("ggplot2")`. `ggplot()` geeft de dataset en de asvariabelen op; `geom_line()` voegt een lijn toe. Vogelnamen vormen geen tijdreeks, dus deze eerste lijn is een verkenning van de waarden en geen bewijs van een trend.

![Lijndiagram van MaxWingspan](../../../../../translated_images/nl/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Wat valt je meteen op? Er lijkt minstens één uitschieter te zijn: dat is een behoorlijke vleugelspanwijdte! Een vleugelspanwijdte van meer dan 2000 centimeter is meer dan 20 meter. Vliegen er pterodactyli rond in Minnesota? Laten we dit onderzoeken.

Je zou de metingen in Excel kunnen sorteren om deze ongebruikelijke waarden te vinden. Onderzoek ze hier rechtstreeks in de plot; corrigeer ze niet zonder de bron en de eenheden te controleren.

Voeg labels toe aan de x-as om aan te geven om wat voor vogels het gaat:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

We geven de hoek op in de `theme` en de labels voor de x- en y-as in `xlab()` en `ylab()` respectievelijk. De `ggtitle()` geeft de grafiek een naam/plot.

![Verbeterd lijndiagram van MaxWingspan](../../../../../translated_images/nl/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Zelfs met de labels onder een hoek van 45 graden zijn het er te veel om te lezen. Laten we een andere strategie proberen: label alleen de uitschieters en plaats de labels in de grafiek. Met een spreidingsdiagram maak je meer ruimte voor de labels:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Wat gebeurt hier? Je hebt de functie `geom_point()` gebruikt om spreidingspunten te plotten. Daarmee heb je labels toegevoegd voor vogels waarvan de `MaxWingspan > 500` en ook de labels op de x-as verborgen om de plot overzichtelijker te maken. 

Wat ontdek je?

![Spreidingsdiagram van MaxWingspan](../../../../../translated_images/nl/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filter je gegevens

De Amerikaanse zeearend en de prairievalk hebben ongewoon grote geregistreerde vleugelspanwijdten. Een **uitschieter** is een waarde die sterk afwijkt van de meeste andere waarden; mogelijk komt dit door een verschil in eenheden, een registratiefout of een echte waarneming. Alleen de grafiek kan ons niet vertellen welke verklaring klopt. Maak een apart dataframe met vleugelspanwijdten onder 500 cm om de overige waarden te vergelijken:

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

We hebben een apart dataframe gemaakt `birds_filtered` voor deze illustratie van vleugelspanwijdten. Behoud de oorspronkelijke `birds` gegevens voor tellingen en andere metingen: een verdachte vleugelspanwijdte maakt de categorie of massa van een vogel niet ongeldig. Controleer de eenheden aan de hand van de bron voordat je een waarneming corrigeert of verwijdert.

![Verbeterd spreidingsdiagram van MaxWingspan](../../../../../translated_images/nl/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Nu de overige vleugelspanwijdten gemakkelijker te vergelijken zijn, keren we voor andere vragen terug naar de volledige dataset.

Lijn- en spreidingsdiagrammen kunnen informatie over gegevenswaarden en hun verdelingen tonen, maar we willen ook kijken naar de waarden die inherent zijn aan deze dataset. Je kunt visualisaties maken om de volgende vragen over aantallen te beantwoorden:

> - Hoeveel opgenomen soorten behoren tot elke vogelcategorie?
> - Hoeveel opgenomen soorten hebben elke geregistreerde beschermingsstatus?
> - Hoeveel opgenomen soorten behoren tot elk geslacht of elke orde (biologische classificatiegroepen)?

## Staafdiagrammen verkennen

Staafdiagrammen zijn handig wanneer je groepen gegevens wilt weergeven. Laten we de vogelcategorieën in deze dataset bekijken om te zien welke op basis van aantallen het meest voorkomt.
Laten we de soorten in de oorspronkelijke dataset tellen. Stapel lengten, massa's en vleugelspanwijdten niet op elkaar: de verschillende eenheden kunnen niet zinvol bij elkaar worden opgeteld.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

De functie [dplyr `count()` functie](https://dplyr.tidyverse.org/reference/count.html) levert één rij per categorie op. `geom_col()` gebruikt deze tellingen als staafhoogten. Samen tellen ze op tot alle 443 soorten.

De categorienamen staan dicht op elkaar op de horizontale as. We kunnen ze beter leesbaar maken zonder de tellingen te veranderen.

Omdat er veel categorieën zijn, plaatsen we de labels op de verticale as en gebruiken we horizontale staven:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` telt de rijen voor elke categorie, en `sort = TRUE` sorteert de tellingen van hoog naar laag. Door de niveaus van de factor in te stellen, blijft deze volgorde van categorieën in de grafiek behouden. `coord_flip()` verwisselt de assen om horizontale staven te maken.

![categorie-lengte](../../../../../translated_images/nl/category-length.7e34c296690e85d6.webp)

De categorie Eenden/Ganzen/Watervogels bevat de meeste opgenomen soorten: 45. Dit betekent niet dat deze categorie de meeste individuele vogels in Minnesota omvat; de dataset meet geen populatieomvang. Neem `birds_count` ook als tabel op naast de grafiek, zodat lezers de exacte waarden kunnen achterhalen zonder op de afbeelding te hoeven vertrouwen.

✅ Probeer andere tellingen op deze dataset uit. Valt je iets op?

## Gegevens vergelijken

Je kunt verschillende vergelijkingen van gegroepeerde gegevens uitproberen door nieuwe assen te maken. Vergelijk de MaxLength van een vogel op basis van de categorie:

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

We vatten de oorspronkelijke `birds` gegevens samen op basis van `Category`: de grootste maximale en kleinste minimale lengte in elke categorie, uitgedrukt in centimeters. Deze twee uitersten kunnen bij verschillende soorten horen; ze vormen niet het bereik van één vogel.

![gegevens vergelijken](../../../../../translated_images/nl/comparingdata.f486a450d61c7ca5.webp)

Vergelijk de waarden met wat je van deze vogels verwacht, maar controleer de tabel voordat je het resultaat aanvaardt. Een grafiek die er aannemelijk uitziet, bewijst niet dat de onderliggende metingen correct zijn.

Je kunt interessantere staafdiagrammen maken door gegevens over elkaar heen te leggen. Laten we de minimale en maximale lengte voor een bepaalde vogelcategorie over elkaar heen leggen:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![over elkaar heen geplaatste waarden](../../../../../translated_images/nl/superimposed-values.5363f0705a1da416.webp)

De blauwe staaf toont de grootste geregistreerde maximale lengte van de categorie; oranje toont de kleinste geregistreerde minimale lengte. Ze liggen over elkaar heen en worden niet bij elkaar opgeteld. Geef deze waarden in een tabel weer en leg de kleuren uit, zodat lezers niet hoeven te raden wat de twee staven betekenen.

## 🚀 Uitdaging

Deze vogeldataset bevat een schat aan informatie over verschillende soorten vogels binnen een bepaald ecosysteem. Zoek op internet naar andere datasets over vogels. Oefen met het maken van diagrammen en grafieken over deze vogels om feiten te ontdekken die je nog niet kende.

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Herhaling en zelfstudie

Je hebt `ggplot2` gebruikt om hoeveelheden te visualiseren. Verken voor extra oefening een andere visualisatiebibliotheek, zoals [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) of [Plotly](https://github.com/plotly/plotly.R#readme), en vergelijk hoe die dezelfde gegevens weergeeft.

## Opdracht

[Lijnen, spreidingsdiagrammen en staven](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->