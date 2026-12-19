# Az arányok szemléltetése

|![ Vázlat: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/hu/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Az arányok szemléltetése – _Vázlat: [@nitya](https://twitter.com/nitya)_ |

Ebben a leckében a következőt fogja szemléltetni: **arányok**: az egyes kategóriák elemszáma osztva a megfigyelések teljes számával. Az Agaricus/Lepiota gombák adathalmaza 8124 hipotetikus mintát tartalmaz, 23 oszloppal. A sorok száma nem az egyes fajok számát és nem is a természetben előforduló mennyiségük becslését jelenti.

Ezek a minták az adatelemzés tanulását szolgálják, nem pedig annak eldöntését, hogy egy valódi gomba biztonságosan fogyasztható-e. A teljesség részeinek megjelenítésére három módszert hasonlít össze:

- Kördiagramok 🥧
- Fánkdiagramok 🍩
- Wafflediagramok 🧇

> 💡 A lecke ggplot2-példáival fedezze fel a gombák adathalmazát. A Microsoft [Charticulator-adattára](https://github.com/microsoft/charticulator) archiválva van; korábbi oktatóanyagai nem jelentenek kötelező vagy karbantartott tanulási útvonalat.

## [Óra előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Ismerkedjen meg a gombákkal 🍄

Indítsa el az R-t ebben a leckekönyvtárban a következővel: `ggplot2` és `dplyr` már telepítve van; lásd az [R beállítási és ellenőrzési útmutatót](../README.md). Ezek a hipotetikus gombaminták az elemzést tanítják, nem a biztonságos azonosítást vagy a fogyaszthatóságot. Importáljuk őket:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

A rendszer kiír egy táblázatot, amely remekül használható adatelemzésre:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Mérgező | Domború    | Sima      | Barna     | Sérülésre elszíneződik | Csípős | Szabad            | Szoros        | Keskeny    | Fekete      | Szélesedő   | Egyenlő      | Sima                   | Sima                   | Fehér                  | Fehér                  | Részleges   | Fehér      | Egy         | Csüngő   | Fekete             | Elszórt  | Városi   |
| Ehető    | Domború    | Sima      | Sárga    | Sérülésre elszíneződik | Mandulaillatú  | Szabad            | Szoros        | Széles     | Fekete      | Szélesedő   | Bunkós       | Sima                   | Sima                   | Fehér                  | Fehér                  | Részleges   | Fehér      | Egy         | Csüngő   | Barna             | Számos   | Füves területek |
| Ehető    | Harang alakú      | Sima      | Fehér     | Sérülésre elszíneződik | Ánizsillatú   | Szabad            | Szoros        | Széles     | Barna      | Szélesedő   | Bunkós       | Sima                   | Sima                   | Fehér                  | Fehér                  | Részleges   | Fehér      | Egy         | Csüngő   | Barna             | Számos   | Rét |
| Mérgező | Domború | Pikkelyes | Fehér | Sérülésre elszíneződik | Csípős | Szabad | Szoros | Keskeny | Barna | Szélesedő | Egyenlő | Sima | Sima | Fehér | Fehér | Részleges | Fehér | Egy | Csüngő | Fekete | Elszórt | Városi |
| Ehető | Domború | Sima | Zöld | Nem színeződik el sérülésre | Nincs | Szabad | Sűrű | Széles | Fekete | Elkeskenyedő | Egyenlő | Sima | Sima | Fehér | Fehér | Részleges | Fehér | Egy | Elillanó | Barna | Bőséges | Füves területek |
| Ehető | Domború | Pikkelyes | Sárga | Sérülésre elszíneződik | Mandulaillatú | Szabad | Szoros | Széles | Barna | Szélesedő | Bunkós | Sima | Sima | Fehér | Fehér | Részleges | Fehér | Egy | Csüngő | Fekete | Számos | Füves területek |
      
Az oszlopok szöveggel írják le a kategóriákat. Az arányok ábrázolásához számolja meg a kategóriákba tartozó sorokat; nem kell tetszőleges számokat rendelnie a kategórianevekhez. `names()` az oszlopneveket sorolja fel, nem az adattípusukat. Alapértelmezés szerint a `read.csv()` az oszlopnevekben a kötőjeleket pontokra cseréli, ezért használja a kód a következőt: `cap.color` a következő helyett: `cap-color`:

```r
names(mushrooms)
```

A kimenet:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

Csoportosítsa a sorokat a `class` oszlop szerint, majd használja a következőt: `n()` a minták csoportonkénti megszámlálásához:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Írassa ki az új összesítést `grouped`; az eredeti sorok a `mushrooms` helyen továbbra is elérhetők:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Ehető | 4208 |
| Mérgező| 3916 |



Ha a kategóriacímkéket a táblázatban bemutatott sorrendben használja, kördiagramot készíthet. 

## Kördiagram!

A **kördiagram** a kör egyes szeleteit az elemszámokkal arányosan jeleníti meg. A két kategória együtt alkotja a 8124 minta egészét: 51,8% ehető és 48,2% mérgező. A táblázatot tegye az ábra mellé, hogy az olvasóknak ne kelljen a szeletek szögeiből megbecsülniük az értékeket.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Íme, a kördiagram, amely az adatok arányait mutatja be a gombák két kategóriája szerint. Különösen fontos, hogy a címkék sorrendje helyes legyen, ezért ellenőrizze, milyen sorrendben épül fel a címketömb.!

![kördiagram](../../../../../translated_images/hu/pie1-wb.685df063673751f4.webp)

## Fánkdiagramok!

A fánkdiagram egy valamivel látványosabb kördiagram: középen lyukas kördiagram. Nézzük meg az adatainkat ezzel a módszerrel.

Nézzük meg, milyen élőhelyeken nőnek a gombák:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

A kimenet:

| habitat| count |
| --------- | --------- |
| Füves területek    | 2148 |
| Avartakaró| 832 |
| Rétek    | 292 |
| Ösvények| 1144 |
| Városi területek    | 368 |
| Hulladék| 192 |
| Erdő| 3148 |


Itt élőhely szerint csoportosítja az adatokat. Hét kategória van felsorolva, ezeket használja a fánkdiagram címkéiként:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![fánkdiagram](../../../../../translated_images/hu/donut-wb.34e6fb275da9d834.webp)

Ez a kód kizárólag a ggplot2-t használja: a halmozott oszlop poláris koordinátákban gyűrűvé alakul. A címkék ugyanabból a habitat oszlopból származnak, mint az elemszámok.

Hét kategória esetén a feliratozott vízszintes oszlopdiagramon gyakran könnyebb összehasonlítani az értékeket, mint a szeleteken. Bármelyik ábra mellé tegye oda az élőhelyek elemszámát tartalmazó táblázatot, hogy az értékek színektől való függés nélkül is elérhetők legyenek.

Most, hogy már tudja, hogyan csoportosítsa és kör- vagy fánkdiagramon jelenítse meg az adatokat, más típusú diagramokat is felfedezhet. Próbálja ki a wafflediagramot, amely egy másik módja a mennyiségek szemléltetésének.

## Wafflediagramok!

A wafflediagram négyzetrácsként jeleníti meg az arányokat. Az elemzés során már betöltött ggplot2-vel is elkészíthetjük, anélkül, hogy újabb csomagot telepítenénk.

Válassza ki az adatok egy részét a csoportosításhoz:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Készítsen wafflediagramot címkék létrehozásával, majd az adatok csoportosításával:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

A legnagyobb maradék módszere először egész csempéket oszt ki, majd a megmaradó csempéket a legnagyobb törtrészekhez rendeli. Az 1000 csempe összege 100%; az egyes kategóriák értéke kevesebb mint egy csempével tér el a pontos arányuktól. A színnevek a kategóriákhoz vannak rendelve, nem egy feltételezett rendezési sorrendhez.

![wafflediagram](../../../../../translated_images/hu/waffle.aaa75c5337735a6e.webp)

Három módszert próbált ki a teljesség részeinek megjelenítésére. Mielőtt választ, ellenőrizze, hogy a kategóriák nem fedik át egymást, és az elemszámaik összege megegyezik-e a megadott teljes értékkel. A pontos elemszámok maradjanak elérhetők; ha a precíz összehasonlítás fontosabb a teljesség részeinek bemutatásánál, használjon oszlopdiagramot.

## 🚀 Kihívás

A ggplot2 segítségével hasonlítsa össze ugyanazokat a kategóriaelemszámokat kördiagramon és oszlopdiagramon. A kategóriacímkék és a színek legyenek következetesek, majd magyarázza el, melyik diagramon könnyebb összehasonlítani a kis eltéréseket.

## [Óra utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Ismétlés és önálló tanulás

Nem mindig egyértelmű, mikor érdemes kör-, fánk- vagy wafflediagramot használni. Íme néhány olvasnivaló a témában:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Keressen további információkat erről a nehéz döntésről.

## Feladat

[Próbálja ki Excelben](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->