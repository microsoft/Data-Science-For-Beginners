# Dangerous Liaisons-Datenvisualisierungsprojekt

Verwenden Sie eine unterstützte Node.js-Version aus dem repositoryweiten Profil in [INSTALLATION.md](../../../INSTALLATION.md), die auch die Engine-Anforderung dieser App erfüllt. npm ist in Node.js enthalten. Führen Sie die folgenden Befehle von diesem `solution` Verzeichnis aus.

## Projekteinrichtung

```shell
npm ci
```

### Kompilieren und Hot-Reload für die Entwicklung

```shell
npm run serve
```

### Kompilieren und Minifizieren für die Produktion

```shell
npm run build
```

### Code mit ESLint prüfen

```shell
npm run lint
```

### Konfiguration anpassen

Siehe die [Vite-Konfigurationsreferenz](https://vite.dev/config/).
Der Entwicklungsserver lauscht nur auf localhost. Produktionsdateien werden in `dist` geschrieben.
Vues Kompatibilitäts-Build sorgt dafür, dass die `vue-d3-network`-Komponente der Lektion weiterhin funktioniert,
ohne die veraltete Vue-CLI-Abhängigkeitskette beizubehalten.

### Den Graphen validieren

Führen Sie `npm test` hier aus, um Identitätsprüfungen für beide Datensätze durchzuführen (176 Buchstaben und 15 Zeichen, einschließlich des Buchstabens 1) und Zurückweisung unbekannter Namen. Die Starterdatei `createLinks()` bleibt eine Übung. Der D3-Adapter kopiert Knoten und Verbindungen in einen nichtreaktiven Simulationszustand, sodass D3s Koordinatenaktualisierungen nicht wiederholt die Eingabe-Watcher von Vue auslösen; sein Tick-Callback aktualisiert den gerenderten Graphen, und beim Unmounten wird die Simulation angehalten.

Richten Sie für Browserprüfungen Playwright Chromium mit Ihrem genehmigten Verfahren zur Browserinstallation ein. Sie können `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` auf eine vorhandene Chromium-Executable verweisen, anstatt eine herunterzuladen. Erstellen Sie im Stammverzeichnis des Repositorys beide Apps außerhalb der Quell-Ausgabeverzeichnisse und führen Sie anschließend Folgendes aus:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Der Test startet einen ausschließlich an Loopback gebundenen Server, blockiert externe Browseranfragen und überprüft Knoten/Links, Animationen, Größenänderungen und den Abbau und speichert Screenshots unter `3-Data-Visualization/artifacts`, und schließt den Browser und den Server. Installieren Sie die Abhängigkeiten in beiden App-Verzeichnissen, bevor Sie den Build erstellen; Playwright ist nur für die Lösung eine Entwicklungsabhängigkeit.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->