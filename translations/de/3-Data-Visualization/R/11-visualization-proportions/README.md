# Proportionen visualisieren

|![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/de/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Proportionen visualisieren – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

In dieser Lektion visualisierst du **Anteile**: Kategorieanzahlen geteilt durch die Gesamtzahl der Beobachtungen. Der Agaricus-/Lepiota-Pilzdatensatz enthält 8.124 hypothetische Stichproben mit 23 Spalten. Die Anzahl der Zeilen entspricht weder der Anzahl unterschiedlicher Arten noch einer Schätzung ihrer Häufigkeit in der Natur.

Diese Stichproben dienen dem Erlernen der Datenanalyse und nicht der Entscheidung, ob ein echter Pilz essbar ist. Du vergleichst drei Möglichkeiten, Teile eines Ganzen darzustellen:

- Kreisdiagramme 🥧
- Ringdiagramme 🍩
- Waffeldiagramme 🧇

> 💡 Nutze die ggplot2-Beispiele in dieser Lektion, um den Pilzdatensatz zu erkunden. Microsofts [Charticulator-Repository](https://github.com/microsoft/charticulator) ist archiviert; die zugehörigen historischen Tutorials sind kein erforderlicher oder gepflegter Lernpfad.

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Lerne deine Pilze kennen 🍄

Starte R in diesem Lektionsverzeichnis mit `ggplot2` und `dplyr` bereits installiert; siehe die [Anleitung zur R-Einrichtung und -Validierung](../README.md). Diese hypothetischen Pilzstichproben dienen dem Erlernen der Analyse, nicht der sicheren Bestimmung oder der Einschätzung der Essbarkeit. Importieren wir sie:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Eine Tabelle mit einigen interessanten Daten für die Analyse wird ausgegeben:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Giftig | Gewölbt    | Glatt      | Braun     | Druckstellen | Stechend | Frei            | Dicht        | Schmal    | Schwarz      | Vergrößernd   | Gleich      | Glatt                   | Glatt                   | Weiß                  | Weiß                  | Teilweise   | Weiß      | Eins         | Herabhängend   | Schwarz             | Verstreut  | Städtisch   |
| Essbar    | Gewölbt    | Glatt      | Gelb    | Druckstellen | Mandel  | Frei            | Dicht        | Breit     | Schwarz      | Vergrößernd   | Keulenförmig       | Glatt                   | Glatt                   | Weiß                  | Weiß                  | Teilweise   | Weiß      | Eins         | Herabhängend   | Braun             | Zahlreich   | Gräser |
| Essbar    | Glockenförmig      | Glatt      | Weiß     | Druckstellen | Anis   | Frei            | Dicht        | Breit     | Braun      | Vergrößernd   | Keulenförmig       | Glatt                   | Glatt                   | Weiß                  | Weiß                  | Teilweise   | Weiß      | Eins         | Herabhängend   | Braun             | Zahlreich   | Wiesen |
| Giftig | Gewölbt | Schuppig | Weiß | Druckstellen | Stechend | Frei | Dicht | Schmal | Braun | Vergrößernd | Gleich | Glatt | Glatt | Weiß | Weiß | Teilweise | Weiß | Eins | Herabhängend | Schwarz | Verstreut | Städtisch |
| Essbar | Gewölbt | Glatt | Grün | Keine Druckstellen | Keine | Frei | Gedrängt | Breit | Schwarz | Sich verjüngend | Gleich | Glatt | Glatt | Weiß | Weiß | Teilweise | Weiß | Eins | Vergänglich | Braun | Reichlich | Gräser |
| Essbar | Gewölbt | Schuppig | Gelb | Druckstellen | Mandel | Frei | Dicht | Breit | Braun | Vergrößernd | Keulenförmig | Glatt | Glatt | Weiß | Weiß | Teilweise | Weiß | Eins | Herabhängend | Schwarz | Zahlreich | Gräser |
      
Die Spalten beschreiben Kategorien als Text. Um Anteile darzustellen, zählst du die Zeilen in jeder Kategorie; du musst den Kategorienamen keine willkürlichen Zahlen zuweisen. `names()` listet die Spaltennamen und nicht ihre Datentypen auf. Standardmäßig `read.csv()` ersetzt Bindestriche in Spaltennamen durch Punkte. Deshalb verwendet der Code `cap.color` anstelle von `cap-color`:

```r
names(mushrooms)
```

Die Ausgabe lautet:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

Gruppiere die Zeilen nach der `class` Spalte und verwende dann `n()` um die Stichproben in jeder Gruppe zu zählen:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Gib die neue Zusammenfassung aus `grouped`; die ursprünglichen Zeilen in `mushrooms` sind weiterhin verfügbar:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Essbar | 4208 |
| Giftig| 3916 |



Wenn du die Klassenkategorien in der Reihenfolge dieser Tabelle anordnest, kannst du ein Kreisdiagramm erstellen. 

## Kreisdiagramm!

Ein **Kreisdiagramm** teilt einen Kreis in Segmente auf, deren Größe den Anzahlen entspricht. Die beiden Klassen bilden zusammen eine Gesamtmenge von 8.124 Stichproben: 51,8 % sind essbar und 48,2 % giftig. Zeige die Tabelle neben dem Diagramm, damit die Lesenden die Werte nicht anhand der Segmentwinkel schätzen müssen.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Voilà, ein Kreisdiagramm, das die Anteile dieser Daten für die beiden Pilzklassen zeigt. Es ist sehr wichtig, die Beschriftungen in der richtigen Reihenfolge anzugeben. Überprüfe daher unbedingt die Reihenfolge, in der das Beschriftungsarray erstellt wird.!

![Kreisdiagramm](../../../../../translated_images/de/pie1-wb.685df063673751f4.webp)

## Ringdiagramme!

Ein visuell etwas interessanteres Kreisdiagramm ist ein Ringdiagramm, also ein Kreisdiagramm mit einem Loch in der Mitte. Sehen wir uns unsere Daten mit dieser Methode an.

Sieh dir die verschiedenen Lebensräume an, in denen Pilze wachsen:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Die Ausgabe lautet:

| habitat| count |
| --------- | --------- |
| Gräser    | 2148 |
| Blätter| 832 |
| Wiesen    | 292 |
| Wege| 1144 |
| Städtisch    | 368 |
| Abfall| 192 |
| Wald| 3148 |


Hier gruppierst du deine Daten nach Lebensraum. Es sind sieben aufgeführt; verwende sie als Beschriftungen für dein Ringdiagramm:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![Ringdiagramm](../../../../../translated_images/de/donut-wb.34e6fb275da9d834.webp)

Dieser Code verwendet nur ggplot2: Ein gestapeltes Säulendiagramm wird in Polarkoordinaten zu einem Ring. Die Beschriftungen stammen aus derselben Lebensraumspalte wie die Anzahlen.

Bei sieben Kategorien ist ein beschriftetes horizontales Balkendiagramm oft leichter zu vergleichen als Segmente. Zeige die Tabelle mit den Anzahlen der Lebensräume zusammen mit einem der beiden Diagramme, damit die Werte auch ohne Rückgriff auf Farben verfügbar bleiben.

Nachdem du nun weißt, wie du deine Daten gruppierst und anschließend als Kreis- oder Ringdiagramm darstellst, kannst du weitere Diagrammtypen erkunden. Probiere ein Waffeldiagramm aus – eine andere Möglichkeit, Mengen darzustellen.

## Waffeldiagramme!

Ein Waffeldiagramm stellt Anteile als Raster aus Quadraten dar. Wir können es mit dem bereits geladenen ggplot2 erstellen, ohne während der Analyse ein weiteres Paket zu installieren.

Wähle einen Teil deiner Daten aus, den du gruppieren möchtest:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Erstelle ein Waffeldiagramm, indem du Beschriftungen erstellst und anschließend deine Daten gruppierst:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

Bei der Methode der größten Reste werden zunächst ganze Kacheln vergeben; die übrigen Kacheln gehen dann an die größten Bruchteile. Die 1.000 Kacheln ergeben zusammen 100 %; der Anteil jeder Kategorie weicht um weniger als eine Kachel von ihrem exakten Wert ab. Die Farbnamen sind den Kategorien zugeordnet und nicht einer angenommenen Sortierreihenfolge.

![Waffeldiagramm](../../../../../translated_images/de/waffle.aaa75c5337735a6e.webp)

Du hast drei Möglichkeiten kennengelernt, Teile eines Ganzen darzustellen. Prüfe vor der Auswahl, ob sich die Kategorien nicht überschneiden und ob ihre Anzahlen der angegebenen Gesamtzahl entsprechen. Halte die exakten Anzahlen bereit und verwende ein Balkendiagramm, wenn präzise Vergleiche wichtiger sind als die Darstellung von Anteilen eines Ganzen.

## 🚀 Herausforderung

Vergleiche mit ggplot2 dieselben Kategorieanzahlen in einem Kreis- und einem Balkendiagramm. Verwende durchgehend dieselben Kategorienamen und Farben und erkläre, mit welchem Diagramm sich kleine Unterschiede leichter vergleichen lassen.

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Wiederholung und Selbststudium

Manchmal ist nicht klar, wann ein Kreis-, Ring- oder Waffeldiagramm verwendet werden sollte. Hier sind einige Artikel zu diesem Thema:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Recherchiere selbst weiter, um mehr über diese knifflige Entscheidung zu erfahren.

## Aufgabe

[Probiere es in Excel aus](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->