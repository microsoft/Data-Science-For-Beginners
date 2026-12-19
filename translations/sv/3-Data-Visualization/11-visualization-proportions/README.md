# Visualisera proportioner

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sv/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualisera proportioner – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

I den här lektionen får du visualisera **proportioner**: antalet poster i en kategori delat med det totala antalet observationer. Svampdatasetet Agaricus/Lepiota innehåller 8 124 hypotetiska prover med 23 kolumner. Antalet rader är inte ett antal unika arter eller en uppskattning av deras förekomst i naturen.

De här proverna är avsedda för att lära sig dataanalys, inte för att avgöra om en riktig svamp är säker att äta. Du får jämföra tre sätt att visa delar av en helhet:

- Cirkeldiagram 🥧
- Ringdiagram 🍩
- Våffeldiagram 🧇

> 💡 Använd exemplen med Matplotlib och PyWaffle i den här lektionen för att utforska svampdatasetet. Microsofts [Charticulator-arkiv](https://github.com/microsoft/charticulator) är arkiverat; de historiska handledningarna är inte en obligatorisk eller underhållen studieplan.

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Lär känna dina svampar 🍄

Svampar är mycket intressanta. Vi importerar ett dataset för att studera dem:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

En tabell med användbara data för analys skrivs ut:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

Kolumnerna beskriver kategorier med text. För att rita proportioner räknar du raderna i varje kategori; du behöver inte tilldela kategorinamnen godtyckliga tal. I kursens pandas 2.3-undervisningsprofil använder dessa textkolumner typen `object` dtype (som datatyp):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Resultatet är:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Nyare pandas-versioner kan i stället identifiera en särskild strängtyp, så listan ovan kan skilja sig. Följande valfria konvertering ändrar de identifierade textkolumnerna till pandas `category` -typen; räknestegen fungerar både med textkolumner och kategorikolumner.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` är en ny sammanfattning grupperad efter ätlig/giftig klass; de ursprungliga raderna i `mushrooms` finns fortfarande tillgängliga. `count()` räknar poster som inte saknar värde i varje kolumn. Här stämmer antalen överens eftersom kolumnerna som används för diagrammen inte innehåller några saknade värden.


| Klass | Antal prover | Andel av 8 124 prover |
| --- | ---: | ---: |
| Ätlig | 4,208 | 51.8% |
| Giftig | 3,916 | 48.2% |

Den här kompakta tabellen sammanfattar antalen som används nedan. Källans `population` kolumn innehåller kategorietiketter som ”Scattered”; `edibleclass['population']` innehåller antalet **poster som inte saknar värde**, och inte en uppmätt svamppopulation.

Om du följer ordningen i den här tabellen när du skapar kategorietiketterna för klassen kan du skapa ett cirkeldiagram:

## Cirkeldiagram!

Ett **cirkeldiagram** delar upp en cirkel i sektorer som står i proportion till antalen. Använd kategorier som utesluter varandra och tillsammans utgör den angivna helheten. Ha en tabell med antalen bredvid diagrammet, så att läsarna slipper uppskatta värden utifrån sektorernas vinklar.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Voilà, ett cirkeldiagram som visar proportionerna i dessa data för de två svampklasserna. Det är mycket viktigt att etiketterna kommer i rätt ordning, särskilt här, så kontrollera i vilken ordning etikettmatrisen skapas!

![cirkeldiagram](../../../../translated_images/sv/pie1-wb.e201f2fcc3354131.webp)

## Ringdiagram!

Ett ringdiagram är ett något mer visuellt intressant cirkeldiagram med ett hål i mitten. Vi tittar på våra data med den här metoden.

Ta en titt på de olika livsmiljöer där svampar växer:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Här grupperar du data efter livsmiljö. Sju livsmiljöer listas, så använd dem som etiketter i ringdiagrammet:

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

![ringdiagram](../../../../translated_images/sv/donut-wb.be3c12a22712302b.webp)

Den här koden lägger en vit cirkel över mitten av cirkeln. Ändra `0.40` för att justera hålets radie, inte proportionerna under. När det finns sju kategorier är ett vågrätt stapeldiagram med etiketter ofta lättare att jämföra än sektorer.

Ringdiagram kan justeras på flera sätt för att ändra etiketterna. Etiketterna kan särskilt framhävas för att bli lättare att läsa. Läs mer i [dokumentationen](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Nu när du vet hur du grupperar data och visar dem som ett cirkel- eller ringdiagram kan du utforska andra diagramtyper. Prova ett våffeldiagram, som är ett annat sätt att utforska mängder.

## Våffeldiagram!

Ett ”våffeldiagram” visar proportioner som ett rutnät av kvadrater. Använd [PyWaffle](https://pywaffle.readthedocs.io/) från [kursens delade miljö](../../INSTALLATION.md); förbered den innan du öppnar anteckningsboken i stället för att installera paket i analysceller.

Välj ett segment av dina data att gruppera:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Skapa ett våffeldiagram genom att skapa etiketter och sedan gruppera data:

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

Var och en av de 1 000 rutorna motsvarar ungefär 0,1 % av observationerna. Genom att avrunda de exakta kvoterna nedåt och tilldela återstående rutor till de största decimalresterna blir summan exakt 1 000; varje kategori avviker från sin exakta andel med mindre än en ruta. Etiketter och färger följer samma kategoriindex, så de kan inte råka hamna ur synk. Dessa hypotetiska prover är till för analys, aldrig för att avgöra om svampar går att äta.

![våffeldiagram](../../../../translated_images/sv/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle har även stöd för ikoner från de medföljande Font Awesome-resurserna; vilka ikoner som är tillgängliga beror på den installerade versionen. Om du provar ikoner bör du hålla storleken konsekvent och ange antal eller procent i text i stället för att enbart förlita dig på färg.

Du har övat på tre sätt att visa delar av en helhet. Kontrollera innan du väljer ett av dem att kategorierna inte överlappar och att deras antal summerar till den angivna totalsumman. Se till att de exakta antalen finns tillgängliga och använd ett stapeldiagram när exakta jämförelser är viktigare än att visa delar av en helhet.

## 🚀 Utmaning

Använd Matplotlib för att jämföra samma kategorier och antal i ett cirkeldiagram och ett stapeldiagram. Håll kategorietiketterna och färgerna konsekventa och förklara vilket diagram som gör små skillnader lättare att jämföra.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Repetition och självstudier

Ibland är det inte självklart när man ska använda ett cirkel-, ring- eller våffeldiagram. Här är några artiklar att läsa om ämnet:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Gör efterforskningar för att hitta mer information om det här svåra beslutet.

## Uppgift

[Prova i Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->