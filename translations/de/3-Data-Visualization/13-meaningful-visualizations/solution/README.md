# Dangerous Liaisons-Datenvisualisierungsprojekt

Installieren Sie zunächst npm und Node.js **20.19+ oder 22.12+**. Installieren Sie die Abhängigkeiten (`npm ci`) und führen Sie das Projekt anschließend lokal aus (`npm run serve`).

## Projekteinrichtung
```
npm ci
```

### Kompilieren und Hot-Reload für die Entwicklung
```
npm run serve
```

### Kompilieren und Minifizieren für die Produktion
```
npm run build
```

### Code mit ESLint prüfen
```
npm run lint
```

### Konfiguration anpassen
Siehe die [Vite-Konfigurationsreferenz](https://vite.dev/config/).
Der Entwicklungsserver lauscht nur auf localhost. Produktionsdateien werden in `dist` geschrieben.
Vues Kompatibilitäts-Build sorgt dafür, dass die `vue-d3-network`-Komponente der Lektion weiterhin funktioniert,
ohne die veraltete Vue-CLI-Abhängigkeitskette beizubehalten.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->