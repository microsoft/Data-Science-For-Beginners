# Rövid bevezetés a statisztikába és a valószínűségszámításba

|![ Vázlatrajz készítője: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Statisztika és valószínűségszámítás - _Vázlatrajz készítője: [@nitya](https://twitter.com/nitya)_ |

A statisztika és a valószínűségszámítás a matematika két szorosan összefüggő területe, amelyek rendkívül fontosak az adattudományban. Mély matematikai tudás nélkül is lehet adatokkal dolgozni, de jobb, ha legalább néhány alapfogalmat ismerünk. Itt egy rövid bevezetést mutatunk be, amely segít az indulásban.

[![Bevezető videó](../../../../translated_images/hu/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Tanulási célok és előfeltételek

Használj átlagokat és diagramokat az adatok összefoglalására, körültekintően értelmezd a konfidenciaintervallumokat és a p-értékeket, és különböztesd meg a lineáris korrelációt az oksági kapcsolattól. Az olvasáshoz elegendő a 03. lecke és az alapvető számtani műveletek ismerete. A Python-gyakorláshoz kövesd a gyökérkönyvtárban található [telepítési útmutatót](../../INSTALLATION.md) és futtasd az ebből a könyvtárból elérhető fő notebookot (a hivatkozott feladat innen: `solution`).

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Valószínűség és valószínűségi változók

**A valószínűség** egy 0 és 1 közötti szám, amely azt fejezi ki, hogy mennyire valószínű egy **esemény** bekövetkezése. Meghatározásához a kedvező kimenetelek számát (amelyek az eseményhez vezetnek)elosztjuk az összes kimenetel számával, feltéve, hogy minden kimenetel egyformán valószínű. Például egy dobókockával dobva a páros szám dobásának valószínűsége 3/6 = 0.5.

Amikor eseményekről beszélünk, **valószínűségi változókat használunk**. Például egy dobókockával dobott számot reprezentáló valószínűségi változó 1 és 6 közötti értékeket vehet fel. Az 1-től 6-ig terjedő számok halmazát így nevezzük: **mintatér**. Beszélhetünk annak valószínűségéről, hogy egy valószínűségi változó adott értéket vesz fel, például P(X=3)=1/6.

Az előző példában szereplő valószínűségi változót **diszkrétnek nevezzük**, mert megszámlálható mintatere van, vagyis különálló, felsorolható értékekből áll. Vannak olyan esetek is, amikor a mintatér a valós számok egy intervalluma vagy a valós számok teljes halmaza. Az ilyen változókat nevezzük **folytonosnak**. Jó példa erre a busz érkezési ideje.

## Valószínűségi eloszlás

Diszkrét valószínűségi változók esetén minden esemény valószínűsége könnyen leírható egy P(X)függvénnyel. A mintatér minden *s* értékéhez, ahol a mintatér *S* , egy 0 és 1 közötti számot rendel úgy, hogy P(X=s) értékeinek összege az összes eseményre 1 legyen.

A legismertebb diszkrét eloszlás az **egyenletes eloszlás**, amelynél a mintatér N elemből áll, és mindegyik valószínűsége azonos, mégpedig 1/N. 

Nehezebb leírni egy folytonos változó valószínűségi eloszlását, amelynek értékei egy adott [a,b]intervallumból vagy a valós számok teljes &Ropf;halmazából származnak. Vegyük a busz érkezési idejét. Valójában bármely pontos *t*, érkezési idő esetén annak valószínűsége, hogy a busz pontosan akkor érkezik, 0!

> Most már tudod, hogy 0 valószínűségű események is bekövetkeznek, méghozzá nagyon gyakran! Legalábbis minden alkalommal, amikor megérkezik a busz!

Csak annak valószínűségéről beszélhetünk, hogy egy változó egy adott értékintervallumba esik, például P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). Ebben az esetben a valószínűségi eloszlást egy **sűrűségfüggvény** írja le, p(x), mégpedig úgy, hogy

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/hu/probability-density.a8aad29f17a14afb.webp)
  
Az egyenletes eloszlás folytonos megfelelője a **folytonos egyenletes eloszlás**, amelyet egy véges intervallumon definiálunk. Annak valószínűsége, hogy az X érték egy l hosszúságú intervallumba esik, arányos l-lel, és legfeljebb 1-ig nő.

Egy másik fontos eloszlás a **normális eloszlás**, amelyről alább részletesebben beszélünk.

## Átlag, variancia és szórás

Tegyük fel, hogy egy X valószínűségi változó n értékét figyeljük meg: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Ezek **átlaga** (vagy **számtani közepe**) a következő: (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. A sokasági átlagot más néven **várható értéknek nevezzük**, jele **E**(X). Megfelelő mintavételi feltételek mellett a mintaátlag a minta növekedésével ehhez a várható értékhez közelít; ezekre a feltételekre a nagy számok törvényénél visszatérünk.

> Megmutatható, hogy bármely olyan diszkrét eloszlás esetén, amelynek értékei {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} és a hozzájuk tartozó valószínűségek p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, a várható érték E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Az értékek szóródásának jellemzésére kiszámíthatjuk a varianciát: &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, ahol &mu; a sorozat átlaga. A &sigma; értéket **szórásnak nevezzük**, a &sigma;<sup>2</sup> értéket pedig **varianciának**.

Ez a képlet a megfigyelt értékek varianciáját írja le (a NumPy alapértelmezett beállítása szerint). Amikor mintából becsüljük a sokasági varianciát, a minta varianciáját használjuk, amelynek nevezője `n - 1`; a pandas `var()` és `std()` alapértelmezés szerint ezt a konvenciót követi. A variancia mértékegysége az eredeti mértékegység négyzete, a szórásé pedig az eredeti mértékegység.

## Módusz, medián és kvartilisek

Az átlag néha nem reprezentálja megfelelően a „tipikus” értéket: néhány szélsőséges megfigyelés jelentősen eltolhatja. A **medián** a sorba rendezett megfigyelések középső értéke; páros számú megfigyelésnél általában a két középső érték átlagát vesszük. A megfigyelések legalább fele legfeljebb akkora, mint a medián, és legalább fele legalább akkora, beleértve az egyenlő értékeket is.

Az adatok eloszlásának megértéséhez érdemes beszélni a következőkről: **kvartilisek**:

* Az első kvartilis, vagyis Q1, az az érték, amely alatt az adatok 25%-a található
* A harmadik kvartilis, vagyis Q3, az az érték, amely alatt az adatok 75%-a található

A medián és a kvartilisek kapcsolatát grafikusan a következő diagrammal ábrázolhatjuk: **dobozdiagram**:

<img src="../../../../translated_images/hu/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Itt kiszámítjuk az **interkvartilis terjedelmet** IQR=Q3-Q1, valamint megjelöljük az úgynevezett **kiugró értékeket** – azokat az értékeket, amelyek kívül esnek a következő határokon: [Q1-1.5*IQR,Q3+1.5*IQR].

A **módusz** a leggyakrabban előforduló érték, és hasznos kategóriás adatoknál, például a kedvenc színek esetében. Ha a pirosat 1-gyel, a kéket pedig 2-vel kódoljuk, e kódok átlaga nem ír le értelmes kedvenc színt; a kódok önkényes címkék. A módusz a legnépszerűbb szín. Ha két vagy több szín egyformán a legtöbbször fordul elő, több módusz van.

## Valós adatok

A valós életből származó adatok elemzésekor azok gyakran nem a szó szoros értelmében vett valószínűségi változók, hiszen nem végzünk ismeretlen eredményű kísérleteket. Vegyünk például egy baseballcsapatot és a játékosok testi adatait, például magasságukat, súlyukat és életkorukat. Ezek a számok nem igazán véletlenek, de ugyanazokat a matematikai fogalmakat alkalmazhatjuk rájuk. Például emberek testsúlyainak sorozatát tekinthetjük egy valószínűségi változóból származó értékek sorozatának. Alább a következő liga tényleges baseballjátékosainak súlysorozata látható: [Major League Baseball](http://mlb.mlb.com/index.jsp), amely innen származik: [ez az adatkészlet](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (az egyszerűség kedvéért csak az első 20 értéket mutatjuk):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Megjegyzés**: Az adatkészlettel való munka példáját lásd a [mellékelt notebookban](notebook.ipynb). A lecke során számos feladat is szerepel, amelyeket úgy oldhatsz meg, hogy kódot írsz ebbe a notebookba. Ha nem tudod biztosan, hogyan kell az adatokkal műveleteket végezni, ne aggódj – a Python használatával történő adatkezelésre később visszatérünk. Ha nem tudod, hogyan kell kódot futtatni a Jupyter Notebookban, nézd meg [ezt a cikket](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Íme az adataink átlagát, mediánját és kvartiliseit bemutató dobozdiagram:

![A testsúlyok dobozdiagramja](../../../../translated_images/hu/weight-boxplot.1dbab1c03af26f8a.webp)

Mivel adataink a játékosok különböző **posztjairól**, is tartalmaznak információt, posztonként is készíthetünk dobozdiagramot – ez segít megérteni, hogyan különböznek a paraméterek értékei az egyes posztokon. Ezúttal a testmagasságot vizsgáljuk:

![Dobozdiagram posztonként](../../../../translated_images/hu/boxplot_byrole.036b27a1c3f52d42.webp)

Ez a diagram arra utal, hogy ebben a mintában az első bázis játékosai átlagosan magasabbak, mint a második bázis játékosai. Később formálisabban is megvizsgáljuk a különbséget, megadva az összehasonlítás feltételezéseit és korlátait.

> Egy valószínűségi modell segíthet a megfigyelések értelmezésében, de figyelembe kell vennünk, hogyan gyűjtötték az adatokat. A megfigyelések függhetnek egymástól, vagy nem feltétlenül reprezentatívak. Egy statisztikai módszer alkalmazása önmagában nem tesz megbízhatóvá egy előrejelzést.

Adataink eloszlásának megtekintéséhez készíthetünk egy **hisztogramnak nevezett diagramot**. A vízszintes tengelyen különböző súlyintervallumok (úgynevezett **osztályközök**)szerepelnek, a függőleges tengely pedig azt mutatja, hogy a valószínűségi változó mintájában hányszor fordult elő az adott intervallumba eső érték. 

![Valós adatok hisztogramja](../../../../translated_images/hu/weight-histogram.bfd00caf7fc30b14.webp)

A hisztogramon látható, hogy az értékek egy bizonyos átlagos súly körül helyezkednek el, és minél távolabb vagyunk ettől a súlytól, annál kevesebb ilyen értékkel találkozunk. Vagyis nagyon valószínűtlen, hogy egy baseballjátékos súlya jelentősen eltérjen az átlagtól. A súlyok varianciája azt mutatja meg, hogy a súlyok várhatóan milyen mértékben térnek el az átlagtól.

> Egy másik sokaságnak, például az egyetemistáknak eltérő lehet az átlaga, a varianciája **és az eloszlás alakja**. A baseballjátékosokon tanított modell nem automatikusan alkalmas erre a sokaságra. Ez az egyik oka annak, hogy meg kell vizsgálni, kiket reprezentál egy adatkészlet.
>
## Normális eloszlás

A súlyok fent látott eloszlása nagyon tipikus, és számos valós mérés követi ugyanezt az eloszlástípust, eltérő átlaggal és varianciával. Ezt az eloszlást **normális eloszlásnak nevezzük**, és nagyon fontos szerepet játszik a statisztikában.

A normális eloszlás hasznos közelítés bizonyos mérésekhez, de nem szabály, amelyet minden mérés követ. Miután ellenőriztük a közelítés megfelelőségét, a megfigyelt átlag és szórás segítségével súlyokat szimulálhatunk:

```python
samples = np.random.normal(mean,std,1000)
``` 

Ha ábrázoljuk a generált minták hisztogramját, a fentihez nagyon hasonló képet kapunk. Ha pedig növeljük a minták és az osztályközök számát, a normális eloszlás ideálishoz közelebb álló képét állíthatjuk elő:

![Normális eloszlás 0 átlaggal és 1 szórással](../../../../translated_images/hu/normal-histogram.dfae0d67c202137d.webp)

*Normális eloszlás 0 átlaggal és 1 szórással*

## Konfidenciaintervallumok

Amikor a baseballjátékosok súlyáról beszélünk, feltételezzük, hogy létezik egy **W valószínűségi változó** amely az összes baseballjátékos súlyának ideális valószínűségi eloszlásához tartozik (az úgynevezett **sokasághoz**). A súlyokból álló sorozatunk az összes baseballjátékos egy részhalmazának felel meg, amelyet **mintának nevezünk**. Érdekes kérdés, hogy megismerhetjük-e W eloszlásának paramétereit, azaz a sokaság átlagát és varianciáját.

A legegyszerűbb válasz a mintánk átlagának és varianciájának kiszámítása lenne. Előfordulhat azonban, hogy véletlen mintánk nem reprezentálja pontosan a teljes sokaságot. Ezért érdemes beszélni a következőről: **konfidenciaintervallum**.

> A **95%-os konfidenciaintervallumot** olyan eljárás állítja elő, amelynek feltételezései mellett ismételt, független mintavételek körülbelül 95%-ában az intervallum tartalmazná a rögzített sokasági átlagot. Ez nem jelenti azt, hogy a játékosok 95%-a az intervallumba esik, vagy hogy egy már kiszámított intervallum 95% valószínűséggel tartalmazza az átlagot.

Ismételt mintavételek során a mintaátlag és az intervallum végpontjai változnak; a sokasági átlag, &mu; nem változik. Reprezentatív mintavételi eljárásra és megfelelő függetlenségi feltételezésekre van szükség. Egy szűk intervallum nem képes korrigálni a torz mintavételt.

A notebook egy **Student-féle t-intervallumot használ**. Független, normális eloszlású megfigyelések esetén a becsült szórással standardizált mintaátlag Student-féle t-eloszlást követ. Más sokaságoknál ez közelítés lehet; vizsgáld meg a mintaméretet, a ferdeséget és a függőséget.

> **Érdekesség**: A Student-eloszlás William Sealy Gosset matematikusról kapta a nevét, aki „Student” álnéven publikálta cikkét. A Guinness sörgyárban dolgozott, és az egyik változat szerint munkáltatója nem akarta, hogy a nyilvánosság megtudja: statisztikai próbákat használnak az alapanyagok minőségének meghatározására.

A p konfidenciaszinthez vegyük a pozitív `(1+p)/2` A Student-féle t-eloszlás kvantilise, amelynek `n-1` szabadságfoka van. Az intervallum X&pm;A*D/&radic;n, ahol X a mintaátlag, D pedig a mintaszórás.

> **Megjegyzés**: Egy fontos fogalom, a [szabadságfok](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics))tárgyalását is kihagyjuk, pedig ez fontos a Student-eloszlás szempontjából. A fogalom mélyebb megértéséhez érdemes részletesebb statisztikai könyveket olvasni.

A súlyokra és magasságokra vonatkozó konfidenciaintervallum kiszámítására példa található a [kísérő jegyzetfüzetekben](notebook.ipynb).

| p | Átlagsúly |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

A súlyok fontban, a magasságok hüvelykben vannak megadva. A mellékelt TSV-fájlban **a magasság megelőzi a súlyt**. A hiányzó súlyértéket kihagyjuk, ahelyett hogy az előző játékos alapján találnánk ki egy értéket; ezekhez az intervallumokhoz 1033 megfigyelt súlyértéket használunk fel.

Figyeljük meg, hogy minél nagyobb a konfidenciaszint, annál szélesebb a konfidenciaintervallum. 

## Hipotézisvizsgálat 

A baseballjátékosok adatkészletében különböző játékosposztok szerepelnek, amelyeket az alábbiakban foglalunk össze (nézd meg a [kísérő jegyzetfüzetet](notebook.ipynb) hogy lásd, hogyan számítható ki ez a táblázat):

| Poszt | Magasság | Súly | Darabszám |
|------|--------|--------|-------|
| Catcher | 72.723684 | 204.328947 | 76 |
| Designated_Hitter | 74.222222 | 220.888889 | 18 |
| First_Baseman | 74.000000 | 213.109091 | 55 |
| Outfielder | 73.010309 | 199.113402 | 194 |
| Relief_Pitcher | 74.374603 | 203.517460 | 315 |
| Second_Baseman | 71.362069 | 184.344828 | 58 |
| Shortstop | 71.903846 | 182.923077 | 52 |
| Starting_Pitcher | 74.719457 | 205.163636 | 221 |
| Third_Baseman | 73.044444 | 200.955556 | 45 |

Megfigyelhetjük, hogy az első bázisjátékosok átlagmagassága nagyobb a második bázisjátékosokénál. Ezért arra következtethetnénk, hogy **az első bázisjátékosok magasabbak a második bázisjátékosoknál**.

> Ezt az állítást **hipotézisnek**, nevezzük, mert nem tudjuk, hogy ez a tény valóban igaz-e.

Azonban nem mindig egyértelmű, hogy levonhatjuk-e ezt a következtetést. A fentiekből tudjuk, hogy mindegyik átlaghoz konfidenciaintervallum tartozik, így ez a különbség akár statisztikai hiba is lehet. Szükségünk van a hipotézisünk vizsgálatának valamivel formálisabb módszerére.

Számítsuk ki külön az első és a második bázisjátékosok magasságának konfidenciaintervallumát:

| Konfidenciaszint | Első bázisjátékosok | Második bázisjátékosok |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

A megjelenített intervallumok nem fedik át egymást, ami különbségre utal. A külön intervallumok összehasonlítása nem azonos a különbség vizsgálatával, és egyik módszer sem bizonyítja, hogy az állítás minden játékosra vagy teljes sokaságra igaz.

Formálisabban fogalmazva azt kell megvizsgálnunk, hogy **két valószínűségi eloszlás megegyezik-e**, vagy legalább azonosak-e a paramétereik. Az eloszlástól függően különböző próbákat kell alkalmaznunk. Ha tudjuk, hogy az eloszlásaink normálisak, használhatjuk a **[Student-féle t-próbát](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Itt a **Welch-féle kétmintás t-próbát**, alkalmazzuk, amely nem feltételezi a sokaságok varianciájának egyenlőségét. A nullhipotézis szerint a két sokaság átlagos magassága egyenlő. A t-statisztika a megfigyelt átlagkülönbséget a becsült standard hibához viszonyítja.

A SciPy `ttest_ind(..., equal_var=False)` függvénye t-statisztikát és kétoldali p-értéket ad vissza. A p-érték annak a valószínűsége, hogy **a nullhipotézis és a próba feltételezéseinek érvényessége esetén**, a megfigyeltnél legalább ennyire szélsőséges eredményt kapjunk. Nem annak a valószínűsége, hogy a nullhipotézis igaz. A vizsgálat előtt válasszunk szignifikanciaszintet, és a p-érték mellett adjuk meg a különbséget hüvelykben is.

Például az első és a második bázisjátékosok magasságának összehasonlításakor a következő eredményt kapjuk: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

A kis p-érték a próba feltételezései mellett az egyenlő átlagmagasságok ellen szól. Ebben a mintában az első bázisjátékosok átlagosan körülbelül 2,64 hüvelykkel magasabbak. Ez a megfigyeléses összehasonlítás nem bizonyítja, hogy a poszt okozza a magasságkülönbséget.

Számos más hipotézistípus is létezik, amelyeket vizsgálhatunk, például:

* Annak felmérése, hogy a megfigyelt adatok összeegyeztethetők-e egy megadott eloszlással; a nullhipotézis el nem vetése nem bizonyítja, hogy az eloszlás valóban ilyen.
* Egy sokasági átlag összehasonlítása egy megadott értékkel
* Több minta átlagának összehasonlítása (például: mekkora a boldogságszint különbsége a különböző korcsoportok között)

## A nagy számok törvénye és a centrális határeloszlás-tétel

A **centrális határeloszlás-tétel** megmagyarázza, miért jelennek meg normális közelítések az átlagoknál. Független, azonos eloszlású megfigyelések esetén, ha a várható érték véges, &mu; és a variancia véges és pozitív &sigma;<sup>2</sup>, akkor a standardizált mintaátlag N növekedésével normális eloszláshoz tart. Kellően nagy N esetén a mintaátlag `(X₁ + ... + Xₙ)/N` közelítőleg normális eloszlású, átlaga &mu; és varianciája &sigma;<sup>2</sup>/N.

> Ez az ismételt minták átlagainak eloszlására vonatkozik, nem az eredeti megfigyelések eloszlására. További feltételek nélkül nem alkalmazható tetszőleges függő megfigyelésekre vagy végtelen varianciájú eloszlásokra.

A **nagy számok törvénye** egy ettől különböző eredmény: megfelelő feltételek mellett a mintaátlag tetszőlegesen közel kerül &mu; értékéhez a mintanagyság növekedésével. Nem ígér pontos egyezést véges mintában.

## Kovariancia és korreláció

Az adattudomány egyik feladata az adatok közötti kapcsolatok feltárása. Azt mondjuk, hogy két adatsor **korrelál** egymással, ha egyidejűleg hasonló viselkedést mutatnak, vagyis vagy emelkednek/vagy egyszerre csökkennek, vagy az egyik adatsor emelkedik, miközben a másik csökken, és fordítva. Más szóval úgy tűnik, hogy kapcsolat van a két adatsor között.

> A korreláció önmagában nem bizonyít ok-okozati kapcsolatot. Zavaró változók, szelekciós hatások és a véletlen is eredményezhetnek összefüggést. A korreláció értelmezése előtt ábrázoljuk az adatokat, és vizsgáljuk meg, hogyan gyűjtötték őket.

 Matematikailag két valószínűségi változó kapcsolatának fő mérőszáma a **kovariancia**, , amelyet a következőképpen számítunk ki: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Kiszámítjuk mindkét változó értékeinek az átlagtól való eltérését, majd összeszorozzuk ezeket az eltéréseket. Ha a két változó együtt tér el az átlagától, a szorzat mindig pozitív lesz, így pozitív kovarianciát eredményez. Ha a két változó eltérése nincs összhangban (azaz az egyik az átlag alá esik, miközben a másik az átlag fölé emelkedik), mindig negatív értékeket kapunk, amelyek negatív kovarianciát eredményeznek. Ha az eltérések függetlenek, az összegük nagyjából nulla lesz.

A kovariancia mértékegységektől függ. A két szórással való osztás eredménye a **Pearson-féle korreláció**, , amely nem nulla varianciájú változók esetén -1 és 1 közötti. Az 1 és -1 tökéletes pozitív, illetve negatív lineáris kapcsolatot jelez; a 0 azt jelenti, hogy nincs lineáris kapcsolat, **nem pedig azt, hogy a változók függetlenek**. Például X és X² korrelációja nulla lehet X szimmetrikus eloszlása esetén, miközben a két változó függ egymástól.

**Példa**: A fent említett adatkészletből kiszámíthatjuk a baseballjátékosok súlya és magassága közötti korrelációt:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Eredményül a következő **korrelációs mátrixot** kapjuk:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> Egy C korrelációs mátrixban C<sub>ij</sub> az S változók közötti korrelációt jelöli<sub>i</sub> és S<sub>j</sub>között. Az átló elemei 1-ek, ha a változó varianciája nem nulla, és elegendő érvényes megfigyelés áll rendelkezésre. A konstans vagy túl kevés megfigyelést tartalmazó oszlopok esetében az érték nem definiált is lehet, (`NaN`) és ilyenkor a megfelelő elemek is azok.

Esetünkben a 0,53-as érték azt jelzi, hogy van némi korreláció egy személy súlya és magassága között. A kapcsolat szemléltetéséhez az egyik értéket a másikkal szemben ábrázoló szórásdiagramot is készíthetünk:

![A súly és a magasság kapcsolata](../../../../translated_images/hu/weight-height-relationship.3f06bde4ca2aba99.webp)

> A korrelációra és kovarianciára további példák találhatók a [kísérő jegyzetfüzetben](notebook.ipynb).

## Összefoglalás

Ebben a részben megismertük:

* az adatok alapvető statisztikai jellemzőit, például az átlagot, a varianciát, a móduszt és a kvartiliseket
* a valószínűségi változók különböző eloszlásait, köztük a normális eloszlást
* hogyan állapítható meg a különböző jellemzők közötti korreláció
* hogyan használhatók statisztikai próbák a hipotézisek alátámasztására szolgáló bizonyítékok értékelésére, anélkül hogy bizonyítottnak állítanánk őket
* hogyan számíthatók ki egy valószínűségi változó konfidenciaintervallumai egy minta alapján

Bár ez korántsem a valószínűségszámítás és a statisztika összes témájának felsorolása, remélhetőleg elegendő alapot ad a kurzus elkezdéséhez.

## 🚀 Kihívás

A jegyzetfüzet mintakódjával vizsgáljátok meg az alábbi hipotéziseket: 

1. Az első bázisjátékosok idősebbek a második bázisjátékosoknál
2. Az első bázisjátékosok magasabbak a harmadik bázisjátékosoknál
3. A shortstopok magasabbak a második bázisjátékosoknál

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Ismétlés és önálló tanulás

A valószínűségszámítás és a statisztika olyan tág terület, hogy külön kurzust érdemel. Ha szeretnél mélyebben elmerülni az elméletben, érdemes lehet elolvasnod az alábbi könyvek valamelyikét:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) a New York-i Egyetemről kiváló előadásjegyzeteket készített [Valószínűségszámítás és statisztika az adattudományban](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (online elérhető)
1. [Peter és Andrew Bruce: Gyakorlati statisztika adattudósoknak.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[R-mintakód](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller: Statisztika adattudományhoz](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[R-mintakód](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Feladat

[Kis diabéteszvizsgálat](assignment.md)

## Köszönetnyilvánítás

Ezt a leckét szeretettel készítette [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->