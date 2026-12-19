# Aussagekräftige Visualisierungen erstellen

|![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/de/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Aussagekräftige Visualisierungen – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

> „Wenn man die Daten lange genug foltert, gestehen sie alles“ – [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Eine der grundlegenden Fähigkeiten von Data Scientists ist es, aussagekräftige Datenvisualisierungen zu erstellen, die helfen, Fragen zu beantworten, die sich Ihnen stellen. Bevor Sie Ihre Daten visualisieren, müssen Sie sicherstellen, dass sie bereinigt und aufbereitet wurden, wie Sie es in den vorherigen Lektionen getan haben. Danach können Sie entscheiden, wie Sie die Daten am besten präsentieren.

In dieser Lektion wiederholen Sie:

1. wie Sie den passenden Diagrammtyp auswählen
2. wie Sie irreführende Diagramme vermeiden
3. wie Sie mit Farben arbeiten
4. wie Sie Ihre Diagramme für gute Lesbarkeit gestalten
5. wann Animationen oder 3D hilfreich sind und wann sie die Daten verschleiern
6. wie Sie eine kreative Visualisierung erstellen

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Den passenden Diagrammtyp auswählen

In den vorherigen Lektionen haben Sie mit ggplot2 und Base R Diagramme erstellt. Wählen Sie den [passenden Diagrammtyp](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) für Ihre Fragestellung anhand dieser Tabelle:

| Sie möchten:               | Verwenden Sie:                 |
| -------------------------- | ------------------------------- |
| Datentrends im Zeitverlauf darstellen | Liniendiagramm                            |
| Kategorien vergleichen         | Balkendiagramm mit Nullpunkt als Basis        |
| Summen und Teile vergleichen   | Balken- oder gestapeltes Balkendiagramm                |
| Zusammenhänge darstellen         | Punktdiagramm; verwenden Sie Facetten, um Gruppen zu vergleichen |
| Verteilungen darstellen         | Histogramm, Boxplot oder Violinplot          |
| Anteile darstellen           | Balkendiagramm; Kreis-, Ring- oder Waffeldiagramm für wenige Teile eines Ganzen |

> ✅ Wandeln Sie numerischen Text vor dem Plotten in Zahlen um und überprüfen Sie Einheiten und fehlende Werte. Verbinden Sie Beobachtungen nur dann mit Linien, wenn dies inhaltlich sinnvoll ist, etwa bei einer zeitlichen Abfolge; Kategorienamen bilden nicht automatisch eine kontinuierliche Skala.

## Irreführung vermeiden

Auch wenn Data Scientists sorgfältig den passenden Diagrammtyp für die jeweiligen Daten auswählen, gibt es viele Möglichkeiten, Daten so darzustellen, dass sie einen bestimmten Standpunkt belegen – oft auf Kosten der Aussagekraft der Daten selbst. Es gibt viele Beispiele für irreführende Diagramme und Infografiken!

[![How Charts Lie von Alberto Cairo](../../../../../translated_images/de/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Klicken Sie auf das Bild oben, um einen Konferenzvortrag über irreführende Diagramme anzusehen

Dieses Diagramm kehrt die X-Achse um und vermittelt so anhand des Datums das Gegenteil der Wahrheit:

![schlechtes Diagramm 1](../../../../../translated_images/de/bad-chart-1.596bc93425a8ac30.webp)

[Dieses Diagramm](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) ist noch irreführender, denn der Blick wird nach rechts gelenkt, sodass man schlussfolgert, dass die COVID-Fälle in den verschiedenen Countys im Laufe der Zeit zurückgegangen sind. Wenn man sich die Datumsangaben genauer ansieht, stellt man jedoch fest, dass sie neu angeordnet wurden, um diesen irreführenden Abwärtstrend zu erzeugen.

![schlechtes Diagramm 2](../../../../../translated_images/de/bad-chart-2.62edf4d2f30f4e51.webp)

Dieses Beispiel verwendet Farben und eine umgekehrte vertikale Achse: Höhere Todeszahlen erscheinen weiter unten auf der Seite. Dadurch kann ein Anstieg wie ein Rückgang wirken. Allein die zeitliche Einordnung eines Gesetzes im Diagramm belegt nicht, dass das Gesetz eine Veränderung verursacht hat:

![schlechtes Diagramm 3](../../../../../translated_images/de/bad-chart-3.e201e2e915a230bc.webp)

Dieses seltsame Diagramm zeigt auf urkomische Weise, wie sich Anteile manipulieren lassen:

![schlechtes Diagramm 4](../../../../../translated_images/de/bad-chart-4.8872b2b881ffa96c.webp)

Eine **Scheinkorrelation** ist ein scheinbarer statistischer Zusammenhang, der keinen bedeutsamen kausalen Zusammenhang belegt. [Spurious Correlations](https://tylervigen.com/spurious-correlations) veranschaulicht dies anhand voneinander unabhängiger Zeitreihen, etwa Scheidungsraten und Margarinekonsum. Eine Reddit-Gruppe sammelt außerdem [irreführende oder verwirrende Diagramme](https://www.reddit.com/r/dataisugly/top/?t=all).

Es ist wichtig zu verstehen, wie leicht man sich durch irreführende Diagramme täuschen lässt. Selbst wenn Data Scientists gute Absichten haben, kann die Wahl eines ungeeigneten Diagrammtyps – etwa eines Kreisdiagramms mit zu vielen Kategorien – irreführend sein.

## Farben

Anhand des oben gezeigten Diagramms zu „Waffengewalt in Florida“ haben Sie gesehen, wie Farben eine zusätzliche Bedeutungsebene in Diagramme einbringen können – insbesondere bei Diagrammen, die nicht mit Bibliotheken wie ggplot2 und RColorBrewer erstellt wurden, die verschiedene geprüfte Farbbibliotheken und Paletten enthalten. Wenn Sie ein Diagramm von Hand erstellen, sollten Sie sich ein wenig mit [Farbtheorie](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Verlassen Sie sich nicht allein auf Farben. Verwenden Sie direkte Beschriftungen, unterscheidbare Markierungsformen oder Linienstile, ausreichenden Kontrast sowie eine Textzusammenfassung oder Datentabelle. QuickInfos sollten Informationen ergänzen, nicht ersetzen, die auch ohne Darüberfahren mit dem Mauszeiger verfügbar sind.

Die Bedeutung von Farben hängt von Kultur und Kontext ab; Rot bedeutet nicht immer Gefahr und Grün nicht immer Erfolg. Erläutern Sie die Zuordnung mit Beschriftungen, statt zu erwarten, dass Leserinnen und Leser sie selbst erschließen.

Wählen Sie eine Palette passend zum Variablentyp:

| Variable | Palette | Beispiel |
| --- | --- | --- |
| Ungeordnete Kategorien | Unterschiedliche Farben ohne angedeutete Rangfolge | Vogelarten |
| Geordnete numerische Werte | Sequenziell: ein klarer Verlauf von hell nach dunkel | Produktion von niedrig bis hoch |
| Werte um einen aussagekräftigen Mittelpunkt | Divergierend: zwei Richtungen ausgehend von einem neutralen Zentrum | Veränderung unter oder über null |

## Diagramme für gute Lesbarkeit gestalten

Diagramme sind nicht aussagekräftig, wenn sie nicht lesbar sind. Wählen Sie eine Größe, bei der Beschriftungen gut lesbar bleiben. Wenn eine kategoriale Variable viele lange Beschriftungen hat, etwa Namen von Bundesstaaten, verwenden Sie horizontale Balken oder teilen Sie das Diagramm in kleinere Bereiche auf.

Beschriften Sie Ihre Achsen, fügen Sie bei Bedarf eine Legende hinzu und bieten Sie QuickInfos an, damit die Daten leichter zu verstehen sind.

Bei langen Beschriftungen können Sie versuchen, sie umzubrechen, bevor Sie sie drehen. Das optionale [Paket plot3D](https://cran.r-project.org/web/packages/plot3D/index.html) kann dreidimensionale Daten darstellen, doch die Perspektive kann Punkte verdecken und Vergleiche verzerren. Bevorzugen Sie eine zweidimensionale Ansicht oder kleine Teilgrafiken, sofern die dritte Dimension nicht zur Beantwortung Ihrer Frage beiträgt. Für diese Lektion muss plot3D nicht installiert werden.

![3D-Diagramme](../../../../../translated_images/de/3d.db1734c151eee87d.webp)

## Animation und 3D-Diagrammdarstellung

Animationen können Leserinnen und Lesern helfen, einen Übergang nachzuvollziehen, sie können aber auch ablenken oder es erschweren, Vergleiche im Gedächtnis zu behalten. Bieten Sie Steuerelemente zum Anhalten an, berücksichtigen Sie Einstellungen für reduzierte Bewegung und stellen Sie bei animierten Diagrammen eine statische Zusammenfassung bereit.

Ein historisches Beispiel ist *Bussed Out*, des Guardian. Der Beitrag kombiniert interaktive Karten und Diagramme mit einem scrollbaren Artikel, um Programme zu untersuchen, die Menschen ohne festen Wohnsitz innerhalb der Vereinigten Staaten umsiedeln. Betrachten Sie dies als Beispiel für erzählerische Datenvisualisierung und nicht als aktuelle Anleitung zur Einrichtung einer Bibliothek.

![Umsiedlung](../../../../../translated_images/de/busing.8157cf1bc89a3f65.webp)

> „Bussed Out: How America Moves its Homeless“ aus [dem Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualisierungen von Nadieh Bremer und Shirley Wu

Diese Lektion reicht nicht aus, um diese leistungsstarken Visualisierungsbibliotheken ausführlich zu vermitteln. Probieren Sie jedoch D3 in einer Vue.js-App aus und verwenden Sie eine Bibliothek, um eine Visualisierung des Buchs „Dangerous Liaisons“ als animiertes soziales Netzwerk darzustellen.

> *Les Liaisons Dangereuses* (1782), von Choderlos de Laclos, ist ein **Briefroman**: eine Geschichte, die in Form von Briefen erzählt wird. Zu den Figuren gehören der Vicomte de Valmont und die Marquise de Merteuil. Wenn Sie Absender und Empfänger abbilden, können Sie untersuchen, wer mit wem kommuniziert, ohne den Graphen als vollständige Wiedergabe der Geschichte zu betrachten.

Sie vervollständigen eine Web-App mit [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 und dem Kompatibilitäts-Build von Vue. Ein **Knoten** steht für eine Figur; eine **Verbindung**, oder Kante steht für einen Brief. Eine Kraftsimulation bewegt die Knoten, um ein gut lesbares Layout zu erzeugen. Durch Ziehen ändern sich die Positionen der Knoten, nicht die zugrunde liegenden Korrespondenzdaten. Abstände sind Entscheidungen des Layouts und keine Messwerte für Freundschaft oder Bedeutung.

Die ältere Graphkomponente wird für diese Übung beibehalten und nicht als native Vue-3-Implementierung präsentiert. Verwenden Sie die im Projekt eingecheckten Abhängigkeiten, statt Versionen aus einem externen Tutorial einzusetzen. Die animierte Ansicht bietet keine vollständige barrierefreie Alternative: Ergänzen Sie bei der Anpassung für andere eine Tabelle mit Absendern und Empfängern sowie eine Textzusammenfassung.

![liaisons](../../../../../translated_images/de/liaisons.90ce7360bcf84765.webp)

## Projekt: Erstellen Sie mit D3.js ein Diagramm, das ein Netzwerk darstellt

> Dieser R-Lernpfad verwendet dieselbe JavaScript- [Startervorlage](../../13-meaningful-visualizations/starter/README.md) und [Lösung](../../13-meaningful-visualizations/solution/README.md) wie der Python-Lernpfad; es gibt keine separaten lokalen Web-Apps.

1. Befolgen Sie die Anweisungen in der oben verlinkten gemeinsamen README-Datei der Startervorlage. Stellen Sie sicher, dass npm und eine unterstützte Node.js-Version installiert sind, bevor Sie die Projektabhängigkeiten installieren.

2. Öffnen Sie `3-Data-Visualization/13-meaningful-visualizations/starter/src`. Darin befindet sich der `assets` Ordner mit den nummerierten Briefen und den Angaben „to“ und „from“.

3. Vervollständigen Sie `createLinks()` in `components/Nodes.vue` mithilfe der untenstehenden Zuordnung. Namen müssen exakt übereinstimmen; beide Datensätze verwenden durchgehend `Cécile Volanges` (einschließlich Brief 1, dessen Schreibweise ursprünglich lautete `Cécile de Volanges`).

Erstellen Sie eine Zuordnung von Figurennamen zu Knoten-IDs und fügen Sie dann pro Brief einen Eintrag zum `links` Array hinzu. Weisen Sie unbekannte Namen zurück, statt einen Brief unbemerkt mit der falschen Figur zu verknüpfen:

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

Prüfen Sie die Zugehörigkeit mit `Map.has`: Die Knoten-ID `0` ist gültig, aber bei einem unbekannten Namen muss ein Fehler ausgelöst werden, statt die Endpunkte des vorherigen Briefs wiederzuverwenden. Erstellen Sie das Array neu, anstatt Verbindungen zu duplizieren. Im [gemeinsamen Unterrichtsmaterial](../../13-meaningful-visualizations/README.md) finden Sie den Regressionstest-Befehl für den Graphen und die erwarteten 176 Verbindungen zwischen 15 Knoten.

Führen Sie `npm run serve` im gemeinsamen Verzeichnis der Startervorlage aus und untersuchen Sie den Graphen. Vergleichen Sie mehrere Verbindungen mit den Briefdatensätzen, bevor Sie das Netzwerk interpretieren.

## 🚀 Herausforderung

Sehen Sie sich im Internet irreführende Visualisierungen an. Wie täuscht der Autor die Nutzerinnen und Nutzer, und ist dies beabsichtigt? Versuchen Sie, die Visualisierungen so zu korrigieren, dass sie die Daten angemessen darstellen.

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Wiederholung und Selbststudium

Hier sind einige Artikel über irreführende Datenvisualisierungen:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Sehen Sie sich diese Visualisierungen historischer Vermögenswerte und Artefakte an:

https://handbook.pubpub.org/

Lesen Sie diesen Artikel darüber, wie Animationen Ihre Visualisierungen bereichern können:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Aufgabe

[Erstellen Sie Ihre eigene individuelle Visualisierung](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->