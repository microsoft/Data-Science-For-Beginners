# Visualisierung von Verteilungen

|![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/de/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualisierung von Verteilungen – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

In der vorherigen Lektion hast du verdächtige Spannweitenwerte untersucht und die Vogelkategorien anhand ihrer Länge verglichen. Hier untersuchst du, wie die Messwerte der aufgeführten Arten verteilt sind. Ein verdächtiger Wert sollte untersucht werden; ein Ausreißer ist nicht automatisch ein Fehler.

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Den Vogeldatensatz untersuchen

Eine weitere Möglichkeit, Daten genauer zu betrachten, besteht darin, ihre Verteilung zu untersuchen, also herauszufinden, wie die Daten entlang einer Achse angeordnet sind. Vielleicht möchtest du beispielsweise die allgemeine Verteilung der maximalen Spannweite oder der maximalen Körpermasse der Vögel in Minnesota in diesem Datensatz kennenlernen. 

Entdecken wir einige Fakten über die Verteilungen der Daten in diesem Datensatz. Importiere in der Datei _notebook.ipynb_ im Stammverzeichnis dieses Lektionsordners Pandas und Matplotlib sowie deine Daten:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | Wissenschaftlicher Name         | Kategorie              | Ordnung        | Familie   | Gattung       | Schutzstatus | Minimale Länge | Maximale Länge | Minimale Körpermasse | Maximale Körpermasse | Minimale Spannweite | Maximale Spannweite |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Schwarzbauch-Pfeifente | Dendrocygna autumnalis | Enten/Gänse/Wasservögel | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Gelbe Pfeifente       | Dendrocygna bicolor    | Enten/Gänse/Wasservögel | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Schneegans                   | Anser caerulescens     | Enten/Gänse/Wasservögel | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Zwergschneegans                 | Anser rossii           | Enten/Gänse/Wasservögel | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Blässgans  | Anser albifrons        | Enten/Gänse/Wasservögel | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


Im Allgemeinen kannst du dir die Verteilung von Daten schnell in einem Streudiagramm ansehen, wie wir es in der vorherigen Lektion getan haben:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![Maximale Länge nach Ordnung](../../../../translated_images/de/scatter-wb.9d98b0ed7f0388af.webp)

Jeder Punkt steht für die maximale Länge einer Art in Zentimetern, gruppiert nach biologischer Ordnung. Um zu sehen, wie viele Arten in einen bestimmten Messbereich fallen, verwende ein Histogramm.

## Mit Histogrammen arbeiten

Ein **Histogramm** teilt numerische Werte in Intervalle ein, die **Klassen**, genannt werden, und zählt dann die Beobachtungen in jedem Intervall. Anders als bei einem Balkendiagramm mit benannten Kategorien folgt die horizontale Achse hier einer numerischen Skala. Hier erstellt `kind='hist'` ein Histogramm der maximalen Körpermasse; jede Zeile zählt eine Art, nicht einen einzelnen Vogel.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![Verteilung über den gesamten Datensatz](../../../../translated_images/de/dist1-wb.0d0cac82e2974fbb.webp)

Die maximale Körpermasse der meisten aufgeführten Arten liegt unter 2.000 g. Verwende probeweise 30 statt 10 Klassen, um mehr Details zu sehen. Die Wahl der Klassen verändert die Darstellung, nicht die zugrunde liegenden Beobachtungen:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![Verteilung über den gesamten Datensatz mit größeren Klassenparametern](../../../../translated_images/de/dist2-wb.2c0a7a3499b2fbf5.webp)

Die gesamte Verteilung ist **rechtsschief**: die meisten Beobachtungen liegen im unteren Bereich, mit einem langen Ausläufer zu größeren Massen hin. Um kleinere Arten zu untersuchen, wähle eine Teilmenge aus – beschreibe den Filter aber genau, denn das neue Diagramm stellt nicht mehr alle Arten dar.

Wähle Arten mit einer maximalen Körpermasse von mehr als 1 g und weniger als 60 g aus und verwende 40 Klassen:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![gefiltertes Histogramm](../../../../translated_images/de/dist3-wb.64b88db7f9780200.webp)

✅ Um zur vollständigen Verteilung zurückzukehren, zeichne `birds['MaxBodyMass']` stattdessen `filteredBirds['MaxBodyMass']`. Eine Spalte auszuwählen und Zeilen zu filtern sind unterschiedliche Vorgänge.

Du kannst das Histogramm auch mit einigen schönen Farb- und Beschriftungsoptionen verbessern:

Ein **2D-Histogramm** teilt zwei numerische Achsen in rechteckige Klassen ein. Die Farbe jedes Rechtecks zeigt, wie viele Beobachtungen in das entsprechende Wertepaar fallen. Vergleiche die maximale Körpermasse in Gramm mit der maximalen Länge in Zentimetern:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Die Farbskala zeigt die Anzahl der Arten an, nicht die Stärke einer Korrelation. Untersuche, wo sich die Beobachtungen häufen, und prüfe dann, ob ein scheinbarer Zusammenhang bei unterschiedlichen Klassenwahlen bestehen bleibt.

![2D-Diagramm](../../../../translated_images/de/2D-wb.ae22fdd33936507a.webp)

Histogramme eignen sich standardmäßig gut für numerische Daten. Was aber, wenn du Verteilungen anhand von Textdaten untersuchen möchtest? 

## Verteilungen anhand von Textdaten im Datensatz untersuchen 

Dieser Datensatz enthält außerdem Informationen über die Vogelkategorie, Gattung, Art und Familie sowie den Schutzstatus. Sehen wir uns diese Informationen zum Schutzstatus genauer an. Wie verteilen sich die Vögel nach ihrem Schutzstatus?

> ✅ Im Datensatz werden mehrere Abkürzungen verwendet, um den Schutzstatus zu beschreiben. Diese Abkürzungen stammen von der [Roten Liste der IUCN](https://www.iucnredlist.org/), einer Organisation, die den Status von Arten erfasst.
> 
> - CR: vom Aussterben bedroht
> - EN: stark gefährdet
> - EX: ausgestorben
> - LC: nicht gefährdet
> - NT: potenziell gefährdet
> - VU: gefährdet

Gruppiere die numerischen Werte der minimalen Spannweite nach Schutzstatus. Verwende für jede Gruppe dieselben Klassengrenzen, damit die Anzahlen vergleichbar sind. Hier **stapeln wir** die Anzahlen: Die Gesamthöhe zählt alle Arten in der jeweiligen Klasse. Eine **Überlagerung**, zeichnet dagegen transparente Balken übereinander, ohne ihre Höhen zu addieren. Die y-Achse zeigt eine Anzahl, keine Spannweite oder Masse.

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

![Spannweiten und Schutzstatus im Vergleich](../../../../translated_images/de/histogram-conservation-wb.3c40450eb072c14d.webp)

Die gefilterte Stichprobe umfasst 179 LC-, 10 NT-, 3 VU- und 1 EN-Art; für EX und CR liegen keine Beobachtungen vor. Die Rohzahlen spiegeln daher hauptsächlich die LC-Gruppe wider und sind kein Beleg dafür, dass die Spannweite den Schutzstatus vorhersagt. Vergleiche Anteile oder andere Filter, bevor du eine Schlussfolgerung ziehst. Die historische Abbildung oben stammt aus der Zeit vor der Version mit gemeinsamen Klassen und gestapelten Balken; dein aktuelles Diagramm sollte die im Code angegebenen Beschriftungen und Anzahlen enthalten.

## Dichteplots

Eine **Kerndichteschätzung (KDE)** erstellt eine geglättete Schätzung einer numerischen Verteilung. Ihre vertikale Achse zeigt eine Wahrscheinlichkeitsdichte, keine Anzahl: Die Fläche unter einer normierten Kurve beträgt 1. Das hat nichts mit der Populationsdichte von Vögeln zu tun, für die die Anzahl einzelner Vögel pro Flächeneinheit nötig wäre.

Um mit Dichteplots zu arbeiten, mache dich mit einer neuen Plot-Bibliothek vertraut: [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Lade Seaborn und erstelle einen einfachen Dichteplot:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Dichteplot](../../../../translated_images/de/density1.8801043bd4af2567.webp)

Die Kurve fasst dieselben Werte der minimalen Spannweite zusammen wie das Histogramm, aber ihre Höhe ist nicht direkt mit der Höhe eines Balkens vergleichbar. Wie die [Seaborn-Dokumentation](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) erklärt, kann die Glättung Strukturen verbergen oder über gültige Grenzen hinausgehen. Ungewöhnliche Beobachtungen sind ein Grund, die Daten zu untersuchen, aber nicht automatisch, sie zu entfernen.

Schätze nun die Verteilung der maximalen Körpermasse. Dabei wird die Dichte anhand der ursprünglichen Beobachtungen geschätzt; die Höhen eines vorhandenen Histogramms werden nicht geglättet:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![geglättete Körpermassenkurve](../../../../translated_images/de/density2.8e7647257060ff54.webp)

Die **Bandbreite** steuert die Glättung. Eine kleinere `bw_adjust` zeigt mehr lokale Schwankungen; ein größerer Wert glättet stärker. Keine der Einstellungen ist automatisch genauer:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![weniger stark geglättete Körpermassenkurve](../../../../translated_images/de/density3.84ae27da82f31e6b.webp)

✅ Lies mehr über die für diesen Plottyp verfügbaren Parameter und probiere sie aus!

Vergleiche die Verteilungen der Körpermasse nach biologischer Ordnung. Mit `common_norm=False`hat die Kurve jeder Gruppe eine Fläche von 1, sodass du die Formen statt der Gruppengrößen vergleichst. Führe neben dem Plot eine Tabelle mit den Anzahlen, um zu zeigen, wie viele Daten jede Kurve stützen:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![Körpermasse nach Ordnung](../../../../translated_images/de/density4.e9d6c033f15c500f.webp)

Du kannst auch zwei Variablen vergleichen. Eine Kerndichteschätzung ((KDE)) benötigt ausreichend viele variierende Beobachtungen. Zeige alle Arten als Punkte an, schätze die Dichte aber nur für Gruppen mit mindestens fünf Beobachtungen und nicht singulärer Kovarianz (sowie Variation in beiden Richtungen). Diese Schutzmaßnahme für die Lehrdemonstration garantiert keine statistische Zuverlässigkeit.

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

![mehrere übereinandergelegte Dichten](../../../../translated_images/de/multi.56548caa9eae8d0f.webp)

Die drei als gefährdet eingestuften Beobachtungen und die einzelne stark gefährdete Beobachtung bleiben als Punkte sichtbar und werden nicht als unzuverlässige Dichtekonturen dargestellt. Untersuche, ob eine größere Stichprobe die scheinbare Gruppierung stützen würde, bevor du sie interpretierst.

## 🚀 Herausforderung

Suche Beispiele für Histogramme aus einem anderen Fachgebiet. Welche Messgröße wird dargestellt, was zählt jede Klasse und wie beeinflusst die Klassenbreite die Aussage? Ein komplexeres Diagramm ist nicht automatisch nützlicher.

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Wiederholung und Selbststudium

In dieser Lektion hast du Matplotlib verwendet und begonnen, mit Seaborn anspruchsvollere Diagramme zu erstellen. Recherchiere `kdeplot` in Seaborn: eine „kontinuierliche Wahrscheinlichkeitsdichtekurve in einer oder mehreren Dimensionen“. Lies [die Dokumentation](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) durch, um zu verstehen, wie es funktioniert.

## Aufgabe

[Wende deine Kenntnisse an](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->