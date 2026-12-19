# Arbeiten mit Daten: Relationale Datenbanken

|![ Sketchnote von [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/de/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Arbeiten mit Daten: Relationale Datenbanken – _Sketchnote von [@nitya](https://twitter.com/nitya)_ |

Wahrscheinlich hast du in der Vergangenheit schon einmal eine Tabellenkalkulation verwendet, um Informationen zu speichern. Dabei gab es Zeilen und Spalten, wobei die Zeilen die Informationen (oder Daten)enthielten und die Spalten die Informationen beschrieben (manchmal auch Metadaten genannt). Eine relationale Datenbank basiert auf diesem Grundprinzip aus Spalten und Zeilen in Tabellen und ermöglicht es, Informationen auf mehrere Tabellen zu verteilen. So kannst du mit komplexeren Daten arbeiten, Duplikate vermeiden und die Daten flexibler untersuchen. Sehen wir uns die Konzepte einer relationalen Datenbank genauer an.

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Alles beginnt mit Tabellen

Im Kern besteht eine relationale Datenbank aus Tabellen. Wie bei einer Tabellenkalkulation ist eine Tabelle eine Sammlung von Spalten und Zeilen. Die Zeile enthält die Daten oder Informationen, mit denen wir arbeiten möchten, etwa den Namen einer Stadt oder die Niederschlagsmenge. Die Spalten beschreiben die darin gespeicherten Daten.

Beginnen wir unsere Erkundung mit einer Tabelle, in der wir Informationen über Städte speichern. Wir könnten mit ihrem Namen und dem Land anfangen. Diese Informationen ließen sich beispielsweise so in einer Tabelle speichern:

| Stadt     | Land       |
| -------- | ------------- |
| Tokio    | Japan         |
| Atlanta  | Vereinigte Staaten |
| Auckland | Neuseeland   |

Beachte, dass die Spaltennamen **Stadt** und **Land** die gespeicherten Daten beschreiben und jede Zeile Informationen zu einer Stadt enthält.

## Die Nachteile eines Ansatzes mit nur einer Tabelle

Wahrscheinlich kommt dir die obige Tabelle recht vertraut vor. Fügen wir unserer wachsenden Datenbank weitere Daten hinzu – den jährlichen Niederschlag (in Millimetern). Wir betrachten die Jahre 2018, 2019 und 2020. Wenn wir die Werte für Tokio hinzufügen würden, könnte das etwa so aussehen:

| Stadt  | Land | Jahr | Menge |
| ----- | ------- | ---- | ------ |
| Tokio | Japan   | 2020 | 1690   |
| Tokio | Japan   | 2019 | 1874   |
| Tokio | Japan   | 2018 | 1445   |

Was fällt dir an unserer Tabelle auf? Vielleicht bemerkst du, dass wir den Namen und das Land der Stadt immer wieder duplizieren. Das kann ziemlich viel Speicherplatz beanspruchen, und mehrere Kopien sind weitgehend unnötig. Schließlich hat Tokio nur einen Namen, der uns interessiert.

Gut, probieren wir etwas anderes. Fügen wir für jedes Jahr neue Spalten hinzu:

| Stadt     | Land       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokio    | Japan         | 1445 | 1874 | 1690 |
| Atlanta  | Vereinigte Staaten | 1779 | 1111 | 1683 |
| Auckland | Neuseeland   | 1386 | 942  | 1176 |

Dadurch vermeiden wir zwar doppelte Zeilen, doch es entstehen einige andere Herausforderungen. Jedes Mal, wenn ein neues Jahr hinzukommt, müssten wir die Struktur unserer Tabelle ändern. Außerdem wird es mit wachsenden Daten schwieriger, Werte abzurufen und zu berechnen, wenn die Jahre als Spalten angeordnet sind.

Deshalb brauchen wir mehrere Tabellen und Beziehungen. Wenn wir unsere Daten aufteilen, können wir Duplikate vermeiden und flexibler mit den Daten arbeiten.

## Die Konzepte von Beziehungen

Kehren wir zu unseren Daten zurück und überlegen wir, wie wir sie aufteilen möchten. Wir wissen, dass wir die Namen und Länder unserer Städte speichern wollen. Dafür eignet sich wahrscheinlich am besten eine Tabelle.

| Stadt     | Land       |
| -------- | ------------- |
| Tokio    | Japan         |
| Atlanta  | Vereinigte Staaten |
| Auckland | Neuseeland   |

Bevor wir die nächste Tabelle erstellen, müssen wir jedoch herausfinden, wie wir auf jede Stadt verweisen. Wir benötigen eine Art Kennung, eine ID oder einen (in der Fachsprache relationaler Datenbanken) Primärschlüssel. Ein Primärschlüssel ist ein Wert, mit dem eine bestimmte Zeile in einer Tabelle identifiziert wird. Er könnte zwar auf einem Wert selbst basieren (zum Beispiel auf dem Namen der Stadt), sollte aber fast immer eine Zahl oder eine andere Kennung sein. Die ID sollte sich niemals ändern, da sonst die Beziehung beschädigt würde. In den meisten Fällen ist der Primärschlüssel oder die ID eine automatisch generierte Zahl.

> ✅ Primärschlüssel wird häufig mit PK abgekürzt

### Städte

| city_id | Stadt     | Land       |
| ------- | -------- | ------------- |
| 1       | Tokio    | Japan         |
| 2       | Atlanta  | Vereinigte Staaten |
| 3       | Auckland | Neuseeland   |

> ✅ In diesen Tabellen ist jede `city_id` ein Primärschlüssel: Sie muss eindeutig und darf nicht NULL sein. Ein pandas-DataFrame-Index, den wir später kennenlernen, ist nicht automatisch ein Primärschlüssel; pandas lässt doppelte Indexbezeichnungen zu, sofern du sie nicht überprüfst oder einschränkst.

Nachdem wir unsere Städtetabelle erstellt haben, speichern wir nun die Niederschlagswerte. Anstatt die vollständige Beschreibung jeder Stadt zu wiederholen, können wir auf ihre ID verweisen. Hier geben wir jedem Niederschlagsdatensatz einen `rainfall_id` Primärschlüssel. Ein Primärschlüssel kann auch aus mehreren Spalten bestehen: Bei einer jährlichen Messung pro Stadt `(city_id, year)` könnte es sich um eine eindeutige Kombination handeln.

### Niederschlag

| rainfall_id | city_id | Jahr | Menge |
| ----------- | ------- | ---- | ------ |
| 1           | 1       | 2018 | 1445   |
| 2           | 1       | 2019 | 1874   |
| 3           | 1       | 2020 | 1690   |
| 4           | 2       | 2018 | 1779   |
| 5           | 2       | 2019 | 1111   |
| 6           | 2       | 2020 | 1683   |
| 7           | 3       | 2018 | 1386   |
| 8           | 3       | 2019 | 942    |
| 9           | 3       | 2020 | 1176   |

Beachte die **city_id** Spalte in der neu erstellten **Niederschlags-** Tabelle. Diese Spalte enthält Werte, die auf die IDs in der **Städte-** Tabelle verweisen. In der Fachsprache relationaler Datenbanken nennt man das einen **Fremdschlüssel**; – dabei handelt es sich um einen Primärschlüssel aus einer anderen Tabelle. Du kannst ihn dir einfach als Verweis oder Zeiger vorstellen. **city_id** 1 verweist auf Tokio.

> [!NOTE] 
> Fremdschlüssel wird häufig mit FK abgekürzt

## Daten abrufen

Nachdem wir unsere Daten auf zwei Tabellen aufgeteilt haben, fragst du dich vielleicht, wie wir sie abrufen. Wenn wir eine relationale Datenbank wie MySQL, SQL Server oder Oracle verwenden, können wir dazu eine Sprache namens Structured Query Language oder SQL nutzen. SQL (manchmal „Sequel“ ausgesprochen) ist eine Standardsprache zum Abrufen und Ändern von Daten in einer relationalen Datenbank.

Zum Abrufen von Daten verwendest du den Befehl `SELECT`. Im Kern **select** wählst du die Spalten aus, die du sehen möchtest, **from** der Tabelle aus, in der sie enthalten sind. Wenn du nur die Namen der Städte anzeigen möchtest, kannst du Folgendes verwenden:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` ist die Stelle, an der du die Spalten angibst, und `FROM` ist die Stelle, an der du die Tabellen angibst.

> [!NOTE] 
> Die SQL-Syntax unterscheidet nicht zwischen Groß- und Kleinschreibung. Das bedeutet, `select` und `SELECT` bedeuten dasselbe. Je nach verwendeter Datenbank kann bei Spalten- und Tabellennamen jedoch zwischen Groß- und Kleinschreibung unterschieden werden. Daher empfiehlt es sich, beim Programmieren grundsätzlich auf Groß- und Kleinschreibung zu achten. Beim Schreiben von SQL-Abfragen ist es üblich, Schlüsselwörter in Großbuchstaben zu schreiben.

Die obige Abfrage zeigt alle Städte an. Stellen wir uns vor, wir möchten nur Städte in Neuseeland anzeigen. Dazu benötigen wir eine Art Filter. Das SQL-Schlüsselwort dafür lautet `WHERE`oder „wo etwas wahr ist“.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Lernziele und Voraussetzungen

Mit den oben eingeführten Tabellen wählst du Spalten aus, filterst Zeilen und verknüpfst Datensätze anhand von Schlüsseln. Für die Lektüre benötigst du weder ein Konto noch einen Datenbankserver. Verwende für die Aufgabe die mitgelieferte SQLite-Datei und einen lokalen SQLite-Client. Die Referenzabfragen erläutern die erwarteten Anzahlen und nicht zugeordneten Zeilen.

## Daten verknüpfen

Bisher haben wir Daten aus einer einzelnen Tabelle abgerufen. Nun möchten wir die Daten aus beiden Tabellen zusammenführen: aus **cities** und **rainfall**. Dazu werden sie *verknüpft* . Dabei wird sozusagen eine Nahtstelle zwischen den beiden Tabellen erstellt, an der die Werte aus einer Spalte jeder Tabelle miteinander abgeglichen werden.

In unserem Beispiel gleichen wir die **city_id** Spalte in **rainfall** mit der **city_id** Spalte in **cities**. ab. Dadurch wird der Niederschlagswert der entsprechenden Stadt zugeordnet. Die Art der Verknüpfung, die wir verwenden, heißt *inner* join. Das bedeutet: Zeilen, für die es in der anderen Tabelle keine Übereinstimmung gibt, werden nicht angezeigt. In unserem Fall hat jede Stadt Niederschlagswerte, daher werden alle angezeigt.

Rufen wir die Niederschlagswerte für 2019 für alle Städte ab.

Wir gehen dabei schrittweise vor. Zuerst verknüpfen wir die Daten, indem wir die Spalten für die Nahtstelle angeben – **city_id** wie oben hervorgehoben.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Wir haben die beiden gewünschten Spalten sowie die Verknüpfung der Tabellen anhand von **city_id**. hervorgehoben. Jetzt können wir die `WHERE` Anweisung hinzufügen, um nur die Werte für das Jahr 2019 herauszufiltern.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id
WHERE rainfall.year = 2019;

-- Output

-- city     | amount
-- -------- | ------
-- Tokyo    | 1874
-- Atlanta  | 1111
-- Auckland |  942
```

## Zusammenfassung

Bei relationalen Datenbanken werden Informationen auf mehrere Tabellen verteilt und anschließend zur Anzeige und Analyse wieder zusammengeführt. Dadurch lassen sich Berechnungen mit großer Flexibilität durchführen und Daten anderweitig bearbeiten. Du hast die grundlegenden Konzepte relationaler Datenbanken kennengelernt und erfahren, wie zwei Tabellen verknüpft werden.

## 🚀 Herausforderung

Im Internet stehen zahlreiche relationale Datenbanken zur Verfügung. Du kannst die Daten mit den oben erlernten Fähigkeiten untersuchen.

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Wiederholung und Selbststudium

Unter [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) findest du verschiedene Ressourcen, mit denen du deine Erkundung von SQL und den Konzepten relationaler Datenbanken fortsetzen kannst

- [Konzepte relationaler Daten beschreiben](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Erste Schritte beim Abfragen mit Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL ist eine SQL-Variante)
- [SQL-Inhalte auf Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Aufgabe

[Flughafendaten anzeigen](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->