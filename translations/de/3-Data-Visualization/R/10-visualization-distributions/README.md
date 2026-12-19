# Visualisierung von Verteilungen

|![Sketchnote zur Zusammenfassung von Verteilungen und Histogrammen](../../../../../translated_images/de/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualisierung von Verteilungen – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

In der vorherigen Lektion hast du verdächtige Flügelspannweiten untersucht und die Vogelgruppen nach Länge verglichen. Hier erkundest du, wie die Messwerte der aufgeführten Arten verteilt sind. Ein verdächtiger Wert sollte untersucht werden; ein Ausreißer ist nicht automatisch ein Fehler.

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Den Datensatz zu Vögeln erkunden

Eine weitere Möglichkeit, Daten zu untersuchen, besteht darin, ihre Verteilung zu betrachten, also wie die Daten entlang einer Achse angeordnet sind. Vielleicht möchtest du beispielsweise die allgemeine Verteilung der maximalen Flügelspannweite oder der maximalen Körpermasse der Vögel in Minnesota in diesem Datensatz kennenlernen. 

Starte R in diesem Unterrichtsverzeichnis mit `ggplot2` bereits installiert (siehe [Anleitung zur Einrichtung und Überprüfung von R](../README.md)). Behalte für Histogramme der Körpermasse alle Vögel bei: Der Filter aus Lektion 09, der nur Flügelspannweiten berücksichtigt, gilt nicht für die Körpermasse.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Im Allgemeinen kannst du dir die Verteilung von Daten schnell mit einem Streudiagramm ansehen, wie wir es in der vorherigen Lektion getan haben:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![maximale Länge nach Ordnung](../../../../../translated_images/de/max-length-per-order.e5b283d952c78c12.webp)

Jeder Punkt steht für die maximale Länge einer Art in Zentimetern, gruppiert nach biologischer Ordnung. Um zu sehen, wie viele Arten in einen bestimmten Messbereich fallen, verwende ein Histogramm.

## Mit Histogrammen arbeiten

Ein **Histogramm** teilt numerische Werte in Intervalle, sogenannte **Bins**, ein und zählt anschließend die Beobachtungen in jedem Intervall. Anders als bei einem Balkendiagramm mit benannten Kategorien folgt die horizontale Achse einer numerischen Skala. In ggplot2 zeichnet `geom_histogram()` diese Balken. Hier entspricht jede Zeile einer Art, nicht einem einzelnen Vogel.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![Verteilung im gesamten Datensatz](../../../../../translated_images/de/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Die maximale Körpermasse der meisten aufgeführten Arten liegt unter 2.000 g. Probiere 30 statt 10 Bins aus, um mehr Details zu sehen. Die Wahl der Bins verändert die Darstellung, nicht die zugrunde liegenden Beobachtungen:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![Verteilung mit 30 Bins](../../../../../translated_images/de/distribution-30bins.6a3921ea7a421bf7.webp)

Die gesamte Verteilung ist **rechtsschief**: die meisten Beobachtungen liegen im unteren Bereich, mit einem langen Ausläufer zu höheren Massen. Um kleinere Arten zu untersuchen, wähle eine Teilmenge aus – beschreibe den Filter aber eindeutig, denn das neue Diagramm stellt dann nicht mehr alle Arten dar.

Filtere deine Daten so, dass nur die Vögel mit einer maximalen Körpermasse von mehr als 1 und weniger als 60 Gramm übrig bleiben, und zeige 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![gefiltertes Histogramm](../../../../../translated_images/de/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Um zu allen 443 Arten zurückzukehren, verwende `data=birds` anstelle von `data=birds_filtered_1`. Behalte `aes(x=MaxBodyMass)` bei, um dieselbe Messgröße auszuwählen.

Das Histogramm bietet außerdem einige praktische Möglichkeiten, Farben und Beschriftungen anzupassen:

Ein **2D-Histogramm** teilt zwei numerische Achsen in rechteckige Bins ein. Die Farbe jedes Rechtecks zeigt, wie viele Beobachtungen in dieses Wertepaar fallen. Vergleiche die maximale Körpermasse in Gramm mit der maximalen Länge in Zentimetern:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Die Farbskala zeigt die Anzahl der Arten an, nicht die Stärke einer Korrelation. Sieh dir an, wo sich die Beobachtungen häufen, und prüfe anschließend, ob ein scheinbarer Zusammenhang bei unterschiedlichen Bin-Einstellungen bestehen bleibt.

![2D-Diagramm](../../../../../translated_images/de/2d-plot.c504786f439bd7eb.webp)

Histogramme eignen sich standardmäßig gut für numerische Daten. Was aber, wenn du Verteilungen anhand von Textdaten betrachten möchtest? 

## Den Datensatz untersuchen: Verteilungen anhand von Textdaten 

Dieser Datensatz enthält auch nützliche Informationen über die Kategorie und Gattung, Art und Familie der Vögel sowie ihren Erhaltungsstatus. Sehen wir uns diese Informationen zum Erhaltungsstatus genauer an. Wie verteilen sich die Vögel nach ihrem Erhaltungsstatus?

> ✅ Im Datensatz werden mehrere Abkürzungen zur Beschreibung des Erhaltungsstatus verwendet. Diese Abkürzungen stammen von der [IUCN-Roten Liste der bedrohten Arten](https://www.iucnredlist.org/), einer Organisation, die den Status von Arten erfasst.
> 
> - CR: vom Aussterben bedroht
> - EN: stark gefährdet
> - EX: ausgestorben
> - LC: nicht gefährdet
> - NT: potenziell gefährdet
> - VU: gefährdet

Gruppiere die minimalen Flügelspannweiten nach Erhaltungsstatus und verwende dabei gemeinsame Bin-Grenzen. Bei einem gestapelten Histogramm werden die Häufigkeiten übereinander addiert; bei einer Überlagerung werden transparente Balken übereinander gezeichnet, ohne ihre Höhen zu addieren. Behalte die ursprünglichen Statuscodes bei und ordne die Beschriftungen nach Namen zu, nicht nach ihrer zufälligen Reihenfolge.

```r
status_labels <- c(EX="Extinct", CR="Critically Endangered", EN="Endangered",
                   NT="Near Threatened", VU="Vulnerable", LC="Least Concern")
status_colors <- c(EX="red", CR="orange", EN="gold", NT="green", VU="blue", LC="grey")
bin_edges <- seq(min(birds_filtered_1$MinWingspan), max(birds_filtered_1$MinWingspan), length.out=21)
ggplot(data=birds_filtered_1, aes(x = MinWingspan, fill = ConservationStatus)) +
  geom_histogram(position="stack", breaks=bin_edges) +
  scale_fill_manual(name="Conservation status", values=status_colors, labels=status_labels) +
  labs(x="Minimum wingspan (cm)", y="Number of species")
```

![Flügelspannweite und Erhaltungsstatus zusammengeführt](../../../../../translated_images/de/wingspan-conservation-collation.4024e9aa6910866a.webp)

Die Teilmenge mit 193 Arten enthält LC=179, NT=10, VU=3 und EN=1. Die absoluten Häufigkeiten spiegeln größtenteils die LC-Gruppe wider; sie beweisen nicht, dass die Flügelspannweite den Erhaltungsstatus vorhersagt. Historische Abbildungen zeigen frühere Versionen; verwende die Bin-Beschriftungen und Gesamtzahlen des aktuellen Codes.

## Dichtekurven

Eine **Kerndichteschätzung (KDE)** erstellt eine geglättete Schätzung einer numerischen Verteilung. Die vertikale Achse zeigt die Wahrscheinlichkeitsdichte, nicht die Anzahl: Die Fläche unter einer normalisierten Kurve beträgt 1. Das hat nichts mit der Populationsdichte von Vögeln zu tun, für die die Anzahl einzelner Vögel pro Flächeneinheit erforderlich wäre.

Verwende `geom_density()` zur Schätzung der Verteilung der minimalen Flügelspannweite:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![Dichtekurve](../../../../../translated_images/de/density-plot.675ccf865b76c690.webp)

Die Kurve fasst dieselben Beobachtungen der minimalen Flügelspannweite zusammen wie das Histogramm, aber ihre Höhe lässt sich nicht direkt mit der Höhe eines Häufigkeitsbalkens vergleichen. Durch Glättung können Strukturen verborgen werden oder Werte außerhalb der gültigen Messgrenzen erscheinen. Schätze nun anhand der Beobachtungen die Verteilung der maximalen Körpermasse:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![Dichte der Körpermasse](../../../../../translated_images/de/bodymass-smooth.d31ce526d82b0a1f.webp)

Die **Bandbreite** steuert die Glättung. Eine kleinere `adjust` zeigt mehr lokale Schwankungen; ein größerer Wert glättet stärker. Keine der Einstellungen ist automatisch genauer:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![weniger geglättete Körpermasse](../../../../../translated_images/de/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Lies mehr über die verfügbaren Parameter für diesen Diagrammtyp und experimentiere damit!

Vergleiche die Verteilungen der Körpermasse nach biologischer Ordnung. Die Kurve jeder Gruppe hat eine Fläche von 1, daher vergleichst du die Formen und nicht die Gruppengrößen. Zeige neben dem Diagramm eine Häufigkeitstabelle, damit deutlich wird, wie viele Daten jeder Kurve zugrunde liegen:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Nur Gruppen mit mindestens fünf unterschiedlichen Beobachtungswerten erhalten eine Dichtekurve. Diese didaktische Einschränkung verhindert, dass eine glatte Kurve an eine einzelne Beobachtung angepasst wird; sie ist keine statistische Garantie. Untersuche kleine Gruppen stattdessen anhand von Punkten.
![Körpermasse nach Ordnung](../../../../../translated_images/de/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Herausforderung

Suche Beispiele für Histogramme aus einem anderen Fachgebiet. Welche Messgröße wird dargestellt, was zählt jeder Bin und wie beeinflusst die Bin-Breite die Aussage? Ein komplexeres Diagramm ist nicht automatisch nützlicher.

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Wiederholung und Selbststudium

Du hast `ggplot2` verwendet, um numerische Verteilungen zu vergleichen. Übe weiter mit `geom_density_2d()`, das Konturlinien der geschätzten Dichte zweier numerischer Variablen zeichnet. Lies die [Dokumentation](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) und vergleiche die Konturen mit einem Streudiagramm derselben Beobachtungen.

## Aufgabe

[Wende deine Kenntnisse an](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->