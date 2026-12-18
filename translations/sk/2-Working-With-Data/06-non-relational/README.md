# Práca s údajmi: nerelačné údaje

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Práca s údajmi NoSQL – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Údaje sa neobmedzujú na relačné databázy. Táto lekcia sa zameriava na nerelačné údaje a predstaví základy tabuliek a databáz NoSQL.

## Ciele vzdelávania a predpoklady

Nadviažte na lekciu 05 a porovnajte tabuľkové zošity s dokumentmi JSON, vypočítajte zisk pomocou odkazov na bunky a filtrujte polia dokumentov. Na cvičenie s tabuľkami potrebujete Excel alebo LibreOffice Calc. Voliteľné cvičenie s lokálnou databázou Cosmos DB má nižšie uvedené požiadavky špecifické pre jednotlivé platformy a nevyžaduje predplatné Azure.

## Tabuľky

Tabuľky sú známy spôsob ukladania a skúmania údajov bez toho, aby ste najprv museli nastaviť databázu. V tejto lekcii sa naučíte ich základné súčasti, vzorce a funkcie. Príklady používajú Microsoft Excel; iné tabuľkové aplikácie často ponúkajú podobné funkcie pod inými názvami.

![Prázdny zošit programu Microsoft Excel s dvoma hárkami](../../../../translated_images/sk/parts-of-spreadsheet.120711c82aa18a45.webp)

Tabuľka je súbor a bude dostupná v súborovom systéme počítača, zariadenia alebo cloudovom súborovom systéme. Samotný softvér môže fungovať v prehliadači alebo ísť o aplikáciu, ktorú treba nainštalovať do počítača alebo stiahnuť ako aplikáciu. V Exceli sa tieto súbory označujú aj ako **zošity** a tento názov budeme používať počas zvyšku tejto lekcie.

Zošit obsahuje jeden alebo viac **hárkov**, ktoré sú označené kartou. Hárok obsahuje **bunky**, v ktorých sú uložené hodnoty alebo vzorce. Bunka je priesečníkom riadka a stĺpca: stĺpce sú označené písmenami a riadky číslami. Napríklad `B3` je bunka v stĺpci B a riadku 3. Hlavičkové bunky opisujú význam hodnôt v riadku alebo stĺpci.

Na precvičenie týchto pojmov použijeme priložený príklad inventára, ktorý bol pôvodne distribuovaný prostredníctvom [šablón Microsoft](https://templates.office.com/).

### Správa inventára 

Súbor tabuľky s názvom „InventoryExample“ je formátovaná tabuľka položiek inventára a obsahuje tri hárky s kartami „Inventory List“, „Inventory Pick List“ a „Bin Lookup“. Riadok 4 hárka Inventory List je hlavičkou, ktorá opisuje hodnotu každej bunky v stĺpci hlavičky.

Otvorte kópiu súboru `InventoryExample.xltm` v programe Excel s **vypnutými makrami**. Na cvičenie s čítaním vzorcov nie je potrebné VBA. V LibreOffice Calc si prezrite vzorce, no počítajte s určitými rozdielmi vo formátovaní; ani načítanie súboru, ani zobrazenie uloženej hodnoty nepotvrdzuje opätovný výpočet.

![Zvýraznený vzorec z príkladu inventárneho zoznamu v programe Microsoft Excel](../../../../translated_images/sk/formula-excel.ad1068c220892f5e.webp)

Niekedy hodnota bunky závisí od hodnôt v iných bunkách. Tabuľka Inventory List sleduje náklady na každú položku v inventári, ale čo ak potrebujeme zistiť hodnotu všetkých položiek v inventári? [**Vzorce**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) vykonávajú operácie s údajmi v bunkách a v tomto príklade sa používajú na výpočet hodnoty inventára. Táto tabuľka používa vzorec v stĺpci Inventory Value na výpočet hodnoty každej položky vynásobením množstva pod hlavičkou QTY a jej ceny hodnotou v bunke pod hlavičkou COST. Dvojitým kliknutím na bunku alebo jej zvýraznením zobrazíte vzorec. Všimnite si, že vzorce sa začínajú znamienkom rovnosti, za ktorým nasleduje výpočet alebo operácia. 

![Zvýraznená funkcia z príkladu inventárneho zoznamu v programe Microsoft Excel](../../../../translated_images/sk/function-excel.be2ae4feddc10ca0.webp)

Na výpočet súčtu stĺpca Inventory Value použite funkciu [**SUM**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Funkcia je pomenovaný výpočet; jej **argumenty** sú hodnoty alebo rozsahy buniek, ktoré používa. Napríklad `=SUM(D5:D10)` sčíta hodnoty v bunkách D5 až D10. V príklade inventára si prezrite vzorec v bunke `B3` a zistite, ktoré bunky s hodnotami inventára sú zahrnuté do súčtu.

## NoSQL

NoSQL je zastrešujúci pojem pre rôzne spôsoby ukladania nerelačných údajov a možno ho chápať ako „non-SQL“, „nerelačný“ alebo „nielen SQL“. Tieto typy databázových systémov možno rozdeliť do 4 kategórií.

![Grafické znázornenie úložiska kľúč-hodnota so 4 jedinečnými číselnými kľúčmi priradenými k 4 rôznym hodnotám](../../../../translated_images/sk/kv-db.e8f2b75686bbdfcb.webp)
> Zdroj: [blog Michała Białeckeho](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Kľúč-hodnota](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) Databázy ukladajú dvojice jedinečných kľúčov, ktoré sú jedinečnými identifikátormi priradenými k hodnotám. Tieto dvojice sa ukladajú pomocou [hašovacej tabuľky](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) s vhodnou hašovacou funkciou.


![Grafické znázornenie grafového úložiska s prepojeniami medzi ľuďmi, ich záujmami a miestami](../../../../translated_images/sk/graph-db.d13629152f79a9da.webp)
> Zdroj: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Grafové](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) databázy opisujú vzťahy v údajoch a znázorňujú sa ako súbor uzlov a hrán. Uzol predstavuje entitu, teda niečo, čo existuje v skutočnom svete, napríklad študenta alebo bankový výpis. Hrany predstavujú vzťah medzi dvoma entitami. Každý uzol a hrana majú vlastnosti, ktoré poskytujú ďalšie informácie o jednotlivých uzloch a hranách.

![Grafické znázornenie stĺpcového úložiska s databázou zákazníkov a dvoma skupinami stĺpcov s názvami Identity a Contact Info](../../../../translated_images/sk/columnar-db.ffcfe73c3e9063a8.webp)

[Stĺpcové](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) úložiská organizujú údaje do stĺpcov a riadkov podobne ako relačná dátová štruktúra, ale každý stĺpec je rozdelený do skupín nazývaných rodiny stĺpcov. Všetky údaje v rámci jedného stĺpca spolu súvisia a možno ich načítať a meniť ako jednu jednotku. 


### Úložiská dokumentov s Azure Cosmos DB 

[Dokumentové](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) úložiská vychádzajú z konceptu úložiska kľúč-hodnota a pozostávajú zo série polí a objektov. V tejto časti preskúmame dokumentové databázy pomocou emulátora Cosmos DB. 

Azure Cosmos DB for NoSQL ukladá dokumenty JSON a podporuje dotazovací jazyk podobný SQL. `SELECT` a `WHERE` vám bude povedomý z [predchádzajúcej lekcie](../05-relational-databases/README.md), nejde však o rovnaký dialekt SQL ani relačný model. Spojenia v Cosmos DB napríklad fungujú v rámci jednej položky, nie medzi kontajnermi tak, ako relačné spojenia medzi tabuľkami. Pomocou lokálneho emulátora Cosmos DB si precvičíme import dokumentov a zadávanie dotazov.

Dokument je súbor polí a hodnôt objektov, pričom polia opisujú, čo hodnota objektu predstavuje. Nižšie je uvedený príklad dokumentu.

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

Polia, ktoré nás v tomto dokumente zaujímajú, sú: `firstname`, `id`a `age`. Zvyšné polia s podčiarkovníkmi vytvorila databáza Cosmos DB.

#### Skúmanie údajov pomocou emulátora Cosmos DB

Použite **Azure Cosmos DB for NoSQL** lokálny emulátor, nie platené konto Azure. V [oficiálnej príručke na nastavenie](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) nájdete inštalátor pre Windows (64-bitový Windows 10/11 alebo Windows Server 2019, inštaláciu s oprávneniami správcu, aspoň 2 GB pamäte RAM a 10 GB miesta na disku). Podľa tejto príručky spustite emulátor a otvorte jeho lokálny Data Explorer. Inštalujte ho iba na počítač, v ktorom máte povolenie meniť certifikáty a pravidlá brány firewall.

Používatelia systému Linux/a macOS by si mali prečítať informácie o [variantách emulátora a ich obmedzeniach](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) a [dokumentáciu k emulátoru pre Linux](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), namiesto predpokladu, že postup pre Windows bude fungovať bez zmien. Varianty sa líšia podporovanými platformami a funkciami. Postupujte podľa pokynov na import certifikátu; nevypínajte overovanie TLS. Tieto zdrojové pokyny boli skontrolované v decembri 2026; používateľské rozhranie emulátora sa počas tejto aktualizácie neskúšalo.

Emulátor otvorí okno prehliadača, v ktorom môžete pomocou zobrazenia Explorer skúmať dokumenty.

![Zobrazenie Explorer v emulátore Cosmos DB](../../../../translated_images/sk/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Vytvorte lokálnu databázu s názvom `SampleDB` a kontajner s názvom `Persons` s kľúčom oddielu `/id`. Kontajner uchováva dokumenty. Ak chcete dosiahnuť reprodukovateľné výsledky, použite šesť záznamov z `PersonsData.json`, **nie** množinu údajov „Start with Sample“, ktorá sa môže líšiť podľa verzie. Pomocou možnosti **New Item**, vložte jeden objekt naraz a pridajte jedinečný reťazec `id` (`"person-1"` až po `"person-6"`), potom ho uložte. Nekopírujte vonkajšie pole JSON ako jednu položku. Ak používate používateľské rozhranie na hromadné nahrávanie, overte, že importuje šesť samostatných dokumentov a vytvára alebo zachováva jedinečné reťazcové identifikátory.

![Skúmanie vzorových údajov v emulátore Cosmos DB](../../../../translated_images/sk/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Dotazovanie dokumentových údajov pomocou emulátora Cosmos DB

Vzorové údaje možno vyhľadať aj kliknutím na nové tlačidlo SQL Query (druhé tlačidlo zľava).

`SELECT * FROM c` vráti všetky dokumenty v kontajneri. Pridajme klauzulu where a nájdime všetkých, ktorí majú menej ako 40 rokov.

`SELECT * FROM c where c.age < 40`

 ![Spustenie dotazu SELECT nad vzorovými údajmi v emulátore Cosmos DB na nájdenie dokumentov, ktorých hodnota poľa age je menšia ako 40](../../../../translated_images/sk/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

Pri šiestich priložených osobách dotaz vráti **štyri** dokumenty: Christophe, Prema, Arthur a Zoe. Staršia snímka obrazovky zobrazuje inú vzorovú množinu; výsledky by mali zodpovedať priloženým záznamom.

#### JSON a dokumenty

JSON reprezentuje objekty, polia a primitívne hodnoty. Súbor `PersonsData.json` obsahuje šesť vyššie uvedených objektov. Pred importom overte jedinečné reťazcové identifikátory a kľúč oddielu; odpoveď JSON nie je automaticky platnou položkou databázy.

Odpoveď JSON z rozhrania API si pred použitím ako databázovej položky možno treba upraviť: skontrolujte jej štruktúru, identifikátor, kľúč oddielu a rezervované polia. Nasledujúci historický príklad predstavuje jeden príspevok získaný z účtu Microsoft na Twitteri a uložený ako dokument.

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

Polia, ktoré nás v tomto dokumente zaujímajú, sú: `created_at`, `id`a `text`.

Ide o **historickú snímku Twitteru z roku 2021**, nie o pokyn na volanie dnešného rozhrania API služby X/Twitter. Konto rozhrania API nie je potrebné. Pri importe dodaných objektov tweetov zachovajte ich reťazcové hodnoty `id`, `text` a `created_at`vynechajte polia generované službou Cosmos `_rid`, `_self`, `_etag`, `_attachments` a `_ts` . Emulátor vytvorí vlastné metadáta.

## 🚀 Výzva


Použite desať historických záznamov v súbore `TwitterData.json` v samostatnom kontajneri:

1. Vytvorte samostatnú pracovnú kópiu súboru JSON. V každom objekte ponechajte `id`, `text` a `created_at`; odstráňte vyššie uvedené polia generované službou Cosmos.
1. Vyberte možnosť **New Container**, vyberte existujúcu `SampleDB` databázu a pomenujte kontajner `Tweets`.
1. Nastavte kľúč oddielu na hodnotu `/id`. Uistite sa, že používate **lokálny emulátor**, a nie spoplatnené konto Azure.
1. Otvorte `Tweets` a pomocou možnosti **Upload Item** importujte upravenú kópiu. Ak variant emulátora nepodporuje hromadné nahrávanie, použite možnosť **New Item** pre každý objekt.
1. Spustite `SELECT * FROM c` a overte **desať samostatných položiek**, každú s pôvodným jedinečným reťazcovým identifikátorom `id`. Neukladajte vonkajšie pole ako jednu položku.

Skúste spustiť niekoľko dotazov select a nájsť dokumenty, ktorých textové pole obsahuje Microsoft. Tip: skúste použiť kľúčové slovo [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Referenčný dotaz: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Použite tu zobrazenú veľkosť písmen: šesť z desiatich dodaných objektov tweetov obsahuje `Microsoft`. Ak emulátor nie je k dispozícii, stále môžete skontrolovať JSON a použiť ekvivalentný filter v Pythone (`'Microsoft' in item['text']`) na porozumenie údajom, ale týmto **neoveríte** vykonanie dotazu v Cosmos.

### Voliteľné overenie za behu

Pomocný nástroj správcu [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) vykonáva tieto importy a dotazy voči už spustenej službe **NoSQL** endpointu. V režime emulátora vytvorí jedinečne pomenovanú overovaciu databázu, skontroluje `/id` kľúče oddielov a načítanie dokumentov po ich uložení a následne odstráni iba túto databázu. Overí aj to, že sa duplicitná položka odmietne s kódom HTTP 409 a chybný dotaz s kódom HTTP 400. Neinštaluje emulátor, nezriaďuje konto Azure ani neoveruje používateľské rozhranie Data Explorer.

V koreňovom priečinku repozitára nainštalujte voliteľné závislosti do izolovaného prostredia:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Pred spustením poskytnite `COSMOS_KEY` súkromne prostredníctvom prostredia a nastavte `COSMOS_ENDPOINT` na HTTPS endpoint vášho emulátora (predvolená hodnota je `https://localhost:8081/`). Postupujte podľa oficiálnych pokynov na import certifikátu; `COSMOS_CA_BUNDLE` môže odkazovať na dôveryhodný súbor balíka certifikátov PEM. Nikdy nevypínajte overovanie TLS ani neukladajte kľúče do repozitára. Očakávané počty sú **6 osôb, 4 osoby mladšie ako 40 rokov, 10 tweetov a 6 zhôd s reťazcom Microsoft pri rozlišovaní veľkých a malých písmen**. Chýbajúce závislosti alebo konfigurácia znamenajú, že kontrola je zablokovaná, nie že prešla.

Testovanie v cloude je samostatná, výslovne autorizovaná cesta pre správcov a používa **autentifikáciu Microsoft Entra bez kľúča**, nie `COSMOS_KEY`. Autorizovaný správca musí najprv pripraviť vyhradený `dsbeg-validate-*` účet NoSQL, `dsbeg-validation-*` databázu a prázdne `Persons`/`Tweets` kontajnery s kľúčom oblasti `/id` prostredníctvom rozhraní API na správu Azure. Povolenia dátovej roviny Entra nenahrádzajú povolenia na správu potrebné na vytváranie databáz a kontajnerov. Použite [pokyny k natívnej role dátovej roviny Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control), pričom vstavanú rolu Data Contributor obmedzte na túto vyhradenú databázu.

Po potvrdení identity prihláseného používateľa v CLI a predplatného zadajte súkromne koncový bod a spustite:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

V tomto režime pomocný nástroj iba importuje údaje a zadáva nad nimi dotazy; pripravenú databázu nevytvára ani neodstraňuje. Vlastník prostriedku musí odstrániť vyhradený účet/a skupinu prostriedkov v `finally` ceste čistenia a nezávisle overiť, že prostriedok už neexistuje, aj keď overenie zlyhá. Úspešné hlásenie API nepotvrdzuje, že čistenie prebehlo. Na túto kontrolu nikdy neudeľujte povolenia pre celé predplatné.

Testovanie v cloude môže byť spoplatnené a jeho výsledok nedokazuje, že lokálny emulátor alebo jeho používateľské rozhranie funguje. Bežné žiadosti o začlenenie zmien nesmú vytvárať cloudové prostriedky ani dostávať poverenia Azure. Môžu spúšťať testy izolácie a testy využívajúce fixture zo štandardnej knižnice pomocou `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Opakovanie a samoštúdium

- Táto tabuľka obsahuje aj ďalšie možnosti formátovania a funkcie, ktorým sa táto lekcia nevenuje. Microsoft má k dispozícii [rozsiahlu knižnicu dokumentácie a videí](https://support.microsoft.com/excel) o Exceli, ak sa chcete dozvedieť viac.

- Táto architektonická dokumentácia podrobne opisuje charakteristiky rôznych typov nerelačných údajov: [Nerelačné údaje a NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB je cloudová nerelačná databáza, v ktorej možno ukladať aj rôzne typy NoSQL uvedené v tejto lekcii. Viac informácií o týchto typoch nájdete v tomto [vzdelávacom module Microsoft Learn o Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Zadanie

[Zisky zo sódy](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->