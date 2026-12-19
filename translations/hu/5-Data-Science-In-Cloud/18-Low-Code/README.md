# Adattudomány a felhőben: a low-code/no-code megközelítés

## Bevezetés

Már gyakorolta az adatok rögzítését, elemzését és bemutatását. Most alkalmazza ezeket
a döntéseket az **Azure Machine Learning Studio** használatával egy klasszikus
táblázatos AutoML-kísérlet beállításához. Az AutoML algoritmusokat és beállításokat próbál ki; Ön továbbra is
eldönti, hogy az adatok, a célváltozó és az értékelés megfelelő-e.

A helyi előkészítés Azure-fiók nélkül is elvégezhető. A betanításhoz és az
opcionális üzembe helyezéshez fizetős erőforrások szükségesek, és ezekhez kifejezett engedély kell.
Az adatok létrehozását, a korlátozott betanítást, az eredmények megtekintését és a modell regisztrálását
teljes böngészőben ellenőriztük. Az opcionális kiszolgálás megfelelt az SDK- és HTTPS-ellenőrzéseknek,
de a böngésző Teszt panelje hálózati hibát jelzett. Az alábbi üzembehelyezési és
érvényesítési feljegyzés bemutatja ezt a határt. A felületi címkék eltérhetnek; használja a
hivatkozott hivatalos útmutatókat, és találgatás helyett jegyezze fel a különbségeket egy
fizetős művelet végrehajtása előtt.

[Óra előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Tanulási célok

Le fog írni egy osztályozási problémát, megvizsgál egy verziózott adateszközt,
beállít egy kis AutoML-keresést, és értelmezi annak érvényesítési eredményeit. Ezek a
készségek átvihetők a 19. lecke Python SDK v2-munkafolyamatára ugyanazon a platformon.

Azt is megtanulja, hogyan különítse el a betanítást az opcionális következtetéstől, és hogyan vezessen
takarítási nyilvántartást. Egy sikeres felületi művelet nem bizonyítja, hogy egy modell
biztonságos vagy hasznos a javasolt populáció számára.

## Fogalmi alapok

Egy **kísérlet** kapcsolódó betanítási feladatokat fog össze. Egy **feladat** egy adott futtatás,
és a **gyermekfeladatok** azok a próbák, amelyek különböző modelleket tesztelnek. Egy **adat
eszköz** adathalmazt és verziót nevez meg, így később nyomon követheti a bemeneteket.

Példánk a Heart Failure Clinical Records történeti adathalmazát használja.
`DEATH_EVENT` a követés során bekövetkező halál olyan betegeknél, akiknek már volt
szívelégtelenségük – nem szívroham és nem a szívelégtelenség kialakulása. Ez csak tanulási
gyakorlat, nem orvosi előrejelző szolgáltatás. A követési időszakok eltérnek, a
kohorsz kicsi, és egy bináris osztályozási gyakorlat nem helyettesíti a túlélési
elemzést vagy a klinikai validálást.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Az adatok megértése és előkészítése

Kezdje azzal, hogy eldönti, milyen adatok állnának rendelkezésre az előrejelzés készítésekor. Ehhez a
gyakorlathoz kiindulási méréseket használunk, és kizárjuk az utánkövetés időtartamát `time`.
A később ismertté váló mérések bevonása **előrejelzési
adatszivárgás:**: javíthatja az érvényesítés eredményét anélkül, hogy egy valós előrejelzés hasznára válna.

Az eredeti CSV 13 oszloppal rendelkezik. A numerikus bináris oszlopokat tartsa 0/1;
értékűként, ne alakítsa át őket önkényesen karakterlánccá vagy logikai JSON-értékké a
betanítás és a következtetés között.

| Oszlop | Jelentés / mértékegységek |
| --- | --- |
| `age` | Életkor években |
| `anaemia` | A vörösvérsejtek vagy a hemoglobin csökkenése, kódolása: 0/1 |
| `creatinine_phosphokinase` | CPK-enzimszint, mcg/L a forrás leírása szerint |
| `diabetes` | Cukorbetegség-jelző, 0/1 |
| `ejection_fraction` | A szívből minden összehúzódáskor távozó vér százalékos aránya |
| `high_blood_pressure` | Magasvérnyomás-jelző, 0/1 |
| `platelets` | Vérlemezkék, kilovérlemezke/mL a forrás leírása szerint |
| `serum_creatinine` | Szérumkreatinin, mg/dL |
| `serum_sodium` | Szérumnátrium, mEq/L |
| `sex` | A forrás bináris nemkódolása; ne következtessen belőle átfogó nemi identitásra |
| `smoking` | Dohányzásjelző, 0/1 |
| `time` | Követési időszak napokban; zárja ki a kiindulási prediktorok közül |
| `DEATH_EVENT` | Halál a követési időszak alatt, 0/1; célváltozó, soha nem bemeneti jellemző |

Használja az [UCI adathalmazt](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([ZIP-fájl letöltése](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
A [Kaggle-tükör](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
csak akkor alternatív forrás, ha a CSV megfelel az alábbi ellenőrzőösszegnek.
Tartsa meg a [CC BY 4.0 szerinti forrásmegjelölést](https://creativecommons.org/licenses/by/4.0/)
és hivatkozzon a forrásra: Chicco és Jurman (2020), *A gépi tanulás képes előre jelezni
a szívelégtelenségben szenvedő betegek túlélését kizárólag a szérumkreatinin és a kilökődési
frakció alapján*. Az eredeti klinikai kohorsz leírása a hivatkozott
adathalmaz-dokumentációban található. A tanulmány címe nem jelent klinikai ajánlást.

Az ellenőrzött forrás **299 sort, 203 nulla és 96 egy célértéket tartalmaz**. A CSV
SHA-256-ellenőrzőösszege:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Használja [a 19. lecke helyi előkészítési útmutatóját](../19-Azure/README.md#acquire-and-prepare-the-data)
a pontos, 239 soros betanítási/és 60 soros tesztfelosztás létrehozásához. A kis helyi
segédprogram futtatása opcionális előkészítés ehhez a low-code leckéhez, nem Azure SDK-s betanítás.
Az oktató átadhatja az előkészített mappákat és jegyzéket azoknak a tanulóknak, akik
a teljesen felületalapú megközelítést részesítik előnyben. Ne helyettesítse észrevétlenül egy nem ellenőrzött
adathalmazzal.

Csak a `artifacts/train` mappát töltse fel. Ez a következőket tartalmazza `records.csv`, 11
kiindulási prediktorral és `DEATH_EVENT`valamint egy `MLTable` fájllal. `MLTable` egy kis méretű
szövegfájl olvasási útmutatókkal: megadja a CSV nevét, valamint az elválasztójelet, a
kódolást, a fejléceket és a `DEATH_EVENT`egész típusát. A CSV-szöveg nem tartalmaz
oszloptípusokat. Kifejezett egész típusú átalakítás nélkül a Studio decimális
címkéket következtethet ki, és elutasíthatja őket osztályozásnál, még akkor is, ha minden érték 0 vagy 1.
A Studio **Table (mltable)** munkafolyamatához erre a fájlra is szükség van az adatok mellett;
önmagában a CSV feltöltése nem elegendő.

Ellenőrizze, hogy ez a mappa csak ezt a két fájlt tartalmazza, és hogy a `time` fájl
el lett távolítva a CSV-ből. A `artifacts/test/records.csv` és a `request.json` helyi fájlt
tartsa meg a végső értékeléshez. A tesztkészletben 19 pozitív eset van. Ne töltse fel a teljes
artifacts mappát, amely összekeverné a betanítási és tesztsorokat.

## 2. Kis Studio-kísérlet beállítása

Mielőtt belép a Studióba, egyeztessen egy meglévő munkaterületet, előfizetést,/erőforrás-
csoportot, régiót, rendszergazda által jóváhagyott engedélyeket, CPU-kvótát, pénzügyi keretet
és takarításért felelős személyt. Ne hozzon létre munkaterületet, és ne kérjen széles körű Tulajdonos szerepkört
csak azért, hogy megkerüljön egy engedélyezési hibát. Egy előfizetési ajánlat vagy kredit nem
garantálja, hogy ez a kísérlet ingyenes lesz.

Jelentkezzen be a [Azure Machine Learning Studio-ba](https://ml.azure.com) csak a
jóváhagyás után. A [hivatalos no-code oktatóanyag](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
dokumentálja a feladat létrehozására szolgáló képernyőket, de egy **másik adathalmazt**. használ. Az
oldal néhány üzembehelyezési példája még mindig az ACI-t ismerteti/hitelesítés nélküli
kiszolgáláshoz; **itt ne használja ezeket a beállításokat**. Az opcionális üzembe helyezésünk ehelyett a
jelenlegi felügyelt MLflow-végpont útmutatóját követi.

Az interaktív bejelentkezéshez használjon teljes böngészőt, és ott végezze el az összes Windows Hello-,
biztonsági kulcsos vagy többtényezős hitelesítési lépést. Ellenőrizze a **Profil** és a **Könyvtár
váltása** beállítást, hogy a böngésző a jóváhagyott fiókot, könyvtárat és előfizetést használja.
Az Azure CLI-hitelesítés különálló: a működő CLI-munkamenet nem erősíti meg,
hogy a Studio melyik fiókot használja.

1. Válassza ki a jóváhagyott munkaterületet. Nyissa meg ezt: **Szerzőkészítés → Automatizált ML → Új
   automatizált ML-feladat**. Az ellenőrzött varázsló a beállításokat ezekbe a csoportokba rendezi: **Betanítási
   módszer**, **Alapbeállítások**, **Feladattípus és adatok**, **Feladatbeállítások**,
   **Számítás** és **Ellenőrzés**. Ha a rendszer módszer kiválasztását kéri, válassza az automatizált betanítást.
2. Az **Alapbeállítások**, résznél adjon nevet a kísérletnek, például `heart-failure-education`
   és adjon a feladatnak egyedi nevet, amelyet feljegyez.
3. A **Feladattípus és adatok**, résznél válassza a **Osztályozás**. lehetőséget. Új eszköz
   létrehozásához válassza a **Létrehozás** lehetőséget, és nevezze el `heart-failure-baseline-studio`néven. Ha ez a név
   már létezik, hagyja nyitva a feladatvarázslót, és nyissa meg egy másik böngészőlapon a munkaterület **Adatok**
   listáját. Válassza ki a meglévő eszközt, majd válassza az
   **Új verzió** lehetőséget az azonos nevű másolat létrehozása helyett. Mindkét folyamatban tartsa meg a
   **Table (mltable)** típust, majd válassza a **Helyi fájlokból**.
4. lehetőséget. Válassza ki a jóváhagyott adattárat, majd válassza a **Mappa feltöltése** lehetőséget, és csak ezt válassza ki:
   `artifacts/train`. A benne lévő `MLTable` hivatkozzon erre: `./records.csv` vessző
   elválasztó, UTF-8 kódolás, első sorban található fejlécek és egész típusú átalakítás a
   `DEATH_EVENT`mezőhöz; az előkészítő segédprogram ezeket a beállításokat írja be. Ellenőrizze, hogy mindkét
   fájl feltöltése befejeződött, és a
   **Felülírás, ha már létezik** beállítás ki van kapcsolva. Ez a folyamat az `MLTable`
   olvasási útmutatót használja külön CSV-formátumbeállító képernyő helyett.
5. Ellenőrizze és hozza létre az eszközt. Az új eszköz az `1`verzióval indul; javítás esetén
   új verzió készül. Jegyezze fel a típusát, azonosítóját és verzióját. Térjen vissza a feladat
   varázslójához, **frissítse** az adatok listáját, majd válassza ki újra kifejezetten az eszközt:
   a frissítés önmagában megtarthatja a korábbi kijelölést. Ne írja felül a korábbi verzióhoz
   tartozó fájlokat. Az eltérő név segít elkerülni, hogy összekeverje a 19. lecke
   `heart-failure-baseline-train:1` MLTable-eszközével. Ellenőrizze, hogy a forrásfájl 239 sort
   és 12 numerikus oszlopot tartalmaz, mindkét célosztállyal, és nincs benne `time`mező; vizsgálja meg azt is,
   milyen oszlopokat olvas be a Studio a betanítás előtt.
6. Válassza ki a `DEATH_EVENT` mezőt célváltozóként, és ellenőrizze, hogy a Studio egész
   típust jelez, nem pedig **Decimális**. értéket. Válassza a **AUCWeighted** metrikát elsődleges metrikaként
   (SDK-beli írásmód: `AUC_weighted`). Válassza a **k-fold keresztvalidációt** és állítsa a
   **Keresztvalidációk száma** értékét erre: **3**. Az adatkijelölés módosítása
   visszaállíthatja ezt a mezőt, ezért beküldés előtt ellenőrizze újra. A **Tesztadatok** legyen
   **Nincs**; ne használja a visszatartott tesztfájlt a modell kiválasztásához.
7. Nyissa meg a **További konfigurációs beállítások megtekintése**. lehetőséget. Kapcsolja ki az **A legjobb modell
   magyarázata** és az **Együttes veremképzésének engedélyezése**. beállítást. Kapcsolja ki az **Összes támogatott modell
   használata**, beállítást, majd válassza ki a **LogisticRegression** és a **RandomForest** modelleket az
   **Engedélyezett modellek**. közül. Hagyja üresen az opcionális **Pozitív osztály címkéje** mezőt az
   automatikus kiválasztáshoz. Ez modellbeállítás, nem bejelentkezési mező: zárja be
   a jelszókezelő javaslatait, és távolítson el minden automatikusan kitöltött fiókadatot.
   Mentse ezeket a beállításokat. Jegyezzen fel egy egyenértékű tiltólistát, ha a felület
   ezt a lehetőséget kínálja.
8. Bontsa ki a **Korlátok**. részt. Állítsa a **Próbák maximális száma** értékét erre: **3**, **Párhuzamos próbák maximális száma**
   értékét erre: **1**, **Csomópontok maximális száma** értékét erre: **1**, **Kísérlet időkorlátja (perc)** értékét erre: **20**
   és az **Iteráció időkorlátja (perc)** értékét erre: **15**. Az ellenőrzött Studio-felület
   elutasítja a 15 percnél rövidebb iterációs időkorlátokat; ne másolja be az SDK-példa
   ötperces korlátját ebbe a mezőbe. Továbblépés előtt ellenőrizze a beágyazott érvényesítési üzeneteket.
   a folytatás előtt.
9. Válasszon egy jóváhagyott CPU- **számítási fürtöt**, minimális **0**, és maximális **1** csomópontszámmal,
   és állítson be **120 másodperces** üresjárati leállítási időt. Ne használjon folyamatosan futó
   számítási példányt vagy felül nem vizsgált kiszolgáló nélküli alapértelmezéseket. A tényleges SKU-t csak a
   memória, az ár, a regionális kapacitás és a kvóta ellenőrzése után válassza ki.
10. Beküldés előtt ellenőrizze az összes beállítást a **Betanítási feladat beküldése**. lehetőségnél. Ha a jelenlegi felhasználói felületen nem lehet
    megadni a korlátokat, álljon meg a beküldés előtt, és használja a 19. leckében szereplő kifejezett SDK v2-
    konfigurációt a korlátozás nélküli alapértelmezések elfogadása helyett.

Az ellenőrzött Studio-felületen van veremképzési kapcsoló, de külön szavazási
kapcsoló nincs. Mindkét módszer betanított modelleket kombinál; önmagában a veremképzés kikapcsolása nem
bizonyítja, hogy a szavazásos együttes módszer ki van kapcsolva. Egy szavazásos együttes feladat a
keresési próbák után további munkát végezhet. A 19. lecke SDK-profilja kifejezetten letiltja mindkét módszert, és
ötperces próba-időkorlátokat használ. A jóváhagyott
költségkeretének megfelelő profilt válassza, ne tekintse azonosnak a két konfigurációt.

Kövesse nyomon a feladatot és a költségeket. 30 perces eltelt időkorlát esetén mondja le a be nem fejezett
futtatást a Studióban, ellenőrizze a lemondást, majd végezze el a takarítást. A keresési időkorlát nem jelent
szigorú költségplafont: az erőforrások kiépítése, a magyarázatok és más műveletek további időt
és költséget okozhatnak. Egy kis költségkeret jogosan eredményezheti azt, hogy nem készül sikeres modell.

## 3. Ne csak a ranglistát, hanem az eredményt is vizsgálja meg

Miután a szülőfeladat állapota **Befejeződött**, lett, nyissa meg a **Modellek + gyermekfeladatok** részt, és vizsgálja meg
a kiválasztott próba **metrikáit**. Jegyezze fel a szülő- és gyermekfeladat-azonosítókat, a betanítási
adatverziót, a feloldott környezetverziót, a metrikát és az érvényesítési módszert.
Tekintse át a zavarodási mátrixot és az osztályonkénti visszahívást az AUC mellett.

A „legjobb” a kipróbált próbák közül a metrika alapján legjobbat jelenti – nem a lehető legjobbat,
nem torzítatlant vagy klinikailag érvényeset. A jellemzőmagyarázatok a betanított modell
viselkedését írják le, nem ok-okozati kapcsolatokat. A magyarázatok létrehozása opcionális,
külön költségkeretből finanszírozott feladat.

A kiválasztott gyermekfeladat **Kimenetek + naplók**, részében keresse meg az MLflow-modellmappát,
amely tartalmazza a `MLmodel`fájlt, az aláírását, `conda.yaml`, `python_env.yaml`,
`requirements.txt` és a mentett modellt. A futásidejű metaadatokat is olvassa el, ne csak
a jellemzőneveket; a betanítási futtatókörnyezet különálló a helyi Python-
környezettől.

Nyissa meg a gyermekfeladat eszköztárán a **További parancsok → Modell regisztrálása**. lehetőséget. Válassza ki a megnevezett
kimenetet, amely ezt a mappát tartalmazza, erősítse meg az **MLflow** típust, majd adjon meg egy modellnevet és
verziót. A **Regisztrálás**. előtt ellenőrizze. A sikeres művelet után nyissa meg a hivatkozást, és ellenőrizze
a modell típusát, verzióját és a **Létrehozó feladat** hivatkozást a kiválasztott gyermekfeladathoz képest.
Ha hiányoznak az összetevők, vizsgálja meg a feladatot, ne válasszon ki egy
véletlenszerű pickle. Hasonlítsa össze a következővel
[a hivatalos regisztrációs útmutató](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Opcionális HTTPS-telepítés és takarítás

A webes szolgáltatás futtatása nélkül is befejezheti a tananyagot.
A telepítés opcionális, és külön kvóta-/engedélyekkel/és költségkeret-korláttal jár.
A felügyelt online példányok akkor is számlázási költséget okozhatnak, ha nem érkezik hozzájuk kérés.

A következtetés kipróbálásához használja a **Végpontok → Valós idejű végpontok → Létrehozás** lehetőséget, majd válassza ki
a regisztrált MLflow-modellt. Válassza a **További lehetőségek** lehetőséget ahelyett, hogy azonnal
beküldené a gyors telepítési panelt: az alapértelmezés szerint három példány volt bejelölve.
A **Végpont**, részben válasszon egy egyedi nevet, **Felügyelt** számítási kapacitást és **Microsoft Entra
tokenalapú (Azure AD)** hitelesítést (`aad_token`). Ellenőrizze, hogy a bejelentkezett
identitás rendelkezik-e pontozási jogosultsággal. Beküldés előtt tekintse át a telepítési és számítási beállításokat,
és győződjön meg róla, hogy pontosan egy jóváhagyott kiszolgálópéldány van megadva.

Az MLflow kód nélküli telepítése a modellből pontozási környezetet hozhat létre.
A build engedélyezése előtt tekintse át a függőségeket és a szervezet által jóváhagyott csomagforrásokat.
A 19. lecke ehelyett egy feloldott, Microsoft által összeállított
környezetet biztosít explicit pontozási adapterrel, és ellenőrzi a letöltött modell
összetevőit.

A speciális varázsló **Kód + környezet** lépésében található egy **Környezet testreszabása
és pontozási szkript** kapcsoló. Ehhez a kifejezett eljáráshoz válassza ki
[a 19. lecke pontozási adapterét](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) és a pontosan megadott, összeállított
környezetverziót, amelyet a modellhez rögzítettek. Ne válassza ki a választó
legújabb verzióját. Az ellenőrzött felületen a `ai-ml-automl:65` szerepelt a listán, de a
modell feloldott verziójára szűrve `41` nem jelent meg találat. A
verziózott regiszteroldal és az SDK-referencia továbbra is elérhető volt. Ha a varázslóban nem érhető el a szükséges
verzió vagy hitelesítési beállítás, álljon meg a
**Telepítés** előtt, és jóváhagyással használja a 19. lecke explicit SDK-konfigurációját; ne
kapcsolja ki a hitelesítést, és ne hozzon létre felülvizsgálat nélküli helyettesítő környezetet.

Rögzítse, hogy a telepítés a Studióból vagy az SDK-val készült-e. Ezután ellenőrizze
a tényleges kiszolgálási környezetet és a modell szignatúráját a 11 jellemzőből álló
kéréshez. Várja meg, amíg a telepítés állapota **Succeeded**; állapotba kerül. Az ellenőrzött felületen
nem jelent meg a **Teszt** lehetőség, amíg a telepítés még folyamatban volt. Nyissa meg a **Teszt**,
lehetőséget, válassza ki kifejezetten a kívánt telepítést, és illessze be az előkészített `request.json`.
Ez a rövidebb példa ugyanezt a szerkezetet mutatja be egyetlen sorral:

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

A fenti sor szintetikus, és kizárólag a formátumot szemlélteti. Soha ne szerepeljen a célváltozó
vagy az utánkövetési időtartam a kérésben. Ez a `input_data` formátum megfelel az MLflow
kód nélküli kiszolgálásának és a 19. lecke adapterének; más egyéni szkriptek eltérő formátumot igényelhetnek. Ellenőrizze, hogy
a végpont URI-je ezzel kezdődik:
HTTPS **TLS-ellenőrzés legyen bekapcsolva, és soha ne**, illesszen be hitelesítő adatokat mentett jegyzetfüzetbe.
Válassza a

Teszt **lehetőséget, és vizsgálja meg a tényleges választ. Ha a panel** Network Error
**hibát jelez,**, ne tekintse ezt az üzenetet előrejelzésnek, és ne módosítsa
a hitelesítést, a TLS-t vagy a böngésző védelmi beállításait azért, hogy eltűnjön. A
böngésző hibáját külön rögzítse az engedélyezett SDK-s/HTTPS-ellenőrzésektől. Az
ellenőrzés során a fenntartott tesztkészletből érkező egysoros kérés hitelesített
HTTPS-en keresztül sikeres volt, de ugyanaz a kérés a Studióban a következő üzenetet jelenítette meg:
**Failed to test model: Network Error**.

Minden sorhoz egy osztálycímke tartozik, nem pedig garantált `[true, false]` sorrend. A nulla
azt jelenti, hogy az illesztett modell a „követés során nem rögzítettek halálesetet” osztályt választotta;
nem tanúsítja, hogy egy személy biztonságban van, vagy nem kap szívrohamot. Használja fel
egyszer a tényleges, visszatartott címkéket a pontosság, a visszahívás és a többségi osztályra épülő
alapérték jelentéséhez. A bizonytalanságot dokumentálja, ne hangolja a modellt a végső tesztkészlethez.

A tesztelés után — vagy sikertelen telepítést követően — törölje **csak ennek a gyakorlatnak a**
végpontját és telepítéseit. Szakítsa meg a befejezetlen feladatokat, törölje a dedikált betanítási
fürtöt, és állítsa le,/illetve törölje a külön létrehozott számítási példányokat. Ellenőrizze, hogy ezek a nevek nem találhatók, és egyetlen csomópont sem fut. Rögzítse a takarítás igazolását. A feltöltött
adatok, modellösszetevők, tárhely, regiszterképek és naplók továbbra is számlázási költséget okozhatnak;
az összetevők archiválása nem törli az adataikat. Az egész erőforráscsoport törléséhez
külön meg kell erősíteni, hogy minden erőforrás ehhez a gyakorlathoz tartozik.
Az Azure ML helyreállítható törlési megőrzési ideje miatt a törölt munkaterület neve foglalt maradhat; használjon
új nevet egy új, eldobható gyakorlathoz ahelyett, hogy helyreállítana vagy véglegesen törölne egy olyan
munkaterületet, amelynek tulajdonjogát nem ellenőrizte.
Mindezt összeillesztve

## A Studio és az SDK v2 ugyanazokat az ML-döntéseket fejezi ki, még akkor is, ha az adateszközök

varázslói eltérnek. Őrizze meg együtt az eredeti adatok hash-ét, az előkészített felosztási jegyzéket, a pontos
adateszköz-azonosítókat
és verziókat, a feladat/környezetét,/a modellazonosítókat, az értékelést és a takarítás adatait./2026. december 11-én a teljes böngészős végigvezetés feltöltötte az előkészített betanítási

adatokat, létrehozta a javított, egész típusú célváltozóval rendelkező eszközverziót, és beküldött egy korlátozott
Studio-feladatot. A feladat körülbelül 12 perc alatt befejeződött. A ranglistán két
RandomForest-próba és egy győztes VotingEnsemble szerepelt, keresztvalidációs
súlyozott AUC-értéke
0.7644 volt. A győztes metrikáit, MLflow-fájljait és futásidejű metaadatait **0.7644**. megvizsgálták, mielőtt a Studión keresztül regisztrálták.
A nyers zavarossági mátrix a három validációs hajtás eredményeit összegezte. A sorok a tényleges,

az oszlopok az előre jelzett címkéket mutatják:
Tényleges osztály

| Előre jelzett 0 | Előre jelzett 1 | Az 1. osztály esetén a |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

visszahívás **az észlelt tényleges pozitív esetek aránya:** 49,35%, azaz
`38 / (39 + 38)`Ez hasznos figyelmeztetés arra, hogy ne csak az **49.35%**. AUC alapján ítéljük meg a modellt. Ezek a darabszámok a betanítás keresztvalidációs sorait írják le,
nem a 60 soros, visszatartott tesztkészletet. Az összevont darabszámokból számított arányok
eltérhetnek a Studio által a hajtásonkénti metrikákból számított átlagoktól is.
A végpontvarázslót külön vizsgálták meg: az Entra-hitelesítés és az egyéni

pontozási szkript elérhető volt, de a pontos, összeállított futtatókörnyezet nem szerepelt a listán.
A jóváhagyott SDK-s tartalékmegoldás a Studióban regisztrált modellt telepítette a kurzus
adapterével és a pontos futtatókörnyezettel. Az SDK-meghívás és a hitelesített HTTPS is ugyanazt a 60 visszatartott előrejelzést adta vissza. A hiányzó oszlopokat tartalmazó és a túl nagy egész számokat küldő kéréseket
HTTP 424-es és 400-as modellállapottal utasította el a rendszer; ezek nem számítottak előrejelzésnek.
Az érintetlen visszatartott tesztkészleten a pontosság
71,67% volt,

szemben a **71.67%**, 68,33%-os többségi osztályra épülő alapértékkel. A haláleset osztályának visszahívása **68.33%**
26,32% ( **26.32%** (5 eset a 19-ből););
a haláleset nélküli osztályé **92.68%** (92,68% ()38 a 41-ből). Ezek eltérő sorokra vonatkozó
és a fenti keresztvalidációs eredményektől különböző metrikák. Csak az osztálycímkéket
gyűjtötték össze, ezért nem számítottak visszatartott AUC-értéket.

A natív Teszt lapot a telepítés után vizsgálták meg. A felhasználó által indított kérés
a következő üzenetet jelenítette meg: **Failed to test model: Network Error**, ezért a böngészőből végzett következtetés
a sikeres szolgáltatásellenőrzések ellenére továbbra sem igazolt. Ez nem jelenti azt, hogy
a telepítés csak a felületen történt, vagy hogy a teljes folyamat sikeres volt a felületen. A különálló
SDK-val betanított modell eredményeit lásd a 19. leckében. A saját kvótát, jogosultságokat, környezet
kompatibilitását, telepítését, költségeit és takarítását továbbra is ellenőrizni kell; egy
korábbi ellenőrzés nem jelent garanciát vagy klinikai validációt.

## Gyakorlás

Végezze el a [feladatot](assignment.md). Ha nincs felhőhozzáférése, nyújtson be
adatkezelési szerződést és megjegyzésekkel ellátott konfigurációs tervet, és jelölje kifejezetten blokkoltként az éles lépéseket;
ne találjon ki képernyőképeket vagy metrikákat.

További háttérismeretekért a klasszikus gépi tanulásról tekintse meg a Microsoft
[ML for Beginners osztályozási tananyagát](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
. Ez kiegészíti az értékelési fogalmakat, de nem módosítja a lecke platformját.

Egy különálló, opcionális témaként fedezze fel a Microsoft
[Generative AI for Beginners tananyagát](https://github.com/microsoft/generative-ai-for-beginners).
. A generatív MI-alkalmazásokról szóló leckéi nem helyettesítik ezt a klasszikus Azure ML
Studio-kísérletet, és nem egészítik ki a feladat követelményeit.

## Megoldás végigvezetése

Hasonlítsa össze a konfigurációját a táblázattal és a 19. leckében található, korlátozott feladatbeállításokkal
[a 19. leckében](../19-Azure/README.md). A referencia helyi kérésellenőrzéseket
és egy opcionális, védett Azure-munkafolyamatot is tartalmaz. Egy másik győztes algoritmus vagy
előrejelzés önmagában nem hiba.

Ehelyett ellenőrizze, hogy a célváltozó/és a jellemzők helyesek-e, a tesztkészletet valóban visszatartották-e,
a metrikák véges értékűek-e, rögzítették-e a származási adatokat, és ellenőrizték-e a takarítást. A hiányzó kvótát
vagy a sikertelen betanítási futást őszintén dokumentálni kell.

## Tudásellenőrzés

1. Miért kell kihagyni az utánkövetéses mérést az alapmodell előrejelzéséből?
2. Miért nem bizonyítja a magas validációs AUC a klinikai hasznosságot?

## A fejezet összefoglalása

Összekapcsolta az adatkészlettel kapcsolatos döntéseket a Studio AutoML-munkafolyamatával, és megtanulta
megkülönböztetni a kis oktatási kísérletet az éles rendszertől. A
következő leckében ugyanezeket a döntéseket a támogatott SDK v2 használatával fejezi ki.

[Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Áttekintés és önálló tanulás

A források áttekintése: 2026. december 11.:

- [Az AutoML konfigurálása](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Felügyelt MLflow-végpontok és bemeneti formátum](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Online végpontok hitelesítése](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [UCI-adatkészlet és forrásmegjelölés](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

A tár régebbi képernyőképei történeti illusztrációk, nem bizonyítékai a jelenlegi
felületi viselkedésnek. Ez nem jelenti az Azure Container Instances kivezetését;
a kurzus mostantól hitelesített, felügyelt végpontokat választ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->