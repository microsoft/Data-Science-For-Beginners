# Arbeta med data: icke-relationellal Data

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sv/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Arbeta med NoSQL-data – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

## [Förberedande quiz](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Data är inte begränsade till relationsdatabaser. Den här lektionen fokuserar på icke-relationella data och går igenom grunderna i kalkylblad och NoSQL.

## Lärandemål och förkunskaper

Bygg vidare på lektion 05 genom att jämföra tabellbaserade arbetsböcker med JSON-dokument, beräkna vinst med cellreferenser och filtrera dokumentfält. Kalkylbladsövningen kräver Excel eller LibreOffice Calc. Den valfria lokala Cosmos DB-övningen har plattformsspecifika krav som anges nedan och kräver ingen Azure-prenumeration.

## Kalkylblad

Kalkylblad är ett välbekant sätt att lagra och utforska data utan att först konfigurera en databas. I den här lektionen får du lära dig deras grundläggande komponenter, formler och funktioner. Exemplen använder Microsoft Excel; andra kalkylbladsprogram har ofta liknande funktioner, ibland under andra namn.

![En tom Microsoft Excel-arbetsbok med två kalkylblad](../../../../translated_images/sv/parts-of-spreadsheet.120711c82aa18a45.webp)

Ett kalkylblad är en fil som är tillgänglig i filsystemet på en dator eller enhet, eller i ett molnbaserat filsystem. Programvaran kan vara webbläsarbaserad eller ett program som måste installeras på en dator eller hämtas som en app. I Excel kallas dessa filer också **arbetsböcker** och den här terminologin används under resten av lektionen.

En arbetsbok innehåller ett eller flera **kalkylblad**, som vart och ett identifieras av en flik. Ett kalkylblad innehåller **celler**, som innehåller värden eller formler. En cell är skärningspunkten mellan en rad och en kolumn: kolumner märks med bokstäver och rader med siffror. Till exempel är `B3` cellen i kolumn B, rad 3. Rubrikceller beskriver vad värdena i en rad eller kolumn betyder.

För att öva på de här begreppen använder vi det medföljande inventarieexemplet, som ursprungligen distribuerades via [Microsoft-mallar](https://templates.office.com/).

### Hantera ett inventarium 

Kalkylbladsfilen med namnet "InventoryExample" är ett formaterat kalkylblad över inventarieartiklar och innehåller tre kalkylblad med flikarna "Inventory List", "Inventory Pick List" och "Bin Lookup". Rad 4 i kalkylbladet Inventory List är rubrikraden, som beskriver värdet i varje cell i rubrikkolumnen.

Öppna en kopia av `InventoryExample.xltm` i Excel med **makron inaktiverade**. Formelövningen kräver ingen VBA. I LibreOffice Calc kan du granska formlerna, men räkna med vissa skillnader i formateringen. Varken det faktum att filen läses in eller att ett cachelagrat värde visas verifierar att beräkningen har gjorts om.

![En markerad formel från ett inventarieexempel i Microsoft Excel](../../../../translated_images/sv/formula-excel.ad1068c220892f5e.webp)

Ibland beror värdet i en cell på värdena i andra celler. Kalkylbladet Inventory List håller reda på kostnaden för varje artikel i inventariet, men tänk om vi vill veta det sammanlagda värdet av allt i inventariet? [**Formler**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) utför åtgärder på celldata och används i det här exemplet för att beräkna inventariets värde. I det här kalkylbladet används en formel i kolumnen Inventory Value för att beräkna värdet på varje artikel genom att multiplicera antalet under rubriken QTY med kostnaderna i cellerna under rubriken COST. Om du dubbelklickar på eller markerar en cell visas formeln. Du ser att formler börjar med ett likhetstecken, följt av beräkningen eller åtgärden. 

![En markerad funktion från ett inventarieexempel i Microsoft Excel](../../../../translated_images/sv/function-excel.be2ae4feddc10ca0.webp)

Om du vill summera kolumnen Inventory Value använder du Excels [**SUM-funktion**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). En funktion är en namngiven beräkning; dess **argument** är de värden eller cellområden som den använder. Till exempel `=SUM(D5:D10)` summerar värdena i cellerna D5 till D10. I inventarieexemplet kan du granska formeln i `B3` för att se vilka celler med inventarievärden som ingår i summan.

## NoSQL

NoSQL är ett samlingsbegrepp för olika sätt att lagra icke-relationella data och kan tolkas som "non-SQL", "icke-relationellt" eller "inte bara SQL". Sådana databassystem kan delas in i fyra typer.

![Grafisk framställning av ett nyckel-värde-datalager med fyra unika numeriska nycklar som är kopplade till fyra olika värden](../../../../translated_images/sv/kv-db.e8f2b75686bbdfcb.webp)
> Källa: [Michał Białeckis blogg](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Nyckel-värde-](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) databaser kopplar ihop unika nycklar, som är unika identifierare kopplade till ett värde. Dessa par lagras med hjälp av en [hashtabell](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) med en lämplig hashfunktion.


![Grafisk framställning av ett grafdatalager som visar relationerna mellan personer, deras intressen och platser](../../../../translated_images/sv/graph-db.d13629152f79a9da.webp)
> Källa: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Graf-](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) databaser beskriver relationer i data och representeras som en samling noder och kanter. En nod representerar en entitet, något som finns i den verkliga världen, till exempel en student eller ett kontoutdrag. Kanter representerar relationen mellan två entiteter. Varje nod och kant har egenskaper som ger ytterligare information om noderna och kanterna.

![Grafisk framställning av ett kolumnbaserat datalager med en kunddatabas som har två kolumnfamiljer med namnen Identity och Contact Info](../../../../translated_images/sv/columnar-db.ffcfe73c3e9063a8.webp)

[Kolumnbaserade](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) datalager organiserar data i kolumner och rader, ungefär som en relationsdatastruktur, men varje kolumn delas in i grupper som kallas kolumnfamiljer. All data i en kolumnfamilj hör ihop och kan hämtas och ändras som en enhet. 


### Dokumentdatalager med Azure Cosmos DB 

[Dokument-](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) datalager bygger vidare på idén om ett nyckel-värde-datalager och består av en serie fält och objekt. I det här avsnittet utforskar vi dokumentdatabaser med Cosmos DB-emulatorn. 

Azure Cosmos DB for NoSQL lagrar JSON-dokument och stöder ett SQL-liknande frågespråk. `SELECT` och `WHERE` kommer att kännas bekant från [förra lektionen](../05-relational-databases/README.md), men det är inte samma SQL-dialekt eller relationsmodell. Cosmos DB-kopplingar fungerar till exempel inom ett objekt, inte mellan containrar på det sätt som relationskopplingar fungerar mellan tabeller. Vi använder den lokala Cosmos DB Emulator för att öva på dokumentimporter och frågor.

Ett dokument är en samling fält och objektvärden, där fälten beskriver vad objektvärdet representerar. Nedan visas ett exempel på ett dokument.

```json
{
    "firstname": "Eva",
    "age": 44,
    "id": "8c74a315-aebf-4a16-bb38-2430a9896ce5",
    "_rid": "bHwDAPQz8s0BAAAAAAAAAA==",
    "_self": "dbs/bHwDAA==/colls/bHwDAPQz8s0=/docs/bHwDAPQz8s0BAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f95-010a691e01d7\"",
    "_attachments": "attachments/",
    "_ts": 1630544034
}
```

Fälten av intresse i det här dokumentet är: `firstname`, `id`och `age`. De övriga fälten med understreck genererades av Cosmos DB.

#### Utforska data med Cosmos DB Emulator

Använd **Azure Cosmos DB for NoSQL** emulator lokalt, inte ett Azure-konto som kostar pengar. Den [officiella installationsguiden](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) innehåller ett installationsprogram för Windows (64-bitars Windows 10/11 eller Windows Server 2019, installation med administratörsbehörighet, minst 2 GB RAM och 10 GB diskutrymme). Följ guiden för att starta emulatorn och öppna dess lokala Data Explorer. Installera den bara på en dator där du har behörighet att ändra certifikat och brandväggsregler.

Linux- och/macOS-användare bör läsa igenom [emulatorvarianterna och deras begränsningar](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) samt [dokumentationen för Linux-emulatorn](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), i stället för att anta att stegen för Windows fungerar oförändrade. Varianterna skiljer sig åt vad gäller plattformar och funktioner. Följ anvisningarna för att importera certifikat; inaktivera inte TLS-validering. De här källinstruktionerna granskades i december 2026. Emulatorns användargränssnitt testades inte vid den här uppdateringen.

Emulatorn öppnar ett webbläsarfönster där Explorer-vyn gör det möjligt att utforska dokument.

![Explorer-vyn i Cosmos DB Emulator](../../../../translated_images/sv/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Skapa en lokal databas med namnet `SampleDB` och en container med namnet `Persons` med partitionsnyckeln `/id`. En container innehåller dokument. Använd de sex posterna från `PersonsData.json`, **inte** en datamängd för "Start with Sample" som kan variera mellan versioner, så att resultaten blir reproducerbara. Med **New Item**, klistrar du in ett objekt i taget och lägger till en unik sträng `id` (`"person-1"` till och med `"person-6"`), och sparar sedan. Klistra inte in den yttre JSON-arrayen som ett enda objekt. Om du använder ett gränssnitt för massuppladdning ska du kontrollera att det importerar sex separata dokument och skapar eller behåller unika sträng-ID:n.

![Utforska exempeldata i Cosmos DB Emulator](../../../../translated_images/sv/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Fråga dokumentdata med Cosmos DB Emulator

Du kan också fråga exempeldata genom att klicka på den nya knappen SQL Query, (den andra knappen från vänster,).

`SELECT * FROM c` som returnerar alla dokument i containern. Lägg till en where-sats och hitta alla som är yngre än 40.

`SELECT * FROM c where c.age < 40`

 ![Kör en SELECT-fråga på exempeldata i Cosmos DB Emulator för att hitta dokument där värdet i åldersfältet är mindre än 40](../../../../translated_images/sv/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Med de sex medföljande personerna returnerar frågan **fyra** dokument: Christophe, Prema, Arthur och Zoe. Den äldre skärmbilden visar ett annat exempel; resultatet ska motsvara de medföljande posterna.

#### JSON och dokument

JSON representerar objekt, arrayer och primitiva värden. Filen `PersonsData.json` innehåller de sex objekt som används ovan. Kontrollera att ID:n är unika strängar och att partitionsnyckeln är korrekt innan importen; ett JSON-svar är inte automatiskt ett giltigt databasobjekt.

Ett API:s JSON-svar kan behöva förberedas innan det blir ett databasobjekt: kontrollera dess struktur, identifierare, partitionsnyckel och reserverade fält. Det historiska exemplet nedan visar en tweet som hämtats från Microsofts Twitter-konto och lagrats som ett dokument.

```json
{
    "created_at": "2021-08-31T19:03:01.000Z",
    "id": "1432780985872142341",
    "text": "Blank slate. Like this tweet if you’ve ever painted in Microsoft Paint before. https://t.co/cFeEs8eOPK",
    "_rid": "dhAmAIUsA4oHAAAAAAAAAA==",
    "_self": "dbs/dhAmAA==/colls/dhAmAIUsA4o=/docs/dhAmAIUsA4oHAAAAAAAAAA==/",
    "_etag": "\"00000000-0000-0000-9f84-a0958ad901d7\"",
    "_attachments": "attachments/",
    "_ts": 1630537000
}
```

Fälten av intresse i det här dokumentet är: `created_at`, `id`och `text`.

Det här är en **historisk ögonblicksbild från Twitter från 2021**, inte en instruktion om att anropa dagens X/Twitter API. Inget API-konto behövs. Behåll strängvärdena för `id`, `text` och `created_at`när du importerar de medföljande tweet-objekten; utelämna Cosmos-genererade `_rid`, `_self`, `_etag`, `_attachments` och `_ts` fält. Emulatorn genererar sina egna metadata.

## 🚀 Utmaning


Använd de tio historiska posterna i `TwitterData.json` i en separat container:

1. Skapa en separat arbetskopia av JSON-filen. Behåll följande för varje objekt: `id`, `text` och `created_at`; ta bort de Cosmos-genererade fält som anges ovan.
1. Välj **New Container**, välj den befintliga `SampleDB` databasen och ge containern namnet `Tweets`.
1. Ange partitionsnyckeln `/id`. Kontrollera att du använder **den lokala emulatorn**, och inte ett Azure-konto som debiteras.
1. Öppna `Tweets` och använd **Upload Item** för att importera den rensade kopian. Om din emulatorvariant saknar massuppladdning använder du **New Item** för varje objekt.
1. Kör `SELECT * FROM c` och kontrollera att det finns **tio separata objekt**, med sina ursprungliga unika strängvärden för `id`. Spara inte den yttre arrayen som ett enda objekt.

Försök att köra några SELECT-frågor för att hitta dokument som innehåller Microsoft i textfältet. Tips: prova att använda nyckelordet [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Referensfråga: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Följ skiftläget som visas här: sex av de tio medföljande tweet-objekten innehåller `Microsoft`. Om emulatorn inte är tillgänglig kan du ändå granska JSON-filen och använda ett motsvarande Python-filter (`'Microsoft' in item['text']`) för att förstå data, men detta **validerar inte** körningen av Cosmos-frågan.

### Validering av körmiljön (valfri)

Underhållarens hjälpprogram [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) utför dessa importer och frågor mot en redan körande **NoSQL** slutpunkt. I emulatorläge skapar det en unikt namngiven valideringsdatabas, kontrollerar partitionsnycklar och dokumentrundturer och tar sedan bort endast den databasen. Det kontrollerar också att ett duplicerat objekt avvisas med HTTP 409 och en felaktig fråga med HTTP 400. Det installerar inte någon emulator, skapar inget Azure-konto och validerar inte Data Explorer-gränssnittet. `/id` Från lagringsplatsens rot installerar du de valfria beroendena i en isolerad miljö:

Innan du kör programmet anger du

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

privat via din miljö och ställer in `COSMOS_KEY` till emulatorns HTTPS-slutpunkt `COSMOS_ENDPOINT` standardvärdet är (. Följ de officiella anvisningarna för att importera certifikat; `https://localhost:8081/`)kan peka på en betrodd PEM-certifikatbunt. Inaktivera aldrig TLS-verifiering och checka aldrig in nycklar. Förväntade antal är `COSMOS_CA_BUNDLE` 6 personer, 4 under 40, 10 tweets och 6 skiftlägeskänsliga Microsoft-träffar **. Saknade beroenden eller konfiguration rapporteras som en blockerad kontroll, inte som godkänd.**. Missing dependencies or configuration report a blocked check, not a pass.

Molntestning är en separat, uttryckligen auktoriserad underhållarväg och använder **nyckellös Microsoft Entra-autentisering**, inte `COSMOS_KEY`dedikerat `dsbeg-validate-*` NoSQL-konto, en `dsbeg-validation-*` databas och tomma `Persons`/`Tweets` containrar med partitionsnyckeln `/id` via Azures hanterings-API:er. Entra-dataplanbehörigheter ersätter inte hanteringsbehörigheter för att skapa databaser och containrar. Använd [vägledningen om inbyggda Cosmos DB-dataplanroller](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control)och begränsa den inbyggda rollen Data Contributor till den dedikerade databasen.

När du har bekräftat den inloggade CLI-identiteten och prenumerationen anger du slutpunkten privat och kör:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

I det här läget importerar och frågar hjälpprogrammet bara efter data; det skapar eller tar inte bort den förberedda databasen. Resursägaren måste ta bort det dedikerade kontots/resursgrupp i en `finally` rutin för rensning och självständigt verifiera att den saknas, även om valideringen misslyckas. En lyckad API-rapport bekräftar inte att rensningen har utförts. Ge aldrig prenumerationsomfattande behörigheter för den här kontrollen.

Molntestning kan medföra kostnader, och resultatet bevisar inte att den lokala emulatorn eller dess användargränssnitt fungerar. Vanliga pull-förfrågningar får inte etablera molnresurser eller få Azure-autentiseringsuppgifter. De kan köra standardbibliotekets fixtur- och isoleringstester med `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Quiz efter föreläsningen](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Repetition och självstudier

- Det finns ytterligare formateringar och funktioner i det här kalkylbladet som den här lektionen inte tar upp. Microsoft har ett [stort bibliotek med dokumentation och videor](https://support.microsoft.com/excel) om Excel om du vill lära dig mer.

- Den här arkitekturdokumentationen beskriver egenskaperna hos olika typer av icke-relationella data: [Icke-relationella data och NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB är en molnbaserad icke-relationell databas som också kan lagra de olika NoSQL-typer som nämns i den här lektionen. Läs mer om dessa typer i den här [Microsoft Learn-modulen om Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Uppgift

[Sodavinster](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->