# Flughafendaten anzeigen

Dir wurde eine [Datenbank](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) zur Verfügung gestellt, die auf [SQLite](https://sqlite.org/index.html) basiert und Informationen über Flughäfen enthält. Das Schema wird unten angezeigt. Du verwendest die [SQLite-Erweiterung](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) in [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) , um Informationen zu den Flughäfen verschiedener Städte anzuzeigen.

## Anleitung

Zu Beginn der Aufgabe musst du einige Schritte ausführen. Du musst ein paar Tools installieren und die Beispieldatenbank herunterladen.

### System einrichten

Du kannst Visual Studio Code und die SQLite-Erweiterung verwenden, um mit der Datenbank zu interagieren.

1. Rufe [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) auf und folge den Anweisungen zur Installation von Visual Studio Code
1. Installiere die [SQLite-Erweiterung](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) wie auf der Marketplace-Seite beschrieben

### Datenbank herunterladen und öffnen

Als Nächstes lädst du die Datenbank herunter und öffnest sie.

1. Lade die [Datenbankdatei von GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) herunter und speichere sie in einem Verzeichnis
1. Öffne Visual Studio Code
1. Öffne die Datenbank in der SQLite-Erweiterung, indem du **Ctl-Shift-P** (oder **Cmd-Shift-P** auf einem Mac) auswählst und `SQLite: Open database`
1. Wähle **Datenbank aus Datei auswählen** und öffne die zuvor heruntergeladene Datei **airports.db** Datei
1. Nach dem Öffnen der Datenbank (wird auf dem Bildschirm keine Änderung angezeigt), erstelle ein neues Abfragefenster, indem du **Ctl-Shift-P** (oder **Cmd-Shift-P** auf einem Mac) auswählst und `SQLite: New query`

Sobald das neue Abfragefenster geöffnet ist, kannst du damit SQL-Anweisungen für die Datenbank ausführen. Du kannst den Befehl **Ctl-Shift-Q** (oder **Cmd-Shift-Q** auf einem Mac) verwenden, um Abfragen für die Datenbank auszuführen.

> [!NOTE] 
> Weitere Informationen zur SQLite-Erweiterung findest du in der [Dokumentation](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Datenbankschema

Das Schema einer Datenbank beschreibt den Entwurf und die Struktur ihrer Tabellen. Die **airports** Datenbank besteht aus zwei Tabellen, `cities`, die eine Liste der Städte im Vereinigten Königreich und in Irland enthält, und `airports`, die eine Liste aller Flughäfen enthält. Da manche Städte mehrere Flughäfen haben können, wurden zwei Tabellen erstellt, um die Informationen zu speichern. In dieser Übung verwendest du Joins, um Informationen zu verschiedenen Städten anzuzeigen.

| Städte           |
| ---------------- |
| id (Primärschlüssel, Ganzzahl) |
| Stadt (Text)      |
| Land (Text)   |

| Flughäfen                         |
| -------------------------------- |
| id (Primärschlüssel, Ganzzahl)                 |
| Name (Text)                      |
| Code (Text)                      |
| city_id (Fremdschlüssel auf id in **Cities**) |

## Aufgabe

Erstelle Abfragen, die die folgenden Informationen zurückgeben:

1. alle Städtenamen aus der Tabelle `Cities` Tabelle
1. alle Städte in Irland aus der Tabelle `Cities` Tabelle
1. alle Flughafennamen mit zugehöriger Stadt und Land
1. alle Flughäfen in London, Vereinigtes Königreich

## Bewertungskriterien

| Hervorragend | Ausreichend | Verbesserungsbedarf |
| --------- | -------- | ----------------- |
| Vier ausführbare, schreibgeschützte Abfragen geben die angeforderten Spalten und die richtigen Zeilen zurück; nicht zugeordnete Flughäfen werden erläutert | Mindestens drei Abfragen funktionieren, aber Joins oder deren Interpretation müssen genauer erklärt werden | Weniger als drei korrekte Abfragen oder ein Join ohne übereinstimmenden Schlüssel |

## Referenzabfragen und Überprüfungen

Das Repository enthält bereits `airports.db`; nach dem Klonen ist kein Download erforderlich. Ein Editor mit SQLite-Unterstützung oder die Standardbibliothek von Python `sqlite3` kann die Datenbank lokal abfragen. Ändere die Datenbank nicht, um die erwarteten Anzahlen zu erhalten.

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

Für die mitgelieferte Version werden **170**, **16**, **180** und **6** Zeilen erwartet. Es gibt 181 Flughäfen, aber für einen davon gibt es keine passende Stadt; ein Inner Join schließt ihn aus. Finde ihn mithilfe eines `LEFT JOIN` und eines `WHERE cities.id IS NULL`. Ein Join kann die Zeilenanzahl auch erhöhen, wenn Schlüssel nicht eindeutig sind. Überprüfe daher stets die Schlüssel, anstatt von gleich großen Tabellen auszugehen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->