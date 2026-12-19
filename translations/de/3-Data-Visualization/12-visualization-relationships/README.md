# Beziehungen visualisieren: Alles über Honig 🍯

|![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/de/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Beziehungen visualisieren – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

Setze unsere naturbezogenen Beispiele fort und erkunde anhand eines Datensatzes, der aus Daten des [US-Landwirtschaftsministeriums](https://www.nass.usda.gov/About_NASS/index.php)abgeleitet wurde, die Zusammenhänge zwischen Honigproduktion, Anzahl der Bienenvölker, Ertrag und Preis. Die Zeilen beschreiben Bundesstaaten und Jahre, keine Honigsorten.

Dieser historische Datensatz umfasst 626 Beobachtungen aus 44 US-Bundesstaaten von 1998 bis 2012, mit einer Zeile pro meldendem Bundesstaat/und Jahr. Die Abdeckung variiert je nach Jahr. Die Preise sind nominale US-Dollar pro Pfund (und nicht inflationsbereinigt); die Produktion wird in Pfund und der Ertrag in Pfund pro Bienenvolk gemessen. Diese Beobachtungen können Zusammenhänge aufzeigen, aber weder belegen, wodurch sich die Bienengesundheit verändert hat, noch die heutige Situation beschreiben.

Du kannst untersuchen, wie Produktion und Preis innerhalb eines Bundesstaats variieren, oder den Ertrag pro Bienenvolk zwischen Bundesstaaten vergleichen. Der Zeitraum überschneidet sich mit Berichten über [das Colony-Collapse-Syndrom](https://npic.orst.edu/envir/ccd.html), aber dieser Datensatz enthält keine direkten Messwerte zu diesem Syndrom, zu Krankheiten oder zur Gesundheit einzelner Bienen.

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/22)

In dieser Lektion kannst du Seaborn verwenden, das du bereits kennengelernt hast und das sich gut zur Visualisierung von Beziehungen zwischen Variablen eignet. Besonders interessant ist die Verwendung von Seaborns `relplot` Funktion, mit der Streu- und Liniendiagramme schnell „[statistische Zusammenhänge](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)“ visualisieren können, sodass Datenwissenschaftler besser verstehen, wie Variablen miteinander zusammenhängen.

## Streudiagramme

Verwende ein Streudiagramm, um zu zeigen, wie sich der Honigpreis von Jahr zu Jahr und je Bundesstaat entwickelt hat. Seaborn gruppiert mithilfe von `relplot`, praktischerweise die Daten nach Bundesstaat und zeigt Datenpunkte für kategoriale und numerische Daten an. 

Beginnen wir mit dem Importieren der Daten und von Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Du siehst, dass die Honigdaten einige interessante Spalten enthalten, darunter Jahr und Preis pro Pfund. Untersuchen wir diese Daten gruppiert nach US-Bundesstaat:

| Bundesstaat | Anzahl der Bienenvölker | Ertrag pro Bienenvolk | Gesamtproduktion | Lagerbestände   | Preis pro Pfund | Produktionswert | Jahr |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Erstelle ein einfaches Streudiagramm, um den Zusammenhang zwischen dem Preis pro Pfund Honig und dem US-Bundesstaat seiner Herkunft zu zeigen. Mache die `y` Achse hoch genug, damit alle Bundesstaaten angezeigt werden:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![Streudiagramm 1](../../../../translated_images/de/scatter1.5e1aa5fd6706c5d1.webp)

Zeige nun dieselben Daten mit einem honigfarbenen Farbschema, um die Preisentwicklung im Laufe der Jahre zu veranschaulichen. Füge dazu einen Parameter „hue“ hinzu, der die Veränderung von Jahr zu Jahr zeigt:

> ✅ Wähle für geordnete Werte wie Jahre eine sequenzielle Farbpalette mit einem deutlichen Verlauf von hell nach dunkel. Siehe [Seaborns Anleitung zu Farbpaletten](https://seaborn.pydata.org/tutorial/color_palettes.html). Behalte eine Legende bei und biete eine tabellarische Alternative an; Farben allein sind nicht für alle Leser zugänglich.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![Streudiagramm 2](../../../../translated_images/de/scatter2.c0041a58621ca702.webp)

Prüfe die tatsächlichen Werte eines Bundesstaats, statt dich nur auf die Farben zu verlassen. Arizonas nominaler Preis liegt am Ende des Zeitraums höher als zu Beginn, steigt aber nicht jedes Jahr:

| Bundesstaat | Anzahl der Bienenvölker | Ertrag pro Bienenvolk | Gesamtproduktion | Lagerbestände  | Preis pro Pfund | Produktionswert | Jahr |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Eine andere Möglichkeit, das Jahr darzustellen, ist die Punktgröße statt der Farbe. Größere Punkte stehen für spätere Jahre, nicht für höhere Preise; die horizontale Position zeigt weiterhin den Preis. Eine Größenlegende erleichtert es, die beiden visuellen Kodierungen zu unterscheiden:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Du kannst sehen, wie die Punkte allmählich größer werden.

![Streudiagramm 3](../../../../translated_images/de/scatter3.3c160a3d1dcb36b3.webp)

Könnten Veränderungen in der Produktion helfen, Preismuster zu erklären? Das ist eine Frage, die untersucht werden sollte, keine Schlussfolgerung. Anhand dieser Daten allein lassen sich Angebot, Nachfrage, Inflation, Änderungen der Berichterstattung oder Umwelteinflüsse nicht voneinander unterscheiden. Beginne mit dem Vergleich der Jahreszusammenfassungen.

## Liniendiagramme

Frage: Steigt der Honigpreis pro Pfund von Jahr zu Jahr eindeutig an? Am einfachsten findest du das heraus, indem du ein einzelnes Liniendiagramm erstellst:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Der durchschnittliche Preis der Bundesstaaten steigt über den gesamten Zeitraum im Allgemeinen, aber nicht jedes Jahr. Zum Beispiel steigt er von etwa $1.37/pro Pfund im Jahr 2002 auf $1.49/pro Pfund im Jahr 2003 und fällt dann auf $1.28/pro Pfund im Jahr 2004. Auch die Zahl der meldenden Bundesstaaten verändert sich 2004 von 44 auf 41.

![Liniendiagramm 1](../../../../translated_images/de/line1.f36eb465229a3b1f.webp)

✅ Wir aggregieren die Daten ausdrücklich vor dem Erstellen des Diagramms: `mean_price` ist der ungewichtete Mittelwert der Preise der meldenden Bundesstaaten, kein nach Produktion gewichteter nationaler Preis. `totalprod` und `numcol` sind Summen über die meldenden Bundesstaaten. `yieldpercol` ist die Gesamtproduktion geteilt durch die Gesamtzahl der Bienenvölker (ein nach Anzahl der Bienenvölker gewichteter Ertrag). `estimator=None, errorbar=None` verhindert eine zweite Aggregation oder ein Bootstrap-Konfidenzband. Ein Intervall um den Mittelwert der Bundesstaaten würde keine Unsicherheit bezüglich einer nationalen Gesamtsumme ausdrücken. Siehe [Seaborns Anleitung zu relationalen Diagrammen](https://seaborn.pydata.org/tutorial/relational.html).

Ist die Honigproduktion der meldenden Bundesstaaten von 2002 auf 2003 gestiegen oder gesunken? Vergleiche die Jahressummen:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![Liniendiagramm 2](../../../../translated_images/de/line2.a5b3493dc01058af.webp)

Die Produktion steigt von 171.265.000 lb im Jahr 2002 auf 181.372.000 lb im Jahr 2003; in beiden Jahren meldeten 44 Bundesstaaten Daten. In diesem Zeitraum stiegen sowohl die Produktion als auch der durchschnittliche Preis der Bundesstaaten; die einfache Erklärung „weniger Produktion bedeutet einen höheren Preis“ beschreibt diesen Vergleich nicht.

Dieser Vergleich zeigt nicht, wodurch sich der Preis verändert hat. Untersuche als Nächstes die Beobachtungen auf Bundesstaatsebene, um zu sehen, welche Muster in den Jahressummen verborgen bleiben.

## Facettenraster

Ein **Facettenraster** zeigt dasselbe Diagramm in separaten Feldern für verschiedene Beobachtungsgruppen. Hier zeigt jedes Feld ein Jahr mit denselben Achsenvariablen und Skalen, was den Vergleich erleichtert. Fünfzehn Jahresfelder sind bereits eine ganze Menge: Teile die Daten nicht nach Bundesstaat und Jahr auf, wenn Leser dem Ergebnis dann nicht mehr folgen können.

Erstelle ein Facettenraster, indem du weiterhin `relplot` verwendest, wie empfohlen in [der Seaborn-Dokumentation](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Jeder Punkt ist eine Beobachtung für einen Bundesstaat/und ein Jahr. Verbinde verschiedene Bundesstaaten nicht mit einer Linie: Auf dieser Achse gibt es für sie keine natürliche Reihenfolge. Vergleiche den Ertrag und die Anzahl der Bienenvölker in jedem Jahr mit drei Facetten pro Zeile:

![Facettenraster](../../../../translated_images/de/facet.6a34851dcd540050.webp)

Achte auf Bundesstaaten mit ungewöhnlich vielen Bienenvölkern oder ungewöhnlich hohen Erträgen und überprüfe interessante Punkte anhand der Tabelle. Ähnlich aussehende Felder beweisen nicht, dass sich die Bedingungen nicht verändert haben.

## Diagramme mit zwei Linienachsen

Ein **Liniendiagramm mit zwei y-Achsen** verwendet eine gemeinsame horizontale Achse, aber für jede Datenreihe eine eigene vertikale Skala. Matplotlibs [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) ermöglicht dir, die Gesamtzahl der Bienenvölker mit dem Ertrag pro Bienenvolk zu vergleichen, obwohl sie unterschiedliche Einheiten haben. Lies jede Linie anhand ihrer eigenen beschrifteten Achse ab:

```python
fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(data=annual, x='year', y='numcol', ax=ax, estimator=None, errorbar=None,
             label='Reporting-state colonies', legend=False)
ax.set(xlabel='Year', ylabel='Total colonies', title='Honey production, 1998–2012')

ax2 = ax.twinx()
sns.lineplot(data=annual, x='year', y='yieldpercol', ax=ax2, color='r',
             estimator=None, errorbar=None, label='Colony-weighted yield', legend=False)
ax2.set_ylabel('Yield per colony (lb)')
ax.figure.legend();
```

![überlagerte Diagramme](../../../../translated_images/de/dual-line.a4c28ce659603fab.webp)

Bei zwei Achsen werden die Skalen unabhängig voneinander gewählt: Schnittpunkte bedeuten weder gleiche Werte noch einen ursächlichen Zusammenhang. Versuche als weniger mehrdeutige Alternative separate, vertikal ausgerichtete Diagramme. Die historischen Abbildungen oben veranschaulichen frühere Versionen; die ausführbaren Beispiele zeigen jetzt ausdrücklich die Summen der meldenden Bundesstaaten, den gewichteten Ertrag und Streudiagramme mit Facetten. Interpretiere nur den Zeitraum von 1998 bis 2012 und prüfe `annual['states']` Änderungen bei der Datenabdeckung.

Los, Bienen, los!!

🐝❤️

## 🚀 Herausforderung

In dieser Lektion hast du mehr über weitere Einsatzmöglichkeiten von Streudiagrammen und Liniendiagrammen mit mehreren Teilfeldern erfahren, darunter Facettenraster. Fordere dich selbst heraus, indem du mit einem anderen Datensatz ein Facettenraster erstellst – vielleicht mit einem Datensatz, den du vor diesen Lektionen verwendet hast. Achte darauf, wie lange die Erstellung dauert und wie sorgfältig du überlegen musst, wie viele Raster du mit diesen Techniken zeichnen solltest.

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Wiederholung und Selbststudium

Liniendiagramme können einfach oder ziemlich komplex sein. Lies ein wenig in der [Seaborn-Dokumentation](https://seaborn.pydata.org/generated/seaborn.lineplot.html) über die verschiedenen Möglichkeiten, sie zu erstellen. Versuche, die Liniendiagramme aus dieser Lektion mit weiteren in der Dokumentation aufgeführten Methoden zu verbessern.

## Aufgabe

[Tauche in den Bienenstock ein](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->