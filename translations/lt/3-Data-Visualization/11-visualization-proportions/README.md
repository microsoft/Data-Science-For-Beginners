# Proporcijų vaizdavimas

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/lt/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Proporcijų vaizdavimas – _Sketchnote autorė [@nitya](https://twitter.com/nitya)_ |

Šioje pamokoje vaizduosite **proporcijas**: kategorijų skaičių, padalytą iš bendro stebėjimų skaičiaus. Agaricus/Lepiota grybų duomenų rinkinyje yra 8 124 hipotetiniai mėginiai ir 23 stulpeliai. Eilučių skaičius nereiškia skirtingų rūšių skaičiaus ir nėra jų gausos gamtoje įvertis.

Šie mėginiai skirti duomenų analizei mokytis, o ne spręsti, ar tikrą grybą saugu valgyti. Palyginsite tris būdus, kaip pavaizduoti visumos dalis:

- Skritulinės diagramos 🥧
- Žiedinės diagramos 🍩
- Vaflinės diagramos 🧇

> 💡 Naudokite šios pamokos Matplotlib ir PyWaffle pavyzdžius grybų duomenų rinkiniui tyrinėti. „Microsoft“ [Charticulator saugykla](https://github.com/microsoft/charticulator) yra archyvuota; jos istorinės mokymo priemonės nėra būtina ar prižiūrima mokymosi kelio dalis.

## [Testas prieš pamoką](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Susipažinkite su grybais 🍄

Grybai labai įdomūs. Importuokime duomenų rinkinį ir jį išnagrinėkime:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Išvedama lentelė su puikiais analizės duomenimis:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

Stulpeliai aprašo kategorijas tekstu. Norėdami nubraižyti proporcijas, suskaičiuokite kiekvienos kategorijos eilutes; kategorijų pavadinimams nereikia priskirti savavališkų skaičių. Kurso mokomojoje pandas 2.3 aplinkoje šiuose tekstiniuose stulpeliuose naudojamas `object` dtype (duomenų tipas):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Rezultatas:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Naujesnės pandas versijos gali nustatyti specialų string duomenų tipą, todėl aukščiau pateiktas sąrašas gali skirtis. Toliau pateikta pasirenkama konversija pakeičia aptiktų tekstinių stulpelių tipą į pandas `category` dtype; skaičiavimo veiksmai tinka ir tekstiniams, ir kategoriniams stulpeliams.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` yra nauja sugrupuota suvestinė pagal valgomumo/ir nuodingumo klases; pradinės `mushrooms` eilutės lieka pasiekiamos. `count()` kiekviename stulpelyje suskaičiuoja netrūkstamus įrašus. Šiuo atveju skaičiai sutampa, nes diagramoms naudojamuose stulpeliuose nėra trūkstamų įrašų.


| Klasė | Mėginių skaičius | Dalis iš 8 124 mėginių |
| --- | ---: | ---: |
| Valgomi | 4,208 | 51.8% |
| Nuodingi | 3,916 | 48.2% |

Šioje kompaktiškoje lentelėje apibendrinami toliau naudojami skaičiai. Pradiniame `population` stulpelyje yra kategorijų žymos, pavyzdžiui, „Scattered“; `edibleclass['population']` pateikiamas **netrūkstamų įrašų skaičius**, o ne išmatuota grybų populiacija.

Jei kurdami klasių kategorijų žymas laikysitės šioje lentelėje pateiktos tvarkos, galėsite sudaryti skritulinę diagramą:

## Skritulinės diagramos!

Skritulinė **diagrama** apskritimą padalija į dalis, proporcingas skaičiams. Naudokite kategorijas, kurios viena kitos nedengia ir kartu sudaro nurodytą visumą. Šalia diagramos pateikite skaičių lentelę, kad skaitytojams nereikėtų vertinti reikšmių pagal skritulio dalių kampus.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Štai skritulinė diagrama, kurioje pavaizduotos šių duomenų proporcijos pagal dvi grybų klases. Čia ypač svarbu teisingai nustatyti žymų tvarką, todėl būtinai patikrinkite, kokia tvarka sudaromas žymų masyvas!

![skritulinė diagrama](../../../../translated_images/lt/pie1-wb.e201f2fcc3354131.webp)

## Žiedinės diagramos!

Žiedinė diagrama – kiek įdomiau atrodanti skritulinė diagrama su skyle viduryje. Pažvelkime į savo duomenis šiuo būdu.

Pažvelkite į įvairias grybų augavietes:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Čia grupuojate duomenis pagal augavietę. Išvardytos 7 augavietės, tad naudokite jas kaip žiedinės diagramos žymas:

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

![žiedinė diagrama](../../../../translated_images/lt/donut-wb.be3c12a22712302b.webp)

Šis kodas skritulinės diagramos centre uždeda baltą apskritimą. Pakeiskite `0.40` norėdami koreguoti skylės spindulį, o ne pagrindines proporcijas. Kai kategorijų yra septynios, horizontali stulpelinė diagrama su žymomis dažnai leidžia jas palyginti lengviau nei skritulio dalys.

Žiedines diagramas galima įvairiai pritaikyti keičiant žymas. Ypač žymas galima paryškinti, kad jas būtų lengviau perskaityti. Daugiau informacijos rasite [dokumentacijoje](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Dabar jau žinote, kaip grupuoti duomenis ir vaizduoti juos skritulinėje arba žiedinėje diagramoje. Galite išbandyti ir kitų tipų diagramas. Pabandykite vaflinę diagramą – tai tiesiog kitoks kiekio vaizdavimo būdas.

## Vaflinės diagramos!

Vaflinėje diagramoje proporcijos vaizduojamos kvadratėlių tinkleliu. Naudokite [PyWaffle](https://pywaffle.readthedocs.io/) iš [bendros kurso aplinkos](../../INSTALLATION.md); paruoškite ją prieš atidarydami bloknotą, o ne diekite paketus analizės langeliuose.

Pasirinkite duomenų dalį, kurią norite sugrupuoti:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Sukurkite vaflinę diagramą: nurodykite žymas, tada sugrupuokite duomenis:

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

Kiekviena iš 1 000 plytelių atitinka maždaug 0,1 % stebėjimų. Suapvalinus tikslias kvotas žemyn ir likusias plyteles priskyrus didžiausioms trupmeninėms liekanoms, bendras skaičius išlieka lygiai 1 000; kiekvienos kategorijos plytelių skaičius nuo tikslios jos dalies skiriasi mažiau nei viena plytele. Žymos ir spalvos atitinka tą patį kategorijos indeksą, todėl jų atitikimas negali nepastebimai pakisti. Šie hipotetiniai mėginiai skirti analizei, o ne patarimams apie grybų valgomumą.

![vaflinė diagrama](../../../../translated_images/lt/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle taip pat palaiko piktogramas iš kartu pateikiamų Font Awesome išteklių; galimos piktogramos priklauso nuo įdiegtos versijos. Jei išbandysite piktogramas, išlaikykite vienodą jų dydį ir šalia pateikite skaičius arba procentus, o ne pasikliaukite vien spalvomis.

Išbandėte tris būdus visumos dalims pavaizduoti. Prieš rinkdamiesi vieną iš jų, patikrinkite, ar kategorijos nesutampa ir ar jų skaičiai sudaro nurodytą bendrą sumą. Pateikite tikslius skaičius, o kai svarbiau tiksliai palyginti reikšmes, rinkitės stulpelinę diagramą, o ne visumos dalių vaizdą.

## 🚀 Iššūkis

Naudodami Matplotlib palyginkite tuos pačius kategorijų skaičius skritulinėje ir stulpelinėje diagramose. Išlaikykite vienodas kategorijų žymas ir spalvas bei paaiškinkite, kurioje diagramoje lengviau palyginti nedidelius skirtumus.

## [Testas po pamokos](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Apžvalga ir savarankiškas mokymasis

Kartais neaišku, kada rinktis skritulinę, žiedinę ar vaflinę diagramą. Štai keletas straipsnių šia tema:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Pasidomėkite ir raskite daugiau informacijos apie šį sudėtingą pasirinkimą.

## Užduotis

[Išbandykite programoje „Excel“](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->