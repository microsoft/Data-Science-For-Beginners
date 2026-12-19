# Paggawa gamit ang Data: Di-relasyonal na Data

|![ Sketchnote ni [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tl/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Paggawa gamit ang NoSQL Data - _Sketchnote ni [@nitya](https://twitter.com/nitya)_ |

## [Pagsusulit Bago ang Aralin](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Hindi lamang sa mga relasyonal na database matatagpuan ang data. Nakatuon ang araling ito sa di-relasyonal na data at tatalakayin nito ang mga batayan ng mga spreadsheet at NoSQL.

## Mga layunin sa pagkatuto at mga kinakailangan

Bumuo sa aralin 05 upang ihambing ang mga tabular na workbook sa mga JSON na dokumento, kalkulahin ang tubo gamit ang mga cell reference, at i-filter ang mga field ng dokumento. Kailangan sa pagsasanay sa spreadsheet ang Excel o LibreOffice Calc. May mga kinakailangang partikular sa platform para sa opsyonal na lokal na pagsasanay sa Cosmos DB na nakalista sa ibaba; hindi nito kailangan ng Azure subscription.

## Mga Spreadsheet

Pamilyar na paraan ang mga spreadsheet upang mag-imbak at magsuri ng data nang hindi muna nagse-set up ng database. Sa araling ito, matututuhan mo ang mga pangunahing bahagi, formula at function ng mga ito. Microsoft Excel ang ginagamit sa mga halimbawa; kadalasang may katulad na feature ang ibang spreadsheet application, bagaman maaaring iba ang mga pangalan ng mga ito.

![Isang bakanteng Microsoft Excel workbook na may dalawang worksheet](../../../../translated_images/tl/parts-of-spreadsheet.120711c82aa18a45.webp)

Isang file ang spreadsheet at maa-access ito sa file system ng computer, device, o cloud-based na file system. Maaaring browser-based ang software o isang application na kailangang i-install sa computer o i-download bilang app. Sa Excel, tinatawag ding **mga workbook** ang mga file na ito, at gagamitin ang terminolohiyang ito sa natitirang bahagi ng araling ito.

Naglalaman ang isang workbook ng isa o higit pang **worksheet**, na bawat isa ay nakikilala sa pamamagitan ng tab. Naglalaman ang worksheet ng mga **cell**, na naglalaman ng mga value o formula. Ang cell ay ang pinagtagpuan ng isang row at column: may mga letrang label ang mga column at numerong label naman ang mga row. Halimbawa, ang `B3` ay ang cell sa column B, row 3. Inilalarawan ng mga header cell ang kahulugan ng mga value sa isang row o column.

Para maisagawa ang mga konseptong ito, gagamitin natin ang kasamang halimbawa ng imbentaryo, na orihinal na ipinamahagi sa pamamagitan ng [Microsoft Templates](https://templates.office.com/).

### Pamamahala ng Imbentaryo 

Ang spreadsheet file na pinangalanang "InventoryExample" ay isang naka-format na spreadsheet ng mga item sa isang imbentaryo. Mayroon itong tatlong worksheet na may mga tab na "Inventory List", "Inventory Pick List" at "Bin Lookup". Ang row 4 ng worksheet na Inventory List ang header na naglalarawan sa kahulugan ng value ng bawat cell sa column ng header.

Magbukas ng kopya ng `InventoryExample.xltm` sa Excel nang **naka-disable ang mga macro**. Hindi kailangan ng VBA sa pagsasanay sa pagbasa ng formula. Sa LibreOffice Calc, siyasatin ang mga formula ngunit asahan ang ilang pagkakaiba sa pag-format; hindi pinatutunayan ng pag-load sa file o pagtingin sa naka-cache na value na muling nakalkula ito.

![Isang naka-highlight na formula mula sa halimbawang listahan ng imbentaryo sa Microsoft Excel](../../../../translated_images/tl/formula-excel.ad1068c220892f5e.webp)

May mga pagkakataong nakadepende ang value ng isang cell sa mga value ng ibang cell. Sinusubaybayan ng spreadsheet na Inventory List ang halaga ng bawat item sa imbentaryo nito, pero paano kung kailangan nating malaman ang kabuuang halaga ng lahat ng nasa imbentaryo? [**Mga Formula**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) nagsasagawa ng mga operasyon sa data ng cell at ginagamit sa halimbawang ito upang kalkulahin ang halaga ng imbentaryo. Gumamit ang spreadsheet na ito ng formula sa column na Inventory Value upang kalkulahin ang halaga ng bawat item sa pamamagitan ng pagpaparami sa dami sa ilalim ng header na QTY at sa mga gastos nito sa mga cell sa ilalim ng header na COST. I-double-click o i-highlight ang isang cell upang makita ang formula. Mapapansin mong nagsisimula ang mga formula sa tandang katumbas, na sinusundan ng kalkulasyon o operasyon. 

![Isang naka-highlight na function mula sa halimbawang listahan ng imbentaryo sa Microsoft Excel](../../../../translated_images/tl/function-excel.be2ae4feddc10ca0.webp)

Upang kunin ang kabuuan ng column na Inventory Value, gamitin ang [**SUM function ng Excel**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Pinangalanang kalkulasyon ang isang function; ang mga **argumento nito** ay ang mga value o hanay ng cell na ginagamit nito. Halimbawa, `=SUM(D5:D10)` pinagsasama ang mga value sa mga cell D5 hanggang D10. Sa halimbawa ng imbentaryo, siyasatin ang formula sa `B3` upang makita kung aling mga cell ng halaga ng imbentaryo ang isinasama sa kabuuan nito.

## NoSQL

Pangkalahatang tawag ang NoSQL sa iba't ibang paraan ng pag-iimbak ng di-relasyonal na data at maaari itong mangahulugan ng "non-SQL", "non-relational" o "not only SQL". Maikakategorya sa 4 na uri ang mga ganitong sistema ng database.

![Grapikong representasyon ng key-value data store na nagpapakita ng 4 na natatanging numerikal na key na iniuugnay sa 4 na magkakaibang value](../../../../translated_images/tl/kv-db.e8f2b75686bbdfcb.webp)
> Pinagmulan: [Michał Białecki Blog](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Key-value](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) nag-uugnay ang mga database ng mga natatanging key sa mga value; natatanging identifier ang bawat key na iniuugnay sa isang value. Iniimbak ang mga pares na ito gamit ang isang [hash table](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) na may angkop na hashing function.


![Grapikong representasyon ng graph data store na nagpapakita ng mga ugnayan ng mga tao, kanilang mga interes at lokasyon](../../../../translated_images/tl/graph-db.d13629152f79a9da.webp)
> Pinagmulan: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Graph](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) inilalarawan ng mga database ang mga ugnayan sa data at kinakatawan ang mga ito bilang koleksiyon ng mga node at edge. Kumakatawan ang node sa isang entidad—isang bagay na umiiral sa totoong mundo, gaya ng estudyante o bank statement. Kumakatawan ang mga edge sa ugnayan ng dalawang entidad. May mga property ang bawat node at edge na nagbibigay ng karagdagang impormasyon tungkol sa mga ito.

![Grapikong representasyon ng columnar data store na nagpapakita ng database ng customer na may dalawang column family na pinangalanang Identity at Contact Info](../../../../translated_images/tl/columnar-db.ffcfe73c3e9063a8.webp)

[Columnar](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) inaayos ng mga data store ang data sa mga column at row gaya ng relasyonal na istruktura ng data, ngunit hinahati ang bawat column sa mga pangkat na tinatawag na column family. Magkakaugnay ang lahat ng data sa ilalim ng isang column at maaaring kunin at baguhin bilang iisang yunit. 


### Mga Document Data Store gamit ang Azure Cosmos DB 

[Document](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) nakabatay ang mga data store sa konsepto ng key-value data store at binubuo ang mga ito ng sunod-sunod na field at object. Tatalakayin sa bahaging ito ang mga document database gamit ang Cosmos DB emulator. 

Nag-iimbak ang Azure Cosmos DB for NoSQL ng mga JSON na dokumento at sumusuporta ito sa wikang pang-query na kahawig ng SQL. `SELECT` at `WHERE` magiging pamilyar ito mula sa [naunang aralin](../05-relational-databases/README.md), ngunit hindi ito ang kaparehong SQL dialect o relasyonal na modelo. Halimbawa, sa Cosmos DB, ang mga join ay gumagana sa loob ng isang item, hindi sa pagitan ng mga container gaya ng mga relasyonal na join sa pagitan ng mga table. Gagamitin natin ang lokal na Cosmos DB Emulator upang magsanay sa pag-import at pag-query ng mga dokumento.

Koleksiyon ng mga field at value ng object ang isang dokumento; inilalarawan ng mga field kung ano ang kinakatawan ng value ng object. Nasa ibaba ang isang halimbawa ng dokumento.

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

Ang mga field na mahalaga sa dokumentong ito ay: `firstname`, `id`, at `age`. Binuo ng Cosmos DB ang iba pang field na may mga underscore.

#### Pagsusuri sa Data gamit ang Cosmos DB Emulator

Gamitin nang lokal ang **Azure Cosmos DB for NoSQL** emulator, hindi ang bayad na Azure account. Nagbibigay ang [opisyal na gabay sa pag-setup](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) ng installer para sa Windows (64-bit na Windows 10/11 o Windows Server 2019, pag-install na may mga pribilehiyong pang-administratibo, hindi bababa sa 2 GB RAM at 10 GB na espasyo sa disk). Sundin ang gabay na iyon upang simulan ang emulator at buksan ang lokal nitong Data Explorer. I-install lamang ito sa computer kung saan may pahintulot kang baguhin ang mga certificate at tuntunin ng firewall.

Mga user ng Linux/at macOS: suriin ang [mga variant at limitasyon ng emulator](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) at ang [dokumentasyon ng Linux emulator](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), sa halip na ipagpalagay na gagana nang walang pagbabago ang mga hakbang para sa Windows. Nagkakaiba ang mga variant sa sinusuportahang platform at feature. Sundin ang mga tagubilin sa pag-import ng certificate; huwag i-disable ang pagpapatunay ng TLS. Sinuri ang mga tagubiling ito noong Disyembre 2026; hindi sinubukan ang UI ng emulator sa pag-update na ito.

Nagbubukas ang Emulator ng browser window kung saan magagamit ang Explorer view upang suriin ang mga dokumento.

![Ang Explorer view ng Cosmos DB Emulator](../../../../translated_images/tl/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Gumawa ng lokal na database na pinangalanang `SampleDB` at container na pinangalanang `Persons` na may partition key na `/id`. Naglalaman ng mga dokumento ang isang container. Upang matiyak na mauulit ang mga resulta, gamitin ang anim na rekord mula sa `PersonsData.json`, **hindi** dataset na “Start with Sample” na maaaring mag-iba depende sa bersyon. Gamit ang **New Item**, i-paste ang isang object sa bawat pagkakataon at magdagdag ng natatanging string `id` (`"person-1"` hanggang `"person-6"`), pagkatapos ay i-save. Huwag kopyahin ang panlabas na JSON array bilang iisang item. Kung gagamit ng bulk upload UI, tiyaking nag-i-import ito ng anim na magkakahiwalay na dokumento at bumubuo o nagpapanatili ng mga natatanging string ID.

![Pagsusuri sa sample data sa Cosmos DB Emulator](../../../../translated_images/tl/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Pag-query sa Document Data gamit ang Cosmos DB Emulator

Maaari rin nating i-query ang sample data sa pamamagitan ng pag-click sa bagong SQL Query button (ikalawang button mula sa kaliwa).

`SELECT * FROM c` na nagbabalik ng lahat ng dokumento sa container. Magdagdag tayo ng where clause at hanapin ang lahat ng wala pang 40 taong gulang.

`SELECT * FROM c where c.age < 40`

 ![Pagpapatakbo ng SELECT query sa sample data sa Cosmos DB Emulator upang hanapin ang mga dokumentong may value ng age field na mas mababa sa 40](../../../../translated_images/tl/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Para sa anim na taong kasama sa data, ibinabalik ng query ang **apat na** dokumento: Christophe, Prema, Arthur at Zoe. Ibang sample ang ipinapakita sa lumang screenshot; dapat tumugma ang resulta mo sa mga rekord na kasama sa data.

#### JSON at mga Dokumento

Kumakatawan ang JSON sa mga object, array at primitive value. Ang `PersonsData.json` file ay naglalaman ng anim na object na ginamit sa itaas. Tiyakin ang pagkakaroon ng mga natatanging string ID at partition key bago mag-import; hindi awtomatikong wastong database item ang isang JSON response.

Maaaring kailanganing ihanda ang JSON response ng API bago ito maging database item: tingnan ang estruktura, identifier, partition key at mga nakareserbang field nito. Kinakatawan ng makasaysayang halimbawa sa ibaba ang isang tweet na nakuha mula sa Twitter account ng Microsoft at inimbak bilang dokumento.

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

Ang mga field na mahalaga sa dokumentong ito ay: `created_at`, `id`, at `text`.

Isa itong **makasaysayang snapshot ng Twitter mula 2021**, hindi tagubilin na tawagan ang X/Twitter API ngayon. Hindi kailangan ng API account. Kapag nag-i-import ng mga ibinigay na tweet object, panatilihin ang mga string na `id`, `text` at `created_at`; alisin ang mga metadata na binuo ng Cosmos na `_rid`, `_self`, `_etag`, `_attachments` at `_ts` field. Sariling metadata ang binubuo ng emulator.

## 🚀 Hamon


Gamitin ang sampung makasaysayang rekord sa `TwitterData.json` sa hiwalay na container:

1. Gumawa ng hiwalay na working copy ng JSON file. Panatilihin ang `id`, `text` at `created_at`ng bawat object; alisin ang mga field na binuo ng Cosmos na nakalista sa itaas.
1. Piliin ang **New Container**, piliin ang kasalukuyang `SampleDB` database, at pangalanan ang container na `Tweets`.
1. Itakda ang partition key sa `/id`. Tiyaking ginagamit mo ang **lokal na emulator**, at hindi ang Azure account na may bayad.
1. Buksan ang `Tweets` at gamitin ang **Upload Item** upang i-import ang nilinis mong kopya. Kung walang bulk upload ang variant ng emulator mo, gamitin ang **New Item** para sa bawat object.
1. Patakbuhin ang `SELECT * FROM c` at tiyakin ang pagkakaroon ng **sampung magkakahiwalay na item**, na bawat isa ay may orihinal at natatanging string na `id`. Huwag i-save ang panlabas na array bilang iisang item.

Subukang magpatakbo ng ilang select query upang hanapin ang mga dokumentong may Microsoft sa text field. Pahiwatig: subukang gamitin ang [LIKE keyword](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Sanggunian na query: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Itugma ang paggamit ng malaki at maliit na titik na ipinapakita rito: anim sa sampung ibinigay na tweet object ang naglalaman ng `Microsoft`. Kung hindi available ang emulator, maaari mo pa ring suriin ang JSON at gumamit ng katumbas na Python filter (`'Microsoft' in item['text']`) upang maunawaan ang data, ngunit hindi nito **pinatutunayan ang** pagpapatakbo ng Cosmos query.

### Opsyonal na pagpapatunay habang tumatakbo

Isinasagawa ng helper ng tagapangasiwa [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) ang mga pag-import at query na ito laban sa kasalukuyang tumatakbong **NoSQL** endpoint. Sa emulator mode, gumagawa ito ng database para sa pagpapatunay na may natatanging pangalan, sinusuri ang mga `/id` partition key at round trip ng dokumento, at pagkatapos ay ang database lamang na iyon ang binubura. Sinusuri rin nito kung tinatanggihan ang dobleng item gamit ang HTTP 409 at ang maling query gamit ang HTTP 400. Hindi ito nag-i-install ng emulator, naglalaan ng Azure account, o nagpapatunay sa UI ng Data Explorer.

Mula sa root ng repository, i-install ang mga opsyonal na dependency sa isang hiwalay na environment:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Bago patakbuhin, ibigay ang `COSMOS_KEY` nang pribado sa pamamagitan ng environment mo at itakda ang `COSMOS_ENDPOINT` sa HTTPS endpoint ng emulator mo (ang default ay `https://localhost:8081/`). Sundin ang opisyal na mga tagubilin sa pag-import ng certificate; maaaring tumukoy ang `COSMOS_CA_BUNDLE` sa pinagkakatiwalaang PEM certificate bundle. Huwag kailanman i-disable ang pagpapatunay ng TLS o i-commit ang mga key. Ang inaasahang bilang ay **6 na tao, 4 na wala pang 40, 10 tweet at 6 na case-sensitive na tugma sa Microsoft**. Ang nawawalang dependency o configuration ay iuulat bilang nakaharang na pagsusuri, hindi bilang pumasa.

Ang cloud testing ay hiwalay na landas para sa maintainer na nangangailangan ng tahasang pahintulot, at gumagamit ito ng **pagpapatotoo ng Microsoft Entra nang walang key**, hindi `COSMOS_KEY`. Dapat munang maghanda ang isang awtorisadong maintainer ng nakalaang `dsbeg-validate-*` NoSQL account, isang `dsbeg-validation-*` database, at mga walang lamang `Persons`/`Tweets` container na may partition key `/id` sa pamamagitan ng mga management API ng Azure. Hindi pinapalitan ng mga pahintulot sa data plane ng Entra ang mga pahintulot sa management para gumawa ng mga database at container. Gamitin ang [katutubong gabay sa mga tungkulin sa data plane ng Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), at limitahan ang built-in na tungkuling Data Contributor sa nakalaang database na iyon.

Pagkatapos kumpirmahin ang naka-sign in na pagkakakilanlan ng CLI at ang subscription, ibigay nang pribado ang endpoint at patakbuhin ang:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

Sa mode na ito, nag-i-import at nagtatanong lamang ng data ang helper; hindi nito ginagawa o tinatanggal ang inihandang database. Dapat tanggalin ng may-ari ng resource ang nakalaang account/resource group sa isang `finally` landas ng paglilinis at hiwalay na beripikahin na wala na ito, kahit mabigo ang validation. Hindi pinatutunayan ng matagumpay na ulat ng API na naganap ang paglilinis. Huwag kailanman magbigay ng mga pahintulot sa buong subscription para sa pagsusuring ito.

Maaaring magkaroon ng mga singil ang cloud testing, at hindi patunay ang resulta nito na gumagana ang lokal na emulator o ang UI nito. Hindi dapat maglaan ng mga cloud resource o tumanggap ng mga kredensyal ng Azure ang mga karaniwang pull request. Maaari nilang patakbuhin ang mga test ng fixture at isolation sa standard library gamit ang `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Pagsusulit pagkatapos ng lektura](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Pagrepaso at Sariling Pag-aaral

- May ilang karagdagang pag-format at feature na idinagdag sa spreadsheet na ito na hindi saklaw ng araling ito. May [malawak na koleksiyon ng dokumentasyon at mga video ang Microsoft](https://support.microsoft.com/excel) tungkol sa Excel kung interesado kang matuto pa.

- Inilalarawan ng dokumentasyong ito tungkol sa arkitektura ang mga katangian ng iba't ibang uri ng di-relasyonal na data: [Di-relasyonal na Data at NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Ang Cosmos DB ay isang cloud-based na di-relasyonal na database na maaari ring mag-imbak ng iba't ibang uri ng NoSQL na binanggit sa araling ito. Matuto pa tungkol sa mga uring ito sa [Module ng Microsoft Learn tungkol sa Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Takdang-aralin

[Soda Profits](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->