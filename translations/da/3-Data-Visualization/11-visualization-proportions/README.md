# Visualisering af proportioner

|![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualisering af proportioner – _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

I denne lektion visualiserer du **proportioner**: kategoritællinger divideret med det samlede antal observationer. Agaricus/Lepiota-svampedatasættet indeholder 8.124 hypotetiske prøver med 23 kolonner. Antallet af rækker er ikke et antal forskellige arter eller et skøn over deres forekomst i naturen.

Disse prøver er til læring om dataanalyse, ikke til at afgøre, om en rigtig svamp er sikker at spise. Du sammenligner tre måder at vise dele af en helhed på:

- Cirkeldiagrammer 🥧
- Donutdiagrammer 🍩
- Vaffeldiagrammer 🧇

> 💡 Brug eksemplerne med Matplotlib og PyWaffle i denne lektion til at udforske svampedatasættet. Microsofts [Charticulator-lager](https://github.com/microsoft/charticulator) er arkiveret; de tilhørende historiske vejledninger er ikke et påkrævet eller vedligeholdt læringsforløb.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Lær dine svampe at kende 🍄

Svampe er meget interessante. Lad os importere et datasæt for at undersøge dem:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Der udskrives en tabel med nogle gode data til analyse:


| klasse     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Giftig | Hvælvet    | Glat      | Brun     | Blå mærker | Stærk lugt | Fri            | Tæt        | Smal    | Sort      | Udvidende   | Ens      | Glat                   | Glat                   | Hvid                  | Hvid                  | Delvis   | Hvid      | Én         | Hængende   | Sort             | Spredt  | Byområde   |
| Spiselig    | Hvælvet    | Glat      | Gul    | Blå mærker | Mandel  | Fri            | Tæt        | Bred     | Sort      | Udvidende   | Kølleformet       | Glat                   | Glat                   | Hvid                  | Hvid                  | Delvis   | Hvid      | Én         | Hængende   | Brun             | Talrige   | Græs |
| Spiselig    | Klokkeformet      | Glat      | Hvid     | Blå mærker | Anis   | Fri            | Tæt        | Bred     | Brun      | Udvidende   | Kølleformet       | Glat                   | Glat                   | Hvid                  | Hvid                  | Delvis   | Hvid      | Én         | Hængende   | Brun             | Talrige   | Enge |
| Giftig | Hvælvet    | Skællet       | Hvid     | Blå mærker | Stærk lugt | Fri            | Tæt        | Smal    | Brun      | Udvidende   | Ens      | Glat                   | Glat                   | Hvid                  | Hvid                  | Delvis   | Hvid      | Én         | Hængende   | Sort             | Spredt  | Byområde   |

Kolonnerne beskriver kategorier ved hjælp af tekst. For at afbilde proportioner skal du tælle rækkerne i hver kategori; du behøver ikke tildele kategorinavnene vilkårlige tal. I kursets undervisningsprofil med pandas 2.3 bruger disse tekstkolonner `object` dtype (datatypen):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Resultatet er:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Nyere versioner af pandas kan i stedet udlede en særskilt string-dtype, så listen ovenfor kan være anderledes. Den følgende valgfrie konvertering ændrer de registrerede tekstkolonner til pandas' `category` dtype; optællingstrinnene fungerer med både tekstkolonner og kategorikolonner.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` er en ny oversigt grupperet efter spiselig/og giftig klasse; de oprindelige rækker i `mushrooms` er stadig tilgængelige. `count()` tæller ikke-manglende værdier i hver kolonne. Her stemmer tællingerne overens, fordi kolonnerne, der bruges til disse diagrammer, ikke indeholder manglende værdier.


| Klasse | Antal prøver | Andel af 8.124 prøver |
| --- | ---: | ---: |
| Spiselig | 4,208 | 51.8% |
| Giftig | 3,916 | 48.2% |

Denne kompakte tabel opsummerer de tællinger, der bruges nedenfor. Kildekolonnen `population` indeholder kategorietiketter som »Spredt«; `edibleclass['population']` indeholder antallet af **ikke-manglende værdier**, og ikke en målt svampebestand.

Hvis du følger rækkefølgen i denne tabel, når du opretter dine klasseetiketter, kan du lave et cirkeldiagram:

## Cirkeldiagrammer!

Et **cirkeldiagram** opdeler en cirkel i udsnit, der er proportionale med tællingerne. Brug kategorier, der ikke overlapper, og som tilsammen udgør den angivne helhed. Hav en tabel med tællinger ved siden af diagrammet, så læserne ikke behøver at anslå værdier ud fra udsnittenes vinkler.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Voilà, et cirkeldiagram, der viser proportionerne i disse data fordelt på de to svampeklasser. Det er ret vigtigt, at etiketterne står i den rigtige rækkefølge, især her, så sørg for at kontrollere rækkefølgen, når etiket-arrayet oprettes!

![cirkeldiagram](../../../../translated_images/da/pie1-wb.e201f2fcc3354131.webp)

## Donutdiagrammer!

Et lidt mere visuelt interessant cirkeldiagram er et donutdiagram, som er et cirkeldiagram med et hul i midten. Lad os se på vores data med denne metode.

Se på de forskellige levesteder, hvor svampe vokser:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Her grupperer du dine data efter levested. Der er 7 angivet, så brug dem som etiketter til dit donutdiagram:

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

![donutdiagram](../../../../translated_images/da/donut-wb.be3c12a22712302b.webp)

Denne kode lægger en hvid cirkel over midten af cirkeldiagrammet. Skift `0.40` for at justere hullets radius, ikke de underliggende proportioner. Når der er syv kategorier, er et vandret søjlediagram med etiketter ofte lettere at sammenligne end udsnit.

Donutdiagrammer kan tilpasses på flere måder, så etiketterne ændres. Især kan etiketterne fremhæves, så de er lettere at læse. Læs mere i [dokumentationen](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Nu hvor du ved, hvordan du grupperer dine data og viser dem som et cirkel- eller donutdiagram, kan du udforske andre diagramtyper. Prøv et vaffeldiagram, som blot er en anden måde at udforske mængder på.

## Vaffeldiagrammer!

Et »vaffeldiagram« viser proportioner som et gitter af kvadrater. Brug [PyWaffle](https://pywaffle.readthedocs.io/) fra det [fælles kursusmiljø](../../INSTALLATION.md); klargør det, før du åbner notesbogen, i stedet for at installere pakker i analyseceller.

Vælg et udsnit af dine data, der skal grupperes:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Opret et vaffeldiagram ved at oprette etiketter og derefter gruppere dine data:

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

Hver af de 1.000 felter repræsenterer cirka 0,1 % af observationerne. Ved at runde de nøjagtige kvoter ned og tildele de resterende felter til de største brøkrester bliver totalen præcis 1.000; hver kategori afviger med mindre end ét felt fra sin nøjagtige andel. Etiketter og farver følger det samme kategoriindeks, så de kan ikke komme ud af trit uden videre. Disse hypotetiske prøver er til analyse og må aldrig bruges som vejledning om, hvilke svampe der kan spises.

![vaffeldiagram](../../../../translated_images/da/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle understøtter også ikoner fra de medfølgende Font Awesome-ressourcer; hvilke ikoner der er tilgængelige, afhænger af den installerede version. Hvis du prøver ikoner, skal du holde størrelsen ensartet og angive antal eller procenttal som tekst i stedet for kun at bruge farver.

Du har øvet dig i tre måder at vise dele af en helhed på. Før du vælger en, skal du kontrollere, at kategorierne ikke overlapper, og at deres tællinger tilsammen svarer til den angivne total. Sørg for, at de nøjagtige tællinger er tilgængelige, og brug et søjlediagram, når præcise sammenligninger er vigtigere end at vise dele af en helhed.

## 🚀 Udfordring

Brug Matplotlib til at sammenligne tællingerne for de samme kategorier i et cirkeldiagram og et søjlediagram. Sørg for, at kategoriers etiketter og farver er ens, og forklar, hvilket diagram der gør små forskelle lettere at sammenligne.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Gennemgang og selvstudium

Det er ikke altid oplagt, hvornår man skal bruge et cirkel-, donut- eller vaffeldiagram. Her er nogle artikler om emnet:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Undersøg emnet for at finde flere oplysninger om dette vanskelige valg.

## Opgave

[Prøv det i Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->