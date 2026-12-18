# Work wit Data: Relational Database

|![ Sketchnote na [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pcm/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Work wit Data: Relational Database - _Sketchnote na [@nitya](https://twitter.com/nitya)_ |

E fit be say you don use spreadsheet before to store information. You get rows and columns, where the rows hold the information (or data), and the columns describe the information (wey dem sometimes dey call metadata). Relational database dey build on top this main idea of columns and rows inside tables, wey allow you make your information dey across plenty tables. This one make you fit work wit data wey complex pass, avoid repetition, and get more freedom for how you dey explore the data. Make we explore the ideas wey relate to relational database.

## [Quiz before lesson](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Everything start wit tables

Tables dey the heart of relational database. Just like spreadsheet, table na collection of columns and rows. Row hold the data or information wey we wan work wit, like name of city or how much rain fall. The columns describe the data wey dem store.

Make we start our exploration by creating table to store information about cities. We fit start wit their name and country. You fit store am for table like this:

| City     | Country       |
| -------- | ------------- |
| Tokyo    | Japan         |
| Atlanta  | United States |
| Auckland | New Zealand   |

Notice say the column names **City** and **Country** dey describe the data wey dem store, and each row get information about one city.

## Wetin one-table method no fit do well

E fit be say the table above look familiar to you. Make we start add some more data to the database wey we dey build - yearly rainfall (for millimeters). We go focus on 2018, 2019 and 2020. If we add am for Tokyo, e fit look something like this:

| City  | Country | Year | Amount |
| ----- | ------- | ---- | ------ |
| Tokyo | Japan   | 2020 | 1690   |
| Tokyo | Japan   | 2019 | 1874   |
| Tokyo | Japan   | 2018 | 1445   |

Wetin you notice about our table? You fit notice say we dey repeat the city name and country again and again. This fit use plenty storage, and e no really necessary to get plenty copies. After all, Tokyo get only one name wey we dey interested in.

Okay, make we try another thing. Make we add new columns for each year:

| City     | Country       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokyo    | Japan         | 1445 | 1874 | 1690 |
| Atlanta  | United States | 1779 | 1111 | 1683 |
| Auckland | New Zealand   | 1386 | 942  | 1176 |

Even though this one stop row repetition, e bring some other wahala. We go need change how our table dey arranged every time new year come. Plus, as our data dey grow, putting years as columns go make am harder to find and calculate values.

Na why we need plenty tables and relationships. If we divide our data, we fit avoid repetition and get more freedom for how we dey work wit am.

## Ideas about relationships

Make we return to our data and decide how we wan divide am. We know say we wan store name and country for our cities, so e go make sense to put dem for one table.

| City     | Country       |
| -------- | ------------- |
| Tokyo    | Japan         |
| Atlanta  | United States |
| Auckland | New Zealand   |

But before we create the next table, we need work out how to refer to each city. We need some kind of identifier, ID or (for database technical language) primary key. Primary key na value wey dem use identify one particular row for table. Although e fit come from a value itself (for example, we fit use the city name), e almost always suppose be number or another identifier. We no want the id to ever change because e go break the relationship. For most cases, you go see say dem dey automatically create the primary key or id as number.

> ✅ Dem dey often shorten primary key to PK

### cities

| city_id | City     | Country       |
| ------- | -------- | ------------- |
| 1       | Tokyo    | Japan         |
| 2       | Atlanta  | United States |
| 3       | Auckland | New Zealand   |

> ✅ For these tables, each `city_id` na primary key: e gats dey unique and no fit be null. pandas DataFrame index, wey we go introduce later, no automatically be primary key; pandas dey allow duplicate index labels unless you check or restrict dem.

Now we don create our cities table, make we store the rainfall. Instead of repeating full description of each city, we fit refer to its ID. Here, we give each rainfall record one `rainfall_id` primary key. Primary key fit also contain several columns: if na one yearly measurement for each city, `(city_id, year)` fit be one unique combination.

### rainfall

| rainfall_id | city_id | Year | Amount |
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

Notice the **city_id** column inside the new **rainfall** table. This column get values wey refer to the IDs inside the **cities** table. For technical relational data language, dem dey call am **foreign key**; na primary key from another table. You fit just think of am as reference or pointer. **city_id** 1 dey refer to Tokyo.

> [!NOTE] 
> Dem dey often shorten foreign key to FK

## How to retrieve the data

Now say our data dey separate for two tables, you fit dey wonder how we go retrieve am. If we dey use relational database like MySQL, SQL Server or Oracle, we fit use language wey dem dey call Structured Query Language or SQL. SQL (wey some people dey pronounce as sequel) na standard language wey dem dey use retrieve and change data inside relational database.

To retrieve data, use the command `SELECT`. For the main part, you **select** the columns wey you wan see **from** the table wey dem dey inside. If you wan show only the names of the cities, you fit use this:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` na where you go list the columns, and `FROM` na where you go list the tables.

> [!NOTE] 
> SQL syntax no dey mind whether letters na capital or small, meaning say `select` and `SELECT` mean the same thing. But depending on the kind database wey you dey use, the columns and tables fit mind whether letters na capital or small. So, e good make you always treat everything for programming as if letters dey matter. When you dey write SQL queries, common practice na to write keywords with capital letters only.

The query above go show all cities. Make we imagine say na only cities for New Zealand we wan show. We need some kind filter. The SQL keyword for this na `WHERE`, or “where something dey true”.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Learning goals and wetin you need before you start

Using the tables wey we introduce above, you go select columns, filter rows and join records by keys. You no need account or database server to read this. For the assignment, use the SQLite file wey come wit am and local SQLite client; the reference queries explain the counts wey you suppose get and rows wey no match.

## Joining data

Up till now, we don retrieve data from one table. Now we wan bring data together from both **cities** and **rainfall**. Dem dey do this by *joining* dem together. You go basically create connection between the two tables, and match values from one column in each table.

For our example, we go match the **city_id** column inside **rainfall** wit the **city_id** column inside **cities**. This go match the rainfall value wit the city wey e belong to. The kind join we go do na wetin dem dey call *inner* join, wey mean say if any row no match wit anything from the other table, dem no go show am. For our case, every city get rainfall, so dem go show everything.

Make we retrieve the rainfall for 2019 for all our cities.

We go do this step by step. The first step na to join the data together by showing the columns wey dey connect dem - **city_id** as we don highlight before.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

We don highlight the two columns we wan, and show say we wan join the tables together by the **city_id**. Now we fit add the `WHERE` statement to filter make na only 2019 show.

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

## Summary

Relational databases dey focus on dividing information between plenty tables, then bringing am together again to show and analyze. This one give plenty freedom to do calculations and change data in other ways. You don see the main ideas behind relational database, and how to join two tables.

## 🚀 Challenge

Plenty relational databases dey available for internet. You fit explore the data by using the skills wey you don learn above.

## [Quiz after lesson](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Review and study by yourself

Plenty resources dey available for [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) make you continue to explore SQL and relational database ideas

- [Describe ideas about relational data](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Start to Query wit Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL na one version of SQL)
- [SQL materials for Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Assignment

[Show airport data](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->