# Änderungsprotokoll

Dieses Änderungsprotokoll hält für Lernende sichtbare Änderungen am englischen Lehrplan und
den Prüfungen fest, mit denen er gepflegt wird. Beginnen Sie mit dem neuesten Eintrag, wenn Sie
zum Kurs zurückkehren.

Für einen Weg durch die Lektionen verwenden Sie den [Lernleitfaden](study_guide.md).
Für reproduzierbare Befehle und die Grenzen der einzelnen Prüfungen verwenden Sie
[VALIDATION.md](VALIDATION.md). Ein unveröffentlichter Eintrag bedeutet nicht, dass die
Änderungen bereits zusammengeführt oder bereitgestellt wurden.

## Noch nicht veröffentlicht

Fragen zum Kurs und zur Einrichtung werden jetzt über den
[dafür vorgesehenen Discord-Kanal](https://aka.ms/foundry/discord).
Reproduzierbare Fehlerberichte und Funktionsanfragen gehören weiterhin in GitHub Issues; Sicherheits
meldungen bleiben wie beschrieben privat unter `SECURITY.md`.

Diese nachträglichen Korrekturen für Studio und Validierungshinweise waren nicht in der
nachstehend zusammengeführten Aktualisierung enthalten.

### Nachträgliche Studio-Korrekturen

- **PDF-Layout**: Seitenränder hinzugefügt und Überschriften mit dem jeweils folgenden
  Inhalt zusammengehalten, um die Lesbarkeit des exportierten Kurses zu verbessern.
- **Hinweise zur Studio-Anmeldung**: Hinweise und Prüfungen für die Anmeldung im vollständigen Browser hinzugefügt,
  damit sichergestellt wird, dass Studio das genehmigte Konto verwendet, statt davon auszugehen, dass es dieselbe CLI-
  Identität nutzt.
- **Nachweise zur Validierung der Bereitstellung**: Eine korrigierte Live-Nachprüfung bestätigte gültige
  und fehlerhafte Anfragen sowohl über das SDK als auch über authentifiziertes HTTPS; die
  gezielte Bereinigung wurde verifiziert. Nachweise aus der Studio-Benutzeroberfläche sind von diesen
  Live-Bereitstellungsprüfungen und den Offline-Regressionstests zur Fehlerbehandlung getrennt.
- **Daten-Upload in Studio**: Die ausschließlich für CSV geltenden Anweisungen für den aktuellen Assistenten
  Table (mltable) wurden korrigiert. Laden Sie nur den vorbereiteten Trainingsordner hoch, der
  die CSV-Datei und ihre `MLTable` Leseanweisungen enthält; bewahren Sie Holdout-Daten lokal auf.
- **Klassifikations-Zielscheman**: Die Vorbereitungshilfe
  wandelt `DEATH_EVENT` den Wert in den MLTable-Anweisungen jetzt ausdrücklich in eine Ganzzahl um. Studio
  lehnte automatisch als Dezimalzahlen erkannte Labels ab, obwohl ihre Werte 0 und 1 waren.
  Die Korrektur erhält die CSV-Bytes und die zurückgehaltene Aufteilung; vorhandene Assets
  benötigen eine neue Version, statt dass die zugrunde liegenden Dateien überschrieben werden. Studio bestätigte
  das korrigierte Ganzzahl-Ziel. Im Walkthrough werden außerdem aktualisierte Assets erneut ausgewählt
  und die Validierungs-Folds nach einer Änderung der Datenauswahl erneut geprüft.
- **Studio-Auftragslimits**: Das minimale Testzeitlimit von 15 Minuten in der Benutzeroberfläche
  und die separate Stapelverarbeitungssteuerung wurden dokumentiert. Die fünfminütigen Tests des SDK und
  das ausdrückliche Deaktivieren beider Ensemblemethoden bilden ein anderes Profil;
  weder Suchzeitlimits noch ein Cluster mit Mindestgröße null garantieren eine Ausgabenobergrenze.
- **Prüfung der Studio-Ergebnisse**: Navigationsnachweise wurden ersetzt durch ein
  abgeschlossenes, über den Browser übermitteltes Experiment, die Interpretation der Konfusionsmatrix,
  die Laufzeitprüfung in MLflow und die Modellregistrierung. Die erweiterten Bereitstellungs-
  anweisungen unterscheiden jetzt die Unterstützung benutzerdefinierter Bewertungen in Entra/von der Verfügbarkeit
  einer exakten kuratierten Umgebungsversion; für eine nicht aufgeführte Version ist der
  ausdrückliche SDK-Fallback erforderlich, nicht eine ungeprüfte neuere Laufzeit.
- **Nachweise zur Bereitstellung in Studio**: Das in Studio trainierte Modell wurde über das SDK
  und authentifiziertes HTTPS mit gültigen und fehlerhaften Anfragen verifiziert. Im Testbereich des Browsers wurde stattdessen ein
  Netzwerkfehler angezeigt; der Walkthrough dokumentiert diesen
  nicht geklärten UI-Pfad, ohne zu behaupten, dass Dienstprüfungen die Inferenz im Browser belegen
  oder eine schwächere Authentifizierung nahezulegen.

## 2026-12-11

Die Aktualisierung des englischen Inhalts wurde zusammengeführt in
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Sie behält die bestehende Struktur mit 20 Lektionen und den klassischen Azure-Machine-Learning-
Lernpfad bei und aktualisiert Beispiele, Erklärungen und Validierung.

Übersetzungen und generierte Übersetzungsabschnitte sind nicht Teil dieser Aktualisierung.
Bestehende Lernübungen bleiben Übungen: Absichtliche TODOs werden nicht einfach ausgefüllt,
nur damit automatisierte Prüfungen bestehen.

### Hinzugefügt

- **Ein Lernleitfaden für Einsteiger**: Ein zehnwöchiger Lernpfad, Kontrollpunkte pro Lektion, aufeinander aufbauende
  Python-Beispiele, Erläuterungen zu den Übungen und optionale weiterführende Microsoft-
  Einsteigerkurse.
- **Explizite Validierungsabdeckung**: Bestandsaufnahmen unterscheiden ausführbare
  Referenzen, Übungsumgebungen, leere Startvorlagen und separate R-/Cloudpfade.
  Notebooks werden mit frischen Kernels ausgeführt; Ergebnisse werden außerhalb des
  Checkouts geschrieben.
- **Regressionstests**: Tests decken Einführungsskripte, lokale SQL-Testdaten,
  Statistiken, pandas-Datenvorbereitung, R-Berechnungen, Diagramme, Quizze, Browser-
  Routen, Graphverhalten, PDF-Auslieferung und Offline-Verträge des Azure SDK ab.
- **Qualitätsschranken für Markdown und Workflows**: Prüfungen, die ausschließlich englischsprachige Inhalte berücksichtigen, decken Dokument-
  struktur und lokale Referenzen ab. PR-Prüfungen verifizieren außerdem Workflow-Verträge,
  Workflow-Syntax und die Bereinigung des Browsers im Fehlerfall.
- **Prüfungen mit einer echten Tabellenkalkulations-Engine**: Wegwerfkopien von Arbeitsmappen werden
  in einem Linux-CI-Profil neu berechnet und ihre Diagramme gerendert; Fälle mit geänderten Eingaben
  erkennen veraltete Formelergebnisse und Diagrammreihen.
- **Opt-in-NoSQL-Validierung**: Ein separates Cosmos-SDK-Profil und ein Runner prüfen
  die Imports, Abfragen und Ablehnungsfälle der Lektion. PRs führen nur die Offline-
  Tests zur Isolierung von Testdaten/aus; Live-Tests erfordern ein autorisiertes, dediziertes
  Ziel und eine ausdrücklich festgelegte Zuständigkeit für die Bereinigung.
- **Reproduzierbare Profile**: Linux- und Windows-Prüfungen decken Python 3.12, 3.13
  und die exakte Lehrversion 3.13.5 ab, ergänzt durch eine separate Prüfung der
  Kompatibilität mit pandas 3. Die ältere, exakt festgelegte Basisversion ist keine Empfehlung,
  auf aktuelle Sicherheitsupdates zu verzichten.

### Geändert

- **Klassische Azure-ML-Lektionen**: Der veraltete SDK-v1-Workflow wurde durch
  SDK-v2-Clients, versionierte Dateneingaben, begrenzte AutoML-Aufträge und authentifizierte
  Endpunktverträge ersetzt. Cloudberechtigungen, Kontingente, Laufzeitlimits und
  Bereinigung bleiben ausdrücklich beschrieben.
- **Lernhinweise**: Einrichtungs-, Fehlerbehebungs- und Lehrkräfteanweisungen wurden aktualisiert,
  einschließlich des Hinweises, dass kein Dev Container eingecheckt ist,
  des aktuellen Entwicklungsverhaltens von Quizzen und der Netzwerkanforderungen von Docsify.
- **Kontext zu Tools und Diensten**: Historische Ressourcen und
  eingestellte Dienste wurden von unterstützten Lernpfaden abgegrenzt. Zugehöriges Material zu generativer KI
  ist eine optionale Fortsetzung und kein Ersatz für klassisches ML.
- **Hinweise für Maintainer**: Aktualisiert `AGENTS.md` um die tatsächlichen
  Umgebungen, die Beschränkung auf englischsprachige Inhalte, Quellbestandsaufnahmen und Validierungs-
  zuständigkeiten zu beschreiben.

### Behoben

- **Analyse und Vorbereitung**: Statistische Erläuterungen, SQL-
  Beispiele, pandas-Aggregation,/Imputationsverhalten, Kalenderbehandlung und
  Pfade, die vom Startverzeichnis des Terminals abhingen, wurden korrigiert. Die Imputation mit Mittelwerten
  erläutert jetzt korrekt Mittelwerte pro Spalte und vollständig fehlende Spalten.
- **Dateninterpretation**: Artenzahlen wurden von Populations-
  dichte, „Near Threatened“ von bedrohten Kategorien, Zusammenhang von
  Kausalität und Textstimmung von Belegen zum psychischen Zustand einer Person abgegrenzt.
- **Visualisierungen und Quizze**: Verbindungen im Referenzgraphen,
  Diagramminterpretationen und mehrdeutige oder falsche englische Antwortschlüssel wurden korrigiert, wobei
  Quiz-IDs und der beabsichtigte Ausgangszustand der Startvorlagen erhalten blieben.
- **Auslieferung**: Die veraltete Routingkonfiguration für Static Web Apps wurde ersetzt,
  die eingecheckte Quiz-Ausgabe neu erstellt und Prüfungen von PDF-/Links wurden verbessert.
- **Quellbestandsaufnahme**: Generierte `artifacts` Verzeichnisse wurden ausgeschlossen, damit lokale
  Validierungsausgaben nicht mit Lehrplanquellen verwechselt werden.
- **Bereitstellungsverträge**: Ein Adapter für Bewertungen unter Berücksichtigung der Modellsignatur,
  strukturierte Antworten auf ungültige Anfragen, verifizierte Metadaten von Modellartefakten
  und begrenzte Wartezeiten für Azure-Vorgänge wurden hinzugefügt. Live-Nachweise bleiben von
  den Offline-Regressionstests zur Fehlerbehandlung getrennt.

### Sicherheitsbasis und Zusammenführung

- **Sicherheitsvoraussetzung**: Diese Arbeit umfasst die frühere Sicherheitsaktualisierung
  in [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  einschließlich der `css-what` Außerkraftsetzung. Diese Aktualisierung ist eine Voraussetzung und kein neuer
  Sicherheitsfix, der durch dieses Änderungsprotokoll eingeführt wird.
- **Sicherheit von Markdown-Abhängigkeiten**: Die Mathematik-Abhängigkeit des Validators wurde auf
  gepatchtes KaTeX 0.18.2 beschränkt und Regressionstests für übernommene Vertrauenseinstellungen wurden hinzugefügt,
  ohne das bestehende Kompatibilitätsprofil des Frontends zu ändern.
- **Ein Aktualisierungs-PR**: Ausgewählte sich ergänzende Verbesserungen aus
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  wurden in #877 übernommen. Das Duplikat wurde geschlossen; Branch und
  Verlauf blieben erhalten.
- **Beitragskorrekturen übernommen**: Die nützliche Absicht von
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  von @kmsudhir und
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  von @aman7052 ist durch die zusammengeführte Aktualisierung abgedeckt, einschließlich der
  Erklärung zum spaltenweisen Mittelwert. Diese PRs wurden nach Prüfung und Bestätigung als überholt
  geschlossen; ihre Branches blieben erhalten.

### Grenzen der Validierung

- **Lokale Prüfungen und Live-Dienste sind nicht dasselbe**: Ein erfolgreicher Build oder
  ein Offline-SDK-Test belegt weder Azure-Berechtigungen noch die Modellregistrierung,
  bereitgestellte Inferenz oder die aktuelle Studio-Oberfläche.
- **Das Verhalten von Tabellenkalkulationen und Browsern muss durch Ausführung geprüft werden**: Die Struktur einer Arbeitsmappe
  belegt keine Neuberechnung, und eine erfolgreich angezeigte leere Browserseite belegt nicht,
  dass die Kursrouten und Interaktionen funktionieren.
- **Nachweise beziehen sich auf eine bestimmte Revision**: Dokumentieren Sie genaue Befehle, Software-
  versionen, Ergebnisse und offene Prüfungen für den getesteten Commit. Verwenden Sie
  die aktuellen Nachweise des PRs, statt einen älteren erfolgreichen Lauf als Beleg
  für spätere Änderungen zu behandeln.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->