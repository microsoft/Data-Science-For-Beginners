# Az adattudomány életciklusa: kommunikáció

|![ Sketchnote készítője: [(@sketchthedocs)](https://sketchthedocs.dev)](../../../../translated_images/hu/16-Communicating.f1d29cd7984442a4.webp)|
|:---:|
| Az adattudomány életciklusa: kommunikáció – _Sketchnote készítője: [@nitya](https://twitter.com/nitya)_ |

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/30)

Ellenőrizd a fenti, előadás előtti kvízzel, mennyit tudsz az előttünk álló témáról!!

## Tanulási célok és előfeltételek

Építs a vizualizációs leckékre és a 15. leckében végzett elemzésedre. A feladat során
válassz közönséget, támassz alá egy világos üzenetet bizonyítékokkal, mutass be egy hozzáférhető
vizuális/és szöveges magyarázatot, és a bizonytalanságot túlzó állítások nélkül kommunikáld
az adatokat. A feladathoz elegendő egy dokumentum- vagy Markdown-szerkesztő.

## Bevezetés

A leckében szereplő Emerson-példák szemléltető kommunikációs helyzetek,
nem pedig egy valós szervezetre vonatkozó bizonyítékok. Használd őket annak gyakorlására, hogyan igazíts egy üzenetet
a közönséghez, ne pedig általános következtetések levonására alkalmas empirikus adathalmazként.

Az opcionális [prezentációs ábrákat tartalmazó munkafüzet](../../../../4-Data-Science-Lifecycle/16-communication/data-communication-emerson-presentation-graphic.xlsx)
kiegészíti ezt a példát. Nyisd meg Excelben vagy egy másik kompatibilis táblázatkezelőben,
hogy megvizsgáld a munkalap és a diagram elrendezését; nincs szükség makrókra. Írd le az
üzenetet szövegesen és vizuálisan is. A feladathoz egy általad kiválasztott
és hivatkozással megadott adathalmazt használj, ne az illusztráció ellenőrizetlen számait.

### Mi a kommunikáció?

Kezdjük a leckét annak meghatározásával, mit jelent kommunikálni. **Kommunikálni annyi, mint információt közvetíteni vagy cserélni..** Az információ lehet ötlet, gondolat, érzés, üzenet, rejtett jel, adat – bármi, amit egy **_feladó_** (valaki, aki információt küld) szeretné, hogy egy **_címzett_** (valaki, aki információt kap) megértsen. Ebben a leckében a feladókat kommunikátornak, a címzetteket pedig közönségnek nevezzük. 

### Adatkommunikáció és történetmesélés

Tudjuk, hogy a kommunikáció célja az információ közvetítése vagy cseréje. Az adatok kommunikálásakor azonban nem szabad, hogy pusztán számokat adj át a közönségednek. A célod az legyen, hogy az adataidra épülő történetet mesélj el – a hatékony adatkommunikáció és a történetmesélés kéz a kézben jár. A közönséged valószínűleg jobban emlékszik majd egy történetre, mint egy számra. A lecke későbbi részében bemutatunk néhány módszert, amelyekkel történetmeséléssel hatékonyabban kommunikálhatod az adataidat. 

### A kommunikáció típusai

A leckében két különböző kommunikációtípusról lesz szó: az egyirányú és a kétirányú kommunikációról.

**Egyirányú kommunikáció** akkor történik, amikor a feladó információt küld a címzettnek, visszajelzés vagy válasz nélkül. Mindennap látunk példákat az egyirányú kommunikációra – például tömeges/e-mailekben, amikor a hírek a legfrissebb történeteket közvetítik, vagy amikor egy televíziós reklám elmagyarázza, miért nagyszerű a termék. Ezekben az esetekben a feladó nem törekszik információcserére, csupán információt kíván közvetíteni vagy átadni.

**Kétirányú kommunikáció** akkor történik, amikor minden érintett fél feladóként és címzettként is működik. A feladó kommunikálni kezd a címzettel, aki visszajelzést vagy választ ad. A kommunikációról általában a kétirányú kommunikáció jut eszünkbe. Többnyire beszélgető emberekre gondolunk – akár személyesen, telefonon, közösségi médiában vagy szöveges üzenetben.

Az adatok kommunikálásakor előfordul, hogy egyirányú kommunikációt használsz ((gondolj egy konferencia-előadásra vagy egy nagyobb csoportnak tartott bemutatóra, ahol utána nem tesznek fel közvetlenül kérdéseket)) és olyan eset is, amikor kétirányú kommunikációt használsz ((gondolj arra, amikor adatokkal próbálsz néhány érdekelt felet meggyőzni a támogatásuk megszerzéséről, vagy egy csapattársat arról, hogy érdemes időt és energiát fordítani valami új létrehozására)).

## Hatékony kommunikáció

### Kommunikátori felelősségeid

Kommunikáció közben a te feladatod gondoskodni arról, hogy a címzett(ek) azt az információt vigyék magukkal, amelyet szeretnél átadni nekik. Amikor adatokat kommunikálsz, nem csupán azt szeretnéd, hogy a címzettek számokat vigyenek magukkal, hanem azt, hogy az adataidra épülő történetet értsék meg. A jó adatkommunikátor jó történetmesélő.

Hogyan mesélhetsz történetet az adatokkal? Sokféle megközelítés létezik; alább öt olyan módszert mutatunk be, amelyet a leckében megvizsgálunk.

1.	Ismerd meg a közönségedet, a kommunikációs csatornádat és a kommunikáció módját
2.	Tartsd szem előtt a célt
3.	Kezeld valódi történetként
4.	Használj jelentéssel bíró szavakat és kifejezéseket
5.	Használj érzelmeket

Az alábbiakban mindegyik stratégiát részletesebben ismertetjük. 

### 1. Ismerd meg a közönségedet, a csatornádat és a kommunikáció módját

Valószínűleg másképp beszélsz a családtagjaiddal, mint a barátaiddal. Más szavakat és kifejezéseket használsz, amelyeket a beszélgetőpartnereid nagyobb valószínűséggel értenek. Az adatok kommunikálásakor is így járj el. Gondold át, kinek kommunikálsz. Vedd figyelembe a céljaikat és azt a helyzetet, amelyben az általad elmagyarázott dolog értelmezhető számukra.

A közönséget gyakran nagyobb kategóriákba sorolhatod. A _Harvard Business Review_ című lap egyik cikkében, „[Hogyan mesélj történetet az adatokkal](https://hbr.org/2013/04/how-to-tell-a-story-with-data)” címmel, Jim Stikeleather, a Dell stratégiai vezetője öt közönségkategóriát határoz meg.

 - **Kezdő**: most találkozik először a témával, de nem szeretné, ha
   túlságosan leegyszerűsítenék
 - **Általános érdeklődésű**: ismeri a témát, de áttekintést szeretne
   és a főbb témák megértésére törekszik
 - **Vezető**: részletes, a gyakorlati alkalmazást támogató képet szeretne kapni a bonyolultabb részletekről és
   az összefüggésekről, a részletekhez is hozzáférve
 - **Szakértő**: további feltárásra és felfedezésre vágyik, kevesebb történetmeséléssel és
   nagy részletességgel
 - **Felsővezető**: csak arra van ideje, hogy megértse a jelentőséget és a következtetéseket, valamint a
   súlyozott valószínűségeket

Ezek a kategóriák segíthetnek eldönteni, hogyan mutasd be az adatokat a közönségednek. 

A közönség kategóriáján kívül azt is érdemes figyelembe venned, milyen csatornán kommunikálsz vele. Más megközelítést igényelhet egy emlékeztető vagy e-mail megírása, mint egy megbeszélés vagy konferencia-előadás. 

A közönség megismerése mellett az is alapvető fontosságú, hogy tudd, hogyan kommunikálsz velük: (egyirányú vagy kétirányú kommunikációt használva) .

Ha a közönséged többsége kezdő, és egyirányú kommunikációt használsz, először oktatnod kell őket, és megfelelő kontextust kell biztosítanod. Ezután mutasd be az adatokat, magyarázd el, mit jelentenek, és miért fontosak. Ilyenkor különösen fontos az egyértelműség, mert a közönség nem tud közvetlenül kérdezni tőled.

Ha a közönséged többsége vezetőkből áll, és kétirányú kommunikációt használsz, valószínűleg nem kell oktatnod a közönséget vagy sok kontextust adnod. Akár rögtön rátérhetsz az összegyűjtött adatokra és arra, miért fontosak. Ebben a helyzetben viszont ügyelned kell az időkeretre és a bemutató irányítására. Kétirányú kommunikáció során (különösen egy olyan vezetői közönséggel, amely „a bonyolult részletek és összefüggések gyakorlati alkalmazását támogató, részletes megértésre” törekszik) a beszélgetés közben felmerülő kérdések olyan irányba terelhetik a megbeszélést, amely nem kapcsolódik az elmesélni kívánt történethez. Ilyenkor visszaterelheted a beszélgetést a megfelelő irányba, és folytathatod a történetedet.


### 2. Tartsd szem előtt a célt

A célt szem előtt tartani azt jelenti, hogy még a kommunikáció megkezdése előtt tisztában vagy azzal, milyen fő üzeneteket szeretnél átadni a közönségednek. Ha előre átgondolod, mit szeretnél, hogy magukkal vigyenek, olyan történetet alkothatsz, amelyet követni tudnak. A cél szem előtt tartása egyirányú és kétirányú kommunikáció esetén is hasznos.

Hogyan tartsd szem előtt a célt? Mielőtt kommunikálnád az adataidat, írd le a legfontosabb üzeneteidet. Aztán a történet előkészítésének minden lépésénél kérdezd meg magadtól: „Hogyan illeszkedik ez az elmesélni kívánt történethez?”

Figyelem! – Bár ideális a célt szem előtt tartva kezdeni, nem szabad kizárólag azokat az adatokat kommunikálnod, amelyek alátámasztják az előre eltervezett üzeneteidet. Ezt szelektív adatközlésnek nevezik: ilyenkor a kommunikátor csak az állítását alátámasztó adatokat mutatja be, a többit pedig figyelmen kívül hagyja.

Mutass be az előre eltervezett üzeneteket megkérdőjelező és azokat alátámasztó bizonyítékokat is. Módosítsd vagy pontosítsd a következtetésedet, ha ezt indokolják a bizonyítékok, és magyarázd el, mi marad bizonytalan. A történetnek kell követnie a bizonyítékokat, nem fordítva.


### 3. Kezeld valódi történetként

A hagyományos történetnek öt szakasza van. Talán az expozíció, a kibontakozás, a csúcspont, a lecsengés és a befejezés nevekkel találkoztál. Vagy a könnyebben megjegyezhető felütés, konfliktus, csúcspont, lezárás és következtetés elnevezésekkel. Az adatok és a történet kommunikálásakor hasonló megközelítést alkalmazhatsz. 

Kezdheted a kontextussal: teremtsd meg a hátteret, és gondoskodj arról, hogy a közönséged ugyanazt értse a helyzeten. Ezután vezesd be a konfliktust. Miért kellett összegyűjtened ezeket az adatokat? Milyen problémákat akartál megoldani? Ezt követi a csúcspont. Mik az adatok? Mit jelentenek? Milyen megoldásokra utalnak? Ezután jön a lezárás, ahol újra megfogalmazhatod a problémát és a javasolt megoldás(ok). Végül következik a befejezés, amelyben összefoglalhatod a fő üzeneteket és a csapat általad javasolt következő lépéseit.

### 4. Használj jelentéssel bíró szavakat és kifejezéseket

Ha együtt dolgoznánk egy terméken, és azt mondanám neked, hogy „A felhasználóinknak sokáig tart a regisztráció a platformunkon”, szerinted mennyi az a „sokáig”? Egy óra? Egy hét? Nehéz megmondani. És ha ugyanezt egy egész közönségnek mondanám? A jelenlévők mindegyike másképp képzelhetné el, mennyi időbe telik a felhasználóknak regisztrálni a platformunkon. 

Ehelyett mi lenne, ha azt mondanám: „A felhasználóinknak átlagosan 3 percbe telik regisztrálni a platformunkon.”

Ez az üzenet egyértelműbb. Adatok kommunikálásakor könnyű azt hinni, hogy a közönséged minden tagja ugyanúgy gondolkodik, mint te. Ez azonban nem mindig van így. Kommunikátorként az egyik felelősséged, hogy egyértelművé tedd, mit jelentenek az adataid. Ha az adatok vagy a történeted nem világos, a közönséged nehezen tudja követni, és kevésbé valószínű, hogy megérti a fő üzeneteidet. 

Jelentéssel bíró szavak és kifejezések használatával világosabban kommunikálhatod az adatokat, mint homályos megfogalmazásokkal. Íme néhány példa. 

 - Lenyűgöző *évünk* volt! 
	 - Valaki szerint a lenyűgöző év 2–3%-os bevételnövekedést jelent, más pedig 50–60%-os növekedésre gondolhat. 
 - A felhasználóink sikerességi aránya *drámaian*.
	 - Mekkora növekedést jelent az, hogy drámai?
 - Ez a vállalkozás *jelentős* erőfeszítést igényel.
	 - Mekkora erőfeszítés számít jelentősnek?

A homályos szavak hasznosak lehetnek egy újabb adatmennyiség felvezetésére vagy az éppen elmesélt történet összefoglalására. Arra azonban ügyelj, hogy a bemutatód minden része világos legyen a közönséged számára. 
 

### 5. Használj érzelmeket

A történetmesélésben kulcsfontosságúak az érzelmek. Még fontosabbak, ha adatokkal mesélsz történetet. Az adatok kommunikálásakor minden a közönségnek szánt fő üzenetek köré épül. Ha érzelmeket váltasz ki a közönségedből, az segít nekik együttérezni, és növeli annak esélyét, hogy cselekedjenek. Az érzelmek azt is valószínűbbé teszik, hogy a közönség emlékezni fog az üzenetedre. 

Televíziós reklámokban már találkozhattál ezzel. Egyes reklámok nagyon komorak, és szomorú érzelmekre építve teremtenek kapcsolatot a közönségükkel, hogy igazán kiemeljék a bemutatott adatokat. Más reklámok derűsek és vidámak, így a közönség a bemutatott adatokat is boldog érzésekkel társíthatja. 

Hogyan használhatsz érzelmeket az adatok kommunikálásakor? Íme néhány módszer. 

 - Használj visszajelzéseket és személyes történeteket 
	- Adatgyűjtéskor próbálj mennyiségi és minőségi adatokat is gyűjteni, majd kommunikáció közben mindkét típust építsd be. Ha az adataid elsősorban mennyiségiek, kérj személyes történeteket, hogy többet tudj meg az érintettek tapasztalatairól.
 - Használj képeket
	 - A képek segítenek a közönségnek beleélni magukat egy helyzetbe. Ha
	   képeket használsz, olyan érzelmek felé terelheted a közönséget, amelyekről úgy gondolod,
	   hogy az adataiddal kapcsolatban át kellene élniük.
 - Használj színeket
	 - A különböző színek különböző érzelmeket váltanak ki. Alább néhány népszerű színt és az általuk kiváltott érzelmeket soroljuk fel. Ne feledd, hogy a színek jelentése kultúránként eltérhet. 
		 - A kék általában a béke és a bizalom érzését kelti
		 - A zöldet általában a természethez és a környezethez társítjuk
		 - A piros általában a szenvedélyt és az izgalmat jelképezi
		 - A sárga általában az optimizmust és a boldogságot jelképezi

## Kommunikációs esettanulmány

Emerson egy mobilalkalmazás termékmenedzsere, aki azt szeretné megvizsgálni, hogy a hétvégi válaszadási késések összefüggnek-e az alacsonyabb értékelésekkel. A történetmesélés gyakorlására ez a kitalált helyzet abból indul ki, hogy azok az ügyfelek, akiknek a panaszára 48 órán belül nem érkezik válasz, 32%-kal nagyobb valószínűséggel adnak 1-es vagy 2-es értékelést, mint azok, akiknek a panaszára hamarabb válaszolnak. Ez csupán szemléltető feltételezés, nem a munkafüzetből kiszámított eredmény.

A munkafüzet első diagramja 142 panaszt és 100 dicséretet hasonlít össze, nem a hétvégéket a hétköznapokkal. Nem támasztja alá azt az állítást, hogy hétvégén 42%-kal több panasz érkezik. A kérdés vizsgálatához Emersonnak dátummal ellátott panaszokra, válaszadási időkre, értékelésekre és megfelelő összehasonlításra lenne szüksége, például a napi vagy aktív ügyfelenkénti panaszok számára.

A kutatás elvégzése után Emersonnak van néhány megoldási javaslata, amelyek kezelhetik a problémát. Emerson egy 30 perces megbeszélést szervez a vállalat három vezetőjével, hogy ismertesse az adatokat és a javasolt megoldásokat.

A megbeszélés során Emerson célja annak elmagyarázása, hogyan javíthatná a két javasolt változtatás a válaszidőt és az ügyfélélményt. A minősítésekre és a bevételre gyakorolt hatásukat még tesztelni kell.

**1. megoldás.** Ügyfélszolgálati munkatársak felvétele a hétvégi munkavégzéshez

**2. megoldás.** Új ügyfélszolgálati jegykezelő rendszer beszerzése, amelyben az ügyfélszolgálati munkatársak könnyen felismerhetik, mely panaszok várakoznak a legrégebb óta a sorban – így tudni fogják, melyekkel kell a leghamarabb foglalkozni.

A megbeszélésen Emerson 5 percet tölt annak elmagyarázásával, miért rossz az alacsony alkalmazás-áruházi értékelés, 10 percet a kutatási folyamat és a trendek azonosításának bemutatásával, 10 percet néhány friss ügyfélpanasz áttekintésével, az utolsó 5 percben pedig csak felületesen veszi végig a 2 lehetséges megoldást.

Hatékonyan kommunikált Emerson a megbeszélésen?

A megbeszélésen az egyik vállalatvezető arra a 10 percre összpontosított, amelyet Emerson az ügyfélpanaszok áttekintésével töltött. A megbeszélés után ezeket a panaszokat tartotta meg egyedül az emlékezetében. Egy másik vezető elsősorban Emersonnak a kutatási folyamatról szóló ismertetésére figyelt. A harmadik vezető emlékezett az Emerson által javasolt megoldásokra, de nem volt biztos abban, hogyan lehetne azokat megvalósítani. 

A fenti helyzetben látható, hogy jelentős különbség volt aközött, hogy Emerson mit szeretett volna, ha a vezetők megjegyeznek, és hogy végül mit vittek magukkal a megbeszélésről. Az alábbiakban egy másik megközelítést mutatunk be, amelyet Emerson megfontolhat.

Hogyan javíthatna Emerson ezen a megközelítésen? 
Kontextus, konfliktus, csúcspont, lezárás, következtetés
**Kontextus** - Emerson az első 5 percben bemutathatná a teljes helyzetet, és meggyőződhetne arról, hogy a vezetők értik, miként befolyásolják a problémák a vállalat számára kulcsfontosságú mutatókat, például a bevételt. 

Ezt így lehetne bemutatni: „Jelenleg az alkalmazásunk értékelése az alkalmazás-áruházban 2,5. Az alkalmazás-áruházi értékelések kulcsfontosságúak az App Store Optimization szempontjából, ami befolyásolja, hány felhasználó látja az alkalmazásunkat a keresési találatok között, illetve hogyan ítélik meg azt a leendő felhasználók. És természetesen a felhasználóink száma közvetlenül összefügg a bevétellel.”

**Konfliktus** Ezután Emerson a következő körülbelül 5 percben rátérhet a konfliktusra.

Ez így hangozhatna: „A hipotézisünk szerint a válaszadás késedelme hozzájárul az alacsonyabb értékelésekhez. A forgatókönyv abból indul ki, hogy 32%-kal nagyobb az 1-es vagy 2-es értékelés valószínűsége, ha egy panaszra 48 órán belül nem válaszolnak. Ezt az összehasonlítást ellenőriznünk kell, és meg kell vizsgálnunk a hétvégi válaszidőket, mielőtt a létszám módosítását javasolnánk.” A 32%-os relatív növekedés nem 32 százalékpontos növekedést jelent. A láthatóságra vagy a bevételre vonatkozó előrejelzéseket is bizonyítékokkal és a bizonytalanság feltüntetésével kell alátámasztani.

**Csúcspont** Az alapok lefektetése után Emerson körülbelül 5 percre rátérhet a csúcspontra. 

Emerson bemutathatná a javasolt megoldásokat, ismertethetné, hogyan kezelnék a felvázolt problémákat, hogyan lehetne beilleszteni őket a meglévő munkafolyamatokba, mennyibe kerülnének, és mekkora lenne a befektetésarányos megtérülésük. Akár képernyőképeket vagy drótvázakat is mutathatna arról, hogyan néznének ki a megoldások bevezetésük után. Emerson megoszthatna visszajelzéseket olyan felhasználóktól is, akiknek a panaszát több mint 48 óra alatt kezelték, valamint egy olyan vállalaton belüli ügyfélszolgálati munkatárs véleményét, aki elmondja, mit gondol a jelenlegi jegykezelő rendszerről. 

**Lezárás** Emerson most 5 percet szánhat a vállalat problémáinak újbóli összefoglalására, a javasolt megoldások áttekintésére, valamint annak ismertetésére, miért éppen ezek a megfelelő megoldások. 

**Következtetés** Mivel ez egy néhány érintett részvételével zajló megbeszélés, amelyen kétirányú kommunikációra is sor kerül, Emerson 10 percet hagyhat a kérdésekre, hogy a vezetők számára esetleg nem világos részeket még a megbeszélés vége előtt tisztázhassák. 

Ha Emerson a 2. #megközelítést választaná, sokkal valószínűbb, hogy a vezetők pontosan azt viszik magukkal a megbeszélésről, amit Emerson szeretett volna: hogy javítani lehet a panaszok és hibák kezelésén, és két megoldás is bevezethető ennek érdekében. Ez a megközelítés sokkal hatékonyabb módja lenne az adatok és az általuk elmesélt történet bemutatásának.  


## Összegzés

### A főbb pontok összefoglalása

 - A kommunikáció információk közlését vagy cseréjét jelenti.
 - Az adatok kommunikálásakor nem az a cél, hogy egyszerűen számokat adj át a közönségednek. A cél az, hogy az adatokkal alátámasztott történetet mesélj el. 
 - A kommunikációnak két típusa van: az egyirányú kommunikáció, (amikor az információt válasz elvárása nélkül közlik,) és a kétirányú kommunikáció, (amikor az információ oda-vissza áramlik.)
 - Számos stratégiát alkalmazhatsz arra, hogy történetet mesélj az adataiddal; az áttekintett 5 stratégia a következő:
	 - Ismerd meg a közönségedet, az eszközt és a kommunikációs módszert
	 - A célt tartsd szem előtt
	 - Kezeld úgy, mint egy valódi történetet
	 - Használj kifejező szavakat és fordulatokat
	 - Kelts érzelmeket

### Ajánlott önálló tanulási források

[A történetmesélés öt C-je – Articulate Persuasion](http://articulatepersuasion.com/the-five-cs-of-storytelling/)

[1.4 A kommunikátorként viselt felelősséged – Business Communication for Success (umn.edu)](https://open.lib.umn.edu/businesscommunication/chapter/1-4-your-responsibilities-as-a-communicator/)

[Hogyan mesélj el egy történetet az adatokkal (hbr.org)](https://hbr.org/2013/04/how-to-tell-a-story-with-data)

[Kétirányú kommunikáció: 4 tipp az elkötelezettebb munkahelyért (yourthoughtpartner.com)](https://www.yourthoughtpartner.com/blog/bid/59576/4-steps-to-increase-employee-engagement-through-two-way-communication)

[6 tömör lépés a kiváló adatmeséléshez – BarnRaisers, LLC (barnraisersllc.com)](https://barnraisersllc.com/2021/05/02/6-succinct-steps-to-great-data-storytelling/)

[Hogyan mesélj el egy történetet az adatokkal | Lucidchart Blog](https://www.lucidchart.com/blog/how-to-tell-a-story-with-data)

[A hatékony történetmesélés 6 C-je a közösségi médiában | Cooler Insights](https://coolerinsights.com/2018/06/effective-storytelling-social-media/)

[Az érzelmek jelentősége az előadásokban | Ethos3 – prezentációs képzéssel és tervezéssel foglalkozó ügynökség](https://ethos3.com/2015/02/the-importance-of-emotions-in-presentations/)

[Adatmesélés: érzelmek és racionális döntések összekapcsolása (toucantoco.com)](https://www.toucantoco.com/en/blog/data-storytelling-dataviz)

[Érzelmi reklámozás: így használják a márkák az érzelmeket a vásárlás ösztönzésére (hubspot.com)](https://blog.hubspot.com/marketing/emotions-in-advertising-examples)

[Színek kiválasztása a prezentációs diákhoz | Think Outside The Slide](https://www.thinkoutsidetheslide.com/choosing-colors-for-your-presentation-slides/)

[Hogyan mutass be adatokat [10 Expert Tips] | ObservePoint](https://resources.observepoint.com/blog/10-tips-for-presenting-data)

[Microsoft Word - Persuasive Instructions.doc (tpsnva.org)](https://www.tpsnva.org/teach/lq/016/persinstr.pdf)

[Az adatok történetének ereje (thinkhdi.com)](https://www.thinkhdi.com/library/supportworld/2019/power-story-your-data.aspx)

[Gyakori hibák az adatok bemutatásakor (perceptualedge.com)](https://www.perceptualedge.com/articles/ie/data_presentation.pdf)

[Infografika: 15 gyakori adathiba, amelyet érdemes elkerülni (visualcapitalist.com)](https://www.visualcapitalist.com/here-are-15-common-data-fallacies-to-avoid/)

[Cherry-picking: amikor az emberek figyelmen kívül hagyják a nekik nem tetsző bizonyítékokat – Effectiviology](https://effectiviology.com/cherry-picking/#How_to_avoid_cherry_picking)

[Mesélj történeteket az adatokkal: kommunikáció az adattudományban | Sonali Verghese tollából | Towards Data Science](https://towardsdatascience.com/tell-stories-with-data-communication-in-data-science-5266f7671d7)

[1. Adatok kommunikálása – Adatok kommunikálása Tableau-val [Book] (oreilly.com)](https://www.oreilly.com/library/view/communicating-data-with/9781449372019/ch01.html)

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/31)

Ismételd át a tanultakat a fenti előadás utáni kvízzel!!


## Feladat

[Mesélj el egy történetet](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->