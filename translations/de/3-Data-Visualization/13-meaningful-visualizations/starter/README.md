# Datenvisualisierungsprojekt „Dangerous Liaisons“

Verwenden Sie eine vom repositoryweiten Profil unterstützte Node.js-Version aus [INSTALLATION.md](../../../INSTALLATION.md), die auch die Engine-Anforderung dieser App erfüllt. npm ist in Node.js enthalten. Führen Sie die folgenden Befehle in diesem `starter` Verzeichnis.

## Projekteinrichtung

```shell
npm ci
```

### Kompiliert und lädt während der Entwicklung automatisch neu

```shell
npm run serve
```

### Kompiliert und minimiert für die Produktion

```shell
npm run build
```

### Prüft den Code mit ESLint

```shell
npm run lint
```

### Konfiguration anpassen

Siehe die [Vite-Konfigurationsreferenz](https://vite.dev/config/).
Der Entwicklungsserver ist nur auf localhost erreichbar. Produktionsdateien werden nach `dist` geschrieben.
Vues Kompatibilitäts-Build sorgt dafür, dass die Komponente `vue-d3-network` der Lektion weiterhin funktioniert,
ohne die veraltete Abhängigkeitskette von Vue CLI beizubehalten.

`createLinks()` in `src/components/Nodes.vue` ist absichtlich unvollständig: Das Starterprojekt zeigt 15 isolierte Zeichenknoten an, bis du es implementierst. Folge dem [identitätssicheren Algorithmus der Lektion](../README.md); die Referenzlösung hat 176 Links. Siehe die [Anweisungen zur Validierung der Lösung](../solution/README.md#validate-the-graph) für die von beiden Apps gemeinsam genutzten Datensatz- und Browserprüfungen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->