# Visualisierung von Anteilen

|![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/de/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualisierung von Anteilen – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

In dieser Lektion visualisieren Sie **Anteile**: Kategorieanzahlen geteilt durch die Gesamtzahl der Beobachtungen. Der Agaricus/Lepiota-Pilzdatensatz enthält 8.124 hypothetische Proben mit 23 Spalten. Die Anzahl der Zeilen ist weder eine Anzahl verschiedener Arten noch eine Schätzung ihrer Häufigkeit in der Natur.

Diese Proben dienen dem Erlernen der Datenanalyse und nicht der Entscheidung, ob ein echter Pilz sicher zum Verzehr ist. Sie vergleichen drei Möglichkeiten, Teile eines Ganzen darzustellen:

- Kreisdiagramme 🥧
- Ringdiagramme 🍩
- Waffeldiagramme 🧇

> 💡 Verwenden Sie die Matplotlib- und PyWaffle-Beispiele in dieser Lektion, um den Pilzdatensatz zu erkunden. Das [Charticulator-Repository](https://github.com/microsoft/charticulator) ist archiviert; die früheren Tutorials sind kein erforderlicher oder gepflegter Lernpfad.

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Lernen Sie Ihre Pilze kennen 🍄

Pilze sind sehr interessant. Importieren wir einen Datensatz, um ihn zu untersuchen:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Es wird eine Tabelle mit einigen interessanten Daten für die Analyse ausgegeben:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Giftig | Gewölbt    | Glatt      | Braun     | Mit Druckstellen | Stechend | Frei            | Eng        | Schmal    | Schwarz      | Vergrößernd   | Gleich      | Glatt                   | Glatt                   | Weiß                  | Weiß                  | Teilweise   | Weiß      | Eins         | Hängend   | Schwarz             | Verstreut  | Städtisch   |
| Essbar    | Gewölbt    | Glatt      | Gelb    | Mit Druckstellen | Mandelartig  | Frei            | Eng        | Breit     | Schwarz      | Vergrößernd   | Keulenförmig       | Glatt                   | Glatt                   | Weiß                  | Weiß                  | Teilweise   | Weiß      | Eins         | Hängend   | Braun             | Zahlreich   | Gräser |
| Essbar    | Glockenförmig      | Glatt      | Weiß     | Mit Druckstellen | Anisartig   | Frei            | Eng        | Breit     | Braun      | Vergrößernd   | Keulenförmig       | Glatt                   | Glatt                   | Weiß                  | Weiß                  | Teilweise   | Weiß      | Eins         | Hängend   | Braun             | Zahlreich   | Wiesen |
| Giftig | Gewölbt    | Schuppig       | Weiß     | Mit Druckstellen | Stechend | Frei            | Eng        | Schmal    | Braun      | Vergrößernd   | Gleich      | Glatt                   | Glatt                   | Weiß                  | Weiß                  | Teilweise   | Weiß      | Eins         | Hängend   | Schwarz             | Verstreut  | Städtisch   |

Die Spalten beschreiben Kategorien mithilfe von Text. Um Anteile darzustellen, zählen Sie die Zeilen in jeder Kategorie; Sie müssen den Kategorienamen keine willkürlichen Zahlen zuweisen. Im pandas-Lehrprofil des Kurses mit Version 2.3 verwenden diese Textspalten den `object` Datentyp (Datentyp):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Die Ausgabe lautet:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Neuere pandas-Versionen leiten möglicherweise stattdessen einen speziellen String-Datentyp ab, sodass die obige Liste abweichen kann. Mit der folgenden optionalen Konvertierung ändern Sie die erkannten Textspalten in den pandas- `category` Datentyp; die Zählschritte funktionieren sowohl mit Text- als auch mit kategorialen Spalten.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` ist eine neue Zusammenfassung, gruppiert nach essbarer/und giftiger Klasse; die ursprünglichen Zeilen in `mushrooms` bleiben verfügbar. `count()` zählt Einträge ohne fehlende Werte in jeder Spalte. Hier stimmen diese Anzahlen überein, da die für diese Diagramme verwendeten Spalten keine fehlenden Werte enthalten.


| Klasse | Anzahl der Proben | Anteil an 8.124 Proben |
| --- | ---: | ---: |
| Essbar | 4,208 | 51.8% |
| Giftig | 3,916 | 48.2% |

Diese kompakte Tabelle fasst die unten verwendeten Anzahlen zusammen. Die Quell- `population` Spalte enthält Kategoriebezeichnungen wie „Scattered“; `edibleclass['population']` enthält die **Anzahl der Einträge ohne fehlende Werte**, und keine gemessene Pilzpopulation.

Wenn Sie die Kategorienbezeichnungen anhand der Reihenfolge in dieser Tabelle erstellen, können Sie ein Kreisdiagramm erstellen:

## Kreisdiagramme!

Ein **Kreisdiagramm** teilt einen Kreis in Sektoren auf, deren Größe proportional zu den Anzahlen ist. Verwenden Sie Kategorien, die sich gegenseitig ausschließen und zusammen das angegebene Ganze ergeben. Zeigen Sie neben dem Diagramm eine Tabelle mit den Anzahlen, damit die Lesenden Werte nicht anhand der Sektorwinkel schätzen müssen.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Voilà, ein Kreisdiagramm, das die Anteile dieser Daten für die beiden Pilzklassen zeigt. Es ist besonders wichtig, die Reihenfolge der Bezeichnungen richtig festzulegen. Überprüfen Sie daher unbedingt die Reihenfolge, in der das Bezeichnungsarray erstellt wird!!

![Kreisdiagramm](../../../../translated_images/de/pie1-wb.e201f2fcc3354131.webp)

## Ringdiagramme!

Ein etwas interessanteres Kreisdiagramm ist ein Ringdiagramm, also ein Kreisdiagramm mit einem Loch in der Mitte. Sehen wir uns unsere Daten mit dieser Methode an.

Sehen Sie sich die verschiedenen Lebensräume an, in denen Pilze wachsen:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Hier gruppieren Sie Ihre Daten nach Lebensraum. Es sind 7 aufgeführt; verwenden Sie diese also als Bezeichnungen für Ihr Ringdiagramm:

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

![Ringdiagramm](../../../../translated_images/de/donut-wb.be3c12a22712302b.webp)

Dieser Code fügt einen weißen Kreis über der Mitte des Kreisdiagramms ein. Ändern Sie `0.40` um den Radius des Lochs anzupassen, nicht die zugrunde liegenden Anteile. Bei sieben Kategorien lässt sich ein beschriftetes horizontales Balkendiagramm oft leichter vergleichen als einzelne Sektoren.

Ringdiagramme lassen sich auf verschiedene Weise anpassen, um die Bezeichnungen zu verändern. Insbesondere können die Bezeichnungen zur besseren Lesbarkeit hervorgehoben werden. Mehr erfahren Sie in der [Dokumentation](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Da Sie nun wissen, wie Sie Ihre Daten gruppieren und als Kreis- oder Ringdiagramm darstellen, können Sie weitere Diagrammtypen erkunden. Probieren Sie ein Waffeldiagramm aus – eine andere Möglichkeit, Mengen zu veranschaulichen.

## Waffeldiagramme!

Ein „Waffel“-Diagramm stellt Anteile als Raster aus Quadraten dar. Verwenden Sie [PyWaffle](https://pywaffle.readthedocs.io/) aus der [gemeinsam genutzten Kursumgebung](../../INSTALLATION.md); richten Sie es ein, bevor Sie das Notebook öffnen, statt Pakete in Analysezellen zu installieren.

Wählen Sie einen Ausschnitt Ihrer Daten aus, nach dem Sie gruppieren möchten:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Erstellen Sie ein Waffeldiagramm, indem Sie Bezeichnungen anlegen und dann Ihre Daten gruppieren:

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

Jede der 1.000 Kacheln steht für ungefähr 0,1 % der Beobachtungen. Wenn Sie die exakten Anteile abrunden und die verbleibenden Kacheln den größten Nachkommaresten zuweisen, ergibt sich genau eine Gesamtzahl von 1.000; der Anteil jeder Kategorie weicht um weniger als eine Kachel von ihrem exakten Wert ab. Bezeichnungen und Farben verwenden denselben Kategorieindex und können daher nicht unbemerkt auseinanderlaufen. Diese hypothetischen Proben dienen der Analyse und sind keinesfalls eine Empfehlung zur Essbarkeit von Pilzen.

![Waffeldiagramm](../../../../translated_images/de/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle unterstützt auch Symbole aus den mitgelieferten Font-Awesome-Ressourcen; die verfügbaren Symbole hängen von der installierten Version ab. Achten Sie bei Symbolen auf eine einheitliche Größe und geben Sie Anzahlen oder Prozentsätze als Text an, statt sich allein auf Farben zu verlassen.

Sie haben drei Möglichkeiten kennengelernt, Teile eines Ganzen darzustellen. Prüfen Sie vor der Auswahl, ob sich die Kategorien überschneiden und ob ihre Anzahlen zusammen der angegebenen Gesamtzahl entsprechen. Halten Sie die genauen Anzahlen bereit und verwenden Sie ein Balkendiagramm, wenn präzise Vergleiche wichtiger sind als die Darstellung von Anteilen am Ganzen.

## 🚀 Herausforderung

Vergleichen Sie mit Matplotlib dieselben Kategorieanzahlen in einem Kreis- und einem Balkendiagramm. Verwenden Sie einheitliche Kategorienbezeichnungen und Farben und erläutern Sie, in welchem Diagramm sich kleine Unterschiede leichter vergleichen lassen.

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Wiederholung und Selbststudium

Manchmal ist nicht klar, wann ein Kreis-, Ring- oder Waffeldiagramm verwendet werden sollte. Hier sind einige Artikel zu diesem Thema:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Recherchieren Sie, um weitere Informationen zu dieser kniffligen Entscheidung zu finden.

## Aufgabe

[Probieren Sie es in Excel aus](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->