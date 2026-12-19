# Arbeid med data: Ikke-relasjonelle data

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/no/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Arbeid med NoSQL-data – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Data er ikke begrenset til relasjonsdatabaser. Denne leksjonen fokuserer på ikke-relasjonelle data og tar for seg det grunnleggende om regneark og NoSQL.

## Læringsmål og forkunnskaper

Bygg videre på leksjon 05 ved å sammenligne tabellbaserte arbeidsbøker med JSON-dokumenter, beregne fortjeneste ved hjelp av cellereferanser og filtrere dokumentfelter. Regnearkøvelsen krever Excel eller LibreOffice Calc. Den valgfrie øvelsen med lokal Cosmos DB har plattformspesifikke krav nedenfor og krever ikke et Azure-abonnement.

## Regneark

Regneark er en kjent måte å lagre og utforske data på uten først å sette opp en database. I denne leksjonen lærer du om de grunnleggende komponentene, formlene og funksjonene. Eksemplene bruker Microsoft Excel; andre regnearkprogrammer har ofte lignende funksjoner under andre navn.

![En tom Microsoft Excel-arbeidsbok med to regneark](../../../../translated_images/no/parts-of-spreadsheet.120711c82aa18a45.webp)

Et regneark er en fil som er tilgjengelig i filsystemet på en datamaskin, enhet eller et skybasert filsystem. Selve programvaren kan være nettleserbasert eller et program som må installeres på en datamaskin eller lastes ned som en app. I Excel betegnes disse filene også som **arbeidsbøker** og denne terminologien brukes resten av denne leksjonen.

En arbeidsbok inneholder ett eller flere **regneark**, som hver identifiseres av en fane. Et regneark inneholder **celler**, som inneholder verdier eller formler. En celle er skjæringspunktet mellom en rad og en kolonne: Kolonnene har bokstavetiketter, og radene har tall-etiketter. For eksempel er `B3` cellen i kolonne B, rad 3. Overskriftsceller beskriver hva verdiene i en rad eller kolonne betyr.

For å øve på disse konseptene bruker vi det medfølgende lagereeksempelet, som opprinnelig ble distribuert via [Microsoft Templates](https://templates.office.com/).

### Administrere et lager 

Regnearkfilen med navnet «InventoryExample» er et formatert regneark over varer på et lager og inneholder tre regneark med fanene «Inventory List», «Inventory Pick List» og «Bin Lookup». Rad 4 i regnearket Inventory List er overskriftsraden og beskriver verdien til hver celle i overskriftskolonnen.

Åpne en kopi av `InventoryExample.xltm` i Excel med **makroer deaktivert**. Øvelsen med å lese formler krever ikke VBA. I LibreOffice Calc kan du undersøke formlene, men vær forberedt på noen formateringsforskjeller. Verken det å laste inn filen eller å vise en hurtigbufret verdi bekrefter at beregningen utføres på nytt.

![En uthevet formel fra et eksempellager i Microsoft Excel](../../../../translated_images/no/formula-excel.ad1068c220892f5e.webp)

Noen ganger avhenger verdien i en celle av verdiene i andre celler. Regnearket Inventory List holder oversikt over kostnaden for hver vare på lageret, men hva om vi trenger å vite verdien av alt på lageret? [**Formler**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) utfører handlinger på celldata og brukes i dette eksempelet til å beregne verdien av lageret. Dette regnearket bruker en formel i kolonnen Inventory Value til å beregne verdien av hver vare ved å multiplisere antallet under overskriften QTY med kostnaden i cellene under overskriften COST. Hvis du dobbeltklikker på eller markerer en celle, vises formelen. Du vil legge merke til at formler begynner med et likhetstegn, etterfulgt av beregningen eller operasjonen. 

![En uthevet funksjon fra et eksempellager i Microsoft Excel](../../../../translated_images/no/function-excel.be2ae4feddc10ca0.webp)

For å summere kolonnen Inventory Value bruker du Excels [**SUM-funksjon**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). En funksjon er en navngitt beregning; dens **argumenter** er verdiene eller celleområdene den bruker. For eksempel `=SUM(D5:D10)` legger sammen verdiene i cellene D5 til og med D10. I lagereeksempelet kan du undersøke formelen i `B3` for å se hvilke lagerverdiceller som inngår i summen.

## NoSQL

NoSQL er en samlebetegnelse for ulike måter å lagre ikke-relasjonelle data på og kan tolkes som «ikke-SQL», «ikke-relasjonell» eller «ikke bare SQL». Disse databasetypene kan deles inn i fire typer.

![Grafisk fremstilling av et nøkkel-verdi-datalager med fire unike numeriske nøkler som er knyttet til fire ulike verdier](../../../../translated_images/no/kv-db.e8f2b75686bbdfcb.webp)
> Kilde: [Michał Białecki Blog](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Nøkkel-verdi](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) databaser knytter unike nøkler, som er unike identifikatorer, til verdier. Disse parene lagres ved hjelp av en [hashtabell](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) med en egnet hashfunksjon.


![Grafisk fremstilling av et grafdatalager som viser relasjonene mellom personer, interessene deres og steder](../../../../translated_images/no/graph-db.d13629152f79a9da.webp)
> Kilde: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Graf](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) databaser beskriver relasjoner i data og representeres som en samling noder og kanter. En node representerer en entitet, noe som finnes i den virkelige verden, for eksempel en student eller en kontoutskrift. Kanter representerer relasjonen mellom to entiteter. Hver node og kant har egenskaper som gir tilleggsinformasjon om nodene og kantene.

![Grafisk fremstilling av et kolonnedatalager med en kundedatabase som har to kolonnefamilier kalt Identity og Contact Info](../../../../translated_images/no/columnar-db.ffcfe73c3e9063a8.webp)

[Kolonnebaserte](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) datalagre organiserer data i kolonner og rader, slik som en relasjonell datastruktur, men hver kolonne er delt inn i grupper kalt kolonnefamilier. Alle dataene under én kolonne hører sammen og kan hentes ut og endres som én enhet. 


### Dokumentdatalagre med Azure Cosmos DB 

[Dokument](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) datalagre bygger på konseptet med et nøkkel-verdi-datalager og består av en rekke felter og objekter. Denne delen utforsker dokumentdatabaser med Cosmos DB-emulatoren. 

Azure Cosmos DB for NoSQL lagrer JSON-dokumenter og støtter et SQL-lignende spørrespråk. `SELECT` og `WHERE` vil virke kjent fra [forrige leksjon](../05-relational-databases/README.md), men dette er ikke den samme SQL-dialekten eller den samme relasjonsmodellen. Cosmos DB-koblinger fungerer for eksempel innenfor ett element, ikke mellom containere slik relasjonskoblinger fungerer mellom tabeller. Vi bruker den lokale Cosmos DB-emulatoren til å øve på import av dokumenter og spørringer.

Et dokument er en samling felter og objektverdier, der feltene beskriver hva objektverdien representerer. Nedenfor ser du et eksempel på et dokument.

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

Feltene som er interessante i dette dokumentet, er: `firstname`, `id`, og `age`. Resten av feltene med understreker ble generert av Cosmos DB.

#### Utforske data med Cosmos DB-emulatoren

Bruk **Azure Cosmos DB for NoSQL** emulatoren lokalt, ikke en betalt Azure-konto. Den [offisielle installasjonsveiledningen](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) inneholder et Windows-installasjonsprogram (64-biters Windows 10/11 eller Windows Server 2019, installasjon med administratorrettigheter, minst 2 GB RAM og 10 GB diskplass). Følg veiledningen for å starte emulatoren og åpne den lokale Data Explorer. Installer den bare på en maskin der du har tillatelse til å endre sertifikater og brannmurregler.

Linux/macOS-brukere bør se gjennom [emulatorvariantene og begrensningene](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) og [dokumentasjonen for Linux-emulatoren](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), i stedet for å anta at Windows-trinnene fungerer uendret. Variantene har ulik plattform- og funksjonsstøtte. Følg veiledningen for import av sertifikater; ikke deaktiver TLS-validering. Disse kildeinstruksjonene ble gjennomgått i desember 2026; emulatorens brukergrensesnitt ble ikke testet i forbindelse med denne oppdateringen.

Emulatoren åpner et nettleservindu, der Explorer-visningen lar deg utforske dokumenter.

![Explorer-visningen i Cosmos DB-emulatoren](../../../../translated_images/no/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Opprett en lokal database med navnet `SampleDB` og en container med navnet `Persons` med partisjonsnøkkelen `/id`. En container inneholder dokumenter. Bruk de seks postene fra `PersonsData.json`, **ikke** et versjonsavhengig datasett av typen «Start with Sample». Med **New Item**, limer du inn ett objekt om gangen og legger til en unik streng `id` (`"person-1"` til `"person-6"`), og lagrer deretter. Ikke kopier den ytre JSON-matrisen inn som ett enkelt element. Hvis du bruker et grensesnitt for masseopplasting, må du kontrollere at det importerer seks separate dokumenter og oppretter eller beholder unike streng-ID-er.

![Utforske eksempeldata i Cosmos DB-emulatoren](../../../../translated_images/no/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Spørre etter dokumentdata med Cosmos DB-emulatoren

Vi kan også spørre etter eksempeldataene ved å klikke på den nye SQL Query-knappen, (den andre knappen fra venstre).

`SELECT * FROM c` returnerer alle dokumentene i containeren. La oss legge til en where-betingelse og finne alle som er yngre enn 40.

`SELECT * FROM c where c.age < 40`

 ![Kjøre en SELECT-spørring på eksempeldata i Cosmos DB-emulatoren for å finne dokumenter der aldersfeltet har en verdi under 40](../../../../translated_images/no/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Med de seks medfølgende personene returnerer spørringen **fire** dokumenter: Christophe, Prema, Arthur og Zoe. Det eldre skjermbildet viser et annet datasett; resultatet ditt skal samsvare med de medfølgende postene.

#### JSON og dokumenter

JSON representerer objekter, matriser og primitive verdier. Filen `PersonsData.json` inneholder de seks objektene som ble brukt ovenfor. Bekreft at ID-ene er unike strenger, og kontroller partisjonsnøkkelen før import. Et JSON-svar er ikke automatisk et gyldig databaseelement.

Et JSON-svar fra et API kan måtte klargjøres før det blir et databaseelement: Kontroller strukturen, identifikatoren, partisjonsnøkkelen og reserverte felter. Det historiske eksempelet nedenfor viser én tweet hentet fra Microsofts Twitter-konto og lagret som et dokument.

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

Feltene som er interessante i dette dokumentet, er: `created_at`, `id`, og `text`.

Dette er et **historisk Twitter-øyeblikksbilde fra 2021**, ikke en instruksjon om å kalle dagens X/Twitter API. Du trenger ingen API-konto. Når du importerer de medfølgende tweet-objektene, må du beholde strengverdiene for `id`, `text` og `created_at`; utelat Cosmos-genererte `_rid`, `_self`, `_etag`, `_attachments` og `_ts` felter. Emulatoren genererer sine egne metadata.

## 🚀 Utfordring


Bruk de ti historiske postene i `TwitterData.json` i en separat container:

1. Lag en separat arbeidskopi av JSON-filen. Behold `id`, `text` og `created_at`for hvert objekt; fjern Cosmos-feltene som er generert, og som er oppført ovenfor.
1. Velg **New Container**, velg den eksisterende `SampleDB` databasen, og gi containeren navnet `Tweets`.
1. Angi partisjonsnøkkelen til `/id`. Bekreft at du bruker **den lokale emulatoren**, og ikke en Azure-konto som medfører kostnader.
1. Åpne `Tweets` og bruk **Upload Item** for å importere den rensede kopien. Hvis emulatorvarianten din ikke har masseopplasting, bruker du **New Item** for hvert objekt.
1. Kjør `SELECT * FROM c` og bekreft **ti separate elementer**, som alle har sin opprinnelige unike streng `id`. Ikke lagre den ytre matrisen som ett enkelt element.

Prøv å kjøre noen SELECT-spørringer for å finne dokumentene som har Microsoft i tekstfeltet. Hint: Prøv å bruke nøkkelordet [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Referansespørring: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Følg bruken av store og små bokstaver som vist her: Seks av de ti medfølgende tweet-objektene inneholder `Microsoft`. Hvis emulatoren ikke er tilgjengelig, kan du likevel undersøke JSON-dataene og bruke et tilsvarende Python-filter (`'Microsoft' in item['text']`) for å forstå dataene, men dette **validerer ikke** kjøring av Cosmos-spørringer.

### Valgfri validering under kjøring

Hjelpeprogrammet til vedlikeholderen [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) utfører disse importene og spørringene mot et **NoSQL** endepunkt som allerede kjører. I emulatormodus oppretter det en valideringsdatabase med et unikt navn, kontrollerer `/id` partisjonsnøklene og dokumentenes rundreiser, og sletter deretter bare denne databasen. Det kontrollerer også at et duplikatelement avvises med HTTP 409, og at en ugyldig spørring avvises med HTTP 400. Det installerer ikke en emulator, oppretter ikke en Azure-konto og validerer ikke Data Explorer-grensesnittet.

Installer de valgfrie avhengighetene i et isolert miljø fra depotets rotkatalog:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Før du kjører programmet, oppgir du `COSMOS_KEY` privat via miljøet ditt og angir `COSMOS_ENDPOINT` til emulatorens HTTPS-endepunkt (standardverdien er `https://localhost:8081/`). Følg de offisielle instruksjonene for import av sertifikater; `COSMOS_CA_BUNDLE` kan peke til en klarert PEM-sertifikatpakke. Deaktiver aldri TLS-verifisering, og ikke sjekk inn nøkler. Forventede antall er **6 personer, 4 under 40 år, 10 tweets og 6 treff på Microsoft med skille mellom store og små bokstaver**. Manglende avhengigheter eller konfigurasjon rapporteres som en blokkert kontroll, ikke som bestått.

Testing i skyen er en separat, uttrykkelig autorisert vedlikeholderbane og bruker **nøkkelløs Microsoft Entra-autentisering**, ikke `COSMOS_KEY`. En autorisert vedlikeholder må først klargjøre en egen `dsbeg-validate-*` NoSQL-konto, en `dsbeg-validation-*` database og tomme `Persons`/`Tweets` beholdere med partisjonsnøkkel `/id` via Azures administrasjons-API-er. Entra-tillatelser for dataplanet erstatter ikke administrasjonstillatelser for å opprette databaser og beholdere. Følg veiledningen for [Cosmos DBs opprinnelige rolle for dataplanet](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), og begrens den innebygde rollen Data Contributor til den dedikerte databasen.

Når du har bekreftet den påloggede CLI-identiteten og abonnementet, oppgir du endepunktet privat og kjører:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

I denne modusen importerer og spør hjelperen bare etter data; den verken oppretter eller sletter den klargjorte databasen. Ressurseieren må slette den dedikerte kontoen/ressursgruppen i en `finally` oppryddingsprosess og kontrollere uavhengig at ressursene er borte, også hvis valideringen mislykkes. En vellykket API-rapport bekrefter ikke at oppryddingen er utført. Gi aldri tillatelser for hele abonnementet for denne kontrollen.

Testing i skyen kan medføre kostnader, og resultatet er ikke et bevis på at den lokale emulatoren eller brukergrensesnittet fungerer. Vanlige pull requests må ikke klargjøre skyressurser eller få Azure-legitimasjon. De kan kjøre standardbibliotekets testdata og isolasjonstester med `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Gjennomgang og selvstudium

- Dette regnearket har noe ekstra formatering og funksjonalitet som ikke dekkes av denne leksjonen. Microsoft har et [stort bibliotek med dokumentasjon og videoer](https://support.microsoft.com/excel) om Excel hvis du er interessert i å lære mer.

- Denne arkitekturdokumentasjonen beskriver egenskapene til de ulike typene ikke-relasjonelle data: [Ikke-relasjonelle data og NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB er en skybasert, ikke-relasjonell database som også kan lagre de ulike NoSQL-typene som er nevnt i denne leksjonen. Les mer om disse typene i denne [Microsoft Learn-modulen om Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Oppgave

[Brusfortjeneste](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->