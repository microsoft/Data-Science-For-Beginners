# How to show airport data

Dem don give you one [database](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) wey dey use [SQLite](https://sqlite.org/index.html) wey get info about airports. The schema dey show for down. You go use the [SQLite extension](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) for [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) to show info about airports for different cities.

## Wetin you go do

To start this assignment, you go need do some steps. You go need install some tools and download the sample database.

### Set up your system

You fit use Visual Studio Code and the SQLite extension to work with the database.

1. Go [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) and follow the instructions to install Visual Studio Code
1. Install the [SQLite extension](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) extension as dem talk for the Marketplace page

### Download and open the database

Next, you go download and open the database.

1. Download the [database file from GitHub](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) and save am for one folder
1. Open Visual Studio Code
1. Open the database for the SQLite extension by pressing **Ctl-Shift-P** (or **Cmd-Shift-P** if na Mac) and type `SQLite: Open database`
1. Choose **Choose database from file** and open the **airports.db** file wey you download before
1. After you don open the database (you no go see any update for the screen), create new query window by pressing **Ctl-Shift-P** (or **Cmd-Shift-P** if na Mac) and type `SQLite: New query`

Once you don open am, the new query window fit dey use to run SQL statements for the database. You fit use the command **Ctl-Shift-Q** (or **Cmd-Shift-Q** if na Mac) to run queries for the database.

> [!NOTE] 
> If you want know more about the SQLite extension, you fit check the [documentation](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## Database schema

Database schema na how dem design and structure the table. The **airports** database get two tables, `cities`, wey get list of cities for United Kingdom and Ireland, and `airports`, wey get list of all airports. Because some cities fit get plenty airports, dem create two tables to store the info. For this exercise, you go use joins to show info for different cities.

| Cities           |
| ---------------- |
| id (PK, integer) |
| city (text)      |
| country (text)   |

| Airports                         |
| -------------------------------- |
| id (PK, integer)                 |
| name (text)                      |
| code (text)                      |
| city_id (FK to id in **Cities**) |

## Wetin you go do

Create queries wey go show this info:

1. all city names for the `Cities` table
1. all cities for Ireland for the `Cities` table
1. all airport names with their city and country
1. all airports for London, United Kingdom

## How dem go mark am

| E pass wetin dem expect | E dey okay | E need improvement |
| --------- | -------- | ----------------- |
| Four read-only queries wey fit run return the columns dem request and correct rows; e explain airports wey no match | At least three queries work, but dem need clarify the joins or wetin the results mean | Fewer than three correct queries, or one join wey no get matching key |

## Queries and checks wey you fit refer to

Repository don already get `airports.db`; you no need download am after you clone am. Editor wey fit handle SQLite or Python standard library `sqlite3` fit query am for your own machine. No edit the database just to make the counts match.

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

For di bundled version, expect **170**, **16**, **180** and **6** rows one by one. E get 181 airports, but one no get matching city; inner join dey leave am out. Find am wit one `LEFT JOIN` and `WHERE cities.id IS NULL`. Join fit also increase row counts when keys no unique, so always check keys instead of assuming say all table sizes dey equal.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->