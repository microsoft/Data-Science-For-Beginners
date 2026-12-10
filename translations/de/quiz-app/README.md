# Quizze

Diese Quizze sind die Vor- und Nachlesungsquizze für den Data-Science-Lehrplan unter https://aka.ms/datascience-beginners
## Einen übersetzten Quizsatz hinzufügen

Füge eine Quizübersetzung hinzu, indem du entsprechende Quizstrukturen in den `assets/translations` Ordnern erstellst. Die maßgeblichen Quizze befinden sich in `assets/translations/en`. Die Quizze sind in mehrere Gruppen unterteilt. Achte darauf, die Nummerierung dem richtigen Quizabschnitt zuzuordnen. Dieser Lehrplan enthält insgesamt 40 Quizze, wobei die Zählung bei 0 beginnt.

Bearbeite nach der Übersetzung die Datei index.js im Übersetzungsordner, um alle Dateien gemäß den Konventionen in `en`.

Bearbeite die Datei `index.js` in `assets/translations` , um die neu übersetzten Dateien zu importieren.

Bearbeite anschließend das Dropdown-Menü in `App.vue` in dieser App, um deine Sprache hinzuzufügen. Die lokalisierte Abkürzung muss dem Ordnernamen deiner Sprache entsprechen.

Bearbeite abschließend alle Quizlinks in den übersetzten Lektionen, sofern vorhanden, sodass sie diese Lokalisierung als Abfrageparameter enthalten: `?loc=fr` zum Beispiel.



## Projekteinrichtung

Verwende Node.js 22.13.0+ (22.x), 24+ (24.x), oder 26+ und npm.
Führe diese Befehle von `quiz-app`:

```sh
npm ci
```

### Kompiliert und lädt Änderungen für die Entwicklung automatisch neu

```
npm run serve
```

### Kompiliert und minimiert für die Produktion

```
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

Die Tests decken Quizrouting, Sprachauswahl, Rückmeldungen zu Antworten und den Abschluss ab.

### Konfiguration anpassen

Die App verwendet Vue 3, Vue Router 4, vue-i18n 11 und Vite. Siehe die
[Vite-Konfigurationsreferenz](https://vite.dev/config/). Vue CLI und Babel sind
nicht mehr erforderlich. Die Quizdaten bleiben in `src/assets/translations`; sie werden
als Klartext dargestellt und nicht als vue-i18n-Nachrichtenvorlagen kompiliert.

Der öffentliche Basispfad ist standardmäßig `/`. Führe für eine Bereitstellung unter einem Unterpfad
`npm run build -- --base=/quizzes/` (oder `npm run serve -- --base=/quizzes/`
für die lokale Entwicklung)aus. Routerverlauf und Asset-URLs verwenden denselben Basispfad.
Konfiguriere den Host so, dass er für History-Routen wie `index.html` die Datei `/quiz/0`;
bereitstellt; beschränke diesen Fallback bei einer Bereitstellung unter einem Unterpfad ebenfalls auf diesen Unterpfad.
Die vorhandene Datei `public/routes.json` und das Favicon werden unverändert nach `dist` kopiert.
Stelle `dist`bereit, nicht den Quellordner. Die versionskontrollierten `dist` Dateien werden
mit `npm run build`neu generiert; erstelle den Build nach Änderungen an Abhängigkeiten oder am Quellcode erneut.

`?loc=en`, `?loc=es`, und die bestehende teilweise `?loc=fr` Übersetzung werden weiterhin
unterstützt. Unbekannte oder wiederholte locale-Parameter führen zu einem Rückfall auf Englisch.
Links zur Startseite und zu Quizzen behalten die ausgewählte Sprache bei.

Danksagung: Danke für die ursprüngliche Version dieser Quiz-App: https://github.com/arpan45/simple-quiz-vue

## Bereitstellung in Azure

Hier ist eine Schritt-für-Schritt-Anleitung für den Einstieg:

1. Ein GitHub-Repository forken
Stelle sicher, dass sich der Code deiner statischen Web-App in deinem GitHub-Repository befindet. Forke dieses Repository.

2. Eine Azure Static Web App erstellen
- Erstelle ein [Azure-Konto](http://azure.microsoft.com)
- Rufe das [Azure-Portal auf](https://portal.azure.com) 
- Klicke auf „Ressource erstellen“ und suche nach „Static Web App“.
- Klicke auf „Erstellen“.

3. Die Static Web App konfigurieren
- Grundlagen: Abonnement: Wähle dein Azure-Abonnement aus.
- Ressourcengruppe: Erstelle eine neue Ressourcengruppe oder verwende eine vorhandene.
- Name: Gib einen Namen für deine statische Web-App an.
- Region: Wähle die Region aus, die deinen Nutzern am nächsten liegt.

- #### Bereitstellungsdetails:
- Quelle: Wähle „GitHub“ aus.
- GitHub-Konto: Autorisiere Azure für den Zugriff auf dein GitHub-Konto.
- Organisation: Wähle deine GitHub-Organisation aus.
- Repository: Wähle das Repository aus, das deine statische Web-App enthält.
- Branch: Wähle den Branch aus, von dem aus du bereitstellen möchtest.

- #### Build-Details:
- Build-Voreinstellungen: Wähle das Framework aus, mit dem deine App erstellt wurde (z. B. React, Angular, Vue usw.).
- App-Speicherort: Gib den Ordner an, der den Code deiner App enthält (z. B. / wenn er sich im Stammverzeichnis befindet).
- API-Speicherort: Falls du eine API hast, gib ihren Speicherort an (optional).
- Ausgabespeicherort: Gib den Ordner an, in dem die Build-Ausgabe erzeugt wird (z. B. build oder dist).

4. Überprüfen und erstellen
Überprüfe deine Einstellungen und klicke auf „Erstellen“. Azure richtet die erforderlichen Ressourcen ein und erstellt einen GitHub Actions-Workflow in deinem Repository.

5. GitHub Actions-Workflow
Azure erstellt automatisch eine GitHub Actions-Workflowdatei in deinem Repository (.github/workflows/azure-static-web-apps-<name>.yml). Dieser Workflow übernimmt den Build- und Bereitstellungsprozess.

6. Die Bereitstellung überwachen
Rufe die Registerkarte „Actions“ in deinem GitHub-Repository auf.
Dort solltest du einen laufenden Workflow sehen. Dieser Workflow erstellt deine statische Web-App und stellt sie in Azure bereit.
Sobald der Workflow abgeschlossen ist, ist deine App unter der bereitgestellten Azure-URL erreichbar.

### Beispiel für eine Workflowdatei

So könnte die GitHub Actions-Workflowdatei beispielsweise aussehen:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "quiz-app" # App source code path
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### Weitere Ressourcen
- [Azure Static Web Apps-Dokumentation](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions-Dokumentation](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->