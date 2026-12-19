# Quizze

Diese Quizze sind die Vor- und Nachlesungsquizze für den Data-Science-Lehrplan unter https://aka.ms/datascience-beginners

## Einen übersetzten Quizsatz hinzufügen

Füge eine Quizübersetzung hinzu, indem du entsprechende Quizstrukturen in den `src/assets/translations` Ordnern erstellst. Die Originalquizze befinden sich in `src/assets/translations/en`. Die Quizze sind in mehrere Gruppen unterteilt. Achte darauf, die Nummerierung dem richtigen Quizabschnitt zuzuordnen. Dieser Lehrplan umfasst insgesamt 40 Quizze, wobei die Zählung bei 0 beginnt.

Bearbeite nach der Übersetzung die Datei index.js im Übersetzungsordner, um alle Dateien gemäß den Konventionen in `en`.

Bearbeiten Sie die `index.js` Datei in `src/assets/translations` um die neuen übersetzten Dateien zu importieren.

Bearbeite anschließend das Dropdown-Menü in `App.vue` in dieser App, um deine Sprache hinzuzufügen. Die lokalisierte Abkürzung muss dem Ordnernamen deiner Sprache entsprechen.

Bearbeite abschließend alle Quizlinks in den übersetzten Lektionen, sofern vorhanden, sodass sie diese Lokalisierung als Abfrageparameter enthalten: `?loc=fr` zum Beispiel.



## Projekteinrichtung

Verwenden Sie Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), oder 26+ und npm.
Die gemeinsamen Auslieferungsprüfungen wurden mit Node.js 22.24.0 ausgeführt.
Führen Sie diese Befehle ausgehend von `quiz-app`:

```sh
npm ci
```

### Kompiliert und lädt Änderungen für die Entwicklung automatisch neu

```sh
npm run serve
```

Öffne die von Vite ausgegebene Adresse, normalerweise `http://localhost:5173`.

### Kompiliert und minimiert für die Produktion

```sh
npm run build
```

### Prüft Dateien mit einem Linter

```sh
npm run lint
```

Für automatische Korrekturen führe `npm run lint -- --fix`.

### Führt Regressionstests aus

```sh
npm test
npm audit
```

Tests prüfen alle 40 englischen Quiz-IDs und Antwortschlüssel sowie das
Fehlantwort-/Wiederholungs-/Abschlussverhalten, Wiederherstellung bei ungültigen IDs, Sprachauswahl,
Die Fragen werden entsprechend den Daten des jeweiligen Quiz und nicht anhand einer fest codierten Fragenanzahl weitergeschaltet.
Der Abschluss blendet die Antwortschaltflächen aus.

### Konfiguration anpassen

Die App verwendet Vue 3, Vue Router 4, vue-i18n 11 und Vite. Siehe die
[Vite-Konfigurationsreferenz](https://vite.dev/config/). Vue CLI und Babel sind
nicht mehr erforderlich. Die Quizdaten bleiben in `src/assets/translations`; sie werden
als Klartext dargestellt und nicht als vue-i18n-Nachrichtenvorlagen kompiliert.

Die standardmäßige öffentliche Basis ist `/`.
`npm run build -- --base=/quizzes/` (oder `npm run serve -- --base=/quizzes/`
für die lokale Entwicklung). Der Router-Verlauf und Asset-URLs verwenden dieselbe Basis.
Konfiguriere den Host so, dass er `index.html` für Verlaufsrouten wie `/quiz/0`;
Bei einer Bereitstellung in einem Unterpfad sollte dieser Fallback ebenfalls auf den Unterpfad beschränkt werden.
`public/staticwebapp.config.json` stellt den Azure Static
Web Apps-Verlaufsfallback der Root-Bereitstellung bereit; Assets sind ausgeschlossen, sodass fehlende Dateien einen 404-Fehler zurückgeben.
Bei einer Bereitstellung in einem Unterpfad ändere den Host-Fallback auf `/quizzes/index.html`.
Die veraltete Einstellung `routes.json` wird nicht verwendet.
Veröffentliche `dist`, nicht den Quellordner. Die versionierten `dist` Dateien
werden mit `npm run build`neu generiert; erstelle nach Änderungen an Abhängigkeiten oder am Quellcode einen neuen Build.

`?loc=en`, `?loc=es`, und die vorhandene Teilübersetzung `?loc=fr` wird weiterhin
unterstützt. Unbekannte oder wiederholte Locale-Parameter fallen auf Englisch zurück.
Startseiten- und Quizlinks behalten das ausgewählte Gebietsschema bei.
Bei ungültigen Quiz-IDs wird statt einer leeren Quizkarte ein Wiederherstellungslink angezeigt.

Vom Stammverzeichnis des Repositorys aus `npm run test:browser` erstellt isolierte Produktionskopien
für `/` und `/quizzes/`, testet direkte Aufrufe und erneute Ladevorgänge in Chromium und
überprüft die Docsify-Seitenleiste und lokale Bilder. Es entfernt seine Build-Kopien und
hält seinen lokalen Server auch im Fehlerfall an; es ersetzt niemals versionierte `dist` Dateien.
Der Docsify-Teil erfordert Zugriff auf die festgelegten CDN-Assets in `index.html`.

Danksagung: Danke für die ursprüngliche Version dieser Quiz-App: https://github.com/arpan45/simple-quiz-vue

## Bereitstellung in Azure

Eine Azure-Bereitstellung ist optional; der Lehrplan und lokale Quizze erfordern keine
kostenpflichtige Cloudressource. Prüfen Sie zuerst den ausgewählten Plan, die Berechtigungen und Kosten.

Befolgen Sie den aktuellen [Azure Static Web Apps-Schnellstart](https://learn.microsoft.com/azure/static-web-apps/getting-started)
um ein Repository zu verbinden, das Sie verwalten. Verwenden Sie diese Build-Einstellungen für diese App:

| Einstellung | Wert |
| --- | --- |
| App-Verzeichnis | `quiz-app` |
| API-Verzeichnis | Leer lassen; diese Quiz-App hat keine API |
| Ausgabeverzeichnis | `dist` |
| Build-Befehl | `npm run build` |

Überprüfen Sie den für Ihre Bereitstellung generierten Workflow, anstatt eine alte
Workflowvorlage zu kopieren. Bewahren Sie Bereitstellungszugangsdaten in GitHub Actions Secrets auf, niemals
in Quelldateien oder Notebook-Ausgaben. Verwenden Sie die oben beschriebene unterstützte Node.js-Version
und installieren Sie Abhängigkeiten mit `npm ci`.

Der Build kopiert `public/staticwebapp.config.json` in `dist`. Siehe die aktuelle
[Konfigurationsreferenz](https://learn.microsoft.com/azure/static-web-apps/configuration)
für Navigations-Fallbacks und Deployments unter Unterpfaden. Öffnen und
laden Sie eine direkte Quiz-URL wie `/quiz/0?loc=en`; überprüfen Sie, dass fehlende Asset-URLs
den Status 404 statt des HTML-Einstiegspunkts zurückgeben.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->