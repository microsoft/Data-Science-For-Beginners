# Working with Data: Non-Relationall Data

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/en/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Working with NoSQL Data - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

## [Pre-Lecture Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Data is not limited to relational databases. This lesson focuses on non-relational data and will cover the basics of spreadsheets and NoSQL.

## Learning objectives and prerequisites

Build on lesson 05 to compare tabular workbooks with JSON documents, calculate profit using cell references, and filter document fields. The spreadsheet exercise needs Excel or LibreOffice Calc. The optional local Cosmos DB exercise has platform-specific requirements below and does not require an Azure subscription.

## Spreadsheets

Spreadsheets are a familiar way to store and explore data without first setting up a database. In this lesson you'll learn their basic components, formulas and functions. The examples use Microsoft Excel; other spreadsheet applications often offer similar features under different names.

![An empty Microsoft Excel workbook with two worksheets](../../../../translated_images/en/parts-of-spreadsheet.120711c82aa18a45.webp)

A spreadsheet is a file and will be accessible in the file system of a computer, device, or cloud based file system. The software itself may be browser based or an application that must be installed on a computer or downloaded as an app. In Excel these files are also defined as **workbooks** and this terminology will be used the remainder of this lesson.

A workbook contains one or more **worksheets**, each identified by a tab. A worksheet contains **cells**, which hold values or formulas. A cell is the intersection of a row and a column: columns have letter labels and rows have number labels. For example, `B3` is the cell in column B, row 3. Header cells describe what the values in a row or column mean.

To practice these concepts, we'll use the bundled inventory example, originally distributed through [Microsoft Templates](https://templates.office.com/).

### Managing an Inventory 

The spreadsheet file named "InventoryExample" is a formatted spreadsheet of items within an inventory that contains three worksheets, where the tabs are labeled "Inventory List", "Inventory Pick List" and "Bin Lookup". Row 4 of the Inventory List worksheet is the header, which describes the value of each cell in the header column.

Open a copy of `InventoryExample.xltm` in Excel with **macros disabled**. The formula-reading exercise needs no VBA. In LibreOffice Calc, inspect the formulas but expect some formatting differences; neither loading the file nor viewing a cached value verifies recalculation.

![A highlighted formula from an example inventory list in Microsoft Excel](../../../../translated_images/en/formula-excel.ad1068c220892f5e.webp)

There are instances where a cell is dependent on the values of other cells to generate its value. The Inventory List spreadsheet keeps track of the cost of every item in its inventory, but what if we need to know the value of everything in the inventory? [**Formulas**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) perform actions on cell data and is used to calculate the cost of the inventory in this example. This spreadsheet used a formula in the Inventory Value column to calculate the value of each item by multiplying the quantity under the QTY header and its costs by the cells under the COST header. Double clicking or highlighting a cell will show the formula. You'll notice that formulas start with an equals sign, followed by the calculation or operation. 

![A highlighted function from an example inventory list in Microsoft Excel](../../../../translated_images/en/function-excel.be2ae4feddc10ca0.webp)

To total the Inventory Value column, use Excel's [**SUM function**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). A function is a named calculation; its **arguments** are the values or cell ranges it uses. For example, `=SUM(D5:D10)` adds the values in cells D5 through D10. In the inventory example, inspect the formula in `B3` to see which inventory-value cells contribute to its total.

## NoSQL

NoSQL is an umbrella term for the different ways to store non-relational data and can be interpreted as "non-SQL", "non-relational" or  "not only SQL". These type of database systems can be categorized into 4 types.

![Graphical representation of a key-value data store showing 4 unique numerical keys that are associated with 4 various values](../../../../translated_images/en/kv-db.e8f2b75686bbdfcb.webp)
> Source from [Michał Białecki Blog](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Key-value](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) databases pair unique keys, which are a unique identifier associated with a value. These pairs are stored using a [hash table](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) with an appropriate hashing function.


![Graphical representation of a graph data store showing the relationships between people, their interests and locations](../../../../translated_images/en/graph-db.d13629152f79a9da.webp)
> Source from [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Graph](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) databases describe relationships in data and are represented as a collection of nodes and edges. A node represents an entity, something that exists in the real world such as a student or bank statement. Edges represent the relationship between two entities  Each node and edge have properties that provides additional information about each node and edges.

![Graphical representation of a columnar data store showing a customer database with two column families named Identity and Contact Info](../../../../translated_images/en/columnar-db.ffcfe73c3e9063a8.webp)

[Columnar](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) data stores organizes data into columns and rows like a relational data structure but each column is divided into groups called a column family, where all the data under one column is related and can be retrieved and changed in one unit. 


### Document Data Stores with the Azure Cosmos DB 

[Document](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) data stores build on the concept of a key-value data store and is made up of a series of fields and objects. This section will explore document databases with the Cosmos DB emulator. 

Azure Cosmos DB for NoSQL stores JSON documents and supports a SQL-like query language. `SELECT` and `WHERE` will look familiar from the [previous lesson](../05-relational-databases/README.md), but this is not the same SQL dialect or relational model. For example, Cosmos DB joins operate within an item, not between containers as relational joins do between tables. We'll use the local Cosmos DB Emulator to practice document imports and queries.

A document is a collection of fields and object values, where the fields describe what the object value represents. Below is an example of a document.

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

The fields of interest in this document are: `firstname`, `id`, and `age`. The rest of the fields with the underscores were generated by Cosmos DB.

#### Exploring Data with the Cosmos DB Emulator

Use the **Azure Cosmos DB for NoSQL** emulator locally, not a paid Azure account. The [official setup guide](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) provides a Windows installer (64-bit Windows 10/11 or Windows Server 2019, administrative installation, at least 2 GB RAM and 10 GB disk). Follow that guide to start the emulator and open its local Data Explorer. Only install it on a machine where you have permission to change certificates and firewall rules.

Linux/macOS users should review the [emulator variants and limitations](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) and the [Linux emulator documentation](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), rather than assuming the Windows steps work unchanged. Variants differ in platform and feature support. Follow certificate-import guidance; do not disable TLS validation. These source instructions were reviewed in December 2026; the emulator UI was not exercised during this refresh.

The Emulator launches a browser window, where the Explorer view allows you to explore documents.

![The Explorer view of the Cosmos DB Emulator](../../../../translated_images/en/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Create a local database named `SampleDB` and a container named `Persons` with partition key `/id`. A container holds documents. To make results reproducible, use the six records from `PersonsData.json`, **not** a version-dependent “Start with Sample” dataset. With **New Item**, paste one object at a time and add a unique string `id` (`"person-1"` through `"person-6"`), then save. Do not copy the outer JSON array into a single item. If using a bulk upload UI, verify it imports six separate documents and generates or retains unique string IDs.

![Exploring sample data in the Cosmos DB Emulator](../../../../translated_images/en/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Querying Document Data with the Cosmos DB Emulator

We can also query the sample data by clicking on the new SQL Query button (second button from the left).

`SELECT * FROM c` returns all the documents in the container. Let's add a where clause and find everyone younger than 40.

`SELECT * FROM c where c.age < 40`

 ![Running a SELECT query on sample data in the Cosmos DB Emulator to find documents that have an age field value that is less than 40](../../../../translated_images/en/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

With the six bundled people, the query returns **four** documents: Christophe, Prema, Arthur and Zoe. The older screenshot shows a different sample; your result should follow the bundled records.

#### JSON and Documents

JSON represents objects, arrays and primitive values. The `PersonsData.json` file contains the six objects used above. Confirm unique string IDs and the partition key before importing; a JSON response is not automatically a valid database item.

An API's JSON response may need preparation before it becomes a database item: check its shape, identifier, partition key and reserved fields. The historical example below represents one tweet retrieved from the Microsoft Twitter account and stored as a document.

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

The fields of interest in this document are: `created_at`, `id`, and `text`.

This is a **historical 2021 Twitter snapshot**, not an instruction to call today's X/Twitter API. No API account is needed. When importing the supplied tweet objects, retain their string `id`, `text` and `created_at`; omit Cosmos-generated `_rid`, `_self`, `_etag`, `_attachments` and `_ts` fields. The emulator generates its own metadata.

## 🚀 Challenge


Use the ten historical records in `TwitterData.json` in a separate container:

1. Make a separate working copy of the JSON file. For each object, keep `id`, `text` and `created_at`; remove the Cosmos-generated fields listed above.
1. Select **New Container**, choose the existing `SampleDB` database, and name the container `Tweets`.
1. Set the partition key to `/id`. Confirm that you are using the **local emulator**, not a billable Azure account.
1. Open `Tweets` and use **Upload Item** to import your cleaned copy. If your emulator variant lacks bulk upload, use **New Item** for each object.
1. Run `SELECT * FROM c` and verify **ten separate items**, each with its original unique string `id`. Do not save the outer array as one item.

Try to run a few select queries to find the documents that have Microsoft in the text field. Hint: try to use the [LIKE keyword](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Reference query: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Match the case shown here: six of the ten supplied tweet objects contain `Microsoft`. If the emulator is unavailable, you can still inspect the JSON and apply an equivalent Python filter (`'Microsoft' in item['text']`) to understand the data, but this **does not validate** Cosmos query execution.

### Optional runtime validation

The maintainer helper [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) performs these imports and queries against an already-running **NoSQL** endpoint. In emulator mode, it creates a uniquely named validation database, checks the `/id` partition keys and document round trips, then deletes only that database. It also checks that a duplicate item is rejected with HTTP 409 and a malformed query with HTTP 400. It does not install an emulator, provision an Azure account or validate the Data Explorer UI.

From the repository root, install the optional dependencies into an isolated environment:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Before running, supply `COSMOS_KEY` privately through your environment and set `COSMOS_ENDPOINT` to your emulator's HTTPS endpoint (the default is `https://localhost:8081/`). Follow the official certificate-import instructions; `COSMOS_CA_BUNDLE` can point to a trusted PEM certificate bundle. Never disable TLS verification or commit keys. Expected counts are **6 people, 4 under 40, 10 tweets and 6 case-sensitive Microsoft matches**. Missing dependencies or configuration report a blocked check, not a pass.

Cloud testing is a separate, explicitly authorized maintainer path and uses **keyless Microsoft Entra authentication**, not `COSMOS_KEY`. An authorized maintainer must first prepare a dedicated `dsbeg-validate-*` NoSQL account, a `dsbeg-validation-*` database, and empty `Persons`/`Tweets` containers with partition key `/id` through Azure's management APIs. Entra data-plane permissions do not replace management permissions for creating databases and containers. Use the [native Cosmos DB data-plane role guidance](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), limiting the built-in Data Contributor role to that dedicated database.

After confirming the signed-in CLI identity and subscription, supply the endpoint privately and run:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

In this mode, the helper only imports and queries data; it neither creates nor deletes the prepared database. The resource owner must delete the dedicated account/resource group in a `finally` cleanup path and independently verify absence, even when validation fails. A successful API report does not certify that cleanup happened. Never grant subscription-wide permissions for this check.

Cloud testing can incur charges, and its result is not proof that the local emulator or its UI works. Ordinary pull requests must not provision cloud resources or receive Azure credentials. They can run the standard-library fixture and isolation tests with `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Review & Self Study

- There are some additional formatting and features added to this spreadsheet that this lesson does not cover. Microsoft has a [large library of documentation and videos](https://support.microsoft.com/excel) on Excel if you're interested in learning more.

- This architectural documentation details the characteristics in the different types of non-relational data: [Non-relational Data and NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB is a cloud based non-relational database that can also store the different NoSQL types mentioned in this lesson. Learn more about these types in this [Cosmos DB Microsoft Learn Module](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Assignment

[Soda Profits](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->