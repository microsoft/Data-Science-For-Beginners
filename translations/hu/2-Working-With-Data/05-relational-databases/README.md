# Adatok kezelése: relációs adatbázisok

|![ Sketchnote készítője: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Adatok kezelése: relációs adatbázisok – _Sketchnote készítője: [@nitya](https://twitter.com/nitya)_ |

Valószínűleg te is használtál már táblázatot adatok tárolására. Sorokból és oszlopokból állt, a sorok pedig az információkat (vagy adatokat)tartalmazták, az oszlopok pedig leírták ezeket az információkat (néha metaadatoknak nevezik). A relációs adatbázisok a táblák sorainak és oszlopainak ezen az alapelvén nyugszanak, és lehetővé teszik, hogy az információkat több táblában tárold. Így összetettebb adatokkal dolgozhatsz, elkerülheted az ismétlődést, és rugalmasabban vizsgálhatod az adatokat. Ismerkedjünk meg a relációs adatbázisok fogalmaival.

## [Óra előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Minden a táblákkal kezdődik

A relációs adatbázisok alapját a táblák alkotják. A táblázatokhoz hasonlóan a táblák is oszlopokból és sorokból állnak. A sor tartalmazza azokat az adatokat vagy információkat, amelyekkel dolgozni szeretnénk, például egy város nevét vagy a csapadék mennyiségét. Az oszlopok írják le a bennük tárolt adatokat.

Kezdjük a felfedezést egy olyan táblával, amely a városokról tárol információkat. Kiindulásként felvehetjük a város nevét és az országot. Az adatokat például a következő táblában tárolhatjuk:

| Város     | Ország       |
| -------- | ------------- |
| Tokió    | Japán         |
| Atlanta  | Egyesült Államok |
| Auckland | Új-Zéland   |

Figyeld meg, hogy az oszlopnevek **Város** és **Ország** leírják a tárolt adatokat, és minden sor egy város adatait tartalmazza.

## Az egyetlen táblát használó megközelítés hátrányai

Valószínűleg ismerősnek tűnik a fenti táblázat. Bővítsük tovább a kezdődő adatbázisunkat: adjuk hozzá az éves csapadékmennyiséget (milliméterben). A 2018-as, 2019-es és 2020-as évekre összpontosítunk. Ha Tokió adatait is felvennénk, valahogy így nézne ki:

| Város  | Ország | Év | Mennyiség |
| ----- | ------- | ---- | ------ |
| Tokió | Japán   | 2020 | 1690   |
| Tokió | Japán   | 2019 | 1874   |
| Tokió | Japán   | 2018 | 1445   |

Mit veszel észre a táblázatunkon? Talán feltűnik, hogy újra és újra megismételjük a város nevét és országát. Ez jelentős tárhelyet foglalhat, miközben több példányra nagyrészt nincs szükség. Hiszen a Tokió név közül csak egyre van szükségünk.

Rendben, próbáljunk ki valami mást. Adjunk hozzá minden évhez egy-egy új oszlopot:

| Város     | Ország       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokió    | Japán         | 1445 | 1874 | 1690 |
| Atlanta  | Egyesült Államok | 1779 | 1111 | 1683 |
| Auckland | Új-Zéland   | 1386 | 942  | 1176 |

Ezzel elkerüljük a sorok ismétlődését, de néhány másik problémát okozunk. Minden új év esetén módosítanunk kellene a táblázat szerkezetét. Emellett az adatok bővülésével az évek oszlopokként való tárolása megnehezíti az értékek lekérdezését és kiszámítását.

Ezért van szükségünk több táblára és kapcsolatokra. Az adatok szétválasztásával elkerülhetjük az ismétlődést, és rugalmasabban dolgozhatunk velük.

## A kapcsolatok fogalma

Térjünk vissza az adatainkhoz, és határozzuk meg, hogyan szeretnénk felosztani őket. Tudjuk, hogy tárolni szeretnénk a városok nevét és országát, ezért ezek valószínűleg egy táblába kerülnek.

| Város     | Ország       |
| -------- | ------------- |
| Tokió    | Japán         |
| Atlanta  | Egyesült Államok |
| Auckland | Új-Zéland   |

Mielőtt azonban létrehoznánk a következő táblát, ki kell találnunk, hogyan hivatkozzunk az egyes városokra. Szükségünk van valamilyen azonosítóra, ID-re vagy (az adatbázisok szaknyelvén) elsődleges kulcsra. Az elsődleges kulcs olyan érték, amely egy táblázat egy adott sorának azonosítására szolgál. Bár ez alapulhatna magán az értéken is (például használhatnánk a város nevét), szinte mindig számnak vagy más azonosítónak kell lennie. Nem szeretnénk, hogy az ID valaha is megváltozzon, mert ez megszakítaná a kapcsolatot. A legtöbb esetben az elsődleges kulcs vagy ID automatikusan létrehozott szám.

> ✅ Az elsődleges kulcs rövidítése gyakran PK

### városok

| city_id | Város     | Ország       |
| ------- | -------- | ------------- |
| 1       | Tokió    | Japán         |
| 2       | Atlanta  | Egyesült Államok |
| 3       | Auckland | Új-Zéland   |

> ✅ Ezekben a táblákban minden `city_id` elsődleges kulcs: egyedinek és nem null értékűnek kell lennie. A pandas DataFrame később bemutatott indexe nem automatikusan elsődleges kulcs; a pandas engedélyezi az ismétlődő indexcímkéket, hacsak nem ellenőrzöd vagy korlátozod őket.

Miután létrehoztuk a városok tábláját, tároljuk el a csapadékadatokat is. Ahelyett, hogy minden város teljes leírását megismételnénk, hivatkozhatunk az ID-jére. Itt minden csapadékrekordhoz megadunk egy `rainfall_id` elsődleges kulcsot. Az elsődleges kulcs több oszlopból is állhat: ha városonként egy éves mérésünk van, akkor `(city_id, year)` egyedi kombinációt alkothatnak.

### csapadék

| rainfall_id | city_id | Év | Mennyiség |
| ----------- | ------- | ---- | ------ |
| 1           | 1       | 2018 | 1445   |
| 2           | 1       | 2019 | 1874   |
| 3           | 1       | 2020 | 1690   |
| 4           | 2       | 2018 | 1779   |
| 5           | 2       | 2019 | 1111   |
| 6           | 2       | 2020 | 1683   |
| 7           | 3       | 2018 | 1386   |
| 8           | 3       | 2019 | 942    |
| 9           | 3       | 2020 | 1176   |

Figyeld meg a **city_id** oszlopot az újonnan létrehozott **rainfall** táblában. Ez az oszlop olyan értékeket tartalmaz, amelyek a **cities** táblában lévő ID-kre hivatkoznak. A relációs adatbázisok szaknyelvén ezt **idegen kulcsnak**; nevezik; ez egy másik tábla elsődleges kulcsa. Egyszerűen gondolhatsz rá hivatkozásként vagy mutatóként. **city_id** Az 1-es Tokióra hivatkozik.

> [!NOTE] 
> Az idegen kulcs rövidítése gyakran FK

## Adatok lekérése

Most, hogy az adatainkat két táblára választottuk szét, felmerülhet benned, hogyan kérdezhetjük le őket. Ha olyan relációs adatbázist használunk, mint a MySQL, az SQL Server vagy az Oracle, akkor az SQL-nek nevezett nyelvet használhatjuk. Az SQL a Structured Query Language rövidítése. (néha „síkvel”-nek ejtik) olyan szabványos nyelv, amellyel relációs adatbázisok adatai kérdezhetők le és módosíthatók.

Az adatok lekéréséhez a `SELECT`parancsot használjuk. Alapvetően **select** a megjeleníteni kívánt oszlopokat **from** pedig azt a táblát, amelyben ezek találhatók. Ha csak a városok nevét szeretnéd megjeleníteni, a következő lekérdezést használhatod:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` után sorolod fel az oszlopokat, a `FROM` után pedig a táblákat.

> [!NOTE] 
> Az SQL szintaxisa nem különbözteti meg a kis- és nagybetűket, vagyis a `select` és a `SELECT` ugyanazt jelenti. Az adatbázis típusától függően azonban az oszlopnevek és a táblanevek megkülönböztethetik a kis- és nagybetűket. Ezért érdemes programozáskor mindent úgy kezelni, mintha megkülönböztetnék őket. Az SQL-lekérdezések írásakor általános szokás, hogy a kulcsszavakat csupa nagybetűvel írjuk.

A fenti lekérdezés az összes várost megjeleníti. Képzeljük el, hogy csak az új-zélandi városokat szeretnénk látni. Ehhez valamilyen szűrőre van szükségünk. Erre szolgál az SQL `WHERE`kulcsszava, vagyis „ahol valami igaz”.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Tanulási célok és előfeltételek

A fent bemutatott táblák használatával oszlopokat választhatsz ki, sorokat szűrhetsz, és kulcsok alapján rekordokat kapcsolhatsz össze. Az olvasmányhoz nincs szükség fiókra vagy adatbázis-kiszolgálóra. A feladathoz használd a mellékelt SQLite-fájlt és egy helyi SQLite-klienst; a referencialekérdezések bemutatják az elvárt darabszámokat és az egyezés nélküli sorokat.

## Adatok összekapcsolása

Eddig egyetlen táblából kérdeztünk le adatokat. Most a két tábla adatait szeretnénk egyesíteni: a **cities** és a **rainfall**. táblákból. Ezt úgy végezzük, hogy *összekapcsoljuk* őket. Lényegében illesztést hozunk létre a két tábla között, és párosítjuk az egyes táblák egyik oszlopában lévő értékeket.

A példánkban a **city_id** oszlopot a **rainfall** táblából összepárosítjuk a **city_id** oszloppal a **cities**. táblában. Így a csapadékértéket a hozzá tartozó városhoz rendeljük. Az általunk használt összekapcsolás típusa az úgynevezett *belső* összekapcsolás: ha egy sorhoz nem található pár a másik táblában, akkor nem jelenik meg. A mi esetünkben minden városhoz tartozik csapadékadat, ezért minden adat megjelenik.

Kérdezzük le az összes város 2019-es csapadékadatait.

Ezt lépésekben végezzük el. Elsőként összekapcsoljuk az adatokat az illesztés oszlopainak megadásával: **city_id** ahogyan korábban kiemeltük.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Kiemeltük a két kívánt oszlopot, valamint azt, hogy a táblákat a **city_id**. oszlop alapján szeretnénk összekapcsolni. `WHERE` Most hozzáadhatjuk a

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id
WHERE rainfall.year = 2019;

-- Output

-- city     | amount
-- -------- | ------
-- Tokyo    | 1874
-- Atlanta  | 1111
-- Auckland |  942
```

## Összefoglalás

A relációs adatbázisok az információkat több táblára osztják szét, majd megjelenítés és elemzés céljából újra összekapcsolják őket. Ez nagyfokú rugalmasságot biztosít a számításokhoz és az adatok egyéb módosításához. Megismerted a relációs adatbázisok alapfogalmait, valamint azt, hogyan kapcsolhatsz össze két táblát.

## 🚀 Kihívás

Számos relációs adatbázis érhető el az interneten. A fent elsajátított készségek segítségével te is felfedezheted az adataikat.

## [Óra utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Áttekintés és önálló tanulás

Számos forrás érhető el a [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) webhelyén, hogy tovább ismerkedhess az SQL-lel és a relációs adatbázisok fogalmaival

- [A relációs adatok fogalmainak bemutatása](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Ismerkedés a Transact-SQL-lekérdezésekkel](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (A Transact-SQL az SQL egyik változata)
- [SQL-tartalmak a Microsoft Learn webhelyén](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Feladat

[Repülőtéri adatok megjelenítése](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->