# Kapcsolatok vizualizálása: minden a mézről 🍯

|![ Vázlatrajz: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Kapcsolatok vizualizálása – _Vázlatrajz: [@nitya](https://twitter.com/nitya)_ |

A természet témájú példáinkat folytatva vizsgáljuk meg a méztermelés, a méhcsaládok száma, a hozam és az ár közötti kapcsolatokat egy olyan adathalmaz segítségével, amely a következő szervezet adataiból származik: [Egyesült Államok Mezőgazdasági Minisztériuma](https://www.nass.usda.gov/About_NASS/index.php). A sorok államokat és éveket írnak le, nem mézfajtákat.

Ez a történeti adathalmaz 626 megfigyelést tartalmaz 44 amerikai államból, 1998 és 2012 között, minden jelentő állam/évére egy-egy sorral. Az adatok lefedettsége évenként változik. Az árak nominális, fontonkénti amerikai dollárban vannak megadva (az inflációval nem korrigálva); a termelés mértékegysége a font, a hozamé pedig a méhcsaládonkénti font. Ezek a megfigyelések összefüggéseket mutathatnak, de nem állapíthatják meg, mi okozta a méhek egészségi állapotának változásait, és a mai állapotokról sem adnak képet.

Megvizsgálhatod, hogyan változik az államon belül a termelés és az ár, vagy összehasonlíthatod az államok méhcsaládonkénti hozamát. Az időszak egybeesik a következőről szóló jelentésekkel: [méhcsalád-összeomlási zavar](https://npic.orst.edu/envir/ccd.html), de ez az adathalmaz nem tartalmaz közvetlen méréseket a zavarról, a betegségekről vagy az egyes méhek egészségi állapotáról.

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Ebben a leckében a korábban már használt Seaborn könyvtárat használhatod arra, hogy jól szemléltess változók közötti kapcsolatokat. Különösen érdekes a Seaborn olyan `relplot` függvényének használata, amellyel gyorsan vizualizálhatók a „[statisztikai kapcsolatok](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)” pontdiagramok és vonaldiagramok segítségével, így az adatelemző jobban megértheti, hogyan viszonyulnak egymáshoz a változók.

## Pontdiagramok

Pontdiagrammal szemléltesd, hogyan változott a méz ára évről évre, államonként. A Seaborn a `relplot`segítségével kényelmesen csoportosítja az államok adatait, és kategorikus, illetve numerikus adatokhoz is megjeleníti az adatpontokat. 

Kezdjük az adatok és a Seaborn importálásával:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Láthatod, hogy a mézadatok több érdekes oszlopot tartalmaznak, köztük az évet és a fontonkénti árat. Vizsgáljuk meg ezeket az adatokat az Egyesült Államok államai szerint csoportosítva:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Készíts egy alap pontdiagramot, amely megmutatja a méz fontonkénti ára és az Egyesült Államokban található származási állama közötti kapcsolatot. Állítsd az `y` tengelyt olyan magasra, hogy az összes állam elférjen rajta:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![1. pontdiagram](../../../../translated_images/hu/scatter1.5e1aa5fd6706c5d1.webp)

Most jelenítsd meg ugyanezeket az adatokat mézszínű színpalettával, hogy szemléltesd, hogyan változott az ár az évek során. Ehhez add meg a „hue” paramétert, amely megmutatja az évenkénti változást:

> ✅ Az olyan rendezett értékekhez, mint az év, válassz egymást követő színpalettát, amelyen világostól sötétig egyértelmű az átmenet. Lásd a [Seaborn színpalettákról szóló útmutatóját](https://seaborn.pydata.org/tutorial/color_palettes.html). Hagyd meg a jelmagyarázatot, és adj táblázatos alternatívát is; a szín önmagában nem minden olvasó számára hozzáférhető.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![2. pontdiagram](../../../../translated_images/hu/scatter2.c0041a58621ca702.webp)

Ellenőrizd egy állam tényleges értékeit, ne csak a színekre hagyatkozz. Arizona nominális ára az időszak végén magasabb, mint a kezdetén, de nem emelkedik minden évben:

| state | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Az évet másképp is kódolhatjuk: szín helyett a pontok méretével. A nagyobb pontok későbbi éveket jelölnek, nem magasabb árakat; a vízszintes pozíció továbbra is az árat mutatja. A méretjelmagyarázat segít megkülönböztetni a két kódolást:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Láthatod, ahogy a pontok fokozatosan nagyobbá válnak.

![3. pontdiagram](../../../../translated_images/hu/scatter3.3c160a3d1dcb36b3.webp)

Segíthetnek a termelés változásai az ár alakulásának magyarázatában? Ezt vizsgálni kell, nem pedig következtetésként kijelenteni. Ezekből a rekordokból önmagukban nem különíthetők el a kínálat, a kereslet, az infláció, a jelentési változások és a környezeti hatások. Kezdd az éves összesítések összehasonlításával.

## Vonaldiagramok

Kérdés: Egyértelműen emelkedik a méz fontonkénti ára évről évre? Ezt legegyszerűbben egyetlen vonaldiagram elkészítésével derítheted ki:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Az államok átlagára általában emelkedik az egész időszakban, de nem minden évben. Például körülbelül $1.37/fontonkénti árról 2002-ben $1.49/fontonkénti árra emelkedik 2003-ban, majd $1.28/fontonkénti árra esik vissza 2004-ben. A jelentő államok száma is 44-ről 41-re változik 2004-ben.

![1. vonaldiagram](../../../../translated_images/hu/line1.f36eb465229a3b1f.webp)

✅ Az összesítést kifejezetten az ábrázolás előtt végezzük el: `mean_price` a jelentő államok árainak súlyozatlan átlaga, nem pedig termelés szerint súlyozott országos ár. `totalprod` és `numcol` a jelentő államokra vonatkozó összesített értékek. `yieldpercol` az össztermelés osztva az összes méhcsalád számával (méhcsaládok számával súlyozott hozam). `estimator=None, errorbar=None` megakadályozza a második aggregálást vagy a bootstrap konfidenciasáv megjelenítését. Az államok átlagára körüli intervallum nem fejezné ki az országos összérték bizonytalanságát. Lásd a [Seaborn kapcsolati diagramokról szóló oktatóanyagát](https://seaborn.pydata.org/tutorial/relational.html).

Nőtt vagy csökkent a méztermelés a jelentő államokban 2002-ről 2003-ra? Hasonlítsd össze az éves összesített értékeket:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![2. vonaldiagram](../../../../translated_images/hu/line2.a5b3493dc01058af.webp)

A termelés a 2002-es 171 265 000 fontról 2003-ra 181 372 000 fontra nőtt; mindkét évben 44 állam szolgáltatott adatot. Ebben az időszakban a termelés és az államok átlagára is emelkedett; az az egyszerű magyarázat, hogy „a kisebb termelés magasabb árat jelent”, nem írja le ezt az összehasonlítást.

Ez az összehasonlítás nem tárja fel az árváltozás okát. Ezután vizsgáld meg az állami szintű megfigyeléseket, hogy lásd, milyen mintákat rejtenek el az éves összesítések.

## Rácsos ábrák

A **rácsos ábra** ugyanazt az ábrát ismétli meg külön panelekben, az adatok csoportjai szerint. Itt minden panel egy évet mutat azonos tengelyváltozókkal és skálákkal, ami megkönnyíti az összehasonlítást. Tizenöt éves panel már önmagában is sok: ne bontsd tovább az adatokat állam és év szerint is, hacsak az olvasók így is könnyen követni tudják az eredményt.

Hozz létre rácsos ábrát a `relplot` használatával, ahogyan azt [a Seaborn dokumentációja ajánlja](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Minden pont egy állam/év megfigyelése. Ne kösd össze a különböző államokat vonallal: ezen a tengelyen nincs természetes sorrendjük. Hasonlítsd össze a hozamot és a méhcsaládok számát az egyes években, soronként három panellel:

![rácsos ábra](../../../../translated_images/hu/facet.6a34851dcd540050.webp)

Keresd azokat az államokat, ahol szokatlanul magas a méhcsaládok száma vagy a hozam, és az érdekesnek tűnő pontokat ellenőrizd a táblázatban. A hasonló megjelenésű panelek nem bizonyítják, hogy a körülmények változatlanok maradtak.

## Kéttengelyes vonaldiagramok

A **kéttengelyes vonaldiagram** közös vízszintes tengelyt használ, de minden adatsorhoz külön függőleges skálát rendel. A Matplotlib [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) lehetővé teszi a méhcsaládok összesített számának és a méhcsaládonkénti hozamnak az összehasonlítását, amelyek mértékegysége eltérő. Mindkét vonalat a saját, feliratozott tengelye szerint olvasd le:

```python
fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(data=annual, x='year', y='numcol', ax=ax, estimator=None, errorbar=None,
             label='Reporting-state colonies', legend=False)
ax.set(xlabel='Year', ylabel='Total colonies', title='Honey production, 1998–2012')

ax2 = ax.twinx()
sns.lineplot(data=annual, x='year', y='yieldpercol', ax=ax2, color='r',
             estimator=None, errorbar=None, label='Colony-weighted yield', legend=False)
ax2.set_ylabel('Yield per colony (lb)')
ax.figure.legend();
```

![egymásra vetített diagramok](../../../../translated_images/hu/dual-line.a4c28ce659603fab.webp)

A két tengely skáláját egymástól függetlenül választjuk meg: a vonalak kereszteződése nem jelent egyenlő értékeket vagy ok-okozati kapcsolatot. Próbálj ki alternatívaként egymáshoz igazított, különálló ábrákat, amelyek kevésbé félreérthetők. A fenti történeti képek a korábbi változatokat mutatják; a futtatható példák most kifejezetten a jelentő államok összesített értékeit, a súlyozott hozamot és a pontok szerinti facet-ábrákat jelenítik meg. Az értelmezés csak az 1998–2012 közötti időszakra vonatkozik; ellenőrizd az `annual['states']` adatlefedettség változásait.

Hajrá, méhek!!

🐝❤️

## 🚀 Kihívás

Ebben a leckében többet megtudtál a pontdiagramok és vonalrácsok egyéb felhasználási módjairól, többek között a facet-ábrákról. Tűzd ki magad elé a kihívást, és készíts facet-ábrát egy másik adathalmaz felhasználásával, esetleg olyannal, amelyet a leckék előtt már használtál. Figyeld meg, mennyi idő alatt készülnek el, és ügyelj arra, hány rácsot kell rajzolnod ezekkel a technikákkal.

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Ismétlés és önálló tanulás

A vonaldiagramok lehetnek egyszerűek vagy meglehetősen összetettek. Olvass utána a [Seaborn dokumentációjában](https://seaborn.pydata.org/generated/seaborn.lineplot.html) a létrehozásuk különféle módjainak. Próbáld meg a dokumentációban felsorolt más módszerekkel továbbfejleszteni az ebben a leckében készített vonaldiagramokat.

## Feladat

[Merülj el a méhkasban](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->