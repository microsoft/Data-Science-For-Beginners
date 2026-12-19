# Beziehungen visualisieren: Alles über Honig 🍯

|![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/de/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Beziehungen visualisieren – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

Setzen Sie unsere naturbezogenen Beispiele fort und untersuchen Sie anhand eines Datensatzes, der auf Daten des [Landwirtschaftsministeriums der Vereinigten Staaten](https://www.nass.usda.gov/About_NASS/index.php)basiert, die Beziehungen zwischen Honigproduktion, Anzahl der Bienenvölker, Ertrag und Preis. Die Zeilen beschreiben Bundesstaaten und Jahre, keine Honigsorten.

Der Datensatz umfasst 626 Beobachtungen von meldenden Bundesstaaten/und Jahren von 1998 bis 2012. Die Spalten enthalten die Anzahl der Bienenvölker, den Ertrag pro Bienenvolk, die Gesamtproduktion, die Lagerbestände, den Preis pro Pfund und den Produktionswert. Nicht jeder Bundesstaat ist in jedem Jahr vertreten.

Sie können untersuchen, wie sich Produktion und Preis innerhalb eines Bundesstaats verändern, oder den Ertrag pro Bienenvolk zwischen Bundesstaaten vergleichen. Der Zeitraum überschneidet sich mit Berichten über die [Koloniekollapsstörung](https://npic.orst.edu/envir/ccd.html), doch dieser Datensatz enthält keine direkten Messwerte zu dieser Störung, zu Krankheiten oder zur Gesundheit einzelner Bienen.

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Verwenden Sie `geom_point()` und `geom_line()` von ggplot2, um [statistische Zusammenhänge](https://ggplot2.tidyverse.org/)zu untersuchen. Beginnen Sie mit einzelnen Beobachtungen und fassen Sie anschließend die für eine Jahreslinie benötigten Werte ausdrücklich zusammen.

## Streudiagramme

Zeigen Sie mit einem Streudiagramm, wie sich der Honigpreis von Jahr zu Jahr und je Bundesstaat entwickelt hat. ggplot2 gruppiert die Daten der Bundesstaaten mithilfe von `ggplot` und `geom_point`praktischerweise und stellt Datenpunkte für kategorische und numerische Daten dar. 

Beginnen wir mit dem Import der Daten:

Starten Sie R im Verzeichnis dieser Lektion; `ggplot2` muss bereits installiert sein. Eine Anleitung finden Sie im [Leitfaden zur Einrichtung und Überprüfung von R](../README.md). Die 626 Beobachtungen umfassen 44 meldende Bundesstaaten im Zeitraum 1998–2012, wobei die Datenabdeckung je nach Jahr variiert. Die Produktion wird in Pfund, der Ertrag in Pfund pro Bienenvolk und die Preise in nominalen US-Dollar pro Pfund angegeben (nicht inflationsbereinigt). Dieser historische Datensatz kann weder Ursachen für Veränderungen der Bienengesundheit belegen noch die aktuelle Lage beschreiben.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Sie sehen, dass die Honigdaten mehrere interessante Spalten enthalten, darunter Jahr und Preis pro Pfund. Untersuchen wir diese Daten, gruppiert nach US-Bundesstaat:

| Bundesstaat | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Erstellen Sie ein einfaches Streudiagramm, um den Zusammenhang zwischen dem Preis pro Pfund Honig und dem US-Bundesstaat seiner Herkunft darzustellen. Machen Sie die `y` Achse hoch genug, damit alle Bundesstaaten angezeigt werden:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![Streudiagramm 1](../../../../../translated_images/de/scatter1.86b8900674d88b26.webp)

Ordnen Sie nun das Jahr einer kontinuierlichen Farbskala zu, um zu zeigen, wann die einzelnen Beobachtungen erfasst wurden:

> ✅ Erfahren Sie mehr über die wahrnehmungsbezogen gleichmäßigen [Viridis-Farbskalen](https://ggplot2.tidyverse.org/reference/scale_viridis.html), die auch bei verbreiteten Formen von Farbsehschwäche gut funktionieren.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![Streudiagramm 2](../../../../../translated_images/de/scatter2.4d1cbc693bad20e2.webp)

Prüfen Sie die tatsächlichen Werte eines Bundesstaats, statt sich nur auf die Farben zu verlassen. Arizonas nominaler Preis ist am Ende des Zeitraums höher als zu Beginn, steigt aber nicht jedes Jahr. Lassen Sie die Tabelle neben dem Diagramm stehen, damit sich die exakten Werte auf zugängliche Weise ablesen lassen:

| Bundesstaat | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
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


Eine weitere Möglichkeit, das Jahr darzustellen, ist die Punktgröße. Größere Punkte stehen für spätere Jahre, nicht für höhere Preise; die horizontale Position zeigt weiterhin den Preis. Lassen Sie die Größenlegende eingeblendet, damit diese Zuordnungen unterscheidbar bleiben.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Sie sehen, wie die Punkte allmählich größer werden.

![Streudiagramm 3](../../../../../translated_images/de/scatter3.722d21e6f20b3ea2.webp)

Könnten Veränderungen der Produktion die Preismuster erklären? Das ist eine Frage, die es zu untersuchen gilt, keine Schlussfolgerung. Anhand dieser Daten allein lassen sich weder Angebot, Nachfrage, Inflation, Änderungen der Datenerfassung noch Umwelteinflüsse voneinander trennen. Vergleichen Sie zunächst die jährlichen Zusammenfassungen.

## Liniendiagramme

Frage: Ist ein deutlicher jährlicher Anstieg des Honigpreises pro Pfund zu erkennen? Das lässt sich am einfachsten mit einem einzigen Liniendiagramm herausfinden:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` ist der ungewichtete Mittelwert der von den meldenden Bundesstaaten angegebenen Preise, kein gewichteter landesweiter Preis. `totalprod` und `numcol` sind die von den meldenden Bundesstaaten angegebenen Gesamtwerte; `yieldpercol` ist die Gesamtproduktion geteilt durch die Gesamtzahl der Bienenvölker. `geom_line()` verbindet diese ausdrücklich berechneten Jahreszusammenfassungen, ohne Glättung oder Konfidenzband. Ein Intervall um die Mittelwerte der Bundesstaaten würde die Unsicherheit eines landesweiten Gesamtwerts nicht messen.

Der mittlere Preis je Bundesstaat steigt über den gesamten Zeitraum im Allgemeinen, aber nicht jedes Jahr. Beispielsweise steigt er von ungefähr $1.37/lb im Jahr 2002 auf $1.49/lb im Jahr 2003 und fällt dann auf $1.28/lb im Jahr 2004. Auch die Anzahl der meldenden Bundesstaaten ändert sich 2004 von 44 auf 41.

![Liniendiagramm 1](../../../../../translated_images/de/line1.299b576fbb2a59e6.webp)

Ist die Honigproduktion der meldenden Bundesstaaten von 2002 bis 2003 gestiegen oder gesunken? Vergleichen Sie die Jahresgesamtwerte:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![Liniendiagramm 2](../../../../../translated_images/de/line2.3b18fcda7176ceba.webp)

Die Produktion steigt von 171.265.000 lb im Jahr 2002 auf 181.372.000 lb im Jahr 2003; in beiden Jahren meldeten 44 Bundesstaaten Daten. Sowohl die Produktion als auch der mittlere Preis der Bundesstaaten stiegen in diesem Zeitraum. Eine einfache Erklärung nach dem Muster „weniger Produktion bedeutet höheren Preis“ beschreibt diesen Vergleich nicht.

Dieser Vergleich zeigt nicht, wodurch die Preisänderung verursacht wurde. Untersuchen Sie als Nächstes die Beobachtungen auf Ebene der Bundesstaaten, um zu sehen, welche Muster in den Jahresgesamtwerten verborgen bleiben.

## Facettengitter

Ein **Facettengitter** wiederholt dasselbe Diagramm in separaten Feldern für Gruppen von Beobachtungen (hier: ein Jahr pro Feld). Verwenden Sie dieselben Achsenvariablen und Skalen, um Vergleiche zu erleichtern. ggplot2 stellt jede Beobachtung eines Bundesstaats/und Jahres als Punkt dar. Verbinden Sie unterschiedliche Bundesstaaten nicht mit einer Linie, da es entlang dieser Achse keine natürliche Reihenfolge gibt.

Erstellen Sie ein Facettengitter mit `facet_wrap` wie in der [Dokumentation von ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

empfohlen. In dieser Visualisierung können Sie den Ertrag pro Bienenvolk und die Anzahl der Bienenvölker Jahr für Jahr nebeneinander vergleichen; die Spalten sind dabei auf eine Umbruchbreite von 3 eingestellt:

![Facettengitter](../../../../../translated_images/de/facet.491ad90d61c2a7cc.webp)

Achten Sie auf Bundesstaaten mit ungewöhnlich vielen Bienenvölkern oder hohen Erträgen und prüfen Sie interessante Punkte anhand der Tabelle. Ähnlich aussehende Felder beweisen nicht, dass die Bedingungen unverändert geblieben sind.

## Diagramme mit zwei Linienachsen

Ein **Liniendiagramm mit zwei y-Achsen** verwendet eine gemeinsame horizontale Achse, weist aber jeder Datenreihe eine eigene vertikale Skala zu. Mit `par()` und `plot()` in R lassen sich die Gesamtzahl der Bienenvölker und der Ertrag pro Bienenvolk vergleichen, obwohl sie unterschiedliche Einheiten haben. Lesen Sie jede Linie anhand ihrer eigenen beschrifteten Achse ab:


```r
old_par <- par(mar=c(5, 4, 4, 4) + 0.3)
plot(annual$year, annual$numcol, col="blue", type="l",
     xlab="Year", ylab="Reporting-state colonies")
par(new=TRUE)
plot(annual$year, annual$yieldpercol, col="red", type="l",
     axes=FALSE, xlab="", ylab="")
axis(side=4, at=pretty(range(annual$yieldpercol)))
mtext("Colony-weighted yield (lb)", side=4, line=3)
legend("topright", c("Total colonies", "Weighted yield"), col=c("blue", "red"), lty=1)
par(old_par)
```

![überlagerte Diagramme](../../../../../translated_images/de/dual-line.fc4665f360a54018.webp)

Bei Diagrammen mit zwei Achsen werden die Skalen unabhängig voneinander gewählt; ihre Schnittpunkte bedeuten weder gleiche Werte noch einen ursächlichen Zusammenhang. Versuchen Sie stattdessen, zwei Diagramme vertikal auszurichten. Die historischen Abbildungen oben stammen aus der Zeit vor den ausdrücklich berechneten Gesamtwerten und den Streudiagrammen mit Facetten. Interpretieren Sie den aktuellen Code, den Zeitraum 1998–2012 und die wechselnde Abdeckung durch meldende Bundesstaaten – nicht die heutige Bienengesundheit.

Los geht’s, Bienen!!

🐝❤️

## 🚀 Herausforderung

In dieser Lektion haben Sie weitere Einsatzmöglichkeiten von Streudiagrammen und Liniendiagrammen kennengelernt, darunter Facettengitter. Fordern Sie sich selbst heraus und erstellen Sie ein Facettengitter mit einem anderen Datensatz, vielleicht einem, den Sie vor diesen Lektionen verwendet haben. Achten Sie darauf, wie lange die Erstellung dauert und wie sorgfältig Sie überlegen müssen, wie viele Felder Sie mit diesen Techniken zeichnen sollten.

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Wiederholung und Selbststudium

Liniendiagramme können einfach oder ziemlich komplex sein. Lesen Sie ein wenig in der [Dokumentation von ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) über die verschiedenen Möglichkeiten, sie zu erstellen. Versuchen Sie, die in dieser Lektion erstellten Liniendiagramme mit weiteren in der Dokumentation aufgeführten Methoden zu erweitern.

## Aufgabe

[Tauchen Sie in den Bienenstock ein](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->