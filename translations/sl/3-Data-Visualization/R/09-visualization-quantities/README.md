# Vizualizacija količin

|![Sketchnote s povzetkom načinov vizualizacije količin](../../../../../translated_images/sl/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Vizualizacija količin – _Sketchnote avtorja [@nitya](https://twitter.com/nitya)_ |

V tej lekciji boste z R primerjali meritve in prešteli kategorije v naboru podatkov o vrstah ptic v Minnesoti. Vsaka od 443 vrstic opisuje vrsto, ne posamezne ptice ali popisa populacije. Raziskali boste tudi sumljive meritve, namesto da bi predpostavljali, da je pripravljen nabor podatkov brez napak.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Opazovanje razpona kril z ggplot2

Odlična knjižnica za ustvarjanje tako preprostih kot izpopolnjenih prikazov in grafov različnih vrst je [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Na splošno postopek prikazovanja podatkov s temi knjižnicami vključuje izbiro delov podatkovnega okvira, ki jih želite prikazati, izvedbo potrebnih pretvorb teh podatkov, določitev vrednosti osi x in y, izbiro vrste prikaza ter nato prikaz grafa.

`ggplot2` sledi [slovnici grafike](https://en.wikipedia.org/wiki/Ggplot2): načinu opisovanja grafikona kot podatkov, vizualnih preslikav in plasti. **estetska preslikava** poveže stolpec z vizualno lastnostjo, kot sta vodoravni položaj ali barva. **geometrija** določa oznake, ki jih je treba narisati, na primer točke, črte ali stolpce.

> ✅ Graf = podatki + estetika + geometrija
>
> - Podatki se nanašajo na nabor podatkov
> - Estetika označuje spremenljivke, ki jih želimo preučiti (spremenljivki x in y)
> - Geometrija se nanaša na vrsto grafa (črtni graf, stolpčni graf itd.)

Izberite najprimernejšo geometrijo (vrsto grafa) glede na svoje podatke in zgodbo, ki jo želite povedati z grafom. 

> - Za analizo trendov skozi čas: črtni graf
> - Za primerjavo vrednosti kategorij: stolpčni ali palični graf
> - Za prikaz razmerij med deli in celoto: tortni graf
> - Za prikaz porazdelitve številskih vrednosti: histogram ali škatlasti diagram
> - Za prikaz povezav med dvema meritvama: razsevni diagram

✅ Oglejte si tudi ta opisni [plonk listek](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) za ggplot2.

## Ustvarite črtni graf vrednosti razpona kril ptic

Odprite konzolo R, pri čemer naj bo imenik te lekcije delovni imenik, in uvozite nabor podatkov. Pred začetkom pripravite R z uporabo `ggplot2` in `dplyr` iz vira paketov, ki ga je odobrila vaša ustanova. Noben primer ne namešča paketov; oglejte si [navodila za preverjanje R](../README.md).
> Opomba: nabor podatkov je shranjen v korenu tega repozitorija v imeniku `/data` .

Uvozimo nabor podatkov in si oglejmo njegove prve vrstice. Funkcija R `head()` privzeto prikaže šest vrstic; spodnja tabela vsebuje izsek s petimi vrsticami.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Začetek podatkov vsebuje kombinacijo besedila in števil:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Prikažimo največje vrednosti razpona kril. Dolžine in razponi kril so izraženi v centimetrih (cm), masa telesa pa v gramih (g), spodaj pa bomo raziskali sumljive vrednosti.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Tukaj naložite že nameščeni paket `ggplot2` z uporabo `library("ggplot2")`. `ggplot()` določi nabor podatkov ter spremenljivki osi; `geom_line()` doda črto. Imena ptic niso časovna vrsta, zato je ta prvi črtni graf raziskovanje vrednosti, ne pa dokaz trenda.

![Črtni-graf-največjega-razpona-kril](../../../../../translated_images/sl/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Kaj takoj opazite? Zdi se, da je prisotna vsaj ena osamelna vrednost – to je res velik razpon kril! Razpon kril, večji od 2000 centimetrov, presega 20 metrov – ali po Minnesoti letajo pterodaktili? Raziščimo.

Meritve bi lahko razvrstili v Excelu in poiskali te nenavadne vrednosti. Tukaj jih še naprej raziskujte neposredno v grafu; ne popravljajte jih, ne da bi preverili vir in merske enote.

Dodajte oznake na os x, da prikažete, za katere ptice gre:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Kot določimo v `theme` pa oznaki osi x in y v `xlab()` in `ylab()` krajši `ggtitle()` doda ime grafu/graf.

![Izboljšani-črtni-graf-največjega-razpona-kril](../../../../../translated_images/sl/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Tudi če oznake zavrtimo za 45 stopinj, jih je preveč, da bi jih lahko prebrali. Poskusimo drugače: označimo samo osamelne vrednosti in oznake umestimo znotraj grafikona. Za več prostora za oznake lahko uporabite razsevni graf:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Kaj se dogaja? Uporabili ste funkcijo `geom_point()` za prikaz razsevnih točk. Z njo ste dodali oznake pticam, katerih `MaxWingspan > 500` in skrili oznake na osi x, da je graf manj natrpan. 

Kaj odkrijete?

![Razsevni-graf-največjega-razpona-kril](../../../../../translated_images/sl/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filtrirajte podatke

Beloglavi orel in prerijski sokol imata zabeležen nenavadno velik razpon kril. **Osamelna vrednost** je vrednost, ki je daleč od večine drugih vrednosti; lahko gre za neusklajenost merskih enot, napako pri beleženju ali resnično opažanje. Sam graf nam ne more povedati, za kaj gre. Ustvarite ločen podatkovni okvir z razponi kril pod 500 cm, da boste lahko primerjali preostale vrednosti:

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

Ustvarili smo ločen podatkovni okvir `birds_filtered` za ta prikaz razpona kril. Za štetje in druge meritve ohranite izvirne `birds` podatke: sumljiv razpon kril ne pomeni, da so kategorija ali masa ptice neveljavni. Pred popravljanjem ali odstranjevanjem opažanja preverite merske enote glede na vir.

![Izboljšani-razsevni-graf-največjega-razpona-kril](../../../../../translated_images/sl/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Zdaj, ko je preostale razpone kril lažje primerjati, se vrnite k celotnemu naboru podatkov in raziščite druga vprašanja.

Črtni in razsevni grafi lahko prikažejo podatke in njihove porazdelitve, vendar želimo razmisliti o vrednostih, ki so značilne za ta nabor podatkov. Ustvarite lahko vizualizacije za odgovore na naslednja vprašanja o količinah:

> - Koliko navedenih vrst spada v posamezno kategorijo ptic?
> - Koliko navedenih vrst ima posamezen zabeležen status ohranjenosti?
> - Koliko navedenih vrst spada v posamezen rod ali red (skupini biološke klasifikacije)?

## Raziščite stolpčne grafe

Stolpčni grafi so uporabni, kadar želite prikazati skupine podatkov. Raziščimo kategorije ptic v tem naboru podatkov in ugotovimo, katera je najpogostejša glede na število vrst.
Preštejmo vrste v izvirnem naboru podatkov. Dolžin, mas in razponov kril ne seštevajte skupaj: zaradi različnih merskih enot tak seštevek nima pomena.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Funkcija [dplyr `count()` funkcija](https://dplyr.tidyverse.org/reference/count.html) vrne eno vrstico za vsako kategorijo. `geom_col()` uporabi ta števila kot višine stolpcev. Njihova vsota je 443 vrst.

Imena kategorij so na vodoravni osi natlačena. Berljivejša lahko postanejo, ne da bi spremenili števila.

Ker je kategorij veliko, postavite njihove oznake na navpično os in uporabite vodoravne stolpce:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` prešteje vrstice za vsako kategorijo, funkcija `sort = TRUE` pa uredi števila od največjega do najmanjšega. Nastavitev ravni faktorja ohrani ta vrstni red kategorij v grafu. `coord_flip()` zamenja osi in ustvari vodoravne stolpce.

![dolžina kategorij](../../../../../translated_images/sl/category-length.7e34c296690e85d6.webp)

Račke/Gosi/kategorija vodnih ptic ima največ navedenih vrst: 45. To ne pomeni, da je v Minnesoti največ posameznih ptic iz te kategorije; nabor podatkov ne meri številčnosti. Poleg grafa vključite `birds_count` kot tabelo, da bodo bralci lahko razbrali točne vrednosti, ne da bi se zanašali na sliko.

✅ Preizkusite še kakšno drugo štetje v tem naboru podatkov. Vas kaj preseneti?

## Primerjava podatkov

Ustvarite lahko nove osi in preizkusite različne primerjave skupin podatkov. Primerjajte MaxLength ptic glede na njihovo kategorijo:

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

Izvirne podatke `birds` povzamemo glede na `Category`: največjo največjo dolžino in najmanjšo najmanjšo dolžino v vsaki kategoriji, v centimetrih. Ti skrajni vrednosti lahko pripadata različnima vrstama; ne predstavljata razpona dolžine ene same ptice.

![primerjava podatkov](../../../../../translated_images/sl/comparingdata.f486a450d61c7ca5.webp)

Primerjajte vrednosti s svojimi pričakovanji o teh pticah, vendar pred sprejetjem rezultata preverite tabelo. Graf, ki je videti verjeten, ni dokaz, da so osnovne meritve pravilne.

Z dodajanjem podatkov lahko ustvarite zanimivejše stolpčne grafe. V posamezni kategoriji ptic prikažimo skupaj najmanjšo in največjo dolžino:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![prekrivne vrednosti](../../../../../translated_images/sl/superimposed-values.5363f0705a1da416.webp)

Modri stolpec prikazuje največjo zabeleženo največjo dolžino v kategoriji, oranžni pa najmanjšo zabeleženo najmanjšo dolžino. Stolpca sta prekrita, ne sešteta. Te vrednosti navedite v tabeli in pojasnite barve, da bralcem ne bo treba ugibati, kaj pomenita stolpca.

## 🚀 Izziv

Ta nabor podatkov o pticah ponuja veliko informacij o različnih vrstah ptic v določenem ekosistemu. Poiščite na spletu še druge nabore podatkov o pticah. Vadite ustvarjanje grafov in diagramov o teh pticah ter odkrijte dejstva, ki jih še niste poznali.

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Ponovitev in samostojno učenje

Uporabili ste `ggplot2` za vizualizacijo količin. Za neobvezno vajo raziščite drugo knjižnico za vizualizacijo, na primer [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) ali [Plotly](https://github.com/plotly/plotly.R#readme), in primerjajte, kako prikaže iste podatke.

## Naloga

[Črtni, razsevni in stolpčni grafi](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->