# Darbas su duomenimis: nereliaciniail Data

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/lt/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Darbas su NoSQL duomenimis – _Sketchnote sukūrė [@nitya](https://twitter.com/nitya)_ |

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Duomenys saugomi ne tik reliacinėse duomenų bazėse. Šioje pamokoje daugiausia dėmesio skiriama nereliaciniams duomenims ir aptariami skaičiuoklių bei NoSQL pagrindai.

## Mokymosi tikslai ir būtinos žinios

Remdamiesi 05 pamoka, palyginkite lentelines darbaknyges su JSON dokumentais, apskaičiuokite pelną naudodami langelių nuorodas ir filtruokite dokumentų laukus. Skaičiuoklės užduočiai reikės Excel arba LibreOffice Calc. Pasirenkamai vietinei Cosmos DB užduočiai taikomi toliau nurodyti platformai būdingi reikalavimai; Azure prenumerata nereikalinga.

## Skaičiuoklės

Skaičiuoklės yra įprastas būdas saugoti ir nagrinėti duomenis iš anksto nenustačius duomenų bazės. Šioje pamokoje susipažinsite su pagrindiniais jų komponentais, formulėmis ir funkcijomis. Pavyzdžiuose naudojama Microsoft Excel; kitos skaičiuoklių programos dažnai siūlo panašias funkcijas kitais pavadinimais.

![Tuščia Microsoft Excel darbaknygė su dviem darbalapiais](../../../../translated_images/lt/parts-of-spreadsheet.120711c82aa18a45.webp)

Skaičiuoklė yra failas, pasiekiamas kompiuterio, įrenginio ar debesies failų sistemoje. Pati programa gali veikti naršyklėje arba būti kompiuteryje įdiegta programa ar atsisiunčiama programėlė. Excel sistemoje šie failai dar vadinami **darbaknygėmis** ir šiame likusiame pamokos tekste bus vartojamas šis terminas.

Darbaknygę sudaro vienas ar daugiau **darbalapių**, kiekvienas jų pažymėtas skirtuku. Darbalapį sudaro **langeliai**, kuriuose laikomos reikšmės arba formulės. Langelis yra eilutės ir stulpelio sankirta: stulpeliai žymimi raidėmis, o eilutės – skaičiais. Pavyzdžiui, `B3` yra B stulpelio 3 eilutės langelis. Antraštės langeliai nurodo, ką reiškia eilutės ar stulpelio reikšmės.

Norėdami praktiškai pritaikyti šias sąvokas, naudosime kartu pateiktą atsargų pavyzdį, iš pradžių platintą per [Microsoft šablonus](https://templates.office.com/).

### Atsargų tvarkymas 

Skaičiuoklės failas „InventoryExample“ yra suformatuota atsargų skaičiuoklė, kurią sudaro trys darbalapiai su skirtukais „Inventory List“, „Inventory Pick List“ ir „Bin Lookup“. Darbalapio „Inventory List“ 4 eilutė yra antraštė, apibūdinanti kiekvieno stulpelio langelio reikšmę.

Atidarykite kopiją `InventoryExample.xltm` programoje Excel, išjungę **makrokomandas**. Formulių skaitymo užduočiai VBA nereikia. LibreOffice Calc peržiūrėkite formules, tačiau tikėkitės tam tikrų formatavimo skirtumų; nei failo įkėlimas, nei talpykloje saugomos reikšmės peržiūra nepatvirtina, kad formulės perskaičiuotos.

![Microsoft Excel atsargų sąrašo pavyzdyje paryškinta formulė](../../../../translated_images/lt/formula-excel.ad1068c220892f5e.webp)

Kartais langelio reikšmė priklauso nuo kitų langelių reikšmių. Skaičiuoklėje „Inventory List“ fiksuojama kiekvienos atsargose esančios prekės kaina, bet ką daryti, jei norime sužinoti visų atsargų vertę? [**Formulės**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) atlieka veiksmus su langelių duomenimis ir šiame pavyzdyje naudojamos atsargų vertei apskaičiuoti. Šioje skaičiuoklėje stulpelyje „Inventory Value“ naudojama formulė kiekvienos prekės vertei apskaičiuoti: kiekis po antrašte „QTY“ dauginamas iš kainos langeliuose po antrašte „COST“. Dukart spustelėję langelį arba jį pažymėję pamatysite formulę. Atkreipkite dėmesį, kad formulės prasideda lygybės ženklu, po kurio pateikiamas skaičiavimas arba operacija. 

![Microsoft Excel atsargų sąrašo pavyzdyje paryškinta funkcija](../../../../translated_images/lt/function-excel.be2ae4feddc10ca0.webp)

Norėdami susumuoti stulpelį „Inventory Value“, naudokite Excel funkciją [**SUM**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Funkcija yra pavadintas skaičiavimas; jos **argumentai** yra naudojamos reikšmės arba langelių intervalai. Pavyzdžiui, `=SUM(D5:D10)` sudeda reikšmes langeliuose nuo D5 iki D10. Atsargų pavyzdyje patikrinkite formulę langelyje `B3` ir sužinokite, kurie atsargų verčių langeliai įtraukiami į sumą.

## NoSQL

NoSQL yra bendras terminas, apibūdinantis įvairius nereliacinių duomenų saugojimo būdus. Jį galima suprasti kaip „ne SQL“, „nereliacinis“ arba „ne tik SQL“. Šios duomenų bazių sistemos skirstomos į 4 tipus.

![Raktų ir reikšmių duomenų saugyklos grafinis vaizdas: 4 unikalūs skaitiniai raktai susieti su 4 skirtingomis reikšmėmis](../../../../translated_images/lt/kv-db.e8f2b75686bbdfcb.webp)
> Šaltinis: [Michało Białeckio tinklaraštis](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Raktų ir reikšmių](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) duomenų bazės susieja unikalius raktus – unikalius su reikšme susietus identifikatorius. Šios poros saugomos naudojant [maišos lentelę](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) su tinkama maišos funkcija.


![Grafinių duomenų saugyklos grafinis vaizdas, kuriame matomi žmonių, jų pomėgių ir vietovių ryšiai](../../../../translated_images/lt/graph-db.d13629152f79a9da.webp)
> Šaltinis: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Grafų](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) duomenų bazės aprašo duomenų ryšius ir vaizduoja juos kaip mazgų bei briaunų rinkinį. Mazgas reiškia esybę – realiame pasaulyje egzistuojantį objektą, pavyzdžiui, studentą ar banko išrašą. Briaunos vaizduoja dviejų esybių ryšį. Kiekvienas mazgas ir briauna turi savybių, suteikiančių papildomos informacijos apie mazgus ir briaunas.

![Stulpelinės duomenų saugyklos grafinis vaizdas: klientų duomenų bazė su dviem stulpelių šeimomis „Identity“ ir „Contact Info“](../../../../translated_images/lt/columnar-db.ffcfe73c3e9063a8.webp)

[Stulpelinės](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) duomenų saugyklos duomenis tvarko stulpeliais ir eilutėmis, kaip ir reliacinės duomenų struktūros, tačiau kiekvienas stulpelis skaidomas į grupes, vadinamas stulpelių šeimomis. Visi viename stulpelyje esantys duomenys yra susiję, juos galima gauti ir keisti kaip vieną vienetą. 


### Dokumentų duomenų saugyklos su Azure Cosmos DB 

[Dokumentų](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) duomenų saugyklos grindžiamos raktų ir reikšmių duomenų saugyklos principu ir susideda iš laukų bei objektų. Šiame skyriuje nagrinėsime dokumentų duomenų bazes naudodami Cosmos DB emuliatorių. 

Azure Cosmos DB for NoSQL saugo JSON dokumentus ir palaiko į SQL panašią užklausų kalbą. `SELECT` ir `WHERE` bus pažįstama iš [ankstesnės pamokos](../05-relational-databases/README.md), tačiau tai nėra ta pati SQL dialekto ar reliacinio modelio versija. Pavyzdžiui, Cosmos DB sujungimai atliekami viename elemente, o ne tarp konteinerių, kaip reliaciniai sujungimai tarp lentelių. Dokumentų importavimą ir užklausas išbandysime naudodami vietinį Cosmos DB emuliatorių.

Dokumentą sudaro laukų ir objektų reikšmių rinkinys, kuriame laukai nurodo, ką reiškia objekto reikšmė. Toliau pateiktas dokumento pavyzdys.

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

Šiame dokumente svarbūs laukai: `firstname`, `id`, ir `age`. Likusius laukus su pabraukimo ženklais sugeneravo Cosmos DB.

#### Duomenų nagrinėjimas naudojant Cosmos DB emuliatorių

Naudokite **Azure Cosmos DB for NoSQL** emuliatorių vietoje, o ne mokamą Azure paskyrą. Oficialiame [diegimo vadove](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) pateikiama Windows diegimo programa (64 bitų Windows 10/11 arba Windows Server 2019, administratoriaus teisėmis atliekamas diegimas, bent 2 GB RAM ir 10 GB disko vietos). Vadovaudamiesi instrukcijomis paleiskite emuliatorių ir atidarykite vietinę „Data Explorer“. Diekite jį tik kompiuteryje, kuriame turite teisę keisti sertifikatus ir užkardos taisykles.

Linux ir/macOS naudotojai turėtų perskaityti informaciją apie [emuliatorių variantus ir apribojimus](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) bei [Linux emuliatoriaus dokumentaciją](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), užuot manę, kad Windows instrukcijas galima taikyti be pakeitimų. Variantai skiriasi palaikomomis platformomis ir funkcijomis. Vadovaukitės sertifikatų importavimo instrukcijomis; neišjunkite TLS tikrinimo. Šaltinio instrukcijos peržiūrėtos 2026 m. gruodį; emuliatoriaus sąsaja šio atnaujinimo metu nebuvo išbandyta.

Paleidus emuliatorių atidaromas naršyklės langas, kuriame „Explorer“ rodinyje galima naršyti dokumentus.

![Cosmos DB emuliatoriaus „Explorer“ rodinys](../../../../translated_images/lt/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Sukurkite vietinę duomenų bazę pavadinimu `SampleDB` ir konteinerį pavadinimu `Persons` su skaidinio raktu `/id`. Konteineryje saugomi dokumentai. Kad rezultatai būtų pakartojami, naudokite šešis įrašus iš `PersonsData.json`, **o ne** pavyzdinių duomenų rinkinio „Start with Sample“, kuris gali skirtis priklausomai nuo versijos. Pasirinkę **New Item**, įklijuokite po vieną objektą ir pridėkite unikalią tekstinę reikšmę `id` (`"person-1"` iki `"person-6"`), tada išsaugokite. Nekopijuokite išorinio JSON masyvo kaip vieno elemento. Jei naudojate masinio įkėlimo sąsają, patikrinkite, ar ji importuoja šešis atskirus dokumentus ir sugeneruoja arba išsaugo unikalias tekstines ID reikšmes.

![Pavyzdinių duomenų nagrinėjimas Cosmos DB emuliatoriuje](../../../../translated_images/lt/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Dokumentų duomenų užklausos naudojant Cosmos DB emuliatorių

Pavyzdinių duomenų taip pat galime ieškoti spustelėję naują SQL Query mygtuką (antrą mygtuką iš kairės).

`SELECT * FROM c` grąžina visus konteinerio dokumentus. Pridėkime WHERE sąlygą ir raskime visus jaunesnius nei 40 metų žmones.

`SELECT * FROM c where c.age < 40`

 ![Cosmos DB emuliatoriuje vykdoma SELECT užklausa, ieškanti pavyzdinių duomenų dokumentų, kurių amžiaus lauko reikšmė mažesnė nei 40](../../../../translated_images/lt/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Naudojant šešis pateiktus žmonių įrašus, užklausa grąžina **keturis** dokumentus: Christophe, Prema, Arthur ir Zoe. Senesnėje ekrano kopijoje pateiktas kitoks pavyzdinis duomenų rinkinys; jūsų rezultatas turėtų atitikti pateiktus įrašus.

#### JSON ir dokumentai

JSON aprašo objektus, masyvus ir primityviąsias reikšmes. Faile `PersonsData.json` yra šeši anksčiau naudoti objektai. Prieš importuodami patikrinkite unikalias tekstines ID reikšmes ir skaidinio raktą; JSON atsakymas savaime nebūtinai yra tinkamas duomenų bazės elementas.

Prieš paverčiant API JSON atsakymą duomenų bazės elementu gali reikėti jį paruošti: patikrinkite jo struktūrą, identifikatorių, skaidinio raktą ir rezervuotus laukus. Toliau pateiktame istoriniame pavyzdyje pavaizduotas vienas iš Microsoft Twitter paskyros gautas ir kaip dokumentas išsaugotas tvitas.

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

Šiame dokumente svarbūs laukai: `created_at`, `id`, ir `text`.

Tai **2021 m. istorinis Twitter momentinis vaizdas**, o ne nurodymas šiandien naudoti X/Twitter API. API paskyros nereikia. Importuodami pateiktus tvitų objektus, išsaugokite jų tekstines reikšmes `id`, `text` ir `created_at`; praleiskite Cosmos sugeneruotus laukus `_rid`, `_self`, `_etag`, `_attachments` ir `_ts` . Emuliatorius sugeneruoja savo metaduomenis.

## 🚀 Iššūkis


Naudokite dešimt istorinių įrašų iš failo `TwitterData.json` atskirame konteineryje:

1. Sukurkite atskirą darbinę JSON failo kopiją. Kiekviename objekte palikite `id`, `text` ir `created_at`; pašalinkite pirmiau išvardytus Cosmos sugeneruotus laukus.
1. Pasirinkite **New Container**, pasirinkite esamą `SampleDB` duomenų bazę ir pavadinkite konteinerį `Tweets`.
1. Nustatykite skaidinio raktą į `/id`. Patikrinkite, ar naudojate **vietinį emuliatorių**, o ne mokamą Azure paskyrą.
1. Atidarykite `Tweets` ir pasirinkite **Upload Item** norėdami importuoti išvalytą kopiją. Jei jūsų emuliatoriaus variante nėra masinio įkėlimo funkcijos, kiekvienam objektui naudokite **New Item** .
1. Paleiskite `SELECT * FROM c` ir patikrinkite, ar yra **dešimt atskirų elementų**, , kurių kiekvienas turi savo pradinę unikalią tekstinę reikšmę `id`. Neišsaugokite išorinio masyvo kaip vieno elemento.

Pabandykite paleisti kelias SELECT užklausas ir rasti dokumentus, kurių teksto lauke yra Microsoft. Užuomina: pabandykite naudoti raktinį žodį [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Pavyzdinė užklausa: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Naudokite čia parodytą raidžių registrą: šešiuose iš dešimties pateiktų tvitų objektų yra `Microsoft`. Jei emuliatorius nepasiekiamas, vis tiek galite patikrinti JSON ir pritaikyti jam lygiavertį Python filtrą (`'Microsoft' in item['text']`) kad suprastumėte duomenis, tačiau tai **nepatvirtina** Cosmos užklausos vykdymo.

### Pasirenkamas veikimo patikrinimas

Prižiūrėtojo pagalbinis scenarijus [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) atlieka šiuos importavimo ir užklausų bandymus jau veikiančiame **NoSQL** galiniame taške. Emuliatoriaus režimu jis sukuria unikaliai pavadintą patikros duomenų bazę, patikrina `/id` skaidinių raktus ir dokumentų išsaugojimą bei nuskaitymą, tada ištrina tik tą duomenų bazę. Taip pat patikrina, ar pasikartojantis elementas atmetamas su HTTP 409 klaida, o netaisyklinga užklausa – su HTTP 400 klaida. Scenarijus neįdiegia emuliatoriaus, nesukuria Azure paskyros ir netikrina „Data Explorer“ sąsajos.

Iš saugyklos šakninio katalogo įdiekite pasirenkamas priklausomybes į izoliuotą aplinką:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Prieš paleisdami saugiai pateikite `COSMOS_KEY` per savo aplinką ir nustatykite `COSMOS_ENDPOINT` į emuliatoriaus HTTPS galinį tašką (numatytoji reikšmė yra `https://localhost:8081/`). Vadovaukitės oficialiomis sertifikatų importavimo instrukcijomis; `COSMOS_CA_BUNDLE` gali nurodyti patikimų PEM sertifikatų rinkinio vietą. Niekada neišjunkite TLS tikrinimo ir neįtraukite raktų į saugyklą. Tikimasi, kad rezultatai bus **6 žmonės, 4 jaunesni nei 40 metų, 10 tvitų ir 6 Microsoft atitikmenys, skiriant didžiąsias ir mažąsias raides**. Jei trūksta priklausomybių arba konfigūracijos, patikra pažymima kaip blokuojama, o ne sėkminga.

Debesijos bandymai yra atskiras, aiškiai įgaliotas prižiūrėtojo procesas, kuriame naudojamas **autentifikavimas be raktų naudojant Microsoft Entra**, o ne `COSMOS_KEY`. Įgaliotas prižiūrėtojas pirmiausia turi paruošti specialią `dsbeg-validate-*` NoSQL paskyrą, `dsbeg-validation-*` duomenų bazę ir tuščius `Persons`/`Tweets` konteinerius su skaidinio raktu `/id` naudodamas Azure valdymo API. Entra duomenų plokštumos teisės nepakeičia valdymo teisių, reikalingų duomenų bazėms ir konteineriams kurti. Vadovaukitės [gimtosiomis Cosmos DB duomenų plokštumos vaidmenų gairėmis](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), apribodami integruotą „Data Contributor“ vaidmenį tik ta specialia duomenų baze.

Patvirtinę prisijungusio CLI naudotojo tapatybę ir prenumeratą, privačiai nurodykite galinį punktą ir paleiskite:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

Šiuo režimu pagalbinė priemonė tik importuoja ir užklausia duomenis; ji nei sukuria, nei ištrina paruoštos duomenų bazės. Išteklių savininkas privalo ištrinti specialios paskyros/išteklių grupę, vykdydamas `finally` valymo procedūrą, ir nepriklausomai patikrinti, ar išteklių nebėra, net jei tikrinimas nepavyksta. Sėkminga API ataskaita nepatvirtina, kad valymas buvo atliktas. Šiam patikrinimui niekada nesuteikite visos prenumeratos apimties teisių.

Debesijos bandymai gali kainuoti, o jų rezultatai neįrodo, kad veikia vietinis emuliatorius ar jo naudotojo sąsaja. Įprastos „pull request“ užklausos neturi parengti debesijos išteklių ar gauti Azure kredencialų. Jose galima vykdyti standartinės bibliotekos bandymus su fiktyviais duomenimis ir izoliavimo bandymus, naudojant `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Paskaitos pabaigos viktorina](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Apžvalga ir savarankiškas mokymasis

- Šioje skaičiuoklėje yra papildomų formatavimo elementų ir funkcijų, kurios šioje pamokoje neaptariamos. „Microsoft“ siūlo [didelę dokumentacijos ir vaizdo įrašų biblioteką](https://support.microsoft.com/excel) apie „Excel“, jei norėtumėte sužinoti daugiau.

- Šioje architektūros dokumentacijoje išsamiai aprašomos skirtingų neryšių duomenų rūšių charakteristikos: [Neryšiai duomenys ir NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB yra debesijos neryšių duomenų bazė, kurioje taip pat galima saugoti įvairių šioje pamokoje aptartų NoSQL tipų duomenis. Daugiau apie šiuos tipus sužinosite šiame [Cosmos DB „Microsoft Learn“ modulyje](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Užduotis

[Sodos pelnas](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->