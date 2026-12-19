# Lucrul cu date: date non-relaționale

|![ Schiță explicativă de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ro/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Lucrul cu date NoSQL - _Schiță explicativă de [@nitya](https://twitter.com/nitya)_ |

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Datele nu se limitează la bazele de date relaționale. Această lecție se concentrează pe date non-relaționale și prezintă noțiunile de bază despre foile de calcul și NoSQL.

## Obiective de învățare și condiții preliminare

Continuă lecția 05 comparând registrele tabelare cu documentele JSON, calculează profitul folosind referințe la celule și filtrează câmpurile documentelor. Exercițiul cu foaia de calcul necesită Excel sau LibreOffice Calc. Exercițiul opțional local cu Cosmos DB are cerințe specifice platformei, prezentate mai jos, și nu necesită un abonament Azure.

## Foi de calcul

Foile de calcul sunt o modalitate familiară de a stoca și explora date fără a configura mai întâi o bază de date. În această lecție vei învăța componentele de bază, formulele și funcțiile acestora. Exemplele folosesc Microsoft Excel; alte aplicații de foi de calcul oferă adesea funcții similare, sub denumiri diferite.

![Un registru Microsoft Excel gol cu două foi de lucru](../../../../translated_images/ro/parts-of-spreadsheet.120711c82aa18a45.webp)

O foaie de calcul este un fișier și va fi accesibilă în sistemul de fișiere al unui computer, dispozitiv sau sistem de fișiere bazat pe cloud. Software-ul poate fi accesat din browser sau poate fi o aplicație care trebuie instalată pe un computer ori descărcată ca aplicație. În Excel, aceste fișiere sunt numite și **registre de lucru** iar această terminologie va fi folosită în restul lecției.

Un registru de lucru conține una sau mai multe **foi de lucru**, identificate fiecare printr-o filă. O foaie de lucru conține **celule**, care conțin valori sau formule. O celulă este intersecția unui rând cu o coloană: coloanele au etichete cu litere, iar rândurile au etichete cu numere. De exemplu, `B3` este celula din coloana B, rândul 3. Celulele antet descriu semnificația valorilor dintr-un rând sau dintr-o coloană.

Pentru a exersa aceste concepte, vom folosi exemplul de inventar inclus, distribuit inițial prin intermediul [șabloanelor Microsoft](https://templates.office.com/).

### Gestionarea unui inventar 

Fișierul cu foaia de calcul numit „InventoryExample” este o foaie de calcul formatată cu articole dintr-un inventar și conține trei foi de lucru, ale căror file sunt etichetate „Inventory List”, „Inventory Pick List” și „Bin Lookup”. Rândul 4 din foaia de lucru Inventory List este antetul, care descrie valoarea fiecărei celule din coloana antetului.

Deschide o copie a fișierului `InventoryExample.xltm` în Excel cu **macrocomenzile dezactivate**. Exercițiul de citire a formulelor nu necesită VBA. În LibreOffice Calc, inspectează formulele, dar ține cont că pot exista unele diferențe de formatare; nici încărcarea fișierului, nici vizualizarea unei valori memorate în cache nu confirmă recalcularea.

![O formulă evidențiată dintr-o listă de inventar exemplificativă în Microsoft Excel](../../../../translated_images/ro/formula-excel.ad1068c220892f5e.webp)

Există cazuri în care valoarea unei celule depinde de valorile altor celule. Foaia de calcul Inventory List ține evidența costului fiecărui articol din inventar, dar ce facem dacă trebuie să aflăm valoarea tuturor articolelor din inventar? [**Formulele**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) efectuează operații asupra datelor din celule și sunt folosite în acest exemplu pentru a calcula valoarea inventarului. Această foaie de calcul folosește o formulă în coloana Inventory Value pentru a calcula valoarea fiecărui articol, înmulțind cantitatea din antetul QTY cu costul din celulele de sub antetul COST. Dacă faci dublu clic pe o celulă sau o evidențiezi, formula va fi afișată. Vei observa că formulele încep cu semnul egal, urmat de calcul sau operație. 

![O funcție evidențiată dintr-o listă de inventar exemplificativă în Microsoft Excel](../../../../translated_images/ro/function-excel.be2ae4feddc10ca0.webp)

Pentru a calcula totalul coloanei Inventory Value, folosește funcția Excel [**SUM**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). O funcție este un calcul cu nume; **argumentele sale** sunt valorile sau intervalele de celule pe care le folosește. De exemplu, `=SUM(D5:D10)` adună valorile din celulele D5 până la D10. În exemplul de inventar, inspectează formula din `B3` pentru a vedea care celule cu valoarea inventarului contribuie la total.

## NoSQL

NoSQL este un termen-umbrelă pentru diferitele modalități de stocare a datelor non-relaționale și poate fi interpretat ca „non-SQL”, „non-relațional” sau „nu doar SQL”. Aceste tipuri de sisteme de baze de date pot fi clasificate în 4 categorii.

![Reprezentare grafică a unui depozit de date cheie-valoare, care arată 4 chei numerice unice asociate cu 4 valori diferite](../../../../translated_images/ro/kv-db.e8f2b75686bbdfcb.webp)
> Sursa: [blogul lui Michał Białecki](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Cheie-valoare](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) Bazele de date asociază chei unice, care sunt identificatori unici, cu valori. Aceste perechi sunt stocate folosind un [tabel hash](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) cu o funcție hash adecvată.


![Reprezentare grafică a unui depozit de date sub formă de graf, care arată relațiile dintre persoane, interesele și locațiile lor](../../../../translated_images/ro/graph-db.d13629152f79a9da.webp)
> Sursa: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Graf](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) Bazele de date descriu relațiile dintre date și sunt reprezentate ca o colecție de noduri și muchii. Un nod reprezintă o entitate, ceva ce există în lumea reală, precum un student sau un extras de cont bancar. Muchiile reprezintă relația dintre două entități. Fiecare nod și fiecare muchie au proprietăți care oferă informații suplimentare despre noduri și muchii.

![Reprezentare grafică a unui depozit de date pe coloane, care arată o bază de date cu clienți și două familii de coloane numite Identity și Contact Info](../../../../translated_images/ro/columnar-db.ffcfe73c3e9063a8.webp)

[Pe coloane](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) Depozitele de date organizează datele în coloane și rânduri, ca într-o structură de date relațională, însă fiecare coloană este împărțită în grupuri numite familii de coloane, în care toate datele dintr-o coloană sunt corelate și pot fi preluate și modificate ca o singură unitate. 


### Depozite de date documentare cu Azure Cosmos DB 

[Documentare](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) Depozitele de date se bazează pe conceptul unui depozit de date cheie-valoare și sunt alcătuite dintr-o serie de câmpuri și obiecte. Această secțiune va explora bazele de date documentare cu emulatorul Cosmos DB. 

Azure Cosmos DB for NoSQL stochează documente JSON și acceptă un limbaj de interogare asemănător SQL. `SELECT` și `WHERE` îți va părea familiar din [lecția anterioară](../05-relational-databases/README.md), dar nu este același dialect SQL și nici același model relațional. De exemplu, operațiile join din Cosmos DB funcționează în cadrul unui element, nu între containere, așa cum se întâmplă cu operațiile join relaționale dintre tabele. Vom folosi Cosmos DB Emulator local pentru a exersa importurile și interogările de documente.

Un document este o colecție de câmpuri și valori de obiecte, în care câmpurile descriu ce reprezintă valoarea obiectului. Mai jos este un exemplu de document.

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

Câmpurile de interes din acest document sunt: `firstname`, `id`și `age`. Restul câmpurilor cu caractere de subliniere au fost generate de Cosmos DB.

#### Explorarea datelor cu Cosmos DB Emulator

Folosește emulatorul **Azure Cosmos DB for NoSQL** local, nu un cont Azure cu plată. Ghidul [oficial de configurare](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) oferă un program de instalare pentru Windows (Windows 10 pe 64 de biți/11 sau Windows Server 2019, instalare cu drepturi administrative, cel puțin 2 GB de RAM și 10 GB de spațiu pe disc). Urmează ghidul pentru a porni emulatorul și a deschide Data Explorer local. Instalează-l doar pe o mașină pe care ai permisiunea de a modifica certificatele și regulile firewallului.

Linux/Utilizatorii de macOS ar trebui să consulte [variantele emulatorului și limitările acestora](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) și [documentația emulatorului Linux](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), în loc să presupună că pașii pentru Windows se aplică neschimbați. Variantele diferă în ceea ce privește platforma și funcțiile acceptate. Urmează instrucțiunile de importare a certificatelor; nu dezactiva validarea TLS. Aceste instrucțiuni sursă au fost revizuite în decembrie 2026; interfața emulatorului nu a fost testată în cadrul acestei revizuiri.

Emulatorul deschide o fereastră de browser, în care vizualizarea Explorer îți permite să explorezi documentele.

![Vizualizarea Explorer din Cosmos DB Emulator](../../../../translated_images/ro/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Creează o bază de date locală numită `SampleDB` și un container numit `Persons` cu cheia de partiție `/id`. Un container conține documente. Pentru a obține rezultate reproductibile, folosește cele șase înregistrări din `PersonsData.json`, **nu** un set de date „Start with Sample” care depinde de versiune. Folosind **New Item**, lipește câte un obiect și adaugă un șir unic `id` (`"person-1"` până la `"person-6"`), apoi salvează. Nu copia matricea JSON exterioară ca un singur element. Dacă folosești o interfață de încărcare în bloc, verifică dacă importă șase documente separate și generează sau păstrează ID-uri unice de tip șir.

![Explorarea datelor exemplificative în Cosmos DB Emulator](../../../../translated_images/ro/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Interogarea datelor documentare cu Cosmos DB Emulator

Putem interoga și datele exemplificative făcând clic pe noul buton SQL Query (al doilea buton din stânga).

`SELECT * FROM c` returnează toate documentele din container. Să adăugăm o clauză where și să găsim toate persoanele cu vârsta sub 40 de ani.

`SELECT * FROM c where c.age < 40`

 ![Executarea unei interogări SELECT asupra datelor exemplificative în Cosmos DB Emulator pentru a găsi documentele care au o valoare a câmpului age mai mică de 40](../../../../translated_images/ro/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Cu cele șase persoane incluse, interogarea returnează **patru** documente: Christophe, Prema, Arthur și Zoe. Captura de ecran mai veche arată un set de date diferit; rezultatul tău ar trebui să corespundă înregistrărilor incluse.

#### JSON și documente

JSON reprezintă obiecte, matrice și valori primitive. Fișierul `PersonsData.json` conține cele șase obiecte folosite mai sus. Confirmă ID-urile unice de tip șir și cheia de partiție înainte de importare; un răspuns JSON nu este automat un element valid de bază de date.

Este posibil ca răspunsul JSON al unui API să necesite pregătire înainte de a deveni un element de bază de date: verifică structura, identificatorul, cheia de partiție și câmpurile rezervate. Exemplul istoric de mai jos reprezintă un tweet preluat din contul Microsoft de pe Twitter și stocat ca document.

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

Câmpurile de interes din acest document sunt: `created_at`, `id`și `text`.

Acesta este un **instantaneu istoric Twitter din 2021**, nu o instrucțiune de a apela API-ul X/Twitter de astăzi. Nu este necesar niciun cont API. Când imporți obiectele tweet furnizate, păstrează șirurile `id`, `text` și `created_at`; omite câmpurile generate de Cosmos `_rid`, `_self`, `_etag`, `_attachments` și `_ts` . Emulatorul își generează propriile metadate.

## 🚀 Provocare


Folosește cele zece înregistrări istorice din `TwitterData.json` într-un container separat:

1. Creează o copie de lucru separată a fișierului JSON. Pentru fiecare obiect, păstrează `id`, `text` și `created_at`; elimină câmpurile generate de Cosmos enumerate mai sus.
1. Selectează **New Container**, alege baza de date existentă `SampleDB` și denumește containerul `Tweets`.
1. Setează cheia de partiție la `/id`. Confirmă că folosești **emulatorul local**, și nu un cont Azure facturabil.
1. Deschide `Tweets` și folosește **Upload Item** pentru a importa copia curățată. Dacă varianta emulatorului tău nu include încărcarea în bloc, folosește **New Item** pentru fiecare obiect.
1. Rulează `SELECT * FROM c` și verifică **zece elemente separate**, fiecare cu șirul unic original `id`. Nu salva matricea exterioară ca un singur element.

Încearcă să rulezi câteva interogări select pentru a găsi documentele care conțin Microsoft în câmpul text. Indiciu: încearcă să folosești cuvântul-cheie [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Interogare de referință: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Respectă diferențele dintre majuscule și minuscule, așa cum sunt afișate aici: șase dintre cele zece obiecte tweet furnizate conțin `Microsoft`. Dacă emulatorul nu este disponibil, poți totuși să inspectezi JSON-ul și să aplici un filtru Python echivalent (`'Microsoft' in item['text']`) pentru a înțelege datele, însă acest lucru **nu validează** executarea interogării Cosmos.

### Validare opțională în timpul execuției

Scriptul auxiliar de mentenanță [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) execută aceste importuri și interogări pe un endpoint **NoSQL** deja pornit. În modul emulator, acesta creează o bază de date de validare cu nume unic, verifică `/id` cheile de partiție și round-trip-urile documentelor, apoi șterge doar baza de date respectivă. De asemenea, verifică dacă un element duplicat este respins cu HTTP 409 și dacă o interogare malformată primește HTTP 400. Nu instalează un emulator, nu configurează un cont Azure și nu validează interfața Data Explorer.

Din rădăcina depozitului, instalează dependențele opționale într-un mediu izolat:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Înainte de a rula, furnizează `COSMOS_KEY` în mod privat prin mediul tău și setează `COSMOS_ENDPOINT` la endpointul HTTPS al emulatorului tău (valoarea implicită este `https://localhost:8081/`). Urmează instrucțiunile oficiale de importare a certificatelor; `COSMOS_CA_BUNDLE` poate indica un pachet de certificate PEM de încredere. Nu dezactiva niciodată verificarea TLS și nu confirma cheile. Numărul de rezultate așteptat este **6 persoane, 4 cu vârsta sub 40 de ani, 10 tweeturi și 6 potriviri Microsoft care țin cont de majuscule și minuscule**. Dependențele sau configurația lipsă indică o verificare blocată, nu una reușită.

Testarea în cloud este o cale separată, autorizată explicit, destinată responsabililor de mentenanță și folosește **autentificarea Microsoft Entra fără cheie**, nu `COSMOS_KEY`Un responsabil de mentenanță autorizat trebuie să pregătească mai întâi un `dsbeg-validate-*` cont NoSQL dedicat, o `dsbeg-validation-*` bază de date și containere goale `Persons`/`Tweets` cu cheia de partiție `/id` prin API-urile de gestionare Azure. Permisiunile Entra pentru planul de date nu înlocuiesc permisiunile de gestionare necesare pentru crearea bazelor de date și a containerelor. Folosiți [îndrumările native privind rolurile pentru planul de date Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), limitând rolul încorporat Contributor pentru date la acea bază de date dedicată.

După ce confirmați identitatea CLI conectată și abonamentul, furnizați endpointul în mod privat și executați:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

În acest mod, instrumentul auxiliar doar importă și interoghează date; nu creează și nici nu șterge baza de date pregătită. Proprietarul resursei trebuie să șteargă contul dedicat/grupul de resurse într-un `finally` proces de curățare și să verifice independent că acesta nu mai există, chiar dacă validarea eșuează. Un raport API de succes nu certifică efectuarea curățării. Nu acordați niciodată permisiuni la nivelul întregului abonament pentru această verificare.

Testarea în cloud poate genera costuri, iar rezultatul ei nu dovedește că emulatorul local sau interfața sa funcționează. Cererile obișnuite de integrare nu trebuie să creeze resurse în cloud și nici să primească acreditări Azure. Acestea pot rula testele cu fixture-uri din biblioteca standard și testele de izolare cu `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Test după lecție](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Recapitulare și studiu individual

- Această lecție nu tratează unele opțiuni de formatare și funcționalități suplimentare adăugate acestei foi de calcul. Microsoft are o [bibliotecă amplă de documentație și videoclipuri](https://support.microsoft.com/excel) despre Excel, dacă doriți să aflați mai multe.

- Această documentație arhitecturală prezintă caracteristicile diferitelor tipuri de date nerelaționale: [Date nerelaționale și NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB este o bază de date nerelațională bazată pe cloud, care poate stoca și diferitele tipuri NoSQL menționate în această lecție. Aflați mai multe despre aceste tipuri în acest [modul Microsoft Learn despre Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Temă

[Profiturile Soda](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->