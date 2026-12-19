# Tietojen käsittely: ei-relationaaliset tiedot

|![ Sketchnoten tekijä [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fi/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|NoSQL-tietojen käsittely – _Sketchnoten tekijä [@nitya](https://twitter.com/nitya)_ |

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Tietoja ei tallenneta ainoastaan relaatiotietokantoihin. Tässä oppitunnissa käsitellään ei-relationaalisia tietoja sekä taulukkolaskennan ja NoSQL:n perusteita.

## Oppimistavoitteet ja esitiedot

Jatka oppitunnin 05 pohjalta vertailemalla taulukkomuotoisia työkirjoja JSON-dokumentteihin, laskemalla voittoa soluviittausten avulla ja suodattamalla dokumenttikenttiä. Taulukkolaskentaharjoitus vaatii Excelin tai LibreOffice Calcin. Valinnainen paikallinen Cosmos DB -harjoitus edellyttää alla mainittuja alustakohtaisia vaatimuksia, eikä siihen tarvita Azure-tilausta.

## Taulukkolaskenta

Taulukkolaskenta on tuttu tapa tallentaa ja tutkia tietoja ilman, että tietokanta täytyy ensin ottaa käyttöön. Tässä oppitunnissa opit sen perusosat, kaavat ja funktiot. Esimerkeissä käytetään Microsoft Exceliä; muissa taulukkolaskentasovelluksissa on usein vastaavia ominaisuuksia eri nimillä.

![Tyhjä Microsoft Excel -työkirja, jossa on kaksi laskentataulukkoa](../../../../translated_images/fi/parts-of-spreadsheet.120711c82aa18a45.webp)

Taulukkolaskentatiedosto on tiedosto, joka on käytettävissä tietokoneen, laitteen tai pilvipohjaisen tiedostojärjestelmän tiedostojärjestelmässä. Ohjelmisto voi toimia selaimessa tai olla tietokoneelle asennettava ohjelma tai sovelluksena ladattava sovellus. Excelissä näitä tiedostoja kutsutaan myös **työkirjoiksi** ja tätä nimitystä käytetään tämän oppitunnin loppuosassa.

Työkirja sisältää yhden tai useamman **laskentataulukon**, joista jokainen on merkitty välilehdellä. Laskentataulukko sisältää **soluja**, joihin tallennetaan arvoja tai kaavoja. Solu on rivin ja sarakkeen leikkauskohta: sarakkeet merkitään kirjaimilla ja rivit numeroilla. Esimerkiksi `B3` on sarakkeen B ja rivin 3 solu. Otsikkosolut kuvaavat rivin tai sarakkeen arvojen merkitystä.

Näiden käsitteiden harjoitteluun käytämme mukana toimitettua varastoesimerkkiä, joka on alun perin jaettu sivustolla [Microsoft Templates](https://templates.office.com/).

### Varaston hallinta 

"InventoryExample"-niminen taulukkolaskentatiedosto sisältää muotoillun luettelon varaston tuotteista ja kolme laskentataulukkoa, joiden välilehtien nimet ovat "Inventory List", "Inventory Pick List" ja "Bin Lookup". Inventory List -laskentataulukon rivi 4 on otsakerivi, joka kuvaa otsakesarakkeen kunkin solun arvoa.

Avaa kopio tiedostosta `InventoryExample.xltm` Excelissä siten, että **makrot eivät ole käytössä**. Kaavojen tarkasteluharjoitus ei vaadi VBA:ta. LibreOffice Calcissa voit tarkastella kaavoja, mutta muotoilu voi poiketa hieman; tiedoston lataaminen tai välimuistissa olevan arvon tarkastelu ei varmista uudelleenlaskentaa.

![Korostettu kaava esimerkkivarastoluettelossa Microsoft Excelissä](../../../../translated_images/fi/formula-excel.ad1068c220892f5e.webp)

Joskus solun arvo riippuu muiden solujen arvoista. Inventory List -taulukossa seurataan varaston jokaisen tuotteen kustannusta, mutta entä jos haluamme tietää koko varaston arvon? [**Kaavat**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) suorittavat toimintoja solujen tiedoilla. Tässä esimerkissä kaavalla lasketaan varaston arvo. Taulukossa Inventory Value -sarakkeessa käytettiin kaavaa kunkin tuotteen arvon laskemiseen kertomalla QTY-otsikon alla oleva määrä COST-otsikon alla olevien solujen kustannuksilla. Solun kaksoisnapsauttaminen tai korostaminen näyttää kaavan. Huomaat, että kaavat alkavat yhtäsuuruusmerkillä, jota seuraa laskutoimitus tai muu toiminto. 

![Korostettu funktio esimerkkivarastoluettelossa Microsoft Excelissä](../../../../translated_images/fi/function-excel.be2ae4feddc10ca0.webp)

Laske Inventory Value -sarakkeen summa Excelin [**SUM-funktiolla**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Funktio on nimetty laskutoimitus; sen **argumentit** ovat sen käyttämät arvot tai solualueet. Esimerkiksi `=SUM(D5:D10)` laskee yhteen solujen D5–D10 arvot. Tarkastele varastoesimerkissä kaavaa solussa `B3` nähdäksesi, mitkä varaston arvosolut sisältyvät summaan.

## NoSQL

NoSQL on kattotermi erilaisille tavoille tallentaa ei-relationaalisia tietoja, ja sen voi tulkita tarkoittavan ”non-SQL”, ”non-relational” tai ”not only SQL”. Tämäntyyppiset tietokantajärjestelmät voidaan jakaa neljään tyyppiin.

![Kaaviokuva avain-arvotietovarastosta: neljä yksilöllistä numeromuotoista avainta liittyy neljään eri arvoon](../../../../translated_images/fi/kv-db.e8f2b75686bbdfcb.webp)
> Lähde: [Michał Białecki Blog](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Avain-arvo](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) tietokannoissa yksilölliset avaimet eli arvoon liittyvät yksilölliset tunnisteet muodostavat pareja. Nämä parit tallennetaan käyttämällä [hajautustaulua](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) ja sopivaa hajautusfunktiota.


![Kaaviokuva graafitietovarastosta, jossa näkyvät ihmisten, heidän kiinnostuksenkohteidensa ja sijaintiensa väliset suhteet](../../../../translated_images/fi/graph-db.d13629152f79a9da.webp)
> Lähde: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Graafi](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) tietokannat kuvaavat tietojen välisiä suhteita, ja ne esitetään solmujen ja särmien kokoelmana. Solmu edustaa entiteettiä eli jotakin todellisessa maailmassa olemassa olevaa, kuten opiskelijaa tai tiliotetta. Särmät kuvaavat kahden entiteetin välistä suhdetta. Jokaisella solmulla ja särmällä on ominaisuuksia, jotka antavat lisätietoja solmuista ja särmistä.

![Kaaviokuva saraketietovarastosta: asiakastietokanta, jossa on kaksi sarakeperhettä, Identity ja Contact Info](../../../../translated_images/fi/columnar-db.ffcfe73c3e9063a8.webp)

[Sarakepohjaiset](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) tietovarastot järjestävät tiedot sarakkeisiin ja riveihin relaatiotietorakenteen tavoin, mutta jokainen sarake on jaettu ryhmiin, joita kutsutaan sarakeperheiksi. Saman sarakkeen kaikki tiedot kuuluvat samaan ryhmään, ja niitä voidaan noutaa ja muuttaa yhtenä kokonaisuutena. 


### Dokumenttitietovarastot Azure Cosmos DB:n avulla 

[Dokumentti](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) tietovarastot perustuvat avain-arvotietovaraston käsitteeseen ja koostuvat kenttien ja objektien sarjasta. Tässä osiossa tarkastellaan dokumenttitietokantoja Cosmos DB -emulaattorin avulla. 

Azure Cosmos DB for NoSQL tallentaa JSON-dokumentteja ja tukee SQL:n kaltaista kyselykieltä. `SELECT` ja `WHERE` tulee tutuksi [edellisestä oppitunnista](../05-relational-databases/README.md), mutta kyseessä ei ole sama SQL-murre eikä relaatiomalli. Esimerkiksi Cosmos DB:n liitokset toimivat yksittäisen tietoyksikön sisällä, eivät säilöjen välillä kuten relaatioliitokset taulujen välillä. Harjoittelemme dokumenttien tuontia ja kyselyjä paikallisella Cosmos DB Emulatorilla.

Dokumentti on kenttien ja objektien arvojen kokoelma, jossa kentät kuvaavat, mitä objektin arvo esittää. Alla on esimerkki dokumentista.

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

Tässä dokumentissa kiinnostavat kentät ovat: `firstname`, `id`ja `age`. Muut alaviivalla alkavat kentät ovat Cosmos DB:n luomia.

#### Tietojen tutkiminen Cosmos DB Emulatorilla

Käytä paikallisesti **Azure Cosmos DB for NoSQL** -emulaattoria, älä maksullista Azure-tiliä. Emulaattorin [virallisessa asennusoppaassa](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) on Windows-asennusohjelma (64-bittiseen Windows 10- tai/11-käyttöjärjestelmään tai Windows Server 2019:ään. Asennus vaatii järjestelmänvalvojan oikeudet, vähintään 2 Gt RAM-muistia ja 10 Gt levytilaa). Käynnistä emulaattori ja avaa sen paikallinen Data Explorer oppaan ohjeiden mukaan. Asenna se vain koneeseen, jossa sinulla on oikeus muuttaa varmenteita ja palomuurisääntöjä.

Linux- ja/macOS-käyttäjien kannattaa tutustua [emulaattorivaihtoehtoihin ja niiden rajoituksiin](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) sekä [Linux-emulaattorin dokumentaatioon](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), sen sijaan että olettaisi Windows-ohjeiden toimivan sellaisinaan. Vaihtoehdot eroavat toisistaan alustojen ja ominaisuustuen osalta. Noudata varmenteen tuontiohjeita; älä poista TLS-tarkistusta käytöstä. Nämä lähdeohjeet tarkistettiin joulukuussa 2026; emulaattorin käyttöliittymää ei testattu tässä päivityksessä.

Emulaattori avaa selainikkunan, jossa Explorer-näkymässä voi tutkia dokumentteja.

![Cosmos DB Emulatorin Explorer-näkymä](../../../../translated_images/fi/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Luo paikallinen tietokanta nimeltä `SampleDB` ja säilö nimeltä `Persons` ja määritä osioavaimeksi `/id`. Säilö sisältää dokumentteja. Jotta tulokset voidaan toistaa, käytä kuutta tietuetta, jotka löytyvät tiedostosta `PersonsData.json`, **älä** versiosta riippuvaista ”Start with Sample” -aineistoa. Valitse **New Item**, ja liitä yksi objekti kerrallaan. Lisää yksilöllinen merkkijono `id` (`"person-1"` ja `"person-6"`), ja tallenna. Älä kopioi ulompaa JSON-taulukkoa yhdeksi tietoyksiköksi. Jos käytät joukkolatauksen käyttöliittymää, varmista, että se tuo kuusi erillistä dokumenttia ja luo tai säilyttää yksilölliset merkkijonotunnukset.

![Esimerkkitietojen tutkiminen Cosmos DB Emulatorissa](../../../../translated_images/fi/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Dokumenttitietojen kysely Cosmos DB Emulatorilla

Voimme tehdä kyselyn myös esimerkkitiedoista napsauttamalla uutta SQL Query -painiketta (toista painiketta vasemmalta).

`SELECT * FROM c` palauttaa kaikki säilön dokumentit. Lisätään where-ehto ja etsitään kaikki alle 40-vuotiaat.

`SELECT * FROM c where c.age < 40`

 ![SELECT-kyselyn suorittaminen Cosmos DB Emulatorin esimerkkitiedoilla alle 40-vuotiaiden dokumenttien löytämiseksi](../../../../translated_images/fi/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Mukana toimitetuista kuudesta henkilöstä kysely palauttaa **neljä** dokumenttia: Christophe, Prema, Arthur ja Zoe. Vanhemmassa kuvakaappauksessa näkyy eri esimerkkiaineisto; tuloksesi pitäisi vastata mukana toimitettuja tietueita.

#### JSON ja dokumentit

JSON esittää objekteja, taulukoita ja primitiivisiä arvoja. Tiedosto `PersonsData.json` sisältää yllä käytetyt kuusi objektia. Varmista yksilölliset merkkijonotunnukset ja osioavain ennen tuontia; JSON-vastaus ei automaattisesti ole kelvollinen tietokantatietue.

Rajapinnan JSON-vastaus voi vaatia valmistelua ennen kuin siitä tulee tietokantatietue: tarkista sen rakenne, tunniste, osioavain ja varatut kentät. Alla oleva historiallinen esimerkki esittää yhden Microsoftin Twitter-tililtä haetun twiitin, joka tallennettiin dokumenttina.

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

Tässä dokumentissa kiinnostavat kentät ovat: `created_at`, `id`ja `text`.

Tämä on **historiallinen Twitter-tilannekuva vuodelta 2021**, ei ohje kutsua nykyistä X:n/Twitter-rajapintaa. Rajapintatiliä ei tarvita. Säilytä toimitettujen twiittiobjektien merkkijonomuotoiset `id`, `text` ja `created_at`-kentät; jätä Cosmosin luomat `_rid`, `_self`, `_etag`, `_attachments` ja `_ts` kentät pois. Emulaattori luo omat metatietonsa.

## 🚀 Haaste


Käytä kymmentä historiallista tietuetta tiedostossa `TwitterData.json` erillisessä säilössä:

1. Tee JSON-tiedostosta erillinen työkopio. Säilytä kussakin objektissa kentät `id`, `text` ja `created_at`; poista yllä luetellut Cosmosin luomat kentät.
1. Valitse **New Container**, valitse aiemmin luotu `SampleDB` tietokanta ja nimeä säilö `Tweets`.
1. Määritä osioavaimeksi `/id`. Varmista, että käytössä on **paikallinen emulaattori**, eikä laskutettava Azure-tili.
1. Avaa `Tweets` ja tuo siistitty kopio valitsemalla **Upload Item** . Jos emulaattoriversiossasi ei ole joukkolatausta, käytä kunkin objektin kohdalla toimintoa **New Item** .
1. Suorita `SELECT * FROM c` ja varmista, että mukana on **kymmenen erillistä tietuetta**, ja että jokaisella on alkuperäinen yksilöllinen merkkijonomuotoinen `id`. Älä tallenna ulompaa taulukkoa yhtenä tietueena.

Kokeile suorittaa muutama SELECT-kysely ja etsi dokumentit, joiden tekstikentässä esiintyy Microsoft. Vihje: kokeile käyttää [LIKE-avainsanaa](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Viitekysely: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Käytä tässä näkyvää kirjainkokoa: kymmenestä toimitetusta twiittiobjektista kuusi sisältää `Microsoft`. Jos emulaattori ei ole käytettävissä, voit silti tutkia JSON-tietoja ja käyttää vastaavaa Python-suodatusta (`'Microsoft' in item['text']`) ymmärtääksesi tietoja, mutta tämä **ei vahvista** Cosmos-kyselyn suorittamista.

### Valinnainen ajonaikainen validointi

Ylläpitäjän apuohjelma [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) suorittaa nämä tuonnit ja kyselyt jo käynnissä olevaa **NoSQL-** päätepistettä vasten. Emulaattoritilassa se luo yksilöllisesti nimetyn validointitietokannan, tarkistaa `/id` osioavaimet ja dokumenttien edestakaisen käsittelyn ja poistaa sitten vain kyseisen tietokannan. Se tarkistaa myös, että kaksoiskappaleen lisääminen hylätään HTTP 409 -virheellä ja virheellinen kysely HTTP 400 -virheellä. Se ei asenna emulaattoria, luo Azure-tiliä eikä validoi Data Explorerin käyttöliittymää.

Asenna valinnaiset riippuvuudet eristettyyn ympäristöön repositorion juuresta:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Anna ennen suorittamista `COSMOS_KEY` yksityisesti ympäristömuuttujan kautta ja aseta `COSMOS_ENDPOINT` emulaattorisi HTTPS-päätepisteeksi ((oletusarvo on `https://localhost:8081/`)). Noudata virallisia varmenteen tuontiohjeita; `COSMOS_CA_BUNDLE` voi osoittaa luotettujen PEM-varmenteiden nippuun. Älä koskaan poista TLS-varmennusta käytöstä tai tallenna avaimia versionhallintaan. Odotetut lukumäärät ovat **6 henkilöä, 4 alle 40-vuotiasta, 10 twiittiä ja 6 kirjainkoon huomioivaa Microsoft-osumaa**. . Puuttuvat riippuvuudet tai määritykset ilmoittavat tarkistuksen estymisestä, eivät sen läpäisemisestä.

Pilvitestaus on erillinen, nimenomaisesti valtuutettu ylläpitäjän toimintatapa, jossa käytetään **avaimetonta Microsoft Entra -todennusta**, ei `COSMOS_KEY`. Valtuutetun ylläpitäjän on ensin valmisteltava erillinen `dsbeg-validate-*` NoSQL-tili, `dsbeg-validation-*` tietokanta ja tyhjät `Persons`/`Tweets` säilöt, joissa on osioavain `/id` Azuren hallintarajapintojen kautta. Entra-tietotason käyttöoikeudet eivät korvaa tietokantojen ja säilöjen luomiseen tarvittavia hallintaoikeuksia. Käytä [Cosmos DB:n natiivia tietotason roolia koskevia ohjeita](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control)ja rajaa sisäänrakennetun Data Contributor -roolin käyttö kyseiseen tietokantaan.

Kun olet varmistanut sisäänkirjautuneen CLI-identiteetin ja tilauksen, anna päätepiste yksityisesti ja suorita:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

Tässä tilassa apuohjelma ainoastaan tuo ja kyselee tietoja; se ei luo eikä poista valmisteltua tietokantaa. Resurssin omistajan on poistettava erillinen tili/resurssiryhmän `finally` siivouspolussa ja varmistettava itsenäisesti, ettei resurssia enää ole, myös silloin, kun validointi epäonnistuu. Onnistunut API-raportti ei todista, että siivous on tehty. Älä koskaan myönnä tätä tarkistusta varten koko tilauksen laajuisia käyttöoikeuksia.

Pilvitestauksesta voi aiheutua kustannuksia, eikä sen tulos todista, että paikallinen emulaattori tai sen käyttöliittymä toimii. Tavalliset pull requestit eivät saa luoda pilviresursseja eivätkä saada Azure-tunnistetietoja. Niissä voidaan suorittaa vakiokirjastoa hyödyntävä fixture-testi ja eristystestit käyttäen `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Luennon jälkeinen tietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Kertaus ja itsenäinen opiskelu

- Tässä taulukkolaskentatiedostossa on joitakin lisämuotoiluja ja toimintoja, joita tällä oppitunnilla ei käsitellä. Microsoftilla on [laaja valikoima dokumentaatiota ja videoita](https://support.microsoft.com/excel) Excelistä, jos haluat oppia lisää.

- Tässä arkkitehtuuridokumentaatiossa kuvataan erityyppisten ei-relationaalisten tietojen ominaisuuksia: [Ei-relationaaliset tiedot ja NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB on pilvipohjainen ei-relationaalinen tietokanta, johon voidaan tallentaa myös tässä oppitunnissa mainittuja erilaisia NoSQL-tyyppejä. Lue lisää näistä tyypeistä tässä [Cosmos DB:n Microsoft Learn -moduulissa](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Tehtävä

[Limsojen tuotot](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->