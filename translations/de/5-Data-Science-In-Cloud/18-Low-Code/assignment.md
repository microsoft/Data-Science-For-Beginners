# Planung und Bewertung eines Low-Code-Klassifikationsexperiments

## Anweisungen

Verwenden Sie den Datensatz der Lektion oder schlagen Sie einen lizenzierten, nicht privaten Tabellendatensatz vor.
Beschreiben Sie das Ziel, den Vorhersagezeitpunkt, die Quelle/die Lizenz, die Spaltentypen und das Risiko von Datenlecks
vor. Bereiten Sie separate Trainings- und endgültige Testdaten vor und begründen Sie eine Bewertungs
metrik und eine einfache Baseline.

Konfigurieren Sie (oder dokumentieren Sie ohne Zugriff) einen Azure ML Studio AutoML-Auftrag mit begrenztem Umfang:
versionierte Daten, mindestens null/höchstens einen Trainingsknoten, einen gleichzeitigen Versuch und
explizite Zeit-/und Versuchslimits. Die Live-Ausführung erfordert einen genehmigten Arbeitsbereich, Rollen,
Kontingent und Budget. Erfassen Sie tatsächliche Daten-,/Modell-,/Umgebungs-/und Auftrags-IDs sowie Metriken nur dann, wenn Sie den Auftrag ausgeführt haben; andernfalls kennzeichnen Sie diese Schritte als
blockiert **ist.**.

Eine verwaltete HTTPS-Bereitstellung ist optional und muss separat budgetiert werden. Falls Sie sie durchführen,
überprüfen Sie die Form der authentifizierten Anfrage/und Antwort sowie den Umgang mit fehlerhaften Eingaben, bewerten Sie
die endgültigen zurückgehaltenen Testdaten, ohne erneut Parameter abzustimmen, und überprüfen Sie die gezielte Bereinigung. Erläutern Sie, warum das
Modell kein klinisches Werkzeug ist. Behaupten Sie nicht, dass ein bestimmter Algorithmus oder ein bestimmtes Label
garantiert ist.

## Bewertungsraster

| Kriterium | Hervorragend | Ausreichend | Verbesserungsbedarf |
| --- | --- | --- | --- |
| Datenvertrag | Gibt die Lizenz/und Quelle an, prüft Schema und Versionen, erläutert den Vorhersagezeitpunkt und ausgeschlossene Datenlecks. | Definiert das Ziel und prüft die meisten Spalten. | Herkunft nicht angegeben oder zukünftiges/Zielmerkmal führt zu Datenlecks. |
| Experiment | Reproduzierbare, begrenzte Einstellungen, begründete Validierung,/zurückgehaltene Testdaten und Baseline; dokumentiert Live-Nachweise oder explizite Blockierungen. | Beschreibt die Kerneinstellungen, lässt aber einige Limits oder Nachweise aus. | Verwendet unkontrollierte Standardeinstellungen oder erfindet eine erfolgreiche Ausführung. |
| Interpretation | Erläutert Metrik, Ungleichgewicht, Unsicherheit und nichtkausale Erklärungen. | Berichtet Ergebnisse mit einer Einschränkung. | Wertet einen Spitzenreiter in einer Rangliste als Beweis für die Sicherheit in der Praxis. |
| Betrieb | Optionale Bereitstellung ist genehmigt; gezielte Bereinigung und verbleibende Kosten werden dokumentiert oder ehrlich als geplant, aber nicht ausgeführt ausgewiesen. | Beinhaltet die Bereinigung, übersieht aber einige Ressourcen. | Lässt laufende Ressourcen unberücksichtigt oder schlägt eine umfassende Löschung vor. |

## Optionale weiterführende Lektüre

Lesen Sie Microsofts [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
um die Generierung von Inhalten mit der Vorhersage eines tabellarischen Klassifikationsziels zu vergleichen.
Dieses separate Thema wird hier nicht bewertet und erfordert keine zusätzliche Bereitstellung;
konzentrieren Sie sich bei dieser Aufgabe auf das klassische Azure ML Studio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->