# Data Science in der Cloud: Azure Machine Learning SDK v2

## Einführung

In Lektion 18 haben Sie Azure Machine Learning Studio verwendet, um ein Trainings-
experiment zu beschreiben. Hier beschreiben Sie dieselbe klassische tabellarische Klassifizierungsaufgabe in
Python. Die Plattform ist weiterhin **Azure Machine Learning**, und kein anderer KI-
Dienst.

Beginnen Sie lokal: Sie können Daten überprüfen und SDK-Objekte erstellen, ohne sich anzumelden
oder Geld auszugeben. Training und optionale Bereitstellung sind separate, ausdrücklich
genehmigungspflichtige Schritte. **Offline-Prüfungen belegen nicht, dass ein Cloudauftrag oder ein Endpunkt
funktioniert.**

[Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Lernziele

Sie verknüpfen die Erfassungs-, Analyse- und Wartungsphasen des Lebenszyklus mit
versionierten Azure-ML-Assets. Eine Version ist ein benannter Snapshot, anhand dessen sich feststellen lässt,
welche Eingaben ein Ergebnis hervorgebracht haben.

Am Ende können Sie eine leakage-bewusste Aufteilung vorbereiten, einen begrenzten AutoML-
Auftrag, eine Daten-/Auftrags-/Umgebungs-/und Modellherkunft nachverfolgen und erklären, wie ein optionaler authentifizierter verwalteter Endpunkt getestet und
entfernt wird.

## Grundlagen

Das Zielmerkmal `DEATH_EVENT` bedeutet **Tod während der Nachbeobachtung bei Patienten mit Herz-
insuffizienz**. Es bedeutet weder einen Herzinfarkt noch den Beginn einer Herzinsuffizienz. Dieser
kleine historische Datensatz dient der Weiterbildung, nicht der Diagnose, Triage oder Behandlung.
Die unterschiedlichen Nachbeobachtungszeiträume und die ausgewählte Population schränken die Verallgemeinerbarkeit ein.

Wir lassen die `time` (Nachbeobachtungsdauer) aus den Prädiktoren weg, weil sie zum Zeitpunkt der vorgeschlagenen
Basisvorhersage nicht bekannt ist. Durch das Entfernen wird diese Übung nicht
zu einem validierten klinischen Modell. Siehe [Lektion 18](../18-Low-Code/README.md) zu
Bedeutungen der Merkmale, Quellenangaben und den entsprechenden Studio-Einstellungen.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Lokale Umgebung vorbereiten

Verwenden Sie für Notebooks die Python-Umgebung des Kurses. Installieren Sie das zusätzliche
[Cloudprofil](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) in einer isolierten Umgebung, nicht in der
Umgebung, in der eine Produktionsanwendung ausgeführt wird. Python 3.10–3.13 erfüllt diese
Anforderungen des Clientpakets; die remote verwaltete AutoML-Trainingsumgebung
ist eine andere Umgebung.

Die stabilen öffentlichen Releases, die am **11. Dezember 2026** verfügbar waren,
`azure-ai-ml==1.35.2` sind `azure-identity==1.27.1`. „SDK v2“ bezeichnet die API-Generation;
die `1.x` Version des Pakets macht **es** nicht zu SDK v1. Der eingestellte
`azureml.core`/`azureml-sdk` Pfad wird nicht verwendet. Kopieren Sie keine `AutoMLConfig`,
`AciWebservice` oder `Model.deploy` Beispiele daraus in dieses Notebook.

Führen Sie Folgendes aus `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Diese Tests erstellen und serialisieren tatsächliche SDK-Entitäten, während Netzwerkzugriffe blockiert sind.
Außerdem weisen sie fehlerhafte Scoring-Eingaben zurück. Sie authentifizieren sich nicht, übermitteln keine
Aufträge und überprüfen keine Dienstberechtigungen.

### Daten beschaffen und vorbereiten

Laden Sie die [ZIP-Datei UCI Heart Failure Clinical Records](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
herunter und entpacken Sie sie `heart_failure_clinical_records_dataset.csv` in `artifacts/source`.
Alternativ können Sie dieselben Bytes über den [Kaggle-Spiegel des Kurses](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
beziehen. Laden Sie keine personenbezogenen Patientendaten hoch. Die Quelldatei wurde anhand dieser SHA-256-Prüfsumme überprüft:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Das [Vorbereitungsskript](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) überprüft diese Prüfsumme, die 13 Quell-
spalten, endliche numerische Werte, 299 Zeilen und die Zielklassen-Anzahlen (203 Nullen, 96 Einsen).
Ein anderer Download muss untersucht werden und darf nicht stillschweigend als Version 1 akzeptiert werden.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Es schreibt 239 Trainings- und 60 zurückgehaltene Testzeilen sowie eine `MLTable` Datei neben jede CSV-Datei
`request.json` und `data-manifest.json`. Eine MLTable beschreibt, wie eine Tabelle gelesen wird.
Jede Datei konvertiert `DEATH_EVENT` explizit
in eine Ganzzahl: CSV-Text
deklariert keine Spaltentypen, und Studio weist für Klassifizierungen implizit erkannte Dezimalziele zurück. Diese Leseanweisung ändert die CSV-Werte nicht.
Das SDK lädt den Ordner nur hoch, wenn Sie die Daten ausdrücklich registrieren.

Die Aufteilung verwendet Seed 42 innerhalb jeder Zielklasse, mit 19 positiven Fällen im Testsatz.
Halten Sie diesen Testsatz von der Modellauswahl fern. Die vorbereiteten CSV-Dateien enthalten 11 Basis-
Prädiktoren und das Zielmerkmal; keines der beiden enthält `time`.

### Notebooks öffnen

Führen Sie [das geführte Notebook](notebook.ipynb) im Verzeichnis dieser Lektion aus. Es beginnt
ausschließlich mit synthetischen Eingaben, um das Anforderungsformat zu testen, nicht um klinische
Nachweise zu simulieren. Führen Sie [das Referenz-Notebook](solution/notebook.ipynb) aus `solution`;
dort findet es die übergeordnete Hilfsdatei und die Artefakte explizit.

Alle Referenzschalter für die Cloud sind standardmäßig auf `False`gesetzt. Lassen Sie sie deaktiviert, bis die
folgende Freigabe vorliegt. Verwenden Sie nach dem Aktivieren von Cloudvorgängen nicht „Run all“.

## 2. Einen kleinen Trainingslauf autorisieren

Verwenden Sie einen vorhandenen, ausdrücklich genehmigten Azure-ML-Arbeitsbereich. Legen Sie Abonnement,
Ressourcengruppe, Region, von Administratoren genehmigte Berechtigungen, CPU-Kontingent und
Budget fest, bevor Sie sich anmelden. Das Notebook erstellt keinen Arbeitsbereich und
weist keine Rollen zu. Bitten Sie den Administrator nur um die erforderlichen Berechtigungen für Arbeitsbereichsdaten,/Aufträge,
Compute und (falls erforderlich) Endpunktvorgänge, nicht um Owner-Zugriff auf Abonnementebene.

Authentifizieren Sie sich nach der Genehmigung auf Ihrem Computer mit Azure CLI und wählen Sie
das genehmigte Abonnement aus. Die Referenz verwendet `AzureCliCredential` damit sie
diese bewusste Anmeldung nutzt, statt nicht dazugehörige Anmeldedaten auszuprobieren. Legen Sie
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` und
`AZUREML_TRAINING_SKU` in Ihrer lokalen Shell fest. Diese Bezeichner sind Konfiguration,
keine Geheimnisse; geben Sie niemals Token oder Anmeldedaten in ein Notebook ein.

Die SKU wird bewusst ausgewählt, nachdem regionale Verfügbarkeit, Arbeitsspeicher,
Preis und Kontingent geprüft wurden. Eine CPU-Größe wie `Standard_DS3_v2` ist ein Beispiel und
keine Zusicherung von Kapazität oder eines Festpreises.

| Einstellung | Kursstandard | Begründung |
| --- | --- | --- |
| Trainingsknoten | Mindestens 0, höchstens 1 | Trainings-Compute bei Inaktivität herunterskalieren. |
| Herunterskalierung bei Inaktivität | 120 Sekunden | Einen ständig aktiven Mindestknoten vermeiden. |
| Gleichzeitigkeit von Testläufen | 1 | Gleichzeitiges Training begrenzen. |
| AutoML-Zeitlimit / Zeitlimit pro Testlauf | 20 / 5 Minuten | Die Suche begrenzen; ein brauchbares Modell ist nicht garantiert. |
| Testläufe / Validierungsfaltungen | 3 / 3 | Kleine Suche mit Kreuzvalidierung ausschließlich auf den Trainingsdaten. |
| Ensemble / Erklärbarkeitsaufträge | Zunächst deaktiviert | Zusätzlichen Aufwand außerhalb des Hauptzeitlimits vermeiden. |
| Notebook-Computeinstanz | Nicht erforderlich | Lokal orchestrieren, statt eine weitere VM anzumieten. |
| Onlinebereitstellung | Aus | Bereitgestellte Inferenz kann auch im Leerlauf Kosten verursachen. |

Zeitlimits sind keine Kostengrenze: Warteschlange,/Bereitstellung, Speicher und Bereinigung können die verstrichene Zeit
verlängern. Die Referenz bricht außerdem einen nicht abgeschlossenen Trainings-
auftrag nach einem lokalen Überwachungsfenster von 30 Minuten ab. Überwachen Sie Cost Management und den
Auftrag in Studio; das Trennen des Notebooks **bricht** remote ausgeführte Vorgänge nicht ab.

## 3. Auftrag erstellen, überprüfen und nachverfolgen

Die Hilfsfunktion erstellt einen Auftrag, ohne ihn an Azure zu senden. Beginnen Sie mit einem kleinen Objekt:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Die Referenz registriert den vorbereiteten Ordner als ausdrücklich versionierte MLTable
und übergibt dann die zurückgegebene Asset-ID an diese Funktion. Sie verwendet Klassifizierung,
`AUC_weighted` und dreifache Kreuzvalidierung. AUC misst die Rangfolge über verschiedene
Schwellenwerte hinweg; sie ist weder eine kalibrierte individuelle Wahrscheinlichkeit noch eine klinische Freigabe.
Überprüfen Sie außerdem den klassenbezogenen Recall, die Konfusionsmatrix und die Einschränkungen der Population.

Nach einem **abgeschlossenen** übergeordneten Auftrag verwenden Sie in Studio **Models + child jobs** zur Überprüfung
des ausgewählten Testlaufs. Notieren Sie den exakten Namen des untergeordneten Auftrags und eine endliche primäre Metrik
zwischen 0 und 1. Wählen Sie nicht anhand der Ergebnisse des zurückgehaltenen Testsatzes aus. Die
Referenz fordert Sie bewusst auf, diesen untergeordneten Auftrag zu überprüfen, statt eine
zweite lokale AutoML-/MLflow-Laufzeit einzuführen.

Unter **Outputs + logs**, überprüfen Sie, ob der `outputs/mlflow-model` Ordner
`MLmodel`, die Modellsignatur und seine `conda.yaml`enthält. Das Notebook registriert
diesen Ordner mit einem expliziten Modellnamen und einer Versionsnummer, statt eine vermutete Pickle-Datei zu verwenden.
Anschließend lädt es das registrierte Modell über die Modell-Asset-API herunter und überprüft
die Merkmalsignatur, den Speicherort der Abhängigkeitsdatei und die Datei-Hashes, ohne
das Modell zu entpacken. Dadurch wird auch `jobs.download()`vermieden, das intern
den nicht unterstützten Abruf untergeordneter Aufträge für manche AutoML-Läufe aufruft.
Es wird geprüft, ob der ausgewählte Auftrag ein abgeschlossener untergeordneter Auftrag ist, der unter diesem übergeordneten Auftrag aufgeführt wird.
Einige AutoML-Unteraufträge können über das SDK aufgelistet, aber nicht mit
`jobs.get(child_name)`abgerufen werden. Die Referenz verwendet die Auflistung, nicht diesen nicht unterstützten
Abruf. Falls in der Auflistung die Umgebung fehlt, kopieren Sie die aufgelöste, versionierte
Referenz des ausgewählten Auftrags **Environment** aus Studio nach `REVIEWED_ENVIRONMENT_ID`.
Ersetzen Sie sie nicht durch eine vermutete Version oder ein `latest` Label.

Die Referenz sucht genau diese Umgebungsversion in der Registry oder im
aktuellen Arbeitsbereich; eine formal gültige, aber nicht vorhandene ID reicht nicht aus.
Sie zeichnet die aufgelöste Umgebungs-ID und ihre Herkunft zusammen mit Daten-,
übergeordneten Auftrags-, untergeordneten Auftrags- und Modell-IDs in `lineage.json`auf. Bewahren Sie die Umgebungsdefinition,
den generierten Trainingscode und die Modellabhängigkeitsdateien zusammen mit den Nachweisen Ihres Laufs auf.
Es wird nicht behauptet, dass die manuell überprüfte Umgebungsreferenz
automatisch aus dem SDK abgeleitet wurde.

Die Referenz überschreibt keine vorhandene `lineage.json`Datei. Bevor Sie
einen weiteren Lauf starten, schließen Sie die Bereinigung ab und überprüfen Sie sie. Bewahren Sie anschließend den Bereinigungsbeleg unter der Lauf-ID in Ihrem Nachweisverzeichnis auf.
Entfernen Sie niemals einen noch nicht abgeschlossenen Beleg, nur um diese
Prüfung zu umgehen; er hilft Ihnen, nach einer fehlgeschlagenen Notebook-Sitzung Ressourcen zu finden.

AutoML wählt seine verwaltete Trainingsumgebung; ein lokal festgelegtes SDK pinnt
diese Remote-Laufzeit nicht. Überschreiben Sie sie nicht mit einem erfundenen „latest“-Image.
Für eine streng reproduzierbare erneute Trainingsausführung sollten Sie den exportierten Trainingscode und die
aufgelöste Umgebung überprüfen, bevor Sie einen separaten Befehlsauftrag erstellen.

## 4. Optionale verwaltete HTTPS-Inferenz und Bereinigung

Die Referenz kombiniert ein registriertes MLflow- `python_function` Modell mit einem
[expliziten Scoring-Adapter](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) und der aufgelösten Trainings-
umgebung. Verwenden Sie für dieses AutoML-Beispiel die passende, von Microsoft kuratierte
Umgebung und überprüfen Sie, ob sie das exportierte Modell und den Inferenzserver unterstützt.
Erfinden Sie weder ein Image-Tag noch installieren Sie Pakete in einen nicht überprüften
Container-Build.

Dies ist der dokumentierte Weg für benutzerdefiniertes Scoring, keine automatische Generierung einer Umgebung
ohne Code. Der Adapter lädt das überprüfte Modell einmal, liest die Merkmalsnamen
aus der Modellsignatur, validiert Anforderungen und gibt numerische Klassenbezeichnungen zurück.
Er installiert keine Pakete. Die Angabe einer Trainingsumgebung allein
belegt nicht, dass ein automatisch generierter Inferenzcontainer gestartet werden kann.

Prüfen Sie die [Kontingentreservierung für verwaltete Endpunkte](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
und nicht nur die Kernanzahl einer einzelnen VM. Für SKUs, für die eine Instanzreserve von 20 % gilt,
benötigt eine Instanz nach Aufrundung ein Kontingent für zwei. Eine Maschine mit vier Kernen DS3_v2
benötigte bei der Validierung daher acht verfügbare Kerne der Familie, nicht sechs. Wählen Sie
eine genehmigte SKU, die sowohl den Speicherbedarf zur Laufzeit als auch das tatsächliche Kontingent erfüllt;
umgehen Sie diese Prüfung nicht und gehen Sie nicht davon aus, dass eine kleinere Instanz immer funktioniert.

Die Hilfsfunktion überprüft die Hashes heruntergeladener Artefakte vor der Bereitstellung erneut. Überprüfen Sie die
Modellsignatur, bevor Sie das vorbereitete `input_data` JSON senden. Ein generierter
Scoring-Skript- `Inputs` Umschlag ist ein **anderer** Vertrag.

Legen Sie nach gesonderter Genehmigung des Kontingents für die Bereitstellung/und des Budgets `AZUREML_SERVING_SKU` fest
und aktivieren Sie die Bereitstellung. Der verwaltete Endpunkt verwendet Microsoft Entra-Authentifizierung
(`aad_token`), eine Instanz und HTTPS. Die aufrufende Identität benötigt außerdem die
entsprechende Berechtigung zum Scoring am Endpunkt. Deaktivieren Sie nicht die TLS-Verifizierung und
geben Sie keine Bearer-Token aus. Das Notebook überprüft eine HTTPS-Scoring-URI, ruft die
spezifische Bereitstellung auf und prüft für jede Eingabe ein Ergebnis zwischen 0 und/1. Es garantiert niemals bestimmte
Bezeichnungen. Anforderungen mit fehlenden Spalten müssen bei der Validierung fehlschlagen; Azure kann
HTTP 400/oder 422 direkt zurückgeben oder HTTP 424 mit einem Modellfehler-Header, der
400/422 angibt. Authentifizierungsfehler sind keine erfolgreichen Tests fehlerhafter Eingaben.
Wenn die Bereitstellung fehlschlägt, versucht die Hilfsfunktion, Diagnoseprotokolle vor der Bereinigung lokal
zu speichern. Bewahren Sie sie vertraulich auf. Ein Fehler beim Containerstart erfordert eine Diagnose der Laufzeit,
keine schwächere Authentifizierung und keine Annahme, dass das Kontingent die Ursache ist.

Verwenden Sie die zurückgehaltenen Labels einmal, um Genauigkeit und klassenbezogenen Recall zu berichten,
einschließlich der Mehrheitsklassen-Baseline und der kleinen Testgröße. Wiederholtes
Anpassen an diesen Testsatz würde ihn zu einem weiteren Validierungssatz machen. Optionale Modellerklärungen
verursachen zusätzlichen Aufwand und erklären das angepasste Modell, nicht die Kausalität.

Führen Sie die ausdrücklich bestätigte Bereinigung der Referenz auch nach Fehlern aus. Sie
löscht nur den Endpunkt und den Trainingscluster mit den eindeutigen Namen und
Besitz-Tags dieses Laufs. Durch das Löschen des Endpunkts werden seine Bereitstellungen entfernt. Bestätigen Sie die Löschung
und überprüfen Sie Studio auf laufende Aufträge, Knoten und separat erstellte Compute-
instanzen. Modell-/und Daten-Assets, hochgeladene Blobs, Registry-Images und Protokolle können
zurückbleiben und Kosten verursachen. Das Archivieren eines Assets löscht nicht dessen gespeicherte
Bytes. Löschen Sie eine ganze Ressourcengruppe nur im Rahmen eines gesondert genehmigten
Bereinigungsprozesses für dedizierte Ressourcen – nicht über dieses Notebook.

Azure ML [Softlöschung des Arbeitsbereichs](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
kann Metadaten beibehalten und den Namen eines gelöschten Arbeitsbereichs 14 Tage lang reservieren. Das Entfernen
einer Ressourcengruppe bedeutet nicht, dass der Name sofort wiederverwendet werden kann. Für einen gesondert
genehmigten, kurzlebigen Arbeitsbereich sollten Sie die endgültige Löschung prüfen, **bevor** Sie
dessen Ressourcengruppe entfernen; löschen Sie niemals einen vorhandenen/gemeinsam genutzten Arbeitsbereich, um einen Namens-
konflikt zu umgehen.

## Alles zusammenführen

Sie verfügen nun über zwei verschiedene Arten von Nachweisen: lokale Schema/API-Prüfungen und,
erst nach autorisierter Ausführung, Live-Service-Ergebnisse. Halten Sie sie getrennt fest.
Bewahren Sie den Quell-Hash, die abgeleiteten Split-Hashes, das genaue Asset/die Umgebung/Job-IDs,
Metrik, Modellsignatur, Antwortformat und Bereinigungsnachweis gemeinsam auf.

Am 11. Dezember 2026 wurden isolierte Prüfungen mit dem klassischen Azure ML abgeschlossen: Datenregistrierung,
alle drei begrenzten AutoML-Versuche, Modellregistrierung und Überprüfung von fünf
heruntergeladenen Modelldateien. Der explizite Scoring-Adapter wurde auf einer DS2_v2
Instanz mit der aufgelösten, von Microsoft kuratierten Umgebung bereitgestellt und lieferte 60
numerische Vorhersagen über einen authentifizierten HTTPS-Endpunkt zurück.

Die Genauigkeit auf den zurückgehaltenen Daten betrug **70%**, verglichen mit einer **68.3%** Mehrheitsklassen-
Baseline. Der Recall für die Todesklasse betrug lediglich **36.8%**; der Recall für die Nicht-Todesklasse betrug
**85.4%**. Die AUC der Trainings-Cross-Validation von **0.7738** ist eine andere Metrik
für andere Zeilen. Diese Ergebnisse aus einer kleinen Kohorte sind keine klinische Validierung.

Bei der ersten Prüfung einer fehlerhaften Anfrage trat ein Fehler beim SDK-Parsing von Fehlern auf, weil
der Adapter eine Fehlerzeichenfolge anstelle eines Objekts mit einem Code und einer
Nachricht zurückgab. Nach dieser Korrektur überprüfte eine begrenzte Live-Nachprüfung sowohl den SDK-Aufruf
als auch direktes authentifiziertes HTTPS. Beide lieferten für gültige Eingaben dieselben 60 Vorhersagen zurück.
Anfragen mit einer fehlenden Spalte und einer zu großen Ganzzahl lieferten jeweils
HTTP 424 mit Modellstatus 400 und einem strukturierten `InvalidRequest` Fehler zurück. Hier
zeigt 424 an, dass das Modell die Eingabe abgelehnt hat; dies sind erwartete Ablehnungsprüfungen,
keine erfolgreichen Vorhersagen oder Authentifizierungsfehler.

Bei der Nachprüfung wurden das verifizierte Modell und die exakt vorgefertigte Umgebung wiederverwendet, ohne
erneutes Training; der Hash des Scoring-Quellcodes stimmte mit dem veröffentlichten Adapter überein. Der
Endpunkt und der dedizierte Arbeitsbereich wurden entfernt; das Fehlen der Ressourcengruppe wurde
unabhängig überprüft. Frühere Fehler beim Containerstart und aufgrund von Bereitstellungskontingenten
bleiben echte historische Fehler und sind keine erwarteten Negativtests.

Ein separater vollständiger Browser-Walkthrough erstellte anschließend das versionierte Trainings-
Asset, schloss einen begrenzten über Studio übermittelten Job ab und untersuchte dessen Metriken,
Konfusionsmatrix, fünf MLflow-Dateien und Laufzeitmetadaten. Das beste Modell, das
VotingEnsemble, wurde über Studio registriert. Seine Cross-Validation-AUC betrug
**0.7644**; Verwechseln Sie diesen Lauf nicht mit dem oben ausgewerteten, mit dem SDK trainierten Modell.
Siehe [den Walkthrough zu Lektion 18](../18-Low-Code/README.md#putting-it-together)
für die UI-Konfiguration und Interpretation.

Der Assistent für erweiterte Endpunkte zeigte Entra-Authentifizierung und benutzerdefiniertes Scoring an,
doch in der Auswahl kuratierter Umgebungen wurde die aufgelöste Version des Modells nicht aufgeführt.
Die versionierte Registrierungsseite blieb zugänglich. Ein genehmigter SDK-Ausweichweg
stellte genau diese Umgebung und den unveränderten Adapter zusammen mit dem
in Studio registrierten Modell bereit. Der SDK-Aufruf und authentifiziertes HTTPS lieferten erneut
60 übereinstimmende Vorhersagen zurück; beide Fälle fehlerhafter Eingaben ergaben HTTP 424 mit
Modellstatus 400 und `InvalidRequest`.

Für dieses in Studio trainierte Modell betrug die Genauigkeit auf den zurückgehaltenen Daten **71.67%** gegenüber der
gleichen **68.33%** Baseline. Der Recall für die Todesklasse betrug **26.32%** und der Recall für die Nicht-Todesklasse
betrug **92.68%**. Die höhere Genauigkeit bedeutete nicht, dass die Todesklasse besser erkannt wurde.
Diese Ergebnisse gehören zum separaten Lauf mit VotingEnsemble,
nicht zum zuvor mit dem SDK trainierten RandomForest. Für die gesammelten Klassenbezeichnungen wurde keine AUC auf zurückgehaltenen Daten berechnet.
der gesammelten Klassenbezeichnungen.

Die native Studio-Registerkarte **Test** wurde nach Abschluss der Bereitstellung angezeigt. Ihre
vom Benutzer ausgelöste Anfrage mit einer Zeile zeigte **Modelltest fehlgeschlagen: Netzwerkfehler**,
an, obwohl dieselbe Anfrage über authentifiziertes HTTPS erfolgreich war. Die Browser-
Inferenz ist daher nicht verifiziert; der Erfolg des Dienstes hebt den UI-
Fehler nicht auf. Wechseln Sie nicht stillschweigend die Laufzeitumgebung, deaktivieren Sie nicht die Authentifizierung und schwächen Sie nicht den
Browserschutz. Bewahren Sie für jeden Lauf Bereinigungsnachweise mit genau festgelegtem Umfang auf; die abschließende
Cloud-Abrechnung ist noch nicht verifiziert.

## Übungszeit

Bearbeiten Sie die [Aufgabe](assignment.md). Reichen Sie ohne Azure-Zugriff die lokalen
Prüfungen und eine geprüfte Jobspezifikation ein und kennzeichnen Sie Live-Schritte ausdrücklich als blockiert.
Das ist ein nützlicher Nachweis, aber keine Behauptung, ein Modell bereitgestellt zu haben.

Vergleichen Sie Ihre Erklärung von Klassifizierung und Evaluierung mit den Klassifizierungslektionen von Microsoft
[ML for Beginners](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Dieses ergänzende Material zu klassischem ML ersetzt nicht die Azure-ML-Plattform.

Wenn Sie später generative KI-Anwendungen erstellen möchten, ist Microsofts
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
ein optionaler, separater Lernpfad. Seine Modelle und Anwendungs-Workflows sind
kein Ersatz für das Experiment mit dem klassischen Azure ML SDK v2 in dieser Lektion.

## Lösungs-Walkthrough

Das [Referenznotizbuch](solution/notebook.ipynb) trennt Vorbereitung, Training,
Auswahl,/Registrierung, Bereitstellung und Bereinigung. Lesen Sie vor der Aktivierung jeder Phase die erklärende Zelle.
Der Hilfsbaustein wird mit dem geführten Notizbuch geteilt, sodass
dessen Nutzdaten-Schema und sichere Jobeinstellungen nicht unabhängig voneinander abweichen können.

Die erwarteten lokalen Ergebnisse sind 239/Trainingszeilen und 60/Testzeilen, keine Ziel-/Folgespalten
in den Anfragen und bestandene Offline-Tests. Die Ergebnisse, Metriken und Vorhersagebezeichnungen der Live-Läufe
hängen vom Lauf ab; Fehler und nicht verfügbare Kontingente müssen gemeldet werden.

## Wissensüberprüfung

1. Warum verringert der Ausschluss von `time` das Datenleckrisiko zur Vorhersagezeit, ohne damit klinische Validität nachzuweisen?
2. Welche Kosten können weiterhin anfallen, nachdem ein Trainingscluster mit Mindestgröße null in den Leerlauf wechselt?

## Zusammenfassung des Kapitels

Sie haben einen Datenvertrag mit einem begrenzten, versionierten AutoML-Workflow verknüpft und gelernt,
wo lokale Nachweise an ihre Grenzen stoßen. In der nächsten Lektion 20 erfahren Sie, wie man Nachweise
in realen Anwendungen hinterfragt.

[Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Quellen und Versionsprüfung

Geprüft am 11. Dezember 2026:

- [Azure ML-Versionsverlauf](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) und [Azure Identity-Versionsverlauf](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): Die oben festgelegten Client-Versionen sind aktuell und stabil; noch nicht veröffentlichte Einträge sind keine Installationsziele.
- [PyYAML-Versionen](https://github.com/yaml/pyyaml/releases): Der angeheftete Parser liest exportierte Modellmetadaten mit `safe_load`; das Profil ist keine vollständige transitive Sperrdatei.
- [AutoML mit SDK v2 konfigurieren](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, Klassifizierung und Grenzwerte.
- [Offizielles Beispiel für tabellarisches AutoML](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): untergeordnete Jobs und generierte Artefakte; der Datensatz unterscheidet sich von unserem.
- [MLflow-Leitfaden für verwaltete Endpunkte](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): registrierte Modelle, No-Code und explizites benutzerdefiniertes Scoring sowie `input_data`.
- [Endpunkt-Authentifizierung](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) und [Arbeitsbereichsberechtigungen](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Supporthinweis zu SDK v1](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): Der Support endete am 30. Juni 2026; daraus folgt nicht, dass alle bestehenden v1-Jobs nicht mehr ausgeführt werden konnten.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->