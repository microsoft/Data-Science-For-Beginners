# Data Science in der Cloud: der Low-Code-/No-Code-Weg

## Einführung

Sie haben geübt, Daten zu erfassen, zu analysieren und zu kommunizieren. Verwenden Sie nun dieselben
Entscheidungen in **Azure Machine Learning Studio** um ein klassisches
tabellarisches AutoML-Experiment zu konfigurieren. AutoML testet Algorithmen und Einstellungen; Sie
entscheiden weiterhin, ob Daten, Ziel und Auswertung angemessen sind.

Die lokale Vorbereitung kann ohne Azure-Konto abgeschlossen werden. Training und
optionale Bereitstellung nutzen kostenpflichtige Ressourcen und erfordern eine ausdrückliche Genehmigung.
Datenerstellung, begrenztes Training, Ergebnisprüfung und Modellregistrierung wurden
in einem vollständigen Browser überprüft. Das optionale Bereitstellen bestand SDK- und HTTPS-Prüfungen,
doch im Testbereich des Browsers wurde ein Netzwerkfehler angezeigt. Die Bereitstellung und
der Validierungsnachweis unten erläutern diese Einschränkung. UI-Bezeichnungen können abweichen; verwenden Sie die
verlinkten offiziellen Anleitungen und halten Sie Abweichungen fest, statt bei einem
kostenpflichtigen Vorgang zu raten.

[Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Lernziele

Sie beschreiben ein Klassifizierungsproblem, prüfen ein versioniertes Datenobjekt,
konfigurieren eine kleine AutoML-Suche und interpretieren deren Validierungsergebnisse. Diese
Fähigkeiten lassen sich auf den Python-SDK-v2-Workflow derselben Plattform in Lektion 19 übertragen.

Außerdem lernen Sie, Training von optionaler Inferenz zu trennen und einen
Bereinigungsnachweis zu führen. Eine erfolgreiche Aktion in der Benutzeroberfläche belegt nicht, dass ein Modell
für die vorgesehene Population sicher oder nützlich ist.

## Grundlagen

Ein **Experiment** fasst zusammengehörige Trainingsaufträge zusammen. Ein **Auftrag** ist ein bestimmter Lauf,
und seine **untergeordneten Aufträge** sind die Durchläufe, in denen verschiedene Modelle getestet werden. Ein **Daten
objekt** bezeichnet einen Datensatz und eine Version, sodass Sie die Eingaben später nachverfolgen können.

Unser Beispiel verwendet den historischen Datensatz Heart Failure Clinical Records.
`DEATH_EVENT` ist der Tod während der Nachbeobachtung bei Patienten, die bereits an Herz
insuffizienz litten – kein Herzinfarkt und kein erstmaliges Auftreten einer Herzinsuffizienz. Dies ist nur eine
Lernübung, kein medizinischer Vorhersagedienst. Die Nachbeobachtungszeiträume variieren, die
Kohorte ist klein, und eine binäre Klassifizierungsübung ersetzt weder eine Überlebenszeitanalyse
noch eine klinische Validierung.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Daten verstehen und vorbereiten

Entscheiden Sie zunächst, welche Informationen zum Zeitpunkt einer Vorhersage verfügbar wären. Für diese
Übung verwenden wir Ausgangsmessungen und schließen die Nachbeobachtungsdauer aus `time`.
Wenn eine Messung einbezogen wird, die erst später bekannt ist, handelt es sich um **Datenleckage zum
Vorhersagezeitpunkt**: sie kann die Validierung besser erscheinen lassen, ohne eine reale Vorhersage zu verbessern.

Die ursprüngliche CSV-Datei enthält diese 13 Spalten. Behalten Sie numerische Binärspalten als 0/1;
bei; wandeln Sie sie nicht willkürlich in Zeichenfolgen oder boolesche JSON-Werte um, und zwar weder beim
Training noch bei der Inferenz.

| Spalte | Bedeutung / Einheiten |
| --- | --- |
| `age` | Alter in Jahren |
| `anaemia` | Verringerung der roten Blutkörperchen oder des Hämoglobins, codiert als 0/1 |
| `creatinine_phosphokinase` | CPK-Enzymwert, mcg/L in der Quellenbeschreibung |
| `diabetes` | Diabetesindikator, 0/1 |
| `ejection_fraction` | Prozentsatz des Blutes, das bei jeder Kontraktion das Herz verlässt |
| `high_blood_pressure` | Hypertonieindikator, 0/1 |
| `platelets` | Thrombozyten, Kilothrombozyten/mL in der Quellenbeschreibung |
| `serum_creatinine` | Serumkreatinin, mg/dL |
| `serum_sodium` | Serumnatrium, mEq/L |
| `sex` | Binäre Geschlechtscodierung der Quelle; leiten Sie daraus keine umfassende Geschlechtsdefinition ab |
| `smoking` | Raucherindikator, 0/1 |
| `time` | Nachbeobachtungszeitraum in Tagen; aus den Ausgangsmerkmalen ausschließen |
| `DEATH_EVENT` | Tod während der Nachbeobachtung, 0/1; Zielwert, niemals ein Eingabemerkmal |

Verwenden Sie den [UCI-Datensatz](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([ZIP-Download](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Der [Kaggle-Spiegel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
ist nur dann eine alternative Quelle, wenn die CSV-Datei der unten angegebenen Prüfsumme entspricht.
Geben Sie die [Namensnennung gemäß CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
an und zitieren Sie die Quelle: Chicco und Jurman (2020), *Maschinelles Lernen kann den
Überlebensstatus von Patienten mit Herzinsuffizienz allein anhand von Serumkreatinin und Ejektions
fraktion vorhersagen*. Die ursprüngliche klinische Kohorte wird in der verlinkten
Datensatzdokumentation beschrieben. Der Titel der Arbeit ist keine klinische Empfehlung.

Die überprüfte Quelle enthält **299 Zeilen, 203 Zielwerte mit dem Wert 0 und 96 mit dem Wert 1**. Der SHA-256-Hash der
CSV-Datei lautet:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Verwenden Sie [die lokalen Vorbereitungsschritte aus Lektion 19](../19-Azure/README.md#acquire-and-prepare-the-data)
für die exakte Aufteilung in 239 Trainingszeilen und/60 Testzeilen. Die Ausführung dieses kleinen lokalen
Hilfsprogramms ist eine optionale Vorbereitung für diese Low-Code-Lektion, kein Azure-SDK-Training.
Eine Lehrkraft kann Lernenden, die vollständig über die Benutzeroberfläche arbeiten möchten, die vorbereiteten Ordner und das Manifest
bereitstellen. Ersetzen Sie den Datensatz nicht stillschweigend durch einen ungeprüften
Datensatz.

Laden Sie nur den `artifacts/train` Ordner hoch. Er enthält `records.csv`, mit 11
Ausgangsmerkmalen und `DEATH_EVENT`sowie eine `MLTable` Datei. `MLTable` ist eine kleine
Textdatei mit Leseanweisungen: Sie nennt die CSV-Datei und legt deren Trennzeichen,
Codierung, Kopfzeilen und den Integer-Typ von `DEATH_EVENT`fest. CSV-Text enthält keine
Spaltentypen. Ohne eine explizite Umwandlung in Integer kann Studio Dezimalwerte
für Labels ableiten und sie für die Klassifizierung ablehnen, selbst wenn alle Werte 0 oder 1 sind.
Der **Tabellen (mltable)** Workflow von Studio erfordert diese Datei zusammen mit den Daten;
das Hochladen allein der CSV-Datei reicht nicht aus.

Prüfen Sie, dass dieser Ordner nur diese beiden Dateien enthält und dass `time` aus der CSV-Datei
entfernt wurde. Behalten Sie `artifacts/test/records.csv` und `request.json` lokal
für die abschließende Auswertung. Es gibt 19 positive Testfälle. Laden Sie nicht den gesamten
Artefakte-Ordner hoch, da sich darin Trainings- und Testzeilen mischen würden.

## 2. Ein kleines Studio-Experiment konfigurieren

Legen Sie vor dem Öffnen von Studio einen vorhandenen Arbeitsbereich, ein Abonnement, eine/Ressourcen
gruppe, eine Region, von einem Administrator genehmigte Berechtigungen, CPU-Kontingent, Geldbudget
und zuständige Person für die Bereinigung fest. Erstellen Sie keinen Arbeitsbereich und fordern Sie keine weitreichende Besitzerrolle an,
nur um einen Berechtigungsfehler zu umgehen. Ein Abonnementangebot oder Guthaben
garantiert nicht, dass dieses Experiment kostenlos ist.

Melden Sie sich erst nach der [Genehmigung bei Azure Machine Learning Studio](https://ml.azure.com) an. Das
offizielle No-Code-Tutorial [dokumentiert die Bildschirme zur Auftragserstellung, verwendet jedoch einen](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
anderen Datensatz **Einige**. Bereitstellungsbeispiele auf dieser
Seite beschreiben noch ACI/mit deaktivierter Authentifizierung
für das Bereitstellen; **verwenden Sie diese Einstellungen hier nicht**. Unsere optionale Bereitstellung orientiert sich stattdessen am
aktuellen Leitfaden für verwaltete MLflow-Endpunkte.

Verwenden Sie einen vollwertigen Browser für die interaktive Anmeldung und schließen Sie dort alle Windows-Hello-,
Sicherheitsschlüssel- oder Mehrfaktorabfragen ab. Überprüfen Sie **Profil** und **Verzeichnis
wechseln** damit der Browser das genehmigte Konto, Verzeichnis und Abonnement verwendet.
Die Azure-CLI-Authentifizierung erfolgt getrennt: Eine funktionierende CLI-Sitzung bestätigt nicht,
welches Konto Studio verwendet.

1. Wählen Sie den genehmigten Arbeitsbereich aus. Gehen Sie zu **Erstellung → Automatisiertes ML → Neuer
   Auftrag für automatisiertes ML**. Im überprüften Assistenten sind die Einstellungen gruppiert unter **Trainings
   methode**, **Grundeinstellungen**, **Aufgabentyp und Daten**, **Aufgabeneinstellungen**,
   **Compute** und **Überprüfen**. Wählen Sie bei einer Abfrage nach der Methode das automatisierte Training aus.
2. Geben Sie unter **Grundeinstellungen**, einen Experimentnamen wie `heart-failure-education`
   an und vergeben Sie einen eindeutigen Auftragsnamen, den Sie dokumentieren.
3. Wählen Sie unter **Aufgabentyp und Daten**, die Option **Klassifizierung**. Wählen Sie für ein neues Datenobjekt
   die Option **Erstellen** und nennen Sie es `heart-failure-baseline-studio`. Wenn dieser Name
   bereits vorhanden ist, lassen Sie den Auftragsassistenten geöffnet und öffnen Sie die **Daten**
   liste des Arbeitsbereichs in einem anderen Browser-Tab. Wählen Sie das vorhandene Datenobjekt aus und dann
   **Neue Version** anstatt einen doppelten Namen zu erstellen. Lassen Sie in beiden Abläufen
   **Tabelle (mltable)** als Typ eingestellt und wählen Sie dann **Aus lokalen Dateien**.
4. Wählen Sie den genehmigten Datenspeicher und dann **Ordner hochladen** und wählen Sie ausschließlich
   `artifacts/train`. Die zugehörige `MLTable` Datei muss auf `./records.csv` mit einem Komma als
   Trennzeichen, UTF-8-Codierung, Kopfzeilen in der ersten Zeile und einer Integer-Umwandlung für
   `DEATH_EVENT`verweisen; das Vorbereitungshilfsprogramm schreibt diese Einstellungen. Vergewissern Sie sich, dass beide
   Dateien vollständig hochgeladen wurden und
   **Vorhandene überschreiben** deaktiviert ist. Bei diesem Ablauf werden die `MLTable`
   Leseanweisungen statt eines separaten CSV-Formatbildschirms verwendet.
5. Überprüfen und erstellen Sie das Datenobjekt. Ein neues Datenobjekt beginnt mit Version `1`; eine Korrektur
   erstellt eine neue Version. Notieren Sie Typ, ID und Version. Kehren Sie zum Auftrags
   assistenten zurück, **aktualisieren Sie** die Datenliste und wählen Sie das Datenobjekt ausdrücklich erneut aus:
   Durch das Aktualisieren allein kann die vorherige Auswahl beibehalten werden. Überschreiben Sie keine Dateien,
   die einer früheren Version zugrunde liegen. Der separate Name verhindert eine Verwechslung mit der MLTable aus Lektion 19.
   `heart-failure-baseline-train:1` Prüfen Sie, dass die Quelldatei 239 Zeilen
   und 12 numerische Spalten sowie beide Zielklassen enthält und kein `time`enthält; prüfen Sie außerdem
   die von Studio eingelesenen Spalten, bevor Sie das Training starten.
6. Wählen Sie `DEATH_EVENT` als Zielwert aus und prüfen Sie, dass Studio einen Integer
   statt **Dezimal**. meldet. Wählen Sie **AUCWeighted** als primäre Metrik
   (SDK-Schreibweise: `AUC_weighted`). Wählen Sie **K-fache Kreuzvalidierung** und setzen Sie
   **Anzahl der Kreuzvalidierungen** auf **3**. Wenn Sie die Datenauswahl ändern, kann
   dieses Feld zurückgesetzt werden; prüfen Sie es daher vor dem Absenden erneut. Belassen Sie **Testdaten** auf
   **Keine**; und verwenden Sie die zurückgehaltene Testdatei nicht für die Modellauswahl.
7. Öffnen Sie **Zusätzliche Konfigurationseinstellungen anzeigen**. Deaktivieren Sie **Bestes Modell erklären
   und** das **Aktivieren des Ensemble-Stackings**. Deaktivieren Sie **Alle unterstützten
   Modelle verwenden**, und wählen Sie dann **LogisticRegression** und **RandomForest** unter
   **Zulässige Modelle**. Lassen Sie die optionale Einstellung **Positive Klassenbezeichnung** leer, damit sie
   automatisch ausgewählt wird. Dies ist eine Modelleinstellung, kein Anmeldefeld: Schließen Sie
   Vorschläge des Passwort-Managers und entfernen Sie automatisch ausgefüllte Kontodaten.
   Speichern Sie diese Einstellungen. Dokumentieren Sie eine gleichwertige Ausschlussliste, falls Ihre Benutzeroberfläche
   stattdessen diese anbietet.
8. Klappen Sie **Grenzwerte**. auf. Setzen Sie **Maximale Anzahl von Durchläufen** auf **3**, **Maximale Anzahl gleichzeitiger Durchläufe**
   auf **1**, **Maximale Anzahl von Knoten** auf **1**, **Experimentzeitlimit (Minuten)** und **20**
   Iterationszeitlimit **Minuten (auf)** . Die überprüfte Studio-Oberfläche **15**. lehnt Iterationszeitlimits unter 15 Minuten ab; übernehmen Sie das Fünf-Minuten-Limit aus dem SDK-Beispiel nicht
   in dieses Feld. Achten Sie auf Inline-Validierungsmeldungen,
   bevor Sie fortfahren.
   Wählen Sie einen genehmigten CPU-
9. Computecluster **mit einer**, Mindestanzahl von **0**, höchstens **1** Knoten
   und **120 Sekunden** Leerlaufzeit bis zum Herunterskalieren. Verwenden Sie keine dauerhaft laufende
   Compute-Instanz und übernehmen Sie keine ungeprüften Serverless-Standardwerte. Wählen Sie die tatsächliche SKU
   erst nach Prüfung von Arbeitsspeicher, Preis, regionaler Kapazität und Kontingent aus.
10. Überprüfen Sie alle Einstellungen, bevor Sie den **Trainingsauftrag übermitteln**. Wenn die aktuelle Benutzeroberfläche
    die Grenzwerte nicht abbilden kann, brechen Sie vor dem Absenden ab und verwenden Sie die explizite SDK-v2-
    Konfiguration aus Lektion 19, anstatt uneingeschränkte Standardwerte zu akzeptieren.

Die überprüfte Studio-Oberfläche bietet einen Schalter für Stacking, aber keinen separaten Schalter für Voting.
Beide Methoden kombinieren trainierte Modelle; das Deaktivieren von Stacking allein belegt nicht,
dass Voting deaktiviert ist. Ein Auftrag mit Voting-Ensemble kann nach den Suchdurchläufen zusätzliche Arbeit verursachen.
Das SDK-Profil aus Lektion 19 deaktiviert ausdrücklich beide Methoden und
verwendet Durchlaufzeitlimits von fünf Minuten. Wählen Sie das Profil, das zu Ihrem genehmigten
Budget passt, statt die beiden Konfigurationen als identisch zu behandeln.

Überwachen Sie den Auftrag und die Kosten. Brechen Sie einen nicht abgeschlossenen Lauf nach einer
Laufzeit von 30 Minuten in Studio ab, überprüfen Sie den Abbruch und bereinigen Sie anschließend die Ressourcen. Suchzeitlimits sind keine
harte Ausgabenobergrenze: Bereitstellung, Erklärungen und andere Vorgänge können zusätzliche Zeit
und Kosten verursachen. Ein kleines Budget kann berechtigterweise dazu führen, dass kein erfolgreiches Modell entsteht.

## 3. Das Ergebnis prüfen, nicht nur die Bestenliste

Wenn der übergeordnete Auftrag den Status **Abgeschlossen**, erreicht hat, öffnen Sie **Modelle und untergeordnete Aufträge** und prüfen Sie
die Metriken des **ausgewählten Durchlaufs**. . Dokumentieren Sie die IDs des übergeordneten und des untergeordneten Auftrags, die Version der Trainings
daten, die aufgelöste Umgebungsversion, die Metrik und die Validierungsmethode.
Prüfen Sie neben AUC auch die Konfusionsmatrix und den Recall für die einzelnen Klassen.

„Am besten“ bedeutet: am besten unter den mit dieser Metrik getesteten Durchläufen – nicht bestmöglich,
unverzerrt oder klinisch valide. Feature-Erklärungen beschreiben das Verhalten des angepassten Modells,
keine kausalen Zusammenhänge. Das Erstellen von Erklärungen ist ein optionaler,
separat zu budgetierender Auftrag.

Suchen Sie im ausgewählten untergeordneten Auftrag unter **Ausgaben und Protokolle**, den MLflow-Modellordner,
der `MLmodel`enthält, sowie dessen Signatur, `conda.yaml`, `python_env.yaml`,
`requirements.txt` und das gespeicherte Modell. Lesen Sie neben den Feature-Namen auch die Laufzeitmetadaten;
die Trainingslaufzeit ist von Ihrer lokalen Python-Umgebung getrennt.
Öffnen Sie in der Symbolleiste des untergeordneten Auftrags

Weitere Befehle → Modell registrieren **Wählen Sie die benannte**. Ausgabe aus, die den Ordner enthält, bestätigen Sie den
MLflow **Typ und geben Sie einen Modell** namen und eine Version ein. Prüfen Sie alles vor dem
Registrieren **. Folgen Sie dem Erfolgslink und prüfen Sie**. Typ und Version des Modells sowie den Link
Vom Auftrag erstellt **mit dem ausgewählten untergeordneten Auftrag.** Wenn die Artefakte fehlen, untersuchen Sie den Auftrag, statt einen anderen auszuwählen
.
zufällige Pickle-Datei. Vergleiche sie mit
[der offiziellen Registrierungsanleitung](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Optionale HTTPS-Bereitstellung und Bereinigung

Du kannst die Trainingslektion abschließen, ohne einen Webdienst laufen zu lassen.
Die Bereitstellung ist optional und hat separate Kontingent-/berechtigungen/und Budgetbeschränkungen.
Verwaltete Onlineinstanzen können Kosten verursachen, auch wenn keine Anfragen eingehen.

Um die Inferenz auszuprobieren, verwende **Endpunkte → Echtzeitendpunkte → Erstellen** und wähle
das registrierte MLflow-Modell aus. Wähle **Weitere Optionen** anstatt sofort
den Bereich für die Schnellbereitstellung abzusenden: Standardmäßig waren drei Instanzen vorausgewählt.
Wähle unter **Endpunkt**, einen eindeutigen Namen, **verwaltete** Compute-Ressourcen und **Microsoft Entra
tokenbasierte (Azure AD)** Authentifizierung (`aad_token`). Vergewissere dich, dass die angemeldete
Identität über Berechtigungen zum Bewerten verfügt. Überprüfe die Bereitstellungs- und Compute-Einstellungen,
einschließlich genau einer genehmigten Serving-Instanz, bevor du etwas absendest.

Die MLflow-Bereitstellung ohne Code kann aus dem Modell eine Bewertungsumgebung erstellen.
Überprüfe deren Abhängigkeiten und die genehmigten Paketquellen deiner Organisation, bevor du
einen Build zulässt. Lektion 19 stellt stattdessen eine aufgelöste, von Microsoft kuratierte
Umgebung mit einem expliziten Bewertungsadapter bereit und überprüft die heruntergeladenen Modell-
Artefakte.

Im Schritt **Code + Umgebung** des erweiterten Assistenten gibt es eine Option **Umgebung anpassen
und Bewertungsskript** umschalten. Wähle für diesen expliziten Pfad
[den Bewertungsadapter aus Lektion 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) und die exakt kuratierte
Umgebungsversion aus, die für das Modell aufgezeichnet wurde. Ersetze sie nicht durch die neueste Version im Auswahlmenü. In der überprüften Oberfläche
wurde `ai-ml-automl:65` angezeigt, aber
die Filterung nach der aufgelösten Version des Modells `41` ergab keine Treffer. Die
Versionsseite der Registry und die SDK-Referenz waren weiterhin verfügbar. Wenn die erforderliche
Version oder Authentifizierungseinstellungen im Assistenten nicht verfügbar sind, brich ab, bevor du
**Bereitstellen** auswählst, und verwende mit Genehmigung die explizite SDK-Konfiguration aus Lektion 19;
deaktiviere die Authentifizierung nicht und erstelle keine ungeprüfte Ersatzumgebung.

Halte fest, ob die Bereitstellung über Studio oder das SDK erstellt wurde. Überprüfe anschließend
die tatsächliche Serving-Umgebung und die Modellsignatur anhand der Anfrage mit 11 Merkmalen.
Warte, bis der Bereitstellungsstatus **Erfolgreich**; In der überprüften Oberfläche
wurde „Test“ nicht angezeigt, während die Bereitstellung noch erstellt wurde. Öffne **Testen** während die Bereitstellung noch erstellt wurde. Öffne **Testen**,
wähle explizit die gewünschte Bereitstellung aus und füge die vorbereitete Anfrage ein. `request.json`.
Dieses kürzere Beispiel zeigt dieselbe Struktur mit einer Zeile:

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

Die obige Zeile ist synthetisch und veranschaulicht nur das Format. Nimm niemals das Ziel
oder die Dauer der Nachbeobachtung in die Anfrage auf. Dieser `input_data` Umschlag entspricht dem Serving ohne Code von MLflow
und dem Adapter aus Lektion 19; andere benutzerdefinierte Skripte können ein
anderes Format erfordern. Überprüfe, ob der Endpunkt-URI mit
HTTPS **beginnt.**, Lass die TLS-Überprüfung aktiviert und füge niemals
Anmeldedaten in ein gespeichertes Notebook ein.

Wähle **Testen** aus und überprüfe die tatsächliche Antwort. Wenn der Bereich
**Netzwerkfehler**, meldet, werte diese Meldung nicht als Vorhersage und ändere nicht
die Authentifizierung, TLS- oder Browser-Schutzmaßnahmen, um sie verschwinden zu lassen. Halte den
Browserfehler getrennt von etwaigen autorisierten SDK-/HTTPS-Prüfungen fest. Während der
Validierung war eine Anfrage mit einer Zeile aus dem reservierten Testsatz über
authentifiziertes HTTPS erfolgreich, aber in Studio wurde für dieselbe Anfrage
**Modelltest fehlgeschlagen: Netzwerkfehler**.

Erwarte pro Zeile ein Klassenlabel, keine garantierte `[true, false]` Sequenz. Eine Null
bedeutet, dass das angepasste Modell die Klasse „kein dokumentierter Todesfall während der Nachbeobachtung“ ausgewählt hat;
sie bescheinigt nicht, dass eine Person sicher ist oder keinen Herzinfarkt erleiden wird. Verwende
die tatsächlich zurückgehaltenen Labels einmalig, um Genauigkeit, Recall und eine Mehrheitsklassen-
Baseline anzugeben. Dokumentiere die Unsicherheit, statt den endgültigen Testsatz zum Abstimmen zu verwenden.

Lösche nach dem Testen – oder nach einer fehlgeschlagenen Bereitstellung – **nur den Endpunkt und die Bereitstellungen**
dieser Übung. Brich nicht abgeschlossene Aufträge ab, lösche den dedizierten Trainingscluster und halte
die Ausführung an;/lösche alle separat erstellten Compute-Instanzen. Überprüfe, dass diese
Namen nicht mehr vorhanden sind und keine Knoten laufen. Dokumentiere den Bereinigungsnachweis. Hochgeladene
Daten, Modellressourcen, Speicher, Registry-Images und Protokolle können weiterhin Kosten verursachen;
das Archivieren von Ressourcen löscht ihre Daten nicht. Das Löschen der gesamten Ressourcengruppe
erfordert eine separate Bestätigung, dass alle Ressourcen zu dieser Übung gehören.
Die Soft-Delete-Aufbewahrung von Azure ML kann den Namen eines entfernten Arbeitsbereichs reservieren. Verwende für eine neue Wegwerf-Übung einen
neuen Namen, anstatt einen Arbeitsbereich wiederherzustellen oder endgültig zu löschen, dessen Eigentümerschaft du nicht überprüft hast.
den Arbeitsbereich nicht endgültig zu löschen.

## Alles zusammenführen

Studio und SDK v2 bilden dieselben ML-Entscheidungen ab, auch wenn sich ihre Assistenten für Datenressourcen
unterscheiden. Bewahre den ursprünglichen Daten-Hash, das Manifest der vorbereiteten Aufteilung und die exakten
Ressourcen-IDs/-versionen, Auftrags-/umgebung,/Modell-IDs, Auswertung und Bereinigung zusammen auf.

Am 11. Dezember 2026 lud der vollständige Browserdurchlauf die vorbereiteten Trainings-
daten hoch, erstellte eine korrigierte Version der Ressource mit ganzzahligem Zielwert und übermittelte einen begrenzten
Studio-Auftrag. Er wurde in etwa 12 Minuten abgeschlossen. Die Bestenliste enthielt zwei
RandomForest-Versuche und ein siegreiches VotingEnsemble mit kreuzvalidierter
gewichteter AUC **0.7644**. Die Metriken des Gewinners, die MLflow-Dateien und die Laufzeitmetadaten
wurden überprüft, bevor das Modell über Studio registriert wurde.

Die rohe Konfusionsmatrix fasste die drei Validierungsfaltungen zusammen. Die Zeilen sind tatsächliche
Labels und die Spalten vorhergesagte Labels:

| Tatsächliche Klasse | Vorhergesagt 0 | Vorhergesagt 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

Für Klasse 1 ist der **Recall** der Anteil der tatsächlichen positiven Fälle, die gefunden wurden:
`38 / (39 + 38)`, also **49.35%**. Das ist ein nützlicher Hinweis darauf, das
Modell nicht allein anhand der AUC zu beurteilen. Diese Zählwerte beschreiben die Trainingszeilen der Kreuzvalidierung,
nicht den zurückgehaltenen Testsatz mit 60 Zeilen. Verhältnisse, die aus zusammengefassten Zählwerten berechnet werden, können außerdem
von den Studio-Durchschnittswerten der Metriken pro Faltung abweichen.

Der Endpunkt-Assistent wurde separat überprüft: Entra-Authentifizierung und ein benutzerdefiniertes
Bewertungsskript waren verfügbar, aber die exakt kuratierte Laufzeit war nicht aufgeführt.
Die genehmigte SDK-Ausweichlösung stellte das in Studio registrierte Modell mit dem Kursadapter
und der exakten Laufzeit bereit. Sowohl der SDK-Aufruf als auch authentifiziertes HTTPS lieferten
dieselben 60 Vorhersagen für die zurückgehaltenen Daten. Anfragen mit fehlenden Spalten und übergroßen Ganzzahlen
wurden mit HTTP 424 und Modellstatus 400 abgewiesen und nicht als Vorhersagen gezählt.

Für diesen unberührten Testsatz betrug die Genauigkeit **71.67%**, im Vergleich zu einer **68.33%**
Mehrheitsklassen-Baseline. Der Recall für die Todesfallklasse betrug **26.32%** (5 von 19 Fällen);
der Recall für die Nicht-Todesfallklasse betrug **92.68%** (38 von 41). Dies sind andere Zeilen und
Metriken als die oben aufgeführten Ergebnisse der Kreuzvalidierung. Es wurden nur Klassenlabels
erfasst, daher wurde keine AUC für den zurückgehaltenen Testsatz berechnet.

Der native Tab „Test“ wurde nach der Bereitstellung überprüft. Eine durch den Benutzer ausgelöste Anfrage
zeigte **Modelltest fehlgeschlagen: Netzwerkfehler**, an, sodass die Inferenz im Browser trotz der erfolgreichen Dienstprüfungen
nicht verifiziert ist. Dies ist keine Behauptung, dass die Bereitstellung ausschließlich über die
Benutzeroberfläche erfolgte oder dass der UI-Ablauf durchgehend erfolgreich war. Die Ergebnisse des separat mit dem SDK trainierten
Modells findest du in Lektion 19. Kontingent, Berechtigungen, Umgebungskompatibilität, Bereitstellung, Kosten
und Bereinigung müssen auch bei dir überprüft werden; eine frühere Prüfung ist weder eine Garantie noch eine klinische Validierung.
eine frühere Prüfung ist weder eine Garantie noch eine klinische Validierung.

## Übungszeit

Schließe die [Aufgabe](assignment.md)ab. Wenn kein Cloudzugriff verfügbar ist, reiche
einen Datenvertrag und einen kommentierten Konfigurationsplan ein, in dem die Live-Schritte ausdrücklich als blockiert
gekennzeichnet sind; erfinde keine Screenshots oder Metriken.

Weitere Hintergrundinformationen zu klassischem ML findest du im Lehrplan von Microsoft
[ML for Beginners zur Klassifizierung](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Er ergänzt die Konzepte der Auswertung, ohne die Plattform dieser Lektion zu ändern.

Als separates optionales Thema kannst du Microsofts
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners).
erkunden. Die Lektionen zu generativen KI-Anwendungen ersetzen weder dieses klassische Azure-ML-
Studio-Experiment noch ergänzen sie die Anforderungen der Aufgabe.

## Lösungsdurchgang

Vergleiche deine Konfiguration mit der Tabelle und den begrenzten Auftragseinstellungen in
[Lektion 19](../19-Azure/README.md). Die Referenz enthält Prüfungen lokaler Anfragen
und einen optionalen, abgesicherten Azure-Workflow. Ein anderer siegreicher Algorithmus oder eine andere
Vorhersage ist für sich genommen kein Fehler.

Prüfe stattdessen, ob die Ziel-/und Merkmalsvariablen korrekt sind, der Testsatz zurückgehalten wurde,
die Metriken endlich sind, die Abstammung dokumentiert ist und die Bereinigung überprüft wurde. Ein fehlendes Kontingent
oder ein erfolgloser Trainingslauf sollte ehrlich dokumentiert werden.

## Wissensüberprüfung

1. Warum sollte eine Nachbeobachtungsmessung von einer Vorhersage auf Grundlage einer Baseline ausgeschlossen werden?
2. Warum belegt eine hohe Validierungs-AUC nicht den klinischen Nutzen?

## Zusammenfassung des Kapitels

Du hast Entscheidungen zum Datensatz mit dem AutoML-Workflow in Studio verknüpft und gelernt,
ein kleines Bildungsexperiment von einem Betriebssystem zu unterscheiden. In der
nächsten Lektion drückst du dieselben Entscheidungen mit dem unterstützten SDK v2 aus.

[Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Wiederholung und Selbststudium

Quellen, geprüft am 11. Dezember 2026:

- [AutoML konfigurieren](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Verwaltete MLflow-Endpunkte und Eingabeformat](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Onlineendpunkte authentifizieren](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [UCI-Datensatz und Quellenangabe](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Die älteren Screenshots im Repository sind historische Illustrationen und kein Beleg
für das aktuelle Verhalten der Benutzeroberfläche. Eine Einstellung von Azure Container Instances wird damit nicht impliziert;
dieser Kurs verwendet nun authentifizierte verwaltete Endpunkte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->