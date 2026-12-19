# Daten aus einem Formular auswerten

Ein Kunde hat ein [kleines Formular](../../../../2-Working-With-Data/08-data-preparation/index.html) getestet, um einige grundlegende Daten über seinen Kundenstamm zu erfassen. Er hat Ihnen seine Ergebnisse vorgelegt, damit Sie die erhobenen Daten überprüfen. Sie können die `index.html` Seite im Browser öffnen und sich das Formular ansehen.

Ihnen wurde ein [Datensatz mit CSV-Einträgen](../../../../data/form.csv) bereitgestellt, der Einträge aus dem Formular sowie einige grundlegende Visualisierungen enthält. Der Kunde hat darauf hingewiesen, dass einige Visualisierungen fehlerhaft aussehen, ist sich aber nicht sicher, wie sich das beheben lässt. Sie können den Datensatz im [Aufgaben-Notebook](assignment.ipynb).

## Anweisungen

Nutzen Sie die Techniken aus dieser Lektion, um Empfehlungen zum Formular abzugeben, damit es genaue und einheitliche Angaben erfasst. 

## Bewertungskriterien

Hervorragend | Ausreichend | Verbesserungsbedarf
--- | --- | -- |
Erkennt uneinheitliche Bundesstaaten/Monatsangaben und Probleme bei der Formularvalidierung, schlägt barrierefreie Lösungen vor, bewahrt Rohwerte und erläutert fehlende/mehrdeutige Einträge | Findet mindestens zwei Probleme und schlägt plausible Lösungen vor, liefert aber keine Belege oder berücksichtigt Mehrdeutigkeiten nicht | Behandelt jede abweichende Schreibweise als neue Kategorie oder löscht stillschweigend/geratene Werte |

## Referenzlösung

Das HTML ist ein **absichtlich fehlerhaftes Beispiel**, und kein Formular für den produktiven Einsatz. Führen Sie das Aufgaben-Notebook aus diesem Verzeichnis mit der Python-Umgebung im Stammverzeichnis aus; es lädt 10 Zeilen und 3 Spalten aus `data/form.csv`.

Untersuchen Sie eindeutige `state` und `birth_month` Werte vor der Bereinigung. Ordnen Sie verifizierte Abkürzungen und vollständige Bundesstaatennamen einem kanonischen Wert zu, normalisieren Sie Leerraum/Schreibweise und überprüfen Sie Monate anhand einer bekannten Liste. Behalten Sie die Rohspalten bei, kennzeichnen Sie ungeklärte Werte und vergleichen Sie die Anzahlen vor/und nach der Bereinigung; die Kategoriesummen plus fehlende Einträge müssen weiterhin alle zehn Zeilen ergeben. Erfinden Sie nicht den Bundesstaat oder Geburtsmonat einer Person.

Empfehlen Sie eindeutige Feldbezeichnungen, klare Formate, geeignete Auswahlfelder, Tastaturbedienbarkeit und hilfreiche Fehlermeldungen. Die Browser-Validierung verbessert die Rückmeldung, muss in einer realen Anwendung aber auf dem Server wiederholt werden. Erfassen Sie nur Informationen, die für einen angegebenen Zweck benötigt werden. Reichen Sie Ihre Zuordnung, überarbeiteten Diagramme und drei begründete Empfehlungen zum Formular ein; übermitteln Sie keine echten Kundendaten.

## Referenzlösung zur Herausforderung im Haupt-Notebook

Für das separate abschließende TODO in `notebook.ipynb`, sollte Zeile 13 beibehalten `customer_id=13` und `purchase_amount=150.00`, den Namen normalisieren zu `Diana Prince`, ordnen Sie `U.S.A.` dem Wert `USA`zu und kennzeichnen Sie das Alter 250 bis zur Klärung als fehlend. Fügen Sie die Zeile mit `pd.concat` hinzu und kennzeichnen Sie beide Übereinstimmungen beim normalisierten Namen zur Überprüfung; verwerfen Sie den neuen Kauf nicht und gehen Sie nicht davon aus, dass die beiden Datensätze dieselbe Person bezeichnen. Eine vollständige Antwort erläutert jede Umwandlung und behält alle 13 IDs bei.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->