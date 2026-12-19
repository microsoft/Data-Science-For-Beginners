# Az adattudomány meghatározása

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Az adattudomány meghatározása – _Vázlatjegyzet: [@nitya](https://twitter.com/nitya)_               |

---

[![Az adattudomány meghatározása – videó](../../../../translated_images/hu/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Mi az adat?

Mindennapi életünkben folyamatosan adatok vesznek körül minket. Az a szöveg, amelyet most olvas, adat.  Az okostelefonodban tárolt barátaid telefonszámainak listája is adat, ahogy az órádon látható pontos idő is. Emberként természetes módon dolgozunk adatokkal: megszámoljuk a pénzünket, vagy levelet írunk a barátainknak.

A számítógépek megjelenésével azonban az adatok sokkal fontosabbá váltak.  A számítógépek elsődleges feladata a számítások elvégzése, de ehhez adatokra van szükségük.  Ezért meg kell értenünk, hogyan tárolják és dolgozzák fel a számítógépek az adatokat.

Az internet megjelenésével megnőtt a számítógépek adatkezelő eszközként betöltött szerepe.  Ha belegondolsz, ma egyre gyakrabban használjuk a számítógépeket adatfeldolgozásra és kommunikációra, nem pedig tényleges számításokra. Amikor e-mailt írunk egy barátunknak, vagy információt keresünk az interneten, lényegében adatokat hozunk létre, tárolunk, továbbítunk és kezelünk.
> Emlékszel, mikor használtál utoljára számítógépet arra, hogy ténylegesen kiszámíts valamit? 

## Mi az adattudomány?

A [Wikipédia](https://en.wikipedia.org/wiki/Data_science) meghatározása szerint az **adattudomány** *olyan tudományterület, amely tudományos módszerekkel nyer ki ismereteket és meglátásokat strukturált és strukturálatlan adatokból, majd az adatokból származó ismereteket és hasznosítható meglátásokat alkalmazza az alkalmazási területek széles körében*. 

Ez a meghatározás kiemeli az adattudomány alábbi fontos jellemzőit:

* Az adattudomány fő célja, hogy **ismereteket nyerjen ki** az adatokból, más szóval **megértse** az adatokat, rejtett összefüggéseket találjon, és **modellt** alkosson.
* Az adattudomány **tudományos módszereket** használ, például a valószínűségszámítást és a statisztikát.  Amikor az *adattudomány* kifejezést először bevezették, egyesek azzal érveltek, hogy az adattudomány csupán a statisztika új, divatos elnevezése.  Mára nyilvánvalóvá vált, hogy a terület ennél jóval szélesebb.    
* A megszerzett ismereteket **hasznosítható meglátások** létrehozására kell alkalmazni, azaz olyan gyakorlati meglátásokra, amelyeket valós üzleti helyzetekben is felhasználhatsz.
* Strukturált és **strukturálatlan** adatokkal egyaránt tudnunk kell dolgozni.  A kurzus későbbi részében visszatérünk a különböző adattípusok tárgyalására.
* Az **alkalmazási terület** fontos fogalom, és az adattudósoknak gyakran legalább bizonyos fokú szakértelemmel kell rendelkezniük a problématerületen, például a pénzügy, az orvostudomány vagy a marketing területén.

> Az adattudomány másik fontos jellemzője, hogy azt vizsgálja, miként gyűjthetők, tárolhatók és dolgozhatók fel az adatok számítógépek segítségével.  A statisztika matematikai alapokat biztosít számunkra, az adattudomány pedig matematikai fogalmakat alkalmaz arra, hogy ténylegesen meglátásokat nyerjen ki az adatokból.

Az adattudomány egyik megközelítése (amelyet [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist)) nevéhez kötnek) az, hogy a tudomány önálló paradigmájának tekintjük:

* **Empirikus**, amely főként megfigyelésekre és kísérleti eredményekre támaszkodik
* **Elméleti**, ahol új fogalmak születnek a meglévő tudományos ismeretekből
* **Számításalapú**, ahol számítási kísérletek alapján fedezünk fel új elveket
* **Adatvezérelt**, amely az adatokban rejlő összefüggések és mintázatok felfedezésén alapul  

## Egyéb kapcsolódó területek

Mivel az adatok mindenütt jelen vannak, maga az adattudomány is széles terület, amely számos más tudományághoz kapcsolódik.

<dl>
<dt>Adatbázisok</dt>
<dd>
Fontos szempont, hogy <b>hogyan tároljuk</b> az adatokat, vagyis hogyan strukturáljuk őket a gyorsabb feldolgozás érdekében. Különböző típusú adatbázisok tárolnak strukturált és strukturálatlan adatokat, amelyeket <a href="../../2-Working-With-Data/README.md">a kurzusunkon fogunk tárgyalni</a>.
</dd>
<dt>Big Data</dt>
<dd>
Gyakran kell nagy mennyiségű, viszonylag egyszerű szerkezetű adatot tárolnunk és feldolgoznunk. Léteznek speciális módszerek és eszközök az ilyen adatok számítógépklaszteren, elosztott módon történő tárolására és hatékony feldolgozására.
</dd>
<dt>Gépi tanulás</dt>
<dd>
Az adatok megértésének egyik módja, ha <b>modellt építünk</b> amely képes megjósolni a kívánt eredményt. Az adatokból modellek fejlesztését <b>gépi tanulásnak nevezzük</b>. Érdemes megnézned a <a href="https://aka.ms/ml-beginners">Kezdőknek szóló gépi tanulás</a> tantervünket, ha többet szeretnél megtudni róla.
</dd>
<dt>Mesterséges intelligencia</dt>
<dd>
A mesterséges intelligencia (MI) olyan rendszereket fejleszt, amelyek olyan feladatokat végeznek, mint a következtetés, az észlelés és a nyelvfeldolgozás. Egyes megközelítések tanult modelleket, mások explicit szabályokat használnak. A gépi tanulás a mesterséges intelligencia egyik területe. Ezek a rendszerek segíthetnek strukturált információkat kinyerni szövegekből vagy képekből, de az előrejelzéseik nem bizonyítják, hogy emberi módon értenék meg azokat.
</dd>
<dt>Adatvizualizáció</dt>
<dd>
Az adatok hatalmas mennyisége az ember számára felfoghatatlan, de ha hasznos vizualizációkat készítünk belőlük, jobban megérthetjük az adatokat, és következtetéseket vonhatunk le. Ezért fontos ismerni az információk vizualizálásának számos módját – ezekkel a kurzusunk <a href="../../3-Data-Visualization/README.md">3. fejezetében</a> fogunk foglalkozni. A kapcsolódó területek közé tartozik még <b>az infografika</b>, valamint <b>az ember–számítógép interakció</b> általában. 
</dd>
</dl>

## Adattípusok

Mint már említettük, az adatok mindenütt jelen vannak. Hasznos különbséget tenni a **strukturált** és **strukturálatlan** reprezentációk között. A strukturált adatok meghatározott sémát követnek, gyakran táblázatként vagy táblázatok gyűjteményeként. A strukturálatlan tartalom, például a próza vagy egy kép, nem követ közvetlenül táblázatos sémát. **Félig strukturált** adatok olyan jellemzőket használnak, mint a nevesített mezők vagy címkék, anélkül, hogy feltétlenül egyetlen rögzített táblázatelrendezést követnének. Egy fájl ezen reprezentációk bármelyikét tartalmazhatja.

| Strukturált                                                                   | Félig strukturált                                                                                | Strukturálatlan                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Telefonszámaikkal ellátott személyek listája                                      | Hivatkozásokat tartalmazó Wikipédia-oldalak                                                                     | Az Encyclopaedia Britannica szövege        |
| Egy épület összes helyiségének hőmérséklete percenként az elmúlt 20 évben | Tudományos cikkek gyűjteménye JSON-formátumban, szerzőkkel, megjelenési dátummal és kivonattal | Vállalati dokumentumokat tartalmazó fájlmegosztás     |
| Az épületbe óránként belépő látogatók száma                              | Internetes oldalak                                                                                 | Engedéllyel felhasznált képek             |

## Honnan szerezhetünk adatokat?

Számos lehetséges adatforrás létezik, lehetetlen lenne mindet felsorolni! Azonban említsünk meg néhány tipikus helyet, ahonnan adatokat szerezhetsz:

* **Strukturált**
  - **A dolgok internete** (IoT), amely különböző érzékelőkből, például hőmérséklet- vagy nyomásérzékelőkből származó adatokat is tartalmaz, sok hasznos adatot szolgáltat. Például ha egy irodaházat IoT-érzékelőkkel szerelnek fel, automatikusan szabályozhatjuk a fűtést és a világítást a költségek minimalizálása érdekében. 
  - **Kérdőívek** amelyek kitöltésére vásárlás után vagy egy webhely meglátogatását követően kérjük a felhasználókat.
  - **Viselkedéselemzés** például segíthet megérteni, meddig jut el egy felhasználó egy webhelyen, és mi a webhely elhagyásának tipikus oka.
* **Strukturálatlan**
  - **Szövegek** gazdag információforrást jelenthetnek, például az általános **hangulatelemzési pontszámot**, vagy kulcsszavak és szemantikai jelentés kinyerését.
  - **Képek** vagy **videók**. Egy térfigyelő kamera videója felhasználható az úton zajló forgalom becslésére, és a lehetséges forgalmi dugókról való tájékoztatásra.
* **Félig strukturált**
  - Webszerver **naplók**, például JSON-rekordok, segíthetnek megszámolni a különböző oldalakra érkező kéréseket. Egy kérés időbélyege önmagában nem árulja el, mennyi ideig olvasott valaki egy oldalt.
  - **Közösségi hálózati adatok** leírhatják a kapcsolatokat és az interakciókat. Nem állapítják meg valakinek a személyiségét vagy szándékait. Személyes adatokat csak megfelelő céllal és engedéllyel gyűjtsön és elemezzen.

A különböző lehetséges adatforrások ismeretében elgondolkodhatsz olyan helyzeteken, amelyekben az adattudományi technikák alkalmazásával jobban megérthetjük a helyzetet és javíthatjuk az üzleti folyamatokat. 

## Mit tehetsz az adatokkal?

Az adattudományban az adat útjának alábbi lépéseire összpontosítunk:

<dl>
<dt>1) Adatgyűjtés</dt>
<dd>
Az első lépés az adatok összegyűjtése. Sok esetben ez egyszerű folyamat, például amikor egy webalkalmazás adatokat küld egy adatbázisba, de néha speciális technikákat kell alkalmaznunk. Az IoT-érzékelőkből érkező adatok például túl nagy mennyiségűek lehetnek, ezért célszerű olyan pufferelő végpontokat használni az összegyűjtésükre, mint az IoT Hub, mielőtt tovább dolgoznánk fel őket.
</dd>
<dt>2) Adattárolás</dt>
<dd>
Az adatok tárolása kihívást jelenthet, különösen, ha big datáról van szó. Az adatok tárolási módjának kiválasztásakor érdemes előre átgondolni, hogyan szeretnénk majd lekérdezni őket. Az adatok tárolására többféle lehetőség van:
<ul>
<li>A relációs adatbázis táblák gyűjteményét tárolja, és lekérdezésükhöz az SQL nevű speciális nyelvet használja. A táblákat általában sémáknak nevezett csoportokba rendezik. Sok esetben az adatokat az eredeti formájukból át kell alakítanunk, hogy megfeleljenek a sémának.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> rendszerek dokumentumokat, kulcs-érték párokat, gráfokat vagy más adatmodelleket tárolhatnak. Az Azure Cosmos DB for NoSQL például JSON-dokumentumokat tárol, és SQL-szerű lekérdezéseket támogat. A sémaellenőrzés, az összekapcsolások és a kapcsolati megkötések termékenként eltérnek; a rugalmas séma nem teszi szükségtelenné az adatok ellenőrzését.</li>
<li>Az <a href="https://en.wikipedia.org/wiki/Data_lake">adattó</a> strukturált, félig strukturált és strukturálatlan adatokat is tárolhat eredeti vagy feldolgozott formában. A nagy adathalmazok feldolgozásához elosztott feldolgozásra lehet szükség. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>például oszloporientált formátum strukturált, táblázatos adatokhoz, amelyeket gyakran adattóban tárolnak.</li>
</ul>
</dd>
<dt>3) Adatfeldolgozás</dt>
<dd>
Ez az adatút legizgalmasabb része: az adatokat eredeti formájukból olyan formára alakítjuk, amely/modellbetanításra használható. Strukturálatlan adatok, például szövegek vagy képek esetén előfordulhat, hogy MI-technikákat kell alkalmaznunk a <b>jellemzők</b> adatokból való kinyerésére, ezáltal strukturált formára alakítva azokat.
</dd>
<dt>4) Adatvizualizáció / Emberi felismerések</dt>
<dd>
Gyakran szükségünk van az adatok vizualizálására ahhoz, hogy megértsük őket. A különböző vizualizációk mintázatokat, hiányokat vagy meglepő értékeket tárhatnak fel. A statisztikai módszerek segítenek a hipotézisek értékelésében és az összefüggések számszerűsítésében, de a megfigyelt korreláció önmagában nem bizonyít ok-okozati kapcsolatot.
</dd>
<dt>5) Prediktív modell betanítása</dt>
<dd>
Mivel az adattudomány végső célja, hogy az adatok alapján döntéseket hozhassunk, érdemes lehet alkalmaznunk a <a href="http://github.com/microsoft/ml-for-beginners">gépi tanulás</a> módszereit prediktív modell létrehozásához. Ezután új, hasonló felépítésű adathalmazokkal jóslatokat készíthetünk.
</dd>
</dl>

Természetesen az adatok jellegétől függően egyes lépések kimaradhatnak (például ha az adatok már az adatbázisban vannak, vagy nincs szükség a modell betanítására), más lépéseket pedig többször is megismételhetünk (például az adatfeldolgozást).

## Digitalizáció és digitális átalakulás

Az elmúlt évtizedben számos vállalkozás kezdte felismerni az adatok fontosságát az üzleti döntések meghozatalában.  Ahhoz, hogy az adattudomány alapelveit alkalmazzuk egy vállalkozás működtetésében, először adatokat kell gyűjteni, vagyis digitális formába kell átültetni az üzleti folyamatokat. Ezt **digitalizációnak** nevezzük.  Ha az adatokra adattudományi technikákat alkalmazunk a döntések támogatására, az jelentős termelékenységnövekedéshez (vagy akár az üzleti irány megváltoztatásához) vezethet; ezt **digitális átalakulásnak** nevezzük.

Nézzünk egy példát.  Tegyük fel, hogy van egy adattudományi kurzusunk (például ez), amelyet online tartunk diákoknak, és az adattudomány segítségével szeretnénk továbbfejleszteni. Hogyan tehetjük ezt meg?

Kezdhetjük azzal, hogy megkérdezzük: „Mi digitalizálható?”  A legegyszerűbb megoldás az lenne, ha megmérnénk, mennyi időbe telik minden diáknak az egyes modulok teljesítése, a megszerzett tudást pedig minden modul végén egy feleletválasztós teszttel mérnénk fel. Ha az összes diák teljesítési idejének átlagát vesszük, kideríthetjük, mely modulok okozzák a legtöbb nehézséget, és dolgozhatunk azok egyszerűsítésén.

> Érvelhetsz azzal, hogy ez a megközelítés nem ideális, mivel a modulok hossza eltérő lehet.  Valószínűleg méltányosabb az időt a modul hosszával (a karakterek számával) elosztani, és inkább ezeket az értékeket összehasonlítani.

Amikor elkezdjük elemezni a feleletválasztós tesztek eredményeit, megpróbálhatjuk meghatározni, mely fogalmak megértése okoz nehézséget a diákoknak, és ezeket az információkat felhasználhatjuk a tartalom javítására. Ehhez úgy kell megterveznünk a teszteket, hogy minden kérdés egy adott fogalomhoz vagy tudásrészlethez kapcsolódjon.

A teljesítési mintázatokat a tanulási körülmények, például az eszköz típusa vagy a csendes tanulási helyhez való hozzáférés szerint is összehasonlíthatjuk, ha ezek az adatok megfelelő módon gyűjthetők. A teljesítéshez szükséges idő önmagában nem méri a képességeket: a korábbi tapasztalat, az akadálymentesség, a megszakítások és a kapcsolódási lehetőségek mind befolyásolhatják. Mielőtt módosítanánk a tanfolyamot, vessük össze a méréseket a tanulók önkéntes visszajelzéseivel, és ne zárjunk ki tanulókat életkoruk vagy más demográfiai jellemzőjük alapján.

## Tanulási célok és előfeltételek

Leírod az adattudományi folyamatot, megkülönbözteted a megfigyelést az alátámasztott következtetéstől, és végigköveted egy szöveges példa útját az adatgyűjtéstől a megjelenítésig. Előzetes statisztikai ismeretekre nincs szükség; az alapvető Python-ismeretek hasznosak az opcionális jegyzetfüzethez. Használd a fő [telepítési útmutatót](../../INSTALLATION.md).

Az adatgyűjtés előtt határozz meg célt, engedélyeket és megőrzési időtartamot. A hasznos elemzés lezárulhat egy áttekinthető vizualizációval vagy egy döntéssel is; nem mindig szükséges prediktív modellt tanítani.

## 🚀 Kihívás

### Beállítás és várható eredmény

Kövesd a gyökérszintű [telepítési útmutatót](../../INSTALLATION.md) és telepítsd a függőségeit, mielőtt kiválasztod a notebook kerneljét. Minden notebookot a saját könyvtárából futtass. Alapértelmezés szerint szükség van élő Wikipedia-hozzáférésre; a notebook bemutatja, hogyan adhatsz meg egy mentett HTML-cikket a `WIKIPEDIA_HTML` használatával, ha nincs internetkapcsolat. Ha egy cikk nem érhető el, az meghiúsult adatgyűjtési lépést jelent, nem pedig üres, de sikeres elemzést.

A jegyzetfüzet nem üres cikkszöveget, kulcsszópontszámokat, oszlopdiagramot és szófelhőt állít elő a `outputs` (vagy `COURSE_OUTPUT_DIR`)alatt. Soha nem írja felül a verziókövetett illusztrációt. A [referencia-jegyzetfüzet](solution/notebook.ipynb) elemzi a gépi tanulást; a rangsorok a lekért cikktől függenek. Hasonlíts össze legalább három kifejezést, és magyarázd el, miért nem jelent tudományos következtetést egy kulcsszó pontszáma.

Ebben a kihívásban szövegek vizsgálatával próbálunk az adattudomány területéhez kapcsolódó fogalmakat találni. Letöltjük és feldolgozzuk az adattudományról szóló Wikipédia-cikk szövegét, majd készítünk egy ilyen szófelhőt:

![Szófelhő az adattudományról](../../../../translated_images/hu/ds_wordcloud.664a7c07dca57de0.webp)

Látogass el ide: [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore'), és olvasd végig a kódot. A kódot futtathatod is, és valós időben láthatod, hogyan hajtja végre az összes adatátalakítást. 

> Ha nem tudod, hogyan kell kódot futtatni egy Jupyter Notebookban, olvasd el [ezt a cikket](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Feladatok

* **1. feladat**: Módosítsd a fenti kódot, hogy megtaláld a **Big Data** és a **gépi tanulás** területéhez kapcsolódó fogalmakat.
* **2. feladat**: [Gondolkodj el az adattudományi helyzeteken](assignment.md)

## Közreműködők

Ezt a leckét ♥️-vel [Dmitry Soshnikov](http://soshnikov.com) készítette.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->