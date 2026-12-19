# Vizualizacija distribucija

|![Sketchnote s pregledom distribucija i histograma](../../../../../translated_images/hr/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Vizualizacija distribucija – _Sketchnote autorice [@nitya](https://twitter.com/nitya)_ |

U prethodnoj ste lekciji istražili sumnjive vrijednosti raspona krila i usporedili kategorije ptica prema duljini. Ovdje ćete istražiti kako su mjerenja raspoređena među navedenim vrstama. Sumnjivu vrijednost treba istražiti; odstupajuća vrijednost nije automatski pogreška.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Istražite skup podataka o pticama

Podatke možete istražiti i tako da pogledate njihovu distribuciju, odnosno način na koji su raspoređeni duž neke osi. Možda, primjerice, želite saznati kakva je opća distribucija maksimalnog raspona krila ili maksimalne tjelesne mase ptica Minnesote u ovom skupu podataka. 

Pokrenite R u direktoriju ove lekcije pomoću `ggplot2` već instaliranog (pogledajte [vodič za postavljanje i provjeru R-a](../README.md)). Za histograme tjelesne mase zadržite sve ptice: filtar koji u lekciji 09 izdvaja samo ptice s podacima o rasponu krila ne primjenjuje se na masu.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Crnotrbušna zviždara | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Žutosmeđa zviždara       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snježna guska                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Rossova guska                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Velika bijeločela guska  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Općenito, raspodjelu podataka možete brzo pregledati pomoću dijagrama raspršenja, kao što smo učinili u prethodnoj lekciji:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![maksimalna duljina po redu](../../../../../translated_images/hr/max-length-per-order.e5b283d952c78c12.webp)

Svaka točka predstavlja maksimalnu duljinu jedne vrste u centimetrima, grupiranu prema biološkom redu. Da biste vidjeli koliko vrsta pripada pojedinom rasponu mjerenja, upotrijebite histogram.

## Rad s histogramima

A **histogram** dijeli numeričke vrijednosti na intervale koji se nazivaju **razredi**, a zatim broji opažanja u svakom intervalu. Za razliku od stupčastog grafikona s imenovanim kategorijama, njegova vodoravna os prati numeričku ljestvicu. U ggplot2 te stupce iscrtava `geom_histogram()` Ovdje svaki redak predstavlja jednu vrstu, a ne jednu pojedinačnu pticu.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribucija u cijelom skupu podataka](../../../../../translated_images/hr/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Većina navedenih vrsta ima maksimalnu tjelesnu masu manju od 2 000 g. Pokušajte upotrijebiti 30 razreda umjesto 10 da biste vidjeli više pojedinosti. Odabir razreda mijenja prikaz, a ne izvorna opažanja:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribucija s 30 razreda](../../../../../translated_images/hr/distribution-30bins.6a3921ea7a421bf7.webp)

Cjelokupna distribucija je **asimetrična udesno**: većina opažanja nalazi se pri nižim vrijednostima, a dugi rep proteže se prema većim masama. Da biste proučili manje vrste, odaberite podskup, ali jasno opišite filtar jer novi graf više ne prikazuje sve vrste.

Filtrirajte podatke tako da zadržite samo one ptice čija je maksimalna tjelesna masa veća od 1 i manja od 60 grama, a zatim prikažite 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![filtrirani histogram](../../../../../translated_images/hr/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Da biste se vratili na sve 443 vrste, upotrijebite `data=birds` umjesto `data=birds_filtered_1`. Zadržite `aes(x=MaxBodyMass)` kako biste odabrali isto mjerenje.

Možete isprobati i neka poboljšanja boja i oznaka histograma:

Dvodimenzionalni **histogram** dijeli dvije numeričke osi na pravokutne razrede. Boja svakog pravokutnika prikazuje broj opažanja u paru pripadajućih raspona. Usporedite maksimalnu tjelesnu masu u gramima s maksimalnom duljinom u centimetrima:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Ljestvica boja prikazuje broj vrsta, a ne jačinu korelacije. Pogledajte gdje se opažanja grupiraju, a zatim provjerite postoji li prividna povezanost i pri drukčijem odabiru razreda.

![dvodimenzionalni graf](../../../../../translated_images/hr/2d-plot.c504786f439bd7eb.webp)

Histogrami u pravilu dobro funkcioniraju s numeričkim podacima. Što ako distribucije želite prikazati prema tekstualnim podacima? 

## Istražite distribucije u skupu podataka pomoću tekstualnih podataka 

Ovaj skup podataka sadrži i korisne podatke o kategoriji ptice, njezinu rodu, vrsti i porodici te njezinu statusu očuvanosti. Istražimo te podatke o očuvanosti. Kakva je distribucija ptica prema njihovu statusu očuvanosti?

> ✅ U skupu podataka za opis statusa očuvanosti upotrebljava se nekoliko kratica. Te kratice potječu od organizacije [Kategorije Crvenog popisa IUCN-a](https://www.iucnredlist.org/), koja vodi popis statusa vrsta.
> 
> - CR: kritično ugrožena
> - EN: ugrožena
> - EX: izumrla
> - LC: najmanje zabrinjavajuća
> - NT: gotovo ugrožena
> - VU: ranjiva

Grupirajte minimalne raspone krila prema statusu očuvanosti uz zajedničke granice razreda. Naslagani histogram zbraja broj opažanja okomito; preklopljeni histogram prikazuje prozirne stupce jedan preko drugoga bez zbrajanja visina. Zadržite izvorne kodove statusa i pridružite oznake prema nazivu, a ne prema njihovu slučajnom redoslijedu.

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

![raspon krila i status očuvanosti](../../../../../translated_images/hr/wingspan-conservation-collation.4024e9aa6910866a.webp)

Podskup od 193 vrste sadrži LC=179, NT=10, VU=3 i EN=1. Sirovi brojevi uglavnom odražavaju skupinu LC; oni ne dokazuju da raspon krila predviđa status očuvanosti. Starije slike prikazuju ranije inačice; upotrijebite oznake i ukupne vrijednosti zajedničkih razreda u trenutačnom kodu.

## Grafovi gustoće

Procjena **gustoće s jezgrom ((KDE))** prikazuje glatku procjenu numeričke distribucije. Okomita os predstavlja gustoću vjerojatnosti, a ne broj opažanja: površina ispod normalizirane krivulje iznosi 1. To nije povezano s gustoćom populacije ptica, za koju bi bili potrebni brojevi pojedinačnih ptica po jedinici površine.

Upotrijebite `geom_density()` za procjenu distribucije minimalnog raspona krila:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![graf gustoće](../../../../../translated_images/hr/density-plot.675ccf865b76c690.webp)

Krivulja sažima ista opažanja minimalnog raspona krila kao histogram, no njezina visina nije izravno usporediva s visinom stupca koji prikazuje broj opažanja. Zaglađivanje može prikriti strukturu ili se protegnuti izvan valjanih granica mjerenja. Sada procijenite distribuciju maksimalne tjelesne mase na temelju opažanja:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![gustoća tjelesne mase](../../../../../translated_images/hr/bodymass-smooth.d31ce526d82b0a1f.webp)

Parametar **širina pojasa** upravlja zaglađivanjem. Manja vrijednost `adjust` otkriva više lokalnih varijacija; veća vrijednost daje jače zaglađivanje. Nijedna postavka nije automatski točnija:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![manje zaglađena tjelesna masa](../../../../../translated_images/hr/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Pročitajte o parametrima dostupnima za ovu vrstu grafa i eksperimentirajte!

Usporedite distribucije tjelesne mase prema biološkom redu. Krivulja svake skupine ima površinu 1 pa uspoređujete oblike, a ne veličine skupina. Uz graf prikažite i tablicu brojeva kako biste pokazali koliko podataka podupire svaku krivulju:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Krivulja gustoće prikazuje se samo za skupine s najmanje pet opažanja koja imaju različite vrijednosti. Ovim se pristupom u nastavne svrhe izbjegava prilagođavanje glatke krivulje jednom opažanju; to nije statističko jamstvo. Male skupine pregledajte pomoću točaka.
![tjelesna masa po redu](../../../../../translated_images/hr/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Izazov

Pronađite primjere histograma iz drugog područja. Koje je mjerenje prikazano, što broji svaki razred i kako širina razreda utječe na priču? Složeniji graf nije automatski korisniji.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Ponavljanje i samostalno učenje

Koristili ste `ggplot2` za usporedbu numeričkih distribucija. Za dodatnu vježbu istražite `geom_density_2d()`, koji iscrtava konturne linije procijenjene gustoće za dvije numeričke varijable. Pročitajte [dokumentaciju](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) i usporedite konture s dijagramom raspršenja istih opažanja.

## Zadatak

[Primijenite svoje vještine](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->