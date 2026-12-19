# Vizualizacija porazdelitev

|![Sketchnote s povzetkom porazdelitev in histogramov](../../../../../translated_images/sl/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Vizualizacija porazdelitev – _Sketchnote avtorja [@nitya](https://twitter.com/nitya)_ |

V prejšnji lekciji ste raziskali sumljive vrednosti razpona kril in primerjali kategorije ptic glede na dolžino. Tukaj boste raziskali porazdelitev meritev pri navedenih vrstah. Sumljiva vrednost si zasluži preverjanje; osamelec ni samodejno napaka.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Raziščite nabor podatkov o pticah

Podatke lahko podrobneje raziščete tudi tako, da pogledate njihovo porazdelitev oziroma to, kako so razporejeni vzdolž osi. Morda bi na primer želeli izvedeti, kakšna je splošna porazdelitev največjega razpona kril ali največje telesne mase ptic v Minnesoti v tem naboru podatkov. 

V tej lekciji zaženite R v imeniku lekcije z ukazom `ggplot2` že nameščeno (oglejte si [vodnik za nastavitev in preverjanje R](../README.md)). Za histograme telesne mase uporabite vse ptice: filter samo za razpon kril iz lekcije 09 ne velja za telesno maso.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Ime                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Na splošno si lahko hitro ogledate porazdelitev podatkov z razsevnim grafikonom, kot smo to storili v prejšnji lekciji:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![največja dolžina po redu](../../../../../translated_images/sl/max-length-per-order.e5b283d952c78c12.webp)

Vsaka točka predstavlja največjo dolžino ene vrste v centimetrih, razvrščeno po biološkem redu. Če želite videti, koliko vrst spada v posamezen razpon meritve, uporabite histogram.

## Delo s histogrami

A **histogram** razdeli številske vrednosti na intervale, imenovane **razredi**, in nato prešteje opazovanja v vsakem intervalu. Za razliko od stolpčnega grafikona z imenovanimi kategorijami njegova vodoravna os sledi številskemu merilu. V ggplot2 te stolpce nariše `geom_histogram()` . Vsaka vrstica tukaj predstavlja eno vrsto, ne posamezne ptice.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![porazdelitev v celotnem naboru podatkov](../../../../../translated_images/sl/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Večina navedenih vrst ima največjo telesno maso pod 2.000 g. Poskusite namesto 10 uporabiti 30 razredov, da si ogledate podrobnejši prikaz. Izbira razredov spremeni prikaz, ne pa osnovnih opazovanj:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![porazdelitev z 30 razredi](../../../../../translated_images/sl/distribution-30bins.6a3921ea7a421bf7.webp)

Celotna porazdelitev je **desno asimetrična**: večina opazovanj je pri nizkih vrednostih, z dolgim repom proti večjim masam. Če želite preučiti manjše vrste, izberite podmnožico, vendar jasno opišite filter, saj novi graf ne predstavlja več vseh vrst.

Filtrirajte podatke tako, da obdržite samo ptice z največjo telesno maso, večjo od 1 in manjšo od 60 gramov, ter prikažite 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![filtrirani histogram](../../../../../translated_images/sl/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Če se želite vrniti na vseh 443 vrst, uporabite `data=birds` namesto `data=birds_filtered_1`. Uporabite `aes(x=MaxBodyMass)` za izbiro iste meritve.

Histogramu lahko dodate tudi nekaj lepih barvnih in označevalnih izboljšav:

A **2D-histogram** razdeli dve številski osi na pravokotne razrede. Barva vsakega pravokotnika prikazuje število opazovanj v ustreznem paru razponov. Primerjajte največjo telesno maso v gramih z največjo dolžino v centimetrih:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Barvna lestvica prikazuje število vrst, ne pa jakosti korelacije. Oglejte si, kje se opazovanja kopičijo, nato pa preverite, ali se navidezna povezava ohrani pri različnih izbirah razredov.

![graf 2D](../../../../../translated_images/sl/2d-plot.c504786f439bd7eb.webp)

Histogrami se privzeto dobro obnesejo pri številskih podatkih. Kaj pa, če želite videti porazdelitve glede na besedilne podatke? 

## Raziščite porazdelitve v naboru podatkov z besedilnimi podatki 

Ta nabor podatkov vsebuje tudi koristne podatke o kategoriji ptic, njenem rodu, vrsti in družini ter o njenem naravovarstvenem statusu. Podrobneje si oglejmo te naravovarstvene podatke. Kakšna je porazdelitev ptic glede na njihov naravovarstveni status?

> ✅ V naboru podatkov je za opis naravovarstvenega statusa uporabljenih več kratic. Te kratice izvirajo iz [kategorij Rdečega seznama IUCN](https://www.iucnredlist.org/), organizacije, ki katalogizira status vrst.
> 
> - CR: kritično ogrožena
> - EN: ogrožena
> - EX: izumrla
> - LC: najmanj zaskrbljujoča
> - NT: skoraj ogrožena
> - VU: ranljiva

Združite najmanjše razpone kril po naravovarstvenem statusu in uporabite skupne meje razredov. Naloženi histogram navpično sešteva števila; prekrivni histogram riše prosojne stolpce enega čez drugega, ne da bi se njihove višine seštevale. Ohranite izvirne kode statusov in oznake določite po imenih, ne glede na njihov naključni vrstni red.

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

![združitev razpona kril in naravovarstvenega statusa](../../../../../translated_images/sl/wingspan-conservation-collation.4024e9aa6910866a.webp)

Podmnožica 193 vrst vsebuje LC=179, NT=10, VU=3 in EN=1. Surova števila večinoma odražajo skupino LC; ne dokazujejo, da razpon kril napoveduje naravovarstveni status. Zgodovinske slike prikazujejo starejše različice; uporabite oznake in skupne vsote za skupne razrede v trenutni kodi.

## Grafi gostote

A **ocena gostote z jedrom (KDE)** nariše gladko oceno številske porazdelitve. Navpična os prikazuje verjetnostno gostoto, ne števila: ploščina pod normalizirano krivuljo je 1. To ni povezano z gostoto populacije ptic, za katero bi potrebovali število posameznih ptic na enoto površine.

Uporabite `geom_density()` za oceno porazdelitve najmanjšega razpona kril:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![graf gostote](../../../../../translated_images/sl/density-plot.675ccf865b76c690.webp)

Krivulja povzema ista opazovanja najmanjšega razpona kril kot histogram, vendar njene višine ni mogoče neposredno primerjati s stolpcem, ki prikazuje število. Glajenje lahko skrije strukturo ali sega prek veljavnih meja meritev. Zdaj ocenite porazdelitev največje telesne mase na podlagi opazovanj:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![gostota telesne mase](../../../../../translated_images/sl/bodymass-smooth.d31ce526d82b0a1f.webp)

Širina pasu **širina pasu** uravnava glajenje. Manjša vrednost `adjust` razkrije več lokalnih sprememb; večja vrednost bolj zgladi krivuljo. Nobena nastavitev ni samodejno natančnejša:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![manj zglajena telesna masa](../../../../../translated_images/sl/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Preberite več o razpoložljivih parametrih te vrste grafa in eksperimentirajte!

Primerjajte porazdelitve telesne mase po biološkem redu. Ploščina krivulje vsake skupine je 1, zato primerjate oblike, ne velikosti skupin. Ob grafu imejte tudi tabelo števil, ki pokaže, koliko podatkov podpira posamezno krivuljo:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Krivuljo gostote dobijo samo skupine z vsaj petimi različnimi opazovanji. Ta učni pristop preprečuje prileganje gladke krivulje enemu samemu opazovanju; ni pa statistično zagotovilo. Majhne skupine raje preglejte s točkami.
![telesna masa po redu](../../../../../translated_images/sl/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Izziv

Poiščite primere uporabe histogramov na drugem področju. Katera meritev je prikazana, kaj šteje posamezni razred in kako širina razreda vpliva na zgodbo? Kompleksnejši graf ni samodejno uporabnejši.

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Ponovitev in samostojno učenje

Uporabili ste `ggplot2` za primerjavo številskih porazdelitev. Za dodatno vajo raziščite `geom_density_2d()`, ki nariše izolinije ocenjene gostote za dve številski spremenljivki. Preberite [dokumentacijo](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) in primerjajte izolinije z razsevnim grafikonom istih opazovanj.

## Naloga

[Uporabite svoje znanje](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->