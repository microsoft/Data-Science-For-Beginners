# Visualisering av fordelinger

|![Sketchnote som oppsummerer fordelinger og histogrammer](../../../../../translated_images/no/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualisering av fordelinger – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

I forrige leksjon undersøkte du mistenkelige vingespennverdier og sammenlignet fuglekategorier etter lengde. Her skal du utforske hvordan målingene er fordelt på de oppførte artene. En mistenkelig verdi bør undersøkes; en utligger er ikke automatisk en feil.

## [Quiz før leksjonen](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Utforsk fugledatasettet

En annen måte å utforske data på er å se på fordelingen, altså hvordan dataene er organisert langs en akse. Du vil kanskje for eksempel undersøke den generelle fordelingen av maksimalt vingespenn eller maksimal kroppsmasse for fuglene i Minnesota i dette datasettet. 

Start R i katalogen for denne leksjonen med `ggplot2` allerede installert (se [veiledningen for oppsett og validering av R](../README.md)). Ta med alle fuglene i histogrammer over kroppsmasse: filteret som bare omfatter vingespenn fra leksjon 09, gjelder ikke for kroppsmasse.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Navn                         | Vitenskapelig navn         | Kategori              | Orden        | Familie   | Slekt       | Bevaringsstatus | Minste lengde | Største lengde | Minste kroppsmasse | Største kroppsmasse | Minste vingespenn | Største vingespenn |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Svartbukplystreand | Dendrocygna autumnalis | Ender/Gjess/Andefugler | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Brunplystreand       | Dendrocygna bicolor    | Ender/Gjess/Andefugler | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snøgås                   | Anser caerulescens     | Ender/Gjess/Andefugler | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross' gås                 | Anser rossii           | Ender/Gjess/Andefugler | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Tundragås  | Anser albifrons        | Ender/Gjess/Andefugler | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Generelt kan du raskt se hvordan dataene er fordelt ved å bruke et spredningsdiagram, slik vi gjorde i forrige leksjon:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![maksimal lengde per orden](../../../../../translated_images/no/max-length-per-order.e5b283d952c78c12.webp)

Hvert punkt representerer den maksimale lengden i centimeter for én art, gruppert etter biologisk orden. Bruk et histogram for å se hvor mange arter som faller innenfor hvert måleintervall.

## Arbeid med histogrammer

Et **histogram** deler tallverdier inn i intervaller som kalles **bøtter**, og teller deretter observasjonene i hvert intervall. I motsetning til et stolpediagram med navngitte kategorier følger den vannrette aksen en tallskala. I ggplot2 `geom_histogram()` tegnes disse stolpene. Her teller hver rad én art, ikke én enkelt fugl.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![fordeling for hele datasettet](../../../../../translated_images/no/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

De fleste artene i listen har en maksimal kroppsmasse under 2 000 g. Prøv 30 bøtter i stedet for 10 for å se flere detaljer. Valg av bøtter endrer visningen, ikke de underliggende observasjonene:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![fordeling med 30 bøtter](../../../../../translated_images/no/distribution-30bins.6a3921ea7a421bf7.webp)

Hele fordelingen er **høyreskjev**: de fleste observasjonene ligger i den lave enden, med en lang hale mot større masser. Velg et delsett for å studere mindre arter, men beskriv filteret tydelig, siden det nye diagrammet ikke lenger viser alle artene.

Filtrer dataene slik at du bare får med fugler med en maksimal kroppsmasse på mer enn 1 og mindre enn 60 gram, og vis 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![filtrert histogram](../../../../../translated_images/no/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Bruk for å gå tilbake til alle de 443 artene `data=birds` i stedet for `data=birds_filtered_1`. Bruk `aes(x=MaxBodyMass)` for å velge det samme målet.

Histogrammet kan også forbedres med farger og etiketter. Prøv dette:

Et **2D-histogram** deler to numeriske akser inn i rektangulære bøtter. Fargen på hvert rektangel viser hvor mange observasjoner som faller innenfor det aktuelle paret av intervaller. Sammenlign maksimal kroppsmasse i gram med maksimal lengde i centimeter:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Fargeskalaen viser antall arter, ikke styrken på en korrelasjon. Se hvor observasjonene samler seg, og undersøk deretter om en tilsynelatende sammenheng vedvarer når du endrer bøttevalgene.

![2D-diagram](../../../../../translated_images/no/2d-plot.c504786f439bd7eb.webp)

Histogrammer fungerer godt som standard for numeriske data. Hva om du vil se fordelinger basert på tekstdata? 

## Utforsk fordelinger i datasettet ved hjelp av tekstdata 

Dette datasettet inneholder også god informasjon om fuglekategori, slekt, art og familie, i tillegg til bevaringsstatus. La oss utforske informasjonen om bevaringsstatus. Hvordan er fuglene fordelt etter bevaringsstatus?

> ✅ I datasettet brukes flere forkortelser for å beskrive bevaringsstatus. Disse forkortelsene kommer fra [IUCNs rødlistekategorier](https://www.iucnredlist.org/), en organisasjon som registrerer artenes status.
> 
> - CR: Kritisk truet
> - EN: Sterkt truet
> - EX: Utdødd
> - LC: Livskraftig
> - NT: Nær truet
> - VU: Sårbar

Grupper minste vingespenn etter bevaringsstatus ved å bruke felles klassegrenser. Et stablet histogram legger antallene oppå hverandre; et overlagt histogram tegner gjennomsiktige stolper oppå hverandre uten å legge sammen høydene. Behold de opprinnelige statuskodene, og knytt etiketter til navn, ikke til den tilfeldige rekkefølgen deres.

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

![vingespenn og bevaringsstatus](../../../../../translated_images/no/wingspan-conservation-collation.4024e9aa6910866a.webp)

Delsettet med 193 arter inneholder LC=179, NT=10, VU=3 og EN=1. Råantallene gjenspeiler for det meste LC-gruppen; de beviser ikke at vingespenn forutsier bevaringsstatus. Historiske bilder viser eldre versjoner. Bruk klasseetikettene og totalene fra den gjeldende koden, som benytter felles klassegrenser.

## Tetthetsdiagrammer

Et **kjerntetthetsestimat (KDE)** tegner et glatt estimat av en numerisk fordeling. Den loddrette aksen viser sannsynlighetstetthet, ikke antall: arealet under en normalisert kurve er 1. Dette er ikke det samme som fuglebestandstetthet, som ville kreve antall enkeltfugler per arealenhet.

Bruk `geom_density()` for å estimere fordelingen av minste vingespenn:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![tetthetsdiagram](../../../../../translated_images/no/density-plot.675ccf865b76c690.webp)

Kurven oppsummerer de samme observasjonene av minste vingespenn som histogrammet, men høyden kan ikke sammenlignes direkte med en stolpe som viser antall. Glatting kan skjule strukturer eller strekke seg utenfor gyldige målegrenser. Estimer nå fordelingen av maksimal kroppsmasse basert på observasjonene:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![tetthet for kroppsmasse](../../../../../translated_images/no/bodymass-smooth.d31ce526d82b0a1f.webp)

Båndbredden **båndbredden** styrer utglattingen. En mindre `adjust` viser mer lokal variasjon; en større verdi gir mer utglatting. Ingen av innstillingene er automatisk mer nøyaktig:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![mindre utglattet kroppsmasse](../../../../../translated_images/no/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Les om parameterne som er tilgjengelige for denne typen diagram, og prøv deg fram!

Sammenlign fordelingen av kroppsmasse etter biologisk orden. Kurven for hver gruppe har areal 1, slik at du sammenligner former snarere enn gruppestørrelser. Ha en opptellingstabell ved siden av diagrammet for å vise hvor mye data som ligger til grunn for hver kurve:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Bare grupper med minst fem varierende observasjoner får en tetthetskurve. Dette undervisningsmessige grepet hindrer at det tilpasses en glatt kurve til én enkelt observasjon; det er ingen statistisk garanti. Undersøk små grupper med punkter i stedet.
![kroppsmasse per orden](../../../../../translated_images/no/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Utfordring

Finn eksempler på histogrammer fra et annet fagområde. Hvilket mål vises, hva teller hver bøtte, og hvordan påvirker bøttebredden fortellingen? Et mer komplisert diagram er ikke automatisk mer nyttig.

## [Quiz etter leksjonen](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Repetisjon og selvstudium

Du brukte `ggplot2` for å sammenligne numeriske fordelinger. For mer øving kan du utforske `geom_density_2d()`, som tegner konturlinjer for estimert tetthet for to numeriske variabler. Les [dokumentasjonen](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) og sammenlign konturene med et spredningsdiagram av de samme observasjonene.

## Oppgave

[Bruk ferdighetene dine](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->