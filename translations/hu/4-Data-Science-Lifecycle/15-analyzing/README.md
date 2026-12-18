# Az adattudományi életciklus: elemzés

|![ A sketchnote készítője: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Az adattudományi életciklus: elemzés – _A sketchnote készítője: [@nitya](https://twitter.com/nitya)_ |

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Tanulási célok és előfeltételek

Használd a kurzus Python-környezetét, és indítsd el a lecke jegyzetfüzetét a
mappában. A 7. és 14. leckére építve összegezzük, mintát veszünk az adatokból, és
lekérdezzük őket; feltárjuk az ellentmondásokat; valamint elmagyarázzuk, miért nem bizonyítják önmagukban a mintázatok az ok-okozati összefüggést, és miért nem garantálják a reprezentativitást.
a reprezentativitást.

Az adatéletciklus elemzési szakaszában azt vizsgáljuk, hogy a rendelkezésre álló adatok alkalmasak-e egy kérdés megválaszolására. Kiderülhet, hogy további vagy más jellegű bizonyítékokra van szükség. Ebben a lépésben azt is értékelhetjük, hogy egy modell a kívánt problémát oldja-e meg. Ez a lecke a feltáró adatelemzésre összpontosít (EDA): olyan technikákra, amelyekkel modellezés előtt feltárhatók a jellemzők, az összefüggések és a korlátok.

 Egy példaként szolgáló adatkészletet használunk a [Kaggle-ről](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) annak bemutatására, hogyan alkalmazható mindez Python és a Pandas könyvtár segítségével. Ez az adatkészlet néhány gyakori, e-mailekben előforduló szó előfordulásszámát tartalmazza; az e-mailek forrása névtelen. A folytatáshoz használd az ebben a mappában található [jegyzetfüzetet](notebook.ipynb) .

## Feltáró adatelemzés

Az életciklus adatgyűjtési szakaszában szerezzük be az adatokat, és ekkor fogalmazzuk meg az aktuális problémákat és kérdéseket. De honnan tudjuk, hogy az adatok segíthetnek-e elérni a kívánt eredményt? 
Emlékezzünk arra, hogy az adatkutató a következő kérdéseket teheti fel az adatok megszerzésekor:

-   Van elég adatom a probléma megoldásához?
-   Megfelelő minőségűek az adatok ehhez a problémához?
-   Ha az adatok további információkat tárnak fel, érdemes-e módosítanunk vagy újrafogalmaznunk a célokat?
A feltáró adatelemzés során megismerkedünk az adatokkal; ez segíthet megválaszolni ezeket a kérdéseket, és feltárni az adatkészlettel való munka kihívásait is. Nézzünk meg néhány technikát, amelyekkel mindez megvalósítható.

## Adatprofilozás, leíró statisztika és Pandas

Hogyan mérjük fel, hogy van-e elég adatunk a probléma megoldásához? Az adatprofilozás leíró statisztikai technikákkal összefoglalhatja és feltárhatja az adatkészlet általános jellemzőit. Az adatprofilozás segít megérteni, mi áll rendelkezésünkre, a leíró statisztika pedig azt, hogy az egyes dolgokból mennyi áll rendelkezésre. 

A korábbi leckékben a pandas [`describe()` metódusát](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) használtuk a numerikus oszlopok összegzésére. A metódus megadja a hiányzó értékektől eltérő elemek számát, a minimum- és maximumértékeket, az átlagokat, a szórásokat és a kvantiliseket. Ezek az összesítések segítenek áttekinteni az adatok teljességét és a szokatlan értékeket, de önmagukban nem bizonyítják, hogy az adatok elegendőek vagy reprezentatívak.

## Mintavételezés és lekérdezés

Egy nagy adatkészlet teljes feltárása időigényes lehet. A minta az adatok egy kisebb részhalmaza, amely segít az áttekintésükben. Egy nagyobb, jól megtervezett minta csökkentheti a véletlenszerű bizonytalanságot, de a méret önmagában nem szünteti meg a kiválasztási torzítást. Ahhoz, hogy az eredményeket a teljes sokaságra általánosítsuk, értenünk kell, hogyan választották ki a megfigyeléseket. A jegyzetfüzet ezt használja: `random_state=42` így a tízsoros áttekintés megismételhető; ettől azonban az e-mailek eredeti forrása még nem válik reprezentatívvá.
A Pandas könyvtárában megtalálható a [`sample()` függvény,](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) amelynek megadhatjuk, hány véletlenszerű mintát szeretnénk kapni és felhasználni. 

Az adatok általános lekérdezése segíthet megválaszolni néhány általános kérdést, illetve megvizsgálni az esetleges feltevéseinket. A mintavételezéssel ellentétben a lekérdezések lehetővé teszik, hogy irányítsuk a vizsgálatot, és az adatok azon részeire összpontosítsunk, amelyekkel kapcsolatban kérdéseink vannak. 
A [`query()` metódus](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) feltétel alapján szűri a **sorokat** . A jegyzetfüzetben a következő `email_df.query("the < to")` olyan e-maileket választ ki, amelyekben a „to” többször fordul elő, mint a „the”. Az oszlopok kiválasztása ettől különálló művelet, például a `email_df[["the", "to"]]`.

## Feltárás vizualizációkkal

Nem kell megvárnod, amíg az adatokat teljesen megtisztítjuk és elemezzük, hogy elkezdhessünk vizualizációkat készíteni. Sőt, a feltárás közben létrehozott vizuális megjelenítés segíthet az adatokban található mintázatok, összefüggések és problémák felismerésében. A vizualizációk emellett lehetőséget adnak arra, hogy megosszuk az információkat azokkal is, akik nem vesznek részt az adatkezelésben, és tisztázzunk olyan további kérdéseket, amelyek az adatgyűjtési szakaszban nem merültek fel. További információért lásd a [vizualizációkról szóló részt](../../3-Data-Visualization/README.md) , ahol megismerhetsz néhány népszerű vizuális feltárási módszert.

## Ellentmondások feltárása

A lecke valamennyi témája segíthet a hiányzó vagy ellentmondásos értékek felismerésében, a pandas pedig függvényeket biztosít ezek némelyikének ellenőrzésére. [isna() vagy isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) segítségével ellenőrizhetők a hiányzó értékek. Az ilyen értékek feltárásának egyik fontos része annak vizsgálata, hogy eredetileg miért kerültek ilyen állapotba. Ez segíthet eldönteni, milyen [lépéseket tegyünk a probléma megoldására](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Feladat

[Válaszok feltárása](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->