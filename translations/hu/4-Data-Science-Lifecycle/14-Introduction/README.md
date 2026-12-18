# Bevezetés az adattudományi életciklusba

|![ Sketchnote készítette: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Bevezetés az adattudományi életciklusba – _Sketchnote készítette: [@nitya](https://twitter.com/nitya)_ |

## [Óra előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Tanulási célok és előfeltételek

Építs az 1–8. leckében tanultakra: különböztesd meg az adatgyűjtéssel, feldolgozással és karbantartással kapcsolatos döntéseket;
tegyél fel mérhető kérdéseket az érdekelt feleknek; és mérd fel, hogy egy adatkészlet alkalmas-e
erre. A feladathoz a mellékelt taxi-CSV-fájlt és a 7. leckében megismert alapvető pandas-ismereteket használjuk
(vagy egy táblázatkezelővel megnyithatod). Nincs szükséged felhőfiókra.

Eddigre valószínűleg rájöttél, hogy az adattudomány egy folyamat. Ez a folyamat 5 szakaszra bontható:

- Adatgyűjtés
- Feldolgozás
- Elemzés
- Kommunikáció
- Karbantartás


Ez a lecke az életciklus 3 részére összpontosít: az adatgyűjtésre, a feldolgozásra és a karbantartásra.

![Az adattudományi életciklus diagramja](../../../../translated_images/hu/data-science-lifecycle.a1e362637503c4fb.webp)
> Fotó: [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Adatgyűjtés

A feladat megkezdése előtt használd a kurzus Python-környezetét, és nyisd meg
`notebook.ipynb` ezt a leckekönyvtárat munkakönyvtárként. Nincs szükség Azure-
fiókra: a taxi-adatminta már megtalálható a tárolóban.

Az életciklus első szakasza nagyon fontos, mivel a következő szakaszok erre épülnek. Gyakorlatilag két szakaszt egyesít: az adatok beszerzését, valamint a kezelendő cél és problémák meghatározását. 
A projekt céljainak meghatározásához mélyebben meg kell értenünk a problémát vagy a kérdést. Először meg kell találnunk azokat, akiknek a problémáját meg kell oldani, és kapcsolatba kell lépnünk velük. Ők lehetnek egy vállalkozás érdekelt felei vagy a projekt támogatói, akik segíthetnek meghatározni, hogy ki vagy mi profitálhat a projektből, illetve hogy mire van szükségük, és miért. A jól meghatározott célnak mérhetőnek és számszerűsíthetőnek kell lennie, hogy meghatározhassuk az elfogadható eredményt. 

Az adattudós többek között ilyen kérdéseket tehet fel:

-	Foglalkoztak már korábban ezzel a problémával? Mire jutottak?
-	Minden érintett érti a célt és a rendeltetést?
-	Van-e kétértelműség, és hogyan lehet csökkenteni?
-	Mik a korlátozó tényezők?
-	Hogyan nézhet ki a végeredmény?
-	Mennyi erőforrás ((idő, emberek, számítási kapacitás)) áll rendelkezésre?

Ezután azonosítjuk és összegyűjtjük, majd feltárjuk a meghatározott célok eléréséhez szükséges adatokat. A beszerzés ezen lépésében az adattudósoknak az adatok mennyiségét és minőségét is fel kell mérniük. Ehhez fel kell tárni az adatokat, hogy megerősítsük: a beszerzett adatokkal elérhető a kívánt eredmény.  

Az adattudós többek között ilyen kérdéseket tehet fel az adatokról:

-	Milyen adatok állnak már rendelkezésemre?
-	Kié ez az adat?
-	Milyen adatvédelmi aggályok merülnek fel? 
-	Elegendő adatom van a probléma megoldásához?
-	Megfelelő minőségűek az adatok ehhez a problémához?
-	Ha az adatok révén további információt találok, érdemes megfontolnunk a célok módosítását vagy újradefiniálását?

## Feldolgozás

Az életciklus feldolgozási szakasza az adatokban rejlő mintázatok feltárására és a modellezésre összpontosít. A feldolgozás során alkalmazott egyes technikák statisztikai módszereket használnak a mintázatok feltárására. Ez általában fárasztó feladat lenne az ember számára egy nagy adatkészlet esetén, ezért a folyamat felgyorsításához a számítógépekre bízzuk a munka nehezét. Ebben a szakaszban találkozik egymással az adattudomány és a gépi tanulás. Ahogy az első leckében megtanultad, a gépi tanulás során modelleket építünk az adatok megértéséhez. A modellek az adatok változói közötti kapcsolatok megjelenítései, amelyek segítenek az eredmények előrejelzésében.

Az ebben a szakaszban használt gyakori technikákat a Kezdőknek szóló gépi tanulás tananyag mutatja be. Kövesd a hivatkozásokat, ha többet szeretnél megtudni róluk:

- [Osztályozás](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): Az adatok kategóriákba rendezése a hatékonyabb felhasználás érdekében.
- [Klaszterezés](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): Az adatok hasonló csoportokba rendezése.
- [Regresszió](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): A változók közötti kapcsolatok meghatározása az értékek előrejelzéséhez vagy becsléséhez.

## Karbantartás

Az életciklus diagramján talán észrevetted, hogy a karbantartás az adatgyűjtés és a feldolgozás között helyezkedik el. A karbantartás a projekt teljes folyamata alatt folyamatos adatkezelést, -tárolást és -védelmet jelent, ezért a projekt egészében figyelembe kell venni. 

### Adattárolás

Az adatok tárolási módjára és helyére vonatkozó döntések befolyásolhatják a tárolás költségét, valamint azt, hogy milyen gyorsan érhetők el az adatok. Ezekről a döntésekről valószínűleg nem egyedül az adattudós dönt, de az adattudósnak választania kell, hogyan dolgozzon az adatokkal, attól függően, hogy miként tárolják őket.

A modern adattárolási rendszerek alábbi jellemzői befolyásolhatják ezeket a döntéseket: 

**Helyszíni, külső vagy nyilvános, illetve privát felhő**

**Helyszíni** azt jelenti, hogy az adatokat a szervezet telephelyén található infrastruktúrán üzemeltetik és kezelik; **külső helyszínen** pedig azt, hogy máshol üzemeltetik. A nyilvános felhőszolgáltatók több ügyfél között osztják meg az alapul szolgáló infrastruktúrát, miközben erőforrásaikat logikailag elkülönítik. Továbbra is ki kell választanod a megfelelő régiókat, hozzáférés-vezérléseket, megőrzési beállításokat és adatvédelmi intézkedéseket; a felhő használata nem szünteti meg ezeket a felelősségeket. A privát felhőt egyetlen szervezet használja, és lehet helyszíni vagy külső helyszínen működő. Ezeket a lehetőségeket a következő leckékben fogod megismerni: [felhővel foglalkozó leckék](../../5-Data-Science-In-Cloud/README.md).

**Hideg és meleg adatok**

A modellek betanításakor több betanítási adatra lehet szükséged. Ha elégedett vagy a modelleddel, további adatok érkeznek majd, hogy a modell betölthesse a rendeltetését. Az adatok tárolásának és elérésének költsége mindenképpen növekszik, ahogy egyre több adatot gyűjtesz. A ritkán használt, úgynevezett hideg adatok elkülönítése a gyakran elért, meleg adatoktól olcsóbb adattárolási lehetőséget kínálhat, hardveres vagy szoftveres szolgáltatások révén. Ha hozzá kell férni a hideg adatokhoz, előfordulhat, hogy valamivel tovább tart az elérésük, mint a meleg adatoké.

### Adatkezelés

Az adatokkal végzett munka során kiderülhet, hogy azok egy részét meg kell tisztítani a [adat-előkészítéssel](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) foglalkozó leckében bemutatott technikák valamelyikével, hogy pontos modelleket építhess. Új adatok érkezésekor ugyanezeket az eljárásokat kell alkalmazni a minőség állandóságának fenntartása érdekében. Egyes projektekben automatikus eszközt használnak az adatok tisztítására, összesítésére és tömörítésére, mielőtt az adatok a végleges helyükre kerülnének. Az Azure Data Factory ilyen eszköz például.

### Adatvédelem

Az adatvédelem egyik fő célja annak biztosítása, hogy az adatokkal dolgozók ellenőrzésük alatt tartsák, milyen adatokat gyűjtenek, és milyen környezetben használják azokat. Az adatok biztonságban tartásához korlátozni kell a hozzáférést azokra, akiknek szükségük van rájuk, be kell tartani a helyi törvényeket és szabályozásokat, valamint fenn kell tartani az etikai normákat, ahogy azt az [etikával foglalkozó lecke](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

is tárgyalja. A csapat többek között az alábbiakat teheti a biztonság érdekében:

- Ellenőrizze, hogy minden adat titkosítva van-e
- Tájékoztassa az ügyfeleket az adataik felhasználásáról
- Vonja vissza a projektből kilépők adathozzáférését 
- Csak a projekt egyes tagjainak engedélyezze az adatok módosítását


## 🚀 Kihívás

Az adattudományi életciklusnak számos változata létezik. Az egyes lépések neve és a szakaszok száma változhat, de ugyanazokat a folyamatokat tartalmazzák, amelyeket ez a lecke ismertet.

Ismerd meg a [Team Data Science Process életciklusát](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) és a [adatbányászat iparágakon átívelő szabványos folyamatát](https://www.datascience-pm.com/crisp-dm-2/). Nevezz meg 3 hasonlóságot és különbséget a kettő között.

|Team Data Science Process (TDSP)|adatbányászat iparágakon átívelő szabványos folyamata (CRISP-DM)|
|--|--|
|![Team Data Science életciklus](../../../../translated_images/hu/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Data Science Process Alliance-ábra](../../../../translated_images/hu/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Kép forrása: [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Kép forrása: [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Óra utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Áttekintés és önálló tanulás

Az adattudományi életciklus alkalmazásában többféle szerepkör és feladat vesz részt; egyesek az egyes szakaszok meghatározott részeire összpontosítanak. A Team Data Science Process néhány olyan segédanyagot kínál, amelyek bemutatják, milyen szerepkörök és feladatok fordulhatnak elő egy projektben.

* [A Team Data Science Process szerepkörei és feladatai](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Adattudományi feladatok végrehajtása: feltárás, modellezés és üzembe helyezés](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Feladat

[Adatkészlet felmérése](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->