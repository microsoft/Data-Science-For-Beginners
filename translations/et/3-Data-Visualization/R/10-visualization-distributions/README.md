# Jaotuste visualiseerimine

|![Sketšmärkmik, mis võtab kokku jaotused ja histogrammid](../../../../../translated_images/et/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Jaotuste visualiseerimine – _Sketšmärkmik: [@nitya](https://twitter.com/nitya)_ |

Eelmises õppetunnis uurisid kahtlasi tiivaulatuse väärtusi ja võrdlesid linnurühmi pikkuse järgi. Siin uurid, kuidas mõõtmistulemused loetletud liikide vahel jaotuvad. Kahtlane väärtus väärib uurimist, kuid hälbiv väärtus ei ole automaatselt viga.

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Tutvu lindude andmestikuga

Veel üks viis andmetesse süveneda on vaadata nende jaotust ehk seda, kuidas andmed paiknevad teljel. Näiteks võid soovida teada saada, kuidas jaotuvad Minnesota lindude maksimaalne tiivaulatus või maksimaalne kehamass. 

Käivita R selles õppetunni kataloogis, kus on `ggplot2` juba installitud (vaata [R-i seadistamise ja valideerimise juhendit](../README.md)). Kehamassi histogrammide puhul kasuta kõiki linde: 9. õppetunni ainult tiivaulatust hõlmav filter kehamassi puhul ei kehti.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Mustakõht-vilepart | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Kollakaspruun vilepart       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Lumihani                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Rossi hani                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Suur-laukhani  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Üldiselt saad andmete jaotust kiiresti uurida hajuvusdiagrammi abil, nagu tegime eelmises õppetunnis:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![maksimaalne pikkus seltside kaupa](../../../../../translated_images/et/max-length-per-order.e5b283d952c78c12.webp)

Iga punkt tähistab ühe liigi maksimaalset pikkust sentimeetrites, rühmitatuna bioloogilise seltsi järgi. Et näha, kui palju liike mõõtmise igasse vahemikku kuulub, kasuta histogrammi.

## Histogrammidega töötamine

Üks **histogramm** jagab arvväärtused intervallideks, mida nimetatakse **klassideks**, ning loendab seejärel igas intervallis olevad vaatlused. Erinevalt nimega kategooriate tulpdiagrammist järgib selle horisontaaltelg arvulist skaalat. ggplot2-s joonistab need tulbad `geom_histogram()` . Siin tähistab iga rida üht liiki, mitte üht üksikut lindu.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![jaotus kogu andmestikus](../../../../../translated_images/et/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Enamiku loetletud liikide maksimaalne kehamass on alla 2000 g. Peenema detailsuse nägemiseks proovi 10 asemel 30 klassi. Klasside valik muudab kujutist, mitte algseid vaatlusi:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![jaotus-30-klassiga](../../../../../translated_images/et/distribution-30bins.6a3921ea7a421bf7.webp)

Kogu jaotus on **paremale viltu**: — enamik vaatlusi paikneb väikeste väärtuste juures ja pikem saba ulatub suuremate massideni. Väiksemate liikide uurimiseks vali alamhulk, kuid kirjelda filtrit selgelt, sest uus diagramm ei esinda enam kõiki liike.

Filtreeri andmeid nii, et alles jääksid ainult need linnud, kelle maksimaalne kehamass on suurem kui 1 ja väiksem kui 60 grammi, ning kuva 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![filtreeritud histogramm](../../../../../translated_images/et/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Kõigi 443 liigi juurde naasmiseks kasuta `data=birds` selle asemel `data=birds_filtered_1`. Sama mõõtmise valimiseks kasuta `aes(x=MaxBodyMass)` .

Histogrammi juures tasub proovida ka mõningaid värvi- ja sildistamisvõimalusi:

Kahemõõtmeline **histogramm** jagab kaks arvulist telge ristkülikukujulisteks klassideks. Iga ristküliku värv näitab, kui palju vaatlusi jääb vastavasse vahemike paari. Võrdle maksimaalset kehamassi grammides maksimaalse pikkusega sentimeetrites:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Värviskaala näitab liikide arvu, mitte korrelatsiooni tugevust. Uuri, kuhu vaatlused koonduvad, ja seejärel kontrolli, kas näiline seos püsib ka klasside valikut muutes.

![2D-diagramm](../../../../../translated_images/et/2d-plot.c504786f439bd7eb.webp)

Arvandmete puhul töötavad histogrammid vaikimisi hästi. Aga kuidas näha jaotusi tekstiandmete põhjal? 

## Uuri tekstiandmete jaotusi andmestikus 

See andmestik sisaldab ka head teavet lindude kategooria, perekonna, liigi ja sugukonna ning looduskaitselise seisundi kohta. Süveneme sellesse looduskaitselisse teabesse. Milline on lindude jaotus looduskaitselise seisundi järgi?

> ✅ Andmestikus kasutatakse looduskaitselise seisundi kirjeldamiseks mitut lühendit. Need lühendid pärinevad organisatsiooni [IUCN ohustatud liikide punase nimestiku kategooriatest](https://www.iucnredlist.org/), mis kataloogib liikide seisundeid.
> 
> - CR: kriitilises seisundis
> - EN: ohustatud
> - EX: väljasurnud
> - LC: soodsas seisundis
> - NT: ohulähedane
> - VU: ohualdis

Rühmita minimaalsed tiivaulatused looduskaitselise seisundi järgi, kasutades kõigi rühmade jaoks samu klassipiire. Virnastatud histogramm liidab loendused vertikaalselt; ülekate joonistab läbipaistvad tulbad üksteise peale, kõrgusi liitmata. Säilita algsed seisundikoodid ja seo sildid nimetuste, mitte juhusliku järjestuse järgi.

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

![tiivaulatus ja looduskaitseline staatus](../../../../../translated_images/et/wingspan-conservation-collation.4024e9aa6910866a.webp)

193 liigist koosnev alamhulk sisaldab LC=179, NT=10, VU=3 ja EN=1. Toorloendused peegeldavad valdavalt LC-rühma; need ei tõesta, et tiivaulatus ennustab looduskaitselist seisundit. Ajaloolistel piltidel on varasemad versioonid; kasuta praeguse koodi ühiseid klassisilte ja kogusummasid.

## Tihedusdiagrammid

Tuumatiheduse hinnang ehk **tuumatiheduse hinnang (KDE)** joonistab arvulise jaotuse sujuva hinnangu. Vertikaaltelg näitab tõenäosustihedust, mitte loendust: normaliseeritud kõvera alune pindala on 1. See ei ole seotud lindude asustustihedusega, mille arvutamiseks oleks vaja üksiklindude arvu pindalaühiku kohta.

Kasuta `geom_density()` minimaalse tiivaulatuse jaotuse hindamiseks:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![tihedusdiagramm](../../../../../translated_images/et/density-plot.675ccf865b76c690.webp)

Kõver võtab kokku samad minimaalse tiivaulatuse vaatlused nagu histogramm, kuid selle kõrgus ei ole tulpade loendusega otseselt võrreldav. Silumine võib varjata struktuuri või ulatuda mõõtmise lubatud piiridest kaugemale. Hinda nüüd vaatluste põhjal maksimaalse kehamassi jaotust:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![kehamassi tihedus](../../../../../translated_images/et/bodymass-smooth.d31ce526d82b0a1f.webp)

Silumisparameeter ehk **ribalaius** määrab silumise tugevuse. Väiksem `adjust` toob esile rohkem kohalikku varieeruvust; suurem väärtus silub rohkem. Kumbki säte pole automaatselt täpsem:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![vähem silutud kehamass](../../../../../translated_images/et/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Loe selle diagrammitüübi saadaolevate parameetrite kohta ja katseta nendega!

Võrdle kehamassi jaotusi bioloogiliste seltside kaupa. Iga rühma kõvera alune pindala on 1, seega võrdled kujusid, mitte rühmade suurusi. Lisa diagrammi kõrvale loendustabel, mis näitab, kui palju andmeid iga kõverat toetab:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Tiheduskõver kuvatakse ainult rühmadele, milles on vähemalt viis erinevat vaatlust. See õpetlik piirang aitab vältida sujuva kõvera sobitamist ühele vaatlusele; see ei ole statistiline garantii. Väikseid rühmi uuri punktide abil.
![kehamass seltside kaupa](../../../../../translated_images/et/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Väljakutse

Leia näiteid histogrammide kasutamisest mõnes teises valdkonnas. Millist mõõtmist kujutatakse, mida iga klass loendab ja kuidas mõjutab klassi laius loo tõlgendamist? Keerukam diagramm ei ole automaatselt kasulikum.

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Kordamine ja iseseisev õppimine

Kasutasid `ggplot2` arvuliste jaotuste võrdlemiseks. Edasiseks harjutamiseks uuri `geom_density_2d()`, mis joonistab kahe arvulise tunnuse hinnangulise tiheduse samajooned. Loe [dokumentatsiooni](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) ja võrdle samade vaatluste samajooni hajuvusdiagrammiga.

## Ülesanne

[Rakenda oma oskusi](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->