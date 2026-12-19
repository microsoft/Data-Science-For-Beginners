# Visualisera mängder

|![Sketchnote som sammanfattar sätt att visualisera mängder](../../../../../translated_images/sv/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualisera mängder – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

I den här lektionen använder du R för att jämföra mätvärden och räkna kategorier i en datauppsättning med fågelarter från Minnesota. Var och en av de 443 raderna beskriver en art, inte en enskild fågel eller en populationsundersökning. Du undersöker också misstänkta mätvärden i stället för att utgå från att en förberedd datauppsättning är felfri.

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Undersök vingbredd med ggplot2

Ett utmärkt bibliotek för att skapa både enkla och avancerade diagram och grafer av olika slag är [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Generellt sett innefattar processen att rita upp data med dessa bibliotek att identifiera de delar av din dataframe som du vill fokusera på, utföra nödvändiga omvandlingar av dessa data, tilldela värden till x- och y-axeln, bestämma vilken typ av diagram som ska visas och sedan visa diagrammet.

`ggplot2` följer [grafikens grammatik](https://en.wikipedia.org/wiki/Ggplot2): ett sätt att beskriva ett diagram som data, visuella mappningar och lager. En **estetisk mappning** kopplar en kolumn till en visuell egenskap, till exempel horisontell position eller färg. En **geometri** anger vilka markeringar som ska ritas, till exempel punkter, linjer eller staplar.

> ✅ Diagram = Data + Estetik + Geometri
>
> - Data avser datauppsättningen
> - Estetik anger vilka variabler som ska undersökas (x- och y-variabler)
> - Geometri avser diagramtypen (linjediagram, stapeldiagram osv.)

Välj den bästa geometrin (diagramtyp) utifrån dina data och den berättelse du vill förmedla med diagrammet. 

> - Analysera trender över tid: linje
> - Jämföra kategorivärden: stapel eller kolumn
> - Visa hur delar förhåller sig till helheten: cirkel
> - Visa en numerisk fördelning: histogram eller låddiagram
> - Visa samband mellan två mätvärden: spridningsdiagram

✅ Du kan också ta en titt på det här beskrivande [fusklapp](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) för ggplot2.

## Skapa ett linjediagram över fåglarnas vingbredd

Öppna R-konsolen med den här lektionskatalogen som arbetskatalog och importera datauppsättningen. Förbered R genom att använda `ggplot2` och `dplyr` från en paketkälla som din institution har godkänt. Inget exempel installerar paket; se [R-valideringsanvisningarna](../README.md).
> Obs! Datauppsättningen ligger i roten av det här `/data` arkivet.

Låt oss importera datauppsättningen och granska de första raderna. R:s `head()` visar som standard sex rader; tabellen nedan är ett utdrag med fem rader.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

De första raderna i datauppsättningen innehåller både text och tal:

|      | Namn                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Låt oss rita upp de maximala vingbreddsvärdena. Längder och vingbredder anges i centimeter (cm)och kroppsmassa i gram (g), och misstänkta värden undersöks nedan.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Här läser du in det redan installerade paketet `ggplot2` med `library("ggplot2")`. `ggplot()` anger datauppsättningen och axelvariablerna; `geom_line()` lägger till en linje. Fågelnamn är ingen tidsserie, så den här första linjen utforskar värdena och visar inte på en trend.

![MaxWingspan-lineplot](../../../../../translated_images/sv/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Vad lägger du märke till direkt? Det verkar finnas minst en avvikare – det är en rejäl vingbredd! En vingbredd på över 2 000 centimeter är mer än 20 meter – strövar pterodaktyler omkring i Minnesota? Låt oss undersöka saken.

Du skulle kunna sortera mätvärdena i Excel för att hitta de ovanliga värdena. Fortsätt här att undersöka dem direkt i diagrammet; korrigera dem inte utan att kontrollera källan och enheterna.

Lägg till etiketter på x-axeln som visar vilka fåglar det gäller:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Vi anger vinkeln i `theme` och anger x- och y-axelns etiketter i `xlab()` respektive `ylab()` . `ggtitle()` ger diagrammet ett namn/diagram.

![MaxWingspan-lineplot-improved](../../../../../translated_images/sv/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Även med etiketterna roterade 45 grader är de för många för att kunna läsas. Låt oss prova en annan strategi: märk bara ut avvikarna och placera etiketterna i diagrammet. Du kan använda ett spridningsdiagram för att få mer plats för etiketterna:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Vad händer här? Du använde funktionen `geom_point()` för att rita spridningspunkter. Med den lade du till etiketter för fåglar vars `MaxWingspan > 500` och dolde även etiketterna på x-axeln för att göra diagrammet mindre plottrigt. 

Vad upptäcker du?

![MaxWingspan-scatterplot](../../../../../translated_images/sv/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filtrera dina data

Vithövdad havsörn och präriefalk har ovanligt stora registrerade vingbredder. En **avvikare** är ett värde som skiljer sig mycket från de flesta andra värden; det kan bero på en enhetsförväxling, ett registreringsfel eller en genuin observation. Diagrammet kan inte ensamt avgöra vilket. Skapa en separat dataframe med vingbredder under 500 cm för att jämföra de återstående värdena:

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

Vi skapade en separat dataframe `birds_filtered` för den här illustrationen av vingbredd. Behåll de ursprungliga `birds` data för antal och andra mätvärden: en misstänkt vingbredd gör inte fågelns kategori eller massa ogiltig. Undersök enheterna mot källan innan du korrigerar eller tar bort en observation.

![MaxWingspan-scatterplot-improved](../../../../../translated_images/sv/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Nu när det är lättare att jämföra de återstående vingbredderna kan du gå tillbaka till hela datauppsättningen för att undersöka andra frågor.

Linjediagram och spridningsdiagram kan visa information om datavärden och deras fördelningar, men vi vill fundera över värdena som finns i den här datauppsättningen. Du kan skapa visualiseringar för att besvara följande frågor om antal:

> - Hur många listade arter tillhör varje fågelkategori?
> - Hur många listade arter har varje registrerad bevarandestatus?
> - Hur många listade arter tillhör varje släkte eller ordning (biologiska klassificeringsgrupper)?

## Utforska stapeldiagram

Stapeldiagram är praktiska när du behöver visa grupperingar av data. Låt oss utforska fågelkategorierna i den här datauppsättningen och se vilken som är vanligast räknat i antal.
Låt oss räkna arterna i den ursprungliga datauppsättningen. Stapla inte längder, massor och vingbredder tillsammans: deras olika enheter kan inte adderas på ett meningsfullt sätt.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Funktionen [dplyr `count()` funktionen](https://dplyr.tidyverse.org/reference/count.html) returnerar en rad per kategori. `geom_col()` använder dessa antal som stapelhöjder. Summan är 443 arter.

Kategorinamnen trängs på den vågräta axeln. Vi kan göra dem lättare att läsa utan att ändra antalen.

Eftersom det finns många kategorier kan vi placera etiketterna på den lodräta axeln och använda vågräta staplar:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` räknar rader för varje kategori, och `sort = TRUE` sorterar antalen från störst till minst. Genom att ange faktornivåerna behålls kategoriernas ordning i diagrammet. `coord_flip()` byter plats på axlarna för att skapa vågräta staplar.

![category-length](../../../../../translated_images/sv/category-length.7e34c296690e85d6.webp)

Kategorin Ducks/Geese/Waterfowl har flest listade arter: 45. Det betyder inte att den omfattar flest enskilda fåglar i Minnesota; datauppsättningen mäter inte förekomst. Inkludera `birds_count` som en tabell bredvid diagrammet så att läsarna kan se exakta värden utan att förlita sig på bilden.

✅ Prova att räkna andra saker i den här datauppsättningen. Är det något som överraskar dig?

## Jämföra data

Du kan prova olika jämförelser av grupperade data genom att skapa nya axlar. Prova att jämföra MaxLength för en fågel utifrån dess kategori:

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

Vi sammanfattar de ursprungliga `birds` data utifrån `Category`: den största maximala längden och den minsta minimilängden i varje kategori, i centimeter. Dessa två ytterligheter kan tillhöra olika arter; de är inte en och samma fågels längdintervall.

![jämföra data](../../../../../translated_images/sv/comparingdata.f486a450d61c7ca5.webp)

Jämför värdena med vad du förväntar dig av de här fåglarna, men kontrollera tabellen innan du godtar resultatet. Ett diagram som verkar rimligt är inget bevis för att de underliggande mätvärdena stämmer.

Du kan skapa mer intressanta stapeldiagram genom att lägga data ovanpå varandra. Låt oss lägga Minimum Length och Maximum Length ovanpå varandra för en viss fågelkategori:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![överlappande värden](../../../../../translated_images/sv/superimposed-values.5363f0705a1da416.webp)

Den blå stapeln visar kategorins största registrerade maximala längd; den orange stapeln visar dess minsta registrerade minimilängd. De ligger ovanpå varandra, de adderas inte. Ange värdena i en tabell och förklara färgerna så att läsarna inte behöver gissa vad de två staplarna betyder.

## 🚀 Utmaning

Den här fågeldatauppsättningen innehåller en mängd information om olika fågeltyper i ett visst ekosystem. Leta på internet efter andra fågelrelaterade datauppsättningar. Öva på att skapa diagram och grafer utifrån dessa fåglar för att upptäcka fakta som du inte kände till.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Repetition och självstudier

Du har använt `ggplot2` för att visualisera mängder. Som frivillig övning kan du utforska ett annat visualiseringsbibliotek, till exempel [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) eller [Plotly](https://github.com/plotly/plotly.R#readme), och jämföra hur det visar samma data.

## Uppgift

[Linjer, spridningsdiagram och staplar](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->