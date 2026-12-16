# Duomenų pasiskirstymo vaizdavimas

|![Sketchnote, apibendrinanti pasiskirstymus ir histogramas](../../../../../translated_images/lt/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Duomenų pasiskirstymo vaizdavimas – _Sketchnote autorius: [@nitya](https://twitter.com/nitya)_ |

Ankstesnėje pamokoje tyrėte įtartinas sparnų ilgio reikšmes ir lyginote paukščių kategorijas pagal ilgį. Čia nagrinėsite, kaip matavimai pasiskirstę tarp išvardytų rūšių. Įtartiną reikšmę verta ištirti, tačiau išskirtinė reikšmė nebūtinai yra klaida.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Tyrinėkite paukščių duomenų rinkinį

Kitas būdas gilintis į duomenis – nagrinėti jų pasiskirstymą, t. y. kaip duomenys išsidėstę pagal ašį. Pavyzdžiui, galbūt norėtumėte sužinoti, kaip šiame duomenų rinkinyje pasiskirstęs didžiausias Minesotos paukščių sparnų ilgis arba didžiausia kūno masė. 

Šios pamokos kataloge paleiskite R su `ggplot2` jau įdiegtu (žr. [R parengimo ir patikros vadovą](../README.md)). Kūno masės histogramoms palikite visus paukščius: 09 pamokos filtras, atrenkantis tik pagal sparnų ilgį, kūno masei netaikomas.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Juodpilvė medinė antis | Dendrocygna autumnalis | Antys/Žąsys/Vandens paukščiai | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Geltonoji medinė antis       | Dendrocygna bicolor    | Antys/Žąsys/Vandens paukščiai | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snieginė žąsis                   | Anser caerulescens     | Antys/Žąsys/Vandens paukščiai | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Roso žąsis                 | Anser rossii           | Antys/Žąsys/Vandens paukščiai | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Didžioji baltakaktė žąsis  | Anser albifrons        | Antys/Žąsys/Vandens paukščiai | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Apskritai duomenų pasiskirstymą galima greitai apžvelgti naudojant sklaidos diagramą, kaip darėme ankstesnėje pamokoje:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![didžiausias ilgis pagal būrį](../../../../../translated_images/lt/max-length-per-order.e5b283d952c78c12.webp)

Kiekvienas taškas žymi vienos rūšies didžiausią ilgį centimetrais, sugrupuotą pagal biologinį būrį. Norėdami pamatyti, kiek rūšių patenka į kiekvieną matavimo intervalą, naudokite histogramą.

## Darbas su histogramomis

A **histograma** skaitines reikšmes suskirsto į intervalus, vadinamus **intervalais**, ir suskaičiuoja stebėjimus kiekviename intervale. Skirtingai nuo stulpelinės diagramos, vaizduojančios įvardytas kategorijas, jos horizontaliojoje ašyje naudojama skaitinė skalė. ggplot2 šias juostas nubraižo naudodama `geom_histogram()` Šioje diagramoje kiekviena eilutė žymi vieną rūšį, o ne vieną atskirą paukštį.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![visų duomenų rinkinio duomenų pasiskirstymas](../../../../../translated_images/lt/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Daugumos išvardytų rūšių didžiausia kūno masė nesiekia 2 000 g. Pabandykite vietoj 10 naudoti 30 intervalų, kad pamatytumėte smulkesnes detales. Intervalų parinkimas keičia vaizdą, bet ne pačius stebėjimus:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![pasiskirstymas-30-intervalų](../../../../../translated_images/lt/distribution-30bins.6a3921ea7a421bf7.webp)

Visas pasiskirstymas yra **dešiniškai asimetriškas**: dauguma stebėjimų yra ties mažesnėmis reikšmėmis, o ilga uodega tęsiasi link didesnių masių. Norėdami nagrinėti mažesnes rūšis, pasirinkite duomenų poaibį, tačiau aiškiai aprašykite filtrą, nes naujoji diagrama nebeatspindi visų rūšių.

Filtruokite duomenis, kad liktų tik tie paukščiai, kurių didžiausia kūno masė yra didesnė nei 1 ir mažesnė nei 60 gramų, ir parodykite 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![filtruota histograma](../../../../../translated_images/lt/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Norėdami grįžti prie visų 443 rūšių, naudokite `data=birds` vietoj `data=birds_filtered_1`. Naudokite `aes(x=MaxBodyMass)` tam pačiam matavimui pasirinkti.

Histogramą taip pat galima patobulinti spalvomis ir žymomis:

Dvimatė **histograma** dvi skaitines ašis suskirsto į stačiakampius intervalus. Kiekvieno stačiakampio spalva rodo, kiek stebėjimų patenka į atitinkamą abiejų intervalų porą. Palyginkite didžiausią kūno masę gramais su didžiausiu ilgiu centimetrais:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Spalvų skalė rodo rūšių skaičių, o ne koreliacijos stiprumą. Pažiūrėkite, kur telkiasi stebėjimai, tada patikrinkite, ar tariamas ryšys išlieka pakeitus intervalų parinktis.

![2d diagrama](../../../../../translated_images/lt/2d-plot.c504786f439bd7eb.webp)

Pagal numatytąsias nuostatas histogramos puikiai tinka skaitiniams duomenims. O jei norite pamatyti tekstinių duomenų pasiskirstymą? 

## Tyrinėkite tekstinių duomenų pasiskirstymą duomenų rinkinyje 

Šiame duomenų rinkinyje taip pat pateikiama vertingos informacijos apie paukščių kategoriją, gentį, rūšį ir šeimą, taip pat apie jų apsaugos būklę. Panagrinėkime šią informaciją apie apsaugą. Kaip paukščiai pasiskirstę pagal apsaugos būklę?

> ✅ Duomenų rinkinyje apsaugos būklei apibūdinti naudojami keli trumpiniai. Jie paimti iš organizacijos [IUCN raudonojo sąrašo kategorijų](https://www.iucnredlist.org/), kuri registruoja rūšių būklę.
> 
> - CR: kritiškai nykstanti
> - EN: nykstanti
> - EX: išnykusi
> - LC: nekelianti susirūpinimo
> - NT: arti grėsmės
> - VU: pažeidžiama

Sugrupuokite mažiausią sparnų ilgį pagal apsaugos būklę ir naudokite bendras intervalų ribas. Sudėtinė histograma vertikaliai sudeda skaičius, o persidengiančioje histogramoje viena ant kitos piešiamos permatomos juostos, jų aukščių nesudedant. Palikite pradinius būklės kodus, o žymas susiekite pagal pavadinimą, ne pagal atsitiktinę jų tvarką.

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

![sparnų ilgio ir apsaugos būklės sugretinimas](../../../../../translated_images/lt/wingspan-conservation-collation.4024e9aa6910866a.webp)

193 rūšių poaibyje yra LC=179, NT=10, VU=3 ir EN=1. Neapdoroti skaičiai daugiausia atspindi LC grupę; jie neįrodo, kad sparnų ilgis leidžia numatyti apsaugos būklę. Istorinėse iliustracijose pateiktos ankstesnės versijos; naudokite dabartinio kodo bendrų intervalų žymas ir bendras sumas.

## Tankio diagramos

Branduolio **tankio įvertis ((KDE))** nubraižo glotnų skaitinio pasiskirstymo įvertį. Vertikalioji ašis rodo tikimybinį tankį, o ne skaičių: normalizuotos kreivės plotas lygus 1. Tai nesusiję su paukščių populiacijos tankiu, kuriam apskaičiuoti reikėtų atskirų paukščių skaičiaus ploto vienete.

Naudokite `geom_density()` mažiausio sparnų ilgio pasiskirstymui įvertinti:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![tankio diagrama](../../../../../translated_images/lt/density-plot.675ccf865b76c690.webp)

Kreivė apibendrina tuos pačius mažiausio sparnų ilgio stebėjimus kaip ir histograma, tačiau jos aukščio negalima tiesiogiai lyginti su stulpelio skaičiumi. Glodinimas gali paslėpti struktūrą arba tęstis už galimų matavimo ribų. Dabar įvertinkite didžiausios kūno masės pasiskirstymą pagal jos stebėjimus:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![kūno masės tankis](../../../../../translated_images/lt/bodymass-smooth.d31ce526d82b0a1f.webp)

Glodinimo **juostos plotis** valdo glodinimą. Mažesnė reikšmė `adjust` atskleidžia daugiau vietinių svyravimų, o didesnė reikšmė glodina labiau. Nė viena parinktis savaime nėra tikslesnė:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![mažiau glodinta kūno masė](../../../../../translated_images/lt/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Perskaitykite apie šio tipo diagramai galimus parametrus ir paeksperimentuokite!

Palyginkite kūno masės pasiskirstymą pagal biologinį būrį. Kiekvienos grupės kreivės plotas lygus 1, todėl lyginate jų formas, o ne grupių dydžius. Greta diagramos pateikite stebėjimų skaičių lentelę, kad būtų aišku, kiek duomenų pagrindžia kiekvieną kreivę:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Tankio kreivė braižoma tik toms grupėms, kuriose yra bent penki skirtingi stebėjimai. Ši mokomoji apsaugos priemonė neleidžia pritaikyti glotnios kreivės vienam stebėjimui; tai nėra statistinė garantija. Mažas grupes nagrinėkite naudodami taškus.
![kūno masė pagal būrį](../../../../../translated_images/lt/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Iššūkis

Raskite histogramos taikymo pavyzdžių kitoje srityje. Koks matavimas vaizduojamas, ką skaičiuoja kiekvienas intervalas ir kaip intervalo plotis keičia pasakojimą? Sudėtingesnė diagrama nebūtinai naudingesnė.

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Apžvalga ir savarankiškas mokymasis

Naudojote `ggplot2` skaitinių pasiskirstymų palyginimui. Norėdami pasipraktikuoti, panagrinėkite `geom_density_2d()`, kuri dviejų skaitinių kintamųjų įvertintą tankį vaizduoja izolinijomis. Perskaitykite [dokumentaciją](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) ir palyginkite izolinijas su tų pačių stebėjimų sklaidos diagrama.

## Užduotis

[Pritaikykite savo įgūdžius](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->