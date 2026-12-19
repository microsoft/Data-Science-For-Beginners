# Arbejde med data: relationelle databaser

|![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Arbejde med data: Relationelle databaser - _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

Du har sandsynligvis tidligere brugt et regneark til at gemme oplysninger. Du havde et sæt rækker og kolonner, hvor rækkerne indeholdt oplysningerne (eller data), og kolonnerne beskrev oplysningerne (som nogle gange kaldes metadata). En relationel database bygger på dette grundlæggende princip med kolonner og rækker i tabeller, så du kan fordele oplysninger på flere tabeller. Det gør det muligt at arbejde med mere komplekse data, undgå duplikering og få fleksibilitet i måden, du udforsker dataene på. Lad os udforske begreberne i en relationel database.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Det hele begynder med tabeller

Kernen i en relationel database er tabeller. Ligesom i et regneark er en tabel en samling af kolonner og rækker. Rækken indeholder de data eller oplysninger, vi vil arbejde med, f.eks. navnet på en by eller mængden af nedbør. Kolonnerne beskriver de data, de indeholder.

Lad os begynde vores udforskning med at oprette en tabel til at gemme oplysninger om byer. Vi kan begynde med byernes navn og land. Du kan gemme dem i en tabel som denne:

| By     | Land       |
| -------- | ------------- |
| Tokyo    | Japan         |
| Atlanta  | USA |
| Auckland | New Zealand   |

Bemærk, at kolonnenavnene **By** og **Land** beskriver de data, der gemmes, og at hver række indeholder oplysninger om én by.

## Ulemperne ved at bruge én enkelt tabel

Tabellen ovenfor virker sikkert ret velkendt. Lad os begynde at tilføje flere data til vores voksende database – den årlige nedbør (i millimeter). Vi fokuserer på årene 2018, 2019 og 2020. Hvis vi tilføjede dem for Tokyo, kunne det se sådan her ud:

| By  | Land | År | Mængde |
| ----- | ------- | ---- | ------ |
| Tokyo | Japan   | 2020 | 1690   |
| Tokyo | Japan   | 2019 | 1874   |
| Tokyo | Japan   | 2018 | 1445   |

Hvad lægger du mærke til ved vores tabel? Måske bemærker du, at vi gentager byens navn og land igen og igen. Det kan optage en del lagerplads, og det er stort set unødvendigt at have flere kopier. Tokyo har trods alt kun det ene navn, vi er interesserede i.

Okay, lad os prøve noget andet. Lad os tilføje nye kolonner for hvert år:

| By     | Land       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokyo    | Japan         | 1445 | 1874 | 1690 |
| Atlanta  | USA | 1779 | 1111 | 1683 |
| Auckland | New Zealand   | 1386 | 942  | 1176 |

Det undgår gentagelser af rækker, men giver et par andre udfordringer. Vi ville være nødt til at ændre tabellens struktur, hver gang der kommer et nyt år. Når vores data vokser, vil det desuden gøre det vanskeligere at hente og beregne værdier, hvis årene står som kolonner.

Derfor har vi brug for flere tabeller og relationer. Ved at opdele vores data kan vi undgå duplikering og få større fleksibilitet i måden, vi arbejder med dataene på.

## Begreberne bag relationer

Lad os vende tilbage til vores data og finde ud af, hvordan vi vil opdele dem. Vi ved, at vi vil gemme byernes navne og lande, så det fungerer nok bedst i én tabel.

| By     | Land       |
| -------- | ------------- |
| Tokyo    | Japan         |
| Atlanta  | USA |
| Auckland | New Zealand   |

Men før vi opretter den næste tabel, skal vi finde ud af, hvordan vi henviser til hver by. Vi har brug for en form for identifikator, et ID eller (med databasefaglige termer) en primærnøgle. En primærnøgle er en værdi, der bruges til at identificere en bestemt række i en tabel. Selvom den godt kunne være baseret på en værdi i sig selv (vi kunne f.eks. bruge byens navn), bør den næsten altid være et tal eller en anden identifikator. Vi ønsker ikke, at ID'et nogensinde ændres, da det ville bryde relationen. I de fleste tilfælde vil primærnøglen eller ID'et være et automatisk genereret tal.

> ✅ Primærnøgle forkortes ofte PK

### byer

| city_id | By     | Land       |
| ------- | -------- | ------------- |
| 1       | Tokyo    | Japan         |
| 2       | Atlanta  | USA |
| 3       | Auckland | New Zealand   |

> ✅ I disse tabeller er hver `city_id` en primærnøgle: den skal være unik og ikke-null. Et pandas DataFrame-indeks, som introduceres senere, er ikke automatisk en primærnøgle; pandas tillader dublerede indekslabels, medmindre du kontrollerer eller begrænser dem.

Nu hvor vores bytabel er oprettet, kan vi gemme nedbøren. I stedet for at gentage hver bys fulde beskrivelse kan vi henvise til dens ID. Her giver vi hver nedbørspost en `rainfall_id` primærnøgle. En primærnøgle kan også bestå af flere kolonner: for én årlig måling pr. by, `(city_id, year)` kan være en unik kombination.

### nedbør

| rainfall_id | city_id | År | Mængde |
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

Bemærk **city_id** kolonnen i den nyoprettede **nedbør** tabel. Denne kolonne indeholder værdier, der henviser til ID'erne i **byer** tabellen. Med relationelle databaserelaterede fagtermer kaldes dette en **fremmednøgle**; det er en primærnøgle fra en anden tabel. Du kan blot tænke på den som en reference eller en pegepind. **city_id** 1 henviser til Tokyo.

> [!NOTE] 
> Fremmednøgle forkortes ofte FK

## Hentning af data

Når vores data er opdelt i to tabeller, spekulerer du måske på, hvordan vi henter dem. Hvis vi bruger en relationel database som MySQL, SQL Server eller Oracle, kan vi bruge et sprog, der hedder Structured Query Language eller SQL. SQL (udtales nogle gange som “sequel”) er et standardsprog, der bruges til at hente og ændre data i en relationel database.

For at hente data bruger du kommandoen `SELECT`. Grundlæggende **select** de kolonner, du vil se **from** den tabel, de findes i. Hvis du kun ville vise byernes navne, kunne du bruge følgende:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` er stedet, hvor du angiver kolonnerne, og `FROM` er stedet, hvor du angiver tabellerne.

> [!NOTE] 
> SQL-syntaks skelner ikke mellem store og små bogstaver, hvilket betyder, at `select` og `SELECT` betyder det samme. Afhængigt af hvilken type database du bruger, kan der dog skelnes mellem store og små bogstaver i kolonnenavne og tabeller. Derfor er det en god praksis altid at behandle alt i programmering, som om der skelnes mellem store og små bogstaver. Når man skriver SQL-forespørgsler, er det almindelig praksis at skrive nøgleordene med store bogstaver.

Forespørgslen ovenfor viser alle byerne. Lad os forestille os, at vi kun ville vise byer i New Zealand. Vi har brug for en form for filter. SQL-nøgleordet til dette er `WHERE`, eller “hvor noget er sandt”.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Læringsmål og forudsætninger

Ved hjælp af tabellerne ovenfor skal du vælge kolonner, filtrere rækker og sammenføje poster ved hjælp af nøgler. Du behøver hverken en konto eller en databaseserver for at gennemføre læsningen. Til opgaven skal du bruge den medfølgende SQLite-fil og en lokal SQLite-klient; referenceforespørgslerne forklarer de forventede antal og rækker, der ikke har et match.

## Sammenføjning af data

Indtil nu har vi hentet data fra én tabel. Nu vil vi samle dataene fra både **byer** og **nedbør**. Det gør vi ved at *sammenføje* dem. Du opretter i praksis en forbindelse mellem de to tabeller og matcher værdier fra en kolonne i hver tabel.

I vores eksempel matcher vi **city_id** kolonnen i **nedbør** med **city_id** kolonnen i **byer**. Dermed matches nedbørsværdien med den tilhørende by. Den type sammenføjning, vi udfører, kaldes en *indre* sammenføjning, hvilket betyder, at rækker, der ikke matcher noget i den anden tabel, ikke vises. I vores tilfælde har hver by nedbørstal, så alt vises.

Lad os hente nedbøren i 2019 for alle vores byer.

Vi gør det trinvis. Først sammenføjer vi dataene ved at angive kolonnerne til forbindelsen – **city_id** som fremhævet tidligere.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Vi har fremhævet de to kolonner, vi ønsker, samt at vi vil sammenføje tabellerne ved hjælp af **city_id**. Nu kan vi tilføje `WHERE` sætningen for kun at filtrere efter året 2019.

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

## Opsummering

Relationelle databaser bygger på, at oplysninger fordeles på flere tabeller, som derefter samles igen til visning og analyse. Det giver stor fleksibilitet til at udføre beregninger og på andre måder bearbejde data. Du har set de grundlæggende begreber i en relationel database, og hvordan man sammenføjer to tabeller.

## 🚀 Udfordring

Der findes mange relationelle databaser på internettet. Du kan udforske dataene ved at bruge de færdigheder, du har lært ovenfor.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Gennemgang og selvstudium

Der findes flere ressourcer på [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) så du kan fortsætte med at udforske SQL og begreber inden for relationelle databaser

- [Beskriv begreber inden for relationelle data](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Kom godt i gang med forespørgsler i Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL er en version af SQL)
- [SQL-indhold på Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Opgave

[Visning af lufthavnsdata](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->