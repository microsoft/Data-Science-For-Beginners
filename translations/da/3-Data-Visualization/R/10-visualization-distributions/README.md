# Visualisering af fordelinger

|![Sketchnote, der opsummerer fordelinger og histogrammer](../../../../../translated_images/da/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualisering af fordelinger – _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

I den forrige lektion undersøgte du mistænkelige vingefangsværdier og sammenlignede fuglekategorier efter længde. Her undersøger du, hvordan målingerne fordeler sig på de anførte arter. En mistænkelig værdi bør undersøges; en afvigende værdi er ikke automatisk en fejl.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Undersøg fugledatasættet

En anden måde at gå i dybden med data på er at se på fordelingen, altså hvordan dataene er fordelt langs en akse. Måske vil du for eksempel gerne lære om den generelle fordeling af fuglenes maksimale vingefang eller maksimale kropsmasse i Minnesota i dette datasæt. 

Start R i denne lektions mappe med `ggplot2` allerede installeret (se [vejledningen til opsætning og validering af R](../README.md)). Behold alle fuglene i histogrammer over kropsmasse: vingefangsfilteret fra lektion 09 gælder ikke for kropsmasse.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Generelt kan du hurtigt få et overblik over, hvordan dataene er fordelt, ved at bruge et spredningsdiagram, som vi gjorde i den forrige lektion:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![maksimal længde pr. orden](../../../../../translated_images/da/max-length-per-order.e5b283d952c78c12.webp)

Hvert punkt repræsenterer én arts maksimale længde i centimeter, grupperet efter biologisk orden. Hvis du vil se, hvor mange arter der falder inden for hvert måleinterval, kan du bruge et histogram.

## Arbejde med histogrammer

Et **histogram** inddeler numeriske værdier i intervaller, der kaldes **intervaller**, og tæller derefter observationerne i hvert interval. I modsætning til et søjlediagram over navngivne kategorier følger den vandrette akse en numerisk skala. I ggplot2 `geom_histogram()` tegner

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![fordeling for hele datasættet](../../../../../translated_images/da/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

De fleste anførte arter har en maksimal kropsmasse under 2.000 g. Prøv 30 intervaller i stedet for 10 for at se flere detaljer. Valget af intervaller ændrer visningen, ikke de underliggende observationer:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![fordeling med 30 intervaller](../../../../../translated_images/da/distribution-30bins.6a3921ea7a421bf7.webp)

Hele fordelingen er **højreskæv**: de fleste observationer ligger i den lave ende, med en lang hale mod større masser. Hvis du vil undersøge mindre arter, kan du vælge et undersæt – men beskriv filteret tydeligt, for det nye diagram repræsenterer ikke længere alle arter.

Filtrér dataene, så de kun indeholder fugle med en maksimal kropsmasse på over 1 og under 60 gram, og vis 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![filtreret histogram](../../../../../translated_images/da/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Brug `data=birds` i stedet for `data=birds_filtered_1`. Behold `aes(x=MaxBodyMass)` for at vælge den samme måling.

Histogrammet giver også mulighed for at prøve nogle flotte farver og forbedringer af mærkaterne:

Et **2D-histogram** inddeler to numeriske akser i rektangulære intervaller. Farven på hvert rektangel viser, hvor mange observationer der falder inden for det pågældende par af intervaller. Sammenlign maksimal kropsmasse i gram med maksimal længde i centimeter:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Farveskalaen viser antallet af arter, ikke styrken af en korrelation. Se, hvor observationerne samler sig, og undersøg derefter, om en tilsyneladende sammenhæng stadig findes ved andre valg af intervaller.

![2D-diagram](../../../../../translated_images/da/2d-plot.c504786f439bd7eb.webp)

Histogrammer fungerer som standard godt til numeriske data. Hvad nu, hvis du vil se fordelinger efter tekstdata? 

## Undersøg fordelinger i datasættet ved hjælp af tekstdata 

Dette datasæt indeholder også gode oplysninger om fuglenes kategori, slægt, art og familie samt deres bevaringsstatus. Lad os se nærmere på oplysningerne om bevaringsstatus. Hvordan fordeler fuglene sig efter deres bevaringsstatus?

> ✅ I datasættet bruges flere forkortelser til at beskrive bevaringsstatus. Forkortelserne stammer fra [IUCN's rødlistekategorier](https://www.iucnredlist.org/), en organisation, der registrerer arters status.
> 
> - CR: Kritisk truet
> - EN: Truet
> - EX: Uddød
> - LC: Ikke truet
> - NT: Næsten truet
> - VU: Sårbar

Gruppér minimale vingefang efter bevaringsstatus ved at bruge fælles intervalgrænser. Et stablet histogram lægger antallene oven på hinanden; et overlejret histogram tegner gennemsigtige søjler oven på hinanden uden at lægge højderne sammen. Behold de oprindelige statuskoder, og tilknyt mærkater efter navn, ikke efter deres tilfældige rækkefølge.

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

![vingefang og bevaringsstatus samlet](../../../../../translated_images/da/wingspan-conservation-collation.4024e9aa6910866a.webp)

Undersættet med 193 arter indeholder LC=179, NT=10, VU=3 og EN=1. De rå tal afspejler hovedsageligt LC-gruppen; de beviser ikke, at vingefang forudsiger bevaringsstatus. Ældre billeder viser tidligere versioner; brug de fælles intervalmærkater og totaler fra den aktuelle kode.

## Tæthedsdiagrammer

Et **kernelbaseret tæthedsestimat (KDE)** tegner et glattet estimat af en numerisk fordeling. Den lodrette akse viser sandsynlighedstæthed, ikke et antal: arealet under en normaliseret kurve er 1. Dette har ikke noget at gøre med fuglebestandens tæthed, som ville kræve optællinger af individuelle fugle pr. arealenhed.

Brug `geom_density()` til at estimere fordelingen af det minimale vingefang:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![tæthedsdiagram](../../../../../translated_images/da/density-plot.675ccf865b76c690.webp)

Kurven opsummerer de samme observationer af minimalt vingefang som histogrammet, men dens højde kan ikke sammenlignes direkte med en søjles antal. Udglatning kan skjule struktur eller strække sig ud over gyldige målegrænser. Estimér nu fordelingen af den maksimale kropsmasse ud fra observationerne:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![kropsmassetæthed](../../../../../translated_images/da/bodymass-smooth.d31ce526d82b0a1f.webp)

Båndbredden **båndbredden** styrer udglatningen. En mindre `adjust` viser flere lokale variationer; en større værdi udglatter mere. Ingen af indstillingerne er automatisk mere nøjagtig:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![mindre udglattet kropsmasse](../../../../../translated_images/da/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Læs om de parametre, der er tilgængelige for denne type diagram, og eksperimentér!

Sammenlign kropsmassefordelinger efter biologisk orden. Kurven for hver gruppe har et areal på 1, så du sammenligner former snarere end gruppestørrelser. Behold en tabel med antal ved siden af diagrammet for at vise, hvor mange data hver kurve bygger på:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Kun grupper med mindst fem varierende observationer får en tæthedskurve. Denne undervisningsmæssige sikkerhedsforanstaltning undgår at tilpasse en glat kurve til en enkelt observation; den er ikke en statistisk garanti. Undersøg små grupper med punkter i stedet.
![kropsmasse pr. orden](../../../../../translated_images/da/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Udfordring

Find eksempler på histogrammer, der bruges inden for et andet fagområde. Hvilken måling vises, hvad tæller hvert interval, og hvordan påvirker intervalbredden fortællingen? Et mere komplekst diagram er ikke automatisk mere nyttigt.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Gennemgang og selvstudium

Du brugte `ggplot2` til at sammenligne numeriske fordelinger. Hvis du vil øve dig mere, kan du undersøge `geom_density_2d()`, som tegner konturlinjer for estimeret tæthed for to numeriske variabler. Læs [dokumentationen](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) og sammenlign konturerne med et spredningsdiagram over de samme observationer.

## Opgave

[Anvend dine færdigheder](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->