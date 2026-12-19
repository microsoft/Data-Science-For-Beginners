# Arbeide med data: relasjonsdatabaser

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/no/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Arbeide med data: relasjonsdatabaser – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

Det er sannsynlig at du tidligere har brukt et regneark til å lagre informasjon. Du hadde et sett med rader og kolonner, der radene inneholdt informasjonen (eller dataene), og kolonnene beskrev informasjonen (noen ganger kalt metadata). En relasjonsdatabase bygger på dette grunnleggende prinsippet om kolonner og rader i tabeller, slik at informasjon kan være fordelt på flere tabeller. Dette gjør at du kan arbeide med mer komplekse data, unngå duplisering og utforske dataene på en fleksibel måte. La oss utforske konseptene bak en relasjonsdatabase.

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Alt begynner med tabeller

Tabeller er kjernen i en relasjonsdatabase. Akkurat som i et regneark er en tabell en samling kolonner og rader. Raden inneholder dataene eller informasjonen vi ønsker å arbeide med, for eksempel navnet på en by eller mengden nedbør. Kolonnene beskriver dataene de lagrer.

La oss begynne utforskningen med å opprette en tabell for å lagre informasjon om byer. Vi kan begynne med navn og land. Du kan lagre dette i en tabell slik:

| By     | Land       |
| -------- | ------------- |
| Tokyo    | Japan         |
| Atlanta  | USA |
| Auckland | New Zealand   |

Legg merke til at kolonnenavnene **By** og **Land** beskriver dataene som lagres, og hver rad inneholder informasjon om én by.

## Ulempene ved å bruke én enkelt tabell

Tabellen ovenfor virker sannsynligvis ganske kjent. La oss legge til noen flere data i den voksende databasen vår – årlig nedbør (i millimeter). Vi fokuserer på årene 2018, 2019 og 2020. Hvis vi skulle legge til data for Tokyo, kunne det sett omtrent slik ut:

| By  | Land | År | Mengde |
| ----- | ------- | ---- | ------ |
| Tokyo | Japan   | 2020 | 1690   |
| Tokyo | Japan   | 2019 | 1874   |
| Tokyo | Japan   | 2018 | 1445   |

Hva legger du merke til ved tabellen vår? Du ser kanskje at vi gjentar byens navn og land om og om igjen. Det kan ta opp ganske mye lagringsplass, og det er i stor grad unødvendig å ha flere kopier. Tokyo har tross alt bare ett navn som vi er interessert i.

OK, la oss prøve noe annet. La oss legge til nye kolonner for hvert år:

| By     | Land       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokyo    | Japan         | 1445 | 1874 | 1690 |
| Atlanta  | USA | 1779 | 1111 | 1683 |
| Auckland | New Zealand   | 1386 | 942  | 1176 |

Selv om dette unngår duplisering av rader, fører det til et par andre utfordringer. Vi må endre strukturen i tabellen hver gang det kommer et nytt år. I tillegg blir det vanskeligere å hente ut og beregne verdier etter hvert som dataene vokser, hvis årene våre er kolonner.

Derfor trenger vi flere tabeller og relasjoner. Ved å dele opp dataene våre kan vi unngå duplisering og få større fleksibilitet i arbeidet med dem.

## Relasjonskonsepter

La oss gå tilbake til dataene våre og finne ut hvordan vi vil dele dem opp. Vi vet at vi vil lagre navn og land for byene våre, så det passer sannsynligvis best i én tabell.

| By     | Land       |
| -------- | ------------- |
| Tokyo    | Japan         |
| Atlanta  | USA |
| Auckland | New Zealand   |

Men før vi oppretter den neste tabellen, må vi finne ut hvordan vi skal referere til hver by. Vi trenger en form for identifikator, ID eller (med teknisk databasespråk) en primærnøkkel. En primærnøkkel er en verdi som brukes til å identifisere én bestemt rad i en tabell. Selv om den kan være basert på en verdi i seg selv (vi kunne for eksempel bruke byens navn), bør den nesten alltid være et tall eller en annen identifikator. Vi vil ikke at ID-en skal endres, siden det ville ødelegge relasjonen. I de fleste tilfeller vil primærnøkkelen eller ID-en være et automatisk generert tall.

> ✅ Primærnøkkel forkortes ofte PK

### byer

| city_id | By     | Land       |
| ------- | -------- | ------------- |
| 1       | Tokyo    | Japan         |
| 2       | Atlanta  | USA |
| 3       | Auckland | New Zealand   |

> ✅ I disse tabellene er hver `city_id` en primærnøkkel: Den må være unik og ikke-null. En pandas DataFrame-indeks, som introduseres senere, er ikke automatisk en primærnøkkel; pandas tillater dupliserte indeksverdier med mindre du kontrollerer eller begrenser dem.

Når vi har opprettet bytabellen, kan vi lagre nedbøren. I stedet for å gjenta hele beskrivelsen av hver by kan vi referere til ID-en. Her gir vi hver nedbørsregistrering en `rainfall_id` primærnøkkel. En primærnøkkel kan også bestå av flere kolonner: Når det finnes én årlig måling per by, `(city_id, year)` kan en unik kombinasjon brukes.

### nedbør

| rainfall_id | city_id | År | Mengde |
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

Legg merke til **city_id** kolonnen i den nyopprettede **nedbør** tabellen. Denne kolonnen inneholder verdier som refererer til ID-ene i **byer** tabellen. I tekniske relasjonsdatabaser kalles dette en **fremmednøkkel**; det er en primærnøkkel fra en annen tabell. Du kan ganske enkelt tenke på den som en referanse eller en peker. **city_id** 1 refererer til Tokyo.

> [!NOTE] 
> Fremmednøkkel forkortes ofte FK

## Hente ut data

Når dataene våre er fordelt på to tabeller, lurer du kanskje på hvordan vi henter dem ut. Hvis vi bruker en relasjonsdatabase som MySQL, SQL Server eller Oracle, kan vi bruke et språk som heter Structured Query Language, eller SQL. SQL (uttales noen ganger «sequel») er et standardspråk som brukes til å hente ut og endre data i en relasjonsdatabase.

For å hente ut data bruker du kommandoen `SELECT`. I hovedsak **velger du** kolonnene du vil se **fra** tabellen de finnes i. Hvis du bare ville vise bynavnene, kunne du bruke følgende:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` er der du angir kolonnene, og `FROM` er der du angir tabellene.

> [!NOTE] 
> SQL-syntaks skiller ikke mellom store og små bokstaver, det vil si at `select` og `SELECT` betyr det samme. Avhengig av hvilken type database du bruker, kan det imidlertid skilles mellom store og små bokstaver i kolonne- og tabellnavn. Derfor er det en god praksis å alltid behandle alt i programmering som om det skilles mellom store og små bokstaver. Når man skriver SQL-spørringer, er det vanlig å skrive nøkkelordene med bare store bokstaver.

Spørringen ovenfor viser alle byene. La oss si at vi bare vil vise byer i New Zealand. Da trenger vi en form for filter. SQL-nøkkelordet for dette er `WHERE`, eller «der noe er sant».

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Læringsmål og forutsetninger

Ved hjelp av tabellene ovenfor skal du velge kolonner, filtrere rader og koble sammen poster ved hjelp av nøkler. Lesestoffet krever ingen konto eller databaseserver. Til oppgaven bruker du den medfølgende SQLite-filen og en lokal SQLite-klient. Referansespørringene forklarer forventede antall og rader som ikke samsvarer.

## Koble sammen data

Frem til nå har vi hentet data fra én enkelt tabell. Nå vil vi samle dataene fra både **byer** og **nedbør**. Dette gjøres ved å *koble* dem sammen. I praksis oppretter du en skjøt mellom de to tabellene og kobler sammen verdiene fra en kolonne i hver tabell.

I eksempelet vårt kobler vi sammen **city_id** kolonnen i **nedbør** med **city_id** kolonnen i **byer**. Dette kobler nedbørsverdien til den tilhørende byen. Koblingstypen vi skal bruke, kalles en *indre* kobling. Det betyr at rader som ikke samsvarer med noe i den andre tabellen, ikke vises. I vårt tilfelle har alle byene nedbørsdata, så alt vises.

La oss hente nedbøren for 2019 for alle byene våre.

Vi gjør dette trinnvis. Første trinn er å koble sammen dataene ved å angi kolonnene for skjøten – **city_id** som vist tidligere.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Vi har uthevet de to kolonnene vi vil ha, og vist at vi vil koble tabellene sammen ved hjelp av **city_id**. Nå kan vi legge til `WHERE` setningen for å filtrere bort alt unntatt året 2019.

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

## Oppsummering

Relasjonsdatabaser bygger på å dele informasjon mellom flere tabeller, som deretter settes sammen igjen for visning og analyse. Dette gir stor fleksibilitet når man skal utføre beregninger og på andre måter bearbeide data. Du har sett de grunnleggende konseptene i en relasjonsdatabase og hvordan du kobler sammen to tabeller.

## 🚀 Utfordring

Det finnes mange relasjonsdatabaser på internett. Du kan utforske dataene ved å bruke ferdighetene du har lært ovenfor.

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Gjennomgang og selvstudium

Det finnes flere ressurser på [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) som du kan bruke til å fortsette å utforske SQL og konsepter innen relasjonsdatabaser

- [Beskriv konsepter innen relasjonsdata](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Kom i gang med spørringer i Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL er en versjon av SQL)
- [SQL-innhold på Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Oppgave

[Vise flyplassdata](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->