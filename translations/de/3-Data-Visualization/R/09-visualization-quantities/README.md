# Visualisierung von Größen

|![Sketchnote mit einer Zusammenfassung von Möglichkeiten zur Visualisierung von Größen](../../../../../translated_images/de/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualisierung von Größen – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

In dieser Lektion verwendest du R, um Messwerte und Kategorien in einem Datensatz zu Vogelarten aus Minnesota zu vergleichen. Jede der 443 Zeilen beschreibt eine Art, keinen einzelnen Vogel und keine Bestandserhebung. Außerdem untersuchst du verdächtige Messwerte, statt anzunehmen, dass ein vorbereiteter Datensatz fehlerfrei ist.

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Flügelspannweite mit ggplot2 untersuchen

Eine hervorragende Bibliothek zum Erstellen einfacher und anspruchsvoller Diagramme und Plots verschiedenster Art ist [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Allgemein umfasst das Plotten von Daten mit diesen Bibliotheken, die gewünschten Teile deines Dataframes auszuwählen, nötige Transformationen an den Daten vorzunehmen, die Werte für die x- und y-Achse zuzuweisen, den gewünschten Plottyp festzulegen und den Plot anschließend anzuzeigen.

`ggplot2` folgt der [Grammatik der Grafiken](https://en.wikipedia.org/wiki/Ggplot2): einer Methode, ein Diagramm als Daten, visuelle Zuordnungen und Ebenen zu beschreiben. Eine **ästhetische Zuordnung** verknüpft eine Spalte mit einer visuellen Eigenschaft, etwa der horizontalen Position oder der Farbe. Eine **Geometrie** legt die darzustellenden Markierungen fest, etwa Punkte, Linien oder Balken.

> ✅ Plot = Daten + Ästhetik + Geometrie
>
> - Daten beziehen sich auf den Datensatz
> - Ästhetik gibt an, welche Variablen untersucht werden (x- und y-Variablen)
> - Geometrie bezieht sich auf den Plottyp (Liniendiagramm, Balkendiagramm usw.)

Wähle die passende Geometrie (Plottyp) entsprechend deinen Daten und der Geschichte, die du mit dem Plot erzählen möchtest. 

> - Trends im Zeitverlauf analysieren: Linie
> - Kategorienwerte vergleichen: Balken oder Säulen
> - Anteile am Ganzen zeigen: Kreisdiagramm
> - Numerische Verteilungen zeigen: Histogramm oder Boxplot
> - Beziehungen zwischen zwei Messwerten zeigen: Streudiagramm

✅ Du kannst dir auch diesen beschreibenden [Spickzettel](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) für ggplot2 ansehen.

## Erstelle ein Liniendiagramm zu den Flügelspannweiten der Vögel

Öffne die R-Konsole mit dem Verzeichnis dieser Lektion als Arbeitsverzeichnis und importiere den Datensatz. Bereite R zuvor mit `ggplot2` und `dplyr` vor, wobei du die von deiner Institution genehmigte Paketquelle verwendest. In keinem Beispiel werden Pakete installiert; siehe die [R-Validierungsanleitung](../README.md).
> Hinweis: Der Datensatz liegt im Stammverzeichnis dieses Repositorys im `/data` Ordner.

Importieren wir den Datensatz und sehen uns die ersten Zeilen an. R's `head()` zeigt standardmäßig sechs Zeilen an; die Tabelle unten enthält einen Auszug mit fünf Zeilen.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Der Tabellenanfang enthält eine Mischung aus Texten und Zahlen:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Stellen wir die Werte der maximalen Flügelspannweite dar. Längen und Flügelspannweiten werden in Zentimetern angegeben (cm), die Körpermasse in Gramm (g). Verdächtige Werte untersuchen wir weiter unten.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Hier lädst du das bereits installierte `ggplot2` Paket mit `library("ggplot2")`. `ggplot()` legt den Datensatz und die Achsenvariablen fest; `geom_line()` fügt eine Linie hinzu. Vogelnamen bilden keine Zeitreihe, daher dient diese erste Linie der Untersuchung der Werte und ist kein Beleg für einen Trend.

![MaxWingspan-lineplot](../../../../../translated_images/de/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Was fällt dir sofort auf? Es scheint mindestens einen Ausreißer zu geben – das ist eine ganz schön große Flügelspannweite! Eine Flügelspannweite von über 2.000 Zentimetern entspricht mehr als 20 Metern – streifen etwa Pterodaktylen durch Minnesota? Finden wir es heraus.

Du könntest die Messwerte in Excel sortieren, um diese ungewöhnlichen Werte zu finden. Untersuche sie hier direkt im Plot weiter; korrigiere sie nicht, ohne Quelle und Einheiten zu prüfen.

Füge der x-Achse Beschriftungen hinzu, damit erkennbar ist, um welche Vögel es sich handelt:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Wir geben den Winkel in `theme` an und legen die Beschriftungen der x- und y-Achse in `xlab()` bzw. `ylab()` fest. Das `ggtitle()` gibt dem Diagramm einen Namen/Plot.

![MaxWingspan-lineplot-improved](../../../../../translated_images/de/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Selbst wenn die Beschriftungen um 45 Grad gedreht sind, gibt es zu viele, um sie lesen zu können. Versuchen wir eine andere Vorgehensweise: Beschrifte nur die Ausreißer und platziere die Beschriftungen innerhalb des Diagramms. Mit einem Streudiagramm ist mehr Platz für die Beschriftungen:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Was ist hier los? Du hast die Funktion `geom_point()` verwendet, um Streupunkte darzustellen. Damit hast du Beschriftungen für Vögel hinzugefügt, deren `MaxWingspan > 500` und außerdem die Beschriftungen der x-Achse ausgeblendet, damit der Plot übersichtlicher wird. 

Was stellst du fest?

![MaxWingspan-scatterplot](../../../../../translated_images/de/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filtere deine Daten

Der Weißkopfseeadler und der Präriefalke haben ungewöhnlich große erfasste Flügelspannweiten. Ein **Ausreißer** ist ein Wert, der deutlich von den meisten anderen Werten abweicht; er kann auf eine Verwechslung der Einheiten, einen Erfassungsfehler oder eine tatsächliche Beobachtung zurückzuführen sein. Das Diagramm allein kann uns nicht sagen, was davon zutrifft. Erstelle einen separaten Dataframe mit Flügelspannweiten unter 500 cm, um die übrigen Werte zu vergleichen:

```r
birds_filtered <- subset(birds, MaxWingspan < 500)

ggplot(data=birds_filtered, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  ylab("Wingspan (CM)") +
  xlab("Birds") +
  ggtitle("Max Wingspan in Centimeters") + 
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) +
  theme(axis.text.x=element_blank(), axis.ticks.x=element_blank())
```

Wir haben für diese Darstellung der Flügelspannweiten einen separaten Dataframe `birds_filtered` erstellt. Bewahre die ursprünglichen `birds` Daten für Zählungen und andere Messwerte auf: Eine verdächtige Flügelspannweite macht die Kategorie oder Masse eines Vogels nicht ungültig. Prüfe die Einheiten anhand der Quelle, bevor du eine Beobachtung korrigierst oder entfernst.

![MaxWingspan-scatterplot-improved](../../../../../translated_images/de/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Da sich die übrigen Flügelspannweiten jetzt leichter vergleichen lassen, kehren wir für andere Fragestellungen zum vollständigen Datensatz zurück.

Linien- und Streudiagramme können zwar Informationen über Datenwerte und deren Verteilungen zeigen, aber wir wollen die im Datensatz enthaltenen Werte betrachten. Du könntest Visualisierungen erstellen, um die folgenden Fragen zu Größen zu beantworten:

> - Wie viele aufgeführte Arten gehören zu jeder Vogelkategorie?
> - Wie viele aufgeführte Arten haben jeweils welchen erfassten Schutzstatus?
> - Wie viele aufgeführte Arten gehören zu jeder Gattung oder Ordnung (biologischen Klassifikationsgruppen)?

## Balkendiagramme untersuchen

Balkendiagramme sind praktisch, wenn du Datengruppen darstellen möchtest. Untersuchen wir die Vogelgruppen in diesem Datensatz, um herauszufinden, welche zahlenmäßig am häufigsten vorkommt.
Zählen wir die Arten im ursprünglichen Datensatz. Staple nicht Längen, Massen und Flügelspannweiten übereinander: Ihre unterschiedlichen Einheiten lassen sich nicht sinnvoll addieren.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Die Funktion [dplyr `count()` gibt](https://dplyr.tidyverse.org/reference/count.html) eine Zeile pro Kategorie zurück. `geom_col()` verwendet diese Anzahlen als Balkenhöhen. Zusammengenommen ergeben sie alle 443 Arten.

Die Kategorienamen drängen sich auf der horizontalen Achse. Wir können sie lesbarer machen, ohne die Anzahlen zu verändern.

Da es viele Kategorien gibt, platziere ihre Beschriftungen auf der vertikalen Achse und verwende horizontale Balken:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` zählt die Zeilen für jede Kategorie und `sort = TRUE` ordnet die Anzahlen von der größten zur kleinsten. Durch das Festlegen der Faktorstufen bleibt diese Kategorienreihenfolge im Diagramm erhalten. `coord_flip()` vertauscht die Achsen, sodass horizontale Balken entstehen.

![category-length](../../../../../translated_images/de/category-length.7e34c296690e85d6.webp)

Die Kategorie Ducks/Geese/Waterfowl hat mit 45 die meisten aufgeführten Arten. Das bedeutet nicht, dass sie die meisten einzelnen Vögel in Minnesota umfasst; der Datensatz erfasst keine Bestandsgröße. Füge `birds_count` als Tabelle neben dem Diagramm hinzu, damit Leser die genauen Werte ablesen können, ohne sich auf die Grafik verlassen zu müssen.

✅ Probiere weitere Zählungen mit diesem Datensatz aus. Überrascht dich etwas?

## Daten vergleichen

Du kannst verschiedene Vergleiche gruppierter Daten ausprobieren, indem du neue Achsen erstellst. Vergleiche die MaxLength eines Vogels anhand seiner Kategorie:

```r
birds_grouped <- birds %>%
  group_by(Category) %>%
  summarise(
  MaxLength = max(MaxLength, na.rm = T),
  MinLength = min(MinLength, na.rm = TRUE),
  .groups = "drop"
           ) %>%
  arrange(Category)
  
ggplot(birds_grouped,aes(Category,MaxLength))+geom_bar(stat="identity")+coord_flip()
```

Wir fassen die ursprünglichen `birds` Daten nach `Category`zusammen: die größte maximale und die kleinste minimale Länge jeder Kategorie, in Zentimetern. Diese beiden Extremwerte können zu verschiedenen Arten gehören; sie geben nicht die Spannweite eines einzelnen Vogels an.

![Daten vergleichen](../../../../../translated_images/de/comparingdata.f486a450d61c7ca5.webp)

Vergleiche die Werte mit deinen Erwartungen an diese Vögel, aber überprüfe die Tabelle, bevor du das Ergebnis akzeptierst. Ein plausibel aussehendes Diagramm beweist nicht, dass die zugrunde liegenden Messwerte korrekt sind.

Du kannst Balkendiagramme durch das Übereinanderlegen von Daten interessanter gestalten. Legen wir die minimale und maximale Länge für eine bestimmte Vogelkategorie übereinander:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![übereinandergelegte Werte](../../../../../translated_images/de/superimposed-values.5363f0705a1da416.webp)

Der blaue Balken zeigt die größte erfasste Maximallänge der Kategorie; Orange zeigt ihre kleinste erfasste Minimallänge. Die Balken liegen übereinander und werden nicht addiert. Gib diese Werte in einer Tabelle an und erläutere die Farben, damit Leser nicht erschließen müssen, was die beiden Balken bedeuten.

## 🚀 Herausforderung

Dieser Vogeldatensatz bietet eine Fülle von Informationen über verschiedene Vogelarten in einem bestimmten Ökosystem. Suche im Internet nach weiteren Datensätzen zu Vögeln. Übe, Diagramme und Grafiken zu diesen Vögeln zu erstellen, um Fakten zu entdecken, die dir bisher nicht bekannt waren.

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Wiederholung und Selbststudium

Du hast `ggplot2` zur Visualisierung von Größen verwendet. Wenn du optional weiterüben möchtest, erkunde eine andere Visualisierungsbibliothek, zum Beispiel [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) oder [Plotly](https://github.com/plotly/plotly.R#readme), und vergleiche, wie sie dieselben Daten darstellt.

## Aufgabe

[Linien-, Streu- und Balkendiagramme](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->