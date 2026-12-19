# Adatok meghatározása

|![ Sketchnote készítette: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Adatok meghatározása - _Sketchnote készítette: [@nitya](https://twitter.com/nitya)_ |

Az adatok tényekből, megfigyelésekből és mérésekből állnak, amelyeket kérdések vizsgálatára és megalapozott döntések támogatására használnak. Egy **adatpont** egyetlen megfigyelés vagy érték egy **adathalmazon belül**, amely összefüggő adatok gyűjteménye. Az adathalmazok formátuma és szerkezete a forrásuktól és a céljuktól függően eltérő. Például a havi keresetek táblázatban szerepelhetnek, míg egy okosóra pulzusméréseket rögzíthet JavaScript Object Notation formátumban (**JSON**), az elnevezett értékek és beágyazott objektumok tárolására szolgáló szöveges formátumban. Egy adathalmaz többféle adatot is tartalmazhat.

Ez a lecke az adatok jellemzői és forrásai szerinti azonosítására és osztályozására fókuszál.

## Tanulási célok és előfeltételek

A bevezető leckék után különböző reprezentációkat fogsz osztályozni, megkülönbözteted a mennyiségeket a kategóriakódoktól, és a vizsgálatot végző személy szemszögéből magyarázod el az elsődleges és másodlagos adatok közötti különbséget. Programozásra nincs szükség. Gyakorold az osztályozás indoklását ahelyett, hogy a kiterjesztéseket magolnád.

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Hogyan írjuk le az adatokat

### Nyers adatok

A nyers adat az az adat, amelyet abban a formában őriznek meg, ahogyan gyűjtötték, még az elemzéshez használt átalakítások előtt. Már lehet valamilyen szerkezete: egy érzékelő eredeti CSV-exportja továbbra is nyers adat. Mielőtt módosítanád, vizsgáld meg a forrás formátumát, a mértékegységeket és a hiányzó értékeket, és őrizz meg egy eredeti másolatot. A strukturált, félig strukturált és strukturálatlan jelzők az adatok szervezettségére utalnak, nem arra, hogy elemezték-e őket.

### Mennyiségi (kvantitatív) adatok

A mennyiségi adat egy adatkészleten belüli numerikus megfigyelés, amely általában elemezhető, mérhető és matematikailag használható. Például egy ország népessége, egy személy magassága vagy egy vállalat negyedéves bevétele. További elemzéssel a mennyiségi adatok segítségével felfedezhetőek az éves légminőségi index (AQI) szezonális trendjei vagy becsülhető a csúcsforgalmi forgalom valószínűsége egy átlagos munkanapon.

### Minőségi (kvalitatív) adatok

A kvalitatív adatok mennyiségek helyett kategóriákat vagy minőségeket írnak le. A kategóriák objektíven rögzíthetők (például egy autó modelljeként) vagy szubjektívek (például egy személy véleményeként). A telefonszám azonosító, nem mennyiség: a telefonszámok átlagolásának nincs hasznos jelentése. Az azonosítókat karakterláncként tárolja, hogy megőrizze a kezdő nullákat és a nemzetközi előhívókat. Az időbélyegek időbeli adatok: az időbélyegek közötti különbségekkel időtartamok mérhetők. A szabad szöveges megjegyzések kvalitatív tartalmak, de nem feltétlenül alkotnak rögzített kategóriakészletet.

### Strukturált adatok

A strukturált adatok meghatározott sémát követnek, általában sorok és oszlopok formájában. Minden oszlopnak megnevezett jelentése és elvárt típusa van. Az ellenőrzési szabályok segítenek biztosítani, hogy az értékek használhatók legyenek: egy telefonszámmező például megkövetelheti a nemzetközi előhívót és a megfelelő számjegyszámot, miközben az értéket szövegként tárolja, hogy megőrizze `+` a kezdő nullákat. A szabálynak a célnak és az érintett személyeknek kell megfelelnie, nem pedig abból kiindulnia, hogy minden ország formátuma azonos.

A strukturált adat előnye, hogy olyan módon szervezhető, hogy más strukturált adatokkal összekapcsolható legyen. Ugyanakkor, mivel az adat egy adott módon van szervezve, a struktúrájának megváltoztatása sok munkát igényelhet. Például, ha hozzáadunk egy e-mail oszlopot az ügyféltáblázathoz, aminek nem lehet üresnek lennie, akkor ki kell találni, hogyan adjuk hozzá ezen értékeket a meglévő ügyfélsorokhoz az adatkészletben.

A strukturált adatok példái: egy következetesen táblázatos formátumú táblázatkezelő-fájl, egy relációs tábla vagy rögzített sémájú, exportált banki tranzakciók. A telefonszám egy mező értéke, nem pedig az adathalmaz struktúrája; a beszkennelt bankszámlakivonat kép, nem táblázat, amíg ki nem nyerik belőle az adatokat.

### Strukturálatlan adatok

A strukturálatlan tartalom nem illeszkedik közvetlenül a mezők rögzített táblázatába. Ilyen például az ügyfél megjegyzésében szereplő szöveg, egy hangfelvétel vagy egy fénykép. Ezeknek a fájloknak is vannak technikai formátumaik és kódolási szabályaik; a „strukturálatlan” nem azt jelenti, hogy „mindenféle struktúra nélkül”.

Ahhoz, hogy ezt a tartalmat táblázatként elemezze, először kinyerhet olyan jellemzőket, mint a szavak száma vagy a képek mérete. Őrizze meg az eredeti tartalmat, és dokumentálja, hogyan származtatta ezeket a jellemzőket. A megnevezett hőmérséklet- és nyomásmezőket tartalmazó szenzorrekord általában strukturált vagy félig strukturált, még akkor is, ha egyes értékek hiányoznak vagy érvénytelenek.

Strukturálatlan adatok példái: szövegfájlok, szöveges üzenetek, videófájlok

### Félig strukturált adatok

A félig strukturált adat olyan jellemzőkkel rendelkezik, amelyek a strukturált és strukturálatlan adat kombinációját alkotják. Nem jellemző rá, hogy sorokból és oszlopokból áll, de olyan módon szervezett, amely strukturáltnak tekinthető, és követhet állandó formát vagy szabálykészletet. A szerkezet forrásonként változó lehet, például egy jól definiált hierarchia vagy egy rugalmasabb, amely lehetővé teszi új információk egyszerű integrálását. A metaadatok olyan mutatók, amelyek segítenek eldönteni, hogyan van az adat szervezve és tárolva, és különböző neveken ismerhetők az adatok típusától függően. Gyakori metaadat elnevezések: címkék (tags), elemek (elements), entitások (entities) és attribútumok (attributes). Például egy tipikus e-mail üzenetnek van tárgya, törzse és címzettjei, és szervezhető azok szerint, hogy ki vagy mikor küldte.

Példák félig strukturált adatokra: HTML és beágyazott JavaScript Object Notation (JSON). Az egységes oszlopokkal rendelkező CSV általában strukturált táblázatos adat; egy JSON-dokumentum szigorú sémának is megfelelhet. A tényleges reprezentációt és mezőket sorolja be, ne csak a fájlkiterjesztést. Egy adatkészlet mennyiségi értékeket, kategorikus azonosítókat és strukturálatlan megjegyzéseket is tartalmazhat.

## Az adatok forrásai

Az adatforrás az a hely, ahol az adatot létrehozták vagy megszerezték. **Elsődleges adatot** közvetlenül a kutató aktuális vizsgálatához gyűjtenek; **másodlagos adatot** korábban gyűjtöttek vagy valaki más gyűjtötte össze, majd újra felhasználják. A különbségtétel attól függ, ki teszi fel a kérdést, és miért gyűjtötték az adatot, nem attól, hogy API-n keresztül vagy fájlban érkezett. Az esőerdőre vonatkozó megfigyelések az egyik terepkutató csapat számára elsődleges adatnak számíthatnak, egy másik csapat számára pedig másodlagos adatnak, ha újra felhasználja őket.

A adatbázisok egy gyakori adatforrás, amelyek adatbázis-kezelő rendszeren keresztül tárolják és kezelik az adatokat, ahol a felhasználók lekérdezéseknek nevezett parancsokkal böngésznek az adatokban. Az adatforrásként szolgáló fájlok lehetnek hang-, kép- és videófájlok, valamint táblázatok, például Excel. Az internetes források is gyakoriak az adatok tárolására, ahol adatbázisokat és fájlokat egyaránt találhatunk. Az alkalmazásprogramozási felületek (API-k) lehetővé teszik a programozók számára, hogy módot teremtsenek az adatok interneten keresztüli külső felhasználóknak történő megosztására, míg a webes adatkinyerés (web scraping) weboldalakról von ki adatokat. A [Working with Data](../../../../../../../../../2-Working-With-Data) leckék arra fókuszálnak, hogyan lehet különböző adatforrásokat használni.

## Összefoglaló

Ebben a leckében megtanultuk:

- Mi az adat
- Hogyan írjuk le az adatokat
- Hogyan osztályozzuk és kategorizáljuk az adatokat
- Hol találhatók meg az adatok

## 🚀 Feladat

Használd a Kaggle [adathalmaz-kereső eszközét](https://www.kaggle.com/datasets) 3–5 adathalmaz megkeresésére. Ellenőrizd minden adathalmaz licencét és hozzáférési követelményeit, majd sorold be őket a tényleges tartalmuk alapján:

- Mely mezők kvantitatívak, kvalitatívak vagy időbeliek? Egy adatkészlet mindhárom típust tartalmazhatja.
- Az adatok strukturáltak, strukturálatlanok vagy félig strukturáltak?

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Áttekintés és önálló tanulás

- Ez a Microsoft Learn egység, [Identify data formats](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) részletesen bemutatja a strukturált, félig strukturált és strukturálatlan adatokat.

## Feladat

[Datasets osztályozása](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->