# Vizualizácia množstiev

|![Sketchnote sumarizujúci spôsoby vizualizácie množstiev](../../../../../translated_images/sk/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Vizualizácia množstiev – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

V tejto lekcii použijete R na porovnanie meraní a počítanie kategórií v súbore údajov o druhoch vtákov v Minnesote. Každý zo 443 riadkov opisuje druh, nie jednotlivého vtáka ani populačný prieskum. Preskúmate aj podozrivé merania namiesto toho, aby ste predpokladali, že pripravený súbor údajov neobsahuje chyby.

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Pozorovanie rozpätia krídel pomocou ggplot2

Výbornou knižnicou na vytváranie jednoduchých aj sofistikovaných grafov a diagramov rôznych druhov je [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Vo všeobecnosti proces vykresľovania údajov pomocou týchto knižníc zahŕňa určenie častí vášho dátového rámca, na ktoré sa chcete zamerať, vykonanie potrebných transformácií údajov, priradenie hodnôt k osi x a y, rozhodnutie o type grafu a následné vykreslenie grafu.

`ggplot2` sa riadi [Gramatikou grafiky](https://en.wikipedia.org/wiki/Ggplot2): spôsobom, ako opísať graf ako údaje, vizuálne mapovania a vrstvy. Mapovanie **estetických vlastností** prepája stĺpec s vizuálnou vlastnosťou, napríklad vodorovnou pozíciou alebo farbou. Prvok **geometria** určuje značky, ktoré sa majú vykresliť, napríklad body, čiary alebo stĺpce.

> ✅ Graf = údaje + estetické vlastnosti + geometria
>
> - Údaje predstavujú súbor údajov
> - Estetické vlastnosti označujú premenné, ktoré sa majú skúmať (premenné x a y)
> - Geometria označuje typ grafu (čiarový graf, stĺpcový graf atď.)

Vyberte najvhodnejšiu geometriu (typu grafu) podľa svojich údajov a príbehu, ktorý chcete prostredníctvom grafu vyrozprávať. 

> - Na analýzu trendov v čase: čiarový graf
> - Na porovnanie hodnôt kategórií: stĺpcový graf
> - Na znázornenie vzťahu častí k celku: koláčový graf
> - Na znázornenie rozdelenia číselných údajov: histogram alebo krabicový graf
> - Na znázornenie vzťahov medzi dvoma meraniami: bodový graf

✅ Môžete si tiež pozrieť tento prehľadný [ťahák](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) pre ggplot2.

## Vytvorte čiarový graf hodnôt rozpätia krídel vtákov

Otvorte konzolu R s adresárom tejto lekcie nastaveným ako pracovným adresárom a importujte súbor údajov. Pred začatím pripravte R pomocou `ggplot2` a `dplyr` z balíkového zdroja schváleného vašou inštitúciou. V žiadnom príklade sa neinštalujú balíky; pozrite si [pokyny na overenie R](../README.md).
> Poznámka: Súbor údajov sa nachádza v koreňovom adresári tohto repozitára, v priečinku `/data` .

Importujme súbor údajov a prezrime si jeho prvé riadky. Funkcia R `head()` predvolene zobrazuje šesť riadkov; tabuľka nižšie obsahuje výber piatich riadkov.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

V úvode údajov sa miešajú textové a číselné hodnoty:

|      | Názov                         | Vedecký názov         | Kategória              | Rad        | Čeľaď   | Rod       | Stav ochrany | Minimálna dĺžka | Maximálna dĺžka | Minimálna hmotnosť tela | Maximálna hmotnosť tela | Minimálne rozpätie krídel | Maximálne rozpätie krídel |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Kačica pískavá čiernohrdlá | Dendrocygna autumnalis | Kačice/Husi/Vodné vtáctvo | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Kačica pískavá plavá       | Dendrocygna bicolor    | Kačice/Husi/Vodné vtáctvo | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Hus snežná                   | Anser caerulescens     | Kačice/Husi/Vodné vtáctvo | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Hus Rossova                 | Anser rossii           | Kačice/Husi/Vodné vtáctvo | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Hus bieločelá  | Anser albifrons        | Kačice/Husi/Vodné vtáctvo | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Vykreslime hodnoty maximálneho rozpätia krídel. Dĺžky a rozpätia krídel sa uvádzajú v centimetroch (cm)a hmotnosť tela v gramoch (g), pričom podozrivé hodnoty preskúmame nižšie.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Tu načítate už nainštalovaný `ggplot2` balík pomocou `library("ggplot2")`. `ggplot()` určuje súbor údajov a premenné osí; `geom_line()` pridáva čiaru. Názvy vtákov netvoria časový rad, takže táto prvá čiara skúma hodnoty, ale nedokazuje trend.

![Čiarový graf maximálneho rozpätia krídel](../../../../../translated_images/sk/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Čo si všimnete ako prvé? Zdá sa, že je tu aspoň jedna odľahlá hodnota – rozpätie krídel je naozaj veľké! Rozpätie krídel väčšie ako 2 000 centimetrov je viac než 20 metrov – nekráčajú po Minnesote pterodaktyly? Preskúmajme to.

Tieto nezvyčajné hodnoty by ste mohli nájsť zoradením meraní v Exceli. Tu pokračujte v ich skúmaní priamo v grafe; neopravujte ich bez overenia zdroja a jednotiek.

Pridajte k osi x popisky, ktoré ukážu, o aké vtáky ide:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Uhol určujeme v `theme` a popisky osí x a y určujeme v `xlab()` a `ylab()` v uvedenom poradí. Funkcia `ggtitle()` pomenuje graf/graf.

![Vylepšený čiarový graf maximálneho rozpätia krídel](../../../../../translated_images/sk/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Aj keď sú popisky otočené o 45 stupňov, je ich priveľa na to, aby sa dali prečítať. Skúsme inú stratégiu: označme iba odľahlé hodnoty a umiestnime popisky dovnútra grafu. Na vytvorenie väčšieho priestoru pre popisky môžete použiť bodový graf:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Čo sa tu deje? Na vykreslenie bodov ste použili funkciu `geom_point()` . Pridali ste ňou popisky pre vtáky, ktorých `MaxWingspan > 500` a zároveň ste skryli popisky osi x, aby bol graf prehľadnejší. 

Čo ste zistili?

![Bodový graf maximálneho rozpätia krídel](../../../../../translated_images/sk/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filtrujte údaje

Orliak bielohlavý a sokol prériový majú nezvyčajne veľké zaznamenané rozpätia krídel. Odľahlá **hodnota** je hodnota výrazne vzdialená od väčšiny ostatných hodnôt; môže ísť o nezhodu jednotiek, chybu v zázname alebo skutočné pozorovanie. Samotný graf nám neprezradí, o ktorý prípad ide. Vytvorte samostatný dátový rámec s rozpätím krídel menším ako 500 cm, aby ste mohli porovnať zostávajúce hodnoty:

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

Vytvorili sme samostatný dátový rámec `birds_filtered` pre túto ukážku rozpätia krídel. Pôvodné údaje `birds` používajte na počítanie a ďalšie merania: podozrivé rozpätie krídel nespochybňuje kategóriu ani hmotnosť vtáka. Pred opravou alebo odstránením pozorovania overte jednotky podľa zdroja.

![Vylepšený bodový graf maximálneho rozpätia krídel](../../../../../translated_images/sk/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Keď sa teraz zostávajúce rozpätia krídel porovnávajú ľahšie, vráťte sa k úplnému súboru údajov a preskúmajte ďalšie otázky.

Čiarové a bodové grafy síce zobrazujú informácie o hodnotách údajov a ich rozdelení, no chceme sa zamyslieť nad hodnotami, ktoré sú vlastné tomuto súboru údajov. Mohli by ste vytvoriť vizualizácie, ktoré odpovedajú na tieto otázky o množstve:

> - Koľko uvedených druhov patrí do každej kategórie vtákov?
> - Koľko uvedených druhov má každý zaznamenaný stav ochrany?
> - Koľko uvedených druhov patrí do každého rodu alebo radu (skupín biologickej klasifikácie)?

## Preskúmajte stĺpcové grafy

Stĺpcové grafy sú praktické, keď potrebujete zobraziť zoskupenia údajov. Preskúmajme kategórie vtákov v tomto súbore údajov a zistime, ktorá je podľa počtu najbežnejšia.
Spočítajme druhy v pôvodnom súbore údajov. Nesčítavajte dĺžky, hmotnosti a rozpätia krídel: ich rôzne jednotky nemožno zmysluplne sčítať.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Funkcia [dplyr `count()` funkcia](https://dplyr.tidyverse.org/reference/count.html) vracia jeden riadok pre každú kategóriu. `geom_col()` používa tieto počty ako výšky stĺpcov. Ich súčet predstavuje všetkých 443 druhov.

Názvy kategórií sa na vodorovnej osi tlačia na seba. Môžeme ich zlepšiť čitateľnosť bez zmeny počtov.

Keďže kategórií je veľa, umiestnime ich popisky na zvislú os a použime vodorovné stĺpce:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` počíta riadky pre každú kategóriu a `sort = TRUE` zoraďuje počty od najväčšieho po najmenší. Nastavenie úrovní faktora zachová toto poradie kategórií v grafe. `coord_flip()` vymieňa osi, aby vznikli vodorovné stĺpce.

![dĺžky podľa kategórie](../../../../../translated_images/sk/category-length.7e34c296690e85d6.webp)

Kategória kačíc,/husí a/vodného vtáctva má najviac uvedených druhov: 45. To neznamená, že v Minnesote žije najviac jednotlivých vtákov z tejto kategórie; súbor údajov nemeria početnosť populácií. Pridajte `birds_count` ako tabuľku vedľa grafu, aby si čitatelia mohli overiť presné hodnoty bez toho, aby sa spoliehali na obrázok.

✅ Vyskúšajte počítať aj iné údaje z tohto súboru. Prekvapí vás niečo?

## Porovnávanie údajov

Môžete skúšať rôzne porovnania zoskupených údajov vytvorením nových osí. Skúste porovnať MaxLength jednotlivých vtákov podľa ich kategórie:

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

Pôvodné údaje sme zhrnuli `birds` podľa `Category`: najväčšia maximálna a najmenšia minimálna dĺžka v každej kategórii, v centimetroch. Tieto dva extrémy môžu patriť rôznym druhom; nepredstavujú rozsah dĺžky jedného vtáka.

![porovnávanie údajov](../../../../../translated_images/sk/comparingdata.f486a450d61c7ca5.webp)

Porovnajte hodnoty s tým, čo o týchto vtákoch očakávate, ale pred prijatím výsledku skontrolujte tabuľku. Graf, ktorý vyzerá vierohodne, nie je dôkazom správnosti pôvodných meraní.

Prekrytím údajov môžete vytvoriť zaujímavejšie stĺpcové grafy. Prekryme minimálnu a maximálnu dĺžku v danej kategórii vtákov:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![prekryté hodnoty](../../../../../translated_images/sk/superimposed-values.5363f0705a1da416.webp)

Modrý stĺpec znázorňuje najväčšiu zaznamenanú maximálnu dĺžku v kategórii; oranžový zobrazuje najmenšiu zaznamenanú minimálnu dĺžku. Stĺpce sú prekryté, nie sčítané. Uveďte tieto hodnoty v tabuľke a vysvetlite farby, aby čitatelia nemuseli hádať, čo tieto dva stĺpce znamenajú.

## 🚀 Výzva

Tento súbor údajov o vtákoch ponúka množstvo informácií o rôznych druhoch vtákov v konkrétnom ekosystéme. Pohľadajte na internete ďalšie súbory údajov zamerané na vtáky. Precvičte si tvorbu grafov a diagramov o týchto vtákoch a objavte skutočnosti, o ktorých ste nevedeli.

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Opakovanie a samoštúdium

Použili ste `ggplot2` na vizualizáciu množstiev. Ak si chcete precvičovať aj naďalej, preskúmajte inú knižnicu na vizualizáciu, napríklad [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) alebo [Plotly](https://github.com/plotly/plotly.R#readme), a porovnajte, ako zobrazuje tie isté údaje.

## Zadanie

[Čiary, bodové grafy a stĺpce](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->