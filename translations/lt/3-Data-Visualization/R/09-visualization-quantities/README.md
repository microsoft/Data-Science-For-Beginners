# Kiekių vizualizavimas

|![Pieštinis užrašas, apibendrinantis kiekių vizualizavimo būdus](../../../../../translated_images/lt/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Kiekių vizualizavimas – _Pieštinio užrašo autorius: [@nitya](https://twitter.com/nitya)_ |

Šioje pamokoje naudodami R palyginsite matavimus ir suskaičiuosite kategorijas Minesotos paukščių rūšių duomenų rinkinyje. Kiekviena iš 443 eilučių aprašo rūšį, o ne atskirą paukštį ar populiacijos tyrimą. Taip pat ištirsite įtartinus matavimus, užuot darę prielaidą, kad paruoštame duomenų rinkinyje nėra klaidų.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Sparnų mojų nagrinėjimas su ggplot2

Puiki biblioteka įvairių tipų paprastiems ir sudėtingiems grafikams bei diagramoms kurti yra [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Apskritai duomenų vaizdavimas šiomis bibliotekomis apima norimų nagrinėti duomenų lentelės dalių pasirinkimą, būtiną duomenų transformavimą, x ir y ašių reikšmių priskyrimą, grafiko tipo pasirinkimą ir jo pateikimą.

`ggplot2` remiasi [grafikos gramatika](https://en.wikipedia.org/wiki/Ggplot2): būdu aprašyti diagramą per duomenis, vaizdinius susiejimus ir sluoksnius. **Estetinis susiejimas** susieja stulpelį su vaizdine savybe, pavyzdžiui, horizontaliąja padėtimi ar spalva. **Geometrija** nurodo, kokius elementus braižyti, pavyzdžiui, taškus, linijas ar stulpelius.

> ✅ Grafikas = duomenys + estetika + geometrija
>
> - Duomenys reiškia duomenų rinkinį
> - Estetika nurodo tiriamuosius kintamuosius (x ir y kintamieji)
> - Geometrija nurodo grafiko tipą (linijinis grafikas, stulpelinė diagrama ir kt.)

Pasirinkite tinkamiausią geometriją (grafiko tipą) atsižvelgdami į savo duomenis ir tai, ką norite grafiku papasakoti. 

> - Laiko tendencijoms analizuoti: linijinis grafikas
> - Kategorijų reikšmėms palyginti: juostinė arba stulpelinė diagrama
> - Dalių santykiui su visuma parodyti: skritulinė diagrama
> - Skaitiniam skirstiniui parodyti: histograma arba stačiakampė diagrama
> - Dviejų matavimų ryšiui parodyti: sklaidos diagrama

✅ Taip pat galite peržiūrėti šią išsamią [atmintinę](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) apie ggplot2.

## Sukurkite linijinį paukščių sparnų mojų grafiką

Atverkite R konsolę, kaip darbinį katalogą pasirinkę šios pamokos katalogą, ir importuokite duomenų rinkinį. Prieš pradėdami paruoškite R naudodami `ggplot2` ir `dplyr` iš savo įstaigos patvirtinto paketų šaltinio. Pavyzdžiuose paketai nediegiami; žr. [R patikros instrukcijas](../README.md).
> Pastaba: duomenų rinkinys saugomas šios saugyklos šakniniame kataloge esančiame `/data` aplanke.

Importuokime duomenų rinkinį ir apžiūrėkime pirmąsias jo eilutes. R funkcija `head()` pagal numatytuosius nustatymus rodo šešias eilutes; toliau pateiktoje lentelėje yra penkių eilučių ištrauka.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Duomenų pradžioje yra ir teksto, ir skaičių:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Juodapilvė švilpiančioji antis | Dendrocygna autumnalis | Antys/Žąsys/Vandens paukščiai | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Rudoji švilpiančioji antis       | Dendrocygna bicolor    | Antys/Žąsys/Vandens paukščiai | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snieginė žąsis                   | Anser caerulescens     | Antys/Žąsys/Vandens paukščiai | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Roso žąsis                 | Anser rossii           | Antys/Žąsys/Vandens paukščiai | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Didžioji baltakaktė žąsis  | Anser albifrons        | Antys/Žąsys/Vandens paukščiai | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Pavaizduokime didžiausias sparnų mojų reikšmes. Ilgis ir sparnų mojis laikomi išmatuotais centimetrais (cm), o kūno masė – gramais (g); įtartinas reikšmes ištirsime toliau.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Čia įkeliate jau įdiegtą `ggplot2` paketą naudodami `library("ggplot2")`. `ggplot()` nurodo duomenų rinkinį ir ašių kintamuosius; `geom_line()` prideda liniją. Paukščių pavadinimai nėra laiko eilutė, todėl ši pirmoji linija skirta reikšmėms tyrinėti, o ne tendencijai įrodyti.

![MaxWingspan-lineplot](../../../../../translated_images/lt/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Ką pastebite iš karto? Panašu, kad yra bent viena išskirtis – išties didelis sparnų mojis! Didesnis nei 2000 centimetrų sparnų mojis viršija 20 metrų – ar po Minesotą skraido pterodaktiliai? Ištirkime.

Norėdami rasti šias neįprastas reikšmes, galėtumėte surikiuoti matavimus programoje Excel. Šiuo atveju toliau tyrinėkite juos tiesiogiai grafike; netaisykite jų nepatikrinę šaltinio ir matavimo vienetų.

Pridėkite x ašies žymas, kad matytumėte, apie kokius paukščius kalbama:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Kampą nurodome `theme` , o x ir y ašių pavadinimus nurodome atitinkamai `xlab()` ir `ylab()` . Funkcija `ggtitle()` suteikia pavadinimą diagramai/grafikui.

![MaxWingspan-lineplot-improved](../../../../../translated_images/lt/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Net ir pasukus žymas 45 laipsnių kampu, jų per daug, kad būtų galima perskaityti. Išbandykime kitą būdą: pažymėkime tik išskirtis ir įterpkime žymas į diagramą. Kad žymoms būtų daugiau vietos, galite naudoti sklaidos diagramą:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Kas čia vyksta? Naudojote `geom_point()` funkciją sklaidos taškams pavaizduoti. Taip pridėjote žymas paukščiams, kurių `MaxWingspan > 500` , ir paslėpėte x ašies žymas, kad grafikas būtų aiškesnis. 

Ką sužinote?

![MaxWingspan-scatterplot](../../../../../translated_images/lt/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filtruokite duomenis

Užregistruoti baltagalvio jūrinio erelio ir prerijų sakalo sparnų mojai yra neįprastai dideli. **Išskirtis** yra nuo daugumos kitų reikšmių smarkiai nutolusi reikšmė; ji gali rodyti matavimo vienetų neatitikimą, įrašymo klaidą arba tikrą stebėjimą. Vien iš diagramos negalime pasakyti, kuris paaiškinimas teisingas. Sukurkite atskirą duomenų lentelę su mažesniais nei 500 cm sparnų mojais, kad palygintumėte likusias reikšmes:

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

Sukūrėme atskirą duomenų lentelę `birds_filtered` šiai sparnų mojų iliustracijai. Išsaugokite pirminius `birds` duomenis skaičiavimams ir kitiems matavimams: įtartinas sparnų mojis nepaneigia paukščio kategorijos ar masės. Prieš taisydami ar pašalindami stebėjimą, patikrinkite matavimo vienetus šaltinyje.

![MaxWingspan-scatterplot-improved](../../../../../translated_images/lt/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Dabar, kai likusius sparnų mojų duomenis palyginti lengviau, grįžkite prie viso duomenų rinkinio ir nagrinėkite kitus klausimus.

Nors linijiniuose ir sklaidos grafikuose galima pateikti informaciją apie duomenų reikšmes ir jų skirstinius, norime apmąstyti pačiame duomenų rinkinyje esančias reikšmes. Galėtumėte sukurti vizualizacijas, padedančias atsakyti į šiuos kiekybinius klausimus:

> - Kiek išvardytų rūšių priklauso kiekvienai paukščių kategorijai?
> - Kiek išvardytų rūšių turi kiekvieną užregistruotą apsaugos būklę?
> - Kiek išvardytų rūšių priklauso kiekvienai genčiai ar būriui (biologinės klasifikacijos grupėms)?

## Nagrinėkite stulpelines diagramas

Stulpelinės diagramos praktiškos, kai reikia parodyti duomenų grupes. Panagrinėkime šio duomenų rinkinio paukščių kategorijas ir nustatykime, kurioje yra daugiausia rūšių.
Suskaičiuokime rūšis pirminiame duomenų rinkinyje. Nejunkite ilgių, masių ir sparnų mojų į vieną sudėtinę diagramą: skirtingų jų matavimo vienetų negalima prasmingai sudėti.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Paketo [dplyr `count()` funkcija](https://dplyr.tidyverse.org/reference/count.html) grąžina po vieną eilutę kiekvienai kategorijai. `geom_col()` naudoja šiuos skaičius kaip stulpelių aukščius. Jų suma lygi visoms 443 rūšims.

Kategorijų pavadinimai horizontaliojoje ašyje susigrūdę. Galime padaryti juos lengviau skaitomus nekeisdami skaičių.

Kadangi kategorijų daug, išdėstykite jų žymas vertikaliojoje ašyje ir naudokite horizontaliąsias juostas:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` suskaičiuoja kiekvienos kategorijos eilutes, o `sort = TRUE` surikiuoja skaičius nuo didžiausio iki mažiausio. Nustačius faktoriaus lygius, ši kategorijų tvarka išsaugoma diagramoje. `coord_flip()` sukeičia ašis, kad juostos būtų horizontalios.

![category-length](../../../../../translated_images/lt/category-length.7e34c296690e85d6.webp)

Kategorijoje „Antys/Žąsys/Vandens paukščiai“ yra daugiausia išvardytų rūšių: 45. Tai nereiškia, kad jai priklauso daugiausia atskirų paukščių Minesotoje; duomenų rinkinyje gausumas nematuojamas. Pateikite `birds_count` kaip lentelę šalia diagramos, kad skaitytojai galėtų sužinoti tikslias reikšmes nepasikliaudami vien vaizdu.

✅ Pabandykite šiame duomenų rinkinyje suskaičiuoti ir kitus dalykus. Ar kas nors jus nustebino?

## Duomenų palyginimas

Sukurdami naujas ašis galite įvairiai palyginti sugrupuotus duomenis. Pabandykite palyginti paukščių MaxLength pagal kategoriją:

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

Apibendriname pirminius `birds` duomenis pagal `Category`: kiekvienos kategorijos didžiausią maksimalų ir mažiausią minimalų ilgį centimetrais. Šios dvi kraštutinės reikšmės gali priklausyti skirtingoms rūšims; tai nėra vieno paukščio ilgio intervalas.

![duomenų palyginimas](../../../../../translated_images/lt/comparingdata.f486a450d61c7ca5.webp)

Palyginkite reikšmes su tuo, ko tikitės iš šių paukščių, tačiau prieš priimdami rezultatą patikrinkite lentelę. Įtikinamai atrodanti diagrama nėra įrodymas, kad pradiniai matavimai yra teisingi.

Galite sukurti įdomesnių stulpelinių diagramų vizualizacijų perdengdami duomenis. Perdengime minimalų ir maksimalų tam tikros paukščių kategorijos ilgį:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![perdengtos reikšmės](../../../../../translated_images/lt/superimposed-values.5363f0705a1da416.webp)

Mėlyna juosta rodo didžiausią kategorijoje užregistruotą maksimalų ilgį, o oranžinė – mažiausią minimalų ilgį. Jos yra perdengtos, o ne sudėtos. Pateikite šias reikšmes lentelėje ir paaiškinkite spalvas, kad skaitytojams nereikėtų patiems spėlioti, ką reiškia abi juostos.

## 🚀 Iššūkis

Šiame paukščių duomenų rinkinyje gausu informacijos apie įvairių rūšių paukščius konkrečioje ekosistemoje. Paieškokite internete kitų su paukščiais susijusių duomenų rinkinių. Pasipraktikuokite kurti šių paukščių diagramas ir grafikus, kad sužinotumėte naujų faktų.

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Apžvalga ir savarankiškas mokymasis

Naudojote `ggplot2` kiekiams vizualizuoti. Jei norite papildomai pasipraktikuoti, išbandykite kitą vizualizavimo biblioteką, pavyzdžiui, [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) arba [Plotly](https://github.com/plotly/plotly.R#readme), ir palyginkite, kaip ji pateikia tuos pačius duomenis.

## Užduotis

[Linijos, sklaidos diagramos ir stulpeliai](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->