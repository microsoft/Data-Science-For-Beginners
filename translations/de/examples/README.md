# Data-Science-Beispiele für Einsteiger

Willkommen im Beispieleverzeichnis! Diese Sammlung einfacher, gut kommentierter Beispiele soll dir den Einstieg in Data Science erleichtern – auch wenn du völliger Anfänger bist.

## 📚 Das findest du hier

Jedes Beispiel ist in sich abgeschlossen und enthält:

- **Klare Kommentare** die jeden Schritt erklären
- **Einfachen, gut lesbaren Code** der jeweils ein Konzept veranschaulicht
- **Praxisnahe Anwendungsbeispiele** damit du verstehst, wann und warum du diese Techniken einsetzen solltest
- **Erwartete Ausgabe** damit du weißt, worauf du achten musst

## 🚀 Erste Schritte

### Voraussetzungen

Stelle vor dem Ausführen dieser Beispiele sicher, dass du Folgendes hast:

- Die Umgebung aus dem [Installationshandbuch](../INSTALLATION.md): CPython 3.13.5 ist die reproduzierbare Lehrversion; Python 3.12 und gepflegte 3.13-Patchversionen werden ebenfalls unterstützt. Lies den Sicherheitshinweis im Handbuch, bevor du dich für die ältere, genau festgelegte Patchversion entscheidest.
- Grundkenntnisse darin, wie man Python-Skripte ausführt

### Erforderliche Bibliotheken installieren

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Beispiele ausführen

Die Skripte finden die mitgelieferten Datensätze relativ zu ihren eigenen Dateien. Daher funktionieren sie sowohl vom Repository-Stammverzeichnis aus als auch von `examples`. Zum Beispiel:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Beispiel 05 hält nach der Einführung seiner Fragen an. Verwende `--no-pause` für einen unbeaufsichtigten Lauf. Die Beispiele 04 und 05 erstellen jeweils vier Diagramme zu Honig und zwei Diagramme zu Vögeln; ohne `--output-dir`werden die Bilder im aktuellen Verzeichnis abgelegt. Übertrage keine generierten Diagramme ins Repository. Setze auf einem Rechner ohne grafische Oberfläche in deiner Shell `MPLBACKEND=Agg` , bevor du das Skript ausführst.

Erwartete Kontrollwerte: Beispiel 01 meldet einen Durchschnitt von **87.60** und Dianas Höchstpunktzahl von **95**; Beispiel 02 lädt **443 Zeilen und 13 Spalten**; Beispiel 03 weist **ND** mit **33.120.000 Pfund** im Jahr 2012 aus. Beispiel 05 weist den Höckerschwan als schwersten Vogel und den Weißkopfseeadler als Vogel mit der größten Flügelspannweite in den mitgelieferten Daten aus. Dies sind historische Datensatzergebnisse und keine aktuellen Schätzungen zu Populationen oder Produktionsmengen.

Führe `python -m unittest discover -s scripts -p "test_examples.py"` vom Repository-Stammverzeichnis aus, um die Skripte, Arbeitsverzeichnisse, umgeleitete Ausgaben und generierten PNG-Dateien zu überprüfen.

## 📖 Übersicht über die Beispiele

### 1. Hallo Welt – Data-Science-Stil

**Datei:** `01_hello_world_data_science.py`

Dein erstes Data-Science-Programm! Lerne Folgendes:

- Einen einfachen Datensatz laden
- Grundlegende Informationen zu deinen Daten anzeigen
- Deine erste Data-Science-Ausgabe ausgeben

Perfekt für absolute Anfänger, die ihr erstes Data-Science-Programm in Aktion sehen möchten.

---

### 2. Daten laden und erkunden

**Datei:** `02_loading_data.py`

Lerne die Grundlagen der Arbeit mit Daten:

- Daten aus CSV-Dateien lesen
- Die ersten Zeilen deines Datensatzes anzeigen
- Grundlegende Statistiken zu deinen Daten abrufen
- Datentypen verstehen

Dies ist oft der erste Schritt in jedem Data-Science-Projekt!

---

### 3. Einfache Datenanalyse

**Datei:** `03_simple_analysis.py`

Führe deine erste Datenanalyse durch:

- Grundlegende Statistiken berechnen (Mittelwert, Median, Modus)
- Höchst- und Mindestwerte finden
- Vorkommen von Werten zählen
- Daten anhand von Bedingungen filtern

Finde heraus, wie du einfache Fragen zu deinen Daten beantworten kannst.

---

### 4. Grundlagen der Datenvisualisierung

**Datei:** `04_basic_visualization.py`

Erstelle deine ersten Visualisierungen:

- Ein einfaches Balkendiagramm erstellen
- Ein Liniendiagramm erstellen
- Ein Kreisdiagramm erstellen
- Deine Visualisierungen als Bilder speichern

Lerne, deine Ergebnisse visuell zu vermitteln!

---

### 5. Mit echten Daten arbeiten

**Datei:** `05_real_world_example.py`

Füge alles in einem vollständigen Beispiel zusammen:

- Echte Daten aus dem Repository laden
- Fehlende Daten untersuchen und geeignete Bereinigungsentscheidungen erläutern
- Eine Analyse durchführen
- Aussagekräftige Visualisierungen erstellen
- Schlussfolgerungen ziehen

Dieses Beispiel zeigt dir einen vollständigen Arbeitsablauf von Anfang bis Ende.

---

## 🎯 So verwendest du diese Beispiele

1. **Beginne am Anfang**: Die Beispiele sind nach Schwierigkeitsgrad nummeriert. Beginne mit `01_hello_world_data_science.py` und arbeite dich Schritt für Schritt weiter.

2. **Lies die Kommentare**: Jede Datei enthält ausführliche Kommentare, die erklären, was der Code tut und warum. Lies sie aufmerksam durch!

3. **Experimentiere**: Versuche, den Code zu ändern. Was passiert, wenn du einen Wert änderst? Mach Fehler und behebe sie – so lernst du!

4. **Führe den Code aus**: Führe jedes Beispiel aus und beobachte die Ausgabe. Vergleiche sie mit deinen Erwartungen.

5. **Baue darauf auf**: Wenn du ein Beispiel verstanden hast, versuche, es mit deinen eigenen Ideen zu erweitern.

## 💡 Tipps für Anfänger

- **Lass dir Zeit**: Nimm dir die Zeit, jedes Beispiel zu verstehen, bevor du zum nächsten übergehst
- **Tippe den Code selbst ein**: Kopiere ihn nicht einfach nur. Durch das Abtippen lernst du besser und kannst dich leichter erinnern
- **Schlage unbekannte Konzepte nach**: Wenn dir etwas unklar ist, suche online oder in den Hauptlektionen danach
- **Stelle Fragen**: Tritt dem [eigenen Discord-Kanal](https://aka.ms/foundry/discord) bei, wenn du Hilfe brauchst
- **Übe regelmäßig**: Versuche, jeden Tag ein wenig zu programmieren, statt einmal pro Woche lange Sitzungen einzulegen

## 🔗 Nächste Schritte

Nach diesen Beispielen kannst du:

- Die Lektionen des Hauptlehrplans durcharbeiten
- Die Aufgaben in den einzelnen Lektionsordnern ausprobieren
- Die Jupyter-Notebooks für vertiefendes Lernen erkunden
- Deine eigenen Data-Science-Projekte erstellen

## 📚 Zusätzliche Ressourcen

- [Hauptlehrplan](../README.md) – Der vollständige Kurs mit 20 Lektionen
- [Für Lehrkräfte](../for-teachers.md) – So verwendest du diesen Lehrplan im Unterricht
- [Microsoft Learn](https://docs.microsoft.com/learn/) – Kostenlose Online-Lernressourcen
- [Python-Dokumentation](https://docs.python.org/3/) – Offizielle Python-Referenz

## 🤝 Mitwirken

Hast du einen Fehler gefunden oder eine Idee für ein neues Beispiel? Beiträge sind willkommen! Lies bitte unseren [Leitfaden zum Mitwirken](../CONTRIBUTING.md).

---

**Viel Spaß beim Lernen! 🎉**

Denk daran: Jeder Experte war einmal Anfänger. Gehe Schritt für Schritt vor und hab keine Angst vor Fehlern – sie gehören zum Lernprozess.!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->