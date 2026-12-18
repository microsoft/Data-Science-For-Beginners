# Koguste visualiseerimine

|![Sketšmärkme kokkuvõte koguste visualiseerimise viisidest](../../../../../translated_images/et/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Koguste visualiseerimine – _Sketšmärkme autor [@nitya](https://twitter.com/nitya)_ |

Selles õppetükis kasutad R-i, et võrrelda mõõtmisi ja loendada kategooriaid Minnesota linnuliikide andmestikus. Kõik 443 rida kirjeldavad liike, mitte üksikuid linde ega populatsiooniuuringu tulemusi. Uurid ka kahtlaseid mõõtmistulemusi, selle asemel et eeldada, et ettevalmistatud andmestik on vigadeta.

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Tiibade siruulatuse vaatlemine ggplot2 abil

Suurepärane teek eri tüüpi lihtsate ja keerukate jooniste ning diagrammide loomiseks on [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Üldjoontes hõlmab nende teekide abil andmete joonistamine soovitud andmeraami osade tuvastamist, vajalike teisenduste tegemist, x- ja y-telje väärtuste määramist, joonise tüübi valimist ning seejärel joonise kuvamist.

`ggplot2` järgib [graafika grammatikat](https://en.wikipedia.org/wiki/Ggplot2): viis kirjeldada diagrammi andmete, visuaalsete vastenduste ja kihtide kaudu. **Esteetiline vastendus** seob veeru visuaalse omadusega, näiteks horisontaalse asukoha või värviga. **Geomeetria** määrab joonistatavad märgid, näiteks punktid, jooned või tulbad.

> ✅ Joonis = andmed + esteetika + geomeetria
>
> - Andmed viitavad andmestikule
> - Esteetika näitab uuritavaid muutujaid (x- ja y-muutujad)
> - Geomeetria viitab joonise tüübile (joon-, tulpdiagramm jne)

Vali sobiv geomeetria (joonise tüübile) vastavalt oma andmetele ja loole, mida soovid joonise abil jutustada. 

> - Ajas toimuvate suundumuste analüüsimiseks: joondiagramm
> - Kategooriate väärtuste võrdlemiseks: tulp- või veerudiagramm
> - Osade tervikuga seoste näitamiseks: sektordiagramm
> - Arvulise jaotuse näitamiseks: histogramm või kastdiagramm
> - Kahe mõõtmise vaheliste seoste näitamiseks: hajuvusdiagramm

✅ Vaata ka seda kirjeldavat [spikrit](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) ggplot2 kohta.

## Loo lindude tiibade siruulatuse väärtustest joondiagramm

Ava R-i konsool nii, et selle õppetüki kataloog oleks töökataloog, ja impordi andmestik. Enne alustamist valmista R ette, kasutades `ggplot2` ja `dplyr` oma asutuse heakskiidetud paketiallikat. Ükski näide ei installi pakette; vaata [R-i valideerimisjuhiseid](../README.md).
> Märkus. Andmestik asub selle repositooriumi juurkataloogi `/data` kaustas.

Impordime andmestiku ja vaatame selle esimesi ridu. R-i `head()` kuvab vaikimisi kuus rida; allolev tabel on viierealine väljavõte.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Andmete alguses on nii teksti kui ka arve:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Mustkõht-vilepart | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Kollakaspruun vilepart       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Lumehani                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross'i hani                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Suur-laukhan  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Joonistame maksimaalse tiibade siruulatuse väärtused. Pikkusi ja tiibade siruulatust käsitletakse sentimeetrites (cm)ning kehamassi grammides (g), kahtlasi väärtusi uurime allpool.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Siin laadid juba installitud `ggplot2` paketi käsuga `library("ggplot2")`. `ggplot()` määrab andmestiku ja telgede muutujad; `geom_line()` lisab joone. Lindude nimed ei moodusta aegrida, seega on see esimene joonis väärtuste uurimiseks, mitte tõend suundumuse kohta.

![MaxWingspan-lineplot](../../../../../translated_images/et/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Mida kohe märkad? Näib, et vähemalt üks väärtus on erandlik – see on ikka päris suur tiibade siruulatus! Üle 2000 sentimeetri suurune tiibade siruulatus on üle 20 meetri – kas Minnesotas lendavad ringi pterodaktüülid? Uurime asja.

Võiksid need ebatavalised väärtused Excelis mõõtmisi sortides üles leida. Jätkame siin nende uurimist otse joonisel; ära paranda väärtusi enne, kui oled allika ja ühikud üle kontrollinud.

Lisa x-teljele sildid, et näha, milliste lindudega on tegu:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Määrame nurga käsuga `theme` ning x- ja y-telje sildid käskudega `xlab()` ja `ylab()` vastavalt. Käsk `ggtitle()` annab graafikule nime/joonis.

![MaxWingspan-lineplot-improved](../../../../../translated_images/et/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Isegi kui siltide pöördenurk on 45 kraadi, on neid lugemiseks liiga palju. Proovime teist lähenemist: märgistame ainult erandlikud väärtused ja paigutame sildid diagrammi sisse. Siltide jaoks ruumi tegemiseks saad kasutada hajuvusdiagrammi:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Mis siin toimub? Kasutasid funktsiooni `geom_point()` hajuvusdiagrammi punktide joonistamiseks. Nii lisasid sildid lindudele, kellel oli `MaxWingspan > 500` ning peitsid ka x-telje sildid, et joonis oleks selgem. 

Mida avastad?

![MaxWingspan-scatterplot](../../../../../translated_images/et/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filtreeri oma andmeid

Valgepea-merikotkal ja preeriapistrikul on kirjas ebatavaliselt suur tiibade siruulatus. **Erandlik väärtus** on väärtus, mis erineb enamikust teistest väärtustest; põhjuseks võib olla ühikute mittevastavus, üleskirjutusviga või tõeline vaatlustulemus. Ainult diagrammi põhjal ei saa öelda, milline neist. Loo eraldi andmeraam, kus tiibade siruulatus on alla 500 cm, et ülejäänud väärtusi võrrelda:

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

Lõime tiibade siruulatuse näite jaoks eraldi andmeraami `birds_filtered` . Jäta algne `birds` andmestik alles loenduste ja muude mõõtmiste jaoks: kahtlane tiibade siruulatus ei muuda linnu kategooriat ega kehamassi kehtetuks. Kontrolli ühikuid allika põhjal, enne kui vaatlust parandad või eemaldad.

![MaxWingspan-scatterplot-improved](../../../../../translated_images/et/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Nüüd, kui ülejäänud tiibade siruulatusi on lihtsam võrrelda, pöördu muude küsimuste uurimiseks tagasi täieliku andmestiku juurde.

Joondiagrammid ja hajuvusdiagrammid aitavad küll kuvada andmeväärtusi ja nende jaotusi, kuid soovime mõelda ka sellele, milliseid väärtusi see andmestik sisaldab. Kogustega seotud küsimustele vastamiseks võiksid koostada järgmised visualiseeringud:

> - Mitu loetletud liiki kuulub igasse linnukategooriasse?
> - Mitu loetletud liiki on iga registreeritud kaitsestaatusega?
> - Mitu loetletud liiki kuulub igasse perekonda või seltsi (bioloogilise klassifikatsiooni rühma)?

## Uuri tulpdiagramme

Tulpdiagrammid sobivad hästi andmerühmade kuvamiseks. Uurime selles andmestikus olevaid linnukategooriaid, et näha, milline neist on arvuliselt kõige levinum.
Loendame algses andmestikus liike. Ära liida kokku pikkusi, kehamasse ja tiibade siruulatusi: nende ühikuid ei saa mõttekalt kokku liita.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Paketi [dplyr `count()` funktsioon](https://dplyr.tidyverse.org/reference/count.html) tagastab iga kategooria kohta ühe rea. `geom_col()` kasutab neid loendusi tulpade kõrgustena. Nende summa on kõigi 443 liigi arv.

Kategooriate nimed ei mahu horisontaalteljele. Saame neid loetavamaks muuta loendusi muutmata.

Kuna kategooriaid on palju, paigutame nende sildid vertikaalteljele ja kasutame horisontaalseid tulpi:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` loendab iga kategooria read ja `sort = TRUE` järjestab loendused suurimast väikseimani. Faktoritasemete määramine säilitab selle kategooriate järjestuse diagrammil. `coord_flip()` vahetab telgede kohad, et moodustada horisontaalsed tulbad.

![category-length](../../../../../translated_images/et/category-length.7e34c296690e85d6.webp)

Pardiliste/haneliste/ja veelindude kategoorias on kõige rohkem loetletud liike: 45. See ei tähenda, et selles kategoorias oleks Minnesotas kõige rohkem üksikuid linde; andmestik ei mõõda arvukust. Lisa `birds_count` diagrammi kõrvale tabel, et lugejad saaksid täpsed väärtused teada ilma pilti usaldamata.

✅ Proovi selle andmestiku põhjal ka teisi loendusi. Kas miski üllatab sind?

## Andmete võrdlemine

Rühmitatud andmeid saad võrrelda eri telgi luues. Proovi võrrelda linnu MaxLength-väärtust selle kategooria alusel:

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

Koondame algse `birds` andmestiku `Category`: iga kategooria suurima pikkuse maksimumi ja väikseima pikkuse miinimumi sentimeetrites. Need kaks äärmusväärtust võivad pärineda eri liikidelt; need ei näita ühe linnu pikkusvahemikku.

![andmete võrdlemine](../../../../../translated_images/et/comparingdata.f486a450d61c7ca5.webp)

Võrdle väärtusi sellega, mida nende lindude kohta ootad, kuid kontrolli tulemust enne selle usaldamist tabelist. Usutavana näiv diagramm ei tõesta, et algsed mõõtmised on õiged.

Tulpdiagrammidest saab huvitavamaid visualiseeringuid luua andmeid üksteise peale asetades. Asetame linnukategooria kohta kõrvuti miinimum- ja maksimumpikkuse:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![Üksteise peale asetatud väärtused](../../../../../translated_images/et/superimposed-values.5363f0705a1da416.webp)

Sinine tulp näitab kategooria suurimat registreeritud maksimumpikkust; oranž näitab selle väikseimat registreeritud miinimumpikkust. Need tulbad on üksteise peal, mitte liidetud. Esita need väärtused tabelis ja selgita värve, et lugejad ei peaks ise arvama, mida tulbad tähendavad.

## 🚀 Väljakutse

See linnuandmestik pakub rohkelt teavet eri tüüpi lindude kohta konkreetses ökosüsteemis. Otsi internetist teisi lindudega seotud andmestikke. Harjuta nende lindude kohta diagrammide ja jooniste loomist ning avasta fakte, mida sa varem ei teadnud.

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Kordamine ja iseseisev õpe

Oled kasutanud `ggplot2` koguste visualiseerimiseks. Soovi korral tutvu harjutamiseks mõne teise visualiseerimisteegiga, näiteks [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) või [Plotly](https://github.com/plotly/plotly.R#readme), ja võrdle, kuidas see samu andmeid esitab.

## Ülesanne

[Jooned, hajuvusdiagrammid ja tulbad](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->