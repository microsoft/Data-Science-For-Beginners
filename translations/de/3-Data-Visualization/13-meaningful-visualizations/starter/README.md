# Datenvisualisierungsprojekt „Dangerous Liaisons“

Installiere zunächst npm und Node.js **20.19+ oder 22.12+**. Installiere die Abhängigkeiten (`npm ci`) und führe das Projekt anschließend lokal aus (`npm run serve`).

## Projekteinrichtung
```
npm ci
```

### Kompiliert und lädt während der Entwicklung automatisch neu
```
npm run serve
```

### Kompiliert und minimiert für die Produktion
```
npm run build
```

### Prüft den Code mit ESLint
```
npm run lint
```

### Konfiguration anpassen
Siehe die [Vite-Konfigurationsreferenz](https://vite.dev/config/).
Der Entwicklungsserver ist nur auf localhost erreichbar. Produktionsdateien werden nach `dist` geschrieben.
Vues Kompatibilitäts-Build sorgt dafür, dass die Komponente `vue-d3-network` der Lektion weiterhin funktioniert,
ohne die veraltete Abhängigkeitskette von Vue CLI beizubehalten.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->