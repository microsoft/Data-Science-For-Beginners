# Andmetega töötamine: mitterelatsioonilised andmed

|![ Visuaalse märkme autor [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/et/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|NoSQL-andmetega töötamine – _Visuaalse märkme autor [@nitya](https://twitter.com/nitya)_ |

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Andmed ei piirdu relatsiooniliste andmebaasidega. Selles õppetunnis keskendutakse mitterelatsioonilistele andmetele ning käsitletakse arvutustabelite ja NoSQL-i põhitõdesid.

## Õpieesmärgid ja eeldused

Lähtume õppetunnist 05, et võrrelda tabelikujulisi töövihikuid JSON-dokumentidega, arvutada lahtriviidete abil kasumit ning filtreerida dokumendi välju. Arvutustabeli harjutuseks on vaja Excelit või LibreOffice Calci. Valikuliseks kohalikuks Cosmos DB harjutuseks kehtivad allpool platvormipõhised nõuded ning Azure'i tellimust pole vaja.

## Arvutustabelid

Arvutustabelid on tuttav viis andmete salvestamiseks ja uurimiseks ilma andmebaasi esmalt seadistamata. Selles õppetunnis tutvud nende põhikomponentide, valemite ja funktsioonidega. Näidetes kasutatakse Microsoft Excelit; teised arvutustabelirakendused pakuvad sageli sarnaseid võimalusi, kuigi eri nimetuste all.

![Tühi Microsoft Exceli töövihik, milles on kaks töölehte](../../../../translated_images/et/parts-of-spreadsheet.120711c82aa18a45.webp)

Arvutustabel on fail, millele pääseb ligi arvuti või seadme failisüsteemist või pilvepõhisest failisüsteemist. Tarkvara võib töötada brauseris või olla arvutisse installitav rakendus või rakendusena allalaaditav. Excelis nimetatakse neid faile ka **töövihikuteks** ning seda terminit kasutatakse ülejäänud õppetunnis.

Töövihik sisaldab üht või mitut **töölehte**, millest igaüht tähistab sakk. Tööleht koosneb **lahtritest**, mis sisaldavad väärtusi või valemeid. Lahter on rea ja veeru ristumiskoht: veerud tähistatakse tähtedega ja read numbritega. Näiteks `B3` on veerus B ja reas 3 asuv lahter. Päiselahtrid kirjeldavad, mida reas või veerus olevad väärtused tähendavad.

Nende mõistete harjutamiseks kasutame komplektis olevat laonäidet, mida levitati algselt saidi kaudu [Microsoft Templates](https://templates.office.com/).

### Laoseisu haldamine 

Arvutustabelifail „InventoryExample” sisaldab vormindatud laoartiklite loendit ja kolme töölehte, mille sakkide nimed on „Inventory List”, „Inventory Pick List” ja „Bin Lookup”. Töölehe „Inventory List” 4. rida on päiserida, mis kirjeldab iga päiseveeru lahtri väärtust.

Ava faili koopia `InventoryExample.xltm` Excelis, kus on **makrod keelatud**. Valemite lugemise harjutuseks pole VBA-d vaja. LibreOffice Calc’is uuri valemeid, kuid arvesta mõningate vorminguerinevustega; faili laadimine ega vahemällu salvestatud väärtuse vaatamine ei kinnita ümberarvutamist.

![Microsoft Exceli näidislaoseisu loendi esiletõstetud valem](../../../../translated_images/et/formula-excel.ad1068c220892f5e.webp)

Mõnikord sõltub lahtri väärtus teiste lahtrite väärtustest. Töölehel „Inventory List” jälgitakse iga laoartikli maksumust, aga mis siis, kui tahame teada kogu laoseisu väärtust? [**Valemid**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) teevad lahtriandmetega toiminguid ning selles näites kasutatakse neid laoseisu maksumuse arvutamiseks. Selle arvutustabeli veerus „Inventory Value” kasutati valemit, mis arvutab iga artikli väärtuse, korrutades päise QTY all oleva koguse veeru COST all olevate lahtrite maksumusega. Lahtril topeltklõpsates või selle esile tõstes kuvatakse valem. Märkad, et valemid algavad võrdusmärgiga, millele järgneb arvutus või tehe. 

![Microsoft Exceli näidislaoseisu loendi esiletõstetud funktsioon](../../../../translated_images/et/function-excel.be2ae4feddc10ca0.webp)

Veeru „Inventory Value” summa leidmiseks kasuta Exceli [**SUM-funktsiooni**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Funktsioon on nimega arvutus; selle **argumendid** on väärtused või lahtrivahemikud, mida see kasutab. Näiteks `=SUM(D5:D10)` liidab kokku lahtrite D5 kuni D10 väärtused. Laonäites uuri valemit lahtris `B3` et näha, millised laoseisu väärtuse lahtrid kogusummasse panustavad.

## NoSQL

NoSQL on katusmõiste mitterelatsiooniliste andmete salvestamise eri viiside kohta ning seda võib tõlgendada kui „mitte-SQL”, „mitterelatsiooniline” või „mitte ainult SQL”. Seda tüüpi andmebaasisüsteemid jagunevad nelja tüüpi.

![Võti-väärtus-andmehoidla skeem, kus neli ainulaadset numbrilist võtit on seotud nelja eri väärtusega](../../../../translated_images/et/kv-db.e8f2b75686bbdfcb.webp)
> Allikas: [Michał Białecki Blog](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Võti-väärtus](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) andmebaasides seotakse kordumatud võtmed väärtustega. Võti on kordumatu identifikaator, mis on seotud väärtusega. Neid paare salvestatakse [räsitabeli](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) abil, kasutades sobivat räsifunktsiooni.


![Graafandmehoidla skeem, kus on näidatud inimeste, nende huvide ja asukohtade vahelised seosed](../../../../translated_images/et/graph-db.d13629152f79a9da.webp)
> Allikas: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Graafandmebaasid](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) kirjeldavad andmetevahelisi seoseid ning neid kujutatakse sõlmede ja servade kogumina. Sõlm tähistab olemit ehk midagi pärismaailmas eksisteerivat, näiteks õpilast või pangaväljavõtet. Servad kujutavad kahe olemi vahelist seost. Igal sõlmel ja serval on omadused, mis annavad sõlmede ja servade kohta lisateavet.

![Veergandmehoidla skeem, kus on kliendiandmebaas kahe veeruperega: Identity ja Contact Info](../../../../translated_images/et/columnar-db.ffcfe73c3e9063a8.webp)

[Veerupõhised](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) andmehoidlad korraldavad andmeid veergudesse ja ridadesse nagu relatsioonilised andmestruktuurid, kuid iga veerg on jaotatud rühmadeks, mida nimetatakse veeruperedeks. Ühe veeru kõik seotud andmed saab kätte ja neid saab muuta ühe tervikuna. 


### Dokumendiandmete hoidlad Azure Cosmos DB-ga 

[Dokumendiandmete](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) hoidlad põhinevad võtme-väärtus-andmehoidla kontseptsioonil ning koosnevad väljade ja objektide kogumist. Selles jaotises uuritakse dokumentandmebaase Cosmos DB emulaatoriga. 

Azure Cosmos DB for NoSQL salvestab JSON-dokumente ja toetab SQL-i laadset päringukeelt. `SELECT` ning `WHERE` on tuttav [eelmisest õppetunnist](../05-relational-databases/README.md), kuid see ei ole sama SQL-dialekt ega relatsiooniline mudel. Näiteks toimivad Cosmos DB ühendamised ühe üksuse piires, mitte konteinerite vahel nii, nagu relatsioonilised ühendamised toimivad tabelite vahel. Harjutame dokumentide importimist ja päringuid kohaliku Cosmos DB emulaatoriga.

Dokument koosneb väljade ja objektiväärtuste kogumist, kus väljad kirjeldavad, mida objektiväärtus tähistab. Allpool on üks dokumendinäide.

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

Selles dokumendis pakuvad huvi järgmised väljad: `firstname`, `id`ja `age`. Ülejäänud allkriipsudega väljad genereeris Cosmos DB.

#### Andmete uurimine Cosmos DB emulaatoriga

Kasuta kohalikult **Azure Cosmos DB for NoSQL-i** emulaatorit, mitte tasulist Azure'i kontot. Emulaatori [ametlik seadistusjuhend](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) sisaldab Windowsi installerit (64-bitine Windows 10/11 või Windows Server 2019, installimine administraatoriõigustes, vähemalt 2 GB muutmälu ja 10 GB kettaruumi). Järgi juhendit emulaatori käivitamiseks ja kohaliku Data Exploreri avamiseks. Paigalda see ainult masinasse, kus sul on õigus muuta sertifikaate ja tulemüüri reegleid.

Linuxi- ja/macOS-i kasutajad peaksid tutvuma [emulaatori variantide ja piirangutega](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) ning [Linuxi emulaatori dokumentatsiooniga](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), selle asemel et eeldada, et Windowsi juhised toimivad muutmata kujul. Variandid erinevad platvormi ja funktsioonide toe poolest. Järgi sertifikaadi importimise juhiseid; ära lülita TLS-i valideerimist välja. Neid lähtematerjale vaadati viimati üle 2026. aasta detsembris; emulaatori kasutajaliidest selle värskenduse käigus ei katsetatud.

Emulaator avab brauseriakna, kus Exploreri vaates saab dokumente uurida.

![Cosmos DB emulaatori Exploreri vaade](../../../../translated_images/et/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Loo kohalik andmebaas nimega `SampleDB` ja konteiner nimega `Persons` ning määra partitsioonivõtmeks `/id`. Konteiner sisaldab dokumente. Tulemuste korratavuse tagamiseks kasuta kuut kirjet, mis on pärit `PersonsData.json`, **mitte** versioonist sõltuvast „Alusta näidisandmetega” andmestikust. Valikuga **Uus üksus**, kleebi objektid ükshaaval ja lisa kordumatu string `id` (`"person-1"` kuni `"person-6"`)ning salvesta. Ära kleebi välist JSON-massiivi ühe üksusena. Hulgilaadimise kasutajaliidese korral veendu, et see impordib kuus eraldi dokumenti ning loob või säilitab kordumatud string-ID-d.

![Näidisandmete uurimine Cosmos DB emulaatoris](../../../../translated_images/et/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Dokumendiandmete päringud Cosmos DB emulaatoriga

Samuti saame näidisandmetest päringu teha, klõpsates uut SQL Query nuppu (teisest nupust vasakul).

`SELECT * FROM c` tagastab kõik konteineris olevad dokumendid. Lisame WHERE-klausli ja otsime kõiki alla 40-aastaseid.

`SELECT * FROM c where c.age < 40`

 ![SELECT-päringu käivitamine Cosmos DB emulaatori näidisandmetel, et leida dokumendid, mille välja age väärtus on alla 40](../../../../translated_images/et/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Kuue komplektis oleva inimese korral tagastab päring **neli** dokumenti: Christophe, Prema, Arthur ja Zoe. Vanemal ekraanipildil on teistsugune näidis; sinu tulemus peaks vastama komplektis olevatele kirjetele.

#### JSON ja dokumendid

JSON esitab objekte, massiive ja primitiivväärtusi. Fail `PersonsData.json` sisaldab ülal kasutatud kuut objekti. Enne importimist kontrolli kordumatuid string-ID-sid ja partitsioonivõtit; JSON-vastus ei ole automaatselt sobiv andmebaasiüksus.

API JSON-vastus võib vajada ettevalmistamist, enne kui sellest saab andmebaasiüksus: kontrolli selle struktuuri, identifikaatorit, partitsioonivõtit ja reserveeritud välju. Allpool olev ajalooline näide kujutab üht Microsofti Twitteri kontolt saadud ja dokumendina salvestatud säutsu.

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

Selles dokumendis pakuvad huvi järgmised väljad: `created_at`, `id`ja `text`.

See on **ajalooline Twitteri hetktõmmis aastast 2021**, mitte juhis tänapäevase X-i/Twitteri API kasutamiseks. API kontot pole vaja. Esitatud säutsuobjektide importimisel säilita nende string `id`, `text` ja `created_at`; jäta Cosmosi loodud väljad `_rid`, `_self`, `_etag`, `_attachments` ja `_ts` välja. Emulaator loob oma metaandmed ise.

## 🚀 Väljakutse


Kasuta kümmet ajaloolist kirjet failis `TwitterData.json` eraldi konteineris:

1. Tee JSON-failist eraldi töökoopia. Säilita igas objektis `id`, `text` ja `created_at`; eemalda eespool loetletud Cosmosi loodud väljad.
1. Vali **Uus konteiner**, vali olemasolev `SampleDB` andmebaas ja pane konteinerile nimeks `Tweets`.
1. Määra partitsioonivõtmeks `/id`. Veendu, et kasutad **kohalikku emulaatorit**, mitte arveldatavat Azure'i kontot.
1. Ava `Tweets` ja kasuta **Laadi üksus üles** puhastatud koopia importimiseks. Kui sinu emulaatori variandil puudub hulgilaadimine, kasuta iga objekti jaoks valikut **Uus üksus** .
1. Käivita `SELECT * FROM c` ja kontrolli, et seal oleks **kümme eraldi üksust**, ning igal neist oleks algne kordumatu string `id`. Ära salvesta välist massiivi ühe üksusena.

Proovi käivitada mõni SELECT-päring, et leida dokumendid, mille tekstiväljal leidub sõna Microsoft. Vihje: proovi kasutada märksõna [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Näidispäring: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Sobita siin näidatud suurtähtede ja väiketähtedega: kümnest esitatud säutsuobjektist kuus sisaldavad `Microsoft`. Kui emulaator pole saadaval, saad siiski JSON-i uurida ja rakendada samaväärset Pythoni filtrit (`'Microsoft' in item['text']`) andmete mõistmiseks, kuid see **ei valideeri** Cosmose päringu käivitamist.

### Valikuline käitusaegne valideerimine

Haldaja abiskript [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) teeb need impordid ja päringud juba töötavas **NoSQL-i** lõpp-punktis. Emulaatorirežiimis loob see kordumatu nimega valideerimisandmebaasi, kontrollib `/id` partitsioonivõtmeid ja dokumentide edasi-tagasi teisendamist ning kustutab seejärel ainult selle andmebaasi. Samuti kontrollib see, et duplikaatüksuse tagasilükkamisel saadakse HTTP 409 ja vigase päringu korral HTTP 400. See ei paigalda emulaatorit, loo Azure'i kontot ega valideeri Data Exploreri kasutajaliidest.

Paigalda hoidla juurkataloogis valikulised sõltuvused isoleeritud keskkonda:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Enne käivitamist määra `COSMOS_KEY` keskkonna kaudu privaatselt ning seadista `COSMOS_ENDPOINT` emulaatori HTTPS-i lõpp-punktiks (vaikimisi on selleks `https://localhost:8081/`). Järgi ametlikke sertifikaadi importimise juhiseid; `COSMOS_CA_BUNDLE` võib viidata usaldatud PEM-sertifikaatide komplektile. Ära kunagi lülita TLS-i kontrollimist välja ega salvesta võtmeid hoidlasse. Oodatavad arvud on **6 inimest, 4 alla 40-aastast, 10 säutsu ja 6 tõstutundlikku vastet sõnale Microsoft**. Puuduvad sõltuvused või seadistus teatatakse blokeeritud kontrollina, mitte õnnestumisena.

Pilve testimine on eraldi, selgesõnaliselt volitatud hooldaja töövoog ja kasutab **võtmeta Microsoft Entra autentimist**, mitte `COSMOS_KEY`. Volitatud hooldaja peab esmalt ette valmistama spetsiaalse `dsbeg-validate-*` NoSQL-konto, `dsbeg-validation-*` andmebaasi ja tühjad `Persons`/`Tweets` konteinerid partitsioonivõtmega `/id` Azure'i haldusliideste kaudu. Entra andmekihi õigused ei asenda andmebaaside ja konteinerite loomiseks vajalikke haldusõigusi. Kasutage [Cosmos DB natiivseid andmekihi rollide juhiseid](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), piirates sisseehitatud Data Contributor rolli kasutamist selle spetsiaalse andmebaasiga.

Pärast sisselogitud CLI-identiteedi ja tellimuse kinnitamist sisestage lõpp-punkt privaatselt ja käivitage:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

Selles režiimis impordib abifunktsioon ainult andmeid ja teeb nende kohta päringuid; see ei loo ettevalmistatud andmebaasi ega kustuta seda. Ressursi omanik peab kustutama spetsiaalse konto/ressursirühma `finally` puhastustoimingu käigus ning kontrollima sõltumatult, et seda enam pole, isegi kui valideerimine ebaõnnestub. Edukas API-aruanne ei tõenda, et puhastamine toimus. Ärge andke selle kontrolli jaoks kogu tellimust hõlmavaid õigusi.

Pilvetestimine võib põhjustada kulusid ja selle tulemus ei tõenda, et kohalik emulaator või selle kasutajaliides töötab. Tavalised pull request'id ei tohi pilveressursse ette valmistada ega saada Azure'i mandaate. Nendes saab käivitada standardteegi fikstuuri- ja isoleeritustestid, kasutades `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Ülevaade ja iseseisev õppimine

- Selles arvutustabelis on täiendavaid vormindusi ja funktsioone, mida see õppetund ei käsitle. Microsoftil on [suur dokumentatsiooni- ja videote kogu](https://support.microsoft.com/excel) Exceli kohta, kui soovite rohkem teada saada.

- See arhitektuuridokumentatsioon kirjeldab eri tüüpi mitterelatsiooniliste andmete omadusi: [Mitterelatsioonilised andmed ja NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB on pilvepõhine mitterelatsiooniline andmebaas, kuhu saab salvestada ka selles õppetunnis mainitud eri NoSQL-i tüüpe. Lisateavet nende tüüpide kohta leiate sellest [Cosmos DB Microsoft Learn moodulist](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Ülesanne

[Karastusjookide kasum](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->