# Arbeta med data: relationsdatabatabases

|![ Sketchnote bser [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sv/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Arbeta med data: relationsdatabaser – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

Du har förmodligen använt ett kalkylblad för att lagra information. Du hade en uppsättning rader och kolumner, där raderna innehöll informationen (eller data), och kolumnerna beskrev informationen (ibland kallad metadata). En relationsdatabas bygger på den här grundprincipen med kolumner och rader i tabeller, vilket gör att information kan finnas i flera tabeller. Det gör det möjligt att arbeta med mer komplexa data, undvika duplicering och vara flexibel när du utforskar data. Låt oss utforska begreppen bakom en relationsdatabas.

## [Förkunskapsquiz](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Allt börjar med tabeller

En relationsdatabas består i grunden av tabeller. Precis som ett kalkylblad är en tabell en samling kolumner och rader. Raden innehåller de data eller den information vi vill arbeta med, till exempel namnet på en stad eller mängden nederbörd. Kolumnerna beskriver vilka data de lagrar.

Vi börjar utforska genom att skapa en tabell för att lagra information om städer. Vi kan börja med deras namn och land. Du kan lagra detta i en tabell så här:

| Stad     | Land       |
| -------- | ------------- |
| Tokyo    | Japan         |
| Atlanta  | USA |
| Auckland | Nya Zeeland   |

Lägg märke till att kolumnnamnen **Stad** och **Land** beskriver de data som lagras, och varje rad innehåller information om en stad.

## Nackdelarna med att bara använda en tabell

Tabellen ovan verkar förmodligen ganska bekant. Låt oss lägga till ytterligare data i vår växande databas – årlig nederbörd (i millimeter). Vi fokuserar på åren 2018, 2019 och 2020. Om vi lade till nederbörden för Tokyo skulle det kunna se ut så här:

| Stad  | Land | År | Mängd |
| ----- | ------- | ---- | ------ |
| Tokyo | Japan   | 2020 | 1690   |
| Tokyo | Japan   | 2019 | 1874   |
| Tokyo | Japan   | 2018 | 1445   |

Vad lägger du märke till i tabellen? Du kanske ser att vi upprepar stadens namn och land gång på gång. Det kan ta upp en hel del lagringsutrymme, och det är i stort sett onödigt att ha flera kopior. Tokyo har trots allt bara ett namn som vi behöver.

Okej, låt oss prova något annat. Vi lägger till nya kolumner för varje år:

| Stad     | Land       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokyo    | Japan         | 1445 | 1874 | 1690 |
| Atlanta  | USA | 1779 | 1111 | 1683 |
| Auckland | Nya Zeeland   | 1386 | 942  | 1176 |

Detta undviker duplicering av rader, men medför några andra utmaningar. Vi skulle behöva ändra tabellens struktur varje gång ett nytt år tillkommer. Dessutom blir det svårare att hämta och beräkna värden när våra data växer och åren ligger i kolumner.

Därför behöver vi flera tabeller och relationer. Genom att dela upp våra data kan vi undvika duplicering och få större flexibilitet i hur vi arbetar med dem.

## Begreppen bakom relationer

Låt oss återvända till våra data och fundera på hur vi vill dela upp dem. Vi vet att vi vill lagra namn och land för våra städer, så det passar nog bäst i en tabell.

| Stad     | Land       |
| -------- | ------------- |
| Tokyo    | Japan         |
| Atlanta  | USA |
| Auckland | Nya Zeeland   |

Men innan vi skapar nästa tabell måste vi komma på hur vi ska referera till varje stad. Vi behöver någon form av identifierare, ett ID eller (med databasens tekniska terminologi) en primärnyckel. En primärnyckel är ett värde som används för att identifiera en specifik rad i en tabell. Även om detta skulle kunna baseras på själva värdet (till exempel stadens namn), bör det nästan alltid vara ett tal eller någon annan identifierare. Vi vill inte att ID:t någonsin ska ändras, eftersom det skulle bryta relationen. I de flesta fall är primärnyckeln eller ID:t ett automatiskt genererat tal.

> ✅ Primärnyckel förkortas ofta PK

### städer

| city_id | Stad     | Land       |
| ------- | -------- | ------------- |
| 1       | Tokyo    | Japan         |
| 2       | Atlanta  | USA |
| 3       | Auckland | Nya Zeeland   |

> ✅ I de här tabellerna är varje `city_id` en primärnyckel: den måste vara unik och får inte vara null. Ett pandas DataFrame-index, som introduceras senare, är inte automatiskt en primärnyckel; pandas tillåter duplicerade indexetiketter om du inte kontrollerar eller begränsar dem.

Nu när vi har skapat städtabellen lagrar vi nederbörden. I stället för att upprepa den fullständiga beskrivningen av varje stad kan vi referera till dess ID. Här ger vi varje nederbördsregistrering en `rainfall_id` primärnyckel. En primärnyckel kan också bestå av flera kolumner: för en årlig mätning per stad `(city_id, year)` kan en unik kombination användas.

### nederbörd

| rainfall_id | city_id | År | Mängd |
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

Lägg märke till kolumnen **city_id** i den nyskapade **nederbörds** tabellen. Den här kolumnen innehåller värden som refererar till ID:n i **stads** tabellen. Med relationsdatabasterminologi kallas detta en **främmande nyckel**; – den är en primärnyckel från en annan tabell. Du kan helt enkelt tänka på den som en referens eller pekare. **city_id** 1 refererar till Tokyo.

> [!NOTE] 
> Främmande nyckel förkortas ofta FK

## Hämta data

När våra data har delats upp i två tabeller kanske du undrar hur vi hämtar dem. Om vi använder en relationsdatabas som MySQL, SQL Server eller Oracle kan vi använda ett språk som kallas Structured Query Language, eller SQL. SQL (uttalas ibland ”sequel”) är ett standardspråk som används för att hämta och ändra data i en relationsdatabas.

För att hämta data använder du kommandot `SELECT`. I grunden **väljer du** de kolumner du vill visa **från** tabellen där de finns. Om du bara ville visa städernas namn kunde du använda följande:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` är där du anger kolumnerna, och `FROM` är där du anger tabellerna.

> [!NOTE] 
> SQL-syntax är inte skiftlägeskänslig, vilket innebär att `select` och `SELECT` betyder samma sak. Beroende på vilken typ av databas du använder kan däremot kolumn- och tabellnamn vara skiftlägeskänsliga. Därför är det bäst att alltid behandla allt i programmering som skiftlägeskänsligt. När man skriver SQL-frågor är det vanligt att skriva nyckelorden med enbart versaler.

Frågan ovan visar alla städer. Låt oss anta att vi bara vill visa städer i Nya Zeeland. Vi behöver någon form av filter. SQL-nyckelordet för detta är `WHERE`, eller ”där något är sant”.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Lärandemål och förkunskaper

Med hjälp av tabellerna ovan väljer du kolumner, filtrerar rader och sammanfogar poster med nycklar. Läsningen kräver inget konto eller någon databasserver. Använd den medföljande SQLite-filen och en lokal SQLite-klient för uppgiften; referensfrågorna förklarar förväntade antal och rader som inte matchar.

## Sammanfoga data

Hittills har vi hämtat data från en enda tabell. Nu vill vi sammanföra data från både **städer** och **nederbörd**. Detta görs genom att *sammanfoga* dem. Du skapar i praktiken en skarv mellan de två tabellerna och matchar värden från en kolumn i varje tabell.

I vårt exempel matchar vi kolumnen **city_id** i tabellen **nederbörd** med kolumnen **city_id** i tabellen **städer**. Då matchas nederbördsvärdet med motsvarande stad. Den typ av sammanfogning vi ska göra kallas en *inre* sammanfogning. Det innebär att rader som inte matchar något i den andra tabellen inte visas. I vårt fall har varje stad nederbördsdata, så allt visas.

Låt oss hämta nederbörden för 2019 för alla våra städer.

Vi gör detta stegvis. Första steget är att sammanfoga data genom att ange kolumnerna som utgör skarven – **city_id** som markerats tidigare.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Vi har markerat de två kolumnerna vi vill ha och att vi vill sammanfoga tabellerna med hjälp av **city_id**. Nu kan vi lägga till `WHERE` -satsen för att bara filtrera fram år 2019.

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

## Sammanfattning

Relationsdatabaser bygger på att information delas upp mellan flera tabeller och sedan sammanförs igen för visning och analys. Detta ger stor flexibilitet när du vill utföra beräkningar och på andra sätt bearbeta data. Du har gått igenom grundbegreppen bakom en relationsdatabas och hur man sammanfogar två tabeller.

## 🚀 Utmaning

Det finns många relationsdatabaser tillgängliga på internet. Du kan utforska data med hjälp av färdigheterna du har lärt dig ovan.

## [Efterföreläsningsquiz](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Repetition och självstudier

Det finns flera resurser på [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) som du kan använda för att fortsätta utforska SQL och begreppen bakom relationsdatabaser

- [Beskriv begrepp inom relationsdata](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Kom igång med frågor i Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL är en version av SQL)
- [SQL-innehåll på Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Uppgift

[Visa flygplatsdata](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->