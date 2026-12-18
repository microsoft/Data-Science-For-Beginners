# Az arányok szemléltetése

|![ Vázlat: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hu/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Az arányok szemléltetése – _Vázlat: [@nitya](https://twitter.com/nitya)_ |

Ebben a leckében az alábbiakat fogja szemléltetni: **az arányokat**: a kategóriák elemszámát elosztva a megfigyelések teljes számával. Az Agaricus/Lepiota gombaadatkészlet 8124 hipotetikus mintát tartalmaz, 23 oszloppal. A sorok száma nem az egyedi fajok számát vagy természetbeli gyakoriságuk becslését mutatja.

Ezek a minták adatelemzés tanulására szolgálnak, nem pedig annak eldöntésére, hogy egy valódi gomba biztonságosan fogyasztható-e. Három módszert hasonlít össze az egész részeinek megjelenítésére:

- Kördiagramok 🥧
- Gyűrűdiagramok 🍩
- Waffle-diagramok 🧇

> 💡 A lecke Matplotlib- és PyWaffle-példáival vizsgálja meg a gombaadatkészletet. A Microsoft [Charticulator-tárháza](https://github.com/microsoft/charticulator) archivált; a hozzá kapcsolódó korábbi oktatóanyagok nem szükségesek, és nem is karbantartott tananyagok.

## [Lecke előtti kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Ismerkedés a gombákkal 🍄

A gombák nagyon érdekesek. Importáljunk egy adatkészletet a tanulmányozásukhoz:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Az eredményül kapott táblázat remekül használható adatokat tartalmaz az elemzéshez:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

Az oszlopok szöveggel írják le a kategóriákat. Az arányok ábrázolásához számolja meg a sorokat az egyes kategóriákban; nem kell önkényes számokat rendelnie a kategórianevekhez. A tananyag pandas 2.3-as környezetében ezek a szöveges oszlopok ezt a típust használják: `object` dtype (adattípus):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Az eredmény:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Az újabb pandas-verziók ehelyett dedikált sztringtípust is felismerhetnek, ezért a fenti lista eltérhet. A következő opcionális átalakítás a felismert szöveges oszlopok típusát erre módosítja: `category` dtype; a számlálási lépések szöveges és kategóriatípusú oszlopokkal is működnek.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` egy új, ehető/és mérgező osztály szerint csoportosított összesítés; az eredeti sorok a `mushrooms` továbbra is rendelkezésre állnak. `count()` az egyes oszlopok hiányzó értékeket nem tartalmazó bejegyzéseit számolja meg. Itt ezek a számok megegyeznek, mert a diagramokhoz használt oszlopokban nincs hiányzó érték.


| Osztály | Minták száma | Arány a 8124 mintából |
| --- | ---: | ---: |
| Ehető | 4,208 | 51.8% |
| Mérgező | 3,916 | 48.2% |

Ez a tömör táblázat az alábbiakban használt darabszámokat foglalja össze. A forrás `population` oszlopa olyan kategóriacímkéket tartalmaz, mint a „Scattered”; a `edibleclass['population']` azt tartalmazza, hogy hány **nem hiányzó bejegyzés van**, nem pedig egy mért gombapopulációt.

Ha a táblázatban megadott sorrendben hozza létre az osztálykategóriák címkéit, kördiagramot készíthet:

## Kördiagramok!

A **kördiagram** a darabszámokkal arányos körcikkekre osztja a kört. Olyan kategóriákat használjon, amelyek kölcsönösen kizárják egymást, és együtt kiadják a megadott egészet. A diagram mellé tegyen egy darabszámokat tartalmazó táblázatot is, hogy az olvasóknak ne kelljen a körcikkek szögéből megbecsülniük az értékeket.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Íme, egy kördiagram, amely a gombák két osztálya szerinti arányokat mutatja. Különösen fontos, hogy a címkék sorrendje helyes legyen, ezért ellenőrizze, milyen sorrendben épül fel a címketömb.!

![kördiagram](../../../../translated_images/hu/pie1-wb.e201f2fcc3354131.webp)

## Gyűrűdiagramok!

A gyűrűdiagram egy kissé látványosabb kördiagram: középen lyuk van. Nézzük meg az adatainkat ezzel a módszerrel.

Tekintsük át a gombák különböző élőhelyeit:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Itt az adatokat élőhely szerint csoportosítja. Hét élőhely szerepel, ezért ezeket használja a gyűrűdiagram címkéiként:

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![gyűrűdiagram](../../../../translated_images/hu/donut-wb.be3c12a22712302b.webp)

Ez a kód egy fehér kört rajzol a kördiagram közepére. A(z) `0.40` értékének módosításával a lyuk méretét állíthatja, az arányokat nem. Hét kategória esetén gyakran könnyebben összehasonlíthatók egy feliratozott vízszintes oszlopdiagram adatai, mint a körcikkeké.

A gyűrűdiagramok többféleképpen módosíthatók, például a címkék is kiemelhetők az olvashatóság javítására. További információt a [dokumentációban](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Most, hogy tudja, hogyan csoportosíthatja az adatokat, majd jelenítheti meg őket kör- vagy gyűrűdiagramon, más diagramtípusokat is felfedezhet. Próbáljon ki egy waffle-diagramot, amely más módon mutatja be a mennyiségeket.

## Waffle-diagramok!

A „waffle”-diagram négyzetrácsként jeleníti meg az arányokat. Használja a [PyWaffle-t](https://pywaffle.readthedocs.io/) a [közös tanulási környezetből](../../INSTALLATION.md); a notebook megnyitása előtt készítse elő, ne pedig az elemzést végző cellákban telepítse a csomagokat.

Válassza ki az adatok egy szegmensét a csoportosításhoz:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

A címkék létrehozásával, majd az adatok csoportosításával készítsen waffle-diagramot:

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

Az 1000 csempe mindegyike a megfigyelések körülbelül 0,1%-át jelöli. A pontos kvóták lefelé kerekítése, majd a fennmaradó csempék hozzárendelése a legnagyobb törtrészekhez biztosítja, hogy az összeg pontosan 1000 legyen; az egyes kategóriák eltérése a pontos arányuktól kisebb egy csempénél. A címkék és a színek ugyanazt a kategóriaindexet követik, így nem csúszhatnak szét észrevétlenül. Ezek a hipotetikus minták elemzési célokat szolgálnak, és semmiképpen sem adnak útmutatást a gombák fogyaszthatóságáról.

![waffle-diagram](../../../../translated_images/hu/waffle.5455dbae4ccf17d5.webp)

✅ A PyWaffle a csomagban található Font Awesome-erőforrások ikonjait is támogatja; az elérhető ikonok a telepített verziótól függenek. Ha ikonokat használ, tartsa egységesen a méretüket, és szövegesen is adja meg a darabszámokat vagy százalékokat, ne csak a színekre hagyatkozzon.

Három módszert próbált ki az egész részeinek megjelenítésére. A választás előtt ellenőrizze, hogy a kategóriák nem fedik át egymást, és a darabszámaik összege megegyezik-e a megadott végösszeggel. Tegye elérhetővé a pontos darabszámokat is, és ha a pontos összehasonlítás fontosabb, mint az egészhez viszonyított arányok bemutatása, használjon oszlopdiagramot.

## 🚀 Kihívás

Matplotlib segítségével hasonlítsa össze ugyanazoknak a kategóriáknak a darabszámát egy kördiagramon és egy oszlopdiagramon. A kategóriacímkék és a színek legyenek következetesek, és magyarázza el, melyik diagramon könnyebb összehasonlítani a kis eltéréseket.

## [Lecke utáni kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Ismétlés és önálló tanulás

Nem mindig egyértelmű, mikor érdemes kör-, gyűrű- vagy waffle-diagramot használni. Olvasson el néhány cikket a témáról:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Keressen további információkat erről a nehéz döntésről.

## Feladat

[Próbálja ki Excelben](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->