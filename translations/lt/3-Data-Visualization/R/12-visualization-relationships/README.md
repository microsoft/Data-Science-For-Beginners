# Santykių vizualizavimas: visas About Honey 🍯

|![ Sketchnpastaba, autorius [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/lt/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Santykių vizualizavimas – _Sketchnote autorius [@nitya](https://twitter.com/nitya)_ |

Tęsdami pavyzdžius, susijusius su gamta, nagrinėkite ryšius tarp medaus gamybos, bičių šeimų skaičiaus, vienos šeimos derlingumo ir kainos, naudodami duomenų rinkinį, sudarytą remiantis [Jungtinių Valstijų žemės ūkio departamentu](https://www.nass.usda.gov/About_NASS/index.php). Eilutėse aprašomos valstijos ir metai, o ne medaus rūšys.

Duomenų rinkinyje yra 626 ataskaitiniai valstijų/ir metų stebėjimai iš 1998–2012 m. Stulpeliuose pateikiami bičių šeimų skaičiai, vienos šeimos derlingumas, visa produkcija, atsargos, kaina už svarą ir produkcijos vertė. Ne kiekviena valstija pateikiama kiekvienais metais.

Galite nagrinėti, kaip produkcija ir kaina kinta vienoje valstijoje, arba palyginti vienos šeimos derlingumą skirtingose valstijose. Šis laikotarpis sutampa su pranešimais apie [bičių šeimų nykimo sutrikimą](https://npic.orst.edu/envir/ccd.html), tačiau šiame duomenų rinkinyje nėra tiesioginių duomenų apie šį sutrikimą, ligas ar atskirų bičių sveikatą.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Naudokite ggplot2 funkcijas `geom_point()` ir `geom_line()` tyrinėkite [statistinius ryšius](https://ggplot2.tidyverse.org/). Pradėkite nuo pavienių stebėjimų, o tada aiškiai apibendrinkite reikšmes, kurių reikia metinei linijai nubraižyti.

## Sklaidos diagramos

Sklaidos diagrama parodykite, kaip bėgant metams keitėsi medaus kaina kiekvienoje valstijoje. ggplot2, naudodama `ggplot` ir `geom_point`, patogiai sugrupuoja valstijų duomenis ir pateikia tiek kategorinių, tiek skaitinių duomenų taškus. 

Pradėkime nuo duomenų importavimo:

Šioje pamokoje paleiskite R iš šio katalogo, kuriame `ggplot2` jau įdiegta; žr. [R parengimo ir patikros vadovą](../README.md). 626 stebėjimai apima 44 ataskaitines valstijas 1998–2012 m., tačiau duomenų aprėptis skirtingais metais nevienoda. Produkcija matuojama svarais, derlingumas – svarais vienai bičių šeimai, o kainos – nominaliaisiais JAV doleriais už svarą (neatsižvelgiant į infliaciją). Šis istorinis duomenų rinkinys neleidžia nustatyti bičių sveikatos pokyčių priežasčių ar apibūdinti dabartinės padėties.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Pastebite, kad medaus duomenyse yra keletas įdomių stulpelių, įskaitant metus ir kainą už svarą. Panagrinėkime šiuos duomenis, suskirstytus pagal JAV valstiją:

| valstija | bičių šeimų skaičius | derlingumas vienai šeimai | visa produkcija | atsargos   | kaina už svarą | produkcijos vertė | metai |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Sukurkite paprastą sklaidos diagramą, kad parodytumėte ryšį tarp medaus kainos už svarą ir jo kilmės JAV valstijos. Padarykite `y` ašį pakankamai aukštą, kad joje tilptų visos valstijos:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![1 sklaidos diagrama](../../../../../translated_images/lt/scatter1.86b8900674d88b26.webp)

Dabar susiekite metus su tolygia spalvų skale, kad būtų matyti, kada užfiksuotas kiekvienas stebėjimas:

> ✅ Sužinokite apie suvokimo požiūriu tolygią [viridis spalvų skalę](https://ggplot2.tidyverse.org/reference/scale_viridis.html), sukurtą taip, kad išliktų tinkama esant įprastiems spalvų regos sutrikimams.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![2 sklaidos diagrama](../../../../../translated_images/lt/scatter2.4d1cbc693bad20e2.webp)

Patikrinkite tikrąsias valstijos reikšmes, o nepasikliaukite vien spalvomis. Arizonos nominalioji kaina laikotarpio pabaigoje yra didesnė nei pradžioje, tačiau ji kasmet nedidėja. Kartu su diagrama pateikite lentelę – taip bus galima lengvai rasti tikslias reikšmes:

| valstija | bičių šeimų skaičius | derlingumas vienai šeimai | visa produkcija | atsargos  | kaina už svarą | produkcijos vertė | metai |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Kitas būdas koduoti metus – taškų dydžiu. Didesni taškai žymi vėlesnius metus, o ne didesnes kainas; horizontali padėtis ir toliau rodo kainą. Palikite dydžio legendą, kad šiuos kodavimo būdus būtų galima atskirti.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Matote, kad taškai palaipsniui didėja.

![3 sklaidos diagrama](../../../../../translated_images/lt/scatter3.722d21e6f20b3ea2.webp)

Ar produkcijos pokyčiai galėtų padėti paaiškinti kainų tendencijas? Tai klausimas, kurį verta ištirti, o ne išvada. Vien šie duomenys neleidžia atskirti pasiūlos, paklausos, infliacijos, ataskaitų teikimo pokyčių ar aplinkos poveikio. Pirmiausia palyginkite metines suvestines.

## Linijinės diagramos

Klausimas: ar medaus svaro kaina aiškiai kyla kiekvienais metais? Lengviausia tai išsiaiškinti sukūrus vieną linijinę diagramą:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` yra neprisvertinis ataskaitas teikiančių valstijų kainų vidurkis, o ne pagal svorį apskaičiuota nacionalinė kaina. `totalprod` ir `numcol` yra ataskaitas teikiančių valstijų bendrosios reikšmės; `yieldpercol` yra visa produkcija, padalyta iš bendro bičių šeimų skaičiaus. `geom_line()` sujungia šias aiškiai apskaičiuotas metines suvestines, jų neišlygindama ir nepridėdama pasikliautinojo intervalo. Intervalas aplink valstijų vidurkius neparodytų nacionalinės sumos neapibrėžtumo.

Bendrai valstijų vidutinė kaina per visą laikotarpį didėja, tačiau ne kiekvienais metais. Pavyzdžiui, ji padidėja nuo maždaug $1.37/JAV dolerio už svarą 2002 m. iki $1.49/JAV dolerio už svarą 2003 m., o tada sumažėja iki $1.28/JAV dolerio už svarą 2004 m. Be to, ataskaitas teikiančių valstijų skaičius 2004 m. sumažėja nuo 44 iki 41.

![1 linijinė diagrama](../../../../../translated_images/lt/line1.299b576fbb2a59e6.webp)

Ar ataskaitas teikiančių valstijų medaus produkcija 2002–2003 m. padidėjo ar sumažėjo? Palyginkite metines sumas:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![2 linijinė diagrama](../../../../../translated_images/lt/line2.3b18fcda7176ceba.webp)

Produkcija padidėja nuo 171 265 000 svarų 2002 m. iki 181 372 000 svarų 2003 m.; abiem metais ataskaitas teikia 44 valstijos. Per šį laikotarpį padidėjo ir produkcija, ir vidutinė valstijų kaina, todėl paprastas paaiškinimas „mažesnė produkcija reiškia didesnę kainą“ šio palyginimo neapibūdina.

Šis palyginimas neleidžia nustatyti kainos pokyčio priežasties. Toliau apžiūrėkite atskirų valstijų stebėjimus ir sužinokite, kokius dėsningumus paslepia metinės sumos.

## Skydelių tinkleliai

Skydelių **tinklelis** atskiruose skydeliuose pakartoja tą pačią diagramą skirtingoms stebėjimų grupėms (šiuo atveju – po vienus metus kiekviename skydelyje). Kad palyginti būtų lengviau, naudokite tuos pačius ašių kintamuosius ir skales. ggplot2 kiekvienos valstijos/metų stebėjimą pateikia kaip tašką; nejunkite skirtingų valstijų linija, nes šioje ašyje jos neturi natūralios tvarkos.

Sukurkite skydelių tinklelį naudodami `facet_wrap` kaip rekomenduojama [ggplot2 dokumentacijoje](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

Šioje vizualizacijoje galite palyginti vienos bičių šeimos derlingumą ir šeimų skaičių skirtingais metais, sugretindami juos ir nustatydami, kad stulpeliuose būtų po 3 skydelius:

![skydelių tinklelis](../../../../../translated_images/lt/facet.491ad90d61c2a7cc.webp)

Ieškokite valstijų, kuriose bičių šeimų skaičius ar derlingumas neįprastai didelis, ir patikrinkite dominančius taškus pagal lentelę. Panašiai atrodančios diagramos neįrodo, kad sąlygos nepakito.

## Dvigubų linijų diagramos

Dvigubų ašių **linijinė diagrama** naudoja bendrą horizontalią ašį, bet kiekvienai duomenų sekai skiria atskirą vertikalią ašį. R funkcijos `par()` ir `plot()` leidžia palyginti bendrą bičių šeimų skaičių su derlingumu vienai šeimai, kurių matavimo vienetai skiriasi. Kiekvieną liniją vertinkite pagal jai skirtą ašį su žymomis:


```r
old_par <- par(mar=c(5, 4, 4, 4) + 0.3)
plot(annual$year, annual$numcol, col="blue", type="l",
     xlab="Year", ylab="Reporting-state colonies")
par(new=TRUE)
plot(annual$year, annual$yieldpercol, col="red", type="l",
     axes=FALSE, xlab="", ylab="")
axis(side=4, at=pretty(range(annual$yieldpercol)))
mtext("Colony-weighted yield (lb)", side=4, line=3)
legend("topright", c("Total colonies", "Weighted yield"), col=c("blue", "red"), lty=1)
par(old_par)
```

![viena ant kitos uždėtos diagramos](../../../../../translated_images/lt/dual-line.fc4665f360a54018.webp)

Dviguboms ašims parenkamos nepriklausomos skalės, todėl jų linijų susikirtimai nereiškia vienodų reikšmių ar priežastinio ryšio. Kaip alternatyvą išbandykite vertikaliai sulygiuotas atskiras diagramas. Anksčiau pateikti istoriniai vaizdai sukurti dar prieš įtraukiant aiškiai apskaičiuotas sumas ir sklaidos diagramų skydelius: interpretuokite dabartinį kodą, 1998–2012 m. laikotarpį ir kintantį ataskaitas teikiančių valstijų skaičių, o ne dabartinę bičių sveikatą.

Pirmyn, bitės, pirmyn!

🐝❤️

## 🚀 Iššūkis

Šioje pamokoje šiek tiek daugiau sužinojote apie kitus sklaidos diagramų ir linijinių diagramų tinklelių panaudojimo būdus, įskaitant skydelių tinklelius. Išbandykite sukurti skydelių tinklelį naudodami kitą duomenų rinkinį, galbūt tokį, kurį naudojote ankstesnėse pamokose. Atkreipkite dėmesį, kiek laiko užtrunka jį sukurti ir kodėl naudojant šiuos metodus svarbu apgalvoti, kiek tinklelių reikia nubraižyti.

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Kartojimas ir savarankiškas mokymasis

Linijinės diagramos gali būti paprastos arba gana sudėtingos. Šiek tiek paskaitykite [ggplot2 dokumentacijoje](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) apie įvairius jų sudarymo būdus. Pabandykite papildyti šioje pamokoje sukurtas linijines diagramas kitais dokumentuose nurodytais metodais.

## Užduotis

[Pasinerkite į bičių avilį](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->