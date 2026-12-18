# Vizualizácia rozdelení

|![Sketchnote sumarizujúci rozdelenia a histogramy](../../../../../translated_images/sk/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Vizualizácia rozdelení – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

V predchádzajúcej lekcii ste skúmali podozrivé hodnoty rozpätia krídel a porovnávali kategórie vtákov podľa dĺžky. Tu preskúmate, ako sú merania rozdelené medzi uvedenými druhmi. Podozrivá hodnota si zaslúži preskúmanie; odľahlá hodnota nemusí byť automaticky chybou.

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Preskúmajte súbor údajov o vtákoch

Ďalším spôsobom, ako preskúmať údaje, je pozrieť sa na ich rozdelenie, teda na to, ako sú údaje usporiadané pozdĺž osi. Možno by ste napríklad chceli zistiť celkové rozdelenie maximálneho rozpätia krídel alebo maximálnej telesnej hmotnosti vtákov z Minnesoty v tomto súbore údajov. 

Spustite R v adresári tejto lekcie s `ggplot2` už nainštalovaným (pozrite si [príručku na nastavenie a overenie R](../README.md)). V histogramoch telesnej hmotnosti ponechajte všetky vtáky: filter z lekcie 09, ktorý ponechával iba údaje o rozpätí krídel, sa na hmotnosť nevzťahuje.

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

Vo všeobecnosti si môžete rýchlo pozrieť rozdelenie údajov pomocou bodového grafu, ako sme to urobili v predchádzajúcej lekcii:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![maximálna dĺžka podľa radu](../../../../../translated_images/sk/max-length-per-order.e5b283d952c78c12.webp)

Každý bod predstavuje maximálnu dĺžku jedného druhu v centimetroch, zoskupenú podľa biologického radu. Ak chcete zistiť, koľko druhov spadá do jednotlivých rozsahov merania, použite histogram.

## Práca s histogramami

A **histogram** rozdeľuje číselné hodnoty do intervalov nazývaných **triedy**, a potom spočíta pozorovania v každom intervale. Na rozdiel od stĺpcového grafu pomenovaných kategórií má jeho vodorovná os číselnú stupnicu. V ggplot2 tieto stĺpce vykresľuje `geom_histogram()` . Každý riadok tu počíta jeden druh, nie jedného vtáka.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![rozdelenie v celom súbore údajov](../../../../../translated_images/sk/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Väčšina uvedených druhov má maximálnu telesnú hmotnosť nižšiu ako 2 000 g. Skúste namiesto 10 použiť 30 tried, aby ste videli podrobnejší obraz. Voľba tried mení zobrazenie, nie podkladové pozorovania:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![rozdelenie-30-tried](../../../../../translated_images/sk/distribution-30bins.6a3921ea7a421bf7.webp)

Celkové rozdelenie je **zošikmené doprava**: väčšina pozorovaní je pri dolnom konci a smerom k vyšším hmotnostiam sa tiahne dlhý chvost. Ak chcete skúmať menšie druhy, vyberte podmnožinu – filter však jasne opíšte, pretože nový graf už nereprezentuje všetky druhy.

Filtrujte údaje tak, aby zostali iba vtáky s maximálnou telesnou hmotnosťou väčšou ako 1 a menšou ako 60 gramov, a zobrazte 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![filtrovaný histogram](../../../../../translated_images/sk/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Ak sa chcete vrátiť ku všetkým 443 druhom, použite `data=birds` namiesto `data=birds_filtered_1`. Na výber rovnakého merania použite `aes(x=MaxBodyMass)` .

Vyskúšajte tiež niekoľko pekných vylepšení farieb a označení histogramu:

Dvojrozmerný **histogram** rozdeľuje dve číselné osi na obdĺžnikové triedy. Farba každého obdĺžnika znázorňuje počet pozorovaní spadajúcich do daného páru rozsahov. Porovnajte maximálnu telesnú hmotnosť v gramoch s maximálnou dĺžkou v centimetroch:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Farebná stupnica znázorňuje počty druhov, nie silu korelácie. Preskúmajte, kde sa pozorovania zhlukujú, a potom overte, či zdanlivý vzťah pretrváva pri rôznych voľbách tried.

![2D graf](../../../../../translated_images/sk/2d-plot.c504786f439bd7eb.webp)

Histogramy zvyčajne dobre fungujú pri číselných údajoch. Čo ak chcete zobraziť rozdelenia podľa textových údajov? 

## Preskúmajte rozdelenia v súbore údajov pomocou textových údajov 

Tento súbor údajov obsahuje aj užitočné informácie o kategórii vtáka, jeho rode, druhu a čeľadi, ako aj o jeho stave ochrany. Pozrime sa bližšie na tieto informácie o ochrane. Ako sú vtáky rozdelené podľa stavu ochrany?

> ✅ V súbore údajov sa na opis stavu ochrany používa niekoľko skratiek. Tieto skratky pochádzajú z [kategórií Červeného zoznamu IUCN](https://www.iucnredlist.org/), organizácie, ktorá eviduje stav druhov.
> 
> - CR: kriticky ohrozený
> - EN: ohrozený
> - EX: vyhynutý
> - LC: najmenej znepokojujúci
> - NT: takmer ohrozený
> - VU: zraniteľný

Zoskupte minimálne rozpätia krídel podľa stavu ochrany a použite spoločné hranice tried. Skladaný histogram pridáva počty vertikálne; prekrytý histogram kreslí priehľadné stĺpce jeden cez druhý bez sčítania výšok. Ponechajte pôvodné kódy stavov a priraďte označenia podľa názvu, nie podľa ich náhodného poradia.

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

![rozpätie krídel a stav ochrany](../../../../../translated_images/sk/wingspan-conservation-collation.4024e9aa6910866a.webp)

Podmnožina 193 druhov obsahuje LC=179, NT=10, VU=3 a EN=1. Surové počty odrážajú najmä skupinu LC; nedokazujú, že rozpätie krídel predpovedá stav ochrany. Historické obrázky zobrazujú staršie verzie; použite označenia a súčty pre spoločné triedy v aktuálnom kóde.

## Grafy hustoty

Odhad **hustoty pomocou jadra (KDE)** vykresľuje vyhladený odhad rozdelenia číselnej veličiny. Zvislá os predstavuje hustotu pravdepodobnosti, nie počet: plocha pod normalizovanou krivkou je 1. Nesúvisí to s hustotou vtáčej populácie, na ktorej výpočet by boli potrebné počty jednotlivých vtákov na jednotku plochy.

Použite `geom_density()` na odhad rozdelenia minimálneho rozpätia krídel:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![graf hustoty](../../../../../translated_images/sk/density-plot.675ccf865b76c690.webp)

Krivka sumarizuje tie isté pozorovania minimálneho rozpätia krídel ako histogram, jej výška sa však nedá priamo porovnávať s výškou stĺpca vyjadrujúceho počet. Vyhladzovanie môže zakryť štruktúru alebo presahovať platné hranice merania. Teraz odhadnite rozdelenie maximálnej telesnej hmotnosti z jej pozorovaní:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![hustota telesnej hmotnosti](../../../../../translated_images/sk/bodymass-smooth.d31ce526d82b0a1f.webp)

Šírka **pásma** určuje mieru vyhladenia. Menšia hodnota `adjust` odhaľuje viac lokálnych odchýlok; väčšia hodnota krivku vyhladzuje viac. Ani jedno nastavenie nie je automaticky presnejšie:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![menej vyhladená telesná hmotnosť](../../../../../translated_images/sk/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Prečítajte si o dostupných parametroch tohto typu grafu a experimentujte!

Porovnajte rozdelenia telesnej hmotnosti podľa biologického radu. Krivka každej skupiny má plochu 1, takže porovnávate tvary, nie veľkosti skupín. Vedľa grafu ponechajte tabuľku počtov, aby bolo zrejmé, koľko údajov podkladá každú krivku:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Krivku hustoty dostanú iba skupiny s aspoň piatimi rôznymi pozorovaniami. Toto didaktické opatrenie bráni vykresleniu hladkej krivky na základe jediného pozorovania; nejde o štatistickú záruku. Malé skupiny skúmajte radšej pomocou bodov.
![telesná hmotnosť podľa radu](../../../../../translated_images/sk/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Výzva

Nájdite príklady použitia histogramov v inom odbore. Aká veličina je zobrazená, čo počíta každá trieda a ako šírka triedy ovplyvňuje interpretáciu? Zložitejší graf nemusí byť automaticky užitočnejší.

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Opakovanie a samoštúdium

Použili ste `ggplot2` na porovnávanie číselných rozdelení. Ďalšie cvičenie vám poskytne `geom_density_2d()`, ktorý vykresľuje vrstevnicové čiary odhadovanej hustoty pre dve číselné premenné. Prečítajte si [dokumentáciu](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) a porovnajte vrstevnice s bodovým grafom tých istých pozorovaní.

## Zadanie

[Uplatnite svoje zručnosti](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->