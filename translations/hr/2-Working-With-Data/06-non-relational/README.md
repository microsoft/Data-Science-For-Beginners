# Rad s podacima: nerelacijski podaci

|![ Sketchnote izradio [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hr/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Rad s NoSQL podacima – _Sketchnote izradio [@nitya](https://twitter.com/nitya)_ |

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Podaci nisu ograničeni na relacijske baze podataka. Ova se lekcija bavi nerelacijskim podacima te donosi osnove proračunskih tablica i NoSQL-a.

## Ciljevi učenja i preduvjeti

Nadovežite se na lekciju 05 i usporedite tablične radne knjige s JSON dokumentima, izračunajte dobit pomoću referenci na ćelije i filtrirajte polja dokumenata. Za vježbu s proračunskim tablicama potreban je Excel ili LibreOffice Calc. Neobavezna vježba s lokalnim Cosmos DB-om ima preduvjete specifične za platformu navedene u nastavku i ne zahtijeva pretplatu na Azure.

## Proračunske tablice

Proračunske tablice poznat su način pohrane i istraživanja podataka bez prethodnog postavljanja baze podataka. U ovoj ćete lekciji naučiti njihove osnovne komponente, formule i funkcije. Primjeri koriste Microsoft Excel; druge aplikacije za proračunske tablice često nude slične značajke pod drugim nazivima.

![Prazna radna knjiga programa Microsoft Excel s dva radna lista](../../../../translated_images/hr/parts-of-spreadsheet.120711c82aa18a45.webp)

Proračunska tablica datoteka je kojoj se može pristupiti u datotečnom sustavu računala, uređaja ili sustava datoteka u oblaku. Sam softver može se koristiti u pregledniku ili biti aplikacija koju treba instalirati na računalo ili preuzeti kao aplikaciju. U Excelu se te datoteke nazivaju i **radne knjige** i ta će se terminologija koristiti u ostatku ove lekcije.

Radna knjiga sadrži jedan ili više **radnih listova**, od kojih je svaki označen karticom. Radni list sadrži **ćelije**, u kojima se nalaze vrijednosti ili formule. Ćelija je sjecište retka i stupca: stupci su označeni slovima, a retci brojevima. Na primjer, `B3` je ćelija u stupcu B, retku 3. Ćelije zaglavlja opisuju značenje vrijednosti u retku ili stupcu.

Za vježbu ovih koncepata poslužit ćemo se priloženim primjerom zaliha, izvorno distribuiranim putem [Microsoft Templates](https://templates.office.com/).

### Upravljanje zalihama 

Datoteka proračunske tablice nazvana "InventoryExample" oblikovana je tablica stavki na zalihi koja sadrži tri radna lista s karticama "Inventory List", "Inventory Pick List" i "Bin Lookup". Četvrti redak radnog lista Inventory List zaglavlje je koje opisuje vrijednost svake ćelije u stupcu zaglavlja.

Otvorite kopiju datoteke `InventoryExample.xltm` u programu Excel s **onemogućenim makronaredbama**. Za vježbu čitanja formula nije potreban VBA. U LibreOffice Calcu pregledajte formule, ali očekujte neke razlike u oblikovanju; ni učitavanje datoteke ni prikaz predmemorirane vrijednosti ne potvrđuju ponovni izračun.

![Istaknuta formula iz primjera popisa zaliha u programu Microsoft Excel](../../../../translated_images/hr/formula-excel.ad1068c220892f5e.webp)

Ponekad vrijednost ćelije ovisi o vrijednostima drugih ćelija. Proračunska tablica Inventory List prati trošak svake stavke na zalihi, no što ako trebamo znati vrijednost svih stavki na zalihi? [**Formule**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) izvode operacije nad podacima u ćelijama i u ovom se primjeru koriste za izračun vrijednosti zaliha. Ova je proračunska tablica u stupcu Inventory Value koristila formulu za izračun vrijednosti svake stavke množenjem količine ispod zaglavlja QTY s troškom ispod zaglavlja COST. Dvostrukim klikom na ćeliju ili njezinim označavanjem prikazuje se formula. Primijetit ćete da formule počinju znakom jednakosti, iza kojeg slijedi izračun ili operacija. 

![Istaknuta funkcija iz primjera popisa zaliha u programu Microsoft Excel](../../../../translated_images/hr/function-excel.be2ae4feddc10ca0.webp)

Za zbrajanje stupca Inventory Value upotrijebite Excelovu funkciju [**SUM**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Funkcija je imenovani izračun; njezini su **argumenti** vrijednosti ili rasponi ćelija koje koristi. Na primjer, `=SUM(D5:D10)` zbraja vrijednosti u ćelijama D5 do D10. U primjeru zaliha pregledajte formulu u `B3` da biste vidjeli koje ćelije s vrijednostima zaliha ulaze u taj zbroj.

## NoSQL

NoSQL je krovni pojam za različite načine pohrane nerelacijskih podataka i može se tumačiti kao "non-SQL", "non-relational" ili "not only SQL". Te se vrste sustava baza podataka mogu podijeliti u četiri kategorije.

![Grafički prikaz spremišta podataka ključ-vrijednost s četiri jedinstvena brojčana ključa povezana s četiri različite vrijednosti](../../../../translated_images/hr/kv-db.e8f2b75686bbdfcb.webp)
> Izvor: [Blog Michała Białeckog](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Ključ-vrijednost](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) baze podataka povezuju jedinstvene ključeve, odnosno jedinstvene identifikatore, s vrijednostima. Ti se parovi pohranjuju pomoću [hash tablice](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) s odgovarajućom funkcijom raspršivanja.


![Grafički prikaz spremišta podataka u obliku grafa koji prikazuje odnose između ljudi, njihovih interesa i lokacija](../../../../translated_images/hr/graph-db.d13629152f79a9da.webp)
> Izvor: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Grafne](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) baze podataka opisuju odnose među podacima i prikazuju se kao skup čvorova i bridova. Čvor predstavlja entitet, nešto što postoji u stvarnom svijetu, primjerice studenta ili bankovni izvadak. Bridovi predstavljaju odnos između dvaju entiteta. Svaki čvor i brid imaju svojstva koja pružaju dodatne informacije o njima.

![Grafički prikaz stupčastog spremišta podataka s bazom podataka korisnika i dvjema obiteljima stupaca nazvanima Identity i Contact Info](../../../../translated_images/hr/columnar-db.ffcfe73c3e9063a8.webp)

[Stupčasta](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) spremišta podataka organiziraju podatke u stupce i retke poput relacijske strukture podataka, ali svaki je stupac podijeljen u grupe nazvane obitelji stupaca. Svi podaci u jednom stupcu povezani su i mogu se dohvatiti i mijenjati kao jedna cjelina. 


### Spremišta dokumenata uz Azure Cosmos DB 

[Dokumentna](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) spremišta podataka temelje se na konceptu spremišta podataka ključ-vrijednost i sastoje se od niza polja i objekata. U ovom ćemo odjeljku istražiti baze podataka dokumenata pomoću emulatora Cosmos DB. 

Azure Cosmos DB for NoSQL pohranjuje JSON dokumente i podržava jezik upita sličan SQL-u. `SELECT` i `WHERE` bit će vam poznat iz [prethodne lekcije](../05-relational-databases/README.md), no to nije isti SQL dijalekt ni relacijski model. Primjerice, spajanja u Cosmos DB-u odvijaju se unutar stavke, a ne između spremnika kao što se relacijska spajanja odvijaju između tablica. Pomoću lokalnog Cosmos DB Emulatora vježbat ćemo uvoz dokumenata i upite.

Dokument je skup polja i vrijednosti objekata, pri čemu polja opisuju što vrijednost objekta predstavlja. U nastavku je primjer dokumenta.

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

Polja koja su važna u ovom dokumentu su: `firstname`, `id`, i `age`. Ostala polja s podvlakama generirao je Cosmos DB.

#### Istraživanje podataka pomoću Cosmos DB Emulatora

Upotrijebite **Azure Cosmos DB for NoSQL** lokalni emulator, a ne plaćeni Azure račun. Na [službenom vodiču za postavljanje](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) dostupan je instalacijski program za Windows (64-bitni Windows 10/11 ili Windows Server 2019, instalacija s administratorskim ovlastima, najmanje 2 GB RAM-a i 10 GB prostora na disku). Slijedite taj vodič za pokretanje emulatora i otvaranje lokalnog Data Explorera. Instalirajte ga samo na računalo na kojem imate dopuštenje za izmjenu certifikata i pravila vatrozida.

Korisnici Linuxa/i macOS-a trebaju proučiti [varijante emulatora i njihova ograničenja](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) te [dokumentaciju Linux emulatora](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), umjesto da pretpostave kako se koraci za Windows mogu primijeniti bez izmjena. Varijante se razlikuju po podršci za platforme i značajke. Slijedite upute za uvoz certifikata; nemojte onemogućivati provjeru TLS-a. Ove su izvorne upute pregledane u prosincu 2026.; korisničko sučelje emulatora nije isprobano tijekom ovog ažuriranja.

Emulator pokreće prozor preglednika u kojem vam prikaz Explorer omogućuje istraživanje dokumenata.

![Prikaz Explorer u Cosmos DB Emulatoru](../../../../translated_images/hr/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Izradite lokalnu bazu podataka naziva `SampleDB` i spremnik naziva `Persons` s particijskim ključem `/id`. Spremnik sadrži dokumente. Za ponovljive rezultate upotrijebite šest zapisa iz `PersonsData.json`, **a ne** skupa podataka koji ovisi o verziji i dostupan je putem opcije “Start with Sample”. Uz **New Item**, zalijepite jedan objekt odjednom i dodajte jedinstveni tekstualni niz `id` (`"person-1"` do `"person-6"`), a zatim ga spremite. Nemojte kopirati vanjski JSON niz kao jednu stavku. Ako koristite sučelje za skupni prijenos, provjerite uvozi li šest zasebnih dokumenata te generira li ili zadržava jedinstvene tekstualne ID-jeve.

![Istraživanje oglednih podataka u Cosmos DB Emulatoru](../../../../translated_images/hr/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Postavljanje upita nad podacima dokumenata pomoću Cosmos DB Emulatora

Ogledne podatke možemo i upitati klikom na novi gumb SQL Query, (drugi gumb slijeva).

`SELECT * FROM c` koji vraća sve dokumente u spremniku. Dodajmo uvjet where i pronađimo sve mlađe od 40 godina.

`SELECT * FROM c where c.age < 40`

 ![Izvršavanje upita SELECT nad oglednim podacima u Cosmos DB Emulatoru radi pronalaženja dokumenata s vrijednošću polja age manjom od 40](../../../../translated_images/hr/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Uz šest priloženih osoba upit vraća **četiri** dokumenta: Christophe, Prema, Arthur i Zoe. Stariji snimak zaslona prikazuje drukčiji ogledni skup podataka; vaši bi se rezultati trebali podudarati s priloženim zapisima.

#### JSON i dokumenti

JSON predstavlja objekte, polja i primitivne vrijednosti. Datoteka `PersonsData.json` sadrži šest gore navedenih objekata. Prije uvoza provjerite jedinstvene tekstualne ID-jeve i particijski ključ; JSON odgovor nije automatski valjana stavka baze podataka.

JSON odgovor API-ja možda treba pripremiti prije nego što postane stavka baze podataka: provjerite njegovu strukturu, identifikator, particijski ključ i rezervirana polja. Povijesni primjer u nastavku predstavlja jedan tweet preuzet s Microsoftova računa na Twitteru i pohranjen kao dokument.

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

Polja koja su važna u ovom dokumentu su: `created_at`, `id`, i `text`.

Ovo je **povijesni snimak Twittera iz 2021.**, a ne uputa za pozivanje današnjeg API-ja platforme X/Twitter. Nije potreban API račun. Pri uvozu priloženih tweet objekata zadržite njihove tekstualne vrijednosti `id`, `text` i `created_at`; izostavite polja koja generira Cosmos DB: `_rid`, `_self`, `_etag`, `_attachments` i `_ts` . Emulator generira vlastite metapodatke.

## 🚀 Izazov


Upotrijebite deset povijesnih zapisa iz `TwitterData.json` u zasebnom spremniku:

1. Napravite zasebnu radnu kopiju JSON datoteke. Za svaki objekt sačuvajte `id`, `text` i `created_at`; uklonite gore navedena polja koja generira Cosmos DB.
1. Odaberite **New Container**, odaberite postojeću `SampleDB` bazu podataka i nazovite spremnik `Tweets`.
1. Postavite particijski ključ na `/id`. Provjerite koristite li **lokalni emulator**, a ne Azure račun koji se naplaćuje.
1. Otvorite `Tweets` i upotrijebite **Upload Item** za uvoz očišćene kopije. Ako vaša varijanta emulatora nema mogućnost skupnog prijenosa, upotrijebite **New Item** za svaki objekt.
1. Pokrenite `SELECT * FROM c` i provjerite **deset zasebnih stavki**, od kojih svaka ima svoj izvorni jedinstveni tekstualni niz `id`. Nemojte spremiti vanjski niz kao jednu stavku.

Pokušajte pokrenuti nekoliko upita select da biste pronašli dokumente u kojima se u tekstualnom polju pojavljuje Microsoft. Savjet: pokušajte upotrijebiti ključnu riječ [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Primjer upita: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Uskladite velika i mala slova kao u ovom primjeru: šest od deset priloženih tweet objekata sadrži `Microsoft`. Ako emulator nije dostupan, i dalje možete pregledati JSON i primijeniti ekvivalentni filtar u Pythonu (`'Microsoft' in item['text']`) kako biste razumjeli podatke, no to **ne potvrđuje** izvršavanje Cosmos upita.

### Neobavezna provjera tijekom izvođenja

Pomoćni alat održavatelja [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) izvodi ove uvoze i upite prema već pokrenutoj krajnjoj točki **NoSQL** . U načinu rada emulatora stvara jedinstveno nazvanu bazu podataka za provjeru, provjerava `/id` particijske ključeve i povratno učitavanje dokumenata, a zatim briše samo tu bazu podataka. Provjerava i odbija li se duplicirana stavka s HTTP 409 te neispravan upit s HTTP 400. Ne instalira emulator, ne postavlja Azure račun niti provjerava sučelje Data Explorer.

U korijenskom direktoriju repozitorija instalirajte neobavezne ovisnosti u izolirano okruženje:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Prije pokretanja unesite `COSMOS_KEY` privatno putem okruženja i postavite `COSMOS_ENDPOINT` na HTTPS krajnju točku emulatora (zadana je vrijednost `https://localhost:8081/`). Slijedite službene upute za uvoz certifikata; `COSMOS_CA_BUNDLE` može upućivati na pouzdani skup PEM certifikata. Nikad nemojte onemogućivati provjeru TLS-a ni pohranjivati ključeve u repozitorij. Očekivani su brojevi: **6 osoba, 4 mlađe od 40 godina, 10 tweetova i 6 podudaranja za Microsoft uz razlikovanje velikih i malih slova**. Nedostajuće ovisnosti ili konfiguracija označavaju provjeru kao blokiranu, a ne uspješnu.

Testiranje u oblaku zaseban je, izričito odobren put za održavatelje i koristi **autentifikaciju Microsoft Entra bez ključa**, a ne `COSMOS_KEY`NoSQL račun, a `dsbeg-validate-*` baza podataka i prazni `dsbeg-validation-*` spremnici s ključem particije `Persons`/`Tweets` putem Azureovih API-ja za upravljanje `/id` Dopuštenja Entra za podatkovnu ravninu ne zamjenjuju dopuštenja za upravljanje potrebna za stvaranje baza podataka i spremnika. Upotrijebite [izvorne smjernice za uloge podatkovne ravnine Cosmos DB-a](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), ograničavajući ugrađenu ulogu Data Contributor na tu namjensku bazu podataka.

Nakon što potvrdite identitet prijavljenog korisnika u CLI-ju i pretplatu, unesite krajnju točku na siguran način i pokrenite:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

namjenski račun/grupu resursa u `finally` postupku čišćenja i neovisno provjeriti da resurs više ne postoji, čak i ako provjera valjanosti ne uspije. Uspješno izvješće API-ja ne potvrđuje da je čišćenje provedeno. Nikad nemojte dodjeljivati dopuštenja na razini cijele pretplate za ovu provjeru.

Testiranje u oblaku može uzrokovati troškove, a njegov rezultat ne dokazuje da lokalni emulator ili njegovo korisničko sučelje funkcioniraju. Uobičajeni zahtjevi za povlačenje ne smiju stvarati resurse u oblaku ni dobivati vjerodajnice za Azure. Mogu pokretati testove s fixtureom standardne biblioteke i testove izolacije uz `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Ponavljanje i samostalno učenje

- U ovoj su proračunskoj tablici dodani neki dodatni elementi oblikovanja i značajke koje ova lekcija ne obrađuje. Microsoft ima [opsežnu zbirku dokumentacije i videozapisa](https://support.microsoft.com/excel) o Excelu ako želite saznati više.

- Ova arhitektonska dokumentacija opisuje karakteristike različitih vrsta nerelacijskih podataka: [Nerelacijski podaci i NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB je nerelacijska baza podataka u oblaku koja može pohraniti i različite vrste NoSQL podataka spomenute u ovoj lekciji. Saznajte više o tim vrstama u ovom [modulu Cosmos DB-a na Microsoft Learnu](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Zadatak

[Dobit od sode](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->