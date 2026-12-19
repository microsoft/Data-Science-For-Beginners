# Definition von Daten

|![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/de/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Definition von Daten - _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

Daten bestehen aus Fakten, Beobachtungen und Messungen, die verwendet werden, um Fragen zu untersuchen und fundierte Entscheidungen zu unterstützen. Ein **Datenpunkt** ist eine einzelne Beobachtung oder ein einzelner Wert innerhalb eines **Datensatzes**, einer Sammlung zusammengehöriger Daten. Datensätze haben je nach Quelle und Zweck unterschiedliche Formate und Strukturen. Beispielsweise könnten monatliche Einnahmen in einer Tabellenkalkulation stehen, während eine Smartwatch Herzfrequenzmessungen in JavaScript Object Notation aufzeichnen könnte (**JSON**), einem Textformat für benannte Werte und verschachtelte Objekte. Ein Datensatz kann mehrere Datentypen enthalten.

Diese Lektion konzentriert sich darauf, Daten anhand ihrer Eigenschaften und ihrer Quellen zu identifizieren und zu klassifizieren.

## Lernziele und Voraussetzungen

Nach den Einführungseinheiten klassifizieren Sie Darstellungen, unterscheiden Mengenangaben von Kategoriecodes und erläutern Primär- und Sekundärdaten aus der Perspektive einer untersuchenden Person. Programmierkenntnisse sind nicht erforderlich. Üben Sie, eine Klassifizierung zu begründen, statt sich Dateiendungen einzuprägen.

## [Vortrag-Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Wie Daten beschrieben werden

### Rohdaten

Rohdaten sind Daten, die in der Form aufbewahrt werden, in der sie erfasst wurden, bevor sie für eine Analyse transformiert werden. Sie können bereits eine Struktur haben: Der ursprüngliche CSV-Export eines Sensors ist dennoch ein Rohdatensatz. Prüfen Sie das Quellformat, die Einheiten und fehlende Werte, bevor Sie die Daten ändern, und bewahren Sie eine Originalkopie auf. Strukturiert, teilstrukturiert und unstrukturiert beschreiben die Organisation der Daten, nicht, ob sie analysiert wurden.

### Quantitative Daten

Quantitative Daten sind numerische Beobachtungen innerhalb eines Datensatzes, die typischerweise analysiert, gemessen und mathematisch verwendet werden können. Einige Beispiele für quantitative Daten sind: die Bevölkerung eines Landes, die Körpergröße einer Person oder die vierteljährlichen Einnahmen eines Unternehmens. Mit zusätzlicher Analyse könnten quantitative Daten verwendet werden, um saisonale Trends des Luftqualitätsindex (AQI) zu entdecken oder die Wahrscheinlichkeit von Stoßzeiten im Berufsverkehr an einem typischen Arbeitstag abzuschätzen.

### Qualitative Daten

Qualitative Daten beschreiben Kategorien oder Eigenschaften statt Mengen. Kategorien lassen sich objektiv erfassen (das Modell eines Autos) oder subjektiv sein (die Meinung einer Person). Eine Telefonnummer ist eine Kennung, keine Menge: Das Mitteln von Telefonnummern hat keine sinnvolle Bedeutung. Speichern Sie Kennungen als Zeichenfolgen, um führende Nullen und internationale Vorwahlen zu erhalten. Zeitstempel sind zeitliche Daten: Die Differenzen zwischen Zeitstempeln können zur Messung von Zeitspannen dienen. Freitextkommentare sind qualitative Inhalte, bilden aber nicht unbedingt eine feste Kategorienmenge.

### Strukturierte Daten

Strukturierte Daten folgen einem festgelegten Schema, üblicherweise aus Zeilen und Spalten. Jede Spalte hat eine benannte Bedeutung und einen erwarteten Typ. Validierungsregeln tragen dazu bei, aussagekräftige Werte sicherzustellen: Für ein Telefonnummernfeld könnten eine internationale Vorwahl und eine passende Anzahl von Ziffern erforderlich sein, während der Wert als Text gespeichert wird, um `+` und führende Nullen zu bewahren. Eine Regel sollte zum Zweck und zu den repräsentierten Personen passen, statt anzunehmen, dass das Format jedes Landes gleich ist.

Ein Vorteil strukturierter Daten ist, dass sie so organisiert werden können, dass sie mit anderen strukturierten Daten in Beziehung gesetzt werden können. Da die Daten jedoch so gestaltet sind, dass sie auf eine bestimmte Weise organisiert sind, kann das Ändern der Gesamtstruktur viel Aufwand erfordern. Zum Beispiel bedeutet das Hinzufügen einer E-Mail-Spalte zu einer Kundentabelle, die nicht leer sein darf, dass du herausfinden musst, wie du diese Werte in die bereits vorhandenen Kundenzeilen im Datensatz integrieren kannst. 

Beispiele für strukturierte Daten: eine einheitlich tabellarisch aufgebaute Tabellenkalkulation, eine relationale Tabelle oder exportierte Banktransaktionen mit einem festen Schema. Eine Telefonnummer ist ein Feldwert und keine Datenstruktur; ein gescannter Kontoauszug ist ein Bild und keine Tabelle, bis sein Inhalt extrahiert wurde.

### Unstrukturierte Daten

Unstrukturierte Inhalte passen nicht direkt in eine feste Tabelle mit Feldern. Beispiele dafür sind der Text in einem Kundenkommentar, eine Audioaufnahme oder ein Foto. Diese Dateien haben weiterhin technische Formate und Kodierungsregeln; „unstrukturiert“ bedeutet nicht „ohne jegliche Struktur“.

Um diesen Inhalt als Tabelle zu analysieren, können Sie zunächst Merkmale wie Wortanzahlen oder Bildabmessungen extrahieren. Bewahren Sie den ursprünglichen Inhalt auf und dokumentieren Sie, wie diese Merkmale ermittelt wurden. Ein Sensordatensatz mit benannten Temperatur- und Druckfeldern ist in der Regel strukturiert oder semi-strukturiert, auch wenn einige Werte fehlen oder ungültig sind.

Beispiele für unstrukturierte Daten: Textdateien, Textnachrichten, Videodateien

### Halbstrukturierte Daten

Halbstrukturierte Daten besitzen Merkmale, die sie als Kombination aus strukturierten und unstrukturierten Daten kennzeichnen. Sie entsprechen typischerweise nicht dem Format von Zeilen und Spalten, sind aber so organisiert, dass sie als strukturiert gelten und einem festen Format oder Regelwerk folgen können. Die Struktur variiert je nach Quelle, etwa von einer gut definierten Hierarchie bis hin zu flexibleren Strukturen, die eine einfache Integration neuer Informationen erlauben. Metadaten sind Indikatoren, die helfen, zu entscheiden, wie Daten organisiert und gespeichert werden, und tragen je nach Datentyp unterschiedliche Bezeichnungen. Häufige Bezeichnungen für Metadaten sind Tags, Elemente, Entitäten und Attribute. Zum Beispiel hat eine typische E-Mail-Nachricht einen Betreff, einen Textkörper und eine Empfängerliste und kann nach Absender oder Versandzeit organisiert werden. 

Beispiele für halbstrukturierte Daten: HTML und verschachtelte JavaScript Object Notation (JSON). Eine CSV-Datei mit konsistenten Spalten ist normalerweise strukturierte tabellarische Daten; ein JSON-Dokument kann auch einem strikten Schema entsprechen. Klassifizieren Sie die tatsächliche Darstellung und die Felder, nicht nur die Dateinamenerweiterung. Ein Datensatz kann zugleich quantitative Mengenangaben, kategoriale Kennungen und unstrukturierte Kommentare enthalten.

## Datenquellen 

Eine Datenquelle ist der Ort, an dem Daten erzeugt oder erhoben wurden. **Primärdaten** werden direkt für die aktuelle Studie der Forschenden erhoben; **Sekundärdaten** wurden zuvor oder von jemand anderem erhoben und werden wiederverwendet. Die Unterscheidung hängt davon ab, wer die Frage stellt und warum die Daten erhoben wurden, nicht davon, ob sie über eine API oder aus einer Datei stammen. Beobachtungen im Regenwald können für das Feldforschungsteam Primärdaten und für ein anderes Team, das sie wiederverwendet, Sekundärdaten sein.

Datenbanken sind eine häufige Quelle und basieren auf einem Datenbankmanagementsystem, das die Daten hostet und verwaltet, wobei Nutzer:innen Befehle, sogenannte Abfragen, verwenden, um die Daten zu durchsuchen. Dateien als Datenquelle können Audio-, Bild- und Videodateien sowie Tabellen wie Excel sein. Internetquellen sind ein verbreiteter Ort zur Datenbereitstellung, wo sowohl Datenbanken als auch Dateien gefunden werden können. Application Programming Interfaces, auch bekannt als APIs, ermöglichen Programmierern, Daten über das Internet mit externen Nutzern zu teilen, während der Prozess des Webscrapings Daten von Webseiten extrahiert. Die [Lektionen in Working with Data](../../../../../../../../../2-Working-With-Data) konzentrieren sich darauf, wie verschiedene Datenquellen genutzt werden.

## Fazit

In dieser Lektion haben wir gelernt:

- Was Daten sind
- Wie Daten beschrieben werden
- Wie Daten klassifiziert und kategorisiert werden
- Wo Daten zu finden sind

## 🚀 Herausforderung

Nutze Kaggles [Datensatz-Suchtool](https://www.kaggle.com/datasets) um 3–5 Datensätze zu finden. Prüfe die Lizenz und Zugriffsanforderungen jedes Datensatzes und ordne seine tatsächlichen Inhalte ein:

- Welche Felder sind quantitativ, qualitativ oder zeitlich? Ein Datensatz kann alle drei enthalten.
- Sind die Daten strukturiert, unstrukturiert oder semi-strukturiert?

## [Nachtrag-Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Review & Selbststudium

- Diese Microsoft Learn-Einheit, mit dem Titel [Datenformate identifizieren](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text), bietet eine detaillierte Aufschlüsselung von strukturierten, halbstrukturierten und unstrukturierten Daten.

## Aufgabe

[Datensätze klassifizieren](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->