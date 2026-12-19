# Adattudomány a felhőben: Azure Machine Learning SDK v2

## Bevezetés

A 18. leckében az Azure Machine Learning Studióval írtál le egy betanítási
kísérletet. Itt ugyanezt a klasszikus táblázatos osztályozási feladatot írod le
Pythonban. A platform továbbra is **Azure Machine Learning**, nem pedig egy másik AI
szolgáltatás.

Kezdd helyben: bejelentkezés és költségek nélkül ellenőrizheted az adatokat és hozhatsz létre SDK-objektumokat. A betanítás és az opcionális üzembe helyezés külön, kifejezetten
engedélyezett lépések.
Az offline ellenőrzések nem bizonyítják, hogy egy felhőbeli feladat vagy végpont **működik
..**

[Óra előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Tanulási célok

Az életciklus adatgyűjtési, elemzési és karbantartási szakaszait Azure ML-eszközökhöz
kapcsolod. A verzió egy elnevezett pillanatfelvétel, amely lehetővé teszi
annak azonosítását, hogy mely bemenetek hoztak létre egy eredményt.

A lecke végére előkészíthetsz egy adatszivárgást elkerülő adathalmaz-felosztást, leírhatsz egy korlátozott AutoML
feladatot, nyomon követheted az adatok, a/feladat, a/környezet és a/modell leszármazási láncát, valamint elmagyarázhatod, hogyan tesztelhető és
távolítható el egy opcionális, hitelesített felügyelt végpont.

## Az alapok

A célváltozó `DEATH_EVENT` jelentése: **a szívelégtelenségben szenvedő betegek körében a követési időszak alatti halálozás
.**. Nem szívrohamot vagy a szívelégtelenség kialakulását jelenti. Ez a
kis, múltbeli adathalmaz oktatási célokat szolgál, nem diagnózisra, triázsra vagy kezelésre való.
A változó hosszúságú követési időszakok és a kiválasztott populáció korlátozzák az általánosíthatóságot.

A `time` (követési időtartamot) kihagyjuk a prediktorok közül, mert az nem ismert a
tervezett kiindulási előrejelzés időpontjában. A kihagyása nem teszi ezt a gyakorlatot
validált klinikai modellé. Lásd a [18. leckét](../18-Low-Code/README.md) a
jellemzők jelentéséért, a forrásmegjelölésért és a Studio megfelelő beállításaiért.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Helyi környezet előkészítése

A jegyzetfüzetekhez használd a kurzus Python-környezetét. Telepítsd a további
[felhőprofil](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) csomagot elkülönített környezetbe, ne a
éles alkalmazást futtató környezetbe. A Python 3.10–3.13 megfelel ezeknek a
klienscsomag-követelményeknek; a távolról felügyelt AutoML betanítási környezet
ettől különbözik.

A 2026. december 11-én ellenőrzött stabil, nyilvános kiadások **a következők:** .
`azure-ai-ml==1.35.2` és `azure-identity==1.27.1`. Az „SDK v2” az API-generációt jelöli;
a csomag `1.x` verziója **nem** teszi azt SDK v1-gyé. Az elavult
`azureml.core`/`azureml-sdk` útvonalat nem használjuk. Ne másold ennek `AutoMLConfig`,
`AciWebservice` vagy `Model.deploy` példáit ebbe a jegyzetfüzetbe.

A `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Ezek a tesztek tényleges SDK-entitásokat hoznak létre és szerializálnak, hálózati kapcsolat nélkül.
A hibás pontozási bemeneteket is elutasítják. Nem hitelesítenek, nem küldenek be
feladatokat, és nem ellenőrzik a szolgáltatásengedélyeket.

### Az adatok beszerzése és előkészítése

Töltsd le az [UCI Heart Failure Clinical Records ZIP-fájlt](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
és csomagold ki `heart_failure_clinical_records_dataset.csv` a `artifacts/source`.
Másik lehetőségként szerezd be ugyanazokat a bájtokat a [kurzus Kaggle-tükréről](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Ne tölts fel személyes betegadatokat. A forrásbájtok SHA-256-ellenőrzőösszegét ezzel vetettük össze:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Az [előkészítő szkript](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) ellenőrzi ezt az ellenőrzőösszeget, a 13 forrásoszlopot, a véges numerikus értékeket, a 299 sort és a célváltozó értékeinek darabszámát:
239 sort a tanítóhalmazban és 60-at a teszthalmazban, egy-egy (203 nulla, 96 egy).
Egy eltérő letöltést ki kell vizsgálni, nem szabad észrevétlenül 1-es verzióként elfogadni.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

239 tanítósort és 60 visszatartott sort ír ki, mindegyik CSV mellé egy `MLTable` fájlt,
`request.json` valamint egy `data-manifest.json`fájlt. Az MLTable leírja, hogyan kell beolvasni a táblázatot.
Mindkét fájl kifejezetten egész számmá alakítja a `DEATH_EVENT` változót: a CSV szövege nem
deklarál oszloptípusokat, a Studio pedig elutasítja az osztályozáshoz használt, következtetett decimális célváltozókat.
Ez a beolvasási utasítás nem írja át a CSV-értékeket.
Az SDK csak akkor tölti fel a mappát, ha kifejezetten regisztrálod az adatokat.

A felosztás véletlenmagja 42, célosztályonként; a teszthalmazban 19 pozitív eset van.
A teszthalmazt ne használd modellválasztáshoz. Az előkészített CSV-k 11 kiindulási
prediktort tartalmaznak a célváltozón kívül; egyikben sincs benne a `time`.

### A jegyzetfüzetek megnyitása

Futtasd [az útmutató jegyzetfüzetet](notebook.ipynb) ebből a lecke könyvtárából. Kizárólag a kérés formátumának tesztelésére szolgáló szintetikus bemenettel indul, nem klinikai
bizonyíték szimulálására. Futtasd
a referencia-jegyzetfüzetet [a](solution/notebook.ipynb) innen; ez kifejezetten megkeresi a szülő segédfájlt és az összetevőket. `solution`;
Az összes referencia-jegyzetfüzetbeli felhőkapcsoló alapértelmezett értéke

. Hagyd kikapcsolva őket, amíg nem teljesül a `False`következő engedélyezési feltétel. A felhőműveletek engedélyezése után ne használd a „Run all” parancsot.
2. Kis léptékű betanítás engedélyezése

## Használj meglévő, kifejezetten jóváhagyott Azure ML-munkaterületet. Bejelentkezés előtt egyeztesd az előfizetést,

az erőforráscsoportot, a régiót, a rendszergazda által jóváhagyott engedélyeket, a CPU-kvótát és a
pénzügyi keretet. A jegyzetfüzet nem hoz létre munkaterületet és nem
oszt ki szerepköröket. Kérd meg a rendszergazdát, hogy csak a szükséges munkaterületi
adatfeladat-,/számítási és
szükség esetén (végpontműveletekhez adjon hozzáférést, ne teljes előfizetésre kiterjedő Owner-hozzáférést.) Az engedélyezés után hitelesítsd magad a gépeden az Azure CLI-vel, és válaszd ki

a jóváhagyott előfizetést. A referencia ezt használja:
így `AzureCliCredential` a szándékos bejelentkezést használja, nem próbálkozik más, nem kapcsolódó hitelesítő adatokkal. Állítsd be a
és a
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` változót
`AZUREML_TRAINING_SKU` a helyi rendszerhéjban. Ezek az azonosítók konfigurációs értékek,
nem titkok; soha ne helyezz el hozzáférési tokent vagy hitelesítő adatot jegyzetfüzetben.

Az SKU kiválasztása tudatos döntés, amelyet a régiós elérhetőség, a memória, az ár és a kvóta ellenőrzése előz meg. Egy CPU-méret, például a
csak példa, nem `Standard_DS3_v2` ígéret a rendelkezésre álló kapacitásra vagy a rögzített árra.
Beállítás

| A kurzus alapértelmezése | Indoklás | Betanítási csomópontok |
| --- | --- | --- |
| Minimum 0, maximum 1 | Az üresjárati betanítási számítási kapacitás leállítása. | Üresjárati automatikus leállítás |
| 120 másodperc | Az állandóan bekapcsolt minimális csomópont elkerülése. | Próbafuttatások párhuzamossága |
| Kísérletenkénti időkorlát | 1 | A párhuzamos betanítás korlátozása. |
| AutoML-időkorlát / próbafuttatási időkorlát | 20 / 5 perc | A keresés korlátozása; hasznos modell nem garantált. |
| Próbafuttatások / validációs hajtások | 3 / 3 | Kis keresési tartomány, keresztvalidációval, kizárólag a betanítási adatokon. |
| Ensemble / magyarázhatósági feladatok | Kezdetben letiltva | A fő időkorláton kívüli további munka elkerülése. |
| Jegyzetfüzethez használt számítási példány | Nem szükséges | Másik virtuális gép bérlése helyett helyben végezd a vezénylést. |
| Online üzembe helyezés | Kikapcsolva | A létrehozott következtetési erőforrás üresjáratban is költséggel járhat. |

Az időkorlátok nem jelentenek pénzügyi plafont: a várólista,/a létrehozás, a tárolás és a takarítás
meghosszabbíthatja az eltelt időt. A referencia ezenfelül leállítja a befejezetlen betanítási feladatot
30 perces helyi megfigyelési idő után. Kövesd nyomon a Cost Managementben és a
Studio-ban a feladatot; a jegyzetfüzet leválasztása **nem** állítja le a távoli munkát.

## 3. A feladat összeállítása, vizsgálata és nyomon követése

A segédfüggvény úgy állítja össze a feladatot, hogy közben nem küld semmit az Azure-ba. Kezdd egy kis objektummal:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

A referencia a feldolgozott mappát kifejezetten verziózott MLTable-ként regisztrálja,
majd az e függvénynek átadja a visszakapott eszközazonosítót. Osztályozást használ,
`AUC_weighted` háromhajtásos keresztvalidációval. Az AUC a küszöbértékek szerinti rangsorolást méri;
nem kalibrált egyéni valószínűség, és nem jelent klinikai jóváhagyást.
Vizsgáld meg az osztályonkénti visszahívást, a zavarmátrixot és a populáció korlátait is.

Egy **Befejeződött** állapotú szülőfeladat után a Studio **Modellek + gyermekfeladatok** nézetében vizsgáld meg
a kiválasztott próbafuttatást. Jegyezd fel a gyermekfeladat pontos nevét és egy véges, 0 és 1 közötti elsődleges metrikát.
Ne válassz a visszatartott teszteredmények megtekintése alapján. A referencia
szándékosan arra kér, hogy vizsgáld meg ezt a gyermekfeladatot, ahelyett, hogy
egy második helyi AutoML-/MLflow-futtatókörnyezetet vezetne be.

Az **Kimenetek + naplók**, részen ellenőrizd, hogy a `outputs/mlflow-model` mappa tartalmazza a
`MLmodel`fájlt, a modellaláírást és a `conda.yaml`fájlt. A jegyzetfüzet
ezt a mappát regisztrálja, nem egy találomra kiválasztott pickle-fájlt, kifejezett modellnévvel és verzióval.
Ezután a modell-eszköz API-ján keresztül letölti a regisztrált modellt, majd ellenőrzi
a jellemzők aláírását, a függőségi fájl helyét és a fájlok hashértékeit anélkül, hogy
visszafejtené a pickle-fájlt. Ezzel elkerüli a `jobs.download()`használatát is, amely belsőleg meghívja
a nem támogatott gyermekfeladat-lekérdezést egyes AutoML-futtatások esetén.
Ellenőrzi, hogy a kiválasztott feladat befejezett gyermekfeladatként szerepel-e a szülő alatt.
Egyes AutoML-gyermekfeladatok felsorolhatók az SDK-val, de nem kérdezhetők le a
`jobs.get(child_name)`segítségével. A referencia a felsorolást használja, nem ezt a nem támogatott
lekérdezést. Ha a felsorolásból hiányzik a környezet, másold át a Studio-ból a kiválasztott feladat feloldott, verziózott
környezet **hivatkozását** a `REVIEWED_ENVIRONMENT_ID`.
mezőbe. Ne helyettesítsd találomra megadott verzióval vagy `latest` címkével.

A referencia megkeresi a környezet pontos verzióját a nyilvántartásban vagy az
aktuális munkaterületen; a megfelelő formátumú, de nem létező azonosító nem elegendő.
A feloldott környezetazonosítót és annak eredetét az adatok, a szülőfeladat,
a gyermekfeladat és a modell azonosítója mellett rögzíti a `lineage.json`fájlban. Őrizd meg a környezet
definícióját, a generált betanítási kódot és a modell függőségi fájljait a futtatás
bizonyítékaival együtt. Nem állítjuk, hogy a kézzel ellenőrzött környezethivatkozást
az SDK automatikusan következtette ki.

A referencia nem engedi felülírni a már létező `lineage.json`fájlt. Mielőtt
újabb futtatást indítanál, fejezd be és ellenőrizd a takarítást, majd őrizd meg az igazoló bizonylatot a futtatás
azonosítója alatt, a bizonyítékokat tartalmazó könyvtáradban. Soha ne törölj egy befejezetlen bizonylatot csak azért, hogy megkerüld
ezt az ellenőrzést; ez segít megtalálni az erőforrásokat egy sikertelen jegyzetfüzet-munkamenet után.

Az AutoML választja ki a felügyelt betanítási környezetet; a helyben rögzített SDK-verzió nem
rögzíti a távoli futtatókörnyezetet. Ne írd felül kitalált „latest” lemezképpel.
A szigorúan reprodukálható újratanításhoz ellenőrizd az exportált betanítási kódot és
a feloldott környezetet, mielőtt külön parancsfeladatot állítanál össze.

## 4. Opcionális, felügyelt HTTPS-következtetés és takarítás

A referencia egy regisztrált MLflow- `python_function` modellt párosít egy
[kifejezett pontozási adapterrel](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) és a feloldott betanítási
környezettel. Ehhez az AutoML-példához használd a megfelelő, Microsoft által összeállított
környezetet, és ellenőrizd, hogy támogatja-e az exportált modellt és a következtetési
kiszolgálót. Ne találj ki címkét a lemezképhez, és ne telepíts csomagokat nem ellenőrzött
konténer-összeállításba.

Ez a dokumentált egyéni pontozási útvonal, nem automatikus, kód nélküli környezet
generálása. Az adapter egyszer betölti az ellenőrzött modellt, kiolvassa a jellemzőneveket
a modell aláírásából, ellenőrzi a kéréseket, és numerikus osztálycímkéket ad vissza.
Nem telepít csomagokat. Egyedül a betanítási környezet megadása nem bizonyítja, hogy
egy automatikusan létrehozott következtetési konténer el fog indulni.

Ellenőrizd a [felügyelt végpont kvótatartalékát](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
ne csak egy virtuális gép magjainak számát. A 20%-os példánytartalékot igénylő SKU-k esetén
felfelé kerekítve egy példányhoz két példányra elegendő kvóta kell. Egy négymagos DS3_v2
példányhoz ezért az ellenőrzés során nyolc elérhető családi mag kellett, nem hat. Olyan
jóváhagyott SKU-t válassz, amely megfelel a futásidejű memóriaigénynek és a tényleges kvótának;
ne kerüld meg ezt az ellenőrzést, és ne feltételezd, hogy egy kisebb példány mindig működni fog.

A segédfüggvény az üzembe helyezés előtt újra ellenőrzi a letöltött összetevők hashértékeit. Ellenőrizd a
modell aláírását, mielőtt elküldöd az előkészített `input_data` JSON-t. A generált
pontozó szkript `Inputs` burkolóformátuma **más** szerződés.

Külön jóváhagyott kiszolgálási kvóta és/költségkeret birtokában állítsd be a `AZUREML_SERVING_SKU` változót, és
engedélyezd az üzembe helyezést. A felügyelt végpont Microsoft Entra-hitelesítést
(`aad_token`)és HTTPS-t használ, egy példánnyal. A hívó identitásnak rendelkeznie kell a megfelelő végpont-pontozási
engedéllyel is. Ne kapcsold ki a TLS-ellenőrzést, és ne írasd ki a bearer tokeneket.
A jegyzetfüzet ellenőrzi az HTTPS-pontozási URI-t, meghívja a megadott
üzembe helyezést, és bemeneti elemenként egy 0 vagy/1 értéket ellenőriz. Nem ígér
konkrét címkéket. A hiányzó oszlopokat tartalmazó kéréseknek el kell bukniuk az ellenőrzésen; az Azure közvetlenül HTTP 400-at vagy
422-t adhat vissza, de HTTP 424-et is, modellhibát jelző fejlécben/422-vel. A hitelesítési hibák nem számítanak sikeres hibásbemenet-tesztnek.
400/Sikertelen üzembe helyezés esetén a segédfüggvény a takarítás előtt megpróbálja helyben elmenteni a diagnosztikai naplókat.
Tartsd ezeket bizalmasan. A konténerindítás hibáját futásidejű diagnosztikával kell
kivizsgálni, nem gyengébb hitelesítéssel vagy azzal a feltételezéssel, hogy a kvóta a hiba oka.
A visszatartott címkéket egyszer használd a pontosság és az osztályonkénti visszahívás jelentéséhez,

a többségi osztály alapértékével és a kis tesztmérettel együtt. Ha újra és újra
ehhez a teszthalmazhoz hangolod a modellt, az újabb validációs halmazzá válik. Az opcionális modellmagyarázatok
további munkát igényelnek, és az illesztett modellt magyarázzák, nem az ok-okozati összefüggéseket.
Sikertelenség esetén is futtasd le a referencia kifejezetten megerősített takarítását. Ez

csak az adott futtatás egyedi nevével és tulajdonosi címkéivel rendelkező végpontot és betanítási fürtöt törli.
A végpont törlése az üzembe helyezéseket is eltávolítja. Erősítsd meg a törlést,
és ellenőrizd a Studio-ban a futó feladatokat, csomópontokat és az esetleg külön létrehozott számítási
példányokat. A modell-,
adat-/eszközök, feltöltött blobok, nyilvántartásbeli lemezképek és naplók megmaradhatnak, és költségekkel járhatnak.
Egy eszköz archiválása nem törli a tárolt bájtjait. Teljes erőforráscsoportot csak külön jóváhagyott,
dedikált erőforrásokra vonatkozó takarítási folyamat keretében törölj; ne ezt a jegyzetfüzetet használd erre.
Az Azure ML

munkaterületének késleltetett törlése [megőrizheti a metaadatokat, és 14 napra lefoglalhatja a törölt munkaterület nevét. Egy](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
erőforráscsoport eltávolítása nem jelenti azt, hogy a név azonnal újra felhasználható.
Külön engedélyezett, eldobható munkaterület esetén ellenőrizd a végleges törlést,
mielőtt **eltávolítod** az erőforráscsoportját; soha ne véglegesíts egy meglévő
megosztott munkaterületet a névütközés/megkerüléséhez.
.

## Összeállítás

Most már két különböző bizonyítéktípussal rendelkezik&#58; helyi séma/API&#45;ellenőrzések és,
kizárólag engedélyezett végrehajtás után, az élő szolgáltatás eredményei&#46; Rögzítse őket külön&#46;
A forrás hashét, a levezetett felosztások hashértékeit, a pontos eszközöket,/környezetet/feladatazonosítókat,
metrikát, modellaláírást, válaszformátumot és törlési igazolást együtt őrizze meg&#46;

2026&#46; december 11&#45;én az elkülönített, klasszikus Azure ML&#45;ellenőrzések elvégezték az adatok regisztrálását,
mindhárom korlátozott AutoML&#45;próbát, a modell regisztrálását és öt
letöltött modellfájl ellenőrzését&#46; A kifejezetten erre készült pontozóadapter egy DS2_v2
a feloldott, Microsoft által gondozott környezettel konfigurált példányon futott, és 60
numerikus előrejelzést adott vissza hitelesített HTTPS&#45;végponton keresztül&#46;

A visszatartott adatokon mért pontosság **70%**, volt, szemben a **68.3%** többségi osztályú
alapértékkel&#46; A halálozási osztály visszahívása mindössze **36.8%**; volt; a nem halálozási osztályé
**85.4%**. volt&#46; A tanítás során mért, keresztvalidációs AUC&#45;érték, amely **0.7738** 0&#46;7738 volt, egy másik metrika
más sorokon&#46; Ezek a kis mintás eredmények nem jelentenek klinikai validálást&#46;

Az első hibás kérés ellenőrzése feltárta, hogy az SDK hibásan dolgozza fel a hibát, mert
az adapter kódot és üzenetet tartalmazó objektum helyett hibaüzenetet adott vissza&#46;
A javítás után egy korlátozott, élő utóellenőrzés az SDK&#45;n keresztüli
meghívást és a közvetlen, hitelesített HTTPS&#45;kérést is ellenőrizte&#46; Mindkettő ugyanazt a 60 előrejelzést adta vissza
érvényes bemenet esetén&#46; A hiányzó oszlopot tartalmazó és a túl nagy egész számot tartalmazó kérések egyaránt
HTTP 424&#45;es kódot adtak vissza, 400&#45;as modellállapottal és strukturált `InvalidRequest` hibával&#46; Itt a
424 azt jelzi, hogy a modell elutasította a bemenetet; ezek várt elutasítási
ellenőrzések, nem sikeres előrejelzések és nem hitelesítési hibák&#46;

Az utóellenőrzés az ellenőrzött modellt és a pontosan előre összeállított környezetet használta újratanítás
nélkül, pontozóforrásának hashértéke pedig megegyezett a közzétett adapterével&#46; A
végpontot és a dedikált munkaterületet eltávolították, a hiányukat pedig erőforráscsoport&#45;szinten
függetlenül is ellenőrizték&#46; A korábbi, konténerindítási és kiszolgálási kvótával kapcsolatos hibák
valódi, korábban bekövetkezett hibák maradnak, nem várt negatív tesztek&#46;

Egy különálló, teljes böngészős bemutató ezt követően létrehozta a verziózott tanítási
eszközt, befejezett egy korlátozott, Studio által beküldött feladatot, és megvizsgálta annak metrikáit,
zavarmátrixát, öt MLflow&#45;fájlját és futásidejű metaadatait&#46; A nyertes
VotingEnsemble modellt a Studio felületén keresztül regisztrálták&#46; Keresztvalidációs AUC&#45;értéke
**0.7644**; 0&#46;7644 volt; ezt a futást ne keverje össze a fent értékelt, SDK&#45;val tanított modellel&#46;
Lásd [a 18&#46; lecke bemutatóját](../18-Low-Code/README.md#putting-it-together)
a felhasználói felület beállításáról és az eredmények értelmezéséről&#46;

A speciális végpontvarázsló Entra&#45;hitelesítést és egyéni pontozást tett elérhetővé,
de a gondozott környezeteket tartalmazó választólistája nem sorolta fel a modell feloldott verzióját&#46;
A verziózott regisztrációs oldal továbbra is elérhető maradt&#46; Egy jóváhagyott SDK&#45;s tartalékmegoldás
telepítette ezt a pontos környezetet és a változatlan adaptert a
Studio&#45;ban regisztrált modellel&#46; Az SDK&#45;meghívás és a hitelesített HTTPS ismét egyező
60 előrejelzést adott vissza, és mindkét hibás bemeneti eset HTTP 424&#45;et adott vissza
400&#45;as modellállapottal és `InvalidRequest`.

ennél a Studio&#45;ban tanított modellnél a visszatartott adatokon mért pontosság **71.67%** 71&#46;67% volt, szemben a
68&#46;33%&#45;os **68.33%** alapértékkel&#46; A halálozási osztály visszahívása **26.32%** 26&#46;32% volt, a nem halálozási osztályé pedig
92&#46;68%&#46; **92.68%**. A nagyobb pontosság nem jelentette azt, hogy jobban felismerte
a halálozási osztályt&#46; Ezek az eredmények a különálló VotingEnsemble&#45;futáshoz tartoznak,
nem a korábbi, SDK&#45;val tanított RandomForest modellhez&#46; A gyűjtött osztálycímkékből nem számítottak ki
visszatartott adatokon mért AUC&#45;t&#46;

A Studio natív **Tesztelés** lapja a telepítés befejeződése után jelent meg&#46; Az ottani
felhasználó által indított, egysoros kérés ezt jelenítette meg&#58; **Failed to test model: Network Error**,
noha ugyanez a kérés hitelesített HTTPS&#45;en keresztül sikeres volt&#46; A böngészőben végzett
következtetés ezért nincs ellenőrizve; a szolgáltatás sikere nem teszi semmissé a felhasználói felület
hibáját&#46; Ne váltson észrevétlenül futtatókörnyezetet, ne kapcsolja ki a hitelesítést, és ne gyengítse
a böngésző védelmét&#46; Minden futáshoz őrizze meg a korlátozott hatókörű törlési igazolásokat; a végleges
felhőszámlázás még nincs ellenőrizve&#46;

## Gyakorlási idő

Végezze el a [feladatot](assignment.md)&#46; Azure&#45;hozzáférés nélkül adja be a helyi
ellenőrzéseket és egy felülvizsgált feladatleírást, és jelölje egyértelműen blokkoltként az élő lépéseket&#46;
Ez hasznos bizonyíték, de nem állítás egy telepített modellről&#46;

Hasonlítsa össze a besorolásról és az értékelésről szóló magyarázatát a Microsoft
[kezdőknek szóló gépi tanulási besorolási leckéivel](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Ez a kiegészítő, klasszikus gépi tanulási anyag nem helyettesíti az Azure ML&#45;platformot&#46;

Ha később generatív MI&#45;alkalmazásokat szeretne létrehozni, a Microsoft
[Generatív MI kezdőknek](https://github.com/microsoft/generative-ai-for-beginners)
című anyaga egy különálló, választható tanulási útvonal&#46; Az ottani modellek és alkalmazás&#45;munkafolyamatok
nem helyettesítik ennek a leckének a klasszikus Azure ML SDK v2&#45;kísérletét&#46;

## Megoldás bemutatása

A [referencianotebook](solution/notebook.ipynb) külön kezeli az előkészítést, a tanítást,
a kiválasztást,/a regisztrálást, a telepítést és a törlést&#46; Minden szakasz engedélyezése előtt olvassa el a magyarázó cellát&#46;
A segédfüggvény közös az útmutatót követő notebookkal, így
a kérés törzsét leíró sémájuk és biztonságos feladatbeállításaik nem térhetnek el egymástól&#46;

A várt helyi eredmények&#58; 239/tanítási és 60/tesztsor, célváltozó nélküli/utólagoszlopok
a kérésekben, valamint sikeres offline tesztek&#46; Az élő nyertesek, metrikák és előrejelzési
címkék a futástól függenek; a hibákról és az elérhetetlen kvótáról be kell számolni&#46;

## Tudásellenőrzés

1. Miért csökkenti a&#40;z&#41; `time` kizárása az előrejelzéskori adatszivárgást anélkül, hogy bizonyítaná a klinikai érvényességet?
2. Milyen költségek maradhatnak azután, hogy a nulla minimális példányszámú tanítási fürt tétlenné válik?

## A fejezet összefoglalása

Az adatokat leíró szerződést összekapcsolta egy korlátozott, verziózott AutoML&#45;munkafolyamattal, és megtanulta,
hol ér véget a helyi bizonyíték&#46; A következő, 20&#46; leckében azt vizsgáljuk meg, hogyan kérdőjelezhetők meg
a valós alkalmazásokból származó bizonyítékok&#46;

[Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Források és verziók áttekintése

Áttekintve&#58; 2026&#46; december 11&#46;&#58;

- [Az Azure ML kiadási előzményei](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) és az [Azure Identity kiadási előzményei](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md)&#58; a fentiek a jelenlegi stabil kliensverziókat rögzítik; a még ki nem adott verziók nem telepítési célpontok&#46;
- [PyYAML&#45;kiadások](https://github.com/yaml/pyyaml/releases)&#58; a rögzített elemző beolvassa az exportált modell&#45;metaadatokat a következővel&#58; `safe_load`; a profil nem teljes, tranzitív függőségeket is rögzítő lockfile&#46;
- [Az AutoML konfigurálása SDK v2&#45;vel](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2)&#58; MLTable, besorolás és korlátozások&#46;
- [Hivatalos, táblázatos AutoML&#45;példa](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing)&#58; gyermekfeladatok és létrehozott műtermékek; az adatkészlete eltér a miénktől&#46;
- [MLflow felügyelt végpontokra vonatkozó útmutató](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2)&#58; regisztrált modellek, kód nélküli és kifejezett egyéni pontozás, valamint `input_data`.
- [Végpont&#45;hitelesítés](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) és [munkaterület&#45;engedélyek](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [SDK v1 támogatásáról szóló értesítés](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1)&#58; a támogatás 2026&#46; június 30&#45;án véget ért; ez nem jelenti azt, hogy minden meglévő v1&#45;feladat futása leállt&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->