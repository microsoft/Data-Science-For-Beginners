# Adattudomány a való világban

| ![ Sketchnote készítette [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/20-DataScience-RealWorld.976976229ee11342.webp) |
| :--------------------------------------------------------------------------------------------------------------: |
|               Adattudomány a való világban – _Sketchnote készítette [@nitya](https://twitter.com/nitya)_               |

Már majdnem a tanulási utunk végére értünk!

Azzal kezdtük, hogy meghatároztuk az adattudomány és az etika fogalmát, megismerkedtünk az adatelemzés és -vizualizáció különféle eszközeivel és technikáival, áttekintettük az adattudomány életciklusát, majd megnéztük, hogyan lehet felhőalapú számítástechnikai szolgáltatásokkal skálázni és automatizálni az adattudományi munkafolyamatokat. Valószínűleg most azon tűnődsz: _"Hogyan alkalmazhatom mindezt a való életben?"_

Ebben a leckében az adattudomány iparágakon átívelő, valós alkalmazásait vizsgáljuk meg, és konkrét példákon keresztül foglalkozunk a kutatás, a digitális bölcsészet és a fenntarthatóság területével. Megnézzük a diákok számára elérhető projektlehetőségeket, végül pedig hasznos forrásokat mutatunk be, amelyek segítenek folytatni a tanulási utadat!

## Lecke előtti kvíz

## [Lecke előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/38)

## Adattudomány + iparágak

A mesterséges intelligencia széles körű hozzáférhetőségének köszönhetően a fejlesztők ma már könnyebben terveznek és építenek be MI-alapú döntéshozatalt és adatalapú betekintéseket a felhasználói élményekbe és a fejlesztési munkafolyamatokba. Íme néhány példa arra, hogyan alkalmazzák az adattudományt az iparágak valós alkalmazásaiban:

 * [Google Flu Trends](https://www.wired.com/2015/10/can-learn-epic-failure-google-flu-trends/) adattudományt használt arra, hogy összefüggést találjon a keresőkifejezések és az influenzatrendek között. Bár a megközelítésnek voltak hiányosságai, ráirányította a figyelmet az adatalapú egészségügyi előrejelzések lehetőségeire (és kihívásaira) .

 * [UPS-útvonal-előrejelzések](https://www.technologyreview.com/2018/11/21/139000/how-ups-uses-ai-to-outsmart-bad-weather/) – bemutatja, hogyan használja a UPS az adattudományt és a gépi tanulást a kézbesítési útvonalak optimalizálására, figyelembe véve az időjárási viszonyokat, a forgalmi mintázatokat, a kézbesítési határidőket és egyebeket.

 * [New York-i taxik útvonalainak vizualizációja](http://chriswhong.github.io/nyctaxi/) – az adatok, amelyeket a [információszabadságra vonatkozó törvények](https://chriswhong.com/open-data/foil_nyc_taxi/) segítségével gyűjtöttek, bemutatták egy nap leforgását a New York-i taxik életében. Így képet kaphatunk arról, hogyan közlekednek a forgalmas városban, mennyit keresnek, és milyen hosszúak az útjaik az egyes 24 órás időszakokban.

 * [Uber Data Science Workbench](https://eng.uber.com/dsw/) – olyan adatokat használ (a felvételi és célba érkezési helyekről, az utazások időtartamáról, a preferált útvonalakról stb.) amelyeket több millió Uber-utazásból gyűjtöttek össze *naponta* egy adatelemző eszköz létrehozásához, amely segít az árazással, a biztonsággal, a csalások felderítésével és a navigációval kapcsolatos döntésekben.

 * [Sportanalitika](https://towardsdatascience.com/scope-of-analytics-in-sports-world-37ed09c39860) – a következőkre összpontosít: _prediktív analitika_ (csapat- és játékoselemzés – gondolj például a [Moneyball](https://datasciencedegree.wisconsin.edu/blog/moneyball-proves-importance-big-data-big-ideas/) című filmre – és a szurkolók kezelésére) valamint _adatvizualizációra_ (csapat- és szurkolói irányítópultok, mérkőzések stb.) olyan alkalmazásokkal, mint a tehetségkutatás, a sportfogadás és a készlet-/valamint a létesítménygazdálkodás.

 * [Adattudomány a bankszektorban](https://data-flair.training/blogs/data-science-in-banking/) – bemutatja az adattudomány értékét a pénzügyi ágazatban: az alkalmazások a kockázatmodellezéstől és a csalások felderítésétől az ügyfélszegmentáláson, a valós idejű előrejelzésen és az ajánlórendszereken át terjednek. A prediktív analitika olyan kritikus mutatókat is meghatároz, mint a [hitelpontszámok](https://dzone.com/articles/using-big-data-and-predictive-analytics-for-credit).

 * [Adattudomány az egészségügyben](https://data-flair.training/blogs/data-science-in-healthcare/) – olyan alkalmazásokat mutat be, mint az orvosi képalkotás (például MRI, röntgen, CT-vizsgálat), a genomika (DNS-szekvenálás), a gyógyszerfejlesztés (kockázatértékelés, a siker valószínűségének előrejelzése), a prediktív analitika (betegellátás és ellátási logisztika), a betegségek nyomon követése és megelőzése stb.

![Az adattudomány alkalmazásai a való világban](../../../../translated_images/hu/data-science-applications.4e5019cd8790ebac.webp) Kép forrása: [Data Flair: 6 Amazing Data Science Applications ](https://data-flair.training/blogs/data-science-applications/)

Az ábra további területeket és példákat mutat be az adattudományi technikák alkalmazására. Szeretnél más alkalmazásokat is megismerni? Nézd meg az alábbi [Áttekintés és önálló tanulás](?id=review-amp-self-study) részt.

## Adattudomány + kutatás

| ![ Sketchnote készítette [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/20-DataScience-Research.da434814c51b4ef8.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Adattudomány és kutatás – _Sketchnote készítette [@nitya](https://twitter.com/nitya)_              |

Míg a valós alkalmazások gyakran az iparági felhasználási esetek nagy léptékű megvalósítására összpontosítanak, a _kutatási_ alkalmazások és projektek két szempontból is hasznosak lehetnek:

* _innovációs lehetőségek_ – fejlett koncepciók gyors prototípus-készítésének és a következő generációs alkalmazások felhasználói élményének tesztelése.
* _bevezetési kihívások_ – az adattudományi technológiák valós környezetben jelentkező lehetséges káros hatásainak vagy nem szándékolt következményeinek vizsgálata.

A diákok számára ezek a kutatási projektek tanulási és együttműködési lehetőségeket egyaránt kínálnak. Segíthetnek elmélyíteni a téma megértését, valamint bővíteni a kapcsolódó ismereteket és az érdeklődési területen dolgozó emberekkel vagy csapatokkal való együttműködést. Milyenek tehát a kutatási projektek, és hogyan érhetnek el hatást?

Nézzünk meg egy példát – a [MIT Gender Shades tanulmányt](http://gendershades.org/overview.html) Joy Buolamwini tollából (az MIT Media Labs keretében) és egy [nagy hatású kutatási tanulmányt](http://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf) Timnit Gebru társszerzőségével (aki akkor a Microsoft Researchnél dolgozott) amelynek középpontjában a következő állt: 

 * **Mi:** A kutatási projekt célja az volt, hogy _felmérje a nemi és bőrtípus szerinti torzításokat az automatizált arcelemző algoritmusokban és adatkészletekben_ . 
 * **Miért:** Az arcelemzést olyan területeken használják, mint a bűnüldözés, a repülőtéri biztonság és a munkaerő-felvételi rendszerek – vagyis olyan helyzetekben, ahol a pontatlan besorolás (például torzítás miatt) gazdasági és társadalmi károkat okozhat az érintett személyeknek vagy csoportoknak. A torzítások megértése (és megszüntetése vagy enyhítése) kulcsfontosságú a méltányos használathoz.
 * **Hogyan:** A kutatók felismerték, hogy a meglévő referencia-adatkészletek túlnyomórészt világos bőrű embereket tartalmaztak, ezért összeállítottak egy új adatkészletet (több mint 1000 képből) amely _kiegyensúlyozottabb volt_ nem és bőrtípus szerint. Az adatkészletet három nemek szerinti besorolást végző termék pontosságának értékelésére használták (a Microsofttól, az IBM-től és a Face++-tól). 

Az eredmények azt mutatták, hogy bár az általános besorolási pontosság jó volt, a különböző alcsoportok hibaarányai között számottevő eltérés mutatkozott – a **nemek téves besorolása** gyakoribb volt a nőknél és a sötétebb bőrtípusú embereknél, ami torzításra utalt.

**Főbb eredmények:** Felhívta a figyelmet arra, hogy az adattudományban több _reprezentatív adatkészletre_ (kiegyensúlyozott alcsoportokra) és több _befogadó csapatra van szükség_ (változatos háttérrel) hogy az MI-megoldásokban korábban felismerjék és megszüntessék vagy enyhítsék az ilyen torzításokat. Az ehhez hasonló kutatások számos szervezetnek abban is kulcsfontosságúak, hogy meghatározzák az _felelős MI_ elveit és gyakorlatait az MI-termékeik és -folyamataik méltányosságának javítására.


**Szeretnél többet megtudni a Microsoft kapcsolódó kutatásairól?** 

* Nézd meg a [Microsoft Research Projects](https://www.microsoft.com/research/research-area/artificial-intelligence/?facet%5Btax%5D%5Bmsr-research-area%5D%5B%5D=13556&facet%5Btax%5D%5Bmsr-content-type%5D%5B%5D=msr-project) mesterséges intelligenciával foglalkozó projektjeit.
* Fedezze fel a hallgatói projekteket a [Microsoft Research Data Science Summer School](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/).
* Nézze meg a [Fairlearn](https://fairlearn.org/) projektet és a [Felelős MI](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) kezdeményezéseket.



## Adattudomány + bölcsészettudomány

| ![ Vázlatrajz készítője: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/20-DataScience-Humanities.1d1a155f4d12a667.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Adattudomány és digitális bölcsészettudomány – _Vázlatrajz készítője [@nitya](https://twitter.com/nitya)_              |


A digitális bölcsészettudományt [úgy határozták meg,](https://digitalhumanities.stanford.edu/about-dh-stanford) „a számítógépes módszereket a bölcsészettudományi vizsgálódással ötvöző gyakorlatok és megközelítések összessége”. [Az olyan stanfordi projektek](https://digitalhumanities.stanford.edu/projects) mint _"a történelem újraindítása"_ és _"a költői gondolkodás"_ szemléltetik a kapcsolatot [a digitális bölcsészettudomány és az adattudomány között](https://digitalhumanities.stanford.edu/digital-humanities-and-data-science) – olyan technikák hangsúlyozásával, mint a hálózatelemzés, az információvizualizáció, valamint a térbeli és szövegelemzés, amelyek segíthetnek újra megvizsgálni a történelmi és irodalmi adathalmazokat, hogy új felismerésekre és nézőpontokra jussunk.

*Szeretne felfedezni és továbbfejleszteni egy projektet ezen a területen?*

Nézze meg [„Emily Dickinson és a hangulat metrumja”](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671), egy történelmi áttekintő, amelyet [Jen Looper](https://twitter.com/jenlooper)készített. Azt vizsgálja, hogyan segíthet a szövegelemzés új kérdéseket feltenni az ismerős versekkel kapcsolatban, például azt, hogy az érzelmi töltetet jelző pontszámok eltérnek-e a különböző évszakokhoz kapcsolódó versek esetében. Az érzelmi töltetet jelző pontszám azt mutatja meg, hogyan értelmezi a szöveget egy modell: nem állapítja meg a szerző mentális állapotát, és nem bizonyítja, hogy egy évszak okozta a hangnem megváltozását.

Az áttekintő segítségével beszéljék meg ezeket az életciklusszakaszokat, a benne szereplő régebbi szolgáltatásbeállítást pedig ne tekintsék aktuális üzembe helyezési útmutatónak:

 * [`Data Acquisition`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#acquiring-the-dataset) – egy releváns adathalmaz összegyűjtéséhez az elemzéshez. A lehetőségek között szerepel az API használata ( például [Poetry DB API](https://poetrydb.org/index.html)) vagy weboldalak adatainak kinyerése  (például [Project Gutenberg](https://www.gutenberg.org/files/12242/12242-h/12242-h.htm)) olyan eszközökkel, mint a [Scrapy](https://scrapy.org/).
 * [`Data Cleaning`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#clean-the-data) – bemutatja, hogyan lehet a szöveget alapvető eszközökkel, például a Visual Studio Code-dal és a Microsoft Excellel formázni, megtisztítani és egyszerűsíteni.
 * [`Data Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#working-with-the-data-in-a-notebook) – bemutatja, hogyan importálhatjuk az adathalmazt a „Notebooks” környezetbe elemzés céljából Python-csomagok segítségével (például a pandas, numpy és matplotlib csomagokkal) az adatok rendszerezéséhez és vizualizálásához.
 * [`Sentiment Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#sentiment-analysis-using-cognitive-services) – bemutat egy korábbi Text Analytics-integrációt. Hasonlítsák össze annak eredményeit a versek emberi olvasatával, és gondolják át, hogyan befolyásolja az értelmezést a képes beszéd, a történelmi kontextus és a kiválasztási torzítás.

Az Azure Language hangulatelemzése és véleménybányászata [2029. március 31-én tervezett megszüntetés alatt áll](https://learn.microsoft.com/azure/ai-services/language-service/sentiment-opinion-mining/overview). A szolgáltatás útmutatója az új projekteket a Microsoft Foundryhoz irányítja. A különálló témakör opcionális bevezetőjeként tekintse meg a [Generatív MI kezdőknek](https://github.com/microsoft/generative-ai-for-beginners); e kurzus felhővel kapcsolatos leckéi továbbra is a klasszikus Azure Machine Learninget használják.

Használd a korábbi leckék helyi elemzési és vizualizációs technikáit a szövegminták összehasonlítására, a bizonytalanság dokumentálására és egy újabb kérdés felvetésére. Ehhez a beszélgetéshez nincs szükség felhőalapú telepítésre.

> Használhatod a [Digitális bölcsészeti eszköztár](https://github.com/Digital-Humanities-Toolkit) néhány eszközét e vizsgálati irányok követésére


## Adattudomány + fenntarthatóság

Ehhez a tevékenységhez meríts az életciklussal és a vizualizációval foglalkozó leckékből, hogy értékelj
egy nyilvános térinformatikai példát. Rögzíts egy behatárolt lekérdezést, értelmezz egy
vizualizációt, és magyarázd el annak korlátait. Elegendő egy böngésző; a feladat
offline elemzést is kínál arra az esetre, ha a nyilvános szolgáltatás nem használható.

| ![ Vázlatjegyzet készítője: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/20-DataScience-Sustainability.d4097bc684431da6.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Adattudomány és fenntarthatóság – _Vázlatjegyzet készítője: [@nitya](https://twitter.com/nitya)_              |

A [Fenntartható Fejlődési 2030-as Menetrend](https://sdgs.un.org/2030agenda) – amelyet 2015-ben valamennyi ENSZ-tagállam elfogadott – 17 célt határoz meg, köztük olyanokat, amelyek a **bolygó védelmére** összpontosítanak a környezetromlással és az éghajlatváltozás hatásaival szemben. A [Microsoft Sustainability](https://www.microsoft.com/en-us/sustainability) kezdeményezés e célokat támogatja azáltal, hogy feltárja, miként segíthetik elő a technológiai megoldások fenntarthatóbb jövők kialakítását, a következő [4 célra összpontosítva](https://dev.to/azure/a-visual-guide-to-sustainable-software-engineering-53hh) – vagyis 2030-ra karbonnegatívvá válni, vízpozitívvá válni, hulladékmentessé válni és előmozdítani a biológiai sokféleséget.

E kihívások kezelése körültekintő döntéseket igényel a léptékkel és a bizonyítékokkal kapcsolatban.
Kezdje a nyilvános [Planetary Computer Catalog](https://planetarycomputer.microsoft.com/catalog)
és [Explorer](https://planetarycomputer.microsoft.com/explore)használatával, ne pedig fizetős számítási
környezettel&#46; A [STAC API](https://planetarycomputer.microsoft.com/docs/reference/stac/)
lehetővé teszi a metaadatok hely és dátum szerinti keresését&#46; A STAC a SpatioTemporal Asset
Catalog rövidítése&#58; szabványos módja annak, hogy leírjuk, hol és mikor állnak rendelkezésre térinformatikai megfigyelések&#46;

Egy behatárolt példa megtekintéséhez vizsgálja meg a következőt&#58;
[Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2),
válasszon ki egy kis területet Seattle környékén és egy 2023&#46; júliusi dátumtartományt, majd jelenítsen meg egy
jelenetet&#46; Jegyezze fel a gyűjtemény/elemazonosítóját, területét, dátumait, sávjait és megjelenítési beállításait&#46;
A felhőborítás, az érzékelő felbontása, az évszak és a választott színskála egyaránt befolyásolhatja,
hogy mire lehet következtetni&#46; Egyetlen kép nem bizonyítja az éghajlati trendet&#46;

A [feladat](assignment.md) tartalmaz egy nyilvános, egyetlen elemre irányuló metaadat&#45;lekérdezést és egy
helyi szemléltető tartalékmegoldást&#46; Egyikhez sem szükséges Azure&#45;előfizetés vagy Hub
fiók&#46; Eszközök másolása előtt olvassa el az egyes gyűjtemények licencét és a szolgáltató feltüntetésére vonatkozó előírásokat; a nyilvános hozzáférés nem jelenti azt, hogy minden adatkészletre azonos újrafelhasználási feltételek vonatkoznak&#46;
A nagyméretű raszteradatok letöltése, feldolgozása és továbbítása továbbra is pénzbe kerülhet&#46;
A

2026&#46; december 11&#45;én a nyilvános katalógus API&#45;ja visszaadta a behatárolt példa
metaadatait, és a hozzá tartozó `rendered_preview` PNG&#45;fájlt lekérték és vizuálisan ellenőrizték&#46;
Ez megerősíti az egyetlen jelenethez tartozó nyilvános API/előnézeti útvonalát, nem pedig az összes gyűjteményét vagy
az interaktív Explorer felületet&#46; A Catalog/Explorer oldalai a JavaScript&#45;alkalmazás
héját adták vissza; ez önmagában nem **igazolja** a böngészőbeli interakciót&#46; A
[A Planetary Computer Hub 2024. június 6-án megszűnt](https://github.com/microsoft/PlanetaryComputer/discussions/347);
a kivezetési értesítés megkülönbözteti ezt a hosztolt számítási szolgáltatást a nyilvános
adatoktól és API-któl. A Hub korábbi útmutatói nem előfeltételei ennek a leckének.
  
Gondold végig, hogyan használhatod az adatvizualizációt az éghajlatváltozással és az erdőirtással kapcsolatos fontos felismerések feltárására vagy hangsúlyozására. Vagy gondold végig, hogyan teremthetnek az ilyen felismerések olyan új felhasználói élményeket, amelyek a fenntarthatóbb életmód felé ösztönöznek. 

## Adattudomány + hallgatók

Beszéltünk az iparban és a kutatásban alkalmazott valós példákról, és megismerkedtünk az adattudomány digitális bölcsészeti és fenntarthatósági alkalmazásainak példáival. Hogyan fejlesztheted tehát a készségeidet, és oszthatod meg a szakértelmedet az adattudomány kezdőjeként?

Íme néhány példa adattudományi hallgatói projektre, amelyek inspirációt adhatnak.

 * [Az MSR adattudományi nyári iskolája](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/#!projects) a GitHubbal [projektek](https://github.com/msr-ds3) olyan témákat vizsgálva, mint például:
    - [Faji elfogultság a rendőri erő alkalmazásában](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2019-replicating-an-empirical-analysis-of-racial-differences-in-police-use-of-force/) | [GitHub](https://github.com/msr-ds3/stop-question-frisk)
    - [A New York-i metróhálózat megbízhatósága](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2018-exploring-the-reliability-of-the-nyc-subway-system/) | [GitHub](https://github.com/msr-ds3/nyctransit)
 * [Az anyagi kultúra digitalizálása: a társadalmi-gazdasági eloszlások vizsgálata Sirkapban](https://claremont.maps.arcgis.com/apps/Cascade/index.html?appid=bdf2aef0f45a4674ba41cd373fa23afc)– [Ornella Altunyan](https://twitter.com/ornelladotcom) és a Claremont csapatának munkája, amelyhez az [ArcGIS StoryMaps](https://storymaps.arcgis.com/).

## 🚀 Kihívás

Keress olyan cikkeket, amelyek kezdőknek is megfelelő adattudományi projekteket ajánlanak, például [ezt az 50 tématerületet](https://www.upgrad.com/blog/data-science-project-ideas-topics-beginners/) vagy [ezt a 21 projektötletet](https://www.intellspot.com/data-science-project-ideas) vagy [ezt a forráskóddal ellátott 16 projektet](https://data-flair.training/blogs/data-science-project-ideas/) amelyeket elemezhetsz és átalakíthatsz. Ne felejts el blogbejegyzést írni a tanulási utadról, és megosztani velünk a felismeréseidet.

## Előadás utáni kvíz

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/39)

## Ismétlés és önálló tanulás

Szeretnél további alkalmazási példákat megismerni? Íme néhány kapcsolódó cikk:

 * [Az adattudomány 17 alkalmazása és példája](https://builtin.com/data-science/data-science-applications-examples) – 2021. július
 * [11 lenyűgöző adattudományi alkalmazás a való életből](https://myblindbird.com/data-science-applications-real-world/) – 2021. május
 * [Adattudomány a való életben](https://towardsdatascience.com/data-science-in-the-real-world/home) – cikksorozat
 * [12 valós adattudományi alkalmazás példákkal](https://www.scaler.com/blog/data-science-applications/) – 2024. május
 * Adattudomány a következő területeken: [Oktatás](https://data-flair.training/blogs/data-science-in-education/), [Mezőgazdaság](https://data-flair.training/blogs/data-science-in-agriculture/), [Pénzügy](https://data-flair.training/blogs/data-science-in-finance/), [Filmek](https://data-flair.training/blogs/data-science-at-movies/), [Egészségügy](https://onlinedegrees.sandiego.edu/data-science-health-care/) és még sok más.

## Feladat

[Ismerj meg egy bolygóadat-készletet a Planetary Computerből](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->