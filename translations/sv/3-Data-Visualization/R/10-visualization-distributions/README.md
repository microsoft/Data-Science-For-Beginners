# Visualisering av fördelningar

|![Sketchnote som sammanfattar fördelningar och histogram](../../../../../translated_images/sv/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualisering av fördelningar – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

I föregående lektion undersökte du misstänkta värden för vingspann och jämförde fågelkategorier efter längd. Här undersöker du hur mätvärdena är fördelade bland de listade arterna. Ett misstänkt värde bör undersökas; en avvikare är inte automatiskt ett fel.

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Utforska fågeldatasetet

Ett annat sätt att utforska data är att titta på dess fördelning, det vill säga hur data är ordnad längs en axel. Du kanske till exempel vill ta reda på den allmänna fördelningen av fåglarnas maximala vingspann eller maximala kroppsmassa i Minnesota i det här datasetet. 

Starta R i den här lektionskatalogen med `ggplot2` redan installerat (se [guiden för R-installation och validering](../README.md)). Behåll alla fåglar när du skapar histogram över kroppsmassa: filtret för enbart vingspann i lektion 09 gäller inte kroppsmassa.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Namn                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Svartbukig visseland | Dendrocygna autumnalis | Änder/Gäss/Vattenfåglar | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Rostbrun visseland       | Dendrocygna bicolor    | Änder/Gäss/Vattenfåglar | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snögås                   | Anser caerulescens     | Änder/Gäss/Vattenfåglar | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Rossgås                 | Anser rossii           | Änder/Gäss/Vattenfåglar | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Bläsgås  | Anser albifrons        | Änder/Gäss/Vattenfåglar | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

I allmänhet kan du snabbt få en uppfattning om hur data är fördelad genom att använda ett spridningsdiagram, som vi gjorde i föregående lektion:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![maximal längd per ordning](../../../../../translated_images/sv/max-length-per-order.e5b283d952c78c12.webp)

Varje punkt representerar en arts maximala längd i centimeter, grupperad efter biologisk ordning. Använd ett histogram för att se hur många arter som hamnar inom varje mätintervall.

## Arbeta med histogram

Ett **histogram** delar in numeriska värden i intervall som kallas **klasser**, och räknar sedan observationerna i varje intervall. Till skillnad från ett stapeldiagram med namngivna kategorier följer den vågräta axeln en numerisk skala. I ggplot2 `geom_histogram()` ritar de här staplarna. Här motsvarar varje rad en art, inte en enskild fågel.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![fördelning över hela datasetet](../../../../../translated_images/sv/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

De flesta listade arter har en maximal kroppsmassa under 2 000 g. Prova 30 klasser i stället för 10 för att se fler detaljer. Valet av klasser ändrar diagrammet, inte de underliggande observationerna:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![fördelning-30klasser](../../../../../translated_images/sv/distribution-30bins.6a3921ea7a421bf7.webp)

Hela fördelningen är **högerskev**: de flesta observationerna ligger i den nedre delen, med en lång svans mot större kroppsmassor. Om du vill studera mindre arter kan du välja en delmängd – men beskriv filtret tydligt, eftersom det nya diagrammet då inte längre representerar alla arter.

Filtrera data så att bara fåglar med en maximal kroppsmassa över 1 och under 60 gram återstår, och visa 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![filtrerat histogram](../../../../../translated_images/sv/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Om du vill återgå till alla 443 arter använder du `data=birds` i stället för `data=birds_filtered_1`. Behåll `aes(x=MaxBodyMass)` för att välja samma mätvärde.

Du kan också prova några snygga färg- och etikettförbättringar i histogrammet:

Ett **2D-histogram** delar in två numeriska axlar i rektangulära klasser. Färgen på varje rektangel visar hur många observationer som hamnar inom det intervallet på båda axlarna. Jämför maximal kroppsmassa i gram med maximal längd i centimeter:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Färgskalan visar antalet arter, inte styrkan hos en korrelation. Undersök var observationerna samlas och kontrollera sedan om ett skenbart samband kvarstår vid olika val av klassindelning.

![2D-diagram](../../../../../translated_images/sv/2d-plot.c504786f439bd7eb.webp)

Histogram fungerar bra direkt för numeriska data. Men tänk om du vill se fördelningar utifrån textdata? 

## Utforska fördelningar i datasetet med hjälp av textdata 

Datasetet innehåller också bra information om fåglarnas kategori, släkte, art och familj samt deras bevarandestatus. Låt oss undersöka informationen om bevarandestatus. Hur är fåglarna fördelade efter bevarandestatus?

> ✅ I datasetet används flera förkortningar för att beskriva bevarandestatus. Förkortningarna kommer från [IUCN:s röda lista – kategorier](https://www.iucnredlist.org/), en organisation som katalogiserar arters status.
> 
> - CR: Akut hotad
> - EN: Starkt hotad
> - EX: Utdöd
> - LC: Livskraftig
> - NT: Nära hotad
> - VU: Sårbar

Gruppera minsta vingspann efter bevarandestatus och använd gemensamma klassgränser. Ett staplat histogram lägger antalen ovanpå varandra; ett överlagrat histogram ritar halvgenomskinliga staplar ovanpå varandra utan att stapelhöjderna adderas. Behåll de ursprungliga statuskoderna och mappa etiketterna efter namn, inte efter deras tillfälliga ordning.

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

![vingspann och bevarandestatus, sammanställning](../../../../../translated_images/sv/wingspan-conservation-collation.4024e9aa6910866a.webp)

Delmängden med 193 arter innehåller LC=179, NT=10, VU=3 och EN=1. Råantalen återspeglar till största delen LC-gruppen; de visar inte att vingspann förutsäger bevarandestatus. Historiska bilder visar tidigare versioner; använd den aktuella kodens etiketter för gemensamma klasser och dess totaler.

## Täthetsdiagram

En **kärntäthetskattning (KDE)** ritar en jämn skattning av en numerisk fördelning. Den lodräta axeln visar sannolikhetstäthet, inte ett antal: arean under en normaliserad kurva är 1. Detta har inget samband med fågelpopulationens täthet, som skulle kräva antal enskilda fåglar per ytenhet.

Använd `geom_density()` för att skatta fördelningen av minsta vingspann:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![täthetsdiagram](../../../../../translated_images/sv/density-plot.675ccf865b76c690.webp)

Kurvan sammanfattar samma observationer av minsta vingspann som histogrammet, men dess höjd kan inte direkt jämföras med en stapels antal. Utjämning kan dölja strukturer eller sträcka sig utanför giltiga mätgränser. Skatta nu fördelningen av maximal kroppsmassa utifrån dess observationer:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![täthet för kroppsmassa](../../../../../translated_images/sv/bodymass-smooth.d31ce526d82b0a1f.webp)

Bandbredden **bandbredd** styr utjämningen. En mindre `adjust` visar mer lokal variation; ett större värde ger mer utjämning. Ingen av inställningarna är automatiskt mer träffsäker:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![mindre utjämnad kroppsmassa](../../../../../translated_images/sv/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Läs om parametrarna som finns tillgängliga för den här typen av diagram och experimentera!

Jämför fördelningar av kroppsmassa efter biologisk ordning. Varje grupps kurva har arean 1, så du jämför former snarare än gruppstorlekar. Ha en frekvenstabell bredvid diagrammet för att visa hur mycket data varje kurva bygger på:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Endast grupper med minst fem observationer som varierar får en täthetskurva. Den här pedagogiska begränsningen undviker att anpassa en jämn kurva till en enda observation; den är ingen statistisk garanti. Undersök små grupper med punkter i stället.
![kroppsmassa per ordning](../../../../../translated_images/sv/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Utmaning

Hitta exempel på histogram som används inom ett annat område. Vilket mått visas, vad räknas i varje klass och hur påverkar klassbredden berättelsen? Ett mer komplext diagram är inte automatiskt mer användbart.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Repetition och självstudier

Du använde `ggplot2` för att jämföra numeriska fördelningar. Öva vidare genom att utforska `geom_density_2d()`, som ritar konturlinjer för skattad täthet hos två numeriska variabler. Läs [dokumentationen](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) och jämför konturerna med ett spridningsdiagram över samma observationer.

## Uppgift

[Tillämpa dina färdigheter](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->