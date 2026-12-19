# Arbejde med data: Ikke-relationelle data

|![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Arbejde med NoSQL-data – _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Data er ikke begrænset til relationelle databaser. Denne lektion fokuserer på ikke-relationelle data og gennemgår det grundlæggende om regneark og NoSQL.

## Læringsmål og forudsætninger

Byg videre på lektion 05 for at sammenligne regneark med tabeller med JSON-dokumenter, beregne fortjeneste ved hjælp af cellereferencer og filtrere dokumentfelter. Regnearksøvelsen kræver Excel eller LibreOffice Calc. Den valgfrie øvelse med en lokal Cosmos DB har platformsspecifikke krav nedenfor og kræver ikke et Azure-abonnement.

## Regneark

Regneark er en velkendt måde at gemme og udforske data på uden først at skulle konfigurere en database. I denne lektion lærer du om deres grundlæggende komponenter, formler og funktioner. Eksemplerne bruger Microsoft Excel; andre regnearksprogrammer tilbyder ofte lignende funktioner under andre navne.

![En tom Microsoft Excel-projektmappe med to regneark](../../../../translated_images/da/parts-of-spreadsheet.120711c82aa18a45.webp)

Et regneark er en fil, som er tilgængelig i en computers eller enheds filsystem eller i et skybaseret filsystem. Selve softwaren kan være browserbaseret eller et program, der skal installeres på en computer eller downloades som en app. I Excel kaldes disse filer også **projektmapper** og denne betegnelse bruges i resten af denne lektion.

En projektmappe indeholder et eller flere **regneark**, der hver identificeres med en fane. Et regneark indeholder **celler**, der indeholder værdier eller formler. En celle er skæringspunktet mellem en række og en kolonne: Kolonner har bogstavetiketter, og rækker har nummeretiketter. For eksempel er `B3` cellen i kolonne B, række 3. Overskriftsceller beskriver betydningen af værdierne i en række eller kolonne.

For at øve disse begreber bruger vi det medfølgende lagereeksempel, der oprindeligt blev distribueret via [Microsoft-skabeloner](https://templates.office.com/).

### Lagerstyring 

Regnearksfilen med navnet "InventoryExample" er et formateret regneark over varer på lageret og indeholder tre regneark, hvis faner hedder "Inventory List", "Inventory Pick List" og "Bin Lookup". Række 4 i regnearket Inventory List er overskriften, som beskriver værdien af hver celle i overskriftskolonnen.

Åbn en kopi af `InventoryExample.xltm` i Excel med **makroer deaktiveret**. Formellæsningsøvelsen kræver ikke VBA. I LibreOffice Calc kan du undersøge formlerne, men forvent nogle formateringsforskelle; hverken indlæsning af filen eller visning af en cachelagret værdi bekræfter, at beregningen er udført igen.

![En fremhævet formel fra et lagereeksempel i Microsoft Excel](../../../../translated_images/da/formula-excel.ad1068c220892f5e.webp)

Nogle cellers værdi afhænger af værdierne i andre celler. Regnearket Inventory List holder styr på prisen på hver vare på lageret, men hvad nu, hvis vi vil vide den samlede værdi af alle varerne på lageret? [**Formler**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) udfører handlinger på celledata og bruges i dette eksempel til at beregne lagerets værdi. Dette regneark brugte en formel i kolonnen Inventory Value til at beregne værdien af hver vare ved at gange mængden under overskriften QTY med prisen i cellerne under overskriften COST. Hvis du dobbeltklikker på eller fremhæver en celle, vises formlen. Du vil bemærke, at formler begynder med et lighedstegn efterfulgt af beregningen eller handlingen. 

![En fremhævet funktion fra et lagereeksempel i Microsoft Excel](../../../../translated_images/da/function-excel.be2ae4feddc10ca0.webp)

Brug Excels [**SUM-funktion**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). En funktion er en navngiven beregning; dens **argumenter** er de værdier eller celleområder, den bruger. For eksempel `=SUM(D5:D10)` lægger værdierne i cellerne D5 til D10 sammen. I lagereeksemplet kan du undersøge formlen i `B3` for at se, hvilke lagerceller med værdier der indgår i summen.

## NoSQL

NoSQL er en fællesbetegnelse for forskellige måder at lagre ikke-relationelle data på og kan fortolkes som "ikke-SQL", "ikke-relationel" eller "ikke kun SQL". Disse typer databasesystemer kan kategoriseres i fire typer.

![Grafisk fremstilling af et nøgleværdidatalager med fire unikke numeriske nøgler, der er knyttet til fire forskellige værdier](../../../../translated_images/da/kv-db.e8f2b75686bbdfcb.webp)
> Kilde: [Michał Białeckis blog](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Nøgle-værdi](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) databaser knytter unikke nøgler, som er entydige identifikatorer, til værdier. Disse par lagres ved hjælp af en [hash-tabel](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) med en passende hashfunktion.


![Grafisk fremstilling af et grafdatalager, der viser relationerne mellem personer, deres interesser og steder](../../../../translated_images/da/graph-db.d13629152f79a9da.webp)
> Kilde: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Graf](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) databaser beskriver relationer i data og repræsenteres som en samling af knuder og kanter. En knude repræsenterer en enhed, noget der findes i den virkelige verden, f.eks. en studerende eller et kontoudtog. Kanter repræsenterer relationen mellem to enheder. Hver knude og kant har egenskaber, der giver yderligere oplysninger om knuden eller kanten.

![Grafisk fremstilling af et kolonnedatalager med en kundedatabase med to kolonnefamilier med navnene Identity og Contact Info](../../../../translated_images/da/columnar-db.ffcfe73c3e9063a8.webp)

[Kolonnebaserede](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) datalagre organiserer data i kolonner og rækker som en relationel datastruktur, men hver kolonne er opdelt i grupper kaldet kolonnefamilier, hvor alle data under én kolonne er relaterede og kan hentes og ændres som en enhed. 


### Dokumentdatalagre med Azure Cosmos DB 

[Dokumentbaserede](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) datalagre bygger videre på begrebet nøgleværdidatalagre og består af en række felter og objekter. I dette afsnit udforskes dokumentdatabaser med Cosmos DB-emulatoren. 

Azure Cosmos DB for NoSQL lagrer JSON-dokumenter og understøtter et SQL-lignende forespørgselssprog. `SELECT` og `WHERE` vil være velkendt fra [den forrige lektion](../05-relational-databases/README.md), men dette er ikke den samme SQL-dialekt eller relationelle model. Cosmos DB-joins foregår f.eks. inden for et element, ikke mellem containere, sådan som relationelle joins foregår mellem tabeller. Vi bruger den lokale Cosmos DB Emulator til at øve import af dokumenter og forespørgsler.

Et dokument er en samling felter og objektværdier, hvor felterne beskriver, hvad objektværdien repræsenterer. Nedenfor er et eksempel på et dokument.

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

Felterne af interesse i dette dokument er: `firstname`, `id`, og `age`. Resten af felterne med understregninger blev genereret af Cosmos DB.

#### Udforsk data med Cosmos DB Emulator

Brug **Azure Cosmos DB for NoSQL** emulatoren lokalt, ikke en Azure-konto med betaling. Den [officielle installationsvejledning](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) indeholder et installationsprogram til Windows (64-bit Windows 10/11 eller Windows Server 2019, installation med administratorrettigheder, mindst 2 GB RAM og 10 GB diskplads). Følg vejledningen for at starte emulatoren og åbne dens lokale Data Explorer. Installer den kun på en maskine, hvor du har tilladelse til at ændre certifikater og firewallregler.

Linux- og/macOS-brugere bør gennemgå [emulatorvarianterne og deres begrænsninger](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) samt [dokumentationen til Linux-emulatoren](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), i stedet for at antage, at Windows-trinnene fungerer uændret. Varianterne adskiller sig med hensyn til platform og understøttede funktioner. Følg vejledningen til import af certifikater; deaktiver ikke TLS-validering. Disse kildeinstruktioner blev gennemgået i december 2026; emulatorens brugergrænseflade blev ikke afprøvet under denne opdatering.

Emulatoren åbner et browservindue, hvor Explorer-visningen giver dig mulighed for at udforske dokumenter.

![Explorer-visningen i Cosmos DB Emulator](../../../../translated_images/da/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Opret en lokal database med navnet `SampleDB` og en container med navnet `Persons` med partitionsnøglen `/id`. En container indeholder dokumenter. Brug de seks poster fra `PersonsData.json`, **i stedet for** et datasæt fra “Start with Sample”, hvis indhold afhænger af versionen. Med **New Item**, skal du indsætte ét objekt ad gangen og tilføje en unik streng `id` (`"person-1"` til og med `"person-6"`), og derefter gemme. Kopiér ikke den ydre JSON-array ind som ét enkelt element. Hvis du bruger en brugergrænseflade til masseoverførsel, skal du kontrollere, at den importerer seks separate dokumenter og genererer eller bevarer entydige streng-id'er.

![Udforskning af eksempeldata i Cosmos DB Emulator](../../../../translated_images/da/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Forespørgsler til dokumentdata med Cosmos DB Emulator

Vi kan også forespørge på eksempeldataene ved at klikke på den nye SQL Query-knap (den anden knap fra venstre).

`SELECT * FROM c` returnerer alle dokumenterne i containeren. Lad os tilføje en where-sætning og finde alle, der er yngre end 40.

`SELECT * FROM c where c.age < 40`

 ![Kørsel af en SELECT-forespørgsel på eksempeldata i Cosmos DB Emulator for at finde dokumenter med en age-feltværdi under 40](../../../../translated_images/da/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Med de seks medfølgende personer returnerer forespørgslen **fire** dokumenter: Christophe, Prema, Arthur og Zoe. Det ældre skærmbillede viser et andet eksempel; resultatet bør svare til de medfølgende poster.

#### JSON og dokumenter

JSON repræsenterer objekter, arrays og primitive værdier. Filen `PersonsData.json` indeholder de seks objekter, der blev brugt ovenfor. Bekræft entydige streng-id'er og partitionsnøglen før import; et JSON-svar er ikke automatisk et gyldigt databaseelement.

Et API's JSON-svar skal muligvis klargøres, før det bliver til et databaseelement: Kontrollér dets struktur, identifikator, partitionsnøgle og reserverede felter. Det historiske eksempel nedenfor repræsenterer et tweet hentet fra Microsofts Twitter-konto og gemt som et dokument.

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

Felterne af interesse i dette dokument er: `created_at`, `id`, og `text`.

Dette er et **historisk Twitter-snapshot fra 2021**, ikke en instruktion om at kalde det aktuelle X/Twitter API. Der kræves ingen API-konto. Når du importerer de medfølgende tweet-objekter, skal du bevare deres streng `id`, `text` og `created_at`; udelad Cosmos-genererede felter `_rid`, `_self`, `_etag`, `_attachments` og `_ts` . Emulatoren genererer sine egne metadata.

## 🚀 Udfordring


Brug de ti historiske poster i `TwitterData.json` i en separat container:

1. Lav en separat arbejdskopi af JSON-filen. Behold for hvert objekt `id`, `text` og `created_at`; fjern de ovenfor anførte Cosmos-genererede felter.
1. Vælg **New Container**, vælg den eksisterende `SampleDB` database, og giv containeren navnet `Tweets`.
1. Angiv partitionsnøglen som `/id`. Bekræft, at du bruger den **lokale emulator**, og ikke en Azure-konto, der faktureres.
1. Åbn `Tweets` og brug **Upload Item** til at importere din rensede kopi. Hvis din emulatorvariant ikke understøtter masseoverførsel, skal du bruge **New Item** for hvert objekt.
1. Kør `SELECT * FROM c` og kontrollér, at der er **ti separate elementer**, med hver sin oprindelige, entydige streng `id`. Gem ikke den ydre array som ét element.

Prøv at køre et par select-forespørgsler for at finde dokumenterne, der har Microsoft i tekstfeltet. Tip: Prøv at bruge nøgleordet [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Referenceforespørgsel: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Brug samme store og små bogstaver som vist her: Seks af de ti medfølgende tweet-objekter indeholder `Microsoft`. Hvis emulatoren ikke er tilgængelig, kan du stadig undersøge JSON-filen og anvende et tilsvarende Python-filter (`'Microsoft' in item['text']`) for at forstå dataene, men dette **validerer ikke** kørsel af Cosmos-forespørgsler.

### Valgfri kørselstidsvalidering

Vedligeholderens hjælpeværktøj [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) udfører disse importer og forespørgsler mod et allerede kørende **NoSQL** slutpunkt. I emulator-tilstand opretter det en valideringsdatabase med et unikt navn, kontrollerer `/id` partitionsnøglerne og dokumenternes rundrejse og sletter derefter kun den database. Det kontrollerer også, at et dubleret element afvises med HTTP 409, og at en ugyldig forespørgsel afvises med HTTP 400. Det installerer ikke en emulator, opretter ikke en Azure-konto og validerer ikke Data Explorer-brugergrænsefladen.

Installér de valgfrie afhængigheder i et isoleret miljø fra roden af repository'et:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Angiv `COSMOS_KEY` privat via dit miljø, og indstil `COSMOS_ENDPOINT` til din emulators HTTPS-slutpunkt (standardværdien er `https://localhost:8081/`). Følg de officielle instruktioner til import af certifikater; `COSMOS_CA_BUNDLE` kan pege på en betroet PEM-certifikatpakke. Deaktiver aldrig TLS-verificering, og commit aldrig nøgler. De forventede antal er **6 personer, 4 under 40, 10 tweets og 6 Microsoft-match med forskel på store og små bogstaver**. Manglende afhængigheder eller konfiguration rapporteres som en blokeret kontrol, ikke som bestået.

Test af cloud er en separat, udtrykkeligt godkendt vej for vedligeholdere og bruger **nøglefri Microsoft Entra-godkendelse**, ikke `COSMOS_KEY`dedikeret `dsbeg-validate-*` NoSQL-konto, en `dsbeg-validation-*` database og tomme `Persons`/`Tweets` containere med partitionsnøgle `/id` via Azures administrations-API'er. Entra-tilladelser til dataplanet erstatter ikke administrationstilladelser til oprettelse af databaser og containere. Brug vejledningen til [den oprindelige Cosmos DB-dataplanrolle](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), og begræns den indbyggede rolle Data Contributor til den dedikerede database.

Når du har bekræftet identiteten for den CLI, du er logget ind med, og abonnementet, skal du angive slutpunktet privat og køre:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

I denne tilstand importerer og forespørger hjælperen kun data; den opretter eller sletter ikke den forberedte database. Ressourceejeren skal slette den dedikerede konto/ressourcegruppe i en `finally` oprydningsprocedure og uafhængigt bekræfte, at den ikke længere findes, også hvis valideringen mislykkes. En vellykket API-rapport bekræfter ikke, at oprydningen er udført. Giv aldrig tilladelser på abonnementsniveau til denne kontrol.

Test i cloud kan medføre omkostninger, og resultatet er ikke et bevis på, at den lokale emulator eller dens brugergrænseflade fungerer. Almindelige pull requests må ikke klargøre cloudressourcer eller få Azure-legitimationsoplysninger. De kan køre standardbibliotekets fixture- og isolationstests med `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Quiz efter forelæsningen](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Gennemgang og selvstudium

- Der er tilføjet nogle ekstra formateringer og funktioner i dette regneark, som denne lektion ikke dækker. Microsoft har et [stort bibliotek med dokumentation og videoer](https://support.microsoft.com/excel) om Excel, hvis du er interesseret i at lære mere.

- Denne arkitekturdokumentation beskriver egenskaberne ved de forskellige typer ikke-relationelle data: [Ikke-relationelle data og NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB er en cloudbaseret ikke-relationel database, der også kan gemme de forskellige NoSQL-typer, der er nævnt i denne lektion. Få mere at vide om disse typer i dette [Microsoft Learn-modul om Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Opgave

[Sodavandsoverskud](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->