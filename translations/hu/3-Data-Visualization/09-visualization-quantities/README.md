# Mennyiségek ábrázolása

|![ Sketchnote készítője: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Mennyiségek ábrázolása – _Sketchnote készítője: [@nitya](https://twitter.com/nitya)_ |

Ebben a leckében a Python segítségével hasonlítod össze a méréseket, és számolod meg a kategóriákat a minnesotai madárfajok adathalmazában. A 443 sor mindegyike egy-egy fajt ír le, nem egy egyedet vagy populációfelmérést. A gyanús méréseket is megvizsgálod, ahelyett, hogy feltételeznéd, hogy egy előkészített adathalmaz hibátlan.

## [Lecke előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## A szárnyfesztávolság megfigyelése a Matplotlib segítségével

Különféle egyszerű és összetett ábrák és diagramok készítésére kiváló könyvtár a [Matplotlib](https://matplotlib.org/stable/index.html). Általánosságban az adatok ilyen könyvtárakkal történő ábrázolásának folyamata magában foglalja azoknak az adatkeretbeli részeknek a meghatározását, amelyekkel dolgozni szeretnél, a szükséges átalakítások elvégzését, az x- és y-tengely értékeinek megadását, az ábratípus kiválasztását, majd az ábra megjelenítését. A Matplotlib számos vizualizációt kínál, de ebben a leckében összpontosítsunk azokra, amelyek a legalkalmasabbak a mennyiségek ábrázolására: a vonaldiagramokra, a pontdiagramokra és az oszlopdiagramokra.

> ✅ Válaszd az adataid szerkezetéhez és a közvetíteni kívánt történethez leginkább illő diagramot. 
>
> - Időbeli trendek elemzéséhez: vonaldiagram
> - Kategóriák értékeinek összehasonlításához: sáv- vagy oszlopdiagram
> - Annak bemutatásához, hogyan viszonyulnak a részek az egészhez: kördiagram
> - Számszerű eloszlás ábrázolásához: hisztogram vagy dobozdiagram
> - Két mérés közötti kapcsolat bemutatásához: pontdiagram

Ha van egy adathalmazod, és szeretnéd kideríteni, mennyi van benne egy adott elemből, az egyik első feladatod az értékek megvizsgálása lesz. 

✅ Nagyon jó „puskalapok” érhetők el a Matplotlibhez [itt](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Vonaldiagram készítése a madarak szárnyfesztávolság-értékeiről

Nyisd meg a `notebook.ipynb` fájlt a lecke mappájának gyökerében, és adj hozzá egy cellát.

> Megjegyzés: az adatok a repó gyökerében, a `/data` mappában találhatók.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Ezek az adatok szövegek és számok keverékéből állnak:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Ábrázoljuk a maximális szárnyfesztávolság-értékeket. Ez az első vonal az adathalmaz sorait azok sorrendjében köti össze, nem időrendben: az összekötő szakaszok csak az ábrázolást szemléltetik, nem bizonyítanak trendet. A hosszúságokat és a szárnyfesztávolságokat centiméterben (cm)kezeljük, a testtömeget pedig grammban (g), a gyanús értékeket pedig alább megvizsgáljuk.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Maximális szárnyfesztávolság](../../../../translated_images/hu/max-wingspan-02.e79fd847b2640b89.webp)

Mit veszel észre rögtön? Úgy tűnik, van legalább egy kiugró érték – ez igazán nagy szárnyfesztávolság! A 2300 centiméteres szárnyfesztávolság 23 méternek felel meg – pterodaktiluszok kószálnak Minnesotában? Nézzünk utána.

Az Excelben rendezheted a méréseket, hogy megtaláld ezeket a szokatlan értékeket. Itt folytasd a vizsgálatukat közvetlenül az ábrán; ne javítsd ki őket a forrás és a mértékegységek ellenőrzése nélkül.

Adj címkéket az x-tengelyhez, hogy látható legyen, milyen madarakról van szó:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![szárnyfesztávolság címkékkel](../../../../translated_images/hu/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Még 45 fokos elforgatás mellett is túl sok címke van ahhoz, hogy el lehessen olvasni őket. Próbáljunk más megoldást: csak a kiugró értékeket címkézzük, és az ábrán belül helyezzük el a címkéket. A címkézés megkönnyítésére használhatsz pontdiagramot:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

Mi történik itt? A `tick_params` használatával elrejtetted az alsó címkéket, majd ciklust hoztál létre a madarakat tartalmazó adathalmazodon. Az ábrát apró, kék körökkel jelenítetted meg a `bo`használatával, majd ellenőrizted, hogy van-e olyan madár, amelynek maximális szárnyfesztávolsága meghaladja az 500-at, és ha igen, a pont mellé írtad a címkéjét. A címkéket kissé eltolva helyezted el az y-tengely mentén (`y * (1 - 0.05)`) és a madár nevét használtad címkeként.

Mire jutottál?

![kiugró értékek](../../../../translated_images/hu/labeled-wingspan-02.6110e2d2401cd523.webp)

## Szűrd az adataidat

A Bald eagle és a Prairie falcon feljegyzett szárnyfesztávolsága szokatlanul nagy. A **kiugró érték** olyan érték, amely messze esik a többi értéktől; oka lehet az eltérő mértékegység, a rögzítési hiba vagy egy valódi megfigyelés. Az ábra önmagában nem árulja el, melyikről van szó. Összehasonlításképpen készíts egy ábrát, amelyből ideiglenesen kihagyod ezt a két fajt:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Ez az ábra ideiglenesen kihagy két gyanús szárnyfesztávolságot; az adathalmazt nem módosítja `birds`. A mérések javítása előtt ellenőrizd a mértékegységeket a forrásban. A darabszámokhoz és a hosszúságokhoz tartsd meg az összes madarat, mert ezek nem függnek a szárnyfesztávolságtól.

![szárnyfesztávolságok pontdiagramja](../../../../translated_images/hu/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Most, hogy a megmaradt szárnyfesztávolságok könnyebben összehasonlíthatók, térj vissza a teljes adathalmazhoz, és vizsgálj meg más kérdéseket is.

Bár a vonal- és pontdiagramok megjeleníthetik az adatértékekre és azok eloszlására vonatkozó információkat, az adathalmazban rejlő mennyiségekre szeretnénk összpontosítani. A mennyiségekkel kapcsolatos alábbi kérdések megválaszolásához készíthetsz vizualizációkat:

> - Hány felsorolt faj tartozik az egyes madárkategóriákba?
> - Hány felsorolt fajnak van az egyes feljegyzett természetvédelmi státusza?
> - Hány felsorolt faj tartozik az egyes nemzetségekbe vagy rendekbe (a biológiai rendszertan csoportjai közül)?

## Oszlopdiagramok felfedezése

Az oszlopdiagramok hasznosak, ha adatcsoportokat kell bemutatnod. Fedezzük fel az adathalmazban szereplő madárkategóriákat, és nézzük meg, melyik a leggyakoribb darabszám szerint.

Készíts egy alapvető oszlopdiagramot a notebookfájlban.

✅ A kategóriák darabszámához használd mind a 443 faj rekordját. Egy gyanús szárnyfesztávolság nem teszi érvénytelenné a faj kategóriáját.

Válassz egy egyértelmű mértékegységű mennyiséget. Számold meg az egyes kategóriák fajait ahelyett, hogy egymásra halmoznád a hosszúságokat és a tömegeket, amelyek nem adhatók össze értelmesen:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Sok kategórianév zsúfolja össze a vízszintes tengelyt. Fordítsd el az oszlopokat vízszintesre, hogy a címkék könnyebben olvashatók legyenek, a darabszámok módosítása nélkül.

✅ Figyeld meg, hogy az adatok kezelésére a Pandast használod, a diagramkészítést pedig a Matplotlibre bízod.

Mivel sok kategória van, helyezd a címkéiket a függőleges tengelyre, és használj vízszintes oszlopokat:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![kategória és hosszúság](../../../../translated_images/hu/category-counts-02.0b9a0a4de42275ae.webp)

A Ducks/Geese/Waterfowl kategóriában van a legtöbb felsorolt faj: 45. Ez nem jelenti azt, hogy Minnesotában ebben él a legtöbb egyed; az adathalmaz nem mér egyedszámot. A kategóriák darabszámait táblázatként is tedd a diagram mellé, hogy az olvasók a kép alapján való becslés helyett pontos értékeket is láthassanak.

✅ Próbálj ki másféle darabszámokat is ezen az adathalmazon. Meglep valami?

## Adatok összehasonlítása

Új tengelyek létrehozásával különféle csoportosított adatokat hasonlíthatsz össze. Próbáld meg egy madár MaxLength értékét a kategóriája alapján összehasonlítani:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![adatok összehasonlítása](../../../../translated_images/hu/category-length-02.7304bf519375c980.webp)

Hasonlítsd össze az értékeket azzal, amit ezekről a madarakról vársz, de az eredmény elfogadása előtt ellenőrizd a táblázatot. Egy hihetőnek tűnő diagram nem bizonyítja, hogy az alapjául szolgáló mérések helyesek.

A bar diagramok érdekesebb vizualizációit úgy készítheted el, hogy adatokat helyezel egymásra. Helyezzük egymásra egy adott madárkategória minimális és maximális hosszúságát:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Minden kategóriához tartozik egy oszlop a legnagyobb maximális értékhez, és egy másik a legkisebb minimális értékhez. Ezek a szélsőértékek különböző fajoktól származhatnak, ezért a különbség nem egy adott madár növekedési tartománya. A régebbi képek a korábbi változatokat mutatják; használd az aktuális kódban megadott összesítést és jelmagyarázatot.

![egymásra helyezett értékek](../../../../translated_images/hu/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Kihívás

Ez a madáradatkészlet rengeteg információt kínál egy adott ökoszisztéma különböző madártípusairól. Keress az interneten további madarakkal kapcsolatos adathalmazokat. Gyakorold a madarakról szóló diagramok készítését, és fedezz fel olyan tényeket, amelyekre korábban nem gondoltál.

## [Lecke utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Ismétlés és önálló tanulás

Ez az első lecke bemutatta, hogyan használhatod a Matplotlibet mennyiségek ábrázolására. Nézz utána, milyen más módokon dolgozhatsz adathalmazokkal vizualizációs célból. [Plotly](https://github.com/plotly/plotly.py) egy olyan eszköz, amellyel ezekben a leckékben nem foglalkozunk, ezért nézd meg, mire képes.

## Feladat

[Vonalak, pontok és oszlopok](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->