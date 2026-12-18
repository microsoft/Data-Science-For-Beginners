# Kapcsolatok vizualizálása: minden a mézről 🍯

|![ Sketchnote készítője: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/hu/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Kapcsolatok vizualizálása – _Sketchnote készítője: [@nitya](https://twitter.com/nitya)_ |

Folytassuk a természetközpontú példákat: vizsgáljuk meg a méztermelés, a kaptárak száma, a hozam és az ár közötti kapcsolatokat egy olyan adathalmaz segítségével, amely a [Egyesült Államok Mezőgazdasági Minisztériumától](https://www.nass.usda.gov/About_NASS/index.php)származik. A sorok államokat és éveket írnak le, nem mézfajtákat.

Az adathalmaz 626, államok által jelentett/éves megfigyelést tartalmaz 1998 és 2012 között. Az oszlopok a kaptárak számát, a kaptáronkénti hozamot, a teljes termelést, a készleteket, a fontonkénti árat és a termelés értékét rögzítik. Nem minden állam szerepel minden évben.

Megvizsgálhatod, hogyan változik egy államon belül a termelés és az ár, vagy összehasonlíthatod az államok kaptáronkénti hozamát. Az időszak egybeesik a [kaptárösszeomlás-zavar](https://npic.orst.edu/envir/ccd.html)jelenségéről szóló beszámolókkal, de ez az adathalmaz nem tartalmaz közvetlen mérőszámokat a zavarról, a betegségekről vagy az egyes méhek egészségi állapotáról.

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Használd a ggplot2 `geom_point()` és a `geom_line()` függvényeit a [statisztikai kapcsolatok](https://ggplot2.tidyverse.org/)feltárására. Először az egyedi megfigyeléseket vizsgáld meg, majd külön foglald össze az éves vonaldiagramhoz szükséges értékeket.

## Szórásdiagramok

Szórásdiagrammal mutasd be, hogyan alakult a méz ára évről évre, államonként. A ggplot2 az `ggplot` és a `geom_point`segítségével kényelmesen csoportosítja az államok adatait, és mind a kategorikus, mind a numerikus adatok pontjait megjeleníti. 

Kezdjük az adatok beolvasásával:

Indítsd el az R-t ennek a leckének a könyvtárában, ahol már `ggplot2` telepítve van; lásd az [R beállítási és ellenőrzési útmutatót](../README.md). A 626 megfigyelés 44 jelentő államot fed le 1998 és 2012 között, évenként eltérő lefedettséggel. A termelést fontban, a hozamot kaptáronkénti fontban, az árakat pedig nominális USD/fontban mérik (az inflációval nem korrigált értékekről van szó). Ez a történelmi adathalmaz nem alkalmas a méhek egészségi állapotában bekövetkező változások okainak megállapítására, és a jelenlegi állapotot sem írja le.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Látható, hogy a mézadatok több érdekes oszlopot tartalmaznak, köztük az évet és a fontonkénti árat. Vizsgáljuk meg az adatokat az Egyesült Államok államai szerint csoportosítva:

| állam | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Készíts egy egyszerű szórásdiagramot, amely megmutatja a méz fontonkénti ára és az Egyesült Államok-beli származási állama közötti kapcsolatot. Állítsd be a `y` tengely magasságát úgy, hogy az összes állam elférjen:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![1. szórásdiagram](../../../../../translated_images/hu/scatter1.86b8900674d88b26.webp)

Most rendeljük az évet egy folytonos színskálához, hogy megmutassuk, mikor rögzítették az egyes megfigyeléseket:

> ✅ Tudj meg többet az észlelés szempontjából egyenletes [viridis színskálákról](https://ggplot2.tidyverse.org/reference/scale_viridis.html), amelyeket úgy terveztek, hogy a színlátás-zavarok gyakori formái esetén is használhatók maradjanak.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![2. szórásdiagram](../../../../../translated_images/hu/scatter2.4d1cbc693bad20e2.webp)

A színekre hagyatkozás helyett ellenőrizd egy állam tényleges értékeit. Arizona nominális ára az időszak végén magasabb, mint az elején, de nem emelkedik minden évben. Az értékek pontos visszakeresésének akadálymentes módjaként tartsd a táblázatot az ábra mellett:

| állam | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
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


Az év kódolásának egy másik módja a pontok mérete. A nagyobb pontok későbbi éveket jelölnek, nem magasabb árakat; a vízszintes pozíció továbbra is az árat mutatja. A jelmagyarázat segítségével különböztesd meg ezeket a kódolásokat.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Látható, hogy a pontok mérete fokozatosan növekszik.

![3. szórásdiagram](../../../../../translated_images/hu/scatter3.722d21e6f20b3ea2.webp)

Segíthetnek a termelés változásai az ár alakulásának magyarázatában? Ez egy vizsgálandó kérdés, nem következtetés. Ezekből az adatokból önmagukban nem különíthető el a kínálat, a kereslet, az infláció, a jelentési gyakorlat változása vagy a környezeti hatás. Kezdjük az éves összesítések összehasonlításával.

## Vonaldiagramok

Kérdés: egyértelműen emelkedik-e évről évre a méz fontonkénti ára? Ezt legegyszerűbben egyetlen vonaldiagram elkészítésével állapíthatod meg:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` a jelentő államok árainak súlyozatlan átlaga, nem pedig súlyozott országos ár. `totalprod` és a `numcol` a jelentő államok összesített értékei; a `yieldpercol` a teljes termelés és a kaptárak teljes számának hányadosa. `geom_line()` az éves összesítések pontjait köti össze, simítás és konfidenciasáv nélkül. Az állami átlagok körüli intervallum nem a teljes országos érték bizonytalanságát mérné.

Az állami árak átlaga általában emelkedik a teljes időszakban, de nem minden évben. Például $1.37/fontonkénti értékről $1.49/fontonkénti értékre emelkedik 2002-ről 2003-ra, majd $1.28/fontonkénti értékre esik vissza 2004-ben. A jelentő államok száma is 44-ről 41-re változik 2004-ben.

![1. vonaldiagram](../../../../../translated_images/hu/line1.299b576fbb2a59e6.webp)

Nőtt vagy csökkent a jelentő államok méztermelése 2002-ről 2003-ra? Hasonlítsd össze az éves összesített értékeket:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![2. vonaldiagram](../../../../../translated_images/hu/line2.3b18fcda7176ceba.webp)

A termelés a 2002-es 171 265 000 fontról 2003-ra 181 372 000 fontra nőtt, miközben mindkét évben 44 állam szolgáltatott adatot. Ebben az időszakban a termelés és az állami átlagár is emelkedett; az egyszerű „a kisebb termelés magasabb árat jelent” magyarázat nem írja le ezt az összehasonlítást.

Ez az összehasonlítás nem azonosítja az árváltozás okát. Ezután vizsgáld meg az állami szintű megfigyeléseket, hogy lásd, mely mintázatokat fedik el az éves összesített értékek.

## Rácsos panelek

A **rácsos panelábra** ugyanazt az ábrát ismétli külön panelekben, a megfigyelések csoportjai szerint (itt minden panel egy évet jelöl). Az összehasonlítás megkönnyítésére használd ugyanazokat a tengelyváltozókat és skálákat. A ggplot2 minden állam/éves megfigyelését pontként ábrázolja; ne kösd össze különböző államok pontjait vonallal, mert ezen a tengelyen nincs természetes sorrendjük.

Készíts rácsos panelábrát a `facet_wrap` használatával, a [ggplot2 dokumentációjának ajánlása szerint](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

Ezen a vizualizáción egymás mellett hasonlíthatod össze a kaptáronkénti hozamot és a kaptárak számát évről évre; az oszlopok tördelését állítsd 3-ra:

![rácsos panelábra](../../../../../translated_images/hu/facet.491ad90d61c2a7cc.webp)

Keresd a szokatlanul nagy kaptárszámú vagy hozamú államokat, és a táblázat alapján ellenőrizd az érdekes pontokat. A hasonlónak tűnő panelek nem bizonyítják, hogy a körülmények változatlanok maradtak.

## Kéttengelyes vonaldiagramok

A **kéttengelyes vonaldiagram** közös vízszintes tengelyt használ, de az egyes adatsorokhoz külön függőleges skálát rendel. Az R `par()` és a `plot()` segítségével összehasonlíthatod a kaptárak teljes számát a kaptáronkénti hozammal, amelyek mértékegysége eltérő. Mindegyik vonalat a saját feliratozott tengelye alapján olvasd le:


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

![egymásra helyezett ábrák](../../../../../translated_images/hu/dual-line.fc4665f360a54018.webp)

A kéttengelyes ábrákon a skálákat egymástól függetlenül választják meg; a vonalak metszése nem jelent egyenlő értékeket vagy ok-okozati kapcsolatot. Alternatívaként próbálj ki függőlegesen egymáshoz igazított különálló ábrákat. A fenti történelmi képek megelőzik a kifejezett összesítések és a szórásdiagramok rácsos megjelenítését: a jelenlegi kódot, az 1998–2012-es időszakot és a jelentő államok változó lefedettségét értelmezd, ne a méhek mai egészségi állapotát.

Hajrá, méhek!!

🐝❤️

## 🚀 Kihívás

Ebben a leckében többet tanultál a szórásdiagramok és vonaldiagram-rácsok más felhasználási módjairól, többek között a rácsos panelábrákról. Tűzd ki célul, hogy egy másik adathalmazzal is készítesz rácsos panelábrát, esetleg olyannal, amelyet a leckék előtt használtál. Figyeld meg, mennyi időt vesz igénybe az elkészítésük, és ügyelj arra, hány rácsot kell megrajzolnod ezekkel a technikákkal.

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Ismétlés és önálló tanulás

A vonaldiagramok lehetnek egyszerűek vagy meglehetősen összetettek. Olvass utána a [ggplot2 dokumentációjában](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) a létrehozásuk különféle módjainak. Próbáld meg a dokumentációban felsorolt más módszerekkel továbbfejleszteni az ebben a leckében készített vonaldiagramokat.

## Feladat

[Merülj el a méhkasban](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->