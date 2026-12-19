# AGENTS.md

## Projektübersicht

Data Science for Beginners ist ein umfassender Lehrplan mit 20 Lektionen für 10 Wochen, erstellt von Microsoft Azure Cloud Advocates. Das Repository ist eine Lernressource, die grundlegende Konzepte der Data Science anhand projektbasierter Lektionen vermittelt, darunter Jupyter-Notebooks, interaktive Quizze und praktische Aufgaben.

Verwenden Sie [study_guide.md](study_guide.md) für den Lernpfad,
[INSTALLATION.md](INSTALLATION.md) für unterstützte Umgebungen,
[VALIDATION.md](VALIDATION.md) für Abnahmeprüfungen und
[CHANGELOG.md](CHANGELOG.md) für den Verlauf der Aktualisierungen der englischen Inhalte.

**Wichtige Technologien:**

- **Jupyter-Notebooks**: Primäres Lernmedium mit Python 3
- **Python-Bibliotheken**: pandas, numpy, matplotlib für Datenanalyse und Visualisierung
- **Vue.js 3 und Vite**: Quiz-Anwendung (Ordner quiz-app)
- **Docsify**: Lokales Hosting der Dokumentation; CDN-Assets benötigen weiterhin Netzwerkzugriff
- **Node.js/npm**: Paketverwaltung für JavaScript-Komponenten
- **Markdown**: Alle Lektionen und Dokumentationen
- **R und SQL**: Separate R-Beispiele und Übungen mit relationalen Daten vor Ort
- **Azure Machine Learning SDK v2**: Klassisches maschinelles Lernen mit Tabellendaten; eine separate Python-Umgebung und eine Validierung mit dem Live-Dienst sind erforderlich

**Architektur:**

- Mehrsprachiges Bildungs-Repository mit umfangreichen Übersetzungen
- In Lektionenmodule gegliedert (1-Introduction bis 6-Data-Science-In-Wild)
- Jede Lektion enthält eine README-Datei, Notebooks, Aufgaben und Quizze
- Eigenständige Vue.js-Quiz-Anwendung für Tests vor/und nach den Lektionen
- GitHub Codespaces können nach der dokumentierten Einrichtung verwendet werden; eine eingecheckte Dev-Container-Konfiguration gibt es nicht

## Umfang und Sicherheit

Bearbeiten Sie bei der Arbeit am englischen Lehrplan die verfassten Quelldateien, nicht die generierten
Übersetzungen. `scripts/english-manifest.json` legt das Quellverzeichnis fest.
Es enthält `quiz-app/src/assets/translations/en` als ausdrücklich zugelassene Ausnahme von
dem Ausschluss der Übersetzungsverzeichnisse.

- Alle anderen Übersetzungsbäume, lokalisierten Notebooks und generierten
  CO-OP-TRANSLATOR-Blöcke in den Dokumenten im Stammverzeichnis beibehalten.
- Die Reihenfolge der 20 Lektionen, Quiz-IDs und bewusst vorgesehenen TODOs für Lernende beibehalten.
  Eine Übung nicht in eine fertige Lösung umwandeln, nur um einen Test erfolgreich abzuschließen.
- Klassisches Azure Machine Learning in den Lektionen 18–19 beibehalten. Verwandte Foundry- oder
  Lehrpläne zu generativer KI sind optionale Erweiterungen und keine Ersatzplattformen.
- Anmeldedaten, kontospezifische Einrichtung, von einem Test generierte Datensätze,
  Modelldownloads und ausgeführte Notebook-Ausgaben aus Commits heraushalten.
- Nur ausdrücklich autorisierte Azure-Ressourcen verwenden. Vor einem Live-Test das
  Konto, das Abonnement, die Region und die Ressourcenzuständigkeit festlegen; nicht
  Authentifizierung, Richtlinien oder gemeinsame Ressourceneinstellungen lockern, damit der Test erfolgreich ist.

## Einrichtungsbefehle

### Repository-Einrichtung

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Einrichtung der Python-Umgebung

Das lokale Lehrprofil unterstützt Python 3.12 und 3.13. CI prüft außerdem die
genaue CPython-3.13.5-Baseline; sie ist ein älteres Reproduzierbarkeitsziel und keine
Empfehlung, spätere Sicherheitsupdates zu vermeiden. Die lokalen und Azure-ML-
Abhängigkeitsprofile nicht vermischen.

In PowerShell kann eine Umgebung verwendet werden, ohne die Aktivierungsrichtlinie zu ändern:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Für andere Shells folgen Sie den Aktivierungsanweisungen unter `INSTALLATION.md`.
Bei den folgenden Befehlen wird davon ausgegangen, dass die gewünschte Umgebung aktiv ist; andernfalls verwenden Sie deren
vollständigen Interpreterpfad. Betrachten Sie `requirements.in` als Spezifikation für direkte Abhängigkeiten und
als aufgelöstes Profil. Änderungen an Abhängigkeiten `requirements.txt` testen, statt festgelegte Versionen durch unbegrenzte
Installationen `latest` zu ersetzen.

### Einrichtung der Quiz-Anwendung

```bash
# Navigate to quiz app
cd quiz-app

# Restore the checked-in dependency versions
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Run automated quiz checks
npm test

# Run lint checks
npm run lint
```

Verwenden Sie eine Node.js-Version, die die Projektanforderung `engines` erfüllt. Die Vite-
Entwicklungs-URL lautet normalerweise `http://localhost:5173`; falls der Port belegt ist, verwenden Sie die vom Server ausgegebene
Adresse.

### Docsify-Dokumentationsserver

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Einrichtung der Visualisierungsprojekte

Bei Visualisierungsprojekten wie meaningful-visualizations (Lektion 13):

```powershell
# Navigate to starter or solution folder
cd 3-Data-Visualization\13-meaningful-visualizations\starter

# Restore dependencies
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Lint files
npm run lint
```

wird für die vorhandene Diagrammkomponente bewusst der Kompatibilitätsbuild von Vue verwendet. Halten Sie
und `vue` Versionen aufeinander abgestimmt und führen Sie nach Änderungen an Abhängigkeiten oder Komponenten `@vue/compat` Tests des Diagrammverhaltens
durch.

## Entwicklungsworkflow

### Arbeiten mit Jupyter-Notebooks

1. Jupyter im Stammverzeichnis des Repositorys starten: `jupyter notebook`
2. Zum gewünschten Lektionsordner navigieren
3. Dateien `.ipynb` öffnen, um die Übungen zu bearbeiten
4. Das im Notebook angegebene Arbeitsverzeichnis und die Pfade zu unterstützenden Daten beachten
5. Die meisten Notebooks verwenden pandas, numpy und matplotlib – stellen Sie sicher, dass diese installiert sind

### Aufbau der Lektionen

Jede Lektion enthält normalerweise:

- `README.md` - Hauptinhalte der Lektion mit Theorie und Beispielen
- `notebook.ipynb` - Praktische Jupyter-Notebook-Übungen
- `assignment.ipynb` oder `assignment.md` - Übungsaufgaben
- `solution/` Ordner – Lösungsnotebooks und Code
- `images/` Ordner – ergänzende visuelle Materialien

### Entwicklung der Quiz-Anwendung

- Vue.js-3-Anwendung mit Vite-Hot-Reload während der Entwicklung
- Quizze gespeichert in `quiz-app/src/assets/translations/`
- Jede Sprache hat einen eigenen Übersetzungsordner (en, fr, es usw.)
- Die Quiznummerierung beginnt bei 0 und reicht bis 39 (insgesamt 40 Quizze)

### Übersetzungen hinzufügen

- Übersetzungen gehören in den `translations/` Ordner im Stammverzeichnis des Repositorys
- Die vollständige Struktur der englischen Lektionen wird für jede Sprache gespiegelt
- Die eingecheckte Co-op-Translator-Konfiguration befindet sich unter
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, und ist kein aktiver Workflow.
  Klären Sie den Übersetzungsprozess der Maintainer, bevor Sie Inhalte neu generieren.
- Übersetzungsänderungen sind eine separate Aufgabe: Lesen Sie die `AGENTS.md`
  der jeweiligen Sprache und erhalten Sie die generierte Struktur. Nehmen Sie sie nicht in eine ausschließlich englische
  Aktualisierung auf.

## Testanweisungen

### Tests der Quiz-Anwendung

```bash
cd quiz-app

# Run lint checks
npm run lint

# Check quiz catalog, scoring and routing behavior
npm test

# Test build process
npm run build

# Manual testing: Start dev server and verify quiz functionality
npm run serve
```

### Notebook-Tests

- Ausführen `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` im Stammverzeichnis des Repositorys; das Ausgabeverzeichnis muss außerhalb des Checkouts liegen
- Das englische Asset-Inventar in `scripts/python-assets.json` aktuell halten
- Bewusst vorgesehene TODOs für Lernende und eng umrissene Lehr-Ausnahmen beibehalten
- Sicherstellen, dass Datendateien zugänglich sind und Ausgaben korrekt generiert werden
- Prüfen, ob Visualisierungen korrekt gerendert werden
- Ausführen `python -m unittest discover -s scripts -p "test_*.py"` für einführende Beispiele und Schutzmaßnahmen des Runners
- R-, Tabellenkalkulations-, Browser- und Live-Azure-Pfade separat validieren; siehe `VALIDATION.md`
- Der lokale Notebook-Runner meldet Assets separater Profile als blockiert, anstatt kostenpflichtige Dienste
  auszuführen. Ein erfolgreicher Lauf im üblichen lokalen Umfang bedeutet nicht, dass der
  gesamte Kurs bestanden wurde. Verwenden Sie `--require-all` nur, wenn alle erforderlichen Profile
  verfügbar sind.

### Tests für Tabellenkalkulationen und Datenbanken

Die Regressionstests der lokalen Datenbank- und Tabellenkalkulations-Hilfsprogramme im Stammverzeichnis des Repositorys
ausführen:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Der zweite Befehl erfordert LibreOffice Calc und Poppler. Er berechnet
Kopien temporärer Arbeitsmappen neu und rendert die Diagramme; fehlende Engines gelten als blockiert,
nicht als bestanden. Im englischen Workflow wird diese Prüfung in einem Linux-Profil ausgeführt und
der Nachweis aufbewahrt. Eine Überprüfung in der Excel-Benutzeroberfläche ist eine separate Prüfung.

Die Cosmos-Validierung ist optional und vom lokalen Python-Profil getrennt. Das Hilfsprogramm
stellt kein Azure-Konto bereit. Überprüfen Sie zuerst die ausgewählte Identität und
das dedizierte Testziel, verwenden Sie Zugriffsrechte mit minimalem Umfang und legen Sie ausdrücklich fest,
wer für die Bereinigung zuständig ist. Keine kostenpflichtigen Cloud-Tests oder Portal-Anmeldeabläufe aus
gewöhnlichen Pull-Request-Jobs starten.

Der Offline-SDK-Job installiert und prüft sowohl die ML- als auch die Cosmos-Profile und führt anschließend
deren Vertrags- und Isolationstests ohne Authentifizierung aus. Für das Live-ML-Serving
wird der Scoring-Adapter der Lektion in einer geprüften, versionierten Remote-Umgebung verwendet;
das lokale SDK-Profil ist nicht die Laufzeitumgebung für dieses Serving. Gültige und
fehlerhafte HTTP-Antworten vor der Bereinigung dokumentieren, nicht nur clientseitige Ausnahmen.

### Dokumentationstests

Im Stammverzeichnis des Repositorys:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Diese Prüfungen verwenden das englische Inventar, erhalten generierte Übersetzungsblöcke
und prüfen lokale Ziele und Anker. Markdown-Prüfungen erfassen außerdem das Stammverzeichnis.
`AGENTS.md`Sie belegen nicht, dass jede externe URL oder jeder gehostete Dienst
verfügbar ist. Prüfen Sie nach umfangreichen Änderungen an Layout oder Inhalt das gerenderte
Dokument für Lernende.

Verwenden Sie `npm run test:browser` für den tatsächlichen Website-/Quizablauf, nicht nur für eine leere
Browserseite. Für Lektion 13 gibt es separate Browsertests für Diagramme. Verwenden Sie gegebenenfalls
oder `PUPPETEER_EXECUTABLE_PATH` zum Auswählen eines installierten, unterstützten Browsers.
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` Die Sandbox aktiviert lassen und nur von dem Test gestartete Prozesse beenden.
Halten Sie sie aktiviert und beenden Sie nur Prozesse, die vom Test gestartet wurden.

### Automatisierung von Pull Requests

`.github/workflows/english-curriculum-validation.yml` ist der primäre
Abnahme-Workflow für mehrere Laufzeitumgebungen. `.github/workflows/curriculum-build-validation.yml`
und `.github/workflows/codeql.yml` ergänzen ihn durch Build- und/Sicherheitsprüfungen.
Vorhandene Jobs nach Möglichkeit erweitern, statt kostspielige Prüfungen zu duplizieren.

- Gewöhnliche Pull-Request-Prüfungen reproduzierbar und ohne erhöhte Berechtigungen halten sowie frei von
  Azure-Anmeldedaten oder kostenpflichtiger Ressourcenbereitstellung halten.
- Aktionen von Drittanbietern gemäß der bestehenden Praxis des Repositorys auf feste Versionen festlegen.
  Pull-Request-Code nicht mit einem privilegierten `pull_request_target`
  Token ausführen.
- Nützliche Fehlerdiagnosen ohne Anmeldedaten oder vertrauliche Einrichtungsdetails hochladen.
  Eine übersprungene oder blockierte Laufzeitumgebung gilt nicht als erfolgreich.
- Bei der Behebung eines Verhaltens direkt zugehörige Regressionstests hinzufügen. Die
  tatsächlich getestete Revision, Umgebung und das Befehlsresultat angeben.

### Prüfungen der Codequalität

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Richtlinien zum Codestil

### Python (Jupyter-Notebooks)

- Für Python-Code die Stilrichtlinien von PEP 8 befolgen
- Klare Variablennamen verwenden, die die analysierten Daten beschreiben
- Vor Codezellen Markdown-Zellen mit Erläuterungen einfügen
- Codezellen auf einzelne Konzepte oder Vorgänge beschränken
- pandas für die Datenbearbeitung und matplotlib für Visualisierungen verwenden
- Übliches Importmuster:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Bestehende Vue.js-3-Komponentenmuster und Best Practices befolgen
- ESLint-Konfiguration in `quiz-app/eslint.config.js`
- Vue-Single-File-Komponenten verwenden (.vue-Dateien)
- Komponentenbasierte Architektur beibehalten
- Ausführen `npm run lint` vor dem Committen von Änderungen

### Markdown-Dokumentation

- Eine klare Hierarchie von Überschriften verwenden (# ## ### usw.)
- Codeblöcke mit Sprachkennzeichnungen einfügen
- Alternativtexte für Bilder hinzufügen
- Auf verwandte Lektionen und Ressourcen verweisen
- Zeilenlängen für gute Lesbarkeit angemessen halten
- Neue Fachbegriffe definieren, erklären, warum ein Beispiel wichtig ist, und es
  mit dem vorherigen Konzept verknüpfen. Eine klare, ermutigende Sprache Versprechen
  garantierter Genauigkeit oder Ergebnisse vorziehen.
- In neuen Lernguides Abschnitte vor Listen oder Code einführen. Codebeispiele
  auf einer kleinen Grundlage aufbauen, um jeweils eine Idee erweitern und dann einen wiederverwendbaren
  Vorgang zeigen; die Ausgabe und wahrscheinliche Fehler erläutern.
- Nützliche Überschriftenanker beibehalten. Pseudocode und historische Inhalte
  klar kennzeichnen und Tabellenzeilen an ihren Spaltendefinitionen ausrichten.
- Aktualisieren Sie `study_guide.md` und `CHANGELOG.md` wenn eine Änderung den Lernpfad
  oder das unterstützte Lernerlebnis betrifft.

### Dateiorganisation

- Lektionsinhalte in nummerierten Ordnern (01-defining-data-science usw.)
- Lösungen in eigenen `solution/` Unterordnern
- Übersetzungen spiegeln die englische Struktur im `translations/` Ordner wider
- Datendateien in `data/` oder lektionsspezifischen Ordnern aufbewahren

## Build und Bereitstellung

### Bereitstellung der Quiz-Anwendung

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Bereitstellung auf Azure Static Web Apps

Die quiz-app kann auf Azure Static Web Apps bereitgestellt werden:

1. Eine Azure-Static-Web-App-Ressource erstellen
2. Das GitHub-Repository verbinden
3. Build-Einstellungen konfigurieren:
   - App-Speicherort: `quiz-app`
   - Ausgabespeicherort: `dist`
4. Den Hosting-Workflow separat konfigurieren und einen bereitgestellten Deep Link überprüfen

Die Validierungs-Workflows konfigurieren nicht selbst das Produktionshosting.
Verwenden Sie `public/staticwebapp.config.json`; das veraltete `routes.json` ist nicht die
unterstützte Konfiguration. Die bereits nachverfolgte `quiz-app/dist` ist eine beabsichtigte
Ausnahme von der Regel für generierte Ausgaben: aus den endgültigen Quelländerungen neu erstellen,
niemals ein gehashtes Bundle aus einem anderen Branch kopieren.

### Dokumentationswebsite

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Dieses Repository enthält keine Dev-Container-Konfiguration
- Folgen Sie `INSTALLATION.md` in der verfügbaren Codespaces-Umgebung
- Das Repository über die GitHub-Benutzeroberfläche in einem Codespace öffnen
- Die festgelegten Python- und JavaScript-Abhängigkeiten ausdrücklich installieren

## Richtlinien für Pull Requests

### Vor dem Einreichen

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Format des PR-Titels

- Klare, aussagekräftige Titel verwenden
- Format: `[Component] Brief description`
- Beispiele:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Erforderliche Prüfungen

- Sicherstellen, dass der gesamte Code fehlerfrei ausgeführt wird
- Referenznotebooks und deklarierte Einrichtungszellen für Übungen auf ihre Ausführbarkeit prüfen;
  bewusst vorgesehene Übungen und eng umrissene Lehr-Ausnahmen beibehalten
- Sicherstellen, dass Vue.js-Apps erfolgreich erstellt werden
- Prüfen, ob Dokumentationslinks funktionieren
- Die Quiz-Anwendung testen, falls sie geändert wurde
- Sicherstellen, dass nicht betroffene/generierte Übersetzungen unverändert bleiben
- Relevante R-, Datenbank-, Tabellenkalkulations-, Browser- und Cloud-Prüfungen separat durchführen;
  nicht verfügbare Prüfungen dokumentieren, statt zu behaupten, dass ein erfolgreicher lokaler Lauf
  die Funktionsfähigkeit des gesamten Kurses belegt

### Richtlinien für Beiträge

- Vorhandenen Codestil und bestehende Muster befolgen
- Komplexe Logik mit erklärenden Kommentaren versehen
- Zugehörige Dokumentation aktualisieren
- Änderungen gegebenenfalls in verschiedenen Lektionsmodulen testen
- Die Datei CONTRIBUTING.md lesen

## Zusätzliche Hinweise

### Häufig verwendete Bibliotheken

- **pandas**: Datenbearbeitung und -analyse
- **numpy**: Numerisches Rechnen
- **matplotlib**: Datenvisualisierung und Diagrammerstellung
- **seaborn**: Statistische Datenvisualisierung (einigen Lektionen)
- **scikit-learn**: Maschinelles Lernen (fortgeschrittenen Lektionen)

### Arbeiten mit Datendateien

- Datendateien befinden sich im `data/` Ordner oder in lektionseigenen Verzeichnissen
- Die meisten Notebooks erwarten Datendateien in relativen Pfaden
- CSV-Dateien sind das primäre Datenformat
- Einige Lektionen verwenden JSON für Beispiele mit nicht-relationalen Daten

### Mehrsprachige Unterstützung

- Übersetzungen in mehr als 40 Sprachen mit Anleitungen zum Co-op Translator im Repository
- Das Co-op-Translator-YAML ist eine Vorlage/Referenz unter
  `.github/PULL_REQUEST_TEMPLATE/`; es wird nicht aus diesem Verzeichnis ausgeführt
- Übersetzungen im `translations/` Ordner mit Sprachcodes
- Quiz-Übersetzungen im `quiz-app/src/assets/translations/`

### Optionen für die Entwicklungsumgebung

1. **Lokale Entwicklung**: Python, Jupyter und Node.js lokal installieren
2. **GitHub Codespaces**: Browserbasierte Entwicklung mit dem expliziten Kurs-Setup
3. **Benutzerdefinierte Container**: Von Mitwirkenden verwaltete Umgebungen; es gibt keine bereitgestellte Dev-Container-Konfiguration
4. **Andere Notebook-Hostingdienste**: Optionale Umgebungen, die eigene Abhängigkeits- und Ausführungsprüfungen erfordern

### Richtlinien für Lektionen

- Jede Lektion ist eigenständig, baut aber auf vorherigen Konzepten auf
- Quizze vor der Lektion testen Vorkenntnisse
- Quizze nach der Lektion festigen das Gelernte
- Aufgaben bieten praktische Übungen
- Sketchnotes bieten visuelle Zusammenfassungen

### Behebung häufiger Probleme

**Probleme mit dem Jupyter-Kernel:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Fehler bei der npm-Installation:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Importfehler in Notebooks:**

- Stelle sicher, dass alle erforderlichen Bibliotheken installiert sind
- Verwende für das lokale Kursprofil Python 3.12 oder 3.13; Azure ML hat ein separates Abhängigkeitsprofil
- Stelle sicher, dass die virtuelle Umgebung aktiviert ist

**Docsify wird nicht geladen:**

- Stelle sicher, dass du den Server im Stammverzeichnis des Repositorys startest
- Überprüfe, ob `index.html` vorhanden ist
- Stelle sicher, dass der Netzwerkzugriff gewährleistet ist (Port 3000)

### Überlegungen zur Leistung

- Das Laden großer Datensätze in Notebooks kann einige Zeit dauern
- Das Rendern von Visualisierungen kann bei komplexen Diagrammen langsam sein
- Der Vue.js-Entwicklungsserver ermöglicht Hot Reloading für schnelle Iterationen
- Produktions-Builds sind optimiert und minimiert

### Sicherheitshinweise

- Es dürfen keine sensiblen Daten oder Zugangsdaten eingecheckt werden
- Bevorzuge den dokumentierten schlüssellosen Azure-Authentifizierungsweg. Füge keine
  Kontenidentitäten, Zugangsdaten, privaten Paketquellen oder Verbindungszeichenfolgen
  in Beispiele, Screenshots, Notebook-Ausgaben oder öffentliche Berichte ein.
- Für Azure-bezogene Lektionen sind möglicherweise Azure-Kontozugangsdaten erforderlich
- Halte Abhängigkeiten mit Sicherheitsupdates auf dem neuesten Stand

## Zu Übersetzungen beitragen

- Befolge den Übersetzungsprozess der Maintainer; aktiviere oder ändere die
  Übersetzungsautomatisierung nicht im Rahmen einer ausschließlich englischsprachigen Aktualisierung
- Manuelle Korrekturen zur Verbesserung der Übersetzungsgenauigkeit sind willkommen
- Halte dich an die bestehende Struktur der Übersetzungsordner
- Aktualisiere Quiz-Links, sodass sie den Sprachparameter enthalten: `?loc=fr`
- Teste übersetzte Lektionen auf korrekte Darstellung

## Weiterführende Ressourcen

- Hauptlehrplan: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Student Hub: https://learn.microsoft.com/training/student-hub/
- Eigener Discord-Kanal: https://aka.ms/foundry/discord
- Weitere Microsoft-Lehrpläne: ML für Anfänger, KI für Anfänger, Webentwicklung für Anfänger

## Projektpflege

- Regelmäßige Aktualisierungen, damit die Inhalte aktuell bleiben
- Beiträge aus der Community sind willkommen
- Issues werden auf GitHub erfasst
- PRs werden von den Lehrplan-Maintainern geprüft
- Monatliche Inhaltsprüfungen und Aktualisierungen

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->