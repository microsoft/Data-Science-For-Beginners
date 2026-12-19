# Visualisierungen mit R

Die englischen R-Alternativen decken die Lektionen 09–12 mit denselben gebündelten Datensätzen wie der Python-Lernpfad ab. Lektion 13 verwendet das [gemeinsame JavaScript-Netzwerkprojekt](../13-meaningful-visualizations/README.md), keine separate R-Anwendung.

Bereiten Sie eine aktuell unterstützte R-Installation mit **ggplot2 4.0 oder neuer** und **dplyr 1.1 oder neuer** vor dem Start vor. Verwenden Sie den von Ihrer Organisation genehmigten Prozess für Pakete über einen CRAN-Mirror/; Analysebeispiele installieren niemals Pakete und laden keine Daten herunter. Für diese Beispiele benötigen Sie tidyverse, lubridate, colorspace, webr oder waffle nicht.

## Eine Lektion ausführen

Legen Sie das R-Arbeitsverzeichnis auf das Verzeichnis fest, das die README-Datei der jeweiligen Lektion enthält (zum Beispiel `3-Data-Visualization/R/09-visualization-quantities`). Führen Sie die `r` Codeblöcke der Reihe nach in einer neuen R-Sitzung aus. Datenpfade wie `../../../data/birds.csv` sind relativ zu diesem Verzeichnis. Vorhandene Illustrationsbilder sind historisch; der Code definiert aktuelle Beschriftungen, Aggregation und Diagrammsemantik.

Die erforderlichen Pakete lassen sich überprüfen, ohne etwas zu installieren:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Die englischen Beispiele validieren

Vom Stammverzeichnis des Repositorys aus, mit Python und `Rscript` im PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Der Prüflauf extrahiert nur die R-Codeblöcke aus den vier englischen README-Dateien der Lektionen und führt jede Sequenz in einem **neuen** `Rscript --vanilla` Prozess aus, gibt ggplot-Objekte als PDF aus und überprüft Datensatzsummen und Aggregation. Er führt niemals Shell-/Install-Codeblöcke oder lokalisierte Inhalte aus. Skripte, PDFs und Protokolle werden unter dem ignorierten `3-Data-Visualization/artifacts/r`geschrieben; Quelldateien des Notebooks und Illustrationen werden nicht überschrieben.

Eine fehlende R-Laufzeit oder ein fehlendes Paket ist ein **fehlgeschlagener Validierungsschritt**, und kein Erfolg. Führen Sie diesen Befehl auf einem Rechner mit R aus, um Ihre Änderungen zu überprüfen; Python-Notebook- oder JavaScript-Tests validieren R nicht. Siehe den [Validierungsdatensatz](../../VALIDATION.md) zur Unterscheidung zwischen lokaler Laufzeitverfügbarkeit und abgeschlossenen R-CI-Läufen.

## Übungen und erwartete Ergebnisse

- [Mengen](09-visualization-quantities/README.md): 443 Vogelarten-Datensätze; die Kategorieanzahlen ergeben zusammen 443. Verdächtige Flügelspannweitenbeobachtungen in der Quelle beibehalten.
- [Verteilungen](10-visualization-distributions/README.md): 193 Artendatensätze in der Teilmenge von 1–60 g; gemeinsame Klassen und aussagekräftige Anzahlbeschriftungen.
- [Anteile](11-visualization-proportions/README.md): 8.124 Pilzbeobachtungen; 4.208 essbare und 3.916 giftige. Ein Waffeldiagramm mit 1.000 Kacheln verwendet explizite Rundung.
- [Zusammenhänge](12-visualization-relationships/README.md)Bundesstaat/Jahr-Honig-Beobachtungen; Gesamtmengen und koloniengewichtete Erträge unterscheiden sich von einem ungewichteten mittleren Preis je Bundesstaat.
- [Aussagekräftige Visualisierungen](13-meaningful-vizualizations/README.md): gemeinsame Graphenübung und Aufgabe.

Aufgaben bleiben die Arbeit der Lernenden. Die Excel-Aktivität ist eine manuelle Diagrammüberprüfung; die Ausführung dieser Prüfungen erledigt sie nicht.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->