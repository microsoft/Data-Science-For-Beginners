# Proporties visualiseren

|![ Sketchnote van [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Proporties visualiseren - _Sketchnote van [@nitya](https://twitter.com/nitya)_ |

In deze les visualiseer je **proporties**: categorietellingen gedeeld door het totale aantal waarnemingen. De Agaricus/Lepiota-paddenstoelendataset bevat 8.124 hypothetische voorbeelden met 23 kolommen. Het aantal rijen is geen telling van unieke soorten en ook geen schatting van hun hoeveelheid in de natuur.

Deze voorbeelden zijn bedoeld om data-analyse te leren, niet om te bepalen of een echte paddenstoel veilig is om te eten. Je vergelijkt drie manieren om delen van een geheel weer te geven:

- Cirkeldiagrammen 🥧
- Ringdiagrammen 🍩
- Wafelgrafieken 🧇

> 💡 Gebruik de Matplotlib- en PyWaffle-voorbeelden in deze les om de paddenstoelendataset te verkennen. De [Charticulator-repository van Microsoft](https://github.com/microsoft/charticulator) is gearchiveerd; de bijbehorende historische tutorials zijn geen vereist of onderhouden leertraject.

## [Quiz vóór de les](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Leer je paddenstoelen kennen 🍄

Paddenstoelen zijn heel interessant. Laten we een dataset importeren om ze te bestuderen:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Er wordt een tabel afgedrukt met interessante gegevens voor analyse:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

De kolommen beschrijven categorieën met tekst. Om proporties weer te geven, tel je de rijen in elke categorie; je hoeft geen willekeurige getallen toe te kennen aan categorienamen. In het onderwijsprofiel van de cursus met pandas 2.3 gebruiken deze tekstkolommen het `object` dtype (gegevenstype):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

De uitvoer is:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Nieuwere pandas-versies kunnen in plaats daarvan een specifiek string-dtype afleiden, waardoor de bovenstaande lijst kan verschillen. De volgende optionele conversie wijzigt de herkende tekstkolommen naar het `category` dtype; de telstappen werken zowel met tekstkolommen als met categorische kolommen.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` is een nieuwe samenvatting, gegroepeerd op de eetbare/of giftige klasse; de oorspronkelijke rijen in `mushrooms` blijven beschikbaar. `count()` telt de niet-ontbrekende waarden in elke kolom. Hier komen die aantallen overeen, omdat de kolommen die voor deze grafieken zijn gebruikt geen ontbrekende waarden bevatten.


| Klasse | Aantal voorbeelden | Aandeel van 8.124 voorbeelden |
| --- | ---: | ---: |
| Eetbaar | 4,208 | 51.8% |
| Giftig | 3,916 | 48.2% |

Deze compacte tabel geeft een overzicht van de tellingen die hieronder worden gebruikt. De bronkolom `population` bevat categorielabels zoals 'Scattered'; `edibleclass['population']` bevat het **aantal niet-ontbrekende waarden**, en geen gemeten paddenstoelenpopulatie.

Als je de volgorde uit deze tabel aanhoudt bij het maken van categorielabels voor de klassen, kun je een cirkeldiagram maken:

## Cirkeldiagrammen!

Een **cirkeldiagram** verdeelt een cirkel in sectoren die evenredig zijn met de aantallen. Gebruik categorieën die elkaar uitsluiten en samen het genoemde geheel vormen. Houd een tabel met aantallen naast de grafiek, zodat lezers de waarden niet uit de hoeken van de sectoren hoeven af te leiden.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Voilà, een cirkeldiagram dat de proporties van deze gegevens voor de twee paddenstoelklassen weergeeft. Het is belangrijk dat de labels in de juiste volgorde staan, vooral hier. Controleer daarom de volgorde waarin de labelreeks wordt opgebouwd.!

![cirkeldiagram](../../../../translated_images/nl/pie1-wb.e201f2fcc3354131.webp)

## Ringdiagrammen!

Een iets aantrekkelijker cirkeldiagram is een ringdiagram, een cirkeldiagram met een gat in het midden. Laten we onze gegevens met deze methode bekijken.

Bekijk de verschillende leefgebieden waar paddenstoelen groeien:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Hier groepeer je de gegevens op leefgebied. Er zijn er 7 vermeld, dus gebruik die als labels voor je ringdiagram:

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

![ringdiagram](../../../../translated_images/nl/donut-wb.be3c12a22712302b.webp)

Deze code plaatst een witte cirkel over het midden van de cirkelgrafiek. Pas `0.40` aan om de straal van het gat te wijzigen, niet de onderliggende proporties. Bij zeven categorieën is een gelabelde horizontale staafgrafiek vaak makkelijker te vergelijken dan sectoren.

Ringdiagrammen kun je op verschillende manieren aanpassen, bijvoorbeeld om de labels te wijzigen. Je kunt met name de labels extra laten opvallen om ze beter leesbaar te maken. Lees meer in de [documentatie](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Nu je weet hoe je gegevens groepeert en ze vervolgens als cirkel- of ringdiagram weergeeft, kun je andere soorten grafieken verkennen. Probeer een wafelgrafiek: een andere manier om hoeveelheden te onderzoeken.

## Wafelgrafieken!

Een wafelgrafiek geeft proporties weer als een raster van vierkantjes. Gebruik [PyWaffle](https://pywaffle.readthedocs.io/) uit de [gedeelde cursusomgeving](../../INSTALLATION.md); bereid deze voor voordat je het notebook opent, in plaats van pakketten in analysecellen te installeren.

Selecteer een segment van je gegevens om te groeperen:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Maak een wafelgrafiek door labels aan te maken en vervolgens je gegevens te groeperen:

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

Elk van de 1.000 tegels vertegenwoordigt ongeveer 0,1% van de waarnemingen. Door de exacte quota naar beneden af te ronden en de resterende tegels toe te wijzen aan de grootste fractionele restwaarden, blijft het totaal precies 1.000; elke categorie wijkt minder dan één tegel af van het exacte aandeel. Labels en kleuren volgen dezelfde categorie-index, zodat ze niet ongemerkt uit de pas kunnen lopen. Deze hypothetische voorbeelden zijn bedoeld voor analyse, nooit als advies over de eetbaarheid van paddenstoelen.

![wafelgrafiek](../../../../translated_images/nl/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle ondersteunt ook pictogrammen uit de meegeleverde Font Awesome-bronnen; welke pictogrammen beschikbaar zijn, hangt af van de geïnstalleerde versie. Als je pictogrammen uitprobeert, houd dan de grootte ervan consistent en vermeld aantallen of percentages in tekst, zodat je niet alleen op kleur vertrouwt.

Je hebt drie manieren geoefend om delen van een geheel weer te geven. Controleer voordat je een methode kiest of de categorieën elkaar niet overlappen en of de aantallen samen het vermelde totaal vormen. Houd de exacte aantallen beschikbaar en gebruik een staafgrafiek wanneer nauwkeurige vergelijkingen belangrijker zijn dan de weergave van delen van een geheel.

## 🚀 Uitdaging

Gebruik Matplotlib om dezelfde categorietellingen te vergelijken in een cirkeldiagram en een staafgrafiek. Houd de categorielabels en kleuren consistent en leg uit met welke grafiek kleine verschillen makkelijker te vergelijken zijn.

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Herhalen en zelfstudie

Soms is het niet duidelijk wanneer je een cirkel-, ring- of wafelgrafiek moet gebruiken. Lees hierover de volgende artikelen:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Doe wat onderzoek om meer informatie te vinden over deze lastige keuze.

## Opdracht

[Probeer het in Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->