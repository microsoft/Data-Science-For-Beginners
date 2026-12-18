# Mennyiségek vizualizálása

|![A mennyiségek vizualizálásának módjait összefoglaló sketchnote](../../../../../translated_images/hu/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Mennyiségek vizualizálása – _A sketchnote készítője: [@nitya](https://twitter.com/nitya)_ |

Ebben a leckében az R segítségével hasonlítod össze a méréseket, és számolod meg a kategóriákat egy minnesotai madárfajokat tartalmazó adatkészletben. A 443 sor mindegyike egy fajt ír le, nem egy egyedet vagy egy populációfelmérést. A gyanús mérési értékeket is megvizsgálod, ahelyett hogy feltételeznéd: az előkészített adatkészlet hibátlan.

## [Lecke előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## A madarak szárnyfesztávolságának megfigyelése a ggplot2-vel

A különféle egyszerű és összetett ábrák és diagramok készítésére kiváló könyvtár a [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Általánosságban az adatok ilyen könyvtárakkal történő ábrázolásának folyamata magában foglalja a dataframe megfelelő részeinek kiválasztását, a szükséges adatátalakítások elvégzését, az x- és y-tengely értékeinek hozzárendelését, az ábratípus kiválasztását, majd az ábra megjelenítését.

`ggplot2` a [Grafikák nyelvtana](https://en.wikipedia.org/wiki/Ggplot2): az ábra adatokként, vizuális leképezésekként és rétegekként való leírásának módja. Egy **esztétikai leképezés** egy oszlopot egy vizuális tulajdonsághoz, például a vízszintes pozícióhoz vagy a színhez rendel. Egy **geometria** határozza meg a megrajzolandó jeleket, például pontokat, vonalakat vagy oszlopokat.

> ✅ Ábra = adatok + esztétikai leképezések + geometria
>
> - Az adatok az adatkészletre utalnak
> - Az esztétikai leképezések a vizsgálandó változókat jelölik (x- és y-változók)
> - A geometria az ábratípust jelöli (vonaldiagram, oszlopdiagram stb.)

Válaszd ki a megfelelő geometriát (ábratípus) az adataid és az ábrával elmesélni kívánt történet alapján. 

> - Időbeli trendek elemzéséhez: vonaldiagram
> - Kategóriák értékeinek összehasonlításához: oszlop- vagy sávdiagram
> - A részek egészhez való viszonyának bemutatásához: kördiagram
> - Számszerű eloszlás bemutatásához: hisztogram vagy dobozdiagram
> - Két mérés közötti kapcsolat bemutatásához: szórásdiagram

✅ Ezt a leíró [puskalapot](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) is megnézheted a ggplot2-höz.

## Készíts vonaldiagramot a madarak szárnyfesztávolságáról

Nyisd meg az R-konzolt úgy, hogy ennek a leckének a könyvtára legyen a munkakönyvtárad, és importáld az adatkészletet. Mielőtt elkezdenéd, készítsd elő az R-t a következővel: `ggplot2` és `dplyr` az intézményed által jóváhagyott csomagforrást használva. A példában nem telepítünk csomagokat; lásd az [R-ellenőrzési útmutatót](../README.md).
> Megjegyzés: Az adatkészlet a tároló gyökérkönyvtárában, a `/data` mappában található.

Importáljuk az adatkészletet, és nézzük meg az első sorait. Az R `head()` alapértelmezés szerint hat sort jelenít meg; az alábbi táblázat öt sort mutat.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Az adatok első soraiban szövegek és számok egyaránt vannak:

|      | Név                         | Tudományos név         | Kategória              | Rend        | Család   | Nem       | Természetvédelmi státusz | Minimális testhossz | Maximális testhossz | Minimális testtömeg | Maximális testtömeg | Minimális szárnyfesztávolság | Maximális szárnyfesztávolság |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Feketehasú fütyülőlúd | Dendrocygna autumnalis | Kacsák/Ludak/Víziszárnyasok | Lúdalakúak | Récefélék | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Rozsdás fütyülőlúd       | Dendrocygna bicolor    | Kacsák/Ludak/Víziszárnyasok | Lúdalakúak | Récefélék | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Hó lúd                   | Anser caerulescens     | Kacsák/Ludak/Víziszárnyasok | Lúdalakúak | Récefélék | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross-lúd                 | Anser rossii           | Kacsák/Ludak/Víziszárnyasok | Lúdalakúak | Récefélék | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Nagy lilik  | Anser albifrons        | Kacsák/Ludak/Víziszárnyasok | Lúdalakúak | Récefélék | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Ábrázoljuk a maximális szárnyfesztávolságokat. A hosszúságokat és a szárnyfesztávolságokat centiméterben (cm)adjuk meg, a testtömeget pedig grammban (g), a gyanús értékeket pedig az alábbiakban megvizsgáljuk.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Itt betöltöd a már telepített `ggplot2` csomagot ezzel: `library("ggplot2")`. `ggplot()` megadja az adatkészletet és a tengelyváltozókat; `geom_line()` pedig vonalat rajzol. A madárnevek nem idősor adatai, így ez az első vonaldiagram az értékek feltárását szolgálja, és nem egy trend bizonyítéka.

![MaxWingspan-lineplot](../../../../../translated_images/hu/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Mit veszel észre rögtön? Úgy tűnik, legalább egy kiugró érték van – ez aztán a szárnyfesztávolság!! A 2000 centiméternél nagyobb szárnyfesztávolság több mint 20 méter – talán pterodaktiluszok kóborolnak Minnesotában? Járjunk utána!

Az Excelben sorba rendezhetnéd a méréseket, hogy megtaláld ezeket a szokatlan értékeket. Itt folytasd a vizsgálatukat közvetlenül az ábrán; ne javítsd ki őket anélkül, hogy ellenőriznéd a forrást és a mértékegységeket.

Adj feliratokat az x-tengelyhez, hogy látható legyen, milyen madarakról van szó:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

A szögek értékét a `theme` adjuk meg, az x- és y-tengely feliratait pedig a `xlab()` és a `ylab()` segítségével, sorrendben. A `ggtitle()` nevet ad az ábrának/diagramnak.

![MaxWingspan-lineplot-improved](../../../../../translated_images/hu/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Még 45 fokos szögben elforgatott feliratokkal is túl sok van ahhoz, hogy elolvashassuk őket. Próbáljunk más megoldást: csak a kiugró értékeket címkézzük fel, és helyezzük a címkéket az ábrán belülre. A feliratozáshoz több helyet biztosító szórásdiagramot is használhatsz:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Mi történik itt? A `geom_point()` függvénnyel szóráspontokat rajzoltál. Ezzel feliratokat adtál azoknak a madaraknak, amelyeknek a `MaxWingspan > 500` értékeit is megjelenítetted, és elrejtetted az x-tengely feliratait, hogy áttekinthetőbb legyen az ábra. 

Mire jutottál?

![MaxWingspan-scatterplot](../../../../../translated_images/hu/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Szűrd az adatokat

A fehérfejű rétisas és a prérisólyom feljegyzett szárnyfesztávolsága szokatlanul nagy. A **kiugró érték** olyan adat, amely jelentősen eltér a többi értéktől; oka lehet a mértékegységek eltérése, rögzítési hiba vagy valódi megfigyelés. Az ábra önmagában nem árulja el, melyikről van szó. Hozz létre egy külön dataframe-et az 500 cm-nél kisebb szárnyfesztávolságokkal, hogy összehasonlíthasd a többi értéket:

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

Külön dataframe-et hoztunk létre `birds_filtered` ehhez a szárnyfesztávolságot bemutató ábrához. Az eredeti `birds` adatokat tartsd meg a számoláshoz és a többi méréshez: egy gyanús szárnyfesztávolság nem teszi érvénytelenné a madár kategóriáját vagy testtömegét. Javítás vagy eltávolítás előtt ellenőrizd a mértékegységeket a forrásban.

![MaxWingspan-scatterplot-improved](../../../../../translated_images/hu/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Most, hogy a fennmaradó szárnyfesztávolságok könnyebben összehasonlíthatók, térj vissza a teljes adatkészlethez, és vizsgálj meg más kérdéseket.

A vonal- és szórásdiagramok megmutathatják az adatértékeket és azok eloszlását, de most az adatkészletben rejlő mennyiségekre összpontosítunk. Készíthetsz ábrákat az alábbi, mennyiségekkel kapcsolatos kérdések megválaszolásához:

> - Hány felsorolt faj tartozik az egyes madárkategóriákba?
> - Hány felsorolt faj tartozik az egyes feljegyzett természetvédelmi státuszokhoz?
> - Hány felsorolt faj tartozik az egyes nemekhez vagy rendekhez (biológiai rendszertani csoportok)?

## Fedezd fel az oszlopdiagramokat

Az oszlopdiagramok hasznosak az adatok csoportosításának bemutatására. Vizsgáljuk meg, milyen madárkategóriák vannak ebben az adatkészletben, és szám alapján melyik a leggyakoribb.
Számoljuk meg a fajokat az eredeti adatkészletben. Ne add össze a testhosszakat, a testtömegeket és a szárnyfesztávolságokat: különböző mértékegységeik miatt nincs értelme összeadni őket.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

A [dplyr `count()` függvény](https://dplyr.tidyverse.org/reference/count.html) kategóriánként egy sort ad vissza. `geom_col()` ezeket a darabszámokat használja az oszlopok magasságaként. Összegük mind a 443 fajt adja.

A kategórianevek zsúfolttá teszik a vízszintes tengelyt. A darabszámok megváltoztatása nélkül olvashatóbbá tehetjük őket.

Mivel sok kategória van, helyezzük a feliratokat a függőleges tengelyre, és használjunk vízszintes sávokat:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` kategóriánként megszámolja a sorokat, a `sort = TRUE` pedig a legnagyobbtól a legkisebbig rendezi a darabszámokat. A faktor szintjeinek beállítása megőrzi ezt a kategóriasorrendet az ábrán. `coord_flip()` felcseréli a tengelyeket, így vízszintes sávokat kapunk.

![category-length](../../../../../translated_images/hu/category-length.7e34c296690e85d6.webp)

A kacsák/ludak/víziszárnyasok kategóriájában van a legtöbb felsorolt faj: 45. Ez nem jelenti azt, hogy Minnesotában ez a kategória foglalja magában a legtöbb egyedet; az adatkészlet nem méri az egyedszámot. Az ábra mellé táblázatként illeszd be a `birds_count` darabszámokat, hogy az olvasók a képre hagyatkozás nélkül is megtudhassák a pontos értékeket.

✅ Próbálj ki más számításokat is ezen az adatkészleten. Meglep valami?

## Adatok összehasonlítása

Csoportosított adatok különböző összehasonlításait is kipróbálhatod új tengelyek létrehozásával. Hasonlítsd össze a madarak MaxLength értékét kategóriánként:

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

Az eredeti `birds` adatokat a következő szerint összegezzük `Category`: kategóriánként a legnagyobb maximális és a legkisebb minimális testhossz centiméterben. Ez a két szélső érték különböző fajokhoz tartozhat; nem egyetlen madár testhosszának tartományát jelölik.

![comparing data](../../../../../translated_images/hu/comparingdata.f486a450d61c7ca5.webp)

Hasonlítsd össze az értékeket azzal, amit ezekről a madarakról vársz, de mielőtt elfogadnád az eredményt, ellenőrizd a táblázatot. Egy hihetőnek tűnő ábra nem bizonyítja, hogy az alapul szolgáló mérések helyesek.

Érdekesebb oszlopdiagramokat készíthetsz az adatok egymásra rétegzésével. Rétegezd egymásra a minimális és a maximális testhossz értékeit egy adott madárkategóriában:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![egymásra rétegzett értékek](../../../../../translated_images/hu/superimposed-values.5363f0705a1da416.webp)

A kék sáv a kategória legnagyobb feljegyzett maximális testhosszát mutatja; a narancssárga a legkisebb minimális testhosszát. Ezek egymásra vannak rétegezve, nem összeadva. Tüntesd fel ezeket az értékeket egy táblázatban, és magyarázd el a színeket, hogy az olvasóknak ne kelljen találgatniuk, mit jelöl a két sáv.

## 🚀 Kihívás

Ez a madáradatkészlet rengeteg információt kínál egy adott ökoszisztéma különböző madárfajairól. Keress az interneten más, madarakról szóló adatkészleteket. Gyakorold az ábrák és diagramok készítését ezekhez a madarakhoz, és fedezz fel olyan tényeket, amelyekről eddig nem is tudtál.

## [Lecke utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Ismétlés és önálló tanulás

A mennyiségek vizualizálásához a `ggplot2` könyvtárat használtad. Opcionális gyakorlásként fedezz fel egy másik vizualizációs könyvtárat, például a [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) vagy a [Plotly](https://github.com/plotly/plotly.R#readme)könyvtárat, és hasonlítsd össze, hogyan jelenítik meg ugyanazokat az adatokat.

## Feladat

[Vonal-, szórás- és oszlopdiagramok](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->