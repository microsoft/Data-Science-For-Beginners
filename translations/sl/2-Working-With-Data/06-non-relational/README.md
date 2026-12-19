# Delo s podatki: nerelacijski podatki

|![ Sketchnote avtorja [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sl/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Delo s podatki NoSQL – _Sketchnote avtorja [@nitya](https://twitter.com/nitya)_ |

## [Preizkus pred lekcijo](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Podatki niso omejeni na relacijske zbirke podatkov. Ta lekcija se osredotoča na nerelacijske podatke in obravnava osnove preglednic ter NoSQL.

## Učni cilji in predpogoji

Nadgradite lekcijo 05 ter primerjajte tabelarične delovne zvezke z dokumenti JSON, izračunajte dobiček s sklici na celice in filtrirajte polja dokumentov. Za vajo s preglednico potrebujete Excel ali LibreOffice Calc. Izbirna vaja z lokalnim Cosmos DB ima spodaj navedene zahteve za posamezne platforme in ne zahteva naročnine Azure.

## Preglednice

Preglednice so znan način shranjevanja in raziskovanja podatkov, ne da bi morali najprej nastaviti zbirko podatkov. V tej lekciji boste spoznali njihove osnovne sestavne dele, formule in funkcije. Primeri uporabljajo Microsoft Excel; druge aplikacije za preglednice pogosto ponujajo podobne funkcije pod drugačnimi imeni.

![Prazen delovni zvezek Microsoft Excel z dvema delovnima listoma](../../../../translated_images/sl/parts-of-spreadsheet.120711c82aa18a45.webp)

Preglednica je datoteka, ki je dostopna v datotečnem sistemu računalnika, naprave ali v oblačnem datotečnem sistemu. Programska oprema je lahko na voljo v brskalniku ali kot aplikacija, ki jo je treba namestiti v računalnik ali prenesti kot aplikacijo. V Excelu so te datoteke znane tudi kot **delovni zvezki** in ta izraz bomo uporabljali tudi v nadaljevanju te lekcije.

Delovni zvezek vsebuje enega ali več **delovnih listov**, pri čemer je vsak označen z zavihkom. Delovni list vsebuje **celice**, v katerih so shranjene vrednosti ali formule. Celica je presečišče vrstice in stolpca: stolpci so označeni s črkami, vrstice pa s številkami. Na primer, `B3` je celica v stolpcu B in vrstici 3. Celice glave opisujejo pomen vrednosti v vrstici ali stolpcu.

Za vajo bomo uporabili priloženi primer inventarja, ki je bil prvotno na voljo prek spletnega mesta [Microsoft Templates](https://templates.office.com/).

### Upravljanje inventarja 

Datoteka preglednice z imenom »InventoryExample« je oblikovana preglednica elementov inventarja in vsebuje tri delovne liste z zavihki »Inventory List«, »Inventory Pick List« in »Bin Lookup«. Vrstica 4 delovnega lista Inventory List je glava, ki opisuje vrednost posamezne celice v stolpcu glave.

Odprite kopijo datoteke `InventoryExample.xltm` v Excelu z **onemogočenimi makri**. Pri vaji branja formul VBA ni potreben. V LibreOffice Calc si oglejte formule, vendar pričakujte nekaj razlik v oblikovanju; niti nalaganje datoteke niti ogled predpomnjene vrednosti ne potrjujeta ponovnega izračuna.

![Označena formula iz primera seznama inventarja v programu Microsoft Excel](../../../../translated_images/sl/formula-excel.ad1068c220892f5e.webp)

Včasih je vrednost celice odvisna od vrednosti drugih celic. Preglednica Inventory List beleži stroške vseh elementov v inventarju, toda kaj, če želimo poznati vrednost celotnega inventarja? [**Formule**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) izvajajo operacije nad podatki v celicah in se v tem primeru uporabljajo za izračun vrednosti inventarja. Ta preglednica je v stolpcu Inventory Value uporabila formulo za izračun vrednosti posameznega elementa tako, da je pomnožila količino pod glavo QTY in njegove stroške s celicami pod glavo COST. Če dvokliknete celico ali jo označite, se prikaže formula. Opazili boste, da se formule začnejo z enačajem, ki mu sledi izračun ali operacija. 

![Označena funkcija iz primera seznama inventarja v programu Microsoft Excel](../../../../translated_images/sl/function-excel.be2ae4feddc10ca0.webp)

Za seštevek stolpca Inventory Value uporabite Excelovo funkcijo [**SUM**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Funkcija je poimenovan izračun; njeni **argumenti** so vrednosti ali obsegi celic, ki jih uporablja. Na primer, `=SUM(D5:D10)` sešteje vrednosti v celicah od D5 do D10. V primeru inventarja si oglejte formulo v celici `B3` in preverite, katere celice z vrednostmi inventarja so vključene v seštevek.

## NoSQL

NoSQL je krovni izraz za različne načine shranjevanja nerelacijskih podatkov in ga lahko razumemo kot »ne-SQL«, »nerelacijski« ali »ne samo SQL«. Te vrste sistemov zbirk podatkov lahko razvrstimo v 4 vrste.

![Grafični prikaz shrambe ključ-vrednost s 4 različnimi številskimi ključi, povezanimi s 4 različnimi vrednostmi](../../../../translated_images/sl/kv-db.e8f2b75686bbdfcb.webp)
> Vir: [Michał Białecki Blog](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Ključ-vrednostne](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) zbirke podatkov povezujejo enolične ključe, ki so enolični identifikatorji, z vrednostmi. Ti pari so shranjeni z uporabo [razpršilne tabele](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) z ustrezno razpršilno funkcijo.


![Grafični prikaz shrambe grafov, ki prikazuje povezave med ljudmi, njihovimi zanimanji in lokacijami](../../../../translated_images/sl/graph-db.d13629152f79a9da.webp)
> Vir: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Grafne](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) zbirke podatkov opisujejo povezave v podatkih in so predstavljene kot zbirka vozlišč in povezav. Vozlišče predstavlja entiteto, torej nekaj, kar obstaja v resničnem svetu, na primer študenta ali bančni izpisek. Povezave predstavljajo razmerje med dvema entitetama. Vsako vozlišče in vsaka povezava imata lastnosti, ki zagotavljajo dodatne informacije o vozliščih in povezavah.

![Grafični prikaz stolpčne shrambe podatkov, ki prikazuje zbirko podatkov o strankah z dvema družinama stolpcev, imenovanima Identity in Contact Info](../../../../translated_images/sl/columnar-db.ffcfe73c3e9063a8.webp)

[Stolpčne](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) shrambe podatke organizirajo v stolpce in vrstice, podobno kot relacijska podatkovna struktura, vendar je vsak stolpec razdeljen v skupine, imenovane družine stolpcev. Vsi podatki v enem stolpcu so povezani in jih je mogoče pridobiti ter spremeniti kot eno enoto. 


### Shrambe dokumentov z Azure Cosmos DB 

[Dokumentne](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) shrambe temeljijo na konceptu shrambe ključ-vrednost in so sestavljene iz niza polj in objektov. V tem razdelku bomo raziskali dokumentne zbirke podatkov z emulatorjem Cosmos DB. 

Azure Cosmos DB for NoSQL shranjuje dokumente JSON in podpira poizvedovalni jezik, podoben SQL-u. `SELECT` in `WHERE` bosta znana iz [prejšnje lekcije](../05-relational-databases/README.md), vendar ne gre za isti narečje SQL-a ali relacijski model. Na primer, združevanja v Cosmos DB potekajo znotraj elementa, ne med vsebniki, kot pri relacijskih združevanjih med tabelami. Z lokalnim emulatorjem Cosmos DB bomo vadili uvoz dokumentov in poizvedbe.

Dokument je zbirka polj in vrednosti objektov, pri čemer polja opisujejo, kaj predstavlja vrednost objekta. Spodaj je primer dokumenta.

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

Polja, ki nas zanimajo v tem dokumentu, so: `firstname`, `id`, in `age`. Preostala polja s podčrtaji je ustvaril Cosmos DB.

#### Raziskovanje podatkov z emulatorjem Cosmos DB

Lokalno uporabite **Azure Cosmos DB for NoSQL** emulator, ne plačljivega računa Azure. V [uradnih navodilih za namestitev](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) je na voljo namestitveni program za Windows (64-bitni Windows 10/11 ali Windows Server 2019, namestitev s skrbniškimi pravicami, vsaj 2 GB RAM-a in 10 GB prostora na disku). Upoštevajte ta navodila za zagon emulatorja in odprite njegov lokalni Raziskovalec podatkov. Namestite ga samo v računalnik, v katerem imate dovoljenje za spreminjanje potrdil in pravil požarnega zidu.

Linux/uporabniki macOS pa naj pregledajo [različice emulatorja in njihove omejitve](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) ter [dokumentacijo emulatorja za Linux](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), namesto da predpostavljajo, da navodila za Windows delujejo brez sprememb. Različice se razlikujejo po podprtih platformah in funkcijah. Upoštevajte navodila za uvoz potrdil; ne onemogočite preverjanja TLS. Ta izvorna navodila so bila pregledana decembra 2026; uporabniški vmesnik emulatorja med to osvežitvijo ni bil preizkušen.

Emulator odpre okno brskalnika, kjer lahko z raziskovalnim pogledom pregledujete dokumente.

![Raziskovalni pogled emulatorja Cosmos DB](../../../../translated_images/sl/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Ustvarite lokalno zbirko podatkov z imenom `SampleDB` in vsebnik z imenom `Persons` s ključem particije `/id`. Vsebnik hrani dokumente. Za ponovljive rezultate uporabite šest zapisov iz `PersonsData.json`, **ne** nabora podatkov, ki je odvisen od različice in je na voljo z možnostjo »Začni z vzorčnimi podatki«. Z možnostjo **Nov element**, prilepite po en objekt in dodajte enoličen niz `id` (`"person-1"` do `"person-6"`), nato pa ga shranite. Ne kopirajte zunanjega polja JSON kot enega samega elementa. Če uporabljate uporabniški vmesnik za množični prenos, preverite, ali uvozi šest ločenih dokumentov ter ustvari ali ohrani enolične nize ID-jev.

![Raziskovanje vzorčnih podatkov v emulatorju Cosmos DB](../../../../translated_images/sl/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Poizvedovanje po podatkih dokumentov z emulatorjem Cosmos DB

Po vzorčnih podatkih lahko poizvedujemo tudi tako, da kliknemo nov gumb SQL Query, (drugi gumb z leve).

`SELECT * FROM c` ki vrne vse dokumente v vsebniku. Dodajmo še pogoj where in poiščimo vse, ki so mlajši od 40 let.

`SELECT * FROM c where c.age < 40`

 ![Izvajanje poizvedbe SELECT nad vzorčnimi podatki v emulatorju Cosmos DB za iskanje dokumentov, katerih vrednost polja age je manjša od 40](../../../../translated_images/sl/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Pri šestih priloženih osebah poizvedba vrne **štiri** dokumente: Christophe, Prema, Arthur in Zoe. Starejši posnetek zaslona prikazuje drugačen vzorec; vaš rezultat mora ustrezati priloženim zapisom.

#### JSON in dokumenti

JSON predstavlja objekte, polja in primitivne vrednosti. Datoteka `PersonsData.json` vsebuje šest zgoraj uporabljenih objektov. Pred uvozom preverite enolične nize ID-jev in ključ particije; odgovor JSON ni samodejno veljaven element zbirke podatkov.

Odgovor API-ja v obliki JSON bo morda treba pripraviti, preden postane element zbirke podatkov: preverite njegovo strukturo, identifikator, ključ particije in rezervirana polja. Spodnji zgodovinski primer predstavlja en tvit, pridobljen iz Microsoftovega računa na Twitterju in shranjen kot dokument.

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

Polja, ki nas zanimajo v tem dokumentu, so: `created_at`, `id`, in `text`.

To je **zgodovinski posnetek Twitterja iz leta 2021**, in ne navodilo za klic današnjega/API-ja Twitter X. Račun API-ja ni potreben. Pri uvozu priloženih objektov tvitov ohranite njihove nize `id`, `text` in `created_at`; izpustite metapodatke, ki jih ustvari Cosmos, `_rid`, `_self`, `_etag`, `_attachments` ter `_ts` polja. Emulator ustvari lastne metapodatke.

## 🚀 Izziv


Uporabite deset zgodovinskih zapisov v datoteki `TwitterData.json` v ločenem vsebniku:

1. Ustvarite ločeno delovno kopijo datoteke JSON. V vsakem objektu ohranite `id`, `text` in `created_at`; odstranite zgoraj navedena polja, ki jih ustvari Cosmos.
1. Izberite **Nov vsebnik**, izberite obstoječo `SampleDB` zbirko podatkov in poimenujte vsebnik `Tweets`.
1. Nastavite ključ particije na `/id`. Prepričajte se, da uporabljate **lokalni emulator**, in ne plačljivega računa Azure.
1. Odprite `Tweets` in uporabite možnost **Naloži element** za uvoz očiščene kopije. Če vaša različica emulatorja ne omogoča množičnega prenosa, za vsak objekt uporabite možnost **Nov element** .
1. Zaženite `SELECT * FROM c` in preverite **deset ločenih elementov**, z vsakim izvirnim enoličnim nizom `id`. Zunanjega polja ne shranite kot en sam element.

Poskusite izvesti nekaj poizvedb select in poiskati dokumente, ki v besedilnem polju vsebujejo Microsoft. Namig: poskusite uporabiti ključno besedo [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Referenčna poizvedba: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Ujemajte velikost črk, kot je prikazana tukaj: šest od desetih priloženih objektov tvitov vsebuje `Microsoft`. Če emulator ni na voljo, lahko še vedno pregledate JSON in uporabite enakovredno filtriranje v Pythonu (`'Microsoft' in item['text']`) za razumevanje podatkov, vendar to **ne potrjuje** izvajanja poizvedbe Cosmos.

### Izbirno preverjanje med izvajanjem

Pomožni program vzdrževalca [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) izvede te uvoze in poizvedbe v že zagnani končni točki **NoSQL** . V načinu emulatorja ustvari enolično poimenovano zbirko podatkov za preverjanje, preveri `/id` ključe particij in povratno branje dokumentov, nato pa izbriše samo to zbirko podatkov. Preveri tudi, ali je podvojen element zavrnjen z napako HTTP 409 in nepravilna poizvedba z napako HTTP 400. Ne namesti emulatorja, ne ustvari računa Azure in ne preveri uporabniškega vmesnika Raziskovalca podatkov.

V korenu repozitorija namestite izbirne odvisnosti v izolirano okolje:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Pred zagonom posredujte `COSMOS_KEY` zasebno prek okolja in nastavite `COSMOS_ENDPOINT` na končno točko HTTPS svojega emulatorja (privzeta vrednost je `https://localhost:8081/`). Upoštevajte uradna navodila za uvoz potrdila; `COSMOS_CA_BUNDLE` lahko kaže na zaupanja vreden sveženj potrdil PEM. Nikoli ne onemogočite preverjanja TLS in ne objavite ključev. Pričakovano število je: **6 oseb, 4 mlajše od 40 let, 10 tvitov in 6 ujemanj za Microsoft, občutljivih na velikost črk**. Manjkajoče odvisnosti ali konfiguracija pomenijo, da je preverjanje blokirano, ne pa uspešno.

Preizkušanje v oblaku je ločena, izrecno odobrena pot za vzdrževalce in uporablja **preverjanje pristnosti Microsoft Entra brez ključa**, ne `COSMOS_KEY`Pooblaščeni vzdrževalec mora najprej pripraviti namenski `dsbeg-validate-*` račun NoSQL, `dsbeg-validation-*` bazo in prazne `Persons`/`Tweets` vsebnike z razdelitvenim ključem `/id` prek Azurejevih API-jev za upravljanje. Dovoljenja Entra za podatkovno ravnino ne nadomeščajo dovoljenj za upravljanje, potrebnih za ustvarjanje baz podatkov in vsebnikov. Uporabite [uradna navodila za vloge podatkovne ravnine Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), pri čemer vgrajeno vlogo Data Contributor omejite na to namensko bazo podatkov.

Ko potrdite identiteto prijavljenega uporabnika v CLI-ju in naročnino, zasebno posredujte končno točko in zaženite:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

V tem načinu pomočnik samo uvaža podatke in po njih poizveduje; pripravljene baze podatkov ne ustvari ali izbriše. Lastnik vira mora izbrisati namenski račun/skupino virov v `finally` postopku čiščenja in neodvisno preveriti, da vira ni več, tudi če preverjanje ne uspe. Uspešno poročilo API-ja ne potrjuje, da je bilo čiščenje izvedeno. Za to preverjanje nikoli ne dodeljujte dovoljenj za celotno naročnino.

Preizkušanje v oblaku lahko povzroči stroške, njegov rezultat pa ne dokazuje, da lokalni emulator ali njegov uporabniški vmesnik deluje. Običajne zahteve za spajanje ne smejo ustvarjati virov v oblaku ali prejemati poverilnic Azure. Lahko izvajajo teste s standardno knjižnico in teste izolacije z uporabo `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Ponavljanje in samostojno učenje

- Ta preglednica vključuje dodatno oblikovanje in funkcije, ki jih ta lekcija ne obravnava. Microsoft ima [obsežno zbirko dokumentacije in videoposnetkov](https://support.microsoft.com/excel) o Excelu, če vas zanima več.

- Ta arhitekturna dokumentacija podrobno opisuje značilnosti različnih vrst nerelacijskih podatkov: [Nerelacijski podatki in NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB je nerelacijska zbirka podatkov v oblaku, v kateri je mogoče shranjevati tudi različne vrste podatkov NoSQL, omenjene v tej lekciji. Več o teh vrstah lahko izveste v tem [učnem modulu Microsoft Learn o Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Naloga

[Dobiček od sode](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->