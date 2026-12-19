# Vizualizarea proporțiilor

|![ Sketchnote de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ro/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Vizualizarea proporțiilor - _Sketchnote de [@nitya](https://twitter.com/nitya)_ |

În această lecție, vei vizualiza **proporțiile**: numărul de observații din fiecare categorie împărțit la numărul total de observații. Setul de date despre ciupercile Agaricus/Lepiota conține 8.124 de eșantioane ipotetice cu 23 de coloane. Numărul de rânduri nu reprezintă numărul de specii distincte și nici o estimare a abundenței lor în natură.

Aceste eșantioane sunt destinate învățării analizei datelor, nu pentru a decide dacă o ciupercă reală este sigură pentru consum. Vei compara trei moduri de a afișa părțile unui întreg:

- Diagrame circulare 🥧
- Diagrame inelare 🍩
- Diagrame waffle 🧇

> 💡 Folosește exemplele Matplotlib și PyWaffle din această lecție pentru a explora setul de date despre ciuperci. Depozitul Microsoft [Depozitul Charticulator](https://github.com/microsoft/charticulator) este arhivat; tutorialele sale istorice nu fac parte dintr-un parcurs de învățare obligatoriu sau întreținut.

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Să-ți cunoaștem ciupercile 🍄

Ciupercile sunt foarte interesante. Să importăm un set de date pentru a le studia:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Este afișat un tabel cu date excelente pentru analiză:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

Coloanele descriu categorii folosind text. Pentru a reprezenta proporțiile grafic, numără rândurile din fiecare categorie; nu trebuie să atribui numere arbitrare numelor categoriilor. În configurația didactică pandas 2.3 folosită în curs, aceste coloane text utilizează tipul `object` dtype (tip de date):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Rezultatul este:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Versiunile mai noi de pandas pot deduce în schimb un tip string dedicat, așa că lista de mai sus poate fi diferită. Conversia opțională de mai jos schimbă coloanele text detectate în tipul pandas `category` ; pașii de numărare funcționează atât cu coloane text, cât și cu coloane categoriale.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` este un nou rezumat grupat după clasa comestibilă/sau otrăvitoare; rândurile originale din `mushrooms` rămân disponibile. `count()` numără valorile nenule din fiecare coloană. Aici, aceste numărători coincid, deoarece coloanele folosite pentru aceste grafice nu au valori lipsă.


| Clasă | Număr de eșantioane | Proporția din 8.124 de eșantioane |
| --- | ---: | ---: |
| Comestibilă | 4,208 | 51.8% |
| Otrăvitoare | 3,916 | 48.2% |

Acest tabel compact rezumă numărătorile folosite mai jos. Coloana sursă `population` conține etichete de categorie precum „Scattered”; `edibleclass['population']` conține **numărul valorilor nenule**, nu o populație de ciuperci măsurată.

Dacă folosești ordinea prezentată în acest tabel pentru a crea etichetele categoriilor clasei, poți realiza o diagramă circulară:

## Diagrama circulară!

O **diagramă circulară** împarte un cerc în sectoare proporționale cu numărătorile. Folosește categorii care se exclud reciproc și care, împreună, formează întregul specificat. Păstrează un tabel cu numărătorile lângă diagramă, astfel încât cititorii să nu fie nevoiți să estimeze valorile după unghiurile sectoarelor.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Iată o diagramă circulară care arată proporțiile datelor în funcție de aceste două clase de ciuperci. Este foarte important să stabilești corect ordinea etichetelor, mai ales aici, așa că verifică ordinea în care este construită matricea de etichete!

![diagramă circulară](../../../../translated_images/ro/pie1-wb.e201f2fcc3354131.webp)

## Diagrame inelare!

O diagramă circulară ceva mai interesantă vizual este diagrama inelară, care are o gaură în mijloc. Să analizăm datele folosind această metodă.

Aruncă o privire asupra diferitelor habitate în care cresc ciupercile:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Aici, grupezi datele după habitat. Sunt enumerate 7 habitate, așa că folosește-le drept etichete pentru diagrama inelară:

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

![diagramă inelară](../../../../translated_images/ro/donut-wb.be3c12a22712302b.webp)

Acest cod adaugă un cerc alb peste centrul diagramei circulare. Modifică `0.40` pentru a ajusta raza găurii, nu proporțiile de dedesubt. Pentru șapte categorii, o diagramă cu bare orizontale etichetate este adesea mai ușor de comparat decât sectoarele.

Diagramele inelare pot fi ajustate în mai multe moduri pentru a schimba etichetele. În special, etichetele pot fi evidențiate pentru o lizibilitate mai bună. Află mai multe în [documentație](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Acum că știi cum să grupezi datele și apoi să le afișezi într-o diagramă circulară sau inelară, poți explora și alte tipuri de diagrame. Încearcă o diagramă waffle, care este un alt mod de a explora cantitățile.

## Diagrame waffle!

O diagramă „waffle” afișează proporțiile sub forma unei grile de pătrate. Folosește [PyWaffle](https://pywaffle.readthedocs.io/) din [mediul comun al cursului](../../INSTALLATION.md); pregătește-l înainte de a deschide notebookul, în loc să instalezi pachete în celulele de analiză.

Selectează un segment al datelor pe care să-l grupezi:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Creează o diagramă waffle definind etichetele și apoi grupând datele:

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

Fiecare dintre cele 1.000 de pătrățele reprezintă aproximativ 0,1% din observații. Rotunjirea în jos a cotelor exacte și alocarea pătrățelelor rămase celor mai mari resturi fracționare asigură un total de exact 1.000; fiecare categorie diferă de proporția sa exactă cu mai puțin de un pătrățel. Etichetele și culorile folosesc același indice de categorie, astfel încât nu se pot desincroniza pe nesimțite. Aceste eșantioane ipotetice sunt destinate analizei, nu sunt un ghid pentru a determina dacă ciupercile sunt comestibile.

![diagramă waffle](../../../../translated_images/ro/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle acceptă și pictograme din resursele Font Awesome incluse; pictogramele disponibile depind de versiunea instalată. Dacă încerci pictogramele, păstrează-le dimensiunea consecventă și indică numărătorile sau procentele în text, în loc să te bazezi doar pe culoare.

Ai exersat trei moduri de a afișa părțile unui întreg. Înainte de a alege unul, verifică dacă categoriile nu se suprapun și dacă numărătorile lor însumate dau totalul specificat. Păstrează la îndemână numărătorile exacte și folosește o diagramă cu bare atunci când comparațiile precise sunt mai importante decât reprezentarea părților unui întreg.

## 🚀 Provocare

Folosește Matplotlib pentru a compara aceleași numărători de categorii într-o diagramă circulară și într-o diagramă cu bare. Păstrează consecvente etichetele și culorile categoriilor și explică în care diagramă este mai ușor să compari diferențele mici.

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Recapitulare și studiu individual

Uneori nu este evident când să folosești o diagramă circulară, inelară sau waffle. Iată câteva articole de citit pe această temă:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Caută mai multe informații despre această alegere dificilă.

## Temă

[Încearcă în Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->