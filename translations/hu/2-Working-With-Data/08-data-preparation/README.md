# Munka az adatokkal: adatok előkészítése

|![ Sketchnote készítője: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Adatok előkészítése – _Sketchnote készítője: [@nitya](https://twitter.com/nitya)_ |

## [Előzetes kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Az adatok forrásától függően a nyers adatok következetlenségeket tartalmazhatnak, amelyek megnehezítik az elemzést és a modellezést. Más szóval, ezek az adatok „szennyezettek” lehetnek, ezért meg kell tisztítani őket. Ez a lecke az adatok tisztításának és átalakításának technikáira összpontosít, hogy kezelni lehessen a hiányzó, pontatlan vagy hiányos adatok jelentette kihívásokat. A leckében tárgyalt témák a Python és a Pandas könyvtár használatával kerülnek bemutatásra, mégpedig [a jegyzetfüzetben](notebook.ipynb) ebben a könyvtárban.

Használd a gyökérkönyvtár Python-követelményeit, és ebből a leckekönyvtárból futtasd a programot. A jegyzetfüzet szándékosan hibát vált ki `TypeError` egy olyan tömb összegzésekor, amely a következőt tartalmazza: `None`; olvasd el a magyarázatot, majd folytasd a következő cellával. Ez az egyetlen cella a következő címkét viseli: `raises-exception` a korlátozott ellenőrzéshez. A csak megjegyzéseket tartalmazó gyakorlócellákat és az utolsó TODO-t a tanulóknak kell megoldaniuk; ezek nem kész megoldások.

A kitöltött oszlopokat kifejezetten rendeld hozzá, például így: `df['age'] = df['age'].fillna(df['age'].median())`. Ne használd a következőt: `df['age'].fillna(..., inplace=True)`: egy kiválasztott Series módosítása nem frissíti megbízhatóan a szülőobjektumot, különösen a pandas Copy-on-Write funkciója esetén. Az előre- és/visszafelé történő kitöltéshez használd a következőt: `.ffill()` és `.bfill()`; csak akkor alkalmazd, ha a sorok sorrendje érdemi kapcsolatot tükröz.

A majdnem duplikátumoknál a `.str.strip()` csak a szélekről távolítja el a szóközöket; a `.str.replace(r'\s+', ' ', regex=True).str.strip()` a belső szóközöket is összevonja. Az egyező nevek ellenőrzésre érdemes jelöltek, **nem egyedi személyazonosítók**. A jegyzetfüzet megjelöli a lehetséges egyezéseket, és megőrzi az eltérő azonosítókat és vásárlási rekordokat, ahelyett hogy csendben törölné az embereket.

## Tanulási célok és előfeltételek

A 07. lecke után képes leszel megvizsgálni a hiányzó értékeket, kiválasztani és megindokolni egy tisztítási stratégiát, valamint különbséget tenni egy duplikált rekord és egy esetlegesen azonos név között. A gyökérkönyvtár Python-környezete biztosítja a szükséges könyvtárakat; szolgáltatásfiókra nincs szükség. Őrizd meg az eredeti értékeket, és magyarázd el az egyes átalakításokat, hogy mások is áttekintvehessék a döntéseidet.

## Az adattisztítás fontossága

- **Könnyű használat és újrafelhasználás**: Ha az adatok megfelelően vannak rendszerezve és normalizálva, könnyebb keresni, használni és megosztani őket másokkal.

- **Következetesség**: Az adattudományi munka gyakran több adatkészletet érint, amelyeket különböző forrásokból származó adatok összekapcsolásával kell egyesíteni. Ha gondoskodunk arról, hogy az egyes adatkészletek közös szabványosítást kövessenek, az adatok akkor is hasznosak maradnak, amikor egyetlen adatkészletbe egyesítjük őket.

- **A modell minősége**: A megfelelő tisztítás javíthatja a modell minőségét, az indokolatlan imputálás vagy törlés viszont torzítást is bevezethet. A megtanult előfeldolgozást csak a tanítóadatokon illeszd, és értékeld a hatását ahelyett, hogy feltételeznéd: minden tisztítási lépés hasznos.

## Gyakori tisztítási célok és stratégiák

- **Adatkészlet feltárása**: Az adatok feltárása, amellyel egy [későbbi leckében](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) foglalkozunk, segíthet megtalálni a tisztítást igénylő adatokat. Az adatkészlet értékeinek vizuális megfigyelése képet adhat arról, mire számíthatunk a többi adatban, illetve rámutathat a megoldható problémákra. A feltárás alapvető lekérdezéseket, vizualizációkat és mintavételezést is magában foglalhat.

-  **Formázás**: Az adatok forrásától függően eltérések lehetnek azok megjelenítési módjában. Ez gondot okozhat az értékek keresésekor és megjelenítésekor: az érték látható az adatkészletben, de a vizualizációkban vagy a lekérdezési eredményekben nem jelenik meg megfelelően. A gyakori formázási problémák közé tartozik a szóközök, a dátumok és az adattípusok kezelése. A formázási problémák megoldása általában az adatok felhasználóira hárul. Például a dátumok és számok megjelenítési szabványai országonként eltérhetnek. 

- **Duplikátumok**: Az ismétlődő sorok oka lehet véletlenül megismételt importálás, jogosan ismétlődő esemény vagy egy-a-többhöz típusú összekapcsolás. Mielőtt bármit eltávolítanál, határozd meg, mit jelképez egy rekord. Azonosítók és összegek ellenőrzésével különítsd el a duplikált rekordokat az ismétlődő értékektől.

- **Hiányzó adatok**: A hiányzó adatok pontatlanságokhoz, valamint gyenge vagy torzított eredményekhez vezethetnek. Néha az adatok újratöltésével, a hiányzó értékek Pythonhoz hasonló eszközökkel és kóddal történő kiszámításával, vagy egyszerűen az érték és a hozzá tartozó adatok eltávolításával lehet kezelni a problémát. Sok oka lehet annak, hogy adatok hiányoznak; a hiányzó értékek kezelésére választott módszer attól függhet, hogy miért és hogyan vesztek el. 

## A DataFrame adatainak feltárása
>
> **Tanulási cél:** Ennek az alfejezetnek a végére magabiztosan tudsz majd általános információkat keresni a pandas DataFrame-ekben tárolt adatokról.

Miután betöltötted az adatokat a pandasba, nagy valószínűséggel egy DataFrame-ben lesznek(lásd az előző [leckét](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) a részletes áttekintésért). Ha azonban a DataFrame-edben szereplő adatkészletnek 60 000 sora és 400 oszlopa van, hogyan tudod felmérni, mivel dolgozol? Szerencsére a [pandas](https://pandas.pydata.org/) néhány kényelmes eszközt kínál a DataFrame általános adatainak gyors áttekintéséhez, az első és az utolsó néhány sor megtekintése mellett.

Ennek a funkciónak a kipróbálásához importáljuk a Python scikit-learn könyvtárat, és egy ikonikus adatkészletet használunk: az **Iris adatkészletet**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |csészelevél hossza (cm)|csészelevél szélessége (cm)|szirom hossza (cm)|szirom szélessége (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Kezdésként a `info()` metódust használjuk a `DataFrame`tartalmának összefoglaló kiíratására. Nézzük meg, mit tartalmaz ez az adatkészlet:

```python
iris_df.info()
```

```text
RangeIndex: 150 entries, 0 to 149
Data columns (total 4 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   sepal length (cm)  150 non-null    float64
 1   sepal width (cm)   150 non-null    float64
 2   petal length (cm)  150 non-null    float64
 3   petal width (cm)   150 non-null    float64
dtypes: float64(4)
memory usage: 4.8 KB
```

Ebből megtudhatjuk, hogy az *Iris* adatkészlet 150 bejegyzést tartalmaz négy oszlopban, és nincsenek benne null értékek. Minden adat 64 bites lebegőpontos számként van tárolva.

- **DataFrame.head()**: Ezután a `DataFrame`tényleges tartalmának ellenőrzéséhez a `head()` metódust használjuk. Nézzük meg, hogyan festenek a `iris_df` első sorai:

```python
iris_df.head()
```

```text
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2
```

- **DataFrame.tail()**: Ezzel szemben a `DataFrame`utolsó néhány sorának ellenőrzéséhez a `tail()` metódust használjuk:

```python
iris_df.tail()
```

```text
     sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
145                6.7               3.0                5.2               2.3
146                6.3               2.5                5.0               1.9
147                6.5               3.0                5.2               2.0
148                6.2               3.4                5.4               2.3
149                5.9               3.0                5.1               1.8
```

> **Összefoglalás:** Már azzal is azonnal képet kaphatsz a kezelt adatok méretéről, alakjáról és tartalmáról, ha megnézed a DataFrame metaadatait vagy az első és utolsó néhány értékét.

## Hiányzó adatok kezelése
>
> **Tanulási cél:** Ennek az alfejezetnek a végére tudni fogod, hogyan cserélheted le vagy távolíthatod el a null értékeket a DataFrame-ekből.

Sok adatkészlet tartalmaz hiányzó értékeket. Kezelésük módja hatással lehet az elemzésedre és az arra épülő döntésekre is.

Az egyik, már megismert jelölés a `NaN`, vagyis a Not a Number. Ez egy speciális lebegőpontos érték, amelyet a pandas gyakran használ a hiányzó numerikus megfigyelések jelölésére.

A hiányzó érték jelölése az adattípustól függ: a lebegőpontos oszlopok általában a következőt használják: `NaN`, a dátum/idő oszlopok a következőt: `NaT`, a pandas nullázható típusai pedig a következőt: `pd.NA`. A Python `None` is előfordulhat objektumoszlopokban, vagy átalakítható az oszlop hiányzóérték-jelölőjévé. E jelölőkkel való közvetlen összehasonlítás helyett használd a `isna()`/`notna()` függvényt, és művelet választása előtt vizsgáld meg az adattípust.

Fedezd fel a `NaN` és a `None` függvényt a lecke [jegyzetfüzetében](notebook.ipynb). A szándékosan előidézett `TypeError` egy NumPy objektumtömböt mutat be, nem pedig minden pandas-összesítés viselkedését.

- **Null értékek felismerése**: A `pandas`modulban a `isnull()` és a `notnull()` metódus az elsődleges eszközök a null adatok felismerésére. Mindkettő logikai maszkot ad vissza az adataidról. A `numpy` függvényt fogjuk használni a `NaN` értékekhez:

```python
import numpy as np

example1 = pd.Series([0, np.nan, '', None])
example1.isnull()
```

```text
0    False
1     True
2    False
3     True
dtype: bool
```

Figyeld meg alaposan az eredményt. A nulla érvényes szám, nem hiányzó érték. Az üres karakterláncot `''` is meglévő értékként kezeli ez a példa. Ha a forrásod az üres karakterláncot az „ismeretlen” jelölésére használja, dokumentáld ezt a konvenciót, és az elemzés előtt alakítsd át kifejezetten hiányzóérték-jelölővé.

Most fordítsuk meg a megközelítést, és használjuk ezeket a metódusokat a gyakorlati alkalmazáshoz hasonló módon. A logikai maszkokat közvetlenül használhatod ``Series`` vagy ``DataFrame`` indexként, ami hasznos lehet, ha csak a hiányzó (vagy meglévő) értékekkel szeretnél dolgozni.

> **Összefoglalás**: A `isnull()` és a `notnull()` metódus hasonló eredményt ad, ha `DataFrame`s objektumokon használod őket: megjelenítik az eredményeket és azok indexét, ami nagy segítségedre lesz az adatok kezelésében.

- **Null értékek eldobása**: A pandas eltávolíthatja a hiányzó bejegyzéseket egy `Series` objektumból, vagy egy `DataFrame`objektum soraiból és oszlopaiból. Az adatkészlet mérete önmagában nem indokolja a törlést: előbb gondold át, miért hiányoznak az értékek, és hogy az eltávolítás torzítaná-e az eredményeket. A művelet bemutatásához térj vissza a `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Az eredmény visszaírása előtt a `example1.dropna()` ugyanazokat az értékeket választja ki, mint a `example1[example1.notnull()]`. Az eredmény hozzárendelésével a változónkat a szűrt Series objektumra cseréljük; a megmaradó indexcímkék továbbra is 0 és 2.

Mivel a `DataFrame`objektumok kétdimenziósak, többféle lehetőséget kínálnak az adatok eldobására.

```python
example2 = pd.DataFrame([[1,      np.nan, 7], 
                         [2,      5,      8], 
                         [np.nan, 6,      9]])
example2
```

|      | 0 | 1 | 2 |
|------|---|---|---|
|0     |1.0|NaN|7  |
|1     |2.0|5.0|8  |
|2     |NaN|6.0|9  |

(Észrevetted, hogy a pandas két oszlopot lebegőpontos típusúvá alakított, hogy elférjenek bennük a `NaN`értékek?)

Egyetlen értéket nem lehet eldobni egy `DataFrame`objektumból, ezért teljes sorokat vagy oszlopokat kell eltávolítanod. Attól függően, hogy mit csinálsz, az egyiket vagy a másikat választhatod; a pandas mindkettőre lehetőséget ad. Mivel az adattudományban az oszlopok általában változókat, a sorok pedig megfigyeléseket jelölnek, valószínűbb, hogy adatsorokat távolítasz el; alapértelmezés szerint a `dropna()` minden olyan sort eltávolít, amely bármilyen null értéket tartalmaz:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Szükség esetén oszlopokból is eltávolíthatod az NA értékeket. Ehhez használd a `axis=1` következőt:

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Vedd észre, hogy ezzel sok olyan adat is törlődhet, amelyet meg szeretnél tartani, különösen kisebb adatkészletekben. Mi a teendő, ha csak azokat a sorokat vagy oszlopokat szeretnéd eldobni, amelyekben több, vagy akár minden érték null? Ezt a beállítást a `dropna` függvényben adhatod meg a `how` és a `thresh` paraméterekkel.

Alapértelmezés szerint a `how='any'`. A rendelkezésre álló beállítások megtekintéséhez használd a `help(example2.dropna)` függvényt. A `how='all'` beállítással csak azokat a sorokat vagy oszlopokat dobjuk el, amelyekben minden érték hiányzik. Adjunk egy teljesen hiányzó oszlopot a példánkhoz:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

A `thresh` paraméterrel részletesebben szabályozható a művelet: beállíthatod, hogy egy sornak vagy oszlopnak hány *nem null* értékkel kell rendelkeznie ahhoz, hogy megmaradjon:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Itt az első és az utolsó sor eltűnt, mert csak két nem null értéket tartalmaztak.

- **Hiányzó értékek kitöltése**: Az adatkészlettől függően néha célszerűbb a null értékeket érvényes értékekkel kitölteni, mint eltávolítani őket. Ehhez használhatja a(z) `isnull` ezzel helyben végezheti el a műveletet, de ez fáradságos lehet, különösen, ha sok értéket kell kitölteni. Mivel ez gyakori feladat az adattudományban, a pandas biztosít egy `fillna`amely az `Series` vagy a `DataFrame` egy másolatát adja vissza, amelyben a hiányzó értékeket egy Ön által választott értékkel helyettesíti. Készítsünk egy másik `Series` példát, hogy lássuk, hogyan működik ez a gyakorlatban.

```python
example3 = pd.Series([1, np.nan, 2, None, 3], index=list('abcde'))
example3
```

```text
a    1.0
b    NaN
c    2.0
d    NaN
e    3.0
dtype: float64
```

Az összes null bejegyzést kitöltheti egyetlen értékkel, például `0`:

```python
example3.fillna(0)
```

```text
a    1.0
b    0.0
c    2.0
d    0.0
e    3.0
dtype: float64
```

A null értékeket **előretöltheti** , vagyis az utolsó érvényes értékkel töltheti ki a null értékeket:

```python
example3.ffill()
```

```text
a    1.0
b    1.0
c    2.0
d    2.0
e    3.0
dtype: float64
```

A null értékeket **visszafelé is kitöltheti** , így a következő érvényes értéket visszafelé terjeszti ki a null érték kitöltésére:

```python
example3.bfill()
```

```text
a    1.0
b    2.0
c    2.0
d    3.0
e    3.0
dtype: float64
```

Egy `DataFrame`esetén megadhat egy `axis` értéket, amely mentén kitöltheti a hiányzó értékeket. Ismét a `example2` példát használva:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Vegye észre, hogy ha az előretöltéshez nem áll rendelkezésre korábbi érték, a null érték változatlan marad.

Ez mechanikus szemléltetés, nem pedig annak ajánlása, hogy egymástól független oszlopok között másolja át az értékeket. Egy hiányzó hőmérsékleti érték pótlása egy szomszédos, népességet tartalmazó oszlopból értelmetlen lenne. Csak akkor alkalmazzon előretöltést, ha a megfigyelések sorrendje és jelentése ezt indokolja.

> **Lényeg:** Az adatkészletek hiányzó értékeinek kezelésére többféle módszer létezik. Az, hogy melyik stratégiát alkalmazza, (eltávolítja-e vagy lecseréli-e őket, illetve az is, hogyan cseréli le őket,) az adott adatok sajátosságaitól függjön. Minél több adatkészlettel dolgozik és kerül kapcsolatba, annál jobban ráérez majd a hiányzó értékek kezelésére.

## Duplikált adatok eltávolítása

> **Tanulási cél:** Az alfejezet végére magabiztosan kell tudnia felismerni és eltávolítani a duplikált értékeket a DataFrame-ekből.

A hiányzó adatok mellett a valós adatkészletekben gyakran találkozhat duplikált adatokkal is. Szerencsére a `pandas` egyszerű lehetőséget kínál a duplikált bejegyzések észlelésére és eltávolítására.

- **Duplikátumok azonosítása: `duplicated`**: A duplikált értékeket könnyen felismerheti a pandas `duplicated` metódusával, amely egy logikai maszkot ad vissza, jelezve, hogy egy bejegyzés egy `DataFrame` korábbi bejegyzés duplikátuma-e. Készítsünk egy másik példát `DataFrame` hogy lássuk, hogyan működik ez.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |betűk|számok|
|------|-------|-------|
|0     |A      |1      |
|1     |B      |2      |
|2     |A      |1      |
|3     |B      |3      |
|4     |B      |3      |

```python
example4.duplicated()
```

```text
0    False
1    False
2     True
3    False
4     True
dtype: bool
```

- **Duplikátumok eltávolítása: `drop_duplicates`:** egyszerűen az adatok olyan másolatát adja vissza, amelyben az összes `duplicated` érték egyedi `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Mindkettő `duplicated` és a `drop_duplicates` alapértelmezés szerint az összes oszlopot figyelembe veszi, de megadhatja, hogy csak az oszlopok egy részhalmazát vizsgálják meg az Ön `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Lényeg:** Vizsgálja meg a duplikált rekordokat, mielőtt eltávolítaná őket. Az ismétlődő tranzakciók, mérések vagy azonos nevek jogosan is szerepelhetnek többször. Határozza meg a rekord kulcsát, és ellenőrizze az összesítésekre gyakorolt hatást; dokumentálja az eltávolított sorokat.


## 🚀 Kihívás

Az összes tárgyalt anyag egy [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb)formájában érhető el. Emellett minden szakasz után feladatok is találhatók, próbálja ki őket!

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Ismétlés és önálló tanulás

Sokféleképpen fedezheti fel és közelítheti meg az adatok elemzésre és modellezésre való előkészítését, az adatok tisztítása pedig fontos, gyakorlati tapasztalatot igénylő lépés. Próbálja ki ezeket a Kaggle-feladatokat, hogy olyan technikákat is megismerjen, amelyekről ez a lecke nem szólt.

- [Adattisztítási kihívás: dátumok feldolgozása](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Adattisztítási kihívás: skálázás és normalizálás](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Feladat

[Űrlapból származó adatok értékelése](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->