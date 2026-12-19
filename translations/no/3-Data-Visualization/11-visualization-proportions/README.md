# Visualisering av proporsjoner

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/no/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualisering av proporsjoner – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

I denne leksjonen skal du visualisere **proporsjoner**: antall observasjoner i hver kategori delt på det totale antallet observasjoner. Agaricus/Lepiota-soppsettet inneholder 8 124 hypotetiske prøver med 23 kolonner. Antall rader er ikke et antall forskjellige arter eller et anslag over hvor mange av dem som finnes i naturen.

Disse prøvene er til læring i dataanalyse, ikke for å avgjøre om en ekte sopp er trygg å spise. Du skal sammenligne tre måter å vise deler av en helhet på:

- Sektordiagrammer 🥧
- Ringdiagrammer 🍩
- Vaffeldiagrammer 🧇

> 💡 Bruk Matplotlib- og PyWaffle-eksemplene i denne leksjonen til å utforske soppsettet. Microsofts [Charticulator-repositorium](https://github.com/microsoft/charticulator) er arkivert. De historiske veiledningene er ikke en påkrevd eller vedlikeholdt læringssti.

## [Quiz før leksjonen](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Bli kjent med soppene dine 🍄

Sopp er svært interessante. La oss importere et datasett for å studere dem:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

En tabell med gode data til analyse skrives ut:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

Kolonnene beskriver kategorier med tekst. For å tegne proporsjoner teller du radene i hver kategori; du trenger ikke tilordne vilkårlige tall til kategorinavn. I kursets pandas 2.3-oppsett for undervisning bruker disse tekstkolonnene datatypen `object` dtype (datatypen):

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

Nyere pandas-versjoner kan i stedet utlede en egen string-datatype, så listen ovenfor kan være annerledes. Den følgende valgfrie konverteringen endrer de identifiserte tekstkolonnene til pandas' `category` dtype; telletrinnene fungerer med både tekstkolonner og kategoriske kolonner.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` er en ny oppsummering gruppert etter klassen spiselig/eller giftig; de opprinnelige radene i `mushrooms` er fortsatt tilgjengelige. `count()` teller ikke-manglende oppføringer i hver kolonne. Her stemmer antallene overens fordi kolonnene som brukes i disse diagrammene, ikke har manglende oppføringer.


| Klasse | Antall prøver | Andel av 8 124 prøver |
| --- | ---: | ---: |
| Spiselig | 4,208 | 51.8% |
| Giftig | 3,916 | 48.2% |

Denne kompakte tabellen oppsummerer antallene som brukes nedenfor. Kildekolonnen `population` inneholder kategorietiketter som «Scattered»; `edibleclass['population']` inneholder **antallet ikke-manglende oppføringer**, ikke en målt sopppopulasjon.

Hvis du følger rekkefølgen i denne tabellen når du lager kategorietikettene for klassene, kan du lage et sektordiagram:

## Sektordiagram!

Et **sektordiagram** deler en sirkel inn i sektorer som er proporsjonale med antallene. Bruk kategorier som ikke overlapper, og som til sammen utgjør den angitte helheten. Ha en tabell med antall ved siden av diagrammet, slik at leserne slipper å anslå verdier ut fra sektorenes vinkler.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Voilà, et sektordiagram som viser proporsjonene i disse dataene for de to soppklassene. Det er svært viktig å få etikettene i riktig rekkefølge, særlig her, så sørg for å kontrollere rekkefølgen som etikettmatrisen bygges i!

![sektordiagram](../../../../translated_images/no/pie1-wb.e201f2fcc3354131.webp)

## Ringdiagrammer!

Et ringdiagram er et litt mer visuelt interessant sektordiagram, med et hull i midten. La oss se på dataene våre med denne metoden.

Ta en titt på de ulike habitatene der sopp vokser:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Her grupperer du dataene etter habitat. Det er sju oppførte habitater, så bruk dem som etiketter for ringdiagrammet:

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

![ringdiagram](../../../../translated_images/no/donut-wb.be3c12a22712302b.webp)

Denne koden legger en hvit sirkel over midten av sektordiagrammet. Endre `0.40` for å justere hullets radius, ikke proporsjonene i diagrammet. For sju kategorier er et vannrett stolpediagram med etiketter ofte enklere å sammenligne enn sektorer.

Ringdiagrammer kan tilpasses på flere måter for å endre etikettene. Etikettene kan særlig fremheves for å gjøre dem lettere å lese. Les mer i [dokumentasjonen](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Nå som du vet hvordan du grupperer dataene og viser dem som et sektor- eller ringdiagram, kan du utforske andre diagramtyper. Prøv et vaffeldiagram, som bare er en annen måte å utforske mengder på.

## Vaffeldiagrammer!

Et vaffeldiagram viser proporsjoner som et rutenett av kvadrater. Bruk [PyWaffle](https://pywaffle.readthedocs.io/) fra [kursets delte miljø](../../INSTALLATION.md); klargjør det før du åpner notatboken, i stedet for å installere pakker i analyseceller.

Velg et segment av dataene dine som du vil gruppere:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Lag et vaffeldiagram ved å opprette etiketter og deretter gruppere dataene:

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

Hver av de 1 000 rutene representerer omtrent 0,1 % av observasjonene. Ved å runde ned de nøyaktige kvotene og tildele de resterende rutene til de største desimalrestene blir totalsummen nøyaktig 1 000. Hver kategori avviker med mindre enn én rute fra sin nøyaktige andel. Etiketter og farger følger samme kategoriindeks, slik at de ikke kan komme ut av synk uten at det oppdages. Disse hypotetiske prøvene er til analyse, aldri som veiledning om sopper er spiselige.

![vaffeldiagram](../../../../translated_images/no/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle støtter også ikoner fra de medfølgende Font Awesome-ressursene. Hvilke ikoner som er tilgjengelige, avhenger av den installerte versjonen. Hvis du prøver ikoner, bør størrelsen være konsekvent, og du bør oppgi antall eller prosent i tekst i stedet for å basere deg bare på farger.

Du har øvd på tre måter å vise deler av en helhet på. Før du velger én, må du kontrollere at kategoriene ikke overlapper, og at antallene deres summerer seg til den oppgitte totalen. Sørg for at de nøyaktige antallene er tilgjengelige, og bruk et stolpediagram når presise sammenligninger er viktigere enn å vise deler av en helhet.

## 🚀 Utfordring

Bruk Matplotlib til å sammenligne antallene for de samme kategoriene i et sektor- og et stolpediagram. Bruk konsekvente kategorietiketter og farger, og forklar hvilket diagram som gjør det enklere å sammenligne små forskjeller.

## [Quiz etter leksjonen](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Repetisjon og selvstudium

Det er ikke alltid opplagt når man bør bruke et sektor-, ring- eller vaffeldiagram. Her er noen artikler om dette temaet:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Undersøk saken nærmere for å finne mer informasjon om dette vanskelige valget.

## Oppgave

[Prøv det i Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->