# Arbeiten mit Daten: Nichtrelationale Daten

|![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/de/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Arbeiten mit NoSQL-Daten – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Daten sind nicht auf relationale Datenbanken beschränkt. In dieser Lektion geht es um nichtrelationale Daten und die Grundlagen von Tabellenkalkulationen und NoSQL.

## Lernziele und Voraussetzungen

Aufbauend auf Lektion 05 vergleichen Sie tabellarische Arbeitsmappen mit JSON-Dokumenten, berechnen Gewinne mithilfe von Zellbezügen und filtern Dokumentfelder. Für die Tabellenkalkulationsübung benötigen Sie Excel oder LibreOffice Calc. Für die optionale lokale Cosmos DB-Übung gelten die unten aufgeführten plattformspezifischen Anforderungen; ein Azure-Abonnement ist nicht erforderlich.

## Tabellenkalkulationen

Tabellenkalkulationen sind eine vertraute Möglichkeit, Daten zu speichern und zu erkunden, ohne zuvor eine Datenbank einrichten zu müssen. In dieser Lektion lernen Sie ihre grundlegenden Bestandteile, Formeln und Funktionen kennen. Die Beispiele verwenden Microsoft Excel; andere Tabellenkalkulationsprogramme bieten oft ähnliche Funktionen unter anderen Namen.

![Eine leere Microsoft-Excel-Arbeitsmappe mit zwei Arbeitsblättern](../../../../translated_images/de/parts-of-spreadsheet.120711c82aa18a45.webp)

Eine Tabellenkalkulation ist eine Datei, die im Dateisystem eines Computers, Geräts oder eines cloudbasierten Dateisystems verfügbar ist. Die Software selbst kann browserbasiert sein oder eine Anwendung, die auf einem Computer installiert oder als App heruntergeladen werden muss. In Excel werden diese Dateien auch als **Arbeitsmappen** bezeichnet; diese Bezeichnung wird im weiteren Verlauf dieser Lektion verwendet.

Eine Arbeitsmappe enthält ein oder mehrere **Arbeitsblätter**, die jeweils durch eine Registerkarte gekennzeichnet sind. Ein Arbeitsblatt enthält **Zellen**, in denen Werte oder Formeln stehen. Eine Zelle ist der Schnittpunkt einer Zeile und einer Spalte: Spalten sind mit Buchstaben, Zeilen mit Zahlen gekennzeichnet. Zum Beispiel ist `B3` die Zelle in Spalte B, Zeile 3. Kopfzellen beschreiben, was die Werte in einer Zeile oder Spalte bedeuten.

Um diese Konzepte zu üben, verwenden wir das mitgelieferte Inventarbeispiel, das ursprünglich über [Microsoft-Vorlagen](https://templates.office.com/).

### Inventar verwalten 

Die Tabellendatei „InventoryExample“ enthält eine formatierte Inventarliste mit drei Arbeitsblättern, deren Registerkarten „Inventory List“, „Inventory Pick List“ und „Bin Lookup“ heißen. Zeile 4 des Arbeitsblatts „Inventory List“ ist die Kopfzeile und beschreibt, wofür die einzelnen Zellen in den Spalten stehen.

Öffnen Sie eine Kopie von `InventoryExample.xltm` in Excel mit **deaktivierten Makros**. Für die Übung zum Lesen von Formeln ist kein VBA erforderlich. Prüfen Sie in LibreOffice Calc die Formeln, rechnen Sie jedoch mit einigen Formatierungsunterschieden. Weder das Laden der Datei noch das Anzeigen eines zwischengespeicherten Werts bestätigt, dass die Formeln neu berechnet wurden.

![Eine hervorgehobene Formel aus einer beispielhaften Inventarliste in Microsoft Excel](../../../../translated_images/de/formula-excel.ad1068c220892f5e.webp)

Manchmal hängt der Wert einer Zelle von den Werten anderer Zellen ab. Die Tabelle „Inventory List“ erfasst die Kosten aller Artikel im Inventar. Was aber, wenn wir den Wert des gesamten Inventars wissen möchten? [**Formeln**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) führen Aktionen mit Zelldaten aus und werden in diesem Beispiel verwendet, um die Kosten des Inventars zu berechnen. In der Spalte „Inventory Value“ wurde eine Formel verwendet, um den Wert jedes Artikels zu berechnen, indem die Menge unter der Überschrift „QTY“ mit den Kosten aus den Zellen unter der Überschrift „COST“ multipliziert wird. Wenn Sie auf eine Zelle doppelklicken oder sie markieren, wird die Formel angezeigt. Sie werden feststellen, dass Formeln mit einem Gleichheitszeichen beginnen, auf das die Berechnung oder Operation folgt. 

![Eine hervorgehobene Funktion aus einer beispielhaften Inventarliste in Microsoft Excel](../../../../translated_images/de/function-excel.be2ae4feddc10ca0.webp)

Um die Spalte „Inventory Value“ zu summieren, verwenden Sie Excels [**SUM-Funktion**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Eine Funktion ist eine benannte Berechnung; ihre **Argumente** sind die Werte oder Zellbereiche, die sie verwendet. Zum Beispiel `=SUM(D5:D10)` addiert die Werte in den Zellen D5 bis D10. Prüfen Sie im Inventarbeispiel die Formel in `B3` um zu sehen, welche Zellen mit Inventarwerten in die Summe einfließen.

## NoSQL

NoSQL ist ein Oberbegriff für die verschiedenen Arten, nichtrelationale Daten zu speichern. Der Begriff kann als „non-SQL“, „nichtrelational“ oder „nicht nur SQL“ verstanden werden. Diese Datenbanksysteme lassen sich in vier Typen einteilen.

![Grafische Darstellung eines Schlüssel-Wert-Datenspeichers mit vier unterschiedlichen numerischen Schlüsseln, denen jeweils unterschiedliche Werte zugeordnet sind](../../../../translated_images/de/kv-db.e8f2b75686bbdfcb.webp)
> Quelle: [Michał Białeckis Blog](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Schlüssel-Wert-](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) Datenbanken ordnen eindeutigen Schlüsseln, die als eindeutige Kennungen dienen, jeweils einen Wert zu. Diese Paare werden mithilfe einer [Hashtabelle](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) mit einer geeigneten Hashfunktion gespeichert.


![Grafische Darstellung eines Graphdatenspeichers mit Beziehungen zwischen Personen, ihren Interessen und Orten](../../../../translated_images/de/graph-db.d13629152f79a9da.webp)
> Quelle: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Graph-](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) Datenbanken beschreiben Beziehungen zwischen Daten und werden als Sammlung von Knoten und Kanten dargestellt. Ein Knoten steht für eine Entität, also etwas, das in der realen Welt existiert, etwa eine Studentin oder ein Kontoauszug. Kanten stellen die Beziehung zwischen zwei Entitäten dar. Jeder Knoten und jede Kante besitzt Eigenschaften, die zusätzliche Informationen zu den jeweiligen Knoten und Kanten liefern.

![Grafische Darstellung eines spaltenorientierten Datenspeichers mit einer Kundendatenbank, die die beiden Spaltenfamilien „Identity“ und „Contact Info“ enthält](../../../../translated_images/de/columnar-db.ffcfe73c3e9063a8.webp)

[Spaltenorientierte](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) Datenspeicher organisieren Daten wie relationale Datenstrukturen in Spalten und Zeilen. Jede Spalte ist jedoch in Gruppen unterteilt, die Spaltenfamilien genannt werden. Alle Daten innerhalb einer Spaltenfamilie stehen in Beziehung zueinander und können als Einheit abgerufen und geändert werden. 


### Dokumentdatenspeicher mit Azure Cosmos DB 

[Dokument-](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) Datenspeicher bauen auf dem Konzept eines Schlüssel-Wert-Datenspeichers auf und bestehen aus einer Reihe von Feldern und Objekten. In diesem Abschnitt beschäftigen wir uns mit Dokumentdatenbanken mithilfe des Cosmos DB-Emulators. 

Azure Cosmos DB for NoSQL speichert JSON-Dokumente und unterstützt eine SQL-ähnliche Abfragesprache. `SELECT` und `WHERE` kommt Ihnen aus der [vorherigen Lektion](../05-relational-databases/README.md)bekannt, aber es handelt sich nicht um denselben SQL-Dialekt oder dasselbe relationale Modell. Cosmos DB-Joins erfolgen beispielsweise innerhalb eines Elements und nicht zwischen Containern, wie relationale Joins zwischen Tabellen. Mithilfe des lokalen Cosmos DB-Emulators üben wir den Import und die Abfrage von Dokumenten.

Ein Dokument ist eine Sammlung von Feldern und Objektwerten, wobei die Felder beschreiben, wofür der jeweilige Objektwert steht. Unten sehen Sie ein Beispieldokument.

```json
{
    "firstname": "Eva",
    "age": 44,
    "id": "8c74a315-aebf-4a16-bb38-2430a9896ce5",
    "_rid": "bHwDAPQz8s0BAAAAAAAAAA==",
    "_self": "dbs/bHwDAA==/colls/bHwDAPQz8s0=/docs/bHwDAPQz8s0BAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f95-010a691e01d7\"",
    "_attachments": "attachments/",
    "_ts": 1630544034
}
```

Die in diesem Dokument interessanten Felder sind: `firstname`, `id`, und `age`. Die übrigen Felder mit Unterstrichen wurden von Cosmos DB generiert.

#### Daten mit dem Cosmos DB-Emulator erkunden

Verwenden Sie den **Azure Cosmos DB for NoSQL** -Emulator lokal und nicht ein kostenpflichtiges Azure-Konto. Der [offizielle Installationsleitfaden](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) stellt ein Installationsprogramm für Windows bereit (64-Bit-Windows 10/11 oder Windows Server 2019, administrative Installation, mindestens 2 GB RAM und 10 GB Speicherplatz). Folgen Sie dem Leitfaden, um den Emulator zu starten und seinen lokalen Daten-Explorer zu öffnen. Installieren Sie ihn nur auf einem Computer, auf dem Sie die Berechtigung haben, Zertifikate und Firewallregeln zu ändern.

Linux/macOS-Nutzer sollten sich die [Emulatorvarianten und Einschränkungen](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) und die [Dokumentation zum Linux-Emulator](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux)ansehen, statt davon auszugehen, dass die Windows-Schritte unverändert funktionieren. Die Varianten unterscheiden sich hinsichtlich Plattform und Funktionsumfang. Befolgen Sie die Anweisungen zum Importieren von Zertifikaten; deaktivieren Sie nicht die TLS-Überprüfung. Diese Quellinformationen wurden im Dezember 2026 geprüft; die Benutzeroberfläche des Emulators wurde bei dieser Überarbeitung nicht getestet.

Der Emulator öffnet ein Browserfenster, in dem Sie in der Explorer-Ansicht Dokumente erkunden können.

![Die Explorer-Ansicht des Cosmos DB-Emulators](../../../../translated_images/de/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Erstellen Sie eine lokale Datenbank mit dem Namen `SampleDB` und einen Container mit dem Namen `Persons` mit dem Partitionsschlüssel `/id`. Ein Container enthält Dokumente. Verwenden Sie für reproduzierbare Ergebnisse die sechs Datensätze aus `PersonsData.json`, **nicht** einem versionsabhängigen Beispieldatensatz „Start with Sample“. Mit **„Neues Element“**, fügen Sie jeweils ein Objekt ein und vergeben eine eindeutige Zeichenfolge `id` (`"person-1"` bis `"person-6"`), dann speichern Sie es. Fügen Sie nicht das äußere JSON-Array als einzelnes Element ein. Wenn Sie eine Oberfläche für den Massenimport verwenden, prüfen Sie, ob sie sechs separate Dokumente importiert und eindeutige Zeichenfolgen-IDs generiert oder beibehält.

![Beispieldaten im Cosmos DB-Emulator erkunden](../../../../translated_images/de/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Dokumentdaten mit dem Cosmos DB-Emulator abfragen

Wir können die Beispieldaten auch abfragen, indem wir auf die neue Schaltfläche „SQL-Abfrage“ klicken (die zweite Schaltfläche von links).

`SELECT * FROM c` gibt alle Dokumente im Container zurück. Fügen wir eine WHERE-Klausel hinzu und suchen alle Personen, die jünger als 40 Jahre sind.

`SELECT * FROM c where c.age < 40`

 ![Ausführen einer SELECT-Abfrage auf Beispieldaten im Cosmos DB-Emulator, um Dokumente zu finden, deren Alterswert unter 40 liegt](../../../../translated_images/de/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Bei den sechs mitgelieferten Personen gibt die Abfrage **vier** Dokumente zurück: Christophe, Prema, Arthur und Zoe. Der ältere Screenshot zeigt andere Beispieldaten; Ihre Ergebnisse sollten den mitgelieferten Datensätzen entsprechen.

#### JSON und Dokumente

JSON stellt Objekte, Arrays und primitive Werte dar. Die `PersonsData.json` Datei enthält die sechs oben verwendeten Objekte. Prüfen Sie vor dem Import, ob die IDs eindeutige Zeichenfolgen sind und ob der Partitionsschlüssel stimmt; eine JSON-Antwort ist nicht automatisch ein gültiges Datenbankelement.

Die JSON-Antwort einer API muss möglicherweise vorbereitet werden, bevor sie zu einem Datenbankelement wird: Prüfen Sie ihre Struktur, Kennung, den Partitionsschlüssel und reservierte Felder. Das historische Beispiel unten zeigt einen Tweet, der vom Microsoft-Twitter-Konto abgerufen und als Dokument gespeichert wurde.

```json
{
    "created_at": "2021-08-31T19:03:01.000Z",
    "id": "1432780985872142341",
    "text": "Blank slate. Like this tweet if you’ve ever painted in Microsoft Paint before. https://t.co/cFeEs8eOPK",
    "_rid": "dhAmAIUsA4oHAAAAAAAAAA==",
    "_self": "dbs/dhAmAA==/colls/dhAmAIUsA4o=/docs/dhAmAIUsA4oHAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f84-a0958ad901d7\"",
    "_attachments": "attachments/",
    "_ts": 1630537000
}
```

Die in diesem Dokument interessanten Felder sind: `created_at`, `id`, und `text`.

Dies ist ein **historischer Twitter-Schnappschuss aus dem Jahr 2021**, und keine Aufforderung, die heutige X-/Twitter-API aufzurufen. Ein API-Konto ist nicht erforderlich. Behalten Sie beim Import der bereitgestellten Tweet-Objekte deren Zeichenfolgenfelder `id`, `text` und `created_at`; lassen Sie die von Cosmos generierten Felder `_rid`, `_self`, `_etag`, `_attachments` und `_ts` weg. Der Emulator erzeugt eigene Metadaten.

## 🚀 Herausforderung


Verwenden Sie die zehn historischen Datensätze in `TwitterData.json` in einem separaten Container:

1. Erstellen Sie eine separate Arbeitskopie der JSON-Datei. Behalten Sie für jedes Objekt `id`, `text` und `created_at`bei; entfernen Sie die oben aufgeführten, von Cosmos generierten Felder.
1. Wählen Sie **„Neuer Container“**, und wählen Sie die vorhandene `SampleDB` Datenbank aus. Geben Sie dem Container den Namen `Tweets`.
1. Legen Sie den Partitionsschlüssel fest auf `/id`. Vergewissern Sie sich, dass Sie den **lokalen Emulator**, und kein kostenpflichtiges Azure-Konto verwenden.
1. Öffnen Sie `Tweets` und verwenden Sie **„Element hochladen“** um Ihre bereinigte Kopie zu importieren. Wenn Ihre Emulatorvariante keinen Massenimport unterstützt, verwenden Sie für jedes Objekt **„Neues Element“** .
1. Führen Sie `SELECT * FROM c` aus und überprüfen Sie, ob **zehn separate Elemente**, jeweils ihre ursprüngliche eindeutige Zeichenfolge `id`enthalten. Speichern Sie das äußere Array nicht als einzelnes Element.

Führen Sie einige SELECT-Abfragen aus, um Dokumente zu finden, bei denen das Textfeld „Microsoft“ enthält. Hinweis: Verwenden Sie dazu das Schlüsselwort [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Beispielabfrage: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`Achten Sie auf die hier gezeigte Groß- und Kleinschreibung: Sechs der zehn bereitgestellten Tweet-Objekte enthalten `Microsoft`. Wenn der Emulator nicht verfügbar ist, können Sie trotzdem das JSON untersuchen und einen entsprechenden Python-Filter anwenden (`'Microsoft' in item['text']`) um die Daten zu verstehen; dies **bestätigt nicht die Ausführung** einer Cosmos-Abfrage.

### Optionale Laufzeitvalidierung

Das Hilfsprogramm der Maintainer [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) führt diese Importe und Abfragen mit einem bereits laufenden **NoSQL-** Endpunkt aus. Im Emulator-Modus erstellt es eine eindeutig benannte Validierungsdatenbank, prüft die `/id` Partitionsschlüssel und den Roundtrip der Dokumente und löscht anschließend nur diese Datenbank. Außerdem prüft es, ob ein doppeltes Element mit HTTP 409 und eine fehlerhafte Abfrage mit HTTP 400 abgewiesen werden. Es installiert keinen Emulator, richtet kein Azure-Konto ein und überprüft nicht die Benutzeroberfläche des Daten-Explorers.

Installieren Sie im Stammverzeichnis des Repositorys die optionalen Abhängigkeiten in einer isolierten Umgebung:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Geben Sie vor der Ausführung `COSMOS_KEY` vertraulich über Ihre Umgebung an und setzen Sie `COSMOS_ENDPOINT` auf den HTTPS-Endpunkt Ihres Emulators (standardmäßig ist dies `https://localhost:8081/`). Befolgen Sie die offiziellen Anweisungen zum Importieren von Zertifikaten; `COSMOS_CA_BUNDLE` kann auf ein vertrauenswürdiges PEM-Zertifikatspaket verweisen. Deaktivieren Sie niemals die TLS-Überprüfung und committen Sie keine Schlüssel. Erwartete Anzahlen: **6 Personen, 4 unter 40, 10 Tweets und 6 Treffer für „Microsoft“ unter Beachtung der Groß- und Kleinschreibung**. Fehlende Abhängigkeiten oder Konfiguration führen zu einer als blockiert gemeldeten Prüfung, nicht zu einer bestandenen.

Cloudtests sind ein separater, ausdrücklich autorisierter Wartungspfad und verwenden **schlüssellose Microsoft Entra-Authentifizierung**, nicht `COSMOS_KEY`Ein autorisierter Wartungsmitarbeiter muss zunächst ein dediziertes `dsbeg-validate-*` NoSQL-Konto, eine `dsbeg-validation-*` Datenbank und leere `Persons`/`Tweets` Container mit Partitionsschlüssel `/id` über die Verwaltungs-APIs von Azure. Die Berechtigungen für die Entra-Datenebene ersetzen nicht die Verwaltungsberechtigungen zum Erstellen von Datenbanken und Containern. Verwenden Sie die [Anleitung zu nativen Cosmos DB-Datenebenenrollen](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control)und beschränken Sie die integrierte Rolle „Data Contributor“ auf diese dedizierte Datenbank.

Nachdem Sie die angemeldete CLI-Identität und das Abonnement bestätigt haben, geben Sie den Endpunkt vertraulich an und führen Sie Folgendes aus:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

In diesem Modus importiert und fragt der Helfer nur Daten ab; er erstellt oder löscht die vorbereitete Datenbank nicht. Der Ressourceninhaber muss das dedizierte Konto löschen/Ressourcengruppe im Rahmen eines `finally` Bereinigungspfads und unabhängig überprüfen, ob sie nicht mehr vorhanden sind, selbst wenn die Validierung fehlschlägt. Ein erfolgreicher API-Bericht bestätigt nicht, dass die Bereinigung erfolgt ist. Erteilen Sie für diese Prüfung niemals abonnementweite Berechtigungen.

Cloudtests können Kosten verursachen, und ihr Ergebnis ist kein Beweis dafür, dass der lokale Emulator oder seine Benutzeroberfläche funktioniert. Bei gewöhnlichen Pull Requests dürfen keine Cloudressourcen bereitgestellt und keine Azure-Anmeldeinformationen ausgegeben werden. Sie können die Fixture- und Isolationstests der Standardbibliothek ausführen mit `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Wiederholung und Selbststudium

- Diese Tabelle enthält einige zusätzliche Formatierungen und Funktionen, die in dieser Lektion nicht behandelt werden. Microsoft bietet eine [umfangreiche Bibliothek mit Dokumentationen und Videos](https://support.microsoft.com/excel) zu Excel, falls Sie mehr erfahren möchten.

- Diese Architekturdokumentation beschreibt die Eigenschaften der verschiedenen Arten nichtrelationaler Daten: [Nichtrelationale Daten und NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB ist eine cloudbasierte nichtrelationale Datenbank, in der auch die verschiedenen in dieser Lektion erwähnten NoSQL-Typen gespeichert werden können. Weitere Informationen zu diesen Typen finden Sie in diesem [Cosmos DB Microsoft Learn-Modul](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Aufgabe

[Soda-Gewinne](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->