# Mengen visualisieren

|![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/de/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Mengen visualisieren – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

In dieser Lektion verwendest du Python, um Messwerte zu vergleichen und Kategorien in einem Datensatz zu Vogelarten aus Minnesota zu zählen. Jede der 443 Zeilen beschreibt eine Art, nicht einen einzelnen Vogel oder eine Bestandserhebung. Außerdem untersuchst du verdächtige Messwerte, statt davon auszugehen, dass ein aufbereiteter Datensatz fehlerfrei ist.

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Spannweite mit Matplotlib darstellen

Eine hervorragende Bibliothek zum Erstellen einfacher wie anspruchsvoller Diagramme und Grafiken verschiedenster Art ist [Matplotlib](https://matplotlib.org/stable/index.html). Allgemein umfasst das Plotten von Daten mit diesen Bibliotheken, die gewünschten Teile deines DataFrames auszuwählen, die dafür nötigen Transformationen vorzunehmen, die Werte für die x- und y-Achse festzulegen, eine Diagrammart auszuwählen und das Diagramm anschließend anzuzeigen. Matplotlib bietet eine große Auswahl an Visualisierungen. In dieser Lektion konzentrieren wir uns jedoch auf die Diagramme, die sich am besten zur Darstellung von Mengen eignen: Liniendiagramme, Streudiagramme und Balkendiagramme.

> ✅ Wähle das Diagramm, das zur Struktur deiner Daten und zur Geschichte passt, die du erzählen möchtest. 
>
> - Trends im Zeitverlauf untersuchen: Linie
> - Kategorienwerte vergleichen: Balken oder Säulen
> - Beziehungen zwischen Teilen und einem Ganzen zeigen: Kreisdiagramm
> - Eine numerische Verteilung zeigen: Histogramm oder Boxplot
> - Beziehungen zwischen zwei Messwerten zeigen: Streudiagramm

Wenn du einen Datensatz hast und herausfinden möchtest, wie viel von einem bestimmten Element darin enthalten ist, besteht eine deiner ersten Aufgaben darin, die Werte zu untersuchen. 

✅ Für Matplotlib gibt es sehr gute „Spickzettel“ [hier](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Ein Liniendiagramm zu Spannweiten von Vögeln erstellen

Öffne die `notebook.ipynb` Datei im Stammverzeichnis dieses Lektionenordners und füge eine Zelle hinzu.

> Hinweis: Die Daten sind im Stammverzeichnis dieses Repositorys im `/data` Ordner gespeichert.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Diese Daten bestehen aus einer Mischung aus Text und Zahlen:


|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Schwarzbauch-Pfeifgans | Dendrocygna autumnalis | Enten/Gänse/Wasservögel | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Gelbbraune Pfeifgans       | Dendrocygna bicolor    | Enten/Gänse/Wasservögel | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Schneegans                   | Anser caerulescens     | Enten/Gänse/Wasservögel | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross-Gans                 | Anser rossii           | Enten/Gänse/Wasservögel | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Weißwangengans  | Anser albifrons        | Enten/Gänse/Wasservögel | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Stellen wir die Werte für die maximale Spannweite dar. Diese erste Linie verbindet die Zeilen in der Reihenfolge des Datensatzes, nicht in zeitlicher Reihenfolge: Die Verbindungslinien dienen der Veranschaulichung des Plottens und belegen keinen Trend. Längen und Spannweiten werden in Zentimetern angegeben (cm), die Körpermasse in Gramm (g). Verdächtige Werte werden weiter unten untersucht.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Maximale Spannweite](../../../../translated_images/de/max-wingspan-02.e79fd847b2640b89.webp)

Was fällt dir sofort auf? Es scheint mindestens einen Ausreißer zu geben – das ist eine beachtliche Spannweite! Eine Spannweite von 2300 Zentimetern entspricht 23 Metern – streifen etwa Flugsaurier durch Minnesota? Untersuchen wir das.

Du könntest die Messwerte in Excel sortieren, um diese ungewöhnlichen Werte zu finden. Untersuche sie hier stattdessen direkt im Diagramm weiter; korrigiere sie nicht, ohne Quelle und Einheiten zu überprüfen.

Füge der x-Achse Beschriftungen hinzu, damit deutlich wird, um welche Vögel es geht:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![Spannweite mit Beschriftungen](../../../../translated_images/de/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Selbst wenn die Beschriftungen um 45 Grad gedreht sind, sind es zu viele, um sie lesen zu können. Versuchen wir eine andere Strategie: Beschrifte nur die Ausreißer und platziere die Beschriftungen innerhalb des Diagramms. Mit einem Streudiagramm hast du mehr Platz für die Beschriftungen:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

Was ist hier los? Du hast `tick_params` verwendet, um die unteren Beschriftungen auszublenden, und anschließend eine Schleife über deinen Vogeldatensatz erstellt. Beim Zeichnen des Diagramms mit kleinen blauen Punkten mithilfe von `bo`, hast du geprüft, ob ein Vogel eine maximale Spannweite von mehr als 500 hat, und in diesem Fall seine Beschriftung neben dem Punkt angezeigt. Die Beschriftungen hast du auf der y-Achse etwas versetzt (`y * (1 - 0.05)`) und den Vogelnamen als Beschriftung verwendet.

Was hast du herausgefunden?

![Ausreißer](../../../../translated_images/de/labeled-wingspan-02.6110e2d2401cd523.webp)

## Daten filtern

Weißkopfseeadler und Präriefalke haben ungewöhnlich große aufgezeichnete Spannweiten. Ein **Ausreißer** ist ein Wert, der deutlich von den meisten anderen Werten abweicht; möglicherweise liegt eine Verwechslung der Einheiten, ein Erfassungsfehler oder eine tatsächliche Beobachtung vor. Das Diagramm allein verrät nicht, worum es sich handelt. Zeichne zum Vergleich ein Diagramm, in dem diese beiden Arten vorübergehend ausgelassen werden:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Dieses Diagramm lässt vorübergehend zwei verdächtige Spannweiten aus; es verändert nicht `birds`. Überprüfe die Einheiten anhand der Quelle, bevor du Messwerte korrigierst. Beziehe für Zählungen und Längen, die nicht von diesen Spannweiten abhängen, weiterhin alle Vögel ein.

![Streudiagramm der Spannweiten](../../../../translated_images/de/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Da sich die verbleibenden Spannweiten nun leichter vergleichen lassen, kehren wir für andere Fragen zum vollständigen Datensatz zurück.

Liniendiagramme und Streudiagramme können zwar Informationen über Datenwerte und ihre Verteilungen darstellen, doch wir wollen uns mit den im Datensatz enthaltenen Werten befassen. Du könntest Visualisierungen erstellen, um die folgenden Fragen zu Mengen zu beantworten:

> - Wie viele erfasste Arten gehören zu jeder Vogelkategorie?
> - Wie viele erfasste Arten haben den jeweiligen dokumentierten Schutzstatus?
> - Wie viele erfasste Arten gehören zu jeder Gattung oder Ordnung (biologischen Klassifizierungsgruppen)?

## Balkendiagramme erkunden

Balkendiagramme eignen sich gut, wenn du Datengruppen darstellen möchtest. Untersuchen wir die Vogelkategorien in diesem Datensatz, um herauszufinden, welche zahlenmäßig am häufigsten vertreten ist.

Erstelle in der Notebook-Datei ein einfaches Balkendiagramm.

✅ Verwende für die Zählung nach Kategorien alle 443 Artdatensätze. Eine verdächtige Spannweite macht die Kategorie einer Art nicht ungültig.

Wähle eine Menge mit einer eindeutigen Einheit. Zähle die Arten in jeder Kategorie, statt Längen und Massen zu stapeln, da diese nicht sinnvoll addiert werden können:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Viele Kategorienamen drängen sich auf der horizontalen Achse. Richte die Balken horizontal aus, damit die Beschriftungen besser lesbar sind, ohne die Zählwerte zu verändern.

✅ Beachte, dass du Pandas zur Verwaltung der Daten verwendest und Matplotlib anschließend die Diagramme erstellen lässt.

Da es viele Kategorien gibt, platziere ihre Beschriftungen auf der vertikalen Achse und verwende horizontale Balken:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![Kategorie und Länge](../../../../translated_images/de/category-counts-02.0b9a0a4de42275ae.webp)

Enten-/Gänse-/Wasservogel-Kategorie umfasst die meisten erfassten Arten: 45. Das bedeutet nicht, dass es in Minnesota die meisten einzelnen Vögel dieser Kategorie gibt; der Datensatz erfasst keine Häufigkeit. Füge die Kategorienzählungen neben dem Diagramm auch als Tabelle ein, damit Leserinnen und Leser die genauen Werte ablesen können, ohne sich auf die Abbildung verlassen zu müssen.

✅ Probiere weitere Zählungen mit diesem Datensatz aus. Überrascht dich etwas?

## Daten vergleichen

Du kannst unterschiedliche Vergleiche gruppierter Daten ausprobieren, indem du neue Achsen erstellst. Vergleiche die MaxLength eines Vogels anhand seiner Kategorie:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![Daten vergleichen](../../../../translated_images/de/category-length-02.7304bf519375c980.webp)

Vergleiche die Werte mit deinen Erwartungen zu diesen Vögeln, aber überprüfe die Tabelle, bevor du das Ergebnis akzeptierst. Ein plausibel wirkendes Diagramm beweist nicht, dass die zugrunde liegenden Messwerte korrekt sind.

Du kannst Balkendiagramme interessanter gestalten, indem du Daten überlagerst. Überlagern wir die minimale und maximale Länge für eine bestimmte Vogelkategorie:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Jede Kategorie hat einen Balken für ihre größte Maximallänge und einen weiteren für ihre kleinste Minimallänge. Diese Extremwerte können von unterschiedlichen Arten stammen, daher entspricht der Abstand nicht dem Wachstumsbereich eines einzelnen Vogels. Ältere Abbildungen zeigen frühere Versionen; verwende die explizite Aggregation und Legende im aktuellen Code.

![Überlagerte Werte](../../../../translated_images/de/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Herausforderung

Dieser Vogeldatensatz bietet zahlreiche Informationen über verschiedene Vogelarten innerhalb eines bestimmten Ökosystems. Suche im Internet nach weiteren Datensätzen zu Vögeln. Übe, Diagramme zu diesen Vögeln zu erstellen, um Fakten zu entdecken, die dir bisher nicht bekannt waren.

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Wiederholung und Selbststudium

In dieser ersten Lektion hast du erfahren, wie du Matplotlib zur Visualisierung von Mengen verwendest. Informiere dich über weitere Möglichkeiten, Datensätze zur Visualisierung zu nutzen. [Plotly](https://github.com/plotly/plotly.py) ist eine Bibliothek, die wir in diesen Lektionen nicht behandeln. Sieh dir also an, was sie zu bieten hat.

## Aufgabe

[Linien, Streudiagramme und Balken](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->