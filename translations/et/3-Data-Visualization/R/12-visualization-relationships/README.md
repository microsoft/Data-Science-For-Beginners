# Seoste visualiseerimine: kõik meest 🍯

|![ Visandmärkme autor [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/et/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Seoste visualiseerimine – _Visandmärkme autor [@nitya](https://twitter.com/nitya)_ |

Jätkates loodusteemaliste näidetega, uurime mee tootmise, mesilasperede arvu, saagikuse ja hinna seoseid andmestiku abil, mis pärineb [Ameerika Ühendriikide põllumajandusministeeriumilt](https://www.nass.usda.gov/About_NASS/index.php). Read kirjeldavad osariike ja aastaid, mitte meesorte.

Andmestik sisaldab 626 aruandluses osalenud osariigi/ja aasta vaatlust aastatest 1998–2012. Veerud näitavad mesilasperede arvu, ühe mesilaspere saagikust, kogutoodangut, varusid, hinda naela kohta ja toodangu väärtust. Kõik osariigid ei esine igal aastal.

Võid uurida, kuidas tootmine ja hind osariigi piires muutuvad, või võrrelda osariikide saagikust ühe mesilaspere kohta. See ajavahemik kattub teadetega nähtusest nimega [mesilasperede kollapsi sündroom](https://npic.orst.edu/envir/ccd.html), kuid see andmestik ei sisalda selle nähtuse, haiguste ega üksikute mesilaste tervise otseseid mõõtmisi.

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Kasuta ggplot2 funktsioone `geom_point()` ja `geom_line()` uurimaks [statistilisi seoseid](https://ggplot2.tidyverse.org/). Alusta üksikvaatlustest, seejärel koonda selgesõnaliselt väärtused, mida on vaja aastapõhise joone jaoks.

## Hajuvusdiagrammid

Kasuta hajuvusdiagrammi, et näidata, kuidas mee hind on osariikide kaupa aastate jooksul muutunud. ggplot2 kasutab funktsioone `ggplot` ja `geom_point`, et osariikide andmed mugavalt rühmitada ning kuvada nii kategooriliste kui ka arvuliste andmete väärtuspunkte. 

Alustame andmete importimisest:

Käivita R selle õppetunni kataloogis; vajalik on `ggplot2` juba installitud; vaata [R-i seadistamise ja valideerimise juhendit](../README.md). Need 626 vaatlust hõlmavad aastatel 1998–2012 44 aruandluses osalenud osariiki, kuid andmete katvus on aastati erinev. Toodangut mõõdetakse naeltes, saagikust naeltes mesilaspere kohta ja hindu nominaalsetes USA dollarites naela kohta (inflatsiooniga korrigeerimata). See ajalooline andmestik ei võimalda kindlaks teha mesilaste tervise muutuste põhjuseid ega kirjeldada praegust olukorda.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Märkad, et meeandmestikus on mitu huvitavat veergu, sealhulgas aasta ja hind naela kohta. Uurime neid andmeid USA osariikide kaupa rühmitatuna:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Loo lihtne hajuvusdiagramm, et näidata seost mee hinna naela kohta ja selle päritoluosariigi vahel. Tee `y` telg piisavalt kõrgeks, et kuvada kõik osariigid:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![hajuvusdiagramm 1](../../../../../translated_images/et/scatter1.86b8900674d88b26.webp)

Nüüd kasuta aasta näitamiseks pidevat värviskaalat, et näidata, millal iga vaatlus registreeriti:

> ✅ Lisateave tajutavalt ühtlaste [viridise värviskaalade kohta](https://ggplot2.tidyverse.org/reference/scale_viridis.html), mis on loodud toimima ka levinud värvinägemise häirete korral.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![hajuvusdiagramm 2](../../../../../translated_images/et/scatter2.4d1cbc693bad20e2.webp)

Kontrolli osariigi tegelikke väärtusi, mitte ära toetu ainult värvidele. Arizona nominaalne hind on perioodi lõpus kõrgem kui alguses, kuid see ei tõuse igal aastal. Hoia tabel diagrammi kõrval, et täpsetele väärtustele oleks hõlbus ligi pääseda:

| state | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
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


Veel üks viis aasta kodeerimiseks on punktide suurus. Suuremad punktid tähistavad hilisemaid aastaid, mitte kõrgemaid hindu; horisontaalne asukoht näitab endiselt hinda. Jäta suuruse legend alles, et neid kodeeringuid eristada.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Näed, kuidas punktide suurus järk-järgult suureneb.

![hajuvusdiagramm 3](../../../../../translated_images/et/scatter3.722d21e6f20b3ea2.webp)

Kas tootmise muutused võiksid aidata hinnamustreid selgitada? See on uurimist vajav küsimus, mitte järeldus. Ainuüksi nende kirjete põhjal ei saa eristada pakkumise, nõudluse, inflatsiooni, aruandlusmuutuste ega keskkonnamõjude mõju. Alustuseks võrdle aastapõhiseid kokkuvõtteid.

## Joondiagrammid

Küsimus: kas mee naelapõhine hind tõuseb aastast aastasse selgelt? Selle väljaselgitamiseks on kõige lihtsam luua üks joondiagramm:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` on aruandluses osalenud osariikide hindade kaalumata keskmine, mitte kaalutud riiklik hind. `totalprod` ja `numcol` on aruandluses osalenud osariikide kogusummad; `yieldpercol` on kogutoodang jagatud mesilasperede koguarvuga. `geom_line()` ühendab need selgesõnaliselt arvutatud aastakokkuvõtted, silumata andmeid ega lisamata usaldusvahemikku. Osariikide keskmiste ümber arvutatud vahemik ei mõõdaks riikliku kogusumma määramatust.

Osariikide keskmine hind üldiselt tõuseb kogu perioodi jooksul, kuid mitte igal aastal. Näiteks tõuseb see umbes $1.37/dollarilt naela kohta 2002. aastal $1.49/dollarini 2003. aastal, seejärel langeb $1.28/dollarini 2004. aastal. Ka aruandluses osalenud osariikide arv muutub: 44-lt 41-le 2004. aastal.

![joondiagramm 1](../../../../../translated_images/et/line1.299b576fbb2a59e6.webp)

Kas aruandluses osalenud osariikide meetoodang kasvas või kahanes aastatel 2002–2003? Võrdle aastaseid kogusummasid:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![joondiagramm 2](../../../../../translated_images/et/line2.3b18fcda7176ceba.webp)

Toodang kasvas 171 265 000 naelalt 2002. aastal 181 372 000 naelani 2003. aastal; mõlemal aastal osales aruandluses 44 osariiki. Selle ajavahemiku jooksul kasvasid nii toodang kui ka osariikide keskmine hind; lihtne selgitus „väiksem toodang tähendab kõrgemat hinda” seda võrdlust ei kirjelda.

See võrdlus ei selgita hinnamuutuse põhjust. Järgmisena vaatle osariikide tasandi vaatlusi, et näha, millised mustrid jäävad aastakokkuvõtete taha peitu.

## Tahkvõrgustikud

Tahk **võrgustik** kordab sama diagrammi vaatlusrühmade kaupa eraldi paneelides (siin on igas paneelis üks aasta). Võrdlemise hõlbustamiseks kasuta samu telgede muutujaid ja skaalasid. ggplot2 kuvab iga osariigi/ja aasta vaatluse punktina; ära ühenda eri osariike joonega, sest nende järjestus sellel teljel ei ole loomulik.

Loo tahkvõrgustik, kasutades funktsiooni `facet_wrap` nagu soovitab [ggplot2 dokumentatsioon](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

Selles visualiseeringus saad kõrvuti võrrelda mesilaspere saagikust ja perede arvu aastate lõikes, määrates veergude arvuks 3:

![tahkvõrgustik](../../../../../translated_images/et/facet.491ad90d61c2a7cc.webp)

Otsi osariike, kus mesilasperede arv või saagikus on ebatavaliselt suur, ja kontrolli huvipakkuvaid punkte tabeli abil. Sarnase välimusega paneelid ei tõesta, et tingimused pole muutunud.

## Kaheteljelised joondiagrammid

Kahe **teljega joondiagramm** kasutab ühist horisontaaltelge, kuid kummalgi andmereal on eraldi vertikaalskaala. R-i funktsioonid `par()` ja `plot()` võimaldavad võrrelda mesilasperede koguarvu ja saagikust ühe mesilaspere kohta, mille ühikud on erinevad. Tõlgenda kumbagi joont selle enda tähistatud telje järgi:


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

![üksteise peale asetatud diagrammid](../../../../../translated_images/et/dual-line.fc4665f360a54018.webp)

Kahe telje skaalad valitakse teineteisest sõltumatult; nende joonte ristumine ei tähenda väärtuste võrdsust ega põhjuslikku seost. Proovi alternatiivina paigutada eraldi diagrammid vertikaalselt kohakuti. Eespool olevad ajaloolised pildid pärinevad ajast enne kogusummade selgesõnalist arvutamist ja tahustatud hajuvusdiagramme: tõlgenda praegust koodi, perioodi 1998–2012 ja muutuvat aruandluses osalenud osariikide arvu, mitte tänapäeva mesilaste tervist.

Edasi, mesilased!!

🐝❤️

## 🚀 Väljakutse

Selles õppetunnis õppisid veidi rohkem hajuvusdiagrammide ja joondiagrammide kasutamise võimaluste kohta, sealhulgas tahkvõrgustike kohta. Proovi luua tahkvõrgustik mõne teise andmestiku põhjal, näiteks sellise, mida kasutasid enne neid õppetunde. Pane tähele, kui kaua selle loomine aega võtab ja kui hoolikalt pead kaaluma, mitu võrgustikku nende võtetega joonistada.

## [Loengujärgne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Kordamine ja iseseisev õpe

Joondiagrammid võivad olla lihtsad või üsna keerukad. Loe veidi [ggplot2 dokumentatsioonist](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) erinevate viiside kohta, kuidas neid koostada. Proovi täiendada selles õppetunnis loodud joondiagramme dokumentatsioonis loetletud meetoditega.

## Ülesanne

[Sukeldu mesitarusse](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->