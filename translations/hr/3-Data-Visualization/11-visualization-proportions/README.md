# Vizualizacija omjera

|![ Sketchnote izradio [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hr/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Vizualizacija omjera – _Sketchnote izradio [@nitya](https://twitter.com/nitya)_ |

U ovoj lekciji vizualizirat ćete **omjere**: broj kategorija podijeljen ukupnim brojem opažanja. Skup podataka o gljivama Agaricus/Lepiota sadrži 8.124 hipotetska uzorka s 23 stupca. Broj redaka nije broj različitih vrsta niti procjena njihove zastupljenosti u prirodi.

Ovi su uzorci namijenjeni učenju analize podataka, a ne donošenju odluke o tome je li neka stvarna gljiva sigurna za jelo. Usporedit ćete tri načina prikazivanja dijelova cjeline:

- Tortni grafikoni 🥧
- Prstenasti grafikoni 🍩
- Waffle grafikoni 🧇

> 💡 U primjerima s Matplotlibom i PyWaffleom u ovoj lekciji istražite skup podataka o gljivama. Microsoftovo spremište [Charticulator](https://github.com/microsoft/charticulator) je arhivirano; njegovi povijesni vodiči nisu obvezan ni održavan put učenja.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Upoznajte svoje gljive 🍄

Gljive su vrlo zanimljive. Uvezimo skup podataka kako bismo ga proučili:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Ispisuje se tablica s izvrsnim podacima za analizu:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Otrovna | Ispupčena    | Glatka      | Smeđa     | S modricama | Oštrog mirisa | Slobodne            | Zbijene        | Uske    | Crna      | Šireća   | Jednaka      | Glatka                   | Glatka                   | Bijela                  | Bijela                  | Djelomična   | Bijela      | Jedan         | Viseći   | Crna             | Raspršena  | Urbana   |
| Jestiva    | Ispupčena    | Glatka      | Žuta    | S modricama | Mirisa badema  | Slobodne            | Zbijene        | Široke     | Crna      | Šireća   | Batina       | Glatka                   | Glatka                   | Bijela                  | Bijela                  | Djelomična   | Bijela      | Jedan         | Viseći   | Smeđa             | Brojne   | Trave |
| Jestiva    | Zvonasta      | Glatka      | Bijela     | S modricama | Mirisa anisa   | Slobodne            | Zbijene        | Široke     | Smeđa      | Šireća   | Batina       | Glatka                   | Glatka                   | Bijela                  | Bijela                  | Djelomična   | Bijela      | Jedan         | Viseći   | Smeđa             | Brojne   | Livade |
| Otrovna | Ispupčena    | Ljuskava       | Bijela     | S modricama | Oštrog mirisa | Slobodne            | Zbijene        | Uske    | Smeđa      | Šireća   | Jednaka      | Glatka                   | Glatka                   | Bijela                  | Bijela                  | Djelomična   | Bijela      | Jedan         | Viseći   | Crna             | Raspršena  | Urbana   |

Stupci opisuju kategorije tekstom. Da biste prikazali omjere, prebrojite retke u svakoj kategoriji; nazivima kategorija ne morate dodjeljivati proizvoljne brojeve. U nastavnom okruženju kolegija s pandasom 2.3 ti tekstualni stupci koriste `object` dtype (vrstu podataka):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Rezultat je:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Novije verzije pandasa umjesto toga mogu zaključiti da je riječ o namjenskom tipu string, pa se gornji popis može razlikovati. Sljedeća neobavezna pretvorba mijenja otkrivene tekstualne stupce u pandasov `category` dtype; koraci brojanja funkcioniraju i s tekstualnim i s kategoričkim stupcima.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` novi je sažetak grupiran prema klasi jestivih/i otrovnih gljiva; izvorni reci u `mushrooms` ostaju dostupni. `count()` broji neprazne vrijednosti u svakom stupcu. Ovdje se ti brojevi podudaraju jer stupci korišteni za ove grafikone nemaju nedostajućih vrijednosti.


| Klasa | Broj uzoraka | Udio od 8.124 uzorka |
| --- | ---: | ---: |
| Jestiva | 4,208 | 51.8% |
| Otrovna | 3,916 | 48.2% |

Ova sažeta tablica prikazuje brojanja korištena u nastavku. Izvorni stupac `population` sadrži oznake kategorija kao što je „Raspršena”; `edibleclass['population']` sadrži **broj nepraznih vrijednosti**, a ne izmjerenu populaciju gljiva.

Ako oznake kategorija za klasu izradite redoslijedom prikazanim u ovoj tablici, možete napraviti tortni grafikon:

## Tortni grafikoni!

Tortni **grafikon** dijeli krug na isječke razmjerne broju vrijednosti. Koristite kategorije koje se međusobno isključuju i zajedno čine navedenu cjelinu. Uz grafikon prikažite tablicu s brojevima kako čitatelji ne bi morali procjenjivati vrijednosti prema kutovima isječaka.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Voilà, tortni grafikon koji prikazuje omjere u ovim podacima za ove dvije klase gljiva. Posebno je važno ispravno poredati oznake, stoga svakako provjerite redoslijed kojim je izrađen niz oznaka!

![tortni grafikon](../../../../translated_images/hr/pie1-wb.e201f2fcc3354131.webp)

## Prstenasti grafikoni!

Nešto vizualno zanimljivija vrsta tortnog grafikona jest prstenasti grafikon, koji ima rupu u sredini. Pogledajmo svoje podatke na ovaj način.

Pogledajte različita staništa na kojima rastu gljive:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Ovdje grupirate podatke prema staništu. Navedeno ih je 7, pa ih upotrijebite kao oznake za prstenasti grafikon:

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

![prstenasti grafikon](../../../../translated_images/hr/donut-wb.be3c12a22712302b.webp)

Ovaj kod dodaje bijeli krug preko središta tortnog grafikona. Promijenite `0.40` da biste prilagodili polumjer rupe, a ne omjere u podacima. Za sedam kategorija vodoravni stupčasti grafikon s oznakama često je lakše usporediti nego isječke.

Prstenaste grafikone možete prilagoditi na više načina, primjerice promijeniti oznake. Oznake se mogu posebno istaknuti radi čitljivosti. Saznajte više u [dokumentaciji](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Sada kada znate grupirati podatke i prikazati ih tortnim ili prstenastim grafikonom, možete istražiti i druge vrste grafikona. Isprobajte waffle grafikon, još jedan način istraživanja količina.

## Waffle grafikoni!

Waffle grafikon prikazuje omjere kao mrežu kvadrata. Koristite [PyWaffle](https://pywaffle.readthedocs.io/) iz [zajedničkog okruženja kolegija](../../INSTALLATION.md); pripremite ga prije otvaranja bilježnice umjesto da instalirate pakete u ćelijama za analizu.

Odaberite dio podataka za grupiranje:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Izradite waffle grafikon tako da napravite oznake, a zatim grupirate podatke:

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

Svaka od 1.000 pločica predstavlja približno 0,1 % opažanja. Zaokruživanje točnih kvota prema dolje i dodjeljivanje preostalih pločica najvećim decimalnim ostatcima daje ukupno točno 1.000 pločica; udio svake kategorije razlikuje se od točnog udjela za manje od jedne pločice. Oznake i boje slijede isti indeks kategorije pa se ne mogu neprimjetno razići. Ovi hipotetski uzorci služe za analizu, a ne kao smjernice o jestivosti gljiva.

![waffle grafikon](../../../../translated_images/hr/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle podržava i ikone iz uključenih resursa Font Awesome; dostupne ikone ovise o instaliranoj verziji. Ako isprobate ikone, neka im veličina bude dosljedna te tekstom navedite brojeve ili postotke umjesto da se oslanjate samo na boju.

Vježbali ste tri načina prikazivanja dijelova cjeline. Prije odabira provjerite preklapaju li se kategorije i zbrajaju li se njihovi brojevi do navedene ukupne vrijednosti. Neka točni brojevi budu dostupni, a za precizne usporedbe koristite stupčasti grafikon umjesto prikaza dijelova cjeline.

## 🚀 Izazov

Pomoću Matplotliba usporedite iste brojeve kategorija tortnim i stupčastim grafikonom. Uskladite oznake kategorija i boje te objasnite kojim je grafikonom lakše usporediti male razlike.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Ponavljanje i samostalno učenje

Ponekad nije očito kada koristiti tortni, prstenasti ili waffle grafikon. Pročitajte ove članke o toj temi:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Istražite i pronađite dodatne informacije koje će vam pomoći pri ovoj nezgodnoj odluci.

## Zadatak

[Isprobajte u Excelu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->