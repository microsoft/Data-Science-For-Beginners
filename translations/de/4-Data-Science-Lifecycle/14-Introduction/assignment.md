# Bewertung eines Datensatzes

Ein Kunde hat sich an Ihr Team gewandt, um Hilfe bei der Untersuchung der saisonalen Ausgabengewohnheiten von Taxikunden in New York City zu erhalten.

Sie möchten wissen: **Geben Fahrgäste von gelben Taxis in New York City den Fahrern im Winter oder im Sommer mehr Trinkgeld?**

Ihr Team befindet sich in der [Erfassung](README.md#capturing) Phase des Data-Science-Lebenszyklus, und Sie sind für die Bearbeitung des Datensatzes zuständig. Ihnen wurden ein Notebook und [Daten](../../../../data/taxi.csv) zur Untersuchung bereitgestellt.

In diesem Verzeichnis befindet sich ein [Notebook](notebook.ipynb) das Python verwendet, um Fahrtdaten von gelben Taxis von der [NYC Taxi & Limousine Commission](https://learn.microsoft.com/azure/open-datasets/dataset-taxi-yellow).
Sie können die Taxidatendatei auch in einem Texteditor oder einem Tabellenkalkulationsprogramm wie Excel öffnen.

## Anweisungen

- Beurteilen Sie, ob die Daten in diesem Datensatz dazu beitragen können, die Frage zu beantworten.
- Durchsuchen Sie den [Katalog von NYC Open Data](https://data.cityofnewyork.us/browse). Identifizieren Sie einen zusätzlichen Datensatz, der potenziell dazu beitragen könnte, die Frage des Kunden zu beantworten.
- Formulieren Sie drei Fragen, die Sie dem Kunden stellen würden, um das Problem genauer zu klären.

Weitere Informationen finden Sie im [Datenwörterbuch](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) und im [Benutzerhandbuch](https://www.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) .

## Bewertungskriterien

| Kriterium | Hervorragend | Ausreichend | Verbesserungsbedarf |
| --- | --- | --- | --- |
| Eignung der Daten | Prüft Datumsangaben, Einheiten, fehlende Werte und die 200-Zeilen-Stichprobe; unterscheidet diese Stichprobe von allen Fahrten in NYC. Erläutert, dass erfasste Trinkgelder keine Trinkgelder in bar enthalten. | Prüft Datumsangaben und relevante Spalten; nennt mindestens eine Einschränkung. | Geht ohne Überprüfung davon aus, dass die Stichprobe alle Fahrten repräsentiert. |
| Zusätzliche Belege | Nennt einen zusätzlichen Datensatz und erläutert dessen Verknüpfungsschlüssel, Abdeckung und wie er bei der Beantwortung der Frage helfen würde. | Nennt einen relevanten Datensatz und dessen Zweck. | Nennt keine Quelle oder stellt keinen Bezug zur Frage her. |
| Fragen an die Beteiligten | Stellt drei unterschiedliche Fragen, die sich damit befassen, was mit „mehr“ gemeint ist: (Betrag oder Prozentsatz), Bevölkerung,/Zeitraum und beabsichtigte Entscheidung. | Stellt drei relevante Fragen, die sich teilweise überschneiden. | Stellt weniger als drei relevante Fragen. |
| Schlussfolgerung | Begründet, ob weitere Belege benötigt werden, ohne einen kausalen saisonalen Effekt zu behaupten. | Zieht eine Schlussfolgerung und nennt eine Einschränkung. | Behauptet ohne ausreichende Belege, welche Jahreszeit gewinnt. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->