# Visualiseren van verdelingen

|![Schetsnotitie met een samenvatting van verdelingen en histogrammen](../../../../../translated_images/nl/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Verdelingen visualiseren - _Schetsnotitie van [@nitya](https://twitter.com/nitya)_ |

In de vorige les onderzocht je verdachte waarden voor de spanwijdte en vergeleek je vogelcategorieën op lengte. Hier bekijk je hoe metingen zijn verdeeld over de genoemde soorten. Een verdachte waarde verdient nader onderzoek; een uitschieter is niet automatisch een fout.

## [Quiz vóór de les](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Verken de dataset met vogels

Een andere manier om gegevens te onderzoeken is te kijken naar de verdeling ervan, oftewel hoe de gegevens langs een as zijn gerangschikt. Misschien wil je bijvoorbeeld de algemene verdeling bekijken van de maximale spanwijdte of de maximale lichaamsmassa van de vogels in Minnesota in deze dataset. 

Start R in de map van deze les met `ggplot2` al geïnstalleerd (zie de [handleiding voor het instellen en valideren van R](../README.md)). Gebruik alle vogels voor histogrammen van lichaamsmassa: het filter op alleen spanwijdte uit les 09 is niet van toepassing op lichaamsmassa.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Naam                         | Wetenschappelijke naam         | Categorie              | Orde        | Familie   | Geslacht       | Beschermingsstatus | Min. lengte | Max. lengte | Min. lichaamsmassa | Max. lichaamsmassa | Min. spanwijdte | Max. spanwijdte |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Zwartbuikfluiteend | Dendrocygna autumnalis | Eenden/Ganzen/Watervogels | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Rossige fluiteend       | Dendrocygna bicolor    | Eenden/Ganzen/Watervogels | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Sneeuwgans                   | Anser caerulescens     | Eenden/Ganzen/Watervogels | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross' gans                 | Anser rossii           | Eenden/Ganzen/Watervogels | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Kolgans  | Anser albifrons        | Eenden/Ganzen/Watervogels | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Over het algemeen kun je snel bekijken hoe gegevens zijn verdeeld met een spreidingsdiagram, zoals we in de vorige les deden:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![maximale lengte per orde](../../../../../translated_images/nl/max-length-per-order.e5b283d952c78c12.webp)

Elk punt geeft de maximale lengte in centimeters van één soort weer, gegroepeerd per biologische orde. Gebruik een histogram om te zien hoeveel soorten binnen elk meetbereik vallen.

## Werken met histogrammen

Een **histogram** verdeelt numerieke waarden in intervallen die **bins**, heten, en telt vervolgens de waarnemingen in elk interval. In tegenstelling tot een staafdiagram met benoemde categorieën volgt de horizontale as een numerieke schaal. In ggplot2 `geom_histogram()` tekent dit deze balken. Elke rij telt hier één soort, niet één individuele vogel.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![verdeling over de volledige dataset](../../../../../translated_images/nl/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

De maximale lichaamsmassa van de meeste genoemde soorten is lager dan 2.000 g. Probeer 30 bins in plaats van 10 voor meer detail. De keuze van de bins verandert de weergave, niet de onderliggende waarnemingen:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![verdeling-30bins](../../../../../translated_images/nl/distribution-30bins.6a3921ea7a421bf7.webp)

De volledige verdeling is **rechts-scheef**: de meeste waarnemingen liggen aan de lage kant, met een lange staart naar grotere massa's. Selecteer een subset om kleinere soorten te bestuderen, maar beschrijf het filter duidelijk, want de nieuwe grafiek geeft niet langer alle soorten weer.

Filter je gegevens zodat alleen de vogels overblijven waarvan de maximale lichaamsmassa groter is dan 1 en kleiner dan 60 gram, en toon 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![gefilterd histogram](../../../../../translated_images/nl/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Gebruik om terug te keren naar alle 443 soorten `data=birds` in plaats van `data=birds_filtered_1`. Gebruik `aes(x=MaxBodyMass)` om dezelfde meting te selecteren.

Het histogram biedt ook enkele mooie mogelijkheden om de kleuren en labels aan te passen:

Een **2D-histogram** verdeelt twee numerieke assen in rechthoekige bins. De kleur van elke rechthoek geeft aan hoeveel waarnemingen binnen dat paar bereiken vallen. Vergelijk de maximale lichaamsmassa in gram met de maximale lengte in centimeters:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

De kleurschaal geeft aantallen soorten weer, niet de sterkte van een correlatie. Bekijk waar de waarnemingen zich concentreren en controleer vervolgens of een schijnbaar verband blijft bestaan bij verschillende keuzes van bins.

![2D-grafiek](../../../../../translated_images/nl/2d-plot.c504786f439bd7eb.webp)

Histogrammen werken standaard goed voor numerieke gegevens. Wat als je verdelingen op basis van tekstgegevens wilt bekijken? 

## Verken verdelingen in de dataset met tekstgegevens 

Deze dataset bevat ook goede informatie over de categorie en het geslacht, de soort en de familie van de vogels, evenals hun beschermingsstatus. Laten we deze informatie over bescherming nader bekijken. Hoe zijn de vogels verdeeld volgens hun beschermingsstatus?

> ✅ In de dataset worden verschillende afkortingen gebruikt om de beschermingsstatus aan te geven. Deze afkortingen zijn afkomstig van de [IUCN-categorieën van de Rode Lijst](https://www.iucnredlist.org/), een organisatie die de status van soorten registreert.
> 
> - CR: Kritiek bedreigd
> - EN: Bedreigd
> - EX: Uitgestorven
> - LC: Niet bedreigd
> - NT: Bijna bedreigd
> - VU: Kwetsbaar

Groepeer de minimale spanwijdtes op basis van de beschermingsstatus en gebruik daarbij dezelfde binranden. Een gestapeld histogram telt de aantallen verticaal bij elkaar op; bij een overlay worden transparante balken over elkaar heen getekend, zonder de hoogtes op te tellen. Behoud de oorspronkelijke statuscodes en koppel de labels op naam, niet op basis van hun toevallige volgorde.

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

![spanwijdte en bescherming samenbrengen](../../../../../translated_images/nl/wingspan-conservation-collation.4024e9aa6910866a.webp)

De subset van 193 soorten bevat LC=179, NT=10, VU=3 en EN=1. De ruwe aantallen weerspiegelen vooral de LC-groep; ze bewijzen niet dat spanwijdte de beschermingsstatus voorspelt. Historische afbeeldingen tonen eerdere versies; gebruik de labels en totalen voor gedeelde bins in de huidige code.

## Dichtheidsdiagrammen

Een **kernel-dichtheidsschatting (KDE)** tekent een vloeiende schatting van een numerieke verdeling. De verticale as geeft de kansdichtheid weer, geen aantal: de oppervlakte onder een genormaliseerde curve is 1. Dit staat los van de populatiedichtheid van vogels, waarvoor aantallen individuele vogels per oppervlakte-eenheid nodig zijn.

Gebruik `geom_density()` om de verdeling van de minimale spanwijdte te schatten:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![dichtheidsdiagram](../../../../../translated_images/nl/density-plot.675ccf865b76c690.webp)

De curve vat dezelfde waarnemingen van de minimale spanwijdte samen als het histogram, maar de hoogte ervan is niet rechtstreeks te vergelijken met een balk die een aantal aangeeft. Door afvlakking kan structuur verborgen raken of kan de curve buiten de geldige meetgrenzen doorlopen. Schat nu de verdeling van de maximale lichaamsmassa op basis van de waarnemingen:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![dichtheid lichaamsmassa](../../../../../translated_images/nl/bodymass-smooth.d31ce526d82b0a1f.webp)

De **bandbreedte** bepaalt de mate van afvlakking. Een kleinere `adjust` toont meer lokale variatie; een grotere waarde vlakt sterker af. Geen van beide instellingen is automatisch nauwkeuriger:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![minder gladde lichaamsmassaverdeling](../../../../../translated_images/nl/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Lees meer over de beschikbare parameters voor dit type diagram en experimenteer ermee!

Vergelijk de verdelingen van de lichaamsmassa per biologische orde. De curve van elke groep heeft een oppervlakte van 1, zodat je de vormen vergelijkt en niet de groepsgroottes. Zet naast de grafiek een tabel met aantallen om te laten zien op hoeveel gegevens elke curve is gebaseerd:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Alleen groepen met minstens vijf variërende waarnemingen krijgen een dichtheidscurve. Deze didactische voorzorg voorkomt dat een vloeiende curve op basis van één waarneming wordt geschat; het is geen statistische garantie. Bekijk kleine groepen liever met punten.
![lichaamsmassa per orde](../../../../../translated_images/nl/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Uitdaging

Zoek voorbeelden van histogrammen die in een ander vakgebied worden gebruikt. Welke meting wordt weergegeven, wat telt elke bin en hoe beïnvloedt de breedte van de bins het verhaal? Een complexere grafiek is niet automatisch nuttiger.

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Herhaling en zelfstudie

Je hebt `ggplot2` gebruikt om numerieke verdelingen te vergelijken. Verken voor extra oefening `geom_density_2d()`, waarmee contourlijnen van de geschatte dichtheid voor twee numerieke variabelen worden getekend. Lees [de documentatie](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) en vergelijk de contouren met een spreidingsdiagram van dezelfde waarnemingen.

## Opdracht

[Pas je vaardigheden toe](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->