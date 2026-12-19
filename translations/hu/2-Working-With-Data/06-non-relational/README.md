# Munka adatokkal: nem relációs adatok

|![ Sketchnote készítette: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Munka NoSQL-adatokkal – _Sketchnote készítette: [@nitya](https://twitter.com/nitya)_ |

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Az adatok tárolása nem korlátozódik a relációs adatbázisokra. Ez a lecke a nem relációs adatokra összpontosít, és a táblázatok, valamint a NoSQL alapjait tárgyalja.

## Tanulási célok és előfeltételek

Az 05. leckében tanultakra építve hasonlítsa össze a táblázatos munkafüzeteket a JSON-dokumentumokkal, számítsa ki a nyereséget cellahivatkozásokkal, és szűrje a dokumentumok mezőit. A táblázatos feladathoz Excelre vagy LibreOffice Calcre lesz szüksége. Az opcionális, helyi Cosmos DB-feladat platformfüggő követelményei alább olvashatók, és nem igényel Azure-előfizetést.

## Táblázatok

A táblázatok jól ismert megoldást kínálnak az adatok tárolására és feltárására anélkül, hogy előbb adatbázist kellene beállítani. Ebben a leckében megismerheti az alapvető összetevőiket, képleteiket és függvényeiket. A példák Microsoft Excelt használnak; más táblázatkezelő alkalmazások gyakran hasonló funkciókat kínálnak más néven.

![Üres Microsoft Excel-munkafüzet két munkalappal](../../../../translated_images/hu/parts-of-spreadsheet.120711c82aa18a45.webp)

A táblázat egy fájl, amely elérhető a számítógép, az eszköz vagy a felhőalapú fájlrendszer fájlrendszerében. Maga a szoftver lehet böngészőalapú alkalmazás, vagy olyan alkalmazás, amelyet számítógépre kell telepíteni, illetve appként le kell tölteni. Az Excelben ezeket a fájlokat **munkafüzeteknek** is nevezik, és a lecke további részében ezt a szóhasználatot alkalmazzuk.

Egy munkafüzet egy vagy több **munkalapot**, tartalmaz, amelyeket fülek jelölnek. A munkalap **cellákból**, áll, amelyek értékeket vagy képleteket tartalmaznak. A cella egy sor és egy oszlop metszéspontja: az oszlopok betűjelölést, a sorok számjelölést kapnak. Például a `B3` a B oszlop 3. sorában lévő cella. A fejléc cellái írják le, hogy mit jelentenek egy sor vagy oszlop értékei.

E fogalmak gyakorlásához a mellékelt készletpéldát használjuk, amelyet eredetileg a [Microsoft-sablonok](https://templates.office.com/).

### Készlet kezelése 

Az „InventoryExample” nevű táblázatfájl egy formázott készletnyilvántartás, amely három munkalapot tartalmaz. A fülek felirata „Inventory List”, „Inventory Pick List” és „Bin Lookup”. Az Inventory List munkalap 4. sora a fejléc, amely leírja az egyes fejlécoszlopok celláinak értékét.

Nyisson meg egy másolatot ebből: `InventoryExample.xltm` az Excelben úgy, hogy a **makrók le vannak tiltva**. A képletek megtekintéséhez nincs szükség VBA-ra. LibreOffice Calcban vizsgálja meg a képleteket, de számítson némi formázási eltérésre; sem a fájl betöltése, sem a gyorsítótárazott érték megtekintése nem igazolja, hogy az újraszámítás megtörtént.

![Kiemelt képlet a Microsoft Excel egyik készletpéldájából](../../../../translated_images/hu/formula-excel.ad1068c220892f5e.webp)

Előfordul, hogy egy cella értéke más cellák értékeitől függ. Az Inventory List táblázat minden készletbeli tétel költségét nyilvántartja, de mi van akkor, ha a teljes készlet értékét szeretnénk megtudni? [**A képletek**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) műveleteket végeznek a cellák adataival; ebben a példában a készlet értékének kiszámítására szolgálnak. A táblázat az Inventory Value oszlopban képletet használ az egyes tételek értékének kiszámításához: megszorozza a QTY fejléc alatti mennyiséget a COST fejléc alatti cellákban szereplő költségekkel. Egy cellára duplán kattintva vagy kijelölve megjelenik a képlet. Észreveheti, hogy a képletek egy egyenlőségjellel kezdődnek, amelyet a számítás vagy művelet követ. 

![Kiemelt függvény a Microsoft Excel egyik készletpéldájából](../../../../translated_images/hu/function-excel.be2ae4feddc10ca0.webp)

Az Inventory Value oszlop összegzéséhez használja az Excel [**SZUM függvényét**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). A függvény egy elnevezett számítás; az **argumentumai** az általa használt értékek vagy cellatartományok. Például a `=SUM(D5:D10)` összeadja a D5–D10 cellák értékeit. A készletpéldában vizsgálja meg a `B3` képletét, hogy lássa, mely készletérték-cellák járulnak hozzá az összeghez.

## NoSQL

A NoSQL gyűjtőfogalom a nem relációs adatok tárolásának különféle módjaira; jelentése lehet „nem SQL”, „nem relációs” vagy „nem csak SQL”. Az ilyen típusú adatbázis-rendszerek négy típusba sorolhatók.

![Kulcs-érték adattár grafikus ábrázolása, amely négy egyedi numerikus kulcsot és a hozzájuk rendelt négy különböző értéket mutatja](../../../../translated_images/hu/kv-db.e8f2b75686bbdfcb.webp)
> Forrás: [Michał Białecki blogja](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[A kulcs-érték](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) adatbázisok egyedi kulcsokat párosítanak értékekkel; a kulcs egy értékhez rendelt egyedi azonosító. Ezeket a párokat [hash-tábla](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) segítségével tárolják, megfelelő hashfüggvénnyel.


![Gráf adattár grafikus ábrázolása, amely az emberek, érdeklődési köreik és helyszíneik közötti kapcsolatokat mutatja](../../../../translated_images/hu/graph-db.d13629152f79a9da.webp)
> Forrás: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[A gráf](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) adatbázisok az adatok közötti kapcsolatokat írják le, és csomópontok, valamint élek gyűjteményeként ábrázolhatók. A csomópont egy entitást képvisel, vagyis valamit, ami a valóságban létezik, például egy diákot vagy bankszámlakivonatot. Az élek két entitás közötti kapcsolatot jelölnek. Minden csomópontnak és élnek vannak tulajdonságai, amelyek további információkat adnak meg róluk.

![Oszlopos adattár grafikus ábrázolása, amely egy ügyfél-adatbázist mutat két oszlopcsaláddal: Identity és Contact Info](../../../../translated_images/hu/columnar-db.ffcfe73c3e9063a8.webp)

[Az oszlopos](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) adattárak az adatokat oszlopokba és sorokba rendezik, a relációs adatstruktúrákhoz hasonlóan, de minden oszlop oszlopcsaládoknak nevezett csoportokra van osztva. Egy oszlopban az összes adat összefügg egymással, és egy egységként kérdezhető le, illetve módosítható. 


### Dokumentumtárolók az Azure Cosmos DB-vel 

[A dokumentum](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) adattárak a kulcs-érték adattárak koncepciójára épülnek, és mezők, valamint objektumok sorozatából állnak. Ebben a részben a Cosmos DB-emulátorral ismerkedünk meg a dokumentum-adatbázisokkal. 

Az Azure Cosmos DB for NoSQL JSON-dokumentumokat tárol, és SQL-szerű lekérdezési nyelvet támogat. `SELECT` és `WHERE` ismerős lesz az [előző leckéből](../05-relational-databases/README.md), de ez nem ugyanaz az SQL-dialektus vagy relációs modell. A Cosmos DB-illesztések például egy elemen belül működnek, nem a tárolók között, ahogy a relációs illesztések a táblák között. A helyi Cosmos DB Emulatort fogjuk használni a dokumentumok importálásának és lekérdezésének gyakorlásához.

A dokumentum mezők és objektumértékek gyűjteménye; a mezők írják le, hogy mit jelöl az objektumérték. Az alábbi példa egy dokumentumot mutat be.

```json
{
    "firstname": "Eva",
    "age": 44,
    "id": "8c74a315-aebf-4a16-bb38-2430a9896ce5",
    "_rid": "bHwDAPQz8s0BAAAAAAAAAA==",
    "_self": "dbs/bHwDAA==/colls/bHwDAPQz8s0=/docs/bHwDAPQz8s0BAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f95-010a691e01d7\"",
    "_attachments": "attachments/",
    "_ts": 1630544034
}
```

A dokumentum érdekes mezői: `firstname`, `id`, valamint `age`. A többi, aláhúzásjeleket tartalmazó mezőt a Cosmos DB hozta létre.

#### Adatok feltárása a Cosmos DB Emulátorral

Használja helyben az **Azure Cosmos DB for NoSQL** emulátort, ne fizetős Azure-fiókot. A [hivatalos telepítési útmutató](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) Windows-telepítőt biztosít (64 bites Windows 10/vagy 11, illetve Windows Server 2019 rendszerhez; a telepítéshez rendszergazdai jogosultság szükséges, továbbá legalább 2 GB RAM és 10 GB lemezterület). Az útmutató alapján indítsa el az emulátort, és nyissa meg a helyi Data Explorert. Csak olyan gépre telepítse, amelyen jogosult tanúsítványokat és tűzfalszabályokat módosítani.

Linux- és/macOS-felhasználóként tekintse át az [emulátorváltozatokat és korlátaikat](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) valamint a [Linux-emulátor dokumentációját](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), ne feltételezze, hogy a Windows-lépések változtatás nélkül működnek. A változatok platform- és funkciótámogatása eltérő. Kövesse a tanúsítványok importálására vonatkozó útmutatást; ne tiltsa le a TLS-ellenőrzést. Ezeket a forrásutasításokat 2026 decemberében ellenőriztük; az emulátor felületét a frissítés során nem próbáltuk ki.

Az emulátor megnyit egy böngészőablakot, ahol az Explorer nézetben fedezheti fel a dokumentumokat.

![A Cosmos DB Emulator Explorer nézete](../../../../translated_images/hu/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Hozzon létre egy helyi adatbázist a megadott néven: `SampleDB` és egy tárolót a megadott néven: `Persons` az alábbi particionálókulccsal: `/id`. Egy tároló dokumentumokat tartalmaz. Az eredmények reprodukálhatósága érdekében használja a következő hat rekordot: `PersonsData.json`, **ne** a „Start with Sample” verziófüggő adatkészletet. A **New Item**, lehetőséggel illesszen be egyszerre egy objektumot, és adjon hozzá egy egyedi karakterlánc-azonosítót `id` (`"person-1"` és `"person-6"`)közé, majd mentse. Ne másolja be a külső JSON-tömböt egyetlen elemként. Tömeges feltöltési felület használatakor ellenőrizze, hogy hat külön dokumentumot importál-e, és egyedi karakterlánc-azonosítókat hoz létre vagy őriz meg.

![Mintadatok feltárása a Cosmos DB Emulátorban](../../../../translated_images/hu/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Dokumentumadatok lekérdezése a Cosmos DB Emulátorral

A mintadatokat úgy is lekérdezhetjük, hogy az új SQL Query gombra kattintunk, amely a (balról a második gomb).

`SELECT * FROM c` a tároló összes dokumentumát adja vissza. Adjunk hozzá egy where záradékot, és keressük meg az összes 40 évnél fiatalabb személyt.

`SELECT * FROM c where c.age < 40`

 ![SELECT lekérdezés futtatása a Cosmos DB Emulator mintadatain, a 40-nél kisebb age mezőértékű dokumentumok megkereséséhez](../../../../translated_images/hu/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

A mellékelt hat személy adataival a lekérdezés **négy** dokumentumot ad vissza: Christophe, Prema, Arthur és Zoe. A régebbi képernyőképen más mintaadatok láthatók; az eredménynek a mellékelt rekordok alapján kell alakulnia.

#### JSON és dokumentumok

A JSON objektumokat, tömböket és primitív értékeket jelenít meg. A `PersonsData.json` fájl tartalmazza a fent használt hat objektumot. Importálás előtt ellenőrizze, hogy az azonosítók egyedi karakterláncok-e, és hogy meg van-e adva a particionálókulcs; egy JSON-válasz nem automatikusan érvényes adatbázis-elem.

Előfordulhat, hogy egy API JSON-válaszát elő kell készíteni, mielőtt adatbázis-elemmé válhat: ellenőrizze a szerkezetét, az azonosítóját, a particionálókulcsát és a fenntartott mezőket. Az alábbi történeti példa egy, a Microsoft Twitter-fiókjából lekért, majd dokumentumként tárolt tweetet mutat be.

```json
{
    "created_at": "2021-08-31T19:03:01.000Z",
    "id": "1432780985872142341",
    "text": "Blank slate. Like this tweet if you’ve ever painted in Microsoft Paint before. https://t.co/cFeEs8eOPK",
    "_rid": "dhAmAIUsA4oHAAAAAAAAAA==",
    "_self": "dbs/dhAmAA==/colls/dhAmAIUsA4o=/docs/dhAmAIUsA4oHAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f84-a0958ad901d7\"",
    "_attachments": "attachments/",
    "_ts": 1630537000
}
```

A dokumentum érdekes mezői: `created_at`, `id`, valamint `text`.

Ez egy **2021-es történeti Twitter-pillanatkép**, nem pedig arra vonatkozó utasítás, hogy hívja meg a mai X/Twitter API-t. Nincs szükség API-fiókra. A mellékelt tweetobjektumok importálásakor őrizze meg a karakterlánc típusú `id`, `text` és `created_at`mezőket; hagyja ki a Cosmos által létrehozott `_rid`, `_self`, `_etag`, `_attachments` és `_ts` mezőket. Az emulátor maga hozza létre a metaadatokat.

## 🚀 Kihívás


Használja a következő tíz történeti rekordot: `TwitterData.json` külön tárolóban:

1. Készítsen külön munkapéldányt a JSON-fájlból. Minden objektumban tartsa meg a következő mezőket: `id`, `text` és `created_at`; távolítsa el a fent felsorolt, Cosmos által létrehozott mezőket.
1. Válassza a **New Container**, lehetőséget, válassza ki a meglévő `SampleDB` adatbázist, majd adja meg a tároló nevét: `Tweets`.
1. Állítsa be a particionálókulcsot: `/id`. Ellenőrizze, hogy a **helyi emulátort**, használja, ne pedig egy számlázott Azure-fiókot.
1. Nyissa meg a `Tweets` fájlt, és használja az **Upload Item** lehetőséget a megtisztított példány importálásához. Ha az emulátorváltozat nem támogatja a tömeges feltöltést, használja a **New Item** lehetőséget minden egyes objektumhoz.
1. Futtassa a `SELECT * FROM c` parancsot, és ellenőrizze, hogy **tíz különálló elem**, jött-e létre, mindegyik az eredeti, egyedi karakterlánc típusú `id`azonosítójával. Ne mentse a külső tömböt egyetlen elemként.

Próbáljon meg néhány SELECT-lekérdezést futtatni, hogy megkeresse azokat a dokumentumokat, amelyek szövegmezőjében szerepel a Microsoft. Tipp: próbálja meg használni a [LIKE kulcsszót](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Referencia-lekérdezés: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. A kis- és nagybetűk kezelése egyezzen az itt láthatóval: a tíz mellékelt tweetobjektum közül hat tartalmazza a következőt: `Microsoft`. Ha az emulátor nem érhető el, akkor is megvizsgálhatja a JSON-t, és alkalmazhat egy ezzel egyenértékű Python-szűrést (`'Microsoft' in item['text']`) az adatok megértéséhez, de ez **nem igazolja** a Cosmos-lekérdezések végrehajtását.

### Opcionális futásidejű ellenőrzés

A karbantartói segédprogram [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) ezeket az importálásokat és lekérdezéseket egy már futó **NoSQL** végponton hajtja végre. Emulátoros módban egyedi nevű ellenőrző adatbázist hoz létre, ellenőrzi a `/id` particionálókulcsokat és a dokumentumok oda-vissza útját, majd csak ezt az adatbázist törli. Azt is ellenőrzi, hogy egy duplikált elem HTTP 409-es, egy hibás lekérdezés pedig HTTP 400-as választ eredményez-e. Nem telepít emulátort, nem hoz létre Azure-fiókot, és nem ellenőrzi a Data Explorer felületét.

A tár gyökérkönyvtárából telepítse az opcionális függőségeket egy elkülönített környezetbe:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Futtatás előtt adja meg `COSMOS_KEY` értékét bizalmasan, a környezeti változók között, és állítsa be a `COSMOS_ENDPOINT` változót az emulátor HTTPS-végpontjára (alapértelmezése: `https://localhost:8081/`). Kövesse a hivatalos tanúsítványimportálási útmutatót; a `COSMOS_CA_BUNDLE` egy megbízható PEM-tanúsítványcsomagra mutathat. Soha ne tiltsa le a TLS-ellenőrzést, és ne véglegesítsen kulcsokat. Az elvárt darabszámok: **6 személy, 4 negyven év alatti, 10 tweet és 6 kis- és nagybetűérzékeny Microsoft-egyezés**. A hiányzó függőségek vagy konfigurációk miatt az ellenőrzés blokkoltként jelenik meg, nem sikeresként.

A felhőtesztelés különálló, kifejezetten engedélyezett karbantartói munkafolyamat, amely a **kulcs nélküli Microsoft Entra-hitelesítést**, nem `COSMOS_KEY`. `dsbeg-validate-*` NoSQL-fiókot, egy `dsbeg-validation-*` adatbázist és üres `Persons`/`Tweets` partíciókulccsal rendelkező konténereket `/id` az Azure felügyeleti API-jain keresztül. Az Entra adatsíkra vonatkozó jogosultságai nem helyettesítik az adatbázisok és konténerek létrehozásához szükséges felügyeleti jogosultságokat. Használja a [Cosmos DB natív adatsík-szerepköreire vonatkozó útmutatót](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), a beépített Data Contributor szerepkört erre a dedikált adatbázisra korlátozva.

Miután ellenőrizte a bejelentkezett CLI-identitást és az előfizetést, adja meg biztonságosan a végpontot, majd futtassa:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

Ebben a módban a segédprogram csak importálja és lekérdezi az adatokat; nem hozza létre és nem törli az előkészített adatbázist. Az erőforrás tulajdonosának törölnie kell a dedikált fiók/erőforráscsoportját egy `finally` takarítási folyamat részeként, és külön ellenőriznie kell, hogy az erőforrás már nem létezik, akkor is, ha az ellenőrzés sikertelen. A sikeres API-jelentés nem igazolja, hogy a takarítás megtörtént. Ehhez az ellenőrzéshez soha ne adjon előfizetés-szintű jogosultságokat.

A felhőtesztelés költségekkel járhat, és az eredménye nem bizonyítja, hogy a helyi emulátor vagy annak felhasználói felülete működik. A szokásos pull requestek nem hozhatnak létre felhő-erőforrásokat, és nem kaphatnak Azure-hitelesítő adatokat. Futtathatják a standard könyvtári tesztfixture-t és az izolációs teszteket a következő paranccsal `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Ismétlés és önálló tanulás

- A táblázathoz további formázások és funkciók is tartoznak, amelyekre ez a lecke nem tér ki. A Microsoftnak van egy [nagy dokumentációs és videótára](https://support.microsoft.com/excel) az Excelről, ha többet szeretne megtudni.

- Ez az architekturális dokumentáció részletezi a nem relációs adatok különböző típusainak jellemzőit: [Nem relációs adatok és NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- A Cosmos DB egy felhőalapú, nem relációs adatbázis, amely az ebben a leckében említett különböző NoSQL-típusokat is képes tárolni. Tudjon meg többet ezekről a típusokról ebben a [Cosmos DB Microsoft Learn-modulban](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Feladat

[Soda nyeresége](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->