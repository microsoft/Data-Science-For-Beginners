# Werken met gegevens: niet-relationele gegevens

|![ Schetsnotitie door [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Werken met NoSQL-gegevens - _Schetsnotitie door [@nitya](https://twitter.com/nitya)_ |

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Gegevens zijn niet beperkt tot relationele databases. Deze les richt zich op niet-relationele gegevens en behandelt de basisbeginselen van spreadsheets en NoSQL.

## Leerdoelen en vereisten

Bouw voort op les 05 door werkmappen met tabellen te vergelijken met JSON-documenten, winst te berekenen met celverwijzingen en documentvelden te filteren. Voor de spreadsheetoefening heb je Excel of LibreOffice Calc nodig. De optionele lokale Cosmos DB-oefening heeft de onderstaande platformspecifieke vereisten en vereist geen Azure-abonnement.

## Spreadsheets

Spreadsheets zijn een vertrouwde manier om gegevens op te slaan en te verkennen zonder eerst een database in te richten. In deze les leer je de basiscomponenten, formules en functies ervan. De voorbeelden gebruiken Microsoft Excel; andere spreadsheettoepassingen bieden vaak vergelijkbare functies onder andere namen.

![Een lege Microsoft Excel-werkmap met twee werkbladen](../../../../translated_images/nl/parts-of-spreadsheet.120711c82aa18a45.webp)

Een spreadsheet is een bestand en is toegankelijk in het bestandssysteem van een computer, apparaat of cloudbestandssysteem. De software zelf kan browsergebaseerd zijn of een toepassing die op een computer moet worden geïnstalleerd of als app moet worden gedownload. In Excel worden deze bestanden ook aangeduid als **werkmappen** en deze terminologie wordt in de rest van deze les gebruikt.

Een werkmap bevat een of meer **werkbladen**, die elk met een tabblad worden aangeduid. Een werkblad bevat **cellen**, waarin waarden of formules staan. Een cel is het snijpunt van een rij en een kolom: kolommen hebben letterlabels en rijen nummerlabels. Bijvoorbeeld: `B3` is de cel in kolom B, rij 3. Kopcellen geven aan wat de waarden in een rij of kolom betekenen.

Om deze concepten te oefenen, gebruiken we het meegeleverde inventarisvoorbeeld, dat oorspronkelijk werd verspreid via [Microsoft Templates](https://templates.office.com/).

### Een inventaris beheren 

Het spreadsheetbestand met de naam "InventoryExample" is een opgemaakte spreadsheet met inventarisartikelen en bevat drie werkbladen met de tabbladen "Inventory List", "Inventory Pick List" en "Bin Lookup". Rij 4 van het werkblad Inventory List is de kopregel, die de betekenis van elke cel in de kolomkop beschrijft.

Open een kopie van `InventoryExample.xltm` in Excel met **macro's uitgeschakeld**. Voor de oefening met het lezen van formules is geen VBA nodig. Bekijk in LibreOffice Calc de formules, maar houd rekening met mogelijke opmaakverschillen; noch het laden van het bestand, noch het bekijken van een opgeslagen waarde bevestigt dat herberekening heeft plaatsgevonden.

![Een gemarkeerde formule uit een inventarisvoorbeeld in Microsoft Excel](../../../../translated_images/nl/formula-excel.ad1068c220892f5e.webp)

Soms is de waarde van een cel afhankelijk van de waarden in andere cellen. De spreadsheet Inventory List houdt de kosten bij van elk artikel in de inventaris, maar wat als we de totale waarde van de hele inventaris willen weten? [**Formules**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) voeren bewerkingen uit op celgegevens en worden in dit voorbeeld gebruikt om de inventariswaarde te berekenen. Deze spreadsheet gebruikte een formule in de kolom Inventory Value om de waarde van elk artikel te berekenen door de hoeveelheid onder de kop QTY te vermenigvuldigen met de kosten in de cellen onder de kop COST. Als je dubbelklikt op een cel of deze markeert, wordt de formule weergegeven. Je ziet dat formules beginnen met een gelijkteken, gevolgd door de berekening of bewerking. 

![Een gemarkeerde functie uit een inventarisvoorbeeld in Microsoft Excel](../../../../translated_images/nl/function-excel.be2ae4feddc10ca0.webp)

Gebruik Excel om de kolom Inventory Value op te tellen met de [**functie SUM**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Een functie is een berekening met een naam; de **argumenten** zijn de waarden of celbereiken die de functie gebruikt. Bijvoorbeeld: `=SUM(D5:D10)` telt de waarden in de cellen D5 tot en met D10 op. Bekijk in het inventarisvoorbeeld de formule in `B3` om te zien welke cellen met inventariswaarden aan het totaal bijdragen.

## NoSQL

NoSQL is een verzamelterm voor de verschillende manieren om niet-relationele gegevens op te slaan en kan worden opgevat als "non-SQL", "niet-relationeel" of "not only SQL". Deze typen databasesystemen kunnen worden ingedeeld in vier categorieën.

![Grafische weergave van een key-value-gegevensopslag met vier unieke numerieke sleutels die aan vier verschillende waarden zijn gekoppeld](../../../../translated_images/nl/kv-db.e8f2b75686bbdfcb.webp)
> Bron: [Michał Białecki Blog](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Key-value](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) databases koppelen unieke sleutels, die als unieke identificatie dienen, aan een waarde. Deze paren worden opgeslagen met behulp van een [hashtabel](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) met een geschikte hashfunctie.


![Grafische weergave van een graph-gegevensopslag met de relaties tussen mensen, hun interesses en locaties](../../../../translated_images/nl/graph-db.d13629152f79a9da.webp)
> Bron: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Graph](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) databases beschrijven relaties tussen gegevens en worden weergegeven als een verzameling knooppunten en kanten. Een knooppunt stelt een entiteit voor, iets dat in de echte wereld bestaat, zoals een student of bankafschrift. Kanten geven de relatie tussen twee entiteiten weer. Elk knooppunt en elke kant heeft eigenschappen die aanvullende informatie over de knooppunten en kanten verschaffen.

![Grafische weergave van een kolomgeoriënteerde gegevensopslag met een klantendatabase en twee kolomfamilies met de namen Identity en Contact Info](../../../../translated_images/nl/columnar-db.ffcfe73c3e9063a8.webp)

[Kolomgeoriënteerde](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) gegevensopslagen organiseren gegevens in kolommen en rijen, zoals bij een relationele gegevensstructuur, maar elke kolom is verdeeld in groepen die kolomfamilies worden genoemd. Alle gegevens binnen een kolomfamilie zijn aan elkaar verwant en kunnen als één geheel worden opgehaald en gewijzigd. 


### Documentgegevensopslag met Azure Cosmos DB 

[Documentgegevens](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) opslagen bouwen voort op het concept van een key-value-gegevensopslag en bestaan uit een reeks velden en objecten. In dit gedeelte verkennen we documentdatabases met de Cosmos DB-emulator. 

Azure Cosmos DB for NoSQL slaat JSON-documenten op en ondersteunt een SQL-achtige querytaal. `SELECT` en `WHERE` zal bekend voorkomen uit de [vorige les](../05-relational-databases/README.md), maar dit is niet hetzelfde SQL-dialect of relationele model. Zo werken joins in Cosmos DB binnen één item, niet tussen containers zoals relationele joins tussen tabellen. We gebruiken de lokale Cosmos DB Emulator om het importeren en opvragen van documenten te oefenen.

Een document is een verzameling velden en objectwaarden, waarbij de velden aangeven wat de objectwaarde voorstelt. Hieronder staat een voorbeeld van een document.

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

De velden in dit document die van belang zijn, zijn: `firstname`, `id`, en `age`. De overige velden met underscores zijn gegenereerd door Cosmos DB.

#### Gegevens verkennen met de Cosmos DB Emulator

Gebruik de **Azure Cosmos DB for NoSQL** emulator lokaal, niet een betaald Azure-account. De [officiële installatiehandleiding](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) biedt een Windows-installatieprogramma (64-bits Windows 10/11 of Windows Server 2019, installatie met beheerdersrechten, minimaal 2 GB RAM en 10 GB schijfruimte). Volg die handleiding om de emulator te starten en de lokale Data Explorer te openen. Installeer deze alleen op een computer waarop je toestemming hebt om certificaten en firewallregels te wijzigen.

Linux- en/macOS-gebruikers kunnen de [varianten en beperkingen van de emulator](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) en de [Linux-emulatordocumentatie](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux)raadplegen, in plaats van ervan uit te gaan dat de Windows-stappen ongewijzigd werken. Varianten verschillen in platform- en functieondersteuning. Volg de instructies voor het importeren van certificaten; schakel TLS-validatie niet uit. Deze broninstructies zijn in december 2026 gecontroleerd; de emulatorinterface is tijdens deze actualisering niet getest.

De Emulator opent een browservenster waarin je met de Explorer-weergave documenten kunt verkennen.

![De Explorer-weergave van de Cosmos DB Emulator](../../../../translated_images/nl/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Maak een lokale database met de naam `SampleDB` en een container met de naam `Persons` met als partitioneringssleutel `/id`. Een container bevat documenten. Gebruik de zes records uit `PersonsData.json`, **in plaats van** een dataset van “Start with Sample” die per versie kan verschillen. Gebruik **New Item**, om één object tegelijk te plakken en voeg een unieke tekenreeks toe `id` (`"person-1"` tot en met `"person-6"`), en sla het vervolgens op. Kopieer de buitenste JSON-array niet als één item. Als je een gebruikersinterface voor bulkupload gebruikt, controleer dan of deze zes afzonderlijke documenten importeert en unieke tekenreeks-ID's genereert of behoudt.

![Voorbeeldgegevens verkennen in de Cosmos DB Emulator](../../../../translated_images/nl/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Documentgegevens opvragen met de Cosmos DB Emulator

Je kunt de voorbeeldgegevens ook opvragen door op de nieuwe knop SQL Query te klikken (de tweede knop van links).

`SELECT * FROM c` geeft alle documenten in de container terug. Voeg een where-clausule toe om iedereen te vinden die jonger is dan 40.

`SELECT * FROM c where c.age < 40`

 ![Een SELECT-query uitvoeren op voorbeeldgegevens in de Cosmos DB Emulator om documenten te vinden met een leeftijdswaarde lager dan 40](../../../../translated_images/nl/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Met de zes meegeleverde personen geeft de query **vier** documenten terug: Christophe, Prema, Arthur en Zoe. De oudere schermafbeelding toont andere voorbeeldgegevens; jouw resultaat moet overeenkomen met de meegeleverde records.

#### JSON en documenten

JSON vertegenwoordigt objecten, arrays en primitieve waarden. Het `PersonsData.json` bestand bevat de zes hierboven gebruikte objecten. Controleer vóór het importeren of de ID's unieke tekenreeksen zijn en of de partitioneringssleutel aanwezig is; een JSON-antwoord is niet automatisch een geldig database-item.

Een JSON-antwoord van een API moet mogelijk worden aangepast voordat het een database-item wordt: controleer de structuur, identificatie, partitioneringssleutel en gereserveerde velden. Het historische voorbeeld hieronder is een tweet die is opgehaald van het Microsoft Twitter-account en als document is opgeslagen.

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

De velden in dit document die van belang zijn, zijn: `created_at`, `id`, en `text`.

Dit is een **historische Twitter-snapshot uit 2021**, en geen instructie om de huidige X/Twitter-API aan te roepen. Je hebt geen API-account nodig. Behoud bij het importeren van de meegeleverde tweetobjecten hun tekenreeks `id`, `text` en `created_at`; laat de door Cosmos gegenereerde `_rid`, `_self`, `_etag`, `_attachments` en `_ts` velden weg. De emulator genereert eigen metagegevens.

## 🚀 Uitdaging


Gebruik de tien historische records in `TwitterData.json` in een afzonderlijke container:

1. Maak een aparte werkkopie van het JSON-bestand. Behoud voor elk object `id`, `text` en `created_at`; verwijder de hierboven vermelde door Cosmos gegenereerde velden.
1. Selecteer **New Container**, kies de bestaande `SampleDB` database en geef de container de naam `Tweets`.
1. Stel de partitioneringssleutel in op `/id`. Controleer of je de **lokale emulator**, en niet een Azure-account waarvoor kosten in rekening worden gebracht gebruikt.
1. Open `Tweets` en gebruik **Upload Item** om je opgeschoonde kopie te importeren. Als jouw emulatoreditie geen bulkupload ondersteunt, gebruik je **New Item** voor elk object.
1. Voer `SELECT * FROM c` uit en controleer **tien afzonderlijke items**, elk met de oorspronkelijke unieke tekenreeks `id`. Sla de buitenste array niet op als één item.

Voer enkele select-query's uit om de documenten te vinden waarin de tekst Microsoft bevat. Hint: probeer het sleutelwoord [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Voorbeeldquery: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Gebruik precies dezelfde hoofdletters als hier: zes van de tien meegeleverde tweetobjecten bevatten `Microsoft`. Als de emulator niet beschikbaar is, kun je de JSON nog steeds bekijken en een overeenkomstig Python-filter toepassen (`'Microsoft' in item['text']`) om de gegevens te begrijpen, maar hiermee **valideer je de uitvoering van Cosmos-query's niet** .

### Optionele validatie tijdens uitvoering

Het hulpprogramma van de beheerder [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) voert deze imports en query's uit op een reeds actieve **NoSQL** eindpunt. In emulatormodus maakt het een uniek benoemde validatiedatabase aan, controleert het de `/id` partitioneringssleutels en documentrondreizen en verwijdert het daarna alleen die database. Het controleert ook of een dubbel item wordt geweigerd met HTTP 409 en een ongeldige query met HTTP 400. Het installeert geen emulator, maakt geen Azure-account aan en valideert de Data Explorer-interface niet.

Installeer vanuit de hoofdmap van de repository de optionele afhankelijkheden in een geïsoleerde omgeving:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Geef vóór het uitvoeren `COSMOS_KEY` vertrouwelijk op via je omgeving en stel `COSMOS_ENDPOINT` in op het HTTPS-eindpunt van je emulator (de standaardwaarde is `https://localhost:8081/`). Volg de officiële instructies voor het importeren van certificaten; `COSMOS_CA_BUNDLE` kan verwijzen naar een vertrouwde PEM-certificaatbundel. Schakel TLS-verificatie nooit uit en commit geen sleutels. De verwachte aantallen zijn **6 personen, 4 jonger dan 40, 10 tweets en 6 hoofdlettergevoelige overeenkomsten met Microsoft**. Ontbrekende afhankelijkheden of configuratie leiden tot een geblokkeerde controle, niet tot een geslaagde controle.

Cloudtesten is een afzonderlijk, expliciet geautoriseerd onderhouderspad en maakt gebruik van **sleutelvrije Microsoft Entra-verificatie**, niet `COSMOS_KEY`speciaal daarvoor bestemd `dsbeg-validate-*` NoSQL-account, een `dsbeg-validation-*` database en lege `Persons`/`Tweets` containers met partitiesleutel `/id` via de beheer-API's van Azure. Entra-machtigingen voor het gegevensvlak vervangen geen beheermachtigingen voor het aanmaken van databases en containers. Volg de richtlijnen voor de [native Cosmos DB-rol voor het gegevensvlak](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), en beperk de ingebouwde rol Inzender voor gegevens tot die specifieke database.

Nadat je de aangemelde CLI-identiteit en het abonnement hebt gecontroleerd, geef je het eindpunt privé op en voer je het volgende uit:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

In deze modus importeert en bevraagt de helper alleen gegevens; de vooraf ingerichte database wordt niet aangemaakt of verwijderd. De resource-eigenaar moet de toegewezen account/resourcegroep via een `finally` opruimingspad verwijderen en onafhankelijk controleren of deze niet meer aanwezig is, zelfs als de validatie mislukt. Een geslaagd API-rapport bevestigt niet dat het opruimen heeft plaatsgevonden. Verleen voor deze controle nooit machtigingen voor het volledige abonnement.

Cloudtesten kunnen kosten met zich meebrengen, en de resultaten bewijzen niet dat de lokale emulator of de gebruikersinterface werkt. Gewone pull-aanvragen mogen geen cloudresources inrichten en geen Azure-referenties ontvangen. Ze kunnen de fixture uit de standaardbibliotheek en de isolatietests uitvoeren met `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Quiz na het college](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Herhaling en zelfstudie

- Aan deze spreadsheet zijn extra opmaak en functies toegevoegd die niet in deze les aan bod komen. Microsoft heeft een [uitgebreide bibliotheek met documentatie en video's](https://support.microsoft.com/excel) over Excel als je meer wilt leren.

- Deze architectuurdocumentatie beschrijft de kenmerken van de verschillende soorten niet-relationele gegevens: [Niet-relationele gegevens en NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB is een cloudgebaseerde niet-relationele database waarin ook de verschillende NoSQL-typen uit deze les kunnen worden opgeslagen. Lees meer over deze typen in deze [Microsoft Learn-module over Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Opdracht

[Soda Profits](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->