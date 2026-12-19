# Bevezetés az adatetikai kérdésekbe

|![ Sketchnote készítője: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/02-Ethics.728d166895302ab0.webp)|
|:---:|
| A data science etikája – _Sketchnote készítője: [@nitya](https://twitter.com/nitya)_ |

---

Mindannyian adatokkal körülvett világban élő adatpolgárok vagyunk.

Az adatpiacok lehetővé teszik a szervezetek számára az adatkészletek cseréjét. Ahogy az **alkalmazásfejlesztők**, adatalapú elemzéseket és algoritmusokkal vezérelt automatizálást építhetünk be a felhasználói élményekbe, de az adatok elérhetősége önmagában nem jelent engedélyt, megfelelő minőséget vagy alkalmasságot. Azt is mérlegelnünk kell, milyen károkkal járhat az algoritmusok széles körű alkalmazása.

A **adattudósok**, számára a személyes és viselkedési adatok nagy gyűjteményei részletes profilalkotást tesznek lehetővé. Ezek a profilok úgy befolyásolhatják a döntéseket, hogy az emberek nem értik, hogyan történik ez. Ez kérdéseket vet fel az adatvédelemről, az önrendelkezésről, a tájékozott beleegyezésről, valamint arról, hogy egyáltalán szükséges-e az adatok gyűjtése. Az itt bemutatott elvek nem függenek a világ adatainak várható mennyiségére vonatkozó konkrét előrejelzéstől.

Az adatetika _szükséges korlátokat_ jelent az adattudomány és a mérnöki munka számára, és segít minimalizálni a lehetséges károkat és nem szándékolt következményeket. Az alábbi, 2020-as Gartner-ábra történelmi példa arra, hogy az iparág érdeklődött e kérdések iránt; nem aktuális előrejelzés.

![A Gartner MI-vel kapcsolatos hype-ciklusa – 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

Ebben a leckében az adatetika izgalmas területét vizsgáljuk meg – az alapfogalmaktól és kihívásoktól az esettanulmányokig, valamint az olyan alkalmazott MI-fogalmakig, mint az irányítás –, amelyek segítenek etikus kultúrát kialakítani az adatokkal és MI-vel foglalkozó csapatokban és szervezetekben.




## Tanulási célok és előfeltételek

Az 01. lecke adattudományi folyamatára építve azonosítsd az érintetteket, különböztesd meg az etikai aggályokat a jogi megállapításoktól, és javasolj gyakorlati biztosítékokat. Programozásra és fiókra nincs szükség. A történelmi példák az alapelveket szemléltetik; nem minősülnek aktuális jogi tanácsnak.

## [Lecke előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Alapvető meghatározások

Kezdjük az alapvető terminológia megismerésével.

Az „etika” szó a [görög „ethikos” szóból](https://en.wikipedia.org/wiki/Ethics) (és annak gyökeréből, az „ethos” szóból) származik, amelynek jelentése: _jellem vagy erkölcsi természet_. 

**Az etika** a társadalmi viselkedésünket szabályozó közös értékekkel és erkölcsi alapelvekkel foglalkozik. Az etika nem törvényeken, hanem
a „helyes és helytelen” széles körben elfogadott normáin alapul. Az etikai megfontolások azonban hatással lehetnek azokra a vállalatirányítási kezdeményezésekre és kormányzati szabályozásokra, amelyek nagyobb megfelelési ösztönzőket teremtenek.

**Az adatetika** az etika [új ága](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) amely „az adatokkal, algoritmusokkal és a hozzájuk kapcsolódó gyakorlatokkal összefüggő erkölcsi problémákat vizsgálja és értékeli. _adatokkal, algoritmusokkal és a hozzájuk kapcsolódó gyakorlatokkal_". Itt az **"adat"** az adatok létrehozásával, rögzítésével, gondozásával, feldolgozásával, terjesztésével, megosztásával és felhasználásával kapcsolatos tevékenységekre utal, az **"algoritmus"** a mesterséges intelligenciára, az ágensekre, a gépi tanulásra és a robotokra, a **"gyakorlatok"** pedig olyan témákra, mint a felelős innováció, a programozás, a hackelés és az etikai kódexek.

**Az alkalmazott etika** az erkölcsi megfontolások [gyakorlati alkalmazása](https://en.wikipedia.org/wiki/Applied_ethics). Ez az etikai kérdések vizsgálatának folyamata _a valós tevékenységekben, termékekben és folyamatokban_, majd korrekciós intézkedések meghozatala, hogy ezek összhangban maradjanak etikai értékeinkkel.

**Az etikai kultúra** azt jelenti, hogy [_működési gyakorlattá tesszük_ az alkalmazott etikát](https://hbr.org/2019/05/how-to-design-an-ethical-organization) annak érdekében, hogy etikai alapelveinket és gyakorlatainkat következetesen és nagy léptékben alkalmazzuk az egész szervezetben. A sikeres etikai kultúrák szervezeti szintű etikai alapelveket határoznak meg, érdemi ösztönzőket biztosítanak a megfeleléshez, és a kívánatos viselkedés minden szervezeti szinten történő ösztönzésével és megerősítésével szilárdítják meg az etikai normákat.


## Etikai fogalmak

Ebben a részben olyan fogalmakról lesz szó, mint a **közös értékek** (alapelvek) és **etikai kihívások** (problémái) az adatetika területén, és olyan **esettanulmányokat** is megvizsgálunk, amelyek segítenek megérteni ezeket a fogalmakat valós élethelyzetekben.

### 1. Etikai alapelvek

Minden adatetikai stratégia azzal kezdődik, hogy meghatározzuk _az etikai alapelveket_ – azokat a „közös értékeket”, amelyek leírják az elfogadható viselkedést, és irányt mutatnak az adat- és MI-projektjeinkben követendő, szabályoknak megfelelő cselekvéshez. Ezeket egyéni vagy csapatszinten is meghatározhatjuk. A legtöbb nagy szervezet azonban egy _etikus MI-re vonatkozó_ küldetésnyilatkozatban vagy keretrendszerben rögzíti őket, amelyet vállalati szinten határoznak meg, és minden csapatban következetesen érvényesítenek.

**Példa:** A Microsoft [Felelős MI-re vonatkozó](https://www.microsoft.com/en-us/ai/responsible-ai) küldetésnyilatkozata így szól: _"Elkötelezettek vagyunk az olyan etikai alapelvek által vezérelt MI fejlesztése mellett, amely az embereket helyezi előtérbe"_ – az alábbi keretrendszerben meghatározott 6 etikai alapelv mentén:

![Felelős MI a Microsoftnál](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Röviden tekintsük át ezeket az alapelveket. _Az átláthatóság_ és az _elszámoltathatóság_ olyan alapvető értékek, amelyekre a többi alapelv épül – kezdjük tehát ezekkel:

* [**Az elszámoltathatóság**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) a szakembereket _felelőssé teszi_ az adat- és MI-műveleteikért, valamint ezen etikai alapelvek betartásáért.
* [**Az átláthatóság**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) biztosítja, hogy az adatokkal és az MI-vel kapcsolatos tevékenységek _érthetők_ (és értelmezhetők) legyenek a felhasználók számára, megmagyarázva a döntések hátterét és indokait.
* [**A méltányosság**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) – arra összpontosít, hogy az MI _minden emberrel_ méltányosan bánjon, és kezelje az adatokban és rendszerekben jelen lévő rendszerszintű vagy implicit társadalmi-technikai torzításokat.
* [**A megbízhatóság és a biztonság**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – biztosítja, hogy az MI _következetesen_ a meghatározott értékeknek megfelelően működjön, minimalizálva a lehetséges károkat és a nem szándékolt következményeket.
* [**Adatvédelem és biztonság**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – az adatok eredetének megértéséről és arról szól, hogy _az adatvédelmet és az ehhez kapcsolódó védelmet_ biztosítsuk a felhasználóknak.
* [**A befogadás**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – azt jelenti, hogy tudatosan tervezünk MI-megoldásokat, és úgy alakítjuk őket, hogy megfeleljenek _az emberi igények és képességek széles körének_ .

> 🚨 Gondold át, milyen lehetne a saját adatetikai küldetésnyilatkozatod. Ismerj meg más szervezetek etikus MI-re vonatkozó keretrendszereit – íme néhány példa: [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles), valamint a [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/)keretrendszere. Milyen közös értékek jelennek meg mindegyikben? Hogyan kapcsolódnak ezek az alapelvek az általuk működtetett MI-termékhez vagy iparághoz?

### 2. Etikai kihívások

Miután meghatároztuk az etikai alapelveket, a következő lépés adatainkkal és MI-vel kapcsolatos tevékenységeink értékelése, annak megállapítására, hogy összhangban vannak-e ezekkel a közös értékekkel. Gondold át tevékenységeidet két kategóriában: _adatgyűjtés_ és _algoritmustervezés_. 

Az adatgyűjtés során a tevékenységek valószínűleg **személyes adatokat** vagy személyazonosításra alkalmas adatokat ((PII)) érintenek, amelyek élő személyek azonosítására alkalmasak. Ide tartoznak [különféle nem személyes adatok](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) is, amelyek _együttesen_ azonosíthatnak egy személyt. Az etikai kihívások kapcsolódhatnak az _adatvédelemhez_, _az adatok tulajdonjogához_, és olyan kapcsolódó témákhoz, mint a _tájékozott beleegyezés_ és a _szellemi tulajdonhoz fűződő jogok_ a felhasználók esetében.

Az algoritmustervezés során az adatok gyűjtése és rendszerezése **adathalmazokba**, történik, amelyeket aztán **adatmodellek** tanítására és bevezetésére használnak, hogy valós környezetben kimeneteleket jelezzenek előre vagy döntéseket automatizáljanak. Etikai kihívásokat okozhatnak az _adathalmazok torzításai_, _az adatminőségi_ problémák, _a méltánytalanság_ , valamint a _félrevezető ábrázolás_ az algoritmusokban – beleértve a rendszerszintű problémákat is.

Mindkét esetben az etikai kihívások olyan területekre hívják fel a figyelmet, ahol tevékenységeink ütközhetnek közös értékeinkkel. Ezen aggályok észleléséhez, enyhítéséhez, minimalizálásához vagy megszüntetéséhez erkölcsi „igen/vagy nem” kérdéseket kell feltennünk a tevékenységeinkkel kapcsolatban, majd szükség szerint korrekciós intézkedéseket kell hoznunk. Tekintsünk át néhány etikai kihívást és az általuk felvetett erkölcsi kérdéseket:


#### 2.1 Az adatok tulajdonjoga

Az adatgyűjtés gyakran olyan személyes adatokat érint, amelyek alapján azonosíthatók az érintettek. [Az adatok tulajdonjoga](https://permission.io/blog/data-ownership) a _ellenőrzésről_ és a [_felhasználói jogokról_](https://permission.io/blog/data-ownership) szól, amelyek az adatok létrehozásához, feldolgozásához és terjesztéséhez kapcsolódnak. 

A következő erkölcsi kérdéseket kell feltennünk: 

 * Kié az adat? (a felhasználóé vagy a szervezeté)
 * Milyen jogai vannak az érintetteknek? (pl.: hozzáférés, törlés, hordozhatóság)
 * Milyen jogai vannak a szervezeteknek? (pl.: rosszindulatú felhasználói értékelések helyesbítése)

#### 2.2 Tájékozott beleegyezés

[A tájékozott beleegyezés](https://legaldictionary.net/informed-consent/) azt jelenti, hogy a felhasználók beleegyeznek egy tevékenységbe, (például az adatgyűjtésbe,) annak _teljes ismeretében,_ hogy tisztában vannak a releváns tényekkel, többek között a céllal, a lehetséges kockázatokkal és az alternatívákkal. 

Itt a következő kérdéseket érdemes megvizsgálni:

 * A felhasználó, (az érintett) engedélyezte az adatok rögzítését és felhasználását?
 * A felhasználó tisztában volt azzal, hogy milyen célból gyűjtötték az adatokat?
 * A felhasználó tisztában volt a részvételéből eredő lehetséges kockázatokkal?

#### 2.3 Szellemi tulajdon

[A szellemi tulajdon](https://en.wikipedia.org/wiki/Intellectual_property) emberi alkotótevékenységből származó, nem tárgyi alkotásokat jelent, amelyek _gazdasági értékkel bírhatnak_ magánszemélyek vagy vállalkozások számára. 

Itt a következő kérdéseket érdemes megvizsgálni:

 * Volt-e gazdasági értéke a gyűjtött adatoknak egy felhasználó vagy vállalkozás számára?
 * Van-e a **felhasználónak** szellemi tulajdonjoga ezekhez?
 * Van-e a **szervezetnek** szellemi tulajdonjoga ezekhez?
 * Ha léteznek ilyen jogok, hogyan védjük őket?

#### 2.4 Adatvédelem

[Az adatvédelem](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) vagy információvédelem a felhasználók magánszférájának megőrzését és személyazonosságuk védelmét jelenti a személyazonosításra alkalmas adatok tekintetében. 

Itt a következő kérdéseket érdemes megvizsgálni:

 * Biztonságban vannak a felhasználók (személyes) adatai a feltörésekkel és adatszivárgásokkal szemben?
 * Csak az arra jogosult felhasználók és környezetek férhetnek hozzá a felhasználók adataihoz?
 * Megőrizzük a felhasználók anonimitását az adatok megosztásakor vagy terjesztésekor?
 * Újraazonosítható-e valaki, ha ezt az adathalmazt más információkkal kapcsolják össze?


#### 2.5 A feledéshez való jog

A [feledéshez való jog](https://en.wikipedia.org/wiki/Right_to_be_forgotten) vagy a [törléshez való jog](https://www.gdpreu.org/right-to-be-forgotten/) további védelmet biztosít a felhasználók személyes adatai számára. Konkrétan jogot ad a felhasználóknak arra, hogy kérjék személyes adataik törlését vagy eltávolítását az internetes keresésekből és más helyekről, _bizonyos körülmények között_ – így újrakezdhetik online, anélkül hogy korábbi tetteiket felróhatnák nekik.

Itt a következő kérdéseket érdemes megvizsgálni:

 * Lehetővé teszi a rendszer, hogy az érintettek kérjék adataik törlését?
 * A felhasználói beleegyezés visszavonása automatikus adattörlést kellene, hogy kiváltson?
 * Beleegyezés nélkül vagy jogellenes módon gyűjtötték az adatokat?
 * Megfelelünk az adatvédelemre vonatkozó kormányzati szabályozásoknak?


#### 2.6 Adathalmaz-torzítás

Az adathalmaz- vagy [gyűjtési torzítás](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) azt jelenti, hogy az algoritmus fejlesztéséhez az adatok _nem reprezentatív_ részhalmazát választják ki, ami különböző csoportok esetében méltánytalan eredményekhez vezethet. A torzítás típusai közé tartozik a kiválasztási vagy mintavételi torzítás, az önkéntességi torzítás és a mérőeszközökből eredő torzítás. 

Itt a következő kérdéseket érdemes megvizsgálni:

 * Reprezentatív érintetti kört vontunk be?
 * Megvizsgáltuk az összegyűjtött vagy rendszerezett adathalmazt különböző torzítások szempontjából?
 * Enyhíthetjük vagy megszüntethetjük a feltárt torzításokat?

#### 2.7 Adatminőség

[Az adatminőség](https://lakefs.io/data-quality-testing/) az algoritmusaink fejlesztésére használt, rendszerezett adathalmaz érvényességét vizsgálja, és ellenőrzi, hogy a jellemzők és rekordok megfelelnek-e az MI-célunkhoz szükséges pontossági és következetességi követelményeknek.

Itt a következő kérdéseket érdemes megvizsgálni:

 * Érvényes _jellemzőket_ rögzítettünk az adott felhasználási esethez?
 * Az adatrögzítés _következetesen_ történt a különböző adatforrásokban?
 * Az adathalmaz _teljes_ a különböző feltételek és forgatókönyvek esetében?
 * Az információkat _pontosan_ rögzítettük, a valóságot tükrözve?

#### 2.8 Algoritmikus méltányosság

[Az algoritmikus méltányosság](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) azt vizsgálja, hogy az algoritmus tervezése szisztematikusan hátrányosan különböztet-e meg bizonyos érintetti alcsoportokat, ami [lehetséges károkat](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) okozhat az _erőforrások elosztásában,_ (amikor az adott csoporttól megtagadnak vagy visszatartanak erőforrásokat,) illetve a _szolgáltatás minőségében,_ (amikor az MI egyes alcsoportok esetében kevésbé pontos, mint másoknál.). 

Itt a következő kérdéseket érdemes megvizsgálni:

 * Értékeltük a modell pontosságát különböző alcsoportok és körülmények esetében?
 * Megvizsgáltuk a rendszert a lehetséges károk szempontjából, (például a sztereotipizálás miatt?)?
 * Módosíthatjuk az adatokat vagy újrataníthatjuk a modelleket a feltárt károk enyhítésére?

További információért tekintsd meg az olyan forrásokat, mint az [MI-méltányossági ellenőrzőlisták](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) .

#### 2.9 Félrevezető ábrázolás

[Az adatok félrevezető ábrázolása](https://www.sciencedirect.com/topics/computer-science/misrepresentation) annak vizsgálatát jelenti, hogy a kívánt narratíva alátámasztásához megtévesztő módon közvetítjük-e az őszintén jelentett adatokból származó elemzéseket. 

Itt a következő kérdéseket érdemes megvizsgálni:

 * Hiányos vagy pontatlan adatokat közlünk?
 * Úgy jelenítjük meg az adatokat, hogy azok félrevezető következtetésekhez vezessenek?
 * Szelektív statisztikai módszereket alkalmazunk az eredmények manipulálására?
 * Léteznek-e olyan alternatív magyarázatok, amelyek más következtetésre vezethetnek?

#### 2.10 Szabad választás

A [szabad választás illúziója](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) akkor jön létre, amikor a rendszerek „választási architektúrái” döntéshozó algoritmusokat használnak arra, hogy az embereket egy előnyben részesített kimenetel felé tereljék, miközben úgy tűnik, hogy választási lehetőségeket és irányítást biztosítanak számukra. Ezek a [sötét mintázatok](https://www.darkpatterns.org/) társadalmi és gazdasági károkat okozhatnak a felhasználóknak. Mivel a felhasználói döntések hatással vannak a viselkedési profilokra, ezek a tevékenységek befolyásolhatják a későbbi választásokat, és felerősíthetik vagy kiterjeszthetik az említett károk hatását.

Itt a következő kérdéseket érdemes megvizsgálni:

 * Megértette a felhasználó a választás következményeit?
 * Tisztában volt a felhasználó az (alternatív) választási lehetőségekkel, valamint azok előnyeivel és hátrányaival?
 * Visszavonhatja-e a felhasználó később az automatizált vagy befolyásolt választását?

### 3. Esettanulmányok

Ahhoz, hogy ezeket az etikai kihívásokat valós kontextusba helyezzük, érdemes olyan esettanulmányokat megvizsgálni, amelyek rávilágítanak az egyénekre és a társadalomra leselkedő lehetséges veszélyekre és következményekre, ha figyelmen kívül hagyják az etikai szabályok megsértését. 

Íme néhány példa:

| Etikai kihívás | Esettanulmány  | 
|--- |--- |
| **Tájékozott beleegyezés** | 1972 - [Tuskegee-i szifiliszkísérlet](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) - A vizsgálatban részt vevő afroamerikai férfiaknak ingyenes orvosi ellátást ígértek, _de megtévesztették őket_ azok a kutatók, akik nem tájékoztatták a résztvevőket a diagnózisukról és az elérhető kezelésekről. Sok résztvevő meghalt, partnereikre vagy gyermekeikre is hatással volt a vizsgálat; a kutatás 40 évig tartott. | 
| **Adatvédelem** |  2007 – A [Netflix adatszolgáltatási versenye](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) a kutatók rendelkezésére bocsátott _10 millió anonimizált filmértékelést 50 ezer ügyféltől,_ hogy segítsenek javítani az ajánlóalgoritmusokon. A kutatók azonban képesek voltak összekapcsolni az anonimizált adatokat a személyazonosításra alkalmas adatokkal a _külső adatkészletekben,_ (például az IMDb-kommentekben,) így gyakorlatilag „visszafejtették” egyes Netflix-előfizetők anonimitását.|
| **Mintavételi torzítás**  | 2013-ban Boston városa [kifejlesztette a Street Bump alkalmazást,](https://www.boston.gov/transportation/street-bump)amellyel a lakosok bejelenthették az úthibákat, így a város jobb úthálózati adatokhoz jutott a problémák felderítéséhez és kijavításához. Azonban [az alacsonyabb jövedelmű csoportok tagjai kevésbé fértek hozzá autókhoz és telefonokhoz,](https://hbr.org/2013/04/the-hidden-biases-in-big-data)így az ő úthálózati problémáik láthatatlanok maradtak az alkalmazás számára. A fejlesztők tudományos szakemberekkel együtt dolgoztak azon, hogy foglalkozzanak az _méltányos hozzáférés és a digitális szakadék_ által felvetett méltányossági kérdésekkel. |
| **Algoritmikus méltányosság** | 2018-ban a [Gender Shades tanulmány](http://gendershades.org/overview.html) a kereskedelmi osztályozók hibaarányának eltéréseit mérte a vizsgált bőrtónus- és bináris nemi csoportok között. Az Apple Carddal kapcsolatos, 2019-es külön panaszok méltányossági aggályokat vetettek fel; a [New York-i szabályozó hatóság 2021-es vizsgálata](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) nem **talált** bizonyítékot jogellenes megkülönböztetésre, de átláthatósági és ügyfélszolgálati hiányosságokat állapított meg. Különítsük el egymástól a vádat, a mért eltérést és a jogi megállapítást. |
| **Az adatok félrevezető bemutatása** | 2020-ban a [Georgia állam közegészségügyi minisztériuma COVID-19-diagramokat tett közzé,](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) amelyek a megerősített esetek alakulásáról félrevezető képet adhattak, mivel a vízszintes tengelyen nem időrendi sorrendben szerepeltek az adatok. Ez jól példázza, hogyan lehet vizualizációs trükkökkel félrevezetni. |
| **A szabad választás illúziója** | 2020-ban a tanulási alkalmazás, a [ABCmouse 10 millió dolláros $egyezséget kötött az FTC panaszának rendezésére,](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) amely szerint a szülőket olyan előfizetések fizetésére kényszerítették, amelyeket nem tudtak lemondani. Ez a választási helyzetekben alkalmazott sötét mintákat példázza: a felhasználókat potenciálisan káros döntések felé terelték. |
| **Adatvédelem és felhasználói jogok** | 2021-ben arról számoltak be, hogy [több mint 530 millió Facebook-felhasználó adatai kerültek nyilvánosságra,](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) ami kérdéseket vetett fel az értesítéssel és az átláthatósággal kapcsolatban. Ez nem azonos a különálló, [2019 $5 milliárd dolláros FTC-adatvédelmi egyezséggel.](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook)Különítsük el egymástól a dokumentált eseményeket, a jogi megállapításokat és a saját etikai értékelésünket. |

Szeretnél további esettanulmányokat megismerni? Nézd meg ezeket a forrásokat:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – etikai dilemmák különböző iparágakban. 
* [Adattudományi etika kurzus](https://www.coursera.org/learn/data-science-ethics#syllabus) – jelentős esettanulmányok bemutatása.
* [Ahol félresiklottak a dolgok](https://deon.drivendata.org/examples/) – Deon ellenőrzőlista példákkal

> 🚨 Gondolj az általad megismert esettanulmányokra – találkoztál már hasonló etikai kihívással az életedben, vagy érintett voltál benne? Eszedbe jut legalább egy másik esettanulmány, amely szemlélteti az ebben a fejezetben tárgyalt etikai kihívások egyikét?

## Alkalmazott etika

Beszéltünk az etikai fogalmakról és kihívásokról, valamint valós környezetben játszódó esettanulmányokról. De hogyan kezdjünk hozzá az _alkalmazásukhoz_ az etikai alapelveknek és gyakorlatoknak a projektjeinkben? És hogyan _ültethetjük át a gyakorlatba_ ezeket a gyakorlatokat a jobb irányítás érdekében? Nézzünk meg néhány valós megoldást: 

### 1. Szakmai etikai kódexek

A szakmai etikai kódexek lehetőséget kínálnak arra, hogy a szervezetek „ösztönözzék” tagjaikat etikai alapelveik és küldetésnyilatkozatuk követésére. A kódexek _erkölcsi iránymutatások_ a szakmai magatartáshoz: segítenek az alkalmazottaknak vagy a tagoknak olyan döntéseket hozni, amelyek összhangban állnak a szervezet alapelveivel. Hatékonyságuk azonban a tagok önkéntes betartásától függ; sok szervezet további jutalmakkal és büntetésekkel ösztönzi a szabályok betartását.

Példák:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Etikai kódex
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) Magatartási kódex (2013-ban készült)
 * [Az ACM etikai és szakmai magatartási kódexe](https://www.acm.org/code-of-ethics) (1993 óta)

> 🚨 Tagja vagy valamely mérnöki vagy adattudományi szakmai szervezetnek? Nézd meg a weboldalukat, hogy meghatároznak-e szakmai etikai kódexet. Mit árul el ez az etikai alapelveikről? Hogyan „ösztönzik” a tagjaikat a kódex betartására?

### 2. Etikai ellenőrzőlisták

Míg a szakmai kódexek meghatározzák a szakemberektől elvárt _etikus magatartást,_ a betartatásuknak [ismert korlátai vannak,](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) különösen nagy léptékű projektek esetén. Ehelyett számos adattudományi szakértő [ellenőrzőlisták használatát javasolja,](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md)amelyek **az alapelveket a gyakorlatba ültetik át,** átláthatóbb és végrehajthatóbb módon. 

Az ellenőrzőlisták a kérdéseket „igen/vagy nem” típusú feladatokká alakítják, amelyek a gyakorlatba ültethetők, és a szokásos termékkiadási munkafolyamatok részeként nyomon követhetők. 

Példák:

 * [Deon](https://deon.drivendata.org/) – általános célú adattudományi etikai ellenőrzőlista, amelyet az [iparági ajánlások alapján](https://deon.drivendata.org/#checklist-citations) készítettek, és a könnyű integrációhoz parancssori eszköz is tartozik hozzá.
 * [Adatvédelmi audit ellenőrzőlistája](https://cyber.harvard.edu/ecommerce/privacyaudit.html) – általános útmutatást nyújt az információkezelési gyakorlatokhoz, figyelembe véve a jogi és társadalmi kockázatokat.
 * [MI-méltányossági ellenőrzőlista](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) – MI-szakemberek készítették, hogy segítsék a méltányossági ellenőrzések bevezetését és integrálását az MI-fejlesztési ciklusokba.
 * [22 etikai kérdés az adatokkal és a mesterséges intelligenciával kapcsolatban](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) – nyitottabb keretrendszer, amely a tervezés, a megvalósítás és a szervezeti környezet etikai kérdéseinek kezdeti feltárását segíti.

### 3. Etikai szabályozás

Az etika közös értékek meghatározásáról és a helyes cselekvésről szól, _önkéntesen._. **A megfelelés** ezzel szemben azt jelenti, hogy _betartjuk a törvényeket,_ amennyiben és ahol ilyenek meghatározásra kerültek. **Az irányítás** tágabb értelemben magában foglal minden olyan szervezeti működési módot, amely az etikai alapelvek érvényesítését és a hatályos törvények betartását szolgálja.

Napjainkban a szervezeti irányításnak két formája van. Egyrészt az **etikus MI** alapelveinek meghatározását és olyan gyakorlatok kialakítását jelenti, amelyek lehetővé teszik ezek alkalmazását a szervezet minden MI-hez kapcsolódó projektjében. Másrészt a működési területeken érvényes, kormányzati előírásoknak való megfelelést jelenti, beleértve az összes **adatvédelmi szabályozást** .

Példák az adatvédelmi szabályozásokra:

 * `1974`, [Az Egyesült Államok adatvédelmi törvénye](https://www.justice.gov/opcl/privacy-act-1974) – szabályozza a _szövetségi kormány._ személyes adatok gyűjtését, felhasználását és nyilvánosságra hozatalát.
 * `1996`, [Az Egyesült Államok egészségbiztosítási adatok hordozhatóságáról és elszámoltathatóságáról szóló törvénye (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) – védi a személyes egészségügyi adatokat.
 * `1998`, [Az Egyesült Államok gyermekek online adatvédelméről szóló törvénye (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) – védi a 13 év alatti gyermekek adatainak bizalmasságát.
 * `2018`, [Általános adatvédelmi rendelet (GDPR)](https://gdpr-info.eu/) – felhasználói jogokat, adatvédelmet és a személyes adatok bizalmasságát biztosítja.
 * `2018`, [Kaliforniai fogyasztói adatvédelmi törvény (CCPA)](https://www.oag.ca.gov/privacy/ccpa) nagyobb mértékű _jogokat_ biztosít a fogyasztóknak a (személyes) adataik felett.
 * `2021`, Kína [személyes adatok védelméről szóló törvénye](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) 2021. november 1-jén lépett hatályba. Ez történelmi mérföldkő, nem pedig az összes jelenlegi kötelezettség összefoglalása. Ellenőrizd az adott joghatóságban és időpontban érvényes törvényt és hatósági iránymutatásokat.

> 🚨 Az Európai Unió alkotta meg a GDPR-t, azaz az (általános adatvédelmi rendeletet,) amely ma is az egyik legnagyobb hatású adatvédelmi szabályozás. Tudtad, hogy [8 felhasználói jogot](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) is meghatároz a polgárok digitális adatainak és személyes adatainak védelmére? Ismerd meg ezeket, és azt is, miért fontosak.


### 4. Etikai kultúra

Fontos megjegyezni, hogy továbbra is fennáll egy nehezen megragadható szakadék a _megfelelés,_ (vagyis a „törvény betűjének” teljesítéséhez szükséges lépések megtétele,) és a következők kezelése között: [rendszerszintű problémák,](https://www.coursera.org/learn/data-science-ethics/home/week/4) (például a megmerevedés, az információs aszimmetria és az elosztási igazságtalanság,) amelyek felgyorsíthatják a mesterséges intelligencia fegyverként való felhasználását. 

Ez utóbbihoz [az etikai kultúra közös kialakítását célzó együttműködő megközelítésekre van szükség,](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) amelyek érzelmi kötődést és egységes, közös értékeket alakítanak ki _a szervezetekben_ és az iparágban. Ehhez több [formalizált adattudományi etikai kultúrára](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) van szükség a szervezetekben, hogy _bárki_ meghúzhassa [az Andon-zsinórt,](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (és már korán felhívhassa a figyelmet az etikai aggályokra,) valamint hogy az _etikai értékelések_ (– például a felvételi folyamatokban –) az MI-projektek csapatainak összeállításakor alapvető kritériummá váljanak.

---

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Áttekintés és önálló tanulás 

A kurzusok és könyvek segítenek megérteni az etika alapvető fogalmait és kihívásait, míg az esettanulmányok és eszközök a valós környezetben alkalmazott etikai gyakorlatokat mutatják be. Íme néhány forrás, amely jó kiindulópont lehet.

* [Gépi tanulás kezdőknek](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) – lecke a méltányosságról a Microsofttól.
* [A felelős MI alapelvei](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) – ingyenes tanulási útvonal a Microsoft Learntől.
* [Etika és adattudomány](https://resources.oreilly.com/examples/0636920203964) – O'Reilly e-könyv (M. Loukides, H. Mason és mások)
* [Adattudományi etika](https://www.coursera.org/learn/data-science-ethics#syllabus) – online kurzus a Michigani Egyetemtől.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – esettanulmányok a Texasi Egyetemtől.

## Feladat

[Írj egy esettanulmányt az adattudomány etikájáról](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->