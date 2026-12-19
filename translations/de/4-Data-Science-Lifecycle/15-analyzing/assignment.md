# Auf der Suche nach Antworten

Dies ist eine Fortsetzung der vorherigen Lektion zur [Aufgabe](../14-Introduction/assignment.md), bei der wir uns kurz den Datensatz angesehen haben. Jetzt werfen wir einen genaueren Blick auf die Daten.

Noch einmal die Frage, auf die der Kunde eine Antwort möchte: **Geben Fahrgäste von gelben Taxis in New York City den Fahrern im Winter oder im Sommer mehr Trinkgeld?**

Dein Team befindet sich in der [Analyse](README.md) -Phase des Data Science Lifecycle. In dieser Phase bist du für die explorative Datenanalyse des Datensatzes verantwortlich. Du hast ein Notebook und einen Datensatz mit 200 Taxifahrten aus dem Januar und Juli 2019 erhalten.

## Anweisungen

In diesem Verzeichnis finden sich ein [Notebook](assignment.ipynb) sowie Daten der [Taxi & Limousine Commission](https://docs.microsoft.com/en-us/azure/open-datasets/dataset-taxi-yellow?tabs=azureml-opendatasets). Schlage im [Datenwörterbuch](https://www1.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) und im [Benutzerhandbuch](https://www1.nyc.gov/assets/tlc/downloads/pdf/trip_record_user_guide.pdf) nach, um weitere Informationen zu den Daten zu erhalten.


Wende einige der in dieser Lektion behandelten Techniken an, um im Notebook deine eigene explorative Datenanalyse durchzuführen (füge nach Belieben Zellen hinzu) und beantworte die folgenden Fragen:

- Welche anderen Einflussfaktoren in den Daten könnten die Höhe des Trinkgelds beeinflussen?
- Welche Spalten werden wahrscheinlich nicht benötigt, um die Fragen des Kunden zu beantworten?
- Lassen die bisher vorliegenden Daten auf saisonale Unterschiede beim Trinkgeldgeben schließen?


## Bewertungsraster

| Kriterium | Hervorragend | Ausreichend | Verbesserungsbedarf |
| --- | --- | --- | --- |
| Reproduzierbare Untersuchung | Das Notebook lässt sich aus diesem Verzeichnis ausführen; es prüft die 200 Zeilen, Datumsangaben, fehlenden Werte und Einheiten und dokumentiert alle Filterungen. | Der Code läuft und enthält grundlegende Zusammenfassungen. | Die Ergebnisse lassen sich nicht reproduzieren oder die Filterungen werden nicht erklärt. |
| Vergleiche | Vergleicht Januar und Juli anhand von Zusammenfassungen und einem beschrifteten Diagramm; unterscheidet zwischen Trinkgeldbetrag und Trinkgeldanteil und berücksichtigt Fahrpreise von null ausdrücklich. | Stellt einen beschrifteten Vergleich mit einer geeigneten Zusammenfassung an. | Vergleicht nicht vergleichbare Größen oder lässt die Einheiten unklar. |
| Verzerrungen und Störfaktoren | Diskutiert die Zahlungsart (Bargeld-Trinkgelder werden nicht erfasst), Fahrpreise,/Fahrtlängen und die kleine, nicht repräsentative Stichprobe. | Erläutert mindestens einen relevanten Störfaktor oder eine Einschränkung der Stichprobe. | Wertet eine Korrelation als Beweis dafür, dass die Jahreszeit das Trinkgeldgeben verursacht. |
| Antwort | Beantwortet alle drei Fragen anhand von Belegen und weist auf Unsicherheiten hin; „unzureichende Belege“ ist eine akzeptable Antwort. | Beantwortet die Fragen mit einigen Belegen. | Erzwingt eine Winter-/Sommer-Schlussfolgerung ohne Belege. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->