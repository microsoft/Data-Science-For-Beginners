# How to Work with Data: Non-Relational Data

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/pcm/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|How to Work with NoSQL Data - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

## [Pre-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Data no dey only for relational databases. Dis lesson go talk about non-relational data and e go cover di basics of spreadsheets and NoSQL.

## Wetin you go learn and wetin you need sabi before you start

Use lesson 05 as starting point to compare tabular workbooks with JSON documents, calculate profit with cell references, and filter document fields. The spreadsheet exercise need Excel or LibreOffice Calc. The optional local Cosmos DB exercise get platform-specific requirements down below, and e no need Azure subscription.

## Spreadsheets

Spreadsheet na familiar way to store and explore data without first setting up database. For dis lesson, you go learn di basic parts, formulas and functions. Di examples use Microsoft Excel; other spreadsheet apps dey often get similar features wey dem fit call different names.

![An empty Microsoft Excel workbook with two worksheets](../../../../translated_images/pcm/parts-of-spreadsheet.120711c82aa18a45.webp)

Spreadsheet na file wey you fit access for di file system of computer, device, or cloud-based file system. Di software fit dey browser-based or na app wey you go install for computer or download as app. For Excel, dem dey call dis files **workbooks** and na dis name we go dey use for di rest of di lesson.

One workbook get one or more **worksheet dem**, each one get tab wey show am. Worksheet get **cell dem**, wey dey hold values or formulas. Cell na where row and column meet: columns get letter labels and rows get number labels. For example, `B3` na cell for column B, row 3. Header cell dem dey explain wetin di values for one row or column mean.

To practice these concepts, we go use the inventory example wey come bundled, wey dem first distribute through [Microsoft Templates](https://templates.office.com/).

### How to Manage Inventory

Di spreadsheet file wey dem call "InventoryExample" na formatted spreadsheet of items wey dey inside inventory. E get three worksheets, and di tabs na "Inventory List", "Inventory Pick List" and "Bin Lookup". Row 4 for di Inventory List worksheet na di header, wey dey explain di value of each cell for di header column.

Open one copy of `InventoryExample.xltm` for Excel wit **macros wey dem disable**. This exercise wey dey about reading formulas no need VBA. For LibreOffice Calc, check the formulas, but expect say some formatting go different; no be loading the file or viewing one cached value go confirm say recalculation don happen.

![A highlighted formula from an example inventory list in Microsoft Excel](../../../../translated_images/pcm/formula-excel.ad1068c220892f5e.webp)

Sometimes, di value wey dey inside one cell dey depend on di values wey dey other cells to calculate am. Di Inventory List spreadsheet dey track di cost of every item for di inventory, but wetin if we wan know di value of everything wey dey di inventory? [**Formulas**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) dey perform actions on cell data and e dey calculate di cost of di inventory for dis example. Dis spreadsheet use formula for di Inventory Value column to calculate di value of each item by multiplying di quantity under di QTY header and di cost under di COST header. If you double-click or highlight di cell, you go see di formula. You go notice say formulas dey start with equals sign, followed by di calculation or operation.

![A highlighted function from an example inventory list in Microsoft Excel](../../../../translated_images/pcm/function-excel.be2ae4feddc10ca0.webp)

To add up di Inventory Value column, use Excel wey get [**SUM function**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Function na calculation wey get name; im **inputs** na di values or cell ranges wey e dey use. For example, `=SUM(D5:D10)` dey add up di values for cells D5 reach D10. For di inventory example, check di formula wey dey inside `B3` make you see which inventory-value cells dey contribute to im total.

## NoSQL

NoSQL na general name for di different ways wey people dey store non-relational data. E fit mean "non-SQL", "non-relational" or "not only SQL". Dis type of database systems dey divide into 4 types.

![Graphical representation of a key-value data store showing 4 unique numerical keys that are associated with 4 various values](../../../../translated_images/pcm/kv-db.e8f2b75686bbdfcb.webp)
> Source from [Michał Białecki Blog](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Key-value](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) databases dey pair unique keys, wey be di identifier wey dey connect with value. Dem dey store dis pairs with [hash table](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) wey get correct hashing function.


![Graphical representation of a graph data store showing the relationships between people, their interests and locations](../../../../translated_images/pcm/graph-db.d13629152f79a9da.webp)
> Source from [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Graph](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) databases dey explain relationships for data and dem dey show am as collection of nodes and edges. Node dey represent entity, like student or bank statement. Edges dey show di relationship between two entities. Each node and edge get properties wey dey give more information about di node and edges.

![Graphical representation of a columnar data store showing a customer database with two column families named Identity and Contact Info](../../../../translated_images/pcm/columnar-db.ffcfe73c3e9063a8.webp)

[Columnar](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) data stores dey arrange data into columns and rows like relational data structure, but each column dey divide into groups wey dem dey call column family. All di data under one column dey related and you fit retrieve or change am as one unit.


### Document Data Stores with di Azure Cosmos DB

[Document](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) data stores dey build on di idea of key-value data store and e dey made up of fields and objects. Dis section go show document databases with di Cosmos DB emulator.

Azure Cosmos DB for NoSQL dey store JSON documents and e dey support query language wey resemble SQL. `SELECT` and `WHERE` go look familiar from the [lesson wey happen before](../05-relational-databases/README.md), but this no be the same SQL dialect or relational model. For example, Cosmos DB joins dey work inside one item, no be between containers like relational joins dey work between tables. We go use the local Cosmos DB Emulator practice how to import documents and run queries.

Document na collection of fields and object values, and di fields dey explain wetin di object value mean. Below na example of document.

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

Di fields wey dey important for dis document na: `firstname`, `id`, and `age`. Di rest of di fields wey get underscores na Cosmos DB generate dem.

#### How to Check Data with di Cosmos DB Emulator

Use di **Azure Cosmos DB for NoSQL** emulator for local use, no be paid Azure account. Di [official setup guide](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) get one Windows installer (64-bit Windows 10/11 or Windows Server 2019, installation wey need admin rights, at least 2 GB RAM and 10 GB disk). Follow dat guide to start di emulator and open im local Data Explorer. Install am only for machine wey you get permission to change certificates and firewall rules.

Linux/People wey dey use macOS suppose check [different emulator types and wetin dem no fit do](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) and di [Linux emulator guide](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), instead of just assuming say the Windows steps go work as dem be. The variants dey differ for platform and feature support. Follow the guide for importing certificates; no disable TLS validation. Dem review these source instructions for December 2026; dem no test the emulator UI during this refresh.

Di Emulator go open browser window, and di Explorer view go allow you check documents.

![The Explorer view of the Cosmos DB Emulator](../../../../translated_images/pcm/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Make local database wey dem call `SampleDB` and container wey dem call `Persons` wey get partition key `/id`. Container dey hold documents. To make results come out the same every time, use the six records from `PersonsData.json`, **no be** one version-dependent “Start with Sample” dataset. Use **New Item**, paste one object each time and add one unique string `id` (`"person-1"` titi `"person-6"`), then save am. No copy the outer JSON array enter one item. If you dey use bulk upload UI, check say e import six separate documents and e generate or keep unique string IDs.

![Exploring sample data in the Cosmos DB Emulator](../../../../translated_images/pcm/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### How to Query Document Data with di Cosmos DB Emulator

You fit query di sample data by clicking di new SQL Query button (second button from di left).

`SELECT * FROM c` go show all di documents wey dey inside di container. Make we add where clause to find everybody wey dey younger than 40.

`SELECT * FROM c where c.age < 40`

 ![Running a SELECT query on sample data in the Cosmos DB Emulator to find documents that have an age field value that is less than 40](../../../../translated_images/pcm/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Wit di six people wey come bundled, di query dey return **four** documents: Christophe, Prema, Arthur and Zoe. Di old screenshot show another sample; your result suppose follow di bundled records.

#### JSON and Documents

JSON dey represent objects, arrays and primitive values. Di `PersonsData.json` file get the six objects wey dem use above. Confirm say string IDs dey unique and say the partition key dey correct before you import; JSON response no automatically mean say na valid database item.

API JSON response fit need make ready before e turn database item: check e shape, identifier, partition key and reserved fields. The old example wey dey below show one tweet wey dem retrieve from Microsoft Twitter account and store as document.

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

Di fields wey dey important for dis document na: `created_at`, `id`, and `text`.

Dis na wan **historical Twitter snapshot for 2021**, no be instruction make you call X wey dey today/Twitter API. You no need API account. When you dey import the tweet objects dem supply, keep their string `id`, `text` and `created_at`; no include wetin Cosmos generate `_rid`, `_self`, `_etag`, `_attachments` and `_ts` fields. Emulator dey generate im own metadata.

## 🚀 Challenge


Use di ten historical records inside `TwitterData.json` inside one separate container:

1. Make one separate working copy of the JSON file. For every object, keep `id`, `text` and `created_at`; remove the Cosmos-generated fields wey dem list above.
1. Select **New Container**, choose the existing `SampleDB` database, then name the container `Tweets`.
1. Set the partition key to `/id`. Make sure say you dey use the **local emulator**, no be an Azure account wey dem dey charge.
1. Open `Tweets` and use **Upload Item** to import your cleaned copy. If your emulator version no get bulk upload, use **New Item** for every object.
1. Run `SELECT * FROM c` and verify **ten separate items**, each one with im original unique string `id`. No save the outer array as one item.

Try run some select queries to find di documents wey get Microsoft for di text field. Hint: try use di [LIKE keyword](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Query wey dem fit use as reference: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Make e match case wey dem show here: six of the ten tweet objects wey dem provide get `Microsoft`. If emulator no dey available, you fit still check the JSON and use equivalent Python filter (`'Microsoft' in item['text']`) to understand the data, but dis **no dey validate** Cosmos query execution.

### Validation wey dem fit do during runtime, but e no compulsory

Di helper wey maintainer dey use [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) e dey do dis imports and queries against one wey don dey run **NoSQL** endpoint. For emulator mode, e dey create validation database wey get unique name, check di `/id` partition keys and document round trips, then e dey delete only dat database. E still dey check say dem dey reject duplicate item wit HTTP 409 and malformed query wit HTTP 400. E no dey install emulator, set up Azure account, or validate di Data Explorer UI.

From di repository root, install di optional dependencies inside one isolated environment:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Before you run am, provide `COSMOS_KEY` am privately through your environment and set `COSMOS_ENDPOINT` to your emulator's HTTPS endpoint (the default na `https://localhost:8081/`). Follow the official certificate-import instructions; `COSMOS_CA_BUNDLE` fit point to one trusted PEM certificate bundle. No ever disable TLS verification or commit keys. The expected counts na **6 people, 4 wey dey under 40, 10 tweets and 6 Microsoft matches wey dey mind uppercase and lowercase**. If dependencies or configuration dey miss, report say the check dey blocked, no be say e pass.

Testing for cloud na separate maintainer path wey get clear authorization, and e dey use **keyless Microsoft Entra authentication**, no be `COSMOS_KEY`. Maintainer wey get authorization gats first prepare one special `dsbeg-validate-*` NoSQL account, one `dsbeg-validation-*` database, and empty `Persons`/`Tweets` containers wey get partition key `/id` through Azure management APIs. Entra data-plane permissions no replace management permissions to create databases and containers. Use the [guide for native Cosmos DB data-plane roles](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), make sure say the built-in Data Contributor role only apply to that special database.

After you don confirm the signed-in CLI identity and subscription, provide the endpoint privately and run:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

For dis mode, di helper na only to import and query data; e no dey create or delete di prepared database. Di owner of di resource must delete di dedicated account/resource group for one `finally` cleanup path and independently check say e don disappear, even if validation fail. Successful API report no prove say cleanup don happen. No ever give subscription-wide permissions for dis check.

Cloud testing fit bring charges, and result wey e give no be proof say local emulator or im UI dey work. Normal pull requests no suppose provision cloud resources or receive Azure credentials. Dem fit run standard-library fixture and isolation tests wit `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Review & Self Study

- Some extra formatting and features dey for dis spreadsheet wey dis lesson no cover. Microsoft get [big library of documentation and videos](https://support.microsoft.com/excel) on Excel if you wan learn more.

- Dis architectural documentation dey explain di characteristics of di different types of non-relational data: [Non-relational Data and NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB na cloud-based non-relational database wey fit store di different NoSQL types wey dis lesson mention. Learn more about dis types for dis [Cosmos DB Microsoft Learn Module](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Assignment

[Soda Profits](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->