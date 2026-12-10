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
Fontos szempont, <b>hogyan tároljuk</b> az adatokat, vagyis hogyan strukturáljuk őket a gyorsabb feldolgozás érdekében.  Különféle adatbázisok tárolnak strukturált és strukturálatlan adatokat; ezekkel <a href="../../2-Working-With-Data/README.md">a kurzusunk során foglalkozunk</a>.
</dd>
<dt>Nagy adatok</dt>
<dd>
Gyakran kell nagyon nagy mennyiségű, viszonylag egyszerű szerkezetű adatot tárolnunk és feldolgoznunk.  Vannak speciális megközelítések és eszközök arra, hogy az ilyen adatokat elosztott módon, egy számítógépklaszteren tároljuk, és hatékonyan dolgozzuk fel.
</dd>
<dt>Gépi tanulás</dt>
<dd>
Az adatok megértésének egyik módja, ha <b>modellt építünk</b>, amely képes előre jelezni a kívánt eredményt. Az adatokból modellek létrehozását <b>gépi tanulásnak</b> nevezzük. Ha többet szeretnél megtudni róla, érdemes megnézned a <a href="https://aka.ms/ml-beginners">Gépi tanulás kezdőknek</a> tananyagunkat.
</dd>
<dt>Mesterséges intelligencia</dt>
<dd>
A mesterséges intelligencia (MI) szintén adatokra támaszkodik, és olyan, nagy összetettségű modellek létrehozásával foglalkozik, amelyek utánozzák az emberi gondolkodási folyamatokat.  A gépi tanulás az MI egyik területe. Az MI módszereivel gyakran strukturálatlan adatokból (például természetes nyelvből) nyerhetünk strukturált meglátásokat.
</dd>
<dt>Vizualizáció</dt>
<dd>
Az emberek számára hatalmas mennyiségű adat nehezen értelmezhető, de ha hasznos vizualizációkat készítünk belőle, jobban átláthatjuk az adatokat, és következtetéseket vonhatunk le. Ezért fontos, hogy sokféleképpen tudjunk információt vizualizálni – ezzel a kurzusunk <a href="../../3-Data-Visualization/README.md">3. fejezetében</a> foglalkozunk. A kapcsolódó területek közé tartozik az <b>infografika</b> és általában az <b>ember–számítógép interakció</b> is. 
</dd>
</dl>

## Adattípusok

Ahogy már említettük, az adatok mindenütt jelen vannak.  Csak a megfelelő módon kell rögzítenünk őket!  Hasznos különbséget tenni a **strukturált** és a **strukturálatlan** adatok között. Az előbbi általában jól strukturált formában, gyakran táblázatként vagy több táblázatból álló gyűjteményként jelenik meg, míg az utóbbi csupán fájlok gyűjteménye.  Néha **félig strukturált** adatokról is beszélhetünk, amelyek valamilyen szerkezettel rendelkeznek, de az jelentősen eltérő lehet.

| Strukturált                                                                   | Félig strukturált                                                                                | Strukturálatlan                         |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Telefonszámokkal együtt szereplő személyek listája                           | Hivatkozásokat tartalmazó Wikipédia-oldalak                                                     | A Britannica enciklopédia szövege       |
| Egy épület összes helyiségének hőmérséklete percenként, az elmúlt 20 évben    | Szerzőket, megjelenési dátumot és kivonatot tartalmazó tudományos cikkek gyűjteménye JSON-formátumban | Vállalati dokumentumokat tartalmazó fájlmegosztás |
| Az épületbe belépő összes személy életkorára és nemére vonatkozó adat         | Internetes oldalak                                                                              | Térfigyelő kamera nyers videófelvétele  |

## Honnan szerezhetünk adatokat?

Számos lehetséges adatforrás létezik, lehetetlen lenne mindet felsorolni! Azonban említsünk meg néhány tipikus helyet, ahonnan adatokat szerezhetsz:

* **Strukturált**
  - **Dolgok internete** (IoT), beleértve a különféle érzékelőktől, például hőmérséklet- vagy nyomásérzékelőktől származó adatokat, rengeteg hasznos információt nyújt.  Ha például egy irodaház fel van szerelve IoT-érzékelőkkel, automatikusan szabályozhatjuk a fűtést és a világítást a költségek minimalizálása érdekében. 
  - **Kérdőívek**, amelyeket vásárlás után vagy egy webhely felkeresését követően töltetünk ki a felhasználókkal.
  - A **viselkedés elemzése** például segíthet megérteni, hogy egy felhasználó milyen mélyen jut el egy webhelyen, és általában miért hagyja el az oldalt.
* **Strukturálatlan**
  - A **szövegek** gazdag forrásai lehetnek a meglátásoknak, például egy általános **hangulatelemzési pontszám** vagy a kulcsszavak és a szemantikai jelentés kinyerése révén.
  - **Képek** vagy **videók**. Egy térfigyelő kamerából származó videó felhasználható az úton zajló forgalom becslésére, és figyelmeztetheti az embereket a lehetséges forgalmi dugókra.
  - A webszerver **naplói** segítségével megérthetjük, mely oldalainkat látogatják a leggyakrabban, és mennyi ideig.
* Félig strukturált
  - A **közösségi hálózatok** gráfjai nagyszerű adatforrások lehetnek a felhasználók személyiségéről és az információk terjedésének várható hatékonyságáról.
  - Ha van egy csomó fényképünk egy partiról, megpróbálhatunk **csoportdinamikai** adatokat kinyerni azáltal, hogy gráfot készítünk az egymást fényképező emberekről.

A különböző lehetséges adatforrások ismeretében elgondolkodhatsz olyan helyzeteken, amelyekben az adattudományi technikák alkalmazásával jobban megérthetjük a helyzetet és javíthatjuk az üzleti folyamatokat. 

## Mit tehetsz az adatokkal?

Az adattudományban az adat útjának alábbi lépéseire összpontosítunk:

<dl>
<dt>1) Adatgyűjtés</dt>
<dd>
Az első lépés az adatok összegyűjtése.  Sok esetben ez egyszerű folyamat lehet, például amikor egy webalkalmazás adatokat küld egy adatbázisba, máskor azonban speciális technikákra van szükség. Az IoT-érzékelőkből származó adatok például túl nagy mennyiségűek lehetnek, ezért bevett gyakorlat olyan pufferelő végpontokat használni, mint az IoT Hub, hogy az összes adatot összegyűjtsük a további feldolgozás előtt.
</dd>
<dt>2) Adattárolás</dt>
<dd>
Az adatok tárolása kihívást jelenthet, különösen akkor, ha nagy adatmennyiségről van szó.  Az adattárolás módjának kiválasztásakor érdemes előre átgondolni, hogyan szeretnénk majd lekérdezni az adatokat.  Az adatok tárolására többféle lehetőség van:
<ul>
<li>A relációs adatbázis táblák gyűjteményét tárolja, és egy SQL nevű speciális nyelvet használ a lekérdezésükhöz. A táblák jellemzően sémáknak nevezett különböző csoportokba rendeződnek. Sok esetben az adatokat az eredeti formájukból át kell alakítanunk, hogy megfeleljenek a sémának.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">A NoSQL</a> adatbázis, például a <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, nem ír elő sémákat az adatok számára, és összetettebb adatok tárolását is lehetővé teszi, például hierarchikus JSON-dokumentumok vagy gráfok formájában. A NoSQL-adatbázisok azonban nem rendelkeznek az SQL gazdag lekérdezési lehetőségeivel, és nem tudják kikényszeríteni a hivatkozási integritást, vagyis az adatok táblákon belüli szerkezetére és a táblák közötti kapcsolatokra vonatkozó szabályokat.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Az adattó</a> tárolás nagy, nyers, strukturálatlan formájú adatgyűjteményekhez használható. Az adattavakat gyakran nagy adatmennyiségek esetén alkalmazzák, amikor az összes adat nem fér el egyetlen gépen, ezért azt szerverek klaszterén kell tárolni és feldolgozni. A <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> olyan adatformátum, amelyet gyakran használnak nagy adatmennyiségek kezelésére.</li> 
</ul>
</dd>
<dt>3) Adatfeldolgozás</dt>
<dd>
Ez az adat útjának legizgalmasabb része: ilyenkor az adatokat eredeti formájukból olyan formába alakítjuk, amely vizualizációra vagy modell betanítására használható.  Strukturálatlan adatok, például szövegek vagy képek esetén előfordulhat, hogy MI-technikákra van szükségünk ahhoz, hogy **jellemzőket** nyerjünk ki az adatokból, és így strukturált formába alakítsuk őket.
</dd>
<dt>4) Vizualizáció / emberi meglátások</dt>
<dd>
Az adatok megértéséhez gyakran vizualizálnunk kell őket.  Ha sokféle vizualizációs technika áll rendelkezésünkre, megtalálhatjuk a megfelelő nézetet ahhoz, hogy felismerjünk valamit. Az adattudósoknak gyakran „játszaniuk kell az adatokkal”: többször is megjelenítik őket, és összefüggéseket keresnek.  Emellett statisztikai módszereket is használhatunk egy hipotézis tesztelésére, vagy a különböző adatok közötti korreláció igazolására.   
</dd>
<dt>5) Prediktív modell betanítása</dt>
<dd>
Mivel az adattudomány végső célja, hogy az adatok alapján döntéseket hozhassunk, a <a href="http://github.com/microsoft/ml-for-beginners">gépi tanulás</a> módszereivel prediktív modellt építhetünk.  Ezt aztán hasonló szerkezetű új adathalmazok felhasználásával előrejelzések készítésére használhatjuk.
</dd>
</dl>

Természetesen az adatok jellegétől függően egyes lépések kimaradhatnak (például ha az adatok már az adatbázisban vannak, vagy nincs szükség a modell betanítására), más lépéseket pedig többször is megismételhetünk (például az adatfeldolgozást).

## Digitalizáció és digitális átalakulás

Az elmúlt évtizedben számos vállalkozás kezdte felismerni az adatok fontosságát az üzleti döntések meghozatalában.  Ahhoz, hogy az adattudomány alapelveit alkalmazzuk egy vállalkozás működtetésében, először adatokat kell gyűjteni, vagyis digitális formába kell átültetni az üzleti folyamatokat. Ezt **digitalizációnak** nevezzük.  Ha az adatokra adattudományi technikákat alkalmazunk a döntések támogatására, az jelentős termelékenységnövekedéshez (vagy akár az üzleti irány megváltoztatásához) vezethet; ezt **digitális átalakulásnak** nevezzük.

Nézzünk egy példát.  Tegyük fel, hogy van egy adattudományi kurzusunk (például ez), amelyet online tartunk diákoknak, és az adattudomány segítségével szeretnénk továbbfejleszteni. Hogyan tehetjük ezt meg?

Kezdhetjük azzal, hogy megkérdezzük: „Mi digitalizálható?”  A legegyszerűbb megoldás az lenne, ha megmérnénk, mennyi időbe telik minden diáknak az egyes modulok teljesítése, a megszerzett tudást pedig minden modul végén egy feleletválasztós teszttel mérnénk fel. Ha az összes diák teljesítési idejének átlagát vesszük, kideríthetjük, mely modulok okozzák a legtöbb nehézséget, és dolgozhatunk azok egyszerűsítésén.

> Érvelhetsz azzal, hogy ez a megközelítés nem ideális, mivel a modulok hossza eltérő lehet.  Valószínűleg méltányosabb az időt a modul hosszával (a karakterek számával) elosztani, és inkább ezeket az értékeket összehasonlítani.

Amikor elkezdjük elemezni a feleletválasztós tesztek eredményeit, megpróbálhatjuk meghatározni, mely fogalmak megértése okoz nehézséget a diákoknak, és ezeket az információkat felhasználhatjuk a tartalom javítására. Ehhez úgy kell megterveznünk a teszteket, hogy minden kérdés egy adott fogalomhoz vagy tudásrészlethez kapcsolódjon.

Ha még tovább bonyolítanánk a dolgot, ábrázolhatnánk az egyes modulok elvégzéséhez szükséges időt a diákok korcsoportja szerint. Kiderülhet, hogy bizonyos korcsoportok számára indokolatlanul sokáig tart a modul elvégzése, vagy hogy a diákok még a befejezése előtt abbahagyják. Ez segíthet abban, hogy korosztályi ajánlásokat adjunk a modulhoz, és mérsékeljük az emberek elégedetlenségét, amelyet a téves elvárások okoznak.

## 🚀 Kihívás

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