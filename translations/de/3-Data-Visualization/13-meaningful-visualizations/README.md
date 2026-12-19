# Aussagekräftige Visualisierungen erstellen

|![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/de/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Aussagekräftige Visualisierungen – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

> „Wenn man die Daten nur lange genug foltert, gestehen sie alles“ – [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Eine der grundlegenden Fähigkeiten von Data Scientists ist es, aussagekräftige Datenvisualisierungen zu erstellen, die dabei helfen, Fragen zu beantworten. Bevor du deine Daten visualisierst, musst du sicherstellen, dass sie bereinigt und vorbereitet wurden, wie in den vorherigen Lektionen. Danach kannst du entscheiden, wie sich die Daten am besten darstellen lassen.

In dieser Lektion wiederholst du Folgendes:

1. Den passenden Diagrammtyp auswählen
2. Irreführende Diagramme vermeiden
3. Mit Farben arbeiten
4. Diagramme für bessere Lesbarkeit gestalten
5. Wann Animationen oder 3D hilfreich sind und wann sie die Daten verschleiern
6. Eine kreative Visualisierung erstellen

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Den passenden Diagrammtyp auswählen

In den vorherigen Lektionen hast du mit Matplotlib und Seaborn verschiedene interessante Datenvisualisierungen erstellt. Im Allgemeinen kannst du mithilfe dieser Tabelle den [passenden Diagrammtyp](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) für die jeweilige Fragestellung auswählen:

| Du möchtest:               | Verwende:                 |
| -------------------------- | ------------------------------- |
| Datentrends im Zeitverlauf zeigen | Liniendiagramm                            |
| Kategorien vergleichen         | Balkendiagramm mit einer Null-Basislinie        |
| Summen und Teilmengen vergleichen   | Balkendiagramm, gestapeltes Balkendiagramm                |
| Beziehungen zeigen         | Streudiagramm; zum Vergleichen von Gruppen Facetten verwenden |
| Verteilungen zeigen         | Histogramm, Boxplot, Violinplot          |
| Anteile zeigen           | Balkendiagramm; Kreis-, Ring- oder Waffeldiagramm für wenige Teile eines Ganzen |

> ✅ Wandle numerischen Text vor dem Plotten in Zahlen um und überprüfe Einheiten und fehlende Werte. Verwende Linien nur, wenn das Verbinden der Beobachtungen sinnvoll ist, etwa bei einer Zeitreihe; Kategorienamen bilden nicht automatisch eine kontinuierliche Skala.

## Irreführung vermeiden

Selbst wenn Data Scientists sorgfältig den passenden Diagrammtyp für die jeweiligen Daten auswählen, gibt es viele Möglichkeiten, Daten so darzustellen, dass sie einen bestimmten Standpunkt belegen – oft auf Kosten der Daten selbst. Es gibt zahlreiche Beispiele für irreführende Diagramme und Infografiken!

[![How Charts Lie von Alberto Cairo](../../../../translated_images/de/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Klicke auf das Bild oben, um einen Konferenzvortrag über irreführende Diagramme anzusehen

Bei diesem Diagramm ist die X-Achse umgekehrt, sodass es anhand der Datumsangaben das Gegenteil der Wahrheit zeigt:

![schlechtes Diagramm 1](../../../../translated_images/de/bad-chart-1.93130f495b748bed.webp)

[Dieses Diagramm](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) ist noch irreführender, denn der Blick wird nach rechts gelenkt und legt den Schluss nahe, dass die COVID-Fälle in den verschiedenen Landkreisen im Laufe der Zeit zurückgegangen sind. Bei genauerem Hinsehen zeigt sich jedoch, dass die Datumsangaben neu angeordnet wurden, um diesen irreführenden Abwärtstrend zu erzeugen.

![schlechtes Diagramm 2](../../../../translated_images/de/bad-chart-2.c20e36dd4e6f617c.webp)

Dieses Beispiel verwendet Farben und eine umgekehrte vertikale Achse: Höhere Todeszahlen erscheinen weiter unten auf der Seite. Dadurch kann ein Anstieg wie ein Rückgang wirken. Der Zeitpunkt eines Gesetzes im Diagramm belegt für sich genommen nicht, dass das Gesetz eine Veränderung verursacht hat:

![schlechtes Diagramm 3](../../../../translated_images/de/bad-chart-3.6865d0afac4108d7.webp)

Dieses seltsame Diagramm zeigt auf geradezu groteske Weise, wie sich Anteile manipulieren lassen:

![schlechtes Diagramm 4](../../../../translated_images/de/bad-chart-4.68cfdf4011b45447.webp)

Eine **Scheinkorrelation** ist ein scheinbarer statistischer Zusammenhang, der keine bedeutsame kausale Beziehung belegt. [Spurious Correlations](https://tylervigen.com/spurious-correlations) veranschaulicht dies anhand nicht zusammenhängender Zeitreihen, etwa Scheidungsraten und Margarinekonsum. Eine Reddit-Gruppe sammelt außerdem [irreführende oder verwirrende Diagramme](https://www.reddit.com/r/dataisugly/top/?t=all).

Es ist wichtig zu verstehen, wie leicht sich das Auge durch irreführende Diagramme täuschen lässt. Selbst wenn Data Scientists gute Absichten haben, kann schon die Wahl eines ungeeigneten Diagrammtyps – etwa eines Kreisdiagramms mit zu vielen Kategorien – irreführend sein.

## Farbe

Anhand des oben gezeigten Diagramms zu Waffengewalt in Florida hast du gesehen, wie Farben Diagrammen eine zusätzliche Bedeutungsebene verleihen können. Das gilt besonders für Diagramme, die nicht mit Bibliotheken wie Matplotlib und Seaborn erstellt wurden, die geprüfte Farbbibliotheken und -paletten enthalten. Wenn du ein Diagramm von Hand erstellst, beschäftige dich ein wenig mit der [Farbenlehre](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Verlasse dich nicht ausschließlich auf Farben. Verwende direkte Beschriftungen, gut unterscheidbare Markierungsformen oder Linienstile, ausreichenden Kontrast sowie eine Textzusammenfassung oder Datentabelle. Tooltips sollten die ohne Überfahren mit dem Mauszeiger verfügbaren Informationen ergänzen, nicht ersetzen.

Die Bedeutung von Farben variiert je nach Kultur und Kontext; Rot bedeutet nicht immer Gefahr und Grün nicht immer Erfolg. Erkläre die Zuordnung mit Beschriftungen, statt zu erwarten, dass Leserinnen und Leser sie selbst erschließen.

Wähle eine Farbpalette passend zur Art der Variablen:

| Variable | Palette | Beispiel |
| --- | --- | --- |
| Ungeordnete Kategorien | Unterschiedliche Farben ohne angedeutete Rangfolge | Vogelarten |
| Geordnete numerische Werte | Sequenziell: ein klarer Verlauf von hell nach dunkel | Produktion von niedrig bis hoch |
| Werte um einen aussagekräftigen Mittelpunkt | Divergierend: zwei Richtungen ausgehend von einer neutralen Mitte | Veränderung unter oder über null |

## Diagramme für bessere Lesbarkeit gestalten

Diagramme sind nicht aussagekräftig, wenn sie nicht lesbar sind. Wähle eine Größe, bei der die Beschriftungen gut lesbar bleiben. Hat eine kategoriale Variable viele lange Beschriftungen, etwa Namen von Bundesstaaten, verwende horizontale Balken oder teile das Diagramm in kleinere Bereiche auf.

Beschrifte deine Achsen, füge bei Bedarf eine Legende hinzu und biete Tooltips an, damit die Daten besser verständlich sind.

Bei langen Beschriftungen kannst du versuchen, sie umzubrechen, bevor du sie drehst. [Matplotlibs 3D-Toolkit](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) kann dreidimensionale Daten darstellen, doch Perspektiven können Punkte verdecken und Vergleiche verzerren. Bevorzuge eine zweidimensionale Ansicht oder kleine Teilgrafiken, sofern die dritte Dimension nicht zur Beantwortung deiner Frage beiträgt.

![3D-Diagramme](../../../../translated_images/de/3d.0cec12bcc60f0ce7.webp)

## Animationen und 3D-Diagramme

Animationen können Leserinnen und Lesern dabei helfen, einen Übergang nachzuvollziehen, sie können aber auch ablenken oder Vergleiche schwerer erinnerbar machen. Biete eine Pausensteuerung an, berücksichtige Einstellungen für reduzierte Bewegung und stelle beim Entwurf animierter Diagramme eine statische Zusammenfassung bereit.

Ein historisches Beispiel ist der Artikel des Guardian *Bussed Out*, der interaktive Karten und Diagramme mit einem fortlaufenden Artikel verbindet, um Programme zu untersuchen, die wohnungslose Menschen innerhalb der Vereinigten Staaten umsiedeln. Betrachte dies als Beispiel für erzählerische Datenvisualisierung, nicht als aktuelle Anleitung zur Einrichtung einer Bibliothek.

![Busfahrten](../../../../translated_images/de/busing.7b9e3b41cd4b981c.webp)

> „Bussed Out: How America Moves its Homeless“ von [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualisierungen von Nadieh Bremer und Shirley Wu

Diese Lektion geht nicht weit genug, um diese leistungsstarken Visualisierungsbibliotheken ausführlich zu vermitteln. Probiere dennoch D3 in einer Vue.js-App aus und verwende eine Bibliothek, um das Buch „Dangerous Liaisons“ als animiertes soziales Netzwerk darzustellen.

> *Les Liaisons Dangereuses* (1782), von Choderlos de Laclos, ist ein **Briefroman**: – eine Geschichte, die durch Briefe erzählt wird. Zu den Figuren gehören der Vicomte de Valmont und die Marquise de Merteuil. Wenn du Absender und Empfänger abbildest, kannst du erkunden, wer mit wem kommuniziert, ohne den Graphen als vollständige Darstellung der Geschichte zu betrachten.

Du erstellst eine Web-App mit [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 und dem Kompatibilitäts-Build von Vue. Ein **Knoten** steht für eine Figur; eine **Kante**, oder Verbindung steht für einen Brief. Eine Kraftsimulation bewegt die Knoten, um eine übersichtliche Anordnung zu erzeugen. Durch Ziehen änderst du die Position der Knoten, nicht die zugrunde liegenden Korrespondenzdaten. Abstände sind Entscheidungen zur Anordnung und keine Messwerte für Freundschaft oder Bedeutung.

Die ältere Graph-Komponente bleibt für diese Übung erhalten und wird nicht als native Vue-3-Implementierung vorgestellt. Verwende die im Projekt eingecheckten Abhängigkeiten, statt Versionen aus einem externen Tutorial einzusetzen. Die animierte Ansicht bietet keine vollständige barrierefreie Alternative: Ergänze bei einer Anpassung für andere eine Tabelle der Absender und Empfänger sowie eine Textzusammenfassung.

![liaisons](../../../../translated_images/de/liaisons.7b440b28f6d07ea4.webp)

## Projekt: Erstelle mit D3.js ein Diagramm zur Darstellung eines Netzwerks

> Dieser Lektionenordner enthält einen `solution` Ordner, in dem du das fertige Projekt zur Orientierung findest.

1. Befolge die Anweisungen in der Datei README.md im Stammverzeichnis des Starterordners. Stelle sicher, dass NPM und Node.js auf deinem Computer installiert sind, bevor du die Abhängigkeiten deines Projekts installierst.

2. Öffne den `starter/src` Ordner. Darin findest du einen `assets` Ordner mit einer .json-Datei, die alle nummerierten Briefe des Romans samt „to“- und „from“-Angabe enthält.

3. Vervollständige den Code in `components/Nodes.vue` damit die Visualisierung funktioniert. Suche nach der Methode namens `createLinks()` und füge den folgenden Code hinzu.

Erstelle eine Zuordnung von jedem Figurennamen zu seiner Knoten-ID und anschließend für jeden Brief eine Kante. Die Namen müssen exakt übereinstimmen: Im Datensatz wird durchgehend `Cécile Volanges`verwendet, auch in Brief 1 (dessen ursprüngliche Schreibweise in der Quelle `Cécile de Volanges`)lautete. Überprüfe beide Endpunkte, bevor du eine Kante erstellst; verwende niemals Knoten null als Ersatz und übernimm bei unbekannten Namen nicht die Endpunkte des vorherigen Briefs.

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

`Map.has` unterscheidet einen unbekannten Namen von einer gültigen ID `0`. Durch das Ersetzen von `this.links` werden außerdem doppelte Kanten vermieden, wenn du den Graphen neu erstellst. In der Referenzlösung ist dieser Algorithmus in `src/graph.mjs` ausgelagert, damit er ohne Browser getestet werden kann. Führe im Verzeichnis dieser Lektion `node --test tests/graph.test.mjs`aus: Beide Datensätze müssen 176 korrekt zugeordnete Kanten zwischen 15 Figuren ergeben. Wiederholte Briefe zwischen denselben Figuren bleiben separate Kanten.

Als optionale Hintergrundinformation zu JavaScript-Arrays und Browserereignissen findest du bei Microsoft den Kurs [Webentwicklung für Anfänger](https://github.com/microsoft/Web-Dev-For-Beginners). Er ergänzt die Visualisierungsübung, ersetzt sie aber nicht.

Führe `npm run serve` im Starterverzeichnis aus und überprüfe den Graphen. Vergleiche mehrere Kanten mit den Briefdatensätzen, bevor du das Netzwerk interpretierst.

## 🚀 Herausforderung

Erkunde das Internet und entdecke irreführende Visualisierungen. Wie täuscht der Autor die Nutzerinnen und Nutzer, und ist das beabsichtigt? Versuche, die Visualisierungen so zu korrigieren, dass sie die Daten angemessen darstellen.

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Wiederholung und Selbststudium

Hier findest du einige Artikel über irreführende Datenvisualisierungen:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Sieh dir diese Visualisierungen historischer Güter und Artefakte an:

https://handbook.pubpub.org/

Lies diesen Artikel darüber, wie Animationen deine Visualisierungen verbessern können:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Aufgabe

[Erstelle deine eigene individuelle Visualisierung](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->