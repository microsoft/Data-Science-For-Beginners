# Kufanya kazi na Data: Data Isiyo ya Uhusiano

|![ Sketchnote imechorwa na [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sw/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Kufanya kazi na Data ya NoSQL - _Sketchnote imechorwa na [@nitya](https://twitter.com/nitya)_ |

## [Jaribio la Kabla ya Somo](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Data haizuiliwi kwenye hifadhidata za uhusiano pekee. Somo hili linahusu data isiyo ya uhusiano, na litashughulikia misingi ya lahajedwali na NoSQL.

## Malengo ya kujifunza na mahitaji ya awali

Jenga juu ya somo la 05 ili kulinganisha vitabu vya kazi vya jedwali na hati za JSON, kukokotoa faida kwa kutumia marejeleo ya visanduku, na kuchuja sehemu za hati. Zoezi la lahajedwali linahitaji Excel au LibreOffice Calc. Zoezi la hiari la kutumia Cosmos DB ya ndani lina mahitaji mahususi ya mfumo yaliyo hapa chini na halihitaji usajili wa Azure.

## Lahajedwali

Lahajedwali ni njia inayofahamika ya kuhifadhi na kuchunguza data bila kuhitaji kusanidi hifadhidata kwanza. Katika somo hili utajifunza vipengele vyake vya msingi, fomula na vitendaji. Mifano inatumia Microsoft Excel; programu nyingine za lahajedwali mara nyingi hutoa vipengele sawia kwa majina tofauti.

![Kitabu cha kazi tupu cha Microsoft Excel chenye laha mbili za kazi](../../../../translated_images/sw/parts-of-spreadsheet.120711c82aa18a45.webp)

Lahajedwali ni faili na inaweza kufikiwa kwenye mfumo wa faili wa kompyuta, kifaa au mfumo wa faili wa wingu. Programu yenyewe inaweza kutumika kwenye kivinjari au ikawa programu inayohitaji kusakinishwa kwenye kompyuta au kupakuliwa kama programu. Katika Excel, faili hizi pia huitwa **vitabu vya kazi** na istilahi hii itatumika katika sehemu iliyosalia ya somo hili.

Kitabu cha kazi kina laha moja au zaidi za **kazi**, ambazo kila moja hutambulishwa kwa kichupo. Laha ya kazi ina **visanduku**, vinavyohifadhi thamani au fomula. Kisanduku ni makutano ya safu mlalo na safu wima: safu wima hutambulishwa kwa herufi na safu mlalo kwa nambari. Kwa mfano, `B3` ni kisanduku kilicho kwenye safu wima B, safu mlalo ya 3. Visanduku vya vichwa hueleza maana ya thamani katika safu mlalo au safu wima.

Ili kufanya mazoezi ya dhana hizi, tutatumia mfano wa orodha ya bidhaa uliojumuishwa, uliosambazwa awali kupitia [Violezo vya Microsoft](https://templates.office.com/).

### Kudhibiti Orodha ya Bidhaa 

Faili ya lahajedwali iitwayo "InventoryExample" ni lahajedwali iliyopangiliwa ya bidhaa zilizo kwenye orodha ya bidhaa, yenye laha tatu za kazi. Vichupo vyake vimepewa majina "Inventory List", "Inventory Pick List" na "Bin Lookup". Safu mlalo ya 4 ya laha ya kazi ya Inventory List ndiyo kichwa, kinachoeleza thamani ya kila kisanduku katika safu wima ya kichwa.

Fungua nakala ya `InventoryExample.xltm` katika Excel huku **makro zikiwa zimezimwa**. Zoezi la kusoma fomula halihitaji VBA. Katika LibreOffice Calc, kagua fomula lakini tarajia tofauti fulani za uumbizaji; kupakia faili au kutazama thamani iliyohifadhiwa awali hakuthibitishi kuwa fomula zimekokotolewa upya.

![Fomula iliyoangaziwa kutoka kwenye mfano wa orodha ya bidhaa katika Microsoft Excel](../../../../translated_images/sw/formula-excel.ad1068c220892f5e.webp)

Kuna nyakati ambapo thamani ya kisanduku hutegemea thamani za visanduku vingine ili ipatikane. Lahajedwali ya Inventory List hufuatilia gharama ya kila bidhaa kwenye orodha, lakini vipi ikiwa tunahitaji kujua thamani ya bidhaa zote kwenye orodha? [**Fomula**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) hufanya kazi kwenye data ya visanduku na hutumika kukokotoa thamani ya bidhaa kwenye orodha katika mfano huu. Lahajedwali hii ilitumia fomula kwenye safu wima ya Inventory Value kukokotoa thamani ya kila bidhaa kwa kuzidisha kiasi kilicho chini ya kichwa cha QTY na gharama yake iliyo chini ya kichwa cha COST. Kubofya mara mbili au kuangazia kisanduku huonyesha fomula. Utagundua kuwa fomula huanza na alama ya sawa, ikifuatiwa na hesabu au operesheni. 

![Kitendaji kilichoangaziwa kutoka kwenye mfano wa orodha ya bidhaa katika Microsoft Excel](../../../../translated_images/sw/function-excel.be2ae4feddc10ca0.webp)

Ili kupata jumla ya safu wima ya Inventory Value, tumia [**kitendaji cha SUM**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Kitendaji ni hesabu iliyopewa jina; **vigezo vyake** ni thamani au safu za visanduku kinavyotumia. Kwa mfano, `=SUM(D5:D10)` hujumlisha thamani katika visanduku D5 hadi D10. Katika mfano wa orodha ya bidhaa, kagua fomula iliyo kwenye `B3` ili kuona ni visanduku vipi vya thamani ya bidhaa vinavyochangia jumla yake.

## NoSQL

NoSQL ni istilahi mwavuli ya njia mbalimbali za kuhifadhi data isiyo ya uhusiano, na inaweza kutafsiriwa kama "isiyo ya SQL", "isiyo ya uhusiano" au "si SQL pekee". Aina hizi za mifumo ya hifadhidata zinaweza kugawanywa katika aina 4.

![Mchoro unaoonyesha hifadhi ya data ya ufunguo-thamani yenye funguo 4 za kipekee za nambari zinazohusishwa na thamani 4 tofauti](../../../../translated_images/sw/kv-db.e8f2b75686bbdfcb.webp)
> Chanzo: [Blogu ya Michał Białecki](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Funguo-thamani](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) hifadhidata huunganisha funguo za kipekee, ambazo ni vitambulishi vya kipekee vinavyohusishwa na thamani. Jozi hizi huhifadhiwa kwa kutumia [jedwali la heshi](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) lenye kitendaji mwafaka cha heshi.


![Mchoro unaoonyesha hifadhi ya data ya grafu na mahusiano kati ya watu, mambo wanayopenda na maeneo](../../../../translated_images/sw/graph-db.d13629152f79a9da.webp)
> Chanzo: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Grafu](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) hifadhidata hueleza mahusiano katika data na huwakilishwa kama mkusanyiko wa vifundo na kingo. Kifundo huwakilisha huluki, yaani kitu kilichopo katika ulimwengu halisi kama vile mwanafunzi au taarifa ya benki. Kingo huwakilisha uhusiano kati ya huluki mbili. Kila kifundo na ukingo huwa na sifa zinazotoa maelezo ya ziada kuhusu vifundo na kingo husika.

![Mchoro unaoonyesha hifadhi ya data ya safu wima yenye hifadhidata ya wateja na makundi mawili ya safu wima yanayoitwa Identity na Contact Info](../../../../translated_images/sw/columnar-db.ffcfe73c3e9063a8.webp)

[Safu wima](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) hifadhi za data hupanga data katika safu wima na safu mlalo kama muundo wa data wa uhusiano, lakini kila safu wima hugawanywa katika makundi yanayoitwa familia za safu wima. Data yote iliyo chini ya safu wima moja huhusiana na inaweza kurejeshwa na kubadilishwa kama kipande kimoja. 


### Hifadhi za Data za Hati na Azure Cosmos DB 

[Hati](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) hifadhi za data hujengwa juu ya dhana ya hifadhi ya data ya ufunguo-thamani na huwa na mfululizo wa sehemu na vitu. Sehemu hii itachunguza hifadhidata za hati kwa kutumia kiigaji cha Cosmos DB. 

Azure Cosmos DB for NoSQL huhifadhi hati za JSON na hutumia lugha ya kuuliza maswali inayofanana na SQL. `SELECT` na `WHERE` utaifahamu kutoka kwenye [somo lililopita](../05-relational-databases/README.md), lakini hii si lahaja ileile ya SQL wala modeli ya uhusiano. Kwa mfano, viunganishi vya Cosmos DB hufanya kazi ndani ya kipengee kimoja, si kati ya kontena kama viunganishi vya uhusiano vinavyofanya kazi kati ya majedwali. Tutatumia Kiigaji cha ndani cha Cosmos DB kufanya mazoezi ya kuleta hati na kuuliza maswali.

Hati ni mkusanyiko wa sehemu na thamani za vitu, ambapo sehemu hueleza kitu kinachowakilishwa na thamani ya kitu. Hapa chini kuna mfano wa hati.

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

Sehemu zinazovutia katika hati hii ni: `firstname`, `id`, na `age`. Sehemu nyingine zenye mistari ya chini zilitengenezwa na Cosmos DB.

#### Kuchunguza Data kwa Kiigaji cha Cosmos DB

Tumia **Azure Cosmos DB for NoSQL** kiigaji kwenye kompyuta yako, si akaunti ya Azure inayolipiwa. Mwongozo wa [usanidi rasmi](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) unatoa kisakinishi cha Windows (Windows 10 ya biti 64/11 au Windows Server 2019, usakinishaji wa msimamizi, angalau GB 2 za RAM na GB 10 za nafasi ya diski). Fuata mwongozo huo ili uanzishe kiigaji na ufungue Data Explorer yake ya ndani. Kisakinishe tu kwenye kompyuta ambayo una ruhusa ya kubadilisha vyeti na kanuni za ngome.

Watumiaji wa Linux/na macOS wanapaswa kukagua [matoleo na vikwazo vya kiigaji](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) pamoja na [nyaraka za kiigaji cha Linux](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), badala ya kudhani kuwa hatua za Windows zitafanya kazi bila mabadiliko. Matoleo hutofautiana kwa majukwaa na vipengele vinavyoungwa mkono. Fuata maelekezo ya kuleta cheti; usizime uthibitishaji wa TLS. Maelekezo haya ya chanzo yalikaguliwa Desemba 2026; kiolesura cha kiigaji hakikujaribiwa wakati wa usasishaji huu.

Kiigaji hufungua dirisha la kivinjari, ambamo mwonekano wa Explorer hukuwezesha kuchunguza hati.

![Mwonekano wa Explorer wa Kiigaji cha Cosmos DB](../../../../translated_images/sw/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Unda hifadhidata ya ndani inayoitwa `SampleDB` na kontena inayoitwa `Persons` lenye ufunguo wa kugawa `/id`. Kontena huhifadhi hati. Ili matokeo yaweze kurudiwa, tumia rekodi sita kutoka `PersonsData.json`, **badala ya** seti ya data ya “Start with Sample” inayotegemea toleo. Kwa kutumia **New Item**, bandika kitu kimoja kwa wakati mmoja na uongeze mfuatano wa kipekee `id` (`"person-1"` hadi `"person-6"`), kisha uhifadhi. Usinakili safu ya nje ya JSON kama kipengee kimoja. Ikiwa unatumia kiolesura cha upakiaji wa wingi, thibitisha kuwa kinaleta hati sita tofauti na kutengeneza au kuhifadhi vitambulishi vya kipekee vya mfuatano.

![Kuchunguza data ya mfano katika Kiigaji cha Cosmos DB](../../../../translated_images/sw/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Kuuliza Data ya Hati kwa Kiigaji cha Cosmos DB

Tunaweza pia kuuliza data ya mfano kwa kubofya kitufe kipya cha SQL Query (kitufe cha pili kutoka kushoto).

`SELECT * FROM c` hurejesha hati zote katika kontena. Tuongeze kisharti cha where na tutafute kila mtu aliye chini ya umri wa miaka 40.

`SELECT * FROM c where c.age < 40`

 ![Kuendesha swali la SELECT kwenye data ya mfano katika Kiigaji cha Cosmos DB ili kupata hati zenye thamani ya sehemu ya umri iliyo chini ya 40](../../../../translated_images/sw/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Kwa watu sita waliojumuishwa, swali hurejesha **hati nne** : Christophe, Prema, Arthur na Zoe. Picha ya skrini ya zamani inaonyesha data tofauti ya mfano; matokeo yako yanapaswa kuendana na rekodi zilizojumuishwa.

#### JSON na Hati

JSON huwakilisha vitu, safu na thamani za msingi. Faili ya `PersonsData.json` ina vitu sita vilivyotumika hapo juu. Thibitisha vitambulishi vya kipekee vya mfuatano na ufunguo wa kugawa kabla ya kuleta data; jibu la JSON si lazima liwe kipengee halali cha hifadhidata.

Huenda jibu la JSON la API likahitaji kutayarishwa kabla halijawa kipengee cha hifadhidata: kagua muundo wake, kitambulishi, ufunguo wa kugawa na sehemu zilizohifadhiwa. Mfano wa kihistoria hapa chini ni tweet moja iliyopatikana kutoka akaunti ya Twitter ya Microsoft na kuhifadhiwa kama hati.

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

Sehemu zinazovutia katika hati hii ni: `created_at`, `id`, na `text`.

Hii ni **picha ya kihistoria ya Twitter ya 2021**, si maagizo ya kuita API ya X ya leo/Twitter. Akaunti ya API haihitajiki. Unapoleta vitu vya tweet vilivyotolewa, hifadhi mfuatano wake wa `id`, `text` na `created_at`; acha sehemu zinazozalishwa na Cosmos zinazoitwa `_rid`, `_self`, `_etag`, `_attachments` na `_ts` . Kiigaji huzalisha metadata yake yenyewe.

## 🚀 Changamoto


Tumia rekodi kumi za kihistoria zilizo katika `TwitterData.json` kwenye kontena tofauti:

1. Tengeneza nakala tofauti ya kufanya kazi ya faili ya JSON. Kwa kila kitu, hifadhi `id`, `text` na `created_at`; ondoa sehemu zilizozalishwa na Cosmos zilizotajwa hapo juu.
1. Chagua **New Container**, chagua hifadhidata iliyopo `SampleDB` na ulipe kontena jina `Tweets`.
1. Weka ufunguo wa kugawa kuwa `/id`. Thibitisha kuwa unatumia **kiigaji cha ndani**, si akaunti ya Azure inayotozwa.
1. Fungua `Tweets` na utumie **Upload Item** kuleta nakala yako iliyosafishwa. Ikiwa toleo la kiigaji chako halina upakiaji wa wingi, tumia **New Item** kwa kila kitu.
1. Endesha `SELECT * FROM c` na uthibitishe kuwa kuna **vipengee kumi tofauti**, kila kimoja kikiwa na mfuatano wake wa kipekee wa awali `id`. Usihifadhi safu ya nje kama kipengee kimoja.

Jaribu kuendesha maswali machache ya select ili kupata hati zilizo na Microsoft katika sehemu ya maandishi. Kidokezo: jaribu kutumia neno kuu [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Swali la marejeleo: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Linganisha herufi kubwa na ndogo kama inavyoonyeshwa hapa: vitu sita kati ya kumi vya tweet vilivyotolewa vina `Microsoft`. Ikiwa kiigaji hakipatikani, bado unaweza kukagua JSON na kutumia kichujio sawa cha Python (`'Microsoft' in item['text']`) ili kuelewa data, lakini hili **halithibitishi utekelezaji wa swali la** Cosmos.

### Uthibitishaji wa hiari wakati wa utekelezaji

Programu saidizi ya mtunzaji [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) hufanya uletaji na maswali haya kwenye sehemu ya mwisho ya **NoSQL** inayoendeshwa tayari. Katika hali ya kiigaji, huunda hifadhidata ya uthibitishaji yenye jina la kipekee, hukagua `/id` funguo za kugawa na mzunguko wa kuandika na kusoma hati, kisha hufuta hifadhidata hiyo pekee. Pia hukagua kuwa kipengee rudufu hukataliwa kwa HTTP 409 na swali lenye hitilafu kwa HTTP 400. Haisakinishi kiigaji, haifungui akaunti ya Azure wala haithibitishi kiolesura cha Data Explorer.

Kutoka kwenye mzizi wa hazina, sakinisha vitegemezi vya hiari katika mazingira yaliyotengwa:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Kabla ya kuendesha, toa `COSMOS_KEY` kwa faragha kupitia mazingira yako na uweke `COSMOS_ENDPOINT` kuwa sehemu ya mwisho ya HTTPS ya kiigaji chako (thamani chaguomsingi ni `https://localhost:8081/`). Fuata maelekezo rasmi ya kuleta cheti; `COSMOS_CA_BUNDLE` inaweza kuelekezwa kwenye kifurushi cha cheti cha PEM kinachoaminika. Usizime kamwe uthibitishaji wa TLS wala kuweka funguo kwenye hazina ya msimbo. Idadi zinazotarajiwa ni **watu 6, watu 4 walio chini ya miaka 40, tweet 10 na mechi 6 za Microsoft zinazozingatia herufi kubwa na ndogo**. Vitegemezi au usanidi vinapokosekana, ukaguzi huripotiwa kuwa umezuiwa, si kuwa umefaulu.

Majaribio ya wingu ni njia tofauti ya mtunzaji iliyoidhinishwa waziwazi, na hutumia **uthibitishaji wa Microsoft Entra bila ufunguo**, si `COSMOS_KEY`iliyotengwa `dsbeg-validate-*` akaunti ya NoSQL, `dsbeg-validation-*` hifadhidata, na `Persons`/`Tweets` vyombo tupu vyenye ufunguo wa kugawa `/id` kupitia API za usimamizi za Azure. Ruhusa za Entra za eneo la data hazichukui nafasi ya ruhusa za usimamizi zinazohitajika kuunda hifadhidata na vyombo. Tumia mwongozo wa [majukumu ya asili ya eneo la data ya Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), ukiwekea jukumu lililojengewa ndani la Mchangiaji wa Data ruhusa kwenye hifadhidata hiyo iliyotengwa pekee.

Baada ya kuthibitisha utambulisho wa CLI ulioingia na usajili, toa endpoint kwa njia ya faragha na uendeshe:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

Katika hali hii, kisaidizi huingiza na kuulizia data pekee; hakiundi wala kufuta hifadhidata iliyoandaliwa. Mmiliki wa rasilimali lazima afute/kikundi cha rasilimali cha `finally` akaunti iliyotengwa kupitia utaratibu wa usafishaji na athibitishe mwenyewe kuwa haipo, hata uthibitishaji unaposhindwa. Ripoti ya API iliyofaulu haithibitishi kuwa usafishaji ulifanyika. Usitoe kamwe ruhusa za usajili mzima kwa ukaguzi huu.

Majaribio ya wingu yanaweza kutoza gharama, na matokeo yake si uthibitisho kwamba emulator ya ndani au kiolesura chake kinafanya kazi. Maombi ya kawaida ya kuvuta mabadiliko hayapaswi kuanzisha rasilimali za wingu au kupokea vitambulisho vya Azure. Yanaweza kuendesha majaribio ya fixture ya maktaba sanifu na ya kutengwa kwa kutumia `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Maswali ya baada ya mhadhara](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Mapitio na Kujisomea

- Kuna vipengele na uumbizaji wa ziada katika lahajedwali hili ambavyo somo hili halijashughulikia. Microsoft ina [maktaba kubwa ya nyaraka na video](https://support.microsoft.com/excel) kuhusu Excel ikiwa ungependa kujifunza zaidi.

- Nyaraka hizi za usanifu zinafafanua sifa za aina tofauti za data isiyo ya uhusiano: [Data Isiyo ya Uhusiano na NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB ni hifadhidata ya wingu isiyo ya uhusiano ambayo inaweza pia kuhifadhi aina mbalimbali za NoSQL zilizotajwa katika somo hili. Pata maelezo zaidi kuhusu aina hizi katika [Moduli ya Microsoft Learn kuhusu Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Kazi ya kufanywa

[Faida za Soda](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->