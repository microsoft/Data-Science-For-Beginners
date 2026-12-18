# Az eloszlások ábrázolása

|![Az eloszlásokat és hisztogramokat összefoglaló sketchnote](../../../../../translated_images/hu/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Az eloszlások ábrázolása – _A sketchnote készítője: [@nitya](https://twitter.com/nitya)_ |

Az előző leckében gyanús szárnyfesztávolság-értékeket vizsgáltál, és a madárkategóriákat hosszúság szerint hasonlítottad össze. Itt azt vizsgálod meg, hogyan oszlanak el a mérések a felsorolt fajok között. Egy gyanús értéket érdemes megvizsgálni; a kiugró érték nem feltétlenül hiba.

## [Lecke előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Fedezd fel a madarakat tartalmazó adatkészletet

Az adatok mélyebb vizsgálatának egy másik módja az eloszlásuk megtekintése, vagyis annak vizsgálata, hogyan rendeződnek az adatok egy tengely mentén. Például szeretnéd megismerni a minnesotai madarak maximális szárnyfesztávolságának vagy maximális testtömegének általános eloszlását ebben az adatkészletben. 

Indítsd el az R-t ennek a leckének a könyvtárában úgy, hogy `ggplot2` már telepítve van (lásd az [R telepítési és ellenőrzési útmutatóját](../README.md)). A testtömeg-hisztogramoknál tartsd meg az összes madarat: a 09. lecke csak a szárnyfesztávolságra vonatkozó szűrője a testtömegre nem érvényes.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Név                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Általánosságban gyorsan áttekintheted az adatok eloszlását egy szórásdiagrammal, ahogyan az előző leckében tettük:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![maximális hosszúság rendenként](../../../../../translated_images/hu/max-length-per-order.e5b283d952c78c12.webp)

Minden pont egy faj maximális hosszúságát jelöli centiméterben, biológiai rend szerint csoportosítva. Ha azt szeretnéd látni, hány faj esik egy mérési tartományba, használj hisztogramot.

## Hisztogramok használata

Egy **hisztogram** a numerikus értékeket rekeszeknek nevezett intervallumokra osztja, és **rekeszeknek**, majd megszámolja az egyes intervallumokba eső megfigyeléseket. A megnevezett kategóriák oszlopdiagramjától eltérően a vízszintes tengelye numerikus skálát követ. A ggplot2-ben a `geom_histogram()` rajzolja meg ezeket az oszlopokat. Itt minden sor egy fajt számol, nem egy egyedet.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![a teljes adatkészlet eloszlása](../../../../../translated_images/hu/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

A felsorolt fajok többségének maximális testtömege 2000 g alatt van. Próbálj ki 10 helyett 30 rekeszt, hogy részletesebben lásd az eloszlást. A rekeszek megválasztása az ábrát módosítja, nem az alapul szolgáló megfigyeléseket:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![eloszlás 30 rekesszel](../../../../../translated_images/hu/distribution-30bins.6a3921ea7a421bf7.webp)

A teljes eloszlás **jobbra ferde,**: a legtöbb megfigyelés az alsó értéktartományban található, a nagyobb tömegek felé pedig hosszú farok húzódik. A kisebb fajok vizsgálatához válassz ki egy részhalmazt, de egyértelműen írd le a szűrőt, mert az új ábra már nem az összes fajt mutatja.

Szűrd az adatokat azokra a madarakra, amelyek maximális testtömege 1 grammnál nagyobb és 60 grammnál kisebb, majd jeleníts meg 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![szűrt hisztogram](../../../../../translated_images/hu/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Mind a 443 faj megjelenítéséhez használd a `data=birds` helyett `data=birds_filtered_1`. Tartsd meg a `aes(x=MaxBodyMass)` értéket ugyanannak a mérésnek a kiválasztásához.

A hisztogram színét és feliratait is továbbfejlesztheted:

Egy **2D-s hisztogram** a két numerikus tengelyt téglalap alakú rekeszekre osztja. Minden téglalap színe azt mutatja, hány megfigyelés esik az adott értéktartomány-párba. Hasonlítsd össze a maximális testtömeget grammban a maximális hosszúsággal centiméterben:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

A színskála fajok számát mutatja, nem a korreláció erősségét. Vizsgáld meg, hol sűrűsödnek a megfigyelések, majd ellenőrizd, hogy a látszólagos kapcsolat különböző rekeszbeállítások mellett is fennáll-e.

![2D-s ábra](../../../../../translated_images/hu/2d-plot.c504786f439bd7eb.webp)

A hisztogramok numerikus adatok esetén alapértelmezés szerint jól működnek. Mi a teendő, ha szöveges adatok szerinti eloszlásokat szeretnél látni? 

## Vizsgáld meg a szöveges adatok szerinti eloszlásokat az adatkészletben 

Az adatkészlet a madarak kategóriájáról, nemzetségéről, fajáról és családjáról, valamint természetvédelmi státuszáról is hasznos információkat tartalmaz. Nézzük meg közelebbről ezeket a természetvédelmi adatokat. Hogyan oszlanak meg a madarak a természetvédelmi státuszuk szerint?

> ✅ Az adatkészletben több rövidítés jelöli a természetvédelmi státuszt. Ezek a rövidítések az alábbi szervezet által használt kategóriákból származnak: [az IUCN Vörös Listájának kategóriái](https://www.iucnredlist.org/), amely a fajok státuszát tartja nyilván.
> 
> - CR: Súlyosan veszélyeztetett
> - EN: Veszélyeztetett
> - EX: Kihalt
> - LC: Nem fenyegetett
> - NT: Mérsékelten fenyegetett
> - VU: Sebezhető

Csoportosítsd a minimális szárnyfesztávolságokat természetvédelmi státusz szerint, közös rekeszhatárokat használva. A halmozott hisztogram függőlegesen adja össze a darabszámokat; az egymásra rajzolt átlátszó oszlopok magasságát viszont nem adja össze. Őrizd meg az eredeti státuszkódokat, a címkéket pedig név szerint rendeld hozzájuk, ne a véletlenszerű sorrendjük alapján.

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

![szárnyfesztávolság és természetvédelmi státusz összevetése](../../../../../translated_images/hu/wingspan-conservation-collation.4024e9aa6910866a.webp)

A 193 fajból álló részhalmazban LC=179, NT=10, VU=3 és EN=1. A nyers darabszámok többnyire az LC csoportot tükrözik; ezek nem bizonyítják, hogy a szárnyfesztávolság előre jelzi a természetvédelmi státuszt. A korábbi verziókról készült képernyőképek már elavultak; használd az aktuális kód közös rekeszcímkéit és összesítéseit.

## Sűrűségdiagramok

A **kernel-sűrűségbecslés ((KDE))** egy numerikus eloszlás simított becslését rajzolja meg. A függőleges tengely valószínűségi sűrűséget, nem darabszámot mutat: a normalizált görbe alatti terület 1. Ennek semmi köze a madárpopuláció sűrűségéhez, amelyhez az egységnyi területre jutó egyedek számát kellene ismerni.

Használd a `geom_density()` minimális szárnyfesztávolság eloszlásának becsléséhez:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![sűrűségdiagram](../../../../../translated_images/hu/density-plot.675ccf865b76c690.webp)

A görbe ugyanazokat a minimális szárnyfesztávolságra vonatkozó megfigyeléseket foglalja össze, mint a hisztogram, de a magassága nem hasonlítható közvetlenül egy oszlop darabszámához. A simítás elrejtheti az adatok szerkezetét, vagy túlnyúlhat a mérhető értékek érvényes tartományán. Most becsüld meg a maximális testtömeg eloszlását a megfigyelései alapján:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![testtömeg-sűrűség](../../../../../translated_images/hu/bodymass-smooth.d31ce526d82b0a1f.webp)

A **sávszélesség** szabályozza a simítást. A kisebb `adjust` érték több helyi változatosságot mutat meg; a nagyobb érték jobban simít. Egyik beállítás sem pontosabb automatikusan a másiknál:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![kevésbé simított testtömeg](../../../../../translated_images/hu/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Olvasd el az ilyen típusú diagramhoz rendelkezésre álló paraméterekről szóló leírást, és kísérletezz velük!

Hasonlítsd össze a testtömeg-eloszlásokat biológiai rend szerint. Minden csoport görbéje alatti terület 1, ezért az alakjukat, nem pedig a csoportok méretét hasonlítod össze. A görbéket alátámasztó adatmennyiség bemutatásához tegyél a diagram mellé egy darabszámokat tartalmazó táblázatot:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Sűrűséggörbe csak azokhoz a csoportokhoz készül, amelyekben legalább öt, egymástól különböző megfigyelés van. Ez az oktatási célú óvintézkedés elkerüli, hogy egyetlen megfigyelésre simított görbét illesszünk; statisztikai garanciát azonban nem jelent. A kis csoportokat inkább pontokkal vizsgáld.
![testtömeg rendenként](../../../../../translated_images/hu/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Kihívás

Keress példákat más területeken használt hisztogramokra. Milyen mérést ábrázolnak, mit számolnak az egyes rekeszek, és hogyan befolyásolja a rekesz szélessége az adatok értelmezését? Egy összetettebb diagram nem feltétlenül hasznosabb.

## [Lecke utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Ismétlés és önálló tanulás

A `ggplot2` numerikus eloszlások összehasonlítására használtad. További gyakorlásként fedezd fel a `geom_density_2d()`diagramot, amely két numerikus változó becsült sűrűségét szintvonalakkal ábrázolja. Olvasd el [a dokumentációt](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) és hasonlítsd össze a szintvonalakat ugyanazon megfigyelések szórásdiagramjával.

## Feladat

[Alkalmazd a készségeidet](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->