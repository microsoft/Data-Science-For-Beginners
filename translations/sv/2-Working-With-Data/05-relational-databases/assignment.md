# Visa flygplatsdata

Du har fått en [databas](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) byggd med [SQLite](https://sqlite.org/index.html) som innehåller information om flygplatser. Schemat visas nedan. Du kommer att använda [SQLite-tillägget](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) i [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) för att visa information om olika städers flygplatser.

## Instruktioner

För att komma igång med uppgiften behöver du utföra ett par steg. Du behöver installera några verktyg och ladda ner exempeldatabasen.

### Konfigurera systemet

Du kan använda Visual Studio Code och SQLite-tillägget för att arbeta med databasen.

1. Gå till [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) och följ instruktionerna för att installera Visual Studio Code
1. Installera [SQLite-tillägget](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) enligt anvisningarna på Marketplace-sidan

### Ladda ner och öppna databasen

Därefter laddar du ner och öppnar databasen.

1. Ladda ner [databasfilen från GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) och spara den i en katalog
1. Öppna Visual Studio Code
1. Öppna databasen i SQLite-tillägget genom att välja **Ctl-Shift-P** (eller **Cmd-Shift-P** på en Mac) och skriva `SQLite: Open database`
1. Välj **Välj databas från fil** och öppna filen **airports.db** som du laddade ner tidigare
1. När du har öppnat databasen (ser du ingen uppdatering på skärmen), skapa ett nytt frågefönster genom att välja **Ctl-Shift-P** (eller **Cmd-Shift-P** på en Mac) och skriva `SQLite: New query`

När det nya frågefönstret har öppnats kan du använda det för att köra SQL-satser mot databasen. Du kan använda kommandot **Ctl-Shift-Q** (eller **Cmd-Shift-Q** på en Mac) för att köra frågor mot databasen.

> [!NOTE] 
> Mer information om SQLite-tillägget finns i [dokumentationen](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Databasschema

En databas schema beskriver dess tabelldesign och struktur. Databasen **airports** har två tabeller `cities`, som innehåller en lista över städer i Storbritannien och Irland, och `airports`, som innehåller en lista över alla flygplatser. Eftersom vissa städer kan ha flera flygplatser skapades två tabeller för att lagra informationen. I den här övningen använder du kopplingar för att visa information om olika städer.

| Städer           |
| ---------------- |
| id (PK, heltal) |
| stad (text)      |
| land (text)   |

| Flygplatser                         |
| -------------------------------- |
| id (PK, heltal)                 |
| namn (text)                      |
| kod (text)                      |
| city_id (FK till id i **Städer**) |

## Uppgift

Skapa frågor som returnerar följande information:

1. alla stadsnamn i tabellen `Cities` tabellen
1. alla städer i Irland i tabellen `Cities` tabellen
1. alla flygplatsnamn med tillhörande stad och land
1. alla flygplatser i London, Storbritannien

## Bedömningsmatris

| Utmärkt | Godtagbart | Behöver förbättras |
| --------- | -------- | ----------------- |
| Fyra körbara skrivskyddade frågor returnerar de efterfrågade kolumnerna och korrekta rader; förklarar flygplatser som inte matchas | Minst tre frågor fungerar, men kopplingarna eller tolkningen behöver förtydligas | Färre än tre korrekta frågor eller en koppling utan en matchande nyckel |

## Referensfrågor och kontroller

Förrådet innehåller redan `airports.db`; ingen nedladdning behövs efter kloning. En editor med SQLite-stöd eller Pythons standardbibliotek `sqlite3` kan köra frågor mot databasen lokalt. Ändra inte databasen för att få antalen att stämma.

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

För den medföljande versionen förväntas **170**, **16**, **180** och **6** rader. Det finns 181 flygplatser, men en har ingen matchande stad; en inner join utesluter den. Hitta den med en `LEFT JOIN` och `WHERE cities.id IS NULL`. En join kan också öka antalet rader när nycklarna inte är unika, så granska alltid nycklarna i stället för att anta att tabellerna har samma storlek.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->