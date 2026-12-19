# Tanulási útmutató: építs magabiztosságot az adatokkal

Üdvözlünk! Nem kell megértened az adattudomány teljes területét, mielőtt
belevágsz. Kezdj egy számodra fontos kérdéssel, dolgozz végig egy kis példát,
és használd fel a tanultakat egy jobb kérdés megfogalmazásához.

Ez az útmutató segít eligazodni a [20 leckéből álló tananyagban](README.md#lessons).
A leckék kiegészítője, nem helyettesíti a magyarázatokat,
az adathalmazokat, a kvízeket vagy a feladatokat. Közben készíts saját jegyzeteket.

## Bevezetés

Az adattudomány megfigyeléseket használ kérdések vizsgálatához. Például a napi
hőmérsékletek listája segíthet leírni egy hetet, de nem tudja megmagyarázni az időjárás-változás
minden okát. Annak megkülönböztetése, hogy mit mutatnak az adatok, és mit nem lehet
belőlük megállapítani, éppolyan fontos, mint a kódírás megtanulása.

A kérdésektől és a felelős adatfelhasználástól indulva eljutsz az előkészítésen, a diagramokon
és a kommunikáción át a felhőszolgáltatásokhoz és a gépi
tanuláshoz, ahol egy program példákból tanul meg mintázatokat. Először a helyi
tevékenységeket végezd el; a kezdéshez nincs szükséged Azure-fiókra.

## Tanulási célok

A cél az, hogy meg tudd indokolni a döntéseidet, ne csak megismételj egy eredményt. Egy hasznos
eredmény tartalmazza a kérdést, a felhasznált adatokat, az elvégzett lépéseket és a következtetésed
korlátait.

A következő célokkal ellenőrizheted a haladásodat. Ha valamelyik még nem ismerős,
térj vissza a leckéjéhez, és próbálj ki egy kisebb példát, mielőtt továbbhaladsz.

- **Tegyél fel hasznos kérdést**: Határozd meg, mit szeretnél megtudni, és hogy a
  rendelkezésre álló megfigyelések segíthetnek-e a válaszadásban.
- **Dolgozz felelősen az adatokkal**: Ellenőrizd az engedélyeket, az adatvédelmet és az esetleges torzítást,
  vagyis az adatokban, illetve azok értelmezésében jelen lévő rendszeres eltérést.
- **Készítsd elő és vizsgáld meg a megfigyeléseket**: Keresd meg a hiányzó értékeket, hasonlítsd össze a csoportokat, és
  válassz a kérdéshez illő számításokat.
- **Magyarázz el világosan egy eredményt**: Válassz megfelelő diagramot, ismertesd a mértékegységeit,
  és ne állítsd, hogy egy kapcsolat bizonyítja az ok-okozati összefüggést.
- **Tedd reprodukálhatóvá a munkádat**: Rögzíts elegendő információt ahhoz, hogy valaki más
  ugyanazokkal az adatokkal és szoftverrel megismételhesse a lépéseidet.

## Alapvető előkészületek

Kezdd a [telepítési útmutatóval](INSTALLATION.md), majd futtass egyet a
[bevezető példák](examples/README.md)közül. Ezek a kis programok lehetőséget adnak arra, hogy
ellenőrizd a beállításaidat, mielőtt megnyitsz egy hosszabb jegyzetfüzetet.

A jegyzetfüzet magyarázatokat és futtatható kódcellákat egyesít. A *kernel* az a
folyamat, amely futtatja a kódot, és megőrzi a cellák közötti értékeket. A kernel újraindítása
és a cellák sorrendben történő futtatása segít feltárni azokat a lépéseket, amelyek véletlenül
egy korábbi kísérlettől függenek.

- **A Python alapjai**: Gyakorold az értékek tárolását, az elemeket tartalmazó lista használatát és egy
  függvény meghívását; a függvény névvel ellátott művelet, amely bemeneteket fogadhat és
  eredményt adhat vissza. A 07. lecke ezekre az ötletekre épít, nem a teljes Pythont tanítja.
- **Különálló környezet**: Használd a tanfolyam dokumentált Python-környezetét,
  azaz a többi projektedtől elkülönítve tárolt csomagok gyűjteményét. Kövesd a
  telepítési útmutatóban megadott támogatott verziókat és biztonsági megjegyzést, ahelyett hogy
  az éppen elérhető verziókat telepítenéd.
- **Hely a munkádnak**: A jegyzeteidet és a gyakorlófeladatok másolatait tartsd külön a
  referenciamegoldásoktól. Ne tölts fel hitelesítő adatokat, bizalmas rekordokat vagy generált
  kimeneteket, amikor megosztasz egy forkot.

## Tervezd meg az útvonaladat

A tananyag tíz hetet javasol, hetente két leckével. Tekints erre
tervezési segédletként, ne határidőként: a statisztika vagy egy új programozási eszköz
megérhet egy további tanulási alkalmat.

A táblázat minden szakaszhoz egy kisebb elérendő célt ad. Végezze el a
lecke saját tevékenységeit is; ezek a rövid ellenőrzőpontok nem helyettesítik a
feladatot vagy az értékelési útmutatót.

| Hét | Leckék | Hasznos ellenőrzőpont |
| --- | --- | --- |
| 1 | [01: Az adattudomány meghatározása](1-Introduction/01-defining-data-science/README.md) és [02: Etika](1-Introduction/02-ethics/README.md) | Fogalmazz meg egy kérdést, és azonosítsd, kikre lehet hatással az adatok felhasználása. |
| 2 | [03: Az adatok meghatározása](1-Introduction/03-defining-data/README.md) és [04: Statisztika és valószínűség](1-Introduction/04-stats-and-probability/README.md) | Írd le, milyen típusú értékek vannak egy adathalmazban, és magyarázz el egy összesítést ok-okozati állítás nélkül. |
| 3 | [05: Relációs adatok](2-Working-With-Data/05-relational-databases/README.md) és [06: Nem relációs adatok](2-Working-With-Data/06-non-relational/README.md) | Magyarázd el, mikor illenek a kérdéshez az összekapcsolt táblák vagy a dokumentum alakú rekordok. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) és [08: Előkészítés](2-Working-With-Data/08-data-preparation/README.md) | Tölts be egy táblázatot, vizsgáld meg a hiányzó értékeket, és indokold meg az adattisztítási döntésedet. |
| 5 | [09: Mennyiségek](3-Data-Visualization/09-visualization-quantities/README.md) és [10: Eloszlások](3-Data-Visualization/10-visualization-distributions/README.md) | Hasonlítsd össze a csoportokat, és mutasd meg, hogyan oszlanak el a mérések. |
| 6 | [11: Arányok](3-Data-Visualization/11-visualization-proportions/README.md) és [12: Kapcsolatok](3-Data-Visualization/12-visualization-relationships/README.md) | Jelöld meg az egész és a részei közötti összehasonlítást, és magyarázd el, miért nem bizonyíték az ok-okozatra a korreláció. |
| 7 | [13: Érthető adatvizualizációk](3-Data-Visualization/13-meaningful-visualizations/README.md) és [14: Az adattudományi életciklus](4-Data-Science-Lifecycle/14-Introduction/README.md) | Válassz diagramot a közönség számára, és rögzítsd, honnan származnak az adatok. |
| 8 | [15: Elemzés](4-Data-Science-Lifecycle/15-analyzing/README.md) és [16: Kommunikáció](4-Data-Science-Lifecycle/16-communication/README.md) | Mutass be egy megállapítást az azt alátámasztó bizonyítékokkal és korlátokkal együtt. |
| 9 | [17: Felhőalapú fogalmak](5-Data-Science-In-Cloud/17-Introduction/README.md) és [18: Kódolás nélküli gépi tanulás](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Magyarázd el, mikor hasznosak a felhő-erőforrások, és azonosítsd az engedélyekkel, költségekkel és az erőforrások felszabadításával kapcsolatos teendőket. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) és [20: Valós példák](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Különböztesd meg a tanítást (a mintázatok megtanulását) a következtetéstől (azaz a betanított modell használatát előrejelzések készítésére), és értékelj egy valós állítást. |

Alternatív ábrázolási nyelvként az
[R-vizualizációs tananyag](3-Data-Visualization/R/README.md) a 09–12. leckét fedi le.
Kövesd a saját beállítási útmutatóját; a működő Python-környezet nem telepíti az R-t.

## Alakíts ki lecke rutint

Most már van útvonalad a tananyagon keresztül. Egy megismételhető rutin megkönnyíti
annak megállapítását, hogy a nehézség egy új ötletből, az adatokból vagy a beállításaidból ered-e.

Próbáld ki ugyanezt a sorrendet minden leckénél. A kvízek lehetőséget adnak arra, hogy észrevedd,
minek kell még utánanézned; nem arra valók, hogy siess, vagy mások tempójához
hasonlítsd a sajátodat.

1. **Töltsd ki az óra előtti kvízt** és jegyezd fel az ismeretlen kifejezéseket.
2. **Olvasd a leckét kisebb részekben,**, és minden új ötletet magyarázz el a saját
   szavaiddal, mielőtt átmásolod a kódját.
3. **Futtasd a példát a dokumentált környezetben és munkakönyvtárban**.
   A munkakönyvtár az a mappa, amelyhez képest a relatív fájlútvonalak feloldódnak.
4. **Módosíts egy bemenetet, és jósold meg az eredményt**. Hasonlítsd össze a jóslatodat azzal,
   ami ténylegesen történik, majd próbáld ki a feladatot, mielőtt megnyitod a megoldását.
5. **Töltsd ki az óra utáni kvízt, és írj rövid visszatekintést arról,**: mi működött,
   mi lepett meg, és mit szeretnél újra átvenni.

Előfordul, hogy egy befejezetlen feladatcella szándékosan ilyen. Kövesd a lecke
utasításait és [ellenőrzési útmutatóját](VALIDATION.md) annak megkülönböztetéséhez, hogy egy tanulói
TODO-ról van-e szó, vagy egy olyan referenciapéldáról, amelynek módosítás nélkül kell futnia.

## Gyakorolj egy kis számítást

Mielőtt nagyobb adathalmazon dolgoznál, próbálj ki egy kézzel is ellenőrizhető számítást.
Az alábbi három madártömeg **grammban megadott, kitalált gyakorlóérték**, nem
a tanfolyam madár-adathalmazából származó megfigyelés, és nem is egy valós populáció mintája.

Minden példát külön Python-cellában futtass. Minden blokk tartalmazza a szükséges
bemeneteket, így önállóan is futtatható. Először megszámoljuk a megfigyeléseket,
majd kiszámítjuk az átlagukat, végül újra felhasználhatóvá tesszük a számítást.

### 1. lépés: a megfigyelések megszámlálása

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

A szögletes zárójelek egy *listát*, hoznak létre, amely értékek rendezett gyűjteménye.
`len` megszámolja az elemeit, és `print` megjeleníti az eredményt: `3`. Gondolj erre úgy, mint
annak ellenőrzésére, hány mérés szerepel egy adatlapon, mielőtt összesíted őket.

### 2. lépés: az átlag kiszámítása

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

A *átlag* a mérések összegének és darabszámának hányadosa.
Itt `20 + 35 + 45` értéke `100`, és `100 / 3` körülbelül `33.3` gramm.
Úgy is elképzelheted, mintha a teljes tömeget egyenlően osztanád el három megfigyelés között.

A program ezt írja ki: `Mean mass: 33.3 g`. A `f` az idézőjelek előtt
lehetővé teszi, hogy a kapcsos zárójelek közötti érték megjelenjen a szövegben; a `:.1f` egy tizedesjegyet
jelenít meg. A megjelenítés során történő kerekítés nem módosítja a tárolt számítást.

### 3. lépés: a számítás újrafelhasználása

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` függvényt definiál, a `masses` pedig annak a listának a neve, amelyet a függvénynek
átadunk. `return` visszaküldi a kiszámított átlagot a hívónak. Az eredmény
továbbra is `Mean mass: 33.3 g`, de most már ugyanezt a műveletet egy másik, grammban megadott
számszerű mérési listával is újra felhasználhatod.

`if not masses` ellenőrzi, hogy üres-e a lista. Ebben az esetben a
`raise ValueError(...)` érthető üzenettel leáll ahelyett, hogy nullával osztana.
Az üres lista nem nulla átlagot jelent; azt jelenti, hogy a megadott megfigyelésekből
nem számítható ki átlag.

## Mindezt együtt

Ez a kis példa ugyanazt a mintát követi, mint egy nagyobb elemzés: felteszünk egy
kérdést, megvizsgáljuk a megfigyeléseket, elvégzünk egy megfelelő számítást, és elmagyarázzuk,
mit jelent az eredmény. Egy diagram vagy egy betanított modell további eszközöket ad ehhez;
az ítélőképesség szükségességét azonban nem szünteti meg.

Használd ezt a ciklust a tananyag részeinek összekapcsolására. Az engedélyek, az adatvédelem és az esetleges
torzítás végig fontos; egy váratlan eredmény pedig visszavezethet az
eredeti kérdésedhez.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Az ábra Mermaiddel készült, amely a GitHub által támogatott szövegalapú diagramformátum.
Ha az olvasófelület rajz helyett a forráskódot mutatja, a lépéseket így olvasd:
kérdés, adatok, előkészítés, elemzés, kommunikáció, majd egy újabb kérdés.

## Irányított gyakorlás

Megszámoltad a megfigyeléseket, és kiszámítottad az átlagot. Most módosítsd a bemeneteket,
hogy lásd, az eredmény mely részei függenek az adatoktól, és melyek azok
sorrendjétől.

Minden változtatás előtt jósolj, majd futtasd újra a harmadik példát.
Az eredeti értékeket őrizd meg a jegyzeteidben, hogy össze tudd hasonlítani az eredményeket,
ne pedig emlékezetből próbáld felidézni őket.

1. Adj hozzá egy `100` értéket a gyakorlólistához. Jósolj, hogy emelkedik vagy csökken-e az átlag.
2. Állítsd vissza az eredeti értékeket, és rendezd át őket `[45, 20, 35]`. Jósolj,
   hogy a sorrend megváltoztatása módosítja-e az átlagot.
3. Próbáld ki a `mean_mass([])` értéket a függvény definiálása után. Olvasd el a hibaüzenetet,
   és magyarázd el, miért lenne félrevezető nullát visszaadni.
4. Írj két mondatot: az egyikben írd le a kiszámított átlagot, a másikban
   pedig magyarázd el, miért nem jellemzik ezek a kitalált megfigyelések az összes madarat.

A tanfolyam tényleges adataival való következő lépéshez próbáld ki az
[adatbetöltési és elemzési példákat](examples/README.md). Értelmezés előtt ellenőrizd az adatforrást, az
oszlopok leírását és a mértékegységeket.

## Megoldási útmutató

A gyakorlás után hasonlítsd össze az érvelésedet ezekkel a magyarázatokkal.
A váratlan eredmény hasznos bizonyíték: ellenőrizd a bemeneti értékeket és a
műveletet, mielőtt arra következtetnél, hogy bonyolultabb módszerre van szükséged.

Ugyanaz a függvény kezeli az első két módosítást, mert bemenetként listát fogad.
A harmadik módosítás szándékosan az üres bemenet ellenőrzését teszteli; az a
hiba várható, nem annak a jele, hogy a telepítésed meghibásodott.

- **Nagyobb megfigyelés hozzáadása**: Az összeg `200` lesz, a darabszám pedig
  lesz, `4`így az átlag `50.0 g`lesz. Egy nagyobb érték jelentősen elmozdíthatja az átlagot,
  ez is az egyik oka annak, hogy az eloszlást is érdemes megvizsgálni.
- **A sorrend megváltoztatása**: Az összeg és a darabszám továbbra is `100` és `3`, így a
  megjelenített átlag változatlan marad. `33.3 g`.
- **Az összes megfigyelés eltávolítása**: A függvény a `ValueError` hibát váltja ki, ezzel az üzenettel:
  `Provide at least one mass in grams.` Az átlag kiszámítása előtt gyűjts össze vagy adj meg érvényes megfigyeléseket.
  előtt.
- **A korlát megmagyarázása**: Írhatod például ezt: „Ennek a három gyakorló
  értéknek az átlaga körülbelül 33,3 g. Ezeket a feladathoz találták ki, ezért nem
  határozzák meg egyetlen madárpopuláció átlagos testtömegét sem.”

## Tudásellenőrzés

Állj meg, és magyarázd el ezeket az ötleteket a kód megtekintése nélkül. Hasznos ellenőrzés,
hogy a számítás érthető-e számodra, ha egyszerű nyelven is el tudod
magyarázni.

Ha valamelyik válasz nem világos, térj vissza a kis példához ahelyett, hogy további
eszközöket adnál hozzá. Az alábbi javasolt válaszokkal összevetheted az érvelésedet.

1. Miért nem adhat az üres lista nulla átlagot?
2. Ha két mérés hajlamos együtt emelkedni, az bizonyítja-e, hogy az egyik okozza a
   másik változását?

<details>
<summary>Hasonlítsd össze az érvelésedet</summary>

Az üres lista nem tartalmaz megfigyeléseket. A nulla egy lehetséges mért eredmény,
nem helyettesíti a hiányzó bizonyítékokat.

Nem. Az összefüggés más hatásokat, illetve azt is tükrözheti, hogy a megfigyeléseket
hogyan választották ki, vagy hogy az eredményt a véletlen okozta. Az oksági kapcsolat megállapításához további bizonyítékokra és
megfelelő kutatási tervre van szükség.

</details>

## Ünnepeld meg az elért eredményeidet, és válassz egy következő lépést

Van tanulási útvonalad, ismételhető leckemeneted és egy kisebb számításod,
amelyet el tudsz magyarázni és módosítani. Tartsd meg ezeket a szokásokat akkor is, amikor nagyobbak lesznek az adathalmazok:
vizsgáld meg a bemenetet, ellenőrizd a műveletet, és jelezd az eredmény korlátait.

Folytasd a tanterv következő leckéjével, mielőtt újabb platformot vennél fel.
A felhőben végzett tevékenységekhez külön jogosultságok és takarítás szükséges, és egy sikeres
helyi vagy automatizált ellenőrzés nem bizonyítja, hogy minden hosztolt szolgáltatás
elérhető a fiókodban.

- **Mélyítsd el a klasszikus gépi tanulással kapcsolatos ismereteidet**: Folytasd a
  [Kezdőknek szóló gépi tanulás](https://github.com/microsoft/ML-For-Beginners)
  című kurzust, ha több gyakorlatot szeretnél a modellek kiválasztásában és értékelésében.
- **Ismerj meg tágabb MI-fogalmakat**: Tanulmányozd a
  [Kezdőknek szóló MI](https://github.com/microsoft/AI-For-Beginners) kurzust, hogy megismerd az
  ezen az adattudományi kurzuson túlmutató megközelítéseket.
- **A generatív MI-t külön is ismerd meg**: Használd a
  [Kezdőknek szóló generatív MI](https://github.com/microsoft/generative-ai-for-beginners)
  kurzust olyan rendszerek megismeréséhez, amelyek tartalmat hoznak létre. Ez a választható kiegészítő anyag nem helyettesíti
  a kurzus klasszikus Azure Machine Learning-tananyagát.

Ha valamelyik lépés nem működik, nézd meg a [hibaelhárítási útmutatót](TROUBLESHOOTING.md) és a
[támogatási oldalt](SUPPORT.md), vagy kérdezz a
[külön erre a célra létrehozott Discord-csatornán](https://aka.ms/foundry/discord).
Segítségkéréskor add meg a leckét és a parancsot,
a szoftververziókat és a hibaüzenetet, de távolítsd el a hitelesítő adatokat és a személyes adatokat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->