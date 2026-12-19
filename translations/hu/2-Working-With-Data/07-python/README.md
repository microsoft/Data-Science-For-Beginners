# Adatok kezelése: Python és a Pandas könyvtár

| ![ Sketchnote készítette [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Python használata - _Sketchnote készítette [@nitya](https://twitter.com/nitya)_                |

[![Bevezető Videó](../../../../translated_images/hu/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Míg az adatbázisok nagyon hatékony módot kínálnak az adatok tárolására és lekérdezésére lekérdező nyelvek használatával, az adatok feldolgozásának legflexibilisebb módja az, ha saját programot írsz az adatok manipulálására. Sok esetben az adatbázis lekérdezés hatékonyabb megoldás lenne. Azonban bizonyos esetekben, amikor összetettebb adatfeldolgozásra van szükség, azt nem lehet könnyen megoldani SQL segítségével.
Az adatfeldolgozás bármilyen programozási nyelvvel megvalósítható, de vannak olyan nyelvek, amelyek magasabb szintűek az adatok kezelésére. Az adattudósok általában az alábbi nyelvek egyikét favorizálják:

* **[Python](https://www.python.org/)**, általános célú programozási nyelv, amelyet egyszerűsége miatt gyakran az egyik legjobb választásnak tartanak kezdők számára. A Python számos kiegészítő könyvtárral rendelkezik, amelyek sok gyakorlati probléma megoldásában segíthetnek, például az adatok kinyerésében egy ZIP-archívumból vagy egy kép szürkeárnyalatossá alakításában. Az adattudomány mellett a Pythont gyakran webfejlesztésre is használják. 
* **[R](https://www.r-project.org/)** statisztikai számításokhoz és grafikai célokra tervezett programozási nyelv és környezet. A CRAN csomagtára számos elemzési eszközt kínál.
* **[Julia](https://julialang.org/)** általános célú nyelv, amelyet nagy teljesítményű numerikus számításokra terveztek. A teljesítmény a megvalósítástól és a munkaterheléstől függ, nem csupán a nyelvtől.

Ebben a leckében a Python használatára koncentrálunk egyszerű adatfeldolgozás esetén. Feltételezzük az alapvető nyelvismeretet. Ha mélyebb bevezetőt szeretnél a Python-ba, az alábbi forrásokat ajánljuk:

* [Tanulj Python-t játékosan Turtle grafikával és fraktálokkal](https://github.com/shwars/pycourse) - GitHub alapú gyors Python programozás bevezető tanfolyam
* [Tedd meg az első lépéseidet Python-nal](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Tanulási útvonal a [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum) oldalon

Az adatok sok formában érkezhetnek. Ebben a leckében három formát vizsgálunk meg - **táblázatos adatokat**, **szöveget** és **képeket**.

Néhány adatfeldolgozási példára koncentrálunk, ahelyett, hogy a kapcsolódó könyvtárakat teljes egészében bemutatnánk. Ez megengedi, hogy megértsd a fő elképzelést, és eligazodj, hol találhatod meg a megoldásokat, amikor szükséged van rájuk.

> **Leghasznosabb tanács**. Ha végezni szeretnél egy műveletet az adatokkal, és nem tudod, hogyan, próbálj meg rákeresni az interneten. A [Stackoverflow](https://stackoverflow.com/) rendszerint sok hasznos Python mintakódot tartalmaz sok tipikus feladathoz.



## [Bevezető kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Tanulási célok és előfeltételek

A leckében Series objektumokat fog index szerint összehangolni, DataFrame-eket szűrni és csoportosítani, időindexelt darabszámokat kezelni, valamint egyszerű kifejezések együttes előfordulását kinyerni. Előfeltétel az alapvető Python-ismeret és a gyökérkönyvtárban található requirements fájl. A jegyzetfüzeteket ebből a leckekönyvtárból futtassa; használja a helyi történeti/szintetikus bemeneteket, mielőtt opcionális külső adatokat próbálna használni.

## Táblázatos Adatok és Dataframe-ek

Már találkoztál táblázatos adatokkal, amikor a relációs adatbázisokról beszéltünk. Ha sok adata van, és az sok, összekapcsolt táblában található, akkor kétségtelenül érdemes az SQL-t használni az adatok kezelésére. Azonban sok esetben van egy adatokat tartalmazó táblázatunk, és szükségünk van arra, hogy **megértsük** vagy **észrevegyük a mintázatokat** az adatokban, például az eloszlást, az értékek közötti korrelációt stb. Az adattudományban gyakran szükséges az eredeti adatok átalakítása, majd vizualizáció. Mindkét lépés könnyen elvégezhető Python segítségével.

Pythonban két leghasznosabb könyvtár segít a táblázatos adatok kezelésében:

* **[Pandas](https://pandas.pydata.org/)** lehetővé teszi úgynevezett **Dataframe**-ek kezelését, amelyek relációs táblákhoz hasonlóak. Lehetnek elnevezett oszlopok, és különféle műveleteket végezhetünk sorokon, oszlopokon és magán a dataframe-en is.
* **[Numpy](https://numpy.org/)** egy könyvtár többdimenziós **tényezők**, azaz tömbök kezelésére. A tömbben az értékek azonos típusúak, ez egyszerűbb, mint egy dataframe, de több matematikai műveletet támogat, és kevesebb plusz terhet jelent.

Van néhány más könyvtár is, amiről tudnia kell:

* **[Matplotlib](https://matplotlib.org/)** könyvtár adatvizualizációhoz és grafikonok megrajzolásához
* **[SciPy](https://www.scipy.org/)** könyvtár néhány további tudományos függvénnyel. Ezzel a könyvtárral már találkoztunk a valószínűség és statisztika tárgyalásánál

Íme egy kódrészlet, amit általában az említett könyvtárak importálására használnál Python program elején:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

A Pandas néhány alapvető koncepció köré épül.

### Sorozat (Series)

A **Series** egy értéksorozat, hasonló egy listához vagy numpy tömbhöz. A fő különbség, hogy a series-nek van egy **indexe**, és amikor műveleteket végzünk series-eken (pl. hozzáadás), az indexszámítás figyelembe van véve. Az index lehet egyszerű, például egész szám sorozatszám (ha listából vagy tömbből hozunk létre series-t, ez az alapértelmezett index), vagy lehet összetett, például dátumtartomány.

> **Megjegyzés**: Van némi bevezető Pandas kód a mellékelt jegyzetfüzetben [`notebook.ipynb`](notebook.ipynb). Itt csak az példákat vázoljuk, de természetesen megtekintheted az egész jegyzetet.

Példaként elemezzük egy fagylaltozó eladásait. Generáljunk egy sorozatot az eladott darabszámokról (az eladott tételek száma naponta) egy adott időszakra:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Idősoros ábrázolás](../../../../translated_images/hu/timeseries-1.80de678ab1cf727e.webp)

Tegyük fel, hogy hetente baráti partit szervezünk, és a partira további 10 csomag fagylaltot viszünk. Készítsünk egy másik sorozatot, heti indexekkel, hogy ezt bemutassuk:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Két sorozat összeadásakor az összesített darabszámot kapjuk:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Idősoros ábrázolás](../../../../translated_images/hu/timeseries-2.aae51d575c55181c.webp)

> **Vedd** figyelembe, hogy `items_sold + additional_items` eredményezne `NaN` (*Nem szám*) azoknál a dátumoknál, amelyek hiányoznak a `additional_items`. A pandas a két Series-t a dátumcímkéik alapján igazítja egymáshoz. Itt `fill_value=0` megfelelő, mert a heti bejegyzés hiánya nulla többletcsomagot jelent, nem pedig az eladások ismeretlen számát.

Idősorozatoknál a sorozatot különböző időintervallumokra is átvehetjük (resample). Például, ha havi átlagos eladást akarunk számolni, a következő kódot használhatjuk:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Havi idősoros átlag](../../../../translated_images/hu/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

A DataFrame tulajdonképpen ugyanazzal az indexszel rendelkező sorozatok gyűjteménye. Több sorozatot is összekapcsolhatunk DataFrame-é:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Ez egy vízszintes táblázatot hoz létre, mint az alábbi:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

Sorozatokat használhatunk oszlopként is, és megadhatjuk az oszlopneveket szótár segítségével:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Ez az alábbi táblázatot eredményezi:

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | I      |
| 1   | 2   | like   |
| 2   | 3   | to     |
| 3   | 4   | use    |
| 4   | 5   | Python |
| 5   | 6   | and    |
| 6   | 7   | Pandas |
| 7   | 8   | very   |
| 8   | 9   | much   |

**Megjegyzés**, hogy ezt a táblázatot úgy is megkaphatjuk, ha az előző táblázatot transzponáljuk, pl. az alábbi módon:

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

 Itt a `.T` a DataFrame transzponálásának műveletét jelenti, vagyis a sorok és oszlopok felcserélését, és a `rename` művelet lehetővé teszi az oszlopok átnevezését, hogy megfeleljen az előző példának.

Íme néhány legfontosabb művelet, amit DataFrame-ekkel végezhetünk:

**Oszlop kiválasztás**. Kiválaszthatunk egyéni oszlopokat azzal, hogy írjuk `df['A']` - ez egy Series-t ad vissza. Szintén kiválaszthatunk egy részhalmaz oszlopokat egy másik DataFrame-be azzal, hogy `df[['B','A']]` - ez egy másik DataFrame-et ad vissza.

**Szűrés** bizonyos sorokra feltételek alapján. Például hogy csak azokat a sorokat hagyjuk meg, ahol az `A` oszlop értéke nagyobb, mint 5, írhatjuk: `df[df['A']>5]`.

> **Megjegyzés**: A szűrés működése a következő. A `df['A']<5` kifejezés egy logikai sorozatot ad vissza, amely megmutatja, hogy az eredeti `df['A']` sorozat egyes elemeire az adott kifejezés igaz vagy hamis. Amikor egy ilyen logikai sorozatot indexként használunk, a DataFrame-ből csak a megfelelő sorok kerülnek kiválasztásra. Ezért nem lehet tetszőleges Python logikai kifejezést használni, például a `df[df['A']>5 and df['A']<7]` helytelen. Ehelyett speciális `&` operátort kell használni a logikai sorozaton, így: `df[(df['A']>5) & (df['A']<7)]` (*a zárójelek itt nagyon fontosak*).

**Új, számítható oszlopok létrehozása**. Könnyen létrehozhatunk új oszlopokat DataFrame-ben intuitív kifejezésekkel, például:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Ez a példa kiszámolja az `A` eltérését az átlagától. Ami itt valójában történik, az az, hogy kiszámítunk egy series-t, majd hozzárendeljük ezt a baloldali változóhoz, létrehozva egy új oszlopot. Ezért nem használhatunk olyan műveleteket, amelyek nem kompatibilisek a series-ekkel. Például a következő kód hibás:

```python
# Hibás kód -> df['ADescr'] = "Low" ha df['A'] < 5 különben "Hi"
df['LenB'] = len(df['B']) # <- Hibás eredmény
``` 

Az utóbbi példa, bár szintaktikailag helyes, helytelen eredményt ad, mert az `B` sorozat hosszát rendeli az oszlop minden értékéhez, nem pedig az egyes elemek hosszát, ahogy szerettük volna.

Ha összetettebb kifejezéseket kell számolnunk, használhatjuk az `apply` függvényt. Az utolsó példát így írhatjuk át:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# vagy
df['LenB'] = df['B'].apply(len)
```

A fenti műveletek után a következő DataFrame-et kapjuk:

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | I      | -4.0 | 1    |
| 1   | 2   | like   | -3.0 | 4    |
| 2   | 3   | to     | -2.0 | 2    |
| 3   | 4   | use    | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | and    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | very   | 3.0  | 4    |
| 8   | 9   | much   | 4.0  | 4    |

**Sorok kiválasztása számok alapján** az `iloc` szerkezet használatával történik. Például az első 5 sor kiválasztásához:

```python
df.iloc[:5]
```

**Csoportosítás** gyakran használatos olyan eredmény létrehozásához, ami hasonló az Excel *kereszt-táblákhoz* (pivot tables). Tegyük fel, hogy az `A` oszlop átlagértékét szeretnénk kiszámolni az egyes `LenB` értékekhez. Akkor csoportosíthatunk a DataFrame-et `LenB` oszlop szerint, és meghívhatjuk a `mean` függvényt:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Ha átlag mellett az elemek számát is szeretnénk meghatározni a csoportban, használhatjuk az összetettebb `aggregate` függvényt:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Ez a következő táblázatot eredményezi:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Adatok beszerzése

Láttuk, hogyan hozhatunk létre Series és DataFrames objektumokat Python-objektumokból. Az adatok CSV-fájlból is származhatnak. Ebből a leckekönyvtárból futtatva töltsük be a mellékelt mézadathalmazt a következő paranccsal:

```python
df = pd.read_csv('../../data/honey.csv')
```

Az adatbetöltés további példáit, beleértve az adatok külső weboldalakról történő lekérését, a „Kihívás” részben fogjuk megtekinteni


### Nyomtatás és ábrázolás

Egy Data Scientist gyakran kell, hogy felfedezze az adatokat, ezért fontos, hogy képes legyen azokat vizualizálni. Amikor a DataFrame nagy, sokszor csak meg akarjuk győződni arról, hogy mindent helyesen csinálunk az első néhány sor kiíratásával. Ezt a `df.head()` hívásával tehetjük meg. Ha Jupyter Notebookból futtatod, akkor az szép táblázatos formában jeleníti meg a DataFrame-et.

Láttuk a `plot` függvény használatát is, hogy bizonyos oszlopokat vizualizáljunk. Bár a `plot` sok feladatra nagyon hasznos, és a `kind=` paraméterrel sokféle grafikon típust támogat, mindig használhatod a natív `matplotlib` könyvtárat is, ha valami bonyolultabbat szeretnél rajzolni. Az adatvizualizációt részletesen egy külön kurzus leckében tárgyaljuk majd.

Ez az áttekintés lefedi a Pandas legfontosabb fogalmait, de a könyvtár nagyon gazdag, és nincs korlát arra, mit tehetsz vele! Most alkalmazzuk ezt a tudást egy konkrét probléma megoldásához.

## 🚀 Kihívás 1: A COVID terjedésének elemzése

Először vizsgálja meg **a történeti, jelentett COVID-19-esetszámokat**, a mellékelt Johns Hopkins CSSE-pillanatképet használva, amely a **2020. január 22. és június 15. közötti időszakot fedi le**. A [upstream adattár](https://github.com/CSSEGISandData/COVID-19) 2023. március 10-én leállította a napi frissítéseket. Ezek jelentett esetszámok, nem az összes fertőzés vagy a jelenlegi járványügyi megfigyelés adatai. A jegyzetfüzet kiírja a dátumtartományt, és beolvassa a helyi népességadatokat tartalmazó keresőtáblát, így az alapértelmezett elemzés internetkapcsolat nélkül is működik.

Mivel azt szeretnénk megmutatni, hogyan kell az adatokkal dolgozni, kérünk, hogy nyisd meg a [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) fájlt és olvasd végig az elejétől a végéig. A cellákat is lefuttathatod, és megoldhatod az utolsó részben hagyott kihívásokat.

![COVID Spread](../../../../translated_images/hu/covidspread.f3d131c4f1d260ab.webp)

> Ha nem tudod, hogyan futtass kódot Jupyter Notebookban, nézd meg [ezt a cikket](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Dolgozás strukturálatlan adatokkal

Bár az adatok gyakran táblázatos formában érkeznek, bizonyos esetekben kevésbé strukturált adatokkal, például szöveggel vagy képekkel kell foglalkoznunk. Ilyenkor, hogy alkalmazni tudjuk az előzőekben bemutatott adatfeldolgozási technikákat, valahogyan **ki kell nyernünk** a strukturált adatokat. Íme néhány példa:

* Kulcsszavak kinyerése a szövegből, és annak megállapítása, milyen gyakran fordulnak elő ezek a kulcsszavak
* Neurális hálózatok használata a képen látható objektumokról szóló információk kinyerésére
* A kép méreteinek vagy az objektumcímkéknek a kinyerése, az engedélyek és a bizonytalanság ellenőrzése mellett

## 🚀 Kihívás 2: COVID tudományos cikkek elemzése

Gyakorold a szövegfeldolgozást nyolc **kitalált kivonattal** a jegyzetfüzetbe ágyazva. Ez a kis, a tárház licencével használható tesztadatkészlet nagy letöltés nélkül is reprodukálhatóvá teszi az alapértelmezett gyakorlatot. Ez nem valódi biomedicinális korpusz, és nem alkalmas kezelési ajánlások alátámasztására.

Az opcionális, valós adatokat használó útvonal a történelmi [CORD-19 adatkészletet](https://github.com/allenai/cord19)használja. A végleges kiadása ekkor jelent meg: **2022. június 2.**, a karbantartók szerint több mint egymillió indexelt cikkel. Szerezze be `metadata.csv` a hivatalos kiadási útmutatóból vagy a Kaggle-ről (előfordulhat, hogy regisztrációra van szükség), tekintse át az adatkészlet és az egyes cikkek licencét, majd állítsa be a(z) `CORD19_METADATA` értéket egy helyi CSV-fájl elérési útjára. Jegyezze fel a forrás URL-jét, a kiadás dátumát, a bájtokban megadott méretet és az SHA-256 ellenőrzőösszeget. A végleges, teljes archívum mérete a felsorolás szerint **18,7 GB**; ne töltse le a teljes szövegeket pusztán a metaadatok megszerzéséért. Külső letöltés nem történik automatikusan.

Mindkét útvonalhoz `abstract` és `publish_time` oszlop szükséges. A hiányzó absztraktok üres szöveggé válnak; a nem értelmezhető dátumokat jelezzük, és kihagyjuk a dátum szerinti elemzésekből, de az összesített kifejezésszámokból nem. A jegyzetfüzet egész szavas említéseket számol, és előállít egy **11 × 7-es, nemnegatív együttelőfordulási mátrixot**. Az együttemlítés nem bizonyíték arra, hogy egy gyógyszer kezel egy betegséget; a tagadás, a publikációs torzítás és a publikációs volumenek változása is számít. A januári számokat nem töröljük azért, hogy simábbak legyenek az ábrák.

Nyisd meg a [`notebook-papers.ipynb`](notebook-papers.ipynb) fájlt és olvasd végig az elejétől a végéig. A cellákat is futtathatod, és megoldhatod az utolsó részben hagyott kihívásokat.

![Covid Medical Treatment](../../../../translated_images/hu/covidtreat.b2ba59f57ca45fbc.webp)

## Képadatok feldolgozása

Nemrég nagyon hatékony MI modelleket fejlesztettek ki, amelyek lehetővé teszik, hogy megértsük a képeket. Számos feladat megoldható előre betanított neurális hálózatokkal vagy felhőszolgáltatásokkal. Néhány példa:

* **Képosztályozás** egy képet előre meghatározott kategóriába sorol.
* **Objektumészlelés** megkeresi az objektumokat, és megbecsüli a kategóriájukat.
* **Arcok észlelése** megkeresi az arcokat; ez különbözik egy személy azonosításától, és nem állapítja meg az illető érzelmeit, nemi identitását vagy életkorát.

Ezek opcionális fogalmak, nem követelmény felhőszolgáltatás üzembe helyezéséhez. Az [AI kezdőknek – számítógépes látás leckéi](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) kiegészítő fogalmi tanulási útvonalat kínálnak. Ez a kurzus a későbbi felhőalapú gyakorlatokhoz megtartja a klasszikus adattudományt és az Azure Machine Learninget.

**Szolgáltatási megjegyzés (2026 decemberében felülvizsgálva):** A Face API [attribútumokra vonatkozó dokumentációja](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) kimondja, hogy az érzelem- és nemfelismerési képességek megszűntek, az életkorral kapcsolatos képességek pedig korlátozottak. Ne hagyatkozzon régebbi workshopokra, amelyek korlátozás nélküli következtetést ígérnek. Tekintse meg a [aktuális áttekintőt](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) és a [korlátozott hozzáférésre vonatkozó szabályzatot](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) mielőtt biometrikus szolgáltatás igénybevételét fontolóra venné. A felismerési funkciók használatára jogosultsági és jóváhagyási követelmények vonatkoznak. Szerezze be a megfelelő hozzájárulást, minimalizálja az adatmegőrzés időtartamát, és ne következtessen az emberek belső állapotaira a megjelenésük alapján.

## Összefoglalás

Akár strukturált, akár strukturálatlan adatokkal dolgozol, a Python segítségével elvégezhetsz minden adatfeldolgozással és megértéssel kapcsolatos lépést. Valószínűleg ez a leginkább rugalmas adatfeldolgozási mód, és ezért használja a data scientist-ek többsége elsődleges eszközként a Pythont. A Python mélyreható tanulása jó ötlet, ha komolyan veszed az adat tudományútadat!

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Áttekintés és önálló tanulás

**Könyvek**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Online források**

* Hivatalos [Pandas 10 perc alatt](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) oktatóanyag
* [Dokumentáció a Pandas adatvizualizációjáról](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [Gépi tanulás kezdőknek: adatok előkészítése regresszióhoz](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) összekapcsolja ezeket a táblázatokat és diagramokat a klasszikus előrejelzéssel; kiegészítő anyag, nem helyettesíti ezt a leckét.

### Beállítás és referenciaeredmények

Használd a gyökér [telepítési útmutatót](../../INSTALLATION.md) és a követelményeket, majd futtasd a Python-jegyzetfüzeteket ebből a lecke könyvtárból. Egyik jegyzetfüzet sem telepít csomagokat. Az alapvető csoportosítási példa kifejezetten numerikus `A` és `DivA` oszlopokat választ ki; a csoportok elemszáma összesen kilenc. `ME` a hónap végi újramintavételezés gyakorisága. A COVID- és synthetic-papers útvonalakhoz nincs szükség hálózatra.

Az opcionális [R-jegyzetfüzet](R/notebook.ipynb) R-kernelt használ, valamint a `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, valamint a `repr` csomagokat. Futtassa innen: `R`; generált adatokat használ, és Python-futtatással nincs ellenőrizve. Az R-függőségeket a jegyzetfüzeten kívül, az R-környezetére vonatkozó utasítások szerint telepítse.

A(z) `Rscript` és a már rendelkezésre álló hat csomag birtokában futtasd a telepítést nem igénylő validációs ellenőrzést az adattár gyökérkönyvtárából:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

A futtató kizárólag a Python standard könyvtárát használja az összes R-kódcellának változatlan kinyerésére, majd meghívja `Rscript --vanilla` ennek a jegyzetfüzetnek a `R` könyvtárát használja munkakönyvtárként. Ellenőrzi a szökőévek dátumait, 52 vasárnapi hozzáadást, a hiányzó értékek kezelését, a havi átlagokat, a csoportátlagokat/darabszámokat és öt egyoldalas PDF-ábrát. A látható ggplot-kifejezéseket kifejezetten kiíratja, így a jegyzetfüzet megjelenítési viselkedését követi. Soha nem oldja meg a feladatokat, nem telepít csomagokat, és nem szerkeszti a jegyzetfüzetet.

A buildtermékek egyedi könyvtárban tárolódnak az alábbi könyvtár alatt `2-Working-With-Data/tests/artifacts`; használja `--output-dir <directory>` másik artefaktum-gyökérkönyvtár kiválasztásához. Ha az R vagy a csomagok hiányoznak, a rendszer a következőt jelenti: **BLOKKOLVA** státusszal, nem nulla kilépési kóddal, nem pedig sikeresként. A strukturális tesztek R nélkül is futtathatók a `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, azonban ezek **nem** bizonyítják, hogy az R-példák valóban lefutnak.

**Python tanulása**

* [Tanulj Python-t játékosan Turtle Graphics-szal és fraktálokkal](https://github.com/shwars/pycourse)
* [Tedd meg az első lépéseidet Python-nal](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) tanulási útvonal a [Microsoft Learn-en](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Feladat

[Végezz részletesebb adatvizsgálatot a fenti kihívásokra](assignment.md)

## Köszönetnyilvánítás

Ezt a leckét ♥️-vel írta [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->