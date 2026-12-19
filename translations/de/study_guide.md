# Lernleitfaden: Mit Daten Selbstvertrauen aufbauen

Willkommen! Du musst nicht das gesamte Gebiet der Datenwissenschaft verstehen, bevor
du anfängst. Beginne mit einer Frage, die dir wichtig ist, bearbeite ein kleines Beispiel
und nutze deine Erkenntnisse, um eine bessere Frage zu stellen.

Dieser Leitfaden hilft dir dabei, dich im [Lehrplan mit 20 Lektionen](README.md#lessons).
zurechtzufinden. Er ergänzt die Lektionen, ersetzt aber nicht deren Erklärungen,
Datensätze, Quizze oder Aufgaben. Mach dir währenddessen eigene Notizen.

## Einführung

Die Datenwissenschaft nutzt Beobachtungen, um Fragen zu untersuchen. Zum Beispiel kann eine Liste
der täglichen Temperaturen dir helfen, eine Woche zu beschreiben, aber sie kann nicht jeden
Grund für die Wetteränderung erklären. Zu unterscheiden, was Daten zeigen und was
sie nicht belegen können, ist genauso wichtig wie das Schreiben von Code zu lernen.

Du gehst von Fragen und verantwortungsvollem Umgang mit Daten über deren Aufbereitung zu Diagrammen
und Kommunikation über. In späteren Lektionen lernst du Cloud-Dienste und maschinelles
Lernen kennen, bei dem ein Programm anhand von Beispielen Muster lernt. Bearbeite zuerst die lokalen
Aktivitäten; du brauchst kein Azure-Konto, um anzufangen.

## Lernziele

Ziel ist es, deine Entscheidungen zu erklären und nicht nur ein Ergebnis zu reproduzieren. Ein aussagekräftiges
Ergebnis umfasst die Frage, die verwendeten Daten, die durchgeführten Schritte und die Grenzen
deiner Schlussfolgerung.

Nutze die folgenden Ziele, um deine Fortschritte zu überprüfen. Wenn dir eines noch nicht vertraut ist,
kehre zur entsprechenden Lektion zurück und probiere ein kleineres Beispiel aus, bevor du weitermachst.

- **Eine sinnvolle Frage stellen**: Bestimme, was du herausfinden möchtest und ob die
  verfügbaren Beobachtungen bei der Beantwortung helfen können.
- **Verantwortungsvoll mit Daten umgehen**: Prüfe Berechtigungen, Datenschutz und mögliche Verzerrungen,
  also systematische Abweichungen in den Daten oder bei ihrer Interpretation.
- **Beobachtungen aufbereiten und untersuchen**: Finde fehlende Werte, vergleiche Gruppen und
  wähle Berechnungen, die zur Frage passen.
- **Ein Ergebnis klar erklären**: Wähle ein geeignetes Diagramm, beschreibe seine Einheiten
  und behaupte nicht, dass ein Zusammenhang Ursache und Wirkung belegt.
- **Deine Arbeit reproduzierbar machen**: Dokumentiere genügend Informationen, damit eine andere Person
  deine Schritte mit denselben Daten und derselben Software wiederholen kann.

## Wichtige Voraussetzungen

Beginne mit dem [Installationsleitfaden](INSTALLATION.md), führe dann eines der
[Einführungsbeispiele](examples/README.md)aus. Mit diesen kleinen Programmen kannst du
deine Einrichtung überprüfen, bevor du ein längeres Notebook öffnest.

Ein Notebook verbindet Erklärungen mit ausführbaren Codezellen. Sein *Kernel* ist
der Prozess, der den Code ausführt und Werte zwischen den Zellen speichert. Wenn du den
Kernel neu startest und die Zellen der Reihe nach ausführst, erkennst du leichter Schritte, die versehentlich
von einem früheren Experiment abhängen.

- **Python-Grundlagen**: Übe, Werte zu speichern, eine Liste mit Elementen zu verwenden und
  eine Funktion aufzurufen – eine benannte Operation, die Eingaben entgegennehmen und ein
  Ergebnis zurückgeben kann. Lektion 07 baut auf diesen Ideen auf, statt ganz Python zu vermitteln.
- **Eine separate Umgebung**: Verwende die dokumentierte Python-Umgebung des Kurses,
  eine Sammlung von Paketen, die getrennt von deinen anderen Projekten verwaltet wird. Halte dich an die
  unterstützten Versionen und den Sicherheitshinweis im Installationsleitfaden, statt
  einfach beliebige verfügbare Versionen zu installieren.
- **Ein Ort für deine Arbeit**: Bewahre deine Notizen und Übungskopien getrennt von
  Referenzlösungen auf. Übertrage beim Teilen eines Forks keine Zugangsdaten, privaten Datensätze oder generierten
  Ausgaben in das Repository.

## Plane deinen Lernweg

Der Kurs schlägt zehn Wochen mit jeweils zwei Lektionen vor. Betrachte dies als
Planungshilfe und nicht als Frist: Statistik oder ein neues Programmierwerkzeug kann
eine zusätzliche Lerneinheit erfordern.

Die Tabelle nennt für jede Etappe ein kleines Ziel. Bearbeite auch die
Aktivitäten der jeweiligen Lektion; diese kurzen Kontrollpunkte ersetzen weder die
Aufgabe noch die Hinweise zur Bewertung.

| Woche | Lektionen | Ein sinnvolles Etappenziel |
| --- | --- | --- |
| 1 | [01: Datenwissenschaft definieren](1-Introduction/01-defining-data-science/README.md) und [02: Ethik](1-Introduction/02-ethics/README.md) | Formuliere eine Frage und bestimme, wer von der Verwendung der Daten betroffen sein könnte. |
| 2 | [03: Daten definieren](1-Introduction/03-defining-data/README.md) und [04: Statistik und Wahrscheinlichkeit](1-Introduction/04-stats-and-probability/README.md) | Beschreibe die Arten von Werten in einem Datensatz und erläutere eine Kennzahl, ohne eine Ursache zu behaupten. |
| 3 | [05: Relationale Daten](2-Working-With-Data/05-relational-databases/README.md) und [06: Nicht-relationale Daten](2-Working-With-Data/06-non-relational/README.md) | Erkläre, wann miteinander verknüpfte Tabellen oder dokumentartige Datensätze zu einer Frage passen. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) und [08: Aufbereitung](2-Working-With-Data/08-data-preparation/README.md) | Lade eine Tabelle, untersuche fehlende Werte und erläutere eine Entscheidung zur Datenbereinigung. |
| 5 | [09: Größen](3-Data-Visualization/09-visualization-quantities/README.md) und [10: Verteilungen](3-Data-Visualization/10-visualization-distributions/README.md) | Vergleiche Gruppen und zeige, wie sich Messwerte verteilen. |
| 6 | [11: Anteile](3-Data-Visualization/11-visualization-proportions/README.md) und [12: Zusammenhänge](3-Data-Visualization/12-visualization-relationships/README.md) | Beschrifte einen Vergleich von Teil und Ganzem und erkläre, warum Korrelation keinen Kausalzusammenhang beweist. |
| 7 | [13: Aussagekräftige Visualisierungen](3-Data-Visualization/13-meaningful-visualizations/README.md) und [14: Der Lebenszyklus der Datenwissenschaft](4-Data-Science-Lifecycle/14-Introduction/README.md) | Wähle ein Diagramm für eine Zielgruppe und dokumentiere, woher die Daten stammen. |
| 8 | [15: Analyse](4-Data-Science-Lifecycle/15-analyzing/README.md) und [16: Kommunikation](4-Data-Science-Lifecycle/16-communication/README.md) | Präsentiere eine Erkenntnis samt stützenden Belegen und Einschränkungen. |
| 9 | [17: Cloud-Konzepte](5-Data-Science-In-Cloud/17-Introduction/README.md) und [18: Maschinelles Lernen mit Low-Code](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Erkläre, wann Cloud-Ressourcen nützlich sind, und nenne erforderliche Berechtigungen, Kosten und Aufräumarbeiten. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) und [20: Beispiele aus der Praxis](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Unterscheide das Training (zum Erlernen von Mustern) von der Inferenz, (bei der ein trainiertes Modell Vorhersagen trifft,)und bewerte eine Behauptung aus der Praxis. |

Als alternative Sprache zum Erstellen von Diagrammen behandelt der
[R-Visualisierungspfad](3-Data-Visualization/R/README.md) die Lektionen 09–12.
Befolge die zugehörigen Einrichtungsanweisungen; eine funktionierende Python-Umgebung installiert R nicht.

## Eine Lernroutine entwickeln

Du hast nun einen Weg durch den Kurs. Eine wiederholbare Routine erleichtert es,
zu erkennen, ob eine Schwierigkeit von einer neuen Idee, den Daten oder deiner Einrichtung herrührt.

Probiere für jede Lektion dieselbe Abfolge aus. Quizze bieten die Möglichkeit festzustellen,
was du noch einmal ansehen solltest – kein Grund zur Eile oder dazu, dein Lerntempo mit dem
anderer zu vergleichen.

1. **Bearbeite das Quiz vor der Lektion** und notiere dir unbekannte Begriffe.
2. **Lies die Lektion in kleinen Abschnitten**, und erkläre jede neue Idee mit deinen eigenen
   Worten, bevor du den Code kopierst.
3. **Führe das Beispiel in der dokumentierten Umgebung und im angegebenen Arbeitsverzeichnis aus**.
   Das Arbeitsverzeichnis ist der Ordner, anhand dessen relative Dateipfade aufgelöst werden.
4. **Ändere eine Eingabe und sage das Ergebnis voraus**. Vergleiche deine Vorhersage mit
   dem tatsächlichen Ergebnis und probiere dann die Aufgabe aus, bevor du die Lösung öffnest.
5. **Bearbeite das Quiz nach der Lektion und halte eine kurze Rückschau fest**: was funktioniert hat,
   was dich überrascht hat und worauf du zurückkommen möchtest.

Eine nicht ausgefüllte Übungszelle ist manchmal beabsichtigt. Nutze die
Anweisungen der Lektion und den [Validierungsleitfaden](VALIDATION.md) um eine TODO-Markierung für Lernende von einem Referenzbeispiel zu unterscheiden,
das unverändert ausgeführt werden sollte.

## Eine kleine Berechnung üben

Probiere eine Berechnung aus, die du von Hand überprüfen kannst, bevor du mit einem größeren Datensatz arbeitest.
Die drei unten aufgeführten Vogelgewichte sind **erfundene Übungswerte in Gramm,**, keine
Beobachtungen aus dem Vogeldatensatz des Kurses oder einer Stichprobe einer realen Population.

Führe jedes Beispiel in einer eigenen Python-Zelle aus. Jeder Block enthält die benötigten
Eingaben und lässt sich daher auch unabhängig ausführen. Zuerst zählen wir die Beobachtungen,
berechnen dann ihren Mittelwert und machen die Berechnung schließlich wiederverwendbar.

### Schritt 1: Beobachtungen zählen

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Die eckigen Klammern erzeugen eine *Liste,*, eine geordnete Sammlung von Werten.
`len` zählt ihre Elemente und `print` zeigt das Ergebnis an: `3`. Stell dir vor, du
prüfst, wie viele Messwerte auf einem Erfassungsbogen stehen, bevor du sie zusammenfasst.

### Schritt 2: Mittelwert berechnen

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Der *Mittelwert* ist die Summe der Messwerte geteilt durch ihre Anzahl.
Hier ist `20 + 35 + 45` gleich `100`, und `100 / 3` beträgt ungefähr `33.3` Gramm.
Du kannst dir auch vorstellen, die Gesamtmasse gleichmäßig auf drei Beobachtungen aufzuteilen.

Das Programm gibt `Mean mass: 33.3 g`aus. Das `f` vor den Anführungszeichen
ermöglicht es, einen Wert in geschweiften Klammern im Text anzuzeigen; `:.1f` gibt eine Dezimalstelle
aus. Die Rundung bei der Anzeige verändert die gespeicherte Berechnung nicht.

### Schritt 3: Berechnung wiederverwenden

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` definiert eine Funktion, und `masses` bezeichnet die übergebene Liste, wenn die Funktion
aufgerufen wird. `return` gibt den berechneten Mittelwert an den Aufrufer zurück. Das Ergebnis ist
weiterhin `Mean mass: 33.3 g`, aber du kannst nun denselben Vorgang mit einer anderen
Liste numerischer Messwerte in Gramm wiederverwenden.

`if not masses` prüft, ob die Liste leer ist. In diesem Fall
`raise ValueError(...)` bricht die Ausführung mit einer verständlichen Meldung ab, statt durch null zu teilen.
Eine leere Liste bedeutet nicht, dass der Mittelwert null ist; vielmehr lässt sich kein Mittelwert
aus den übergebenen Beobachtungen berechnen.

## Alles zusammenführen

Das kleine Beispiel folgt demselben Muster wie eine umfangreichere Analyse: eine
Frage stellen, die Beobachtungen untersuchen, eine passende Berechnung durchführen und
erläutern, was das Ergebnis bedeutet. Ein Diagramm oder ein trainiertes Modell erweitert diesen Prozess um Werkzeuge;
es macht umsichtiges Urteilsvermögen jedoch nicht überflüssig.

Nutze diesen Kreislauf, um die Kursabschnitte miteinander zu verbinden. Berechtigungen, Datenschutz und mögliche
Verzerrungen spielen dabei durchgehend eine Rolle, und ein unerwartetes Ergebnis kann dich zu deiner
ursprünglichen Frage zurückführen.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Das Diagramm verwendet Mermaid, ein textbasiertes Diagrammformat, das von GitHub unterstützt wird.
Wenn dein Anzeigewerkzeug statt einer Zeichnung den Quelltext zeigt, lies die Schritte so:
Frage, Daten, Aufbereitung, Analyse, Kommunikation und dann eine weitere Frage.

## Angeleitete Übungen

Du hast Beobachtungen gezählt und einen Mittelwert berechnet. Ändere nun die Eingaben,
um herauszufinden, welche Teile des Ergebnisses von den Daten abhängen und welche von ihrer
Reihenfolge.

Stelle vor jeder Änderung eine Vorhersage an und führe dann das dritte Beispiel erneut aus.
Behalte die ursprünglichen Werte in deinen Notizen, damit du die Ergebnisse vergleichen kannst,
statt dich auf dein Gedächtnis verlassen zu müssen.

1. Füge `100` zur Übungsliste hinzu. Sage voraus, ob der Mittelwert steigt oder fällt.
2. Stelle die ursprünglichen Werte wieder her und ordne sie als `[45, 20, 35]`neu an. Sage voraus,
   ob sich der Mittelwert durch die neue Reihenfolge ändert.
3. Probiere `mean_mass([])` nach dem Definieren der Funktion aus. Lies die Fehlermeldung
   und erkläre, warum die Rückgabe von null irreführend wäre.
4. Schreibe zwei Sätze: einen, der den berechneten Mittelwert beschreibt, und einen weiteren,
   der erklärt, warum diese erfundenen Beobachtungen nicht alle Vögel beschreiben können.

Als nächsten Schritt mit tatsächlichen Kursdaten kannst du die
[Beispiele zum Laden und Analysieren](examples/README.md)ausprobieren. Überprüfe vor der Interpretation eines Werts die Datenquelle,
Spaltenbeschreibungen und Einheiten.

## Lösungsweg

Vergleiche deine Überlegungen nach dem Bearbeiten der Übung mit diesen Erklärungen.
Ein unerwartetes Ergebnis ist ein nützlicher Hinweis: Überprüfe die Eingabewerte und den
Vorgang, bevor du annimmst, dass du eine kompliziertere Methode brauchst.

Dieselbe Funktion verarbeitet die ersten beiden Änderungen, weil sie eine Liste als
Eingabe entgegennimmt. Die dritte Änderung prüft gezielt die Kontrolle auf leere Eingaben; dieser
Fehler ist zu erwarten und bedeutet nicht, dass deine Installation fehlerhaft ist.

- **Einen größeren Messwert hinzufügen**: Die Summe beträgt dann `200` und die Anzahl
  beträgt `4`, sodass der Mittelwert `50.0 g`ist. Ein größerer Wert kann einen Mittelwert
  deutlich verschieben. Deshalb sollte man auch die Verteilung untersuchen.
- **Die Reihenfolge ändern**: Summe und Anzahl bleiben `100` und `3`, daher bleibt der
  angezeigte Mittelwert unverändert. `33.3 g`.
- **Alle Beobachtungen entfernen**: Die Funktion löst `ValueError` aus, mit der Meldung
  `Provide at least one mass in grams.` Sammle gültige Beobachtungen oder gib sie an,
  bevor du einen Mittelwert berechnest.
- **Die Einschränkung erläutern**: Du könntest schreiben: „Der Mittelwert dieser drei Übungswerte
  beträgt ungefähr 33,3 g. Sie wurden für diese Übung erfunden und belegen daher nicht den
  mittleren Gewichtswert einer Vogelpopulation.“

## Wissensüberprüfung

Halte inne und erkläre diese Ideen, ohne auf den Code zu schauen. Eine verständliche Erklärung
in eigenen Worten ist eine gute Möglichkeit zu prüfen, ob die Berechnung für dich
sinnvoll ist.

Wenn eine Antwort unklar ist, kehre zum kleinen Beispiel zurück, statt weitere
Werkzeuge hinzuzufügen. Unten kannst du deine Überlegungen mit den Lösungsvorschlägen vergleichen.

1. Warum sollte eine leere Liste nicht den Mittelwert null ergeben?
2. Wenn zwei Messwerte tendenziell gemeinsam steigen, beweist das, dass der eine den
   anderen verursacht?

<details>
<summary>Vergleiche deine Überlegungen</summary>

Eine leere Liste enthält keine Beobachtungen. Null ist ein möglicher Messwert,
kein Ersatz für fehlende Belege.

Ein Zusammenhang kann andere Einflüsse widerspiegeln, etwa wie Beobachtungen
ausgewählt wurden oder Zufall. Für den Nachweis von Kausalität sind zusätzliche Belege und
ein geeignetes Studiendesign erforderlich.

</details>

## Feiere deine Fortschritte und wähle den nächsten Schritt

Du hast einen Lernpfad, eine wiederholbare Lernroutine und eine kleine Berechnung,
die du erklären und anpassen kannst. Behalte diese Gewohnheiten bei, wenn die Datensätze größer werden:
Prüfe die Eingabedaten, kontrolliere den Vorgang und nenne die Grenzen des Ergebnisses.

Fahre mit der nächsten Lektion des Lehrplans fort, bevor du eine weitere Plattform hinzufügst.
Cloud-Aktivitäten erfordern eigene Berechtigungen und Aufräumarbeiten. Eine erfolgreiche
lokale oder automatisierte Prüfung belegt nicht, dass jeder gehostete Dienst
für dein Konto verfügbar ist.

- **Vertiefe klassisches maschinelles Lernen**: Fahre fort mit
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  wenn du mehr Übung bei der Auswahl und Bewertung von Modellen möchtest.
- **Entdecke umfassendere KI-Konzepte**: Nutze
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) um
  Ansätze kennenzulernen, die über diesen Data-Science-Kurs hinausgehen.
- **Entdecke generative KI separat**: Nutze
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  für Systeme, die Inhalte generieren. Diese optionale Erweiterung ersetzt nicht
  den klassischen Azure Machine Learning-Lernpfad des Kurses.

Wenn ein Schritt nicht funktioniert, konsultiere [die Hinweise zur Fehlerbehebung](TROUBLESHOOTING.md) und
[den Support](SUPPORT.md), oder frage im
[dedizierten Discord-Kanal](https://aka.ms/foundry/discord).
Wenn du um Hilfe bittest, nenne die Lektion, den Befehl,
die Softwareversionen und die Fehlermeldung, aber entferne Zugangsdaten und personenbezogene Daten.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->