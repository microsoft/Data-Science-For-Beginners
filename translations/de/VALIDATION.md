# Validierung des englischsprachigen Kurses

Der Kurs umfasst ausführbare Referenzbeispiele, absichtlich unvollständige Übungen für Lernende
und Aktivitäten, für die ein Browser, eine Tabellenkalkulation, R oder ein Azure-Konto erforderlich ist.
Für diese sind unterschiedliche Prüfungen nötig. Ein erfolgreicher Python-Import oder JavaScript-Build
beweist nicht, dass jede Lektion funktioniert.

Folgen Sie zuerst [INSTALLATION.md](INSTALLATION.md) . Verwenden Sie eine isolierte Python-Umgebung
und das eingecheckte Abhängigkeitsprofil. Das lokale Profil ist getrennt vom Profil des
[Azure Machine Learning SDK](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Der Cloud-Track bleibt klassisches tabellarisches maschinelles Lernen in Azure ML Studio
und SDK v2 und ist keine Migration zu einer anderen KI-Plattform.

## Ausschließlich englischsprachiger Umfang

`scripts/english-manifest.json` kennzeichnet die englischsprachigen Unterrichts- und Bereitstellungs-
quellen. `scripts/python-assets.json` ordnet Notebooks nach Rolle und Ausführungsanforderungen
. Fügen Sie den verfassten englischsprachigen Quizkatalog unter
`quiz-app/src/assets/translations/en`ein; schließen Sie alle nicht englischsprachigen Kataloge aus,
Stamm-/und verschachtelte Übersetzungsbäume sowie `translated_images`.
Generierte `artifacts` Verzeichnisse sind ausgeschlossen, damit lokale Validierungsausgaben
nicht als Lehrplanquellen gezählt werden.

Füllen Sie TODOs für Lernende nicht aus, nur um einen erfolgreichen Durchlauf zu erzielen. Reparieren Sie nicht das
absichtlich fehlerhafte HTML-Formular in der Vorbereitungsaufgabe, als wäre es die
Referenzlösung. Ändern Sie keine generierten Übersetzungsabschnitte in Stammdateien.
Wenn Sie ein englischsprachiges Asset hinzufügen, aktualisieren Sie dessen Inventar und Abnahmeprüfungen.

## Lokale Python-Beispiele

Führen Sie im Stammverzeichnis des Repositorys Folgendes aus:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Die Beispieltests starten Skripte im Stammverzeichnis des Repositorys, in ihrem eigenen Verzeichnis
und in einem unabhängigen Verzeichnis; sie prüfen aussagekräftige Ergebnisse und sechs tatsächliche PNG-
Dateien. Außerdem decken sie umgeleitete Windows-Ausgaben und die Vogel-Workflow-
interaktiven/und nicht interaktiven Modi ab. Generierte Dateien verbleiben in einem temporären Verzeichnis.

Das festgelegte Profil wurde unter Windows mit/Python 3.13 aufgelöst; Windows-spezifische Abhängigkeiten
sind entsprechend gekennzeichnet. CI installiert es in neuen Linux- und Windows-Umgebungen
für die genaue CPython-3.13.5-Lehrbaseline und die aktuellen Versionen/3.12 und 3.13
der Wartungsreleases. Die ältere Baseline ist keine Empfehlung für Sicherheitsupdates; siehe
[INSTALLATION.md](INSTALLATION.md). Notieren Sie die tatsächliche Interpreterversion und
das Ergebnis jedes Jobs, statt die Kompatibilität aus einem anderen lokalen Durchlauf abzuleiten.
`requirements.in` dokumentiert direkte Abhängigkeitsbereiche; Maintainer sollten Änderungen bewusst auflösen
und testen, statt die gesamte Umgebung zu entpinnen, um ein einzelnes Paket zu korrigieren.
Dieses Lehrprofil pinnt pandas 2.3. Ein separater Linux-/CPython-3.13.5-
Kompatibilitätsjob aktualisiert nur pandas auf die aktuelle 3.x-Version und führt dieselben Prüfungen aus,
ohne die Sperrdatei des Lehrprofils zu ändern. Melden Sie die tatsächliche
pandas-Version und das Ergebnis dieses Jobs separat.

## Notebooks mit frischem Kernel

Prüfen Sie zunächst die Struktur und melden Sie die Rolle jedes Assets:

```console
python scripts/validate_notebooks.py
```

Führen Sie die geprüften lokalen Python-Referenznotebooks aus:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Verwenden Sie `--only <path-fragment>` für einen gezielten erneuten Durchlauf. Der Runner verwendet den Kernel dieses Interpreters
und keinen beliebigen, vom Benutzer installierten Jupyter-Kernel. Er kopiert unterstützende
Assets in ein temporäres Verzeichnis, führt die Ausführung am jeweils deklarierten Notebook-Speicherort durch,
begrenzt die Laufzeit von Zellen und schreibt ausgeführte Notebooks sowie `notebook-results.json`
außerhalb des Checkout-Verzeichnisses. Ausführungsausgaben werden niemals in die Unterrichtsquellen geschrieben.

Unerwartete Fehler lassen den Durchlauf scheitern. Die absichtliche
Lehrausnahme der Lektion zur Datenvorbereitung ist anhand der Zelle und des Ausnahmetyps gekennzeichnet; sie berechtigt nicht dazu,
alle Fehler zuzulassen. Installations-/Shell-Zellen werden im lokalen Ausführungspfad abgelehnt.
Installieren Sie die Abhängigkeiten vor der Analyseausführung.

Melden Sie **bestanden**, **fehlgeschlagen**, **blockiert**, **absichtliche Übung**, oder
**Strukturprüfung bestanden** korrekt. Eine bestandene Strukturprüfung ist kein Nachweis einer Ausführung.
Cloud- und R-Notebook-Einträge bleiben im Python-Runner blockiert, bis ihre
separaten Prüfschritte durchgeführt wurden. `--require-all` gibt einen Fehler zurück, wenn ein Referenzeintrag weiterhin blockiert ist; der übliche lokale Befehl prüft bewusst nur seinen
deklarierten lokalen Umfang.
Diagramme, R, Datenbanken und Aufgaben

## Diagramme, R, Datenbanken und Aufgaben

Prüfen Sie nach dem Ausführen eines Plot-Notebooks neben dem Exit-Status auch dessen Diagramme:
Einheiten, Beschriftungen, Aggregation, Legenden, Warnungen zu dünn besetzten Gruppen und Schlussfolgerungen müssen
zu den Daten passen. Ein nicht leeres Bild allein belegt nicht, dass ein Diagramm korrekt ist.

Folgen Sie dem [englischsprachigen R-Leitfaden](3-Data-Visualization/R/README.md) in einer echten R-
Umgebung. Python-Ergebnisse und historische Bilder validieren keinen R-Code. Führen Sie
Installationsfreie Beispiele mit `Rscript --vanilla`aus und prüfen Sie anschließend die generierten Plots.

Validieren Sie SQL-Beispiele anhand neuer lokaler Fixtures und der bereitgestellten Flughafendatenbank,
einschließlich der erwarteten Anzahl verbundener Datensätze. Tabellenkalkulationsübungen erfordern eine echte
Tabellenkalkulationsanwendung oder eine kompatible Berechnungsengine; die ZIP-Integrität
belegt nicht die Korrektheit von Formeln oder Diagrammen. Aktivieren Sie keine Makros in Arbeitsmappen, nur
um eine Formellektion zu prüfen. Befolgen Sie bei offenen
Analysen die Bewertungsrubrik jeder Aufgabe, statt identische Schlussfolgerungen der Lernenden zu verlangen.

### Neuberechnung und Darstellung von Tabellenkalkulationen

Für den wiederholbaren Tabellenkalkulations-Prüfschritt müssen LibreOffice Calc und
Poppler-Tools (`pdftotext` installiert sein `pdftoppm`). Er verwendet entbehrliche Kopien der
Finanzarbeitsmappe aus Lektion 6 und der Kommunikationsarbeitsmappe aus Lektion 16:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Der Runner entfernt zwischengespeicherte Formelergebnisse, weist Calc an, neu zu berechnen, und prüft
Bruttogewinn- und Durchschnittsberechnungen. Er ändert Eingabewerte in separaten
Kopien, um zu überprüfen, ob Formeln und Diagrammreihen aktualisiert werden. Außerdem rendert er die
Kommunikationsdiagramme als PDF und PNG und prüft die erwarteten Diagrammbeschriftungen.
Berichte und entbehrliche Arbeitsmappen werden abgelegt unter
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; die Hashes der Quellarbeitsmappen
müssen unverändert bleiben.

Bei fehlender Engine wird der Exitcode 2 zurückgegeben und der Prüfschritt als **blockiert**, statt bestanden eingestuft. Ein headless
Calc-Durchlauf belegt kompatible Berechnung und Darstellung, nicht das Verhalten der Microsoft-
Excel-Oberfläche. Dokumentieren Sie einen separaten Excel-Durchgang zur Eingabe von Formeln,
zum Ändern von Diagrammdaten und zum Beobachten der resultierenden Werte und Beschriftungen.

### Cosmos DB für NoSQL

Das optionale Cosmos-Profil ist von der lokalen Python-Umgebung getrennt:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Diese Unit-Tests prüfen Fixtures, Endpunktbeschränkungen, Zuständigkeit für die Bereinigung und
Fehlerbehandlung, ohne eine Verbindung zu einem Dienst herzustellen. Sie belegen nicht, dass ein
Emulator oder Azure-Konto funktioniert.

Legen Sie für einen vorhandenen lokalen Emulator `COSMOS_KEY` vertraulich fest und vertrauen Sie bei Bedarf dessen
Zertifikat über `COSMOS_CA_BUNDLE` . Deaktivieren Sie nicht die TLS-
Überprüfung. Der Standardendpunkt ist `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Für Live-Azure-Tests sind außerdem ein ausdrücklich autorisiertes, dediziertes
`dsbeg-validate-*` Konto, eine `dsbeg-validation-*` Datenbank sowie `Persons` und
`Tweets` Container mit dem Partitionsschlüssel `/id`erforderlich. Stellen Sie diese über Verwaltungs-
APIs bereit, verwenden Sie Datenebeneberechtigungen mit minimalem Umfang und legen Sie `COSMOS_ENDPOINT`
vertraulich den HTTPS-Endpunkt dieses Kontos fest. Ersetzen Sie die Platzhalter unten
durch das verifizierte Testabonnement und die Datenbank:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

Der Runner prüft sechs Personen, vier Personen unter 40, zehn Tweets und sechs
Groß-/Kleinschreibung berücksichtigende Microsoft-Treffer. Für ein doppeltes Element wird HTTP 409
und für eine fehlerhafte Abfrage HTTP 400 verlangt; außerdem wird geprüft, dass sich die Fixture-Dateien nicht
geändert haben. Berichte enthalten weder Anmeldedaten noch unbearbeiteten Fehlertext des Anbieters.

Der Cloud-Helfer stellt das vorbereitete Konto und die Datenbank weder bereit noch löscht er sie:/Datenbank:
der autorisierte Besitzer der Ressourcengruppe muss diese Testressourcen entfernen und die Bereinigung überprüfen,
auch nach einem Fehler. Der lokale Emulatorpfad entfernt nur seine eigene
temporäre Datenbank. Fehlende Abhängigkeiten oder Opt-in-Flags sind **blockiert**, und nicht
bestanden. Nachweise für das Live-NoSQL-SDK sind keine Nachweise für die Emulator-Oberfläche.

## Englischsprachige Quizze, Website und PDF

Installieren Sie die Abhängigkeiten des Stammverzeichnisses und der Quizze anhand ihrer jeweiligen Sperrdateien:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Verwenden Sie die im Stammverzeichnis aufgeführten englischsprachigen Validierungsbefehle `package.json` für
Katalog-, lokale Link- und Browserprüfungen. Führen Sie den Lint-/Build und die Verhaltensprüfungen des Graphen
in den Starter- und Lösungs-/Verzeichnissen von Lektion 13 aus. Ein Starter ohne Kanten
vor Abschluss der Übung ist beabsichtigt; eine Referenzlösung, die einer falschen Figur
eine Kante zuweist, dagegen nicht.

Führen Sie bei Änderungen an Markdown Folgendes aus:

```console
npm run test:markdown
npm run validate:markdown
```

Die Qualitätsprüfung verwendet das englischsprachige Inventar und umfasst auch das Stammverzeichnis
`AGENTS.md`. Sie prüft Überschriftenstruktur, beschriftete und geschlossene Codeblöcke,
Tabellenspalten, Abstände für gut lesbare Blöcke, leere Links und lokale
Ziele/und Anker. Generierte Übersetzungsblöcke werden ausgeschlossen, ohne die gemeldeten
Quellzeilennummern zu verschieben. Für die Bedeutung einer Erklärung, eine barrierefreie Diagrammbeschreibung oder eine wissenschaftliche
Behauptung ist weiterhin eine menschliche Prüfung erforderlich; ein Linter kann die sachliche
Richtigkeit nicht feststellen.

Die einführende Python-Testsuite führt außerdem die drei geprüften Beispiele
in `study_guide.md` unabhängig voneinander aus und überprüft ihre Berechnungen sowie ihr Verhalten bei leerer Eingabe
. Beliebige, aus Markdown kopierte Shell-Befehle werden nicht ausgeführt.

Die Browserabnahme umfasst das erste und letzte englischsprachige Quiz, ungültige IDs,
Bewertung,/Abschluss, direktes Neuladen und die dokumentierte Bereitstellungsbasis. Website-
Prüfungen umfassen Navigation und repräsentative lokale Bilder. Bewahren Sie das Verhalten nicht englischsprachiger Inhalte
ohne Änderungen an deren generierten Inhalten.

Die PDF-Abnahme muss alle 20 Kapitel, repräsentative Texte und Bilder sowie Linkziele prüfen,
nicht nur eine `%PDF-` Signatur. Links in einem verteilten
PDF dürfen keinen lokalen Checkout-Pfad eines Entwicklers offenlegen. Generierte PDFs und isolierte
Test-Builds sind keine Quellenänderungen; committen Sie sie nicht. Die bereits versionierte
`quiz-app/dist` Datei ist eine bewusste Ausnahme: Generieren Sie sie aus dem endgültigen Quelltext neu
mit `npm --prefix quiz-app run build`und kopieren Sie niemals ein Bundle aus einem anderen Branch.

## Live-Prüfschritt für Azure Machine Learning

Führen Sie die [Offline-Tests für Lektion 19](5-Data-Science-In-Cloud/19-Azure/README.md)
aus, bevor Sie einen Cloud-Job anfordern. Sie erstellen echte SDK-Entitäten ohne Netzwerkzugriff
und validieren das Quellschema, die deterministische Aufteilung und die Scoring-Nutzdaten.
Sie **belegen nicht** Azure-Berechtigungen, Training, Modellregistrierung oder Inferenz.

Wählen Sie für die Live-Abnahme ausdrücklich Abonnement, Workspace,/Ressourcen-
gruppe und Region aus und überprüfen Sie anschließend Berechtigungen, Kontingent, SKU-Verfügbarkeit und Budget.
Verwenden Sie einen eindeutigen, markierten Testlauf; mindestens null, höchstens einen Trainingsknoten; begrenzte
AutoML-Versuche und Laufzeit; optional eine kurzlebige, authentifizierte HTTPS-Inferenz.
Verwenden Sie niemals den Endpunkt einer anderen Person erneut und schwächen Sie keine Organisationsrichtlinien ab, nur um einen
Test erfolgreich zu bestehen.

Dokumentieren Sie Hashes der Quelle und abgeleiteter Artefakte, Daten-,/Modell- und/Umgebungsversionen, übergeordnete/und untergeordnete
Job-IDs, endliche Evaluierungsmetriken, die Form der Scoring-Antwort und das erwartete Verhalten bei fehlerhaften
Eingaben. Vorhersagen sind weder garantierte Labels noch medizinische Ratschläge. Testen Sie
den aktuellen Studio-Workflow getrennt von der SDK-Orchestrierung.

Der Scoring-Adapter der Lektion wird in einer geprüften, versionierten Remote-Umgebung ausgeführt,
nicht in der lokalen SDK-Umgebung. Überprüfen Sie sowohl gültige Vorhersagen als auch eine fehlerhafte
Anfrage an den tatsächlich bereitgestellten Adapter. Erwartet wird die Ablehnung mit HTTP 400/422,
oder HTTP 424 und einem Model-Error-Header, der 400/422 angibt. Ein Authentifizierungs-
fehler, eine SDK-Parsing-Ausnahme oder HTTP 404 nach dem Abbau ist kein Nachweis dafür, dass
der Eingabevertrag funktioniert. Erfassen Sie die Antwort vor der Bereinigung und notieren Sie den
genauen Hash des Scoring-Quelltexts, damit eine spätere lokale Korrektur nicht fälschlich als bestandene Live-Prüfung gilt.

Brechen Sie nicht abgeschlossene Jobs ab, entfernen Sie nur die autorisierten Testressourcen
und überprüfen Sie die Bereinigung. Speicher, Images und Protokolle können auch nach dem Ende der Compute-Nutzung weiter Kosten verursachen.
Löschen Sie eine ganze Ressourcengruppe nur, wenn sie ausdrücklich für diesen
Lauf reserviert und ihre Löschung genehmigt wurde. Ein Ausgabenziel ist keine verbindliche Azure-
Abrechnungsobergrenze.

## Automatisierung von Pull Requests

Der Workflow für den englischsprachigen Lehrplan wird bei Änderungen an englischsprachigen Lektionen, unterstützenden
Daten, Beispielen, Bereitstellungscode und den zugehörigen Prüfungen ausgeführt. Nur Übersetzungspfade sind
ausgeschlossen; der verfasste englischsprachige Quizkatalog ist ausdrücklich eingeschlossen.

Der Workflow prüft Markdown und lokale Links, Quizze, Browserverhalten, Graph-
Interaktionen, PDF-Bereitstellung, Python-Beispiele und Notebooks mit frischem Kernel. Separate
Jobs testen R und Offline-Verträge des Azure-SDK. Der SDK-Job installiert und
prüft die separaten ML- und Cosmos-Profile und führt die Cosmos-Fixture- und
Isolationstests ohne Authentifizierung aus. Ein gesperrter Linux-/Python-3.13-
Job installiert die echte Tabellenkalkulations-Engine und bewahrt Nachweise für deren Neuberechnung und
Darstellung auf, einschließlich Berichten aus fehlgeschlagenen Durchläufen.

Workflow-Vertragstests und checksum-mit-pins versehenes actionlint prüfen die Automatisierung
selbst. Actions verwenden unveränderliche Revisionen, Checkout speichert keine Anmeldedaten dauerhaft,
und PR-Berechtigungen sind schreibgeschützt. Gewöhnliche PR-Durchläufe erhalten keine Azure-
Anmeldedaten und erstellen keine kostenpflichtigen Cloud-Ressourcen. Live-Azure- und authentifizierte
Portal-Durchgänge bleiben separat autorisierte Abnahmeschritte.

## Abschlussnachweise

Dokumentieren Sie Interpreter-/Node-/R- und/Browser- sowie/SDK-Versionen, genaue Befehle, Ergebnisse, aussagekräftige
Assertions und verbleibende Blocker im Pull Request oder Validierungsbericht.
Committen Sie keine Anmeldedaten, privaten Paket-URLs, abonnementspezifischen Konfigurationen,
Ausführungsreste von Notebooks oder generierten Datensätzen/und Modellen.

Für alle 20 Lektionen müssen ein geprüftes Übungsergebnis und ein expliziter Validierungsstatus vorliegen.
Nicht verfügbare Prüfungen für R, Tabellenkalkulationen, Studio oder Live-Cloud müssen als sichtbare
Blocker für die Behauptung verbleiben, der gesamte Kurs funktioniere vollständig – auch wenn die lokale CI erfolgreich ist.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->