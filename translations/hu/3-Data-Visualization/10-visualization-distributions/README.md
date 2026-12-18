# Eloszlások szemléltetése

|![ Vázlatrajz készítője: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Eloszlások szemléltetése – _Vázlatrajz készítője: [@nitya](https://twitter.com/nitya)_ |

Az előző leckében gyanús szárnyfesztávolság-értékeket vizsgáltál, és a madárkategóriákat hosszúságuk szerint hasonlítottad össze. Itt azt fogod megvizsgálni, hogyan oszlanak el a mérések a felsorolt fajok között. Egy gyanús értéket érdemes megvizsgálni; a kiugró érték nem feltétlenül hiba.

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## A madarak adatkészletének felfedezése

Az adatok vizsgálatának másik módja az eloszlásuk megtekintése, vagyis annak vizsgálata, hogyan rendeződnek az adatok egy tengely mentén. Például meg szeretnéd ismerni a minnesotai madarak adatkészletében a maximális szárnyfesztávolság vagy a maximális testtömeg általános eloszlását. 

Fedezzünk fel néhány tényt az adatkészletben szereplő adatok eloszlásáról. A lecke mappájának gyökérkönyvtárában található _notebook.ipynb_ fájlban importáld a Pandast, a Matplotlibet és az adataidat:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Név                         | Tudományos név         | Kategória              | Rend        | Család   | Nemzetség       | Természetvédelmi státusz | Minimális hossz | Maximális hossz | Minimális testtömeg | Maximális testtömeg | Minimális szárnyfesztávolság | Maximális szárnyfesztávolság |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Feketehasú fütyülőlúd | Dendrocygna autumnalis | Kacsák/Ludak/Vízimadarak | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Vöröses fütyülőlúd       | Dendrocygna bicolor    | Kacsák/Ludak/Vízimadarak | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Hódlúd                   | Anser caerulescens     | Kacsák/Ludak/Vízimadarak | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross-lúd                 | Anser rossii           | Kacsák/Ludak/Vízimadarak | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Nagy lilik  | Anser albifrons        | Kacsák/Ludak/Vízimadarak | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


Általánosságban gyorsan áttekintheted az adatok eloszlását pontdiagrammal, ahogy az előző leckében is tettük:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![maximális hossz rendenként](../../../../translated_images/hu/scatter-wb.9d98b0ed7f0388af.webp)

Minden pont egy faj maximális hosszát jelöli centiméterben, biológiai rend szerint csoportosítva. Ha azt szeretnéd látni, hogy egy mérési tartományba hány faj esik, használj hisztogramot.

## Hisztogramok használata

A **hisztogram** a numerikus értékeket intervallumokra osztja, amelyeket **binnek**, nevezünk, majd megszámolja az egyes intervallumokba eső megfigyeléseket. A megnevezett kategóriák oszlopdiagramjával ellentétben a vízszintes tengelye numerikus skálát követ. Itt a `kind='hist'` a maximális testtömeg hisztogramját rajzolja meg; minden sor egy fajt, nem pedig egy egyedi madarat számol.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![a teljes adatkészlet eloszlása](../../../../translated_images/hu/dist1-wb.0d0cac82e2974fbb.webp)

A felsorolt fajok többségének maximális testtömege 2000 g alatti. Próbálj 10 helyett 30 binet használni, hogy részletesebben lásd az adatokat. A binekre vonatkozó választás megváltoztatja az ábrát, de az alapul szolgáló megfigyeléseket nem:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![a teljes adatkészlet eloszlása nagyobb binszám esetén](../../../../translated_images/hu/dist2-wb.2c0a7a3499b2fbf5.webp)

A teljes eloszlás **jobbra ferde**: a legtöbb megfigyelés az alsó tartományban található, a nagyobb tömegek felé pedig hosszú farok nyúlik. A kisebb fajok vizsgálatához válassz ki egy részhalmazt, de egyértelműen írd le a szűrőt, mert az új diagram már nem az összes fajt ábrázolja.

Válaszd ki azokat a fajokat, amelyek maximális testtömege nagyobb 1 g-nál és kisebb 60 g-nál, majd használj 40 binet:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![szűrt hisztogram](../../../../translated_images/hu/dist3-wb.64b88db7f9780200.webp)

✅ A teljes eloszlás visszaállításához ábrázold a `birds['MaxBodyMass']` helyett a `filteredBirds['MaxBodyMass']`értéket. Egy oszlop kiválasztása és a sorok szűrése két külön művelet.

A hisztogram megjelenését néhány szép színnel és címkézéssel is javíthatod:

A **kétdimenziós hisztogram** két numerikus tengelyt oszt fel téglalap alakú bin-ekre. Az egyes téglalapok színe megmutatja, hány megfigyelés esik az adott tartománypárba. Hasonlítsd össze a maximális testtömeget grammban a maximális hosszal centiméterben:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

A színskála a fajok számát mutatja, nem a korreláció erősségét. Nézd meg, hol csoportosulnak a megfigyelések, majd ellenőrizd, hogy a látszólagos kapcsolat a különböző binbeállítások mellett is fennáll-e.

![2D-s ábra](../../../../translated_images/hu/2D-wb.ae22fdd33936507a.webp)

A hisztogramok alapértelmezés szerint jól használhatók numerikus adatokhoz. Mi a teendő, ha szöveges adatok szerinti eloszlásokat szeretnél megjeleníteni? 

## Az adatkészlet eloszlásainak feltárása szöveges adatokkal 

Ez az adatkészlet a madarak kategóriájáról, nemzetségéről, fajáról és családjáról, valamint természetvédelmi státuszáról is hasznos információkat tartalmaz. Vizsgáljuk meg ezt a természetvédelmi információt. Hogyan oszlanak meg a madarak természetvédelmi státusz szerint?

> ✅ Az adatkészletben több rövidítést használnak a természetvédelmi státusz leírására. Ezek a rövidítések a [IUCN Vörös Lista kategóriáiból](https://www.iucnredlist.org/)származnak; ez a szervezet nyilvántartja a fajok státuszát.
> 
> - CR: súlyosan veszélyeztetett
> - EN: veszélyeztetett
> - EX: kihalt
> - LC: nem fenyegetett
> - NT: mérsékelten fenyegetett
> - VU: sebezhető

Csoportosítsd a minimális szárnyfesztávolság numerikus értékeit természetvédelmi státusz szerint. Minden csoporthoz ugyanazokat a binhatárokat használd, hogy a darabszámok összehasonlíthatók legyenek. Itt **egymásra rakjuk** a darabszámokat: az oszlop teljes magassága az adott bin összes fajának számát jelöli. Ezzel szemben az **átfedő**, megjelenítés során az átlátszó oszlopok egymásra kerülnek, de a magasságuk nem adódik össze. Az y tengely a darabszámot mutatja, nem a szárnyfesztávolságot vagy a testtömeget.

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![szárnyfesztávolság és természetvédelmi státusz összevetése](../../../../translated_images/hu/histogram-conservation-wb.3c40450eb072c14d.webp)

A szűrt mintában 179 LC, 10 NT, 3 VU és 1 EN besorolású faj van; az EX és CR kategóriában nincs megfigyelés. A nyers darabszámok ezért főként az LC csoportot tükrözik, nem pedig azt bizonyítják, hogy a szárnyfesztávolság előre jelzi a természetvédelmi státuszt. Állítás megfogalmazása előtt hasonlítsd össze az arányokat vagy más szűréseket is. A fenti történeti ábra a közös binhatárokat használó, egymásra rakott változat előtti állapotot mutatja; az aktuális ábrán a kódban megadott címkéknek és darabszámoknak kell szerepelniük.

## Sűrűségdiagramok

A **kernel-sűrűségbecslés ((KDE))** egy numerikus eloszlás simított becslését rajzolja meg. A függőleges tengely valószínűségi sűrűséget, nem darabszámot jelöl: a normalizált görbe alatti terület 1. Ez nem függ össze a madarak állománysűrűségével, amelyhez az egységnyi területre jutó egyedek számát kellene ismerni.

A sűrűségdiagramok használatához ismerkedj meg egy új ábrázolókönyvtárral, a [Seabornnal](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

A Seaborn betöltése után próbálj ki egy egyszerű sűrűségdiagramot:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Sűrűségdiagram](../../../../translated_images/hu/density1.8801043bd4af2567.webp)

A görbe ugyanazokat a minimális szárnyfesztávolság-értékeket foglalja össze, mint a hisztogram, de a magassága nem hasonlítható össze közvetlenül egy oszlop darabszámával. Ahogy a [Seaborn dokumentációja](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) is kifejti, a simítás elrejtheti az adatok szerkezetét, vagy az érvényes határokon túlra terjedhet. A szokatlan megfigyelések okot adnak az adatok vizsgálatára, nem pedig arra, hogy automatikusan eltávolítsuk őket.

Most becsüld meg a maximális testtömeg eloszlását. Ez az eredeti megfigyelések alapján becsüli a sűrűséget; nem egy meglévő hisztogram oszlopmagasságait simítja:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![simított testtömeg-görbe](../../../../translated_images/hu/density2.8e7647257060ff54.webp)

A **sávszélesség** szabályozza a simítás mértékét. A kisebb `bw_adjust` érték több helyi változást mutat meg; a nagyobb érték jobban simít. Egyik beállítás sem pontosabb automatikusan a másiknál:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![kevésbé simított testtömeg-görbe](../../../../translated_images/hu/density3.84ae27da82f31e6b.webp)

✅ Olvass a diagramtípushoz rendelkezésre álló paraméterekről, és kísérletezz!

Hasonlítsd össze a testtömeg-eloszlásokat biológiai rend szerint. A `common_norm=False`használatakor minden csoport görbéje alatti terület 1, így az alakokat, nem pedig a csoportok méretét hasonlítod össze. Az egyes görbéket alátámasztó adatok mennyiségének bemutatásához helyezz az ábra mellé egy darabszámtáblázatot:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![testtömeg rendenként](../../../../translated_images/hu/density4.e9d6c033f15c500f.webp)

Két változót is összehasonlíthatsz. A kernel-sűrűségbecsléshez ((KDE)) elegendő számú, változatos megfigyelésre van szükség. Az összes fajt jelenítsd meg pontként, de csak azokra a csoportokra becsülj sűrűséget, amelyekben legalább öt megfigyelés van, és a kovarianciamátrixuk nem szinguláris, azaz mindkét irányban van (változatosság). Ez az oktatási célú ellenőrzés nem garantálja a statisztikai megbízhatóságot.

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![több, egymásra helyezett sűrűség](../../../../translated_images/hu/multi.56548caa9eae8d0f.webp)

A három sebezhető és az egy veszélyeztetett besorolású megfigyelés pontként továbbra is látható, nem pedig megbízhatatlan sűrűségvonalakként. Mielőtt értelmeznéd a látszólagos csoportosulást, vizsgáld meg, hogy egy nagyobb minta alátámasztaná-e.

## 🚀 Kihívás

Keress példákat arra, hogyan használnak hisztogramokat egy másik területen. Milyen mérést ábrázolnak, mit számolnak az egyes bineken belül, és hogyan befolyásolja a bin szélessége az értelmezést? Egy összetettebb diagram nem feltétlenül hasznosabb.

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Ismétlés és önálló tanulás

Ebben a leckében Matplotlibet használtál, és elkezdtél dolgozni a Seabornnal, hogy összetettebb diagramokat készíts. Nézz utána a Seaborn `kdeplot` olyan funkciójának, amely „egy vagy több dimenzió folytonos valószínűségi sűrűséggörbéjét” jeleníti meg. Olvasd el [a dokumentációt](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) a működésének megértéséhez.

## Feladat

[Alkalmazd a készségeidet](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->