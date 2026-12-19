# Ein reproduzierbares Azure ML SDK v2-Experiment

## Anweisungen

Verwenden Sie die Herzinsuffizienzdaten aus der Lektion oder schlagen Sie einen anderen lizenzierten tabellarischen
Klassifizierungsdatensatz mit einem expliziten Ziel und Vorhersagezeitpunkt vor. Verwenden Sie keine
privaten Patientenakten. Erstellen Sie ein Datenwörterbuch, geben Sie Quelle,/Lizenz/Prüfsumme,
Trainings-/Testaufteilung und eine Begründung für den Ausschluss von Datenlecks an.

Führen Sie die lokalen Schema-/Payload-Tests durch und erstellen Sie einen AutoML-Auftrag mit dem SDK v2, der
explizite Datenversionen, eine Validierungsmetrik und begrenzte Rechenzeit-/einstellungen verwendet.
Erklären Sie, wie Sie einen Vergleich mit einer einfachen Baseline durchführen würden. Verwenden Sie den abschließenden Testsatz nicht
für die Modellauswahl.

Führen Sie das Training nur mit genehmigtem Arbeitsbereich, Berechtigungen, Kontingent und Budget durch und
registrieren Sie das ausgewählte Modell. Erfassen Sie Quell-/Split-Hashes, Datenversion, übergeordnete
und untergeordnete Auftrags-IDs, aufgelöste Umgebungsversion, Metrik und Modellversion.
Für eine optionale verwaltete HTTPS-Bereitstellung sind eine separate Budgetgenehmigung, gültige
Anfrage-/Antwortprüfungen und Nachweise für eine gezielte Bereinigung erforderlich. Erläutern Sie die Einschränkungen des Modells;
behaupten Sie nicht, es handle sich um ein klinisches Vorhersagesystem oder um garantierte Labels.

Reichen Sie ohne Zugriff die lokalen Nachweise ein und kennzeichnen Sie jeden Live-Schritt als **blockiert**.
Eine ehrliche Offline-Abgabe kann die Lernkriterien erfüllen; sie stellt keine Cloud-
Abnahme dar. Vergleichen Sie Ihre Arbeit mit [der Referenz](solution/notebook.ipynb).

## Bewertungskriterien

| Kriterium | Hervorragend | Ausreichend | Verbesserungsbedarf |
| --- | --- | --- | --- |
| Daten-/Evaluierungsdesign | Gibt Lizenz und Prüfsumme an; begründet Merkmale, Vorhersagezeitpunkt, Aufteilung, Metrik und Baseline. | Definiert Ziel und Aufteilung und nennt einige Einschränkungen. | Enthält ein Datenleck beim Zielwert,/bei zukünftigen Informationen oder es fehlt die Herkunftsangabe. |
| SDK-/Reproduzierbarkeit | Verwendet SDK v2 und explizite Versionen; besteht die Offline-Schema-/und API-Prüfungen; dokumentiert die Live-Lineage oder kennzeichnet Schritte eindeutig als blockiert. | Erstellt einen gültigen Auftrag und dokumentiert die meisten Eingaben. | Verwendet veraltete APIs oder behauptet, nicht ausgeführte Schritte seien erfolgreich gewesen. |
| Interpretation | Erläutert Unsicherheit, Klassenungleichgewicht und die Verwendung der Holdout-Daten, ohne Ergebnisse zu garantieren. | Berichtet Ergebnisse und nennt eine Einschränkung. | Setzt Rangfolgemetriken mit klinischer Validität oder Kausalität gleich. |
| Kosten-/Betrieb | Verzichtet auf Training, begrenzt die Suche, nutzt optionales Serving und dokumentiert die gezielte Bereinigung (oder legt ausdrücklich einen Plan für eine nicht ausgeführte Bereinigung vor). | Beschreibt Compute und Bereinigung, berücksichtigt aber verbleibende Kosten nicht. | Lässt kostenpflichtige Ressourcen unberücksichtigt oder schlägt eine umfassende Löschung vor. |

## Optionale weiterführende Lerninhalte

Microsofts [Generative KI für Einsteiger](https://github.com/microsoft/generative-ai-for-beginners)
bietet einen separaten Weg zur Entwicklung von Anwendungen. Vergleichen Sie in einer unbewerteten Leseübung
die Evaluierungsfragen dieses Angebots mit den Metriken dieser Klassifizierungsaufgabe und dem
zurückgehaltenen Testsatz. Ersetzen Sie damit nicht den Azure ML SDK v2-Workflow und stellen Sie keine
zusätzlichen Ressourcen für diesen Vergleich bereit.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->