# Práce s daty: nerelační data

|![ Sketchnote vytvořil(a) [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/cs/06-NoSQL.42a91ea0cd5769fe.webp)|
|:---:|
|Práce s daty NoSQL – _Sketchnote vytvořil(a) [@nitya](https://twitter.com/nitya)_ |

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/10)

Data se neomezují na relační databáze. Tato lekce se zaměřuje na nerelační data a představí základy tabulek a NoSQL.

## Cíle výuky a předpoklady

Navážeme na lekci 05 a porovnáme tabulkové sešity s dokumenty JSON, vypočítáme zisk pomocí odkazů na buňky a budeme filtrovat pole dokumentů. Ke cvičení s tabulkami potřebujete Excel nebo LibreOffice Calc. Volitelné cvičení s místním Cosmos DB má níže uvedené požadavky specifické pro jednotlivé platformy a nevyžaduje předplatné Azure.

## Tabulky

Tabulky jsou známým způsobem ukládání a prozkoumávání dat, aniž by bylo nutné nejprve nastavovat databázi. V této lekci se seznámíte s jejich základními součástmi, vzorci a funkcemi. Příklady používají Microsoft Excel; jiné tabulkové aplikace často nabízejí podobné funkce pod jinými názvy.

![Prázdný sešit Microsoft Excel se dvěma listy](../../../../translated_images/cs/parts-of-spreadsheet.120711c82aa18a45.webp)

Tabulka je soubor a bude přístupná v souborovém systému počítače, zařízení nebo cloudového systému souborů. Samotný software může být dostupný v prohlížeči, nebo může jít o aplikaci, kterou je třeba nainstalovat do počítače či stáhnout jako aplikaci. V Excelu se tyto soubory označují také jako **sešity** a tento termín budeme používat i ve zbytku této lekce.

Sešit obsahuje jeden nebo více **listů**, označených jednotlivými kartami. List obsahuje **buňky**, které uchovávají hodnoty nebo vzorce. Buňka je průsečík řádku a sloupce: sloupce se označují písmeny a řádky čísly. Například `B3` je buňka ve sloupci B, řádku 3. Buňky záhlaví popisují význam hodnot v řádku nebo sloupci.

K procvičení těchto pojmů použijeme přiložený příklad inventáře, který byl původně distribuován prostřednictvím [šablon Microsoftu](https://templates.office.com/).

### Správa inventáře 

Soubor tabulky s názvem „InventoryExample“ je formátovaná tabulka položek inventáře a obsahuje tři listy s kartami „Inventory List“, „Inventory Pick List“ a „Bin Lookup“. Řádek 4 na listu Inventory List tvoří záhlaví, které popisuje význam jednotlivých buněk ve sloupci.

Otevřete kopii souboru `InventoryExample.xltm` v Excelu s **zakázanými makry**. Cvičení zaměřené na čtení vzorců nevyžaduje VBA. V LibreOffice Calc si prohlédněte vzorce, ale počítejte s určitými rozdíly ve formátování; ani načtení souboru, ani zobrazení hodnoty uložené v mezipaměti nepotvrzuje přepočítání.

![Zvýrazněný vzorec z příkladu seznamu inventáře v Microsoft Excelu](../../../../translated_images/cs/formula-excel.ad1068c220892f5e.webp)

Někdy hodnota buňky závisí na hodnotách jiných buněk. Tabulka Inventory List sleduje náklady na každou položku inventáře. Co když ale potřebujeme zjistit hodnotu celého inventáře? [**Vzorce**](https://support.microsoft.com/en-us/office/overview-of-formulas-34519a4e-1e8d-4f4b-84d4-d642c4f63263) provádějí operace s daty v buňkách a v tomto příkladu slouží k výpočtu hodnoty inventáře. Tato tabulka použila ve sloupci Inventory Value vzorec, který vypočítává hodnotu každé položky vynásobením množství pod záhlavím QTY a jejích nákladů v buňkách pod záhlavím COST. Po dvojitém kliknutí na buňku nebo jejím zvýraznění se zobrazí vzorec. Všimněte si, že vzorce začínají rovnítkem, za kterým následuje výpočet nebo operace. 

![Zvýrazněná funkce z příkladu seznamu inventáře v Microsoft Excelu](../../../../translated_images/cs/function-excel.be2ae4feddc10ca0.webp)

K sečtení sloupce Inventory Value použijte funkci Excelu [**SUM**](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89). Funkce je pojmenovaný výpočet; její **argumenty** jsou hodnoty nebo rozsahy buněk, se kterými pracuje. Například `=SUM(D5:D10)` sečte hodnoty v buňkách D5 až D10. V příkladu inventáře si prohlédněte vzorec v buňce `B3` a zjistěte, které buňky s hodnotou inventáře jsou zahrnuty do součtu.

## NoSQL

NoSQL je souhrnný termín pro různé způsoby ukládání nerelačních dat a lze jej vykládat jako „non-SQL“, „nerelační“ nebo „nejen SQL“. Tyto typy databázových systémů lze rozdělit do 4 kategorií.

![Grafické znázornění úložiště klíč–hodnota se 4 jedinečnými číselnými klíči přiřazenými ke 4 různým hodnotám](../../../../translated_images/cs/kv-db.e8f2b75686bbdfcb.webp)
> Zdroj: [blog Michała Białeckého](https://www.michalbialecki.com/2018/03/18/azure-cosmos-db-key-value-database-cloud/)

[Klíč–hodnota](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#keyvalue-data-stores) databáze párují jedinečné klíče, které slouží jako jedinečné identifikátory přiřazené k hodnotám. Tyto dvojice se ukládají pomocí [hašovací tabulky](https://www.hackerearth.com/practice/data-structures/hash-tables/basics-of-hash-tables/tutorial/) s vhodnou hašovací funkcí.


![Grafické znázornění grafového úložiště dat, které ukazuje vztahy mezi lidmi, jejich zájmy a místy](../../../../translated_images/cs/graph-db.d13629152f79a9da.webp)
> Zdroj: [Microsoft](https://docs.microsoft.com/en-us/azure/cosmos-db/graph/graph-introduction#graph-database-by-example)

[Grafové](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#graph-data-stores) databáze popisují vztahy v datech a jsou znázorněny jako soubor uzlů a hran. Uzel představuje entitu, tedy něco, co existuje v reálném světě, například studenta nebo bankovní výpis. Hrany představují vztahy mezi dvěma entitami. Každý uzel a každá hrana mají vlastnosti, které poskytují další informace o uzlech a hranách.

![Grafické znázornění sloupcového úložiště dat s databází zákazníků a dvěma skupinami sloupců nazvanými Identity a Contact Info](../../../../translated_images/cs/columnar-db.ffcfe73c3e9063a8.webp)

[Sloupcová](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#columnar-data-stores) úložiště dat organizují data do sloupců a řádků podobně jako relační datová struktura, ale každý sloupec je rozdělen do skupin nazývaných skupiny sloupců. Všechna data v jednom sloupci spolu souvisejí a lze je načíst i změnit jako jeden celek. 


### Dokumentová úložiště dat s Azure Cosmos DB 

[Dokumentová](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data#document-data-stores) úložiště dat vycházejí z konceptu úložiště klíč–hodnota a tvoří je řada polí a objektů. V této části se seznámíte s dokumentovými databázemi prostřednictvím emulátoru Cosmos DB. 

Azure Cosmos DB for NoSQL ukládá dokumenty JSON a podporuje dotazovací jazyk podobný SQL. `SELECT` a `WHERE` vám bude povědomé z [předchozí lekce](../05-relational-databases/README.md), ale nejde o stejný dialekt SQL ani relační model. Například spojení v Cosmos DB fungují v rámci jedné položky, nikoli mezi kontejnery, jako relační spojení mezi tabulkami. Pomocí místního emulátoru Cosmos DB si procvičíme import dokumentů a dotazování.

Dokument je kolekce polí a hodnot objektů, přičemž pole popisují, co hodnota objektu představuje. Níže je uveden příklad dokumentu.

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

Pole, která nás v tomto dokumentu zajímají: `firstname`, `id`a `age`. Zbývající pole s podtržítky vytvořil Cosmos DB.

#### Prozkoumávání dat pomocí emulátoru Cosmos DB

Použijte místní emulátor **Azure Cosmos DB for NoSQL** , nikoli placený účet Azure. V [oficiálním průvodci nastavením](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-develop-emulator) je k dispozici instalační program pro Windows (64bitový Windows 10/11 nebo Windows Server 2019, instalace s oprávněními správce, alespoň 2 GB RAM a 10 GB místa na disku). Podle tohoto průvodce spusťte emulátor a otevřete jeho místní Data Explorer. Instalujte jej pouze na počítač, na kterém máte oprávnění měnit certifikáty a pravidla brány firewall.

Uživatelé systému/Linux nebo macOS by si měli prostudovat [varianty emulátoru a jejich omezení](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator) a také [dokumentaci k emulátoru Linuxu](https://learn.microsoft.com/en-us/azure/cosmos-db/emulator-linux), místo aby předpokládali, že postup pro Windows lze použít beze změn. Jednotlivé varianty se liší podporovanými platformami a funkcemi. Postupujte podle pokynů k importu certifikátu; nevypínejte ověřování TLS. Tyto zdrojové pokyny byly zkontrolovány v prosinci 2026; uživatelské rozhraní emulátoru nebylo při této aktualizaci ověřeno.

Emulátor otevře okno prohlížeče, ve kterém můžete prozkoumávat dokumenty v zobrazení Explorer.

![Zobrazení Explorer v emulátoru Cosmos DB](../../../../translated_images/cs/cosmosdb-emulator-explorer.a1c80b1347206fe2.webp)

Vytvořte místní databázi s názvem `SampleDB` a kontejner s názvem `Persons` s klíčem oddílu `/id`. Kontejner obsahuje dokumenty. Aby byly výsledky reprodukovatelné, použijte šest záznamů z `PersonsData.json`, **nikoli** sadu dat „Start with Sample“, která se může lišit podle verze. Pomocí možnosti **New Item**, vložte vždy jeden objekt a přidejte jedinečný řetězec `id` (`"person-1"` až `"person-6"`), poté jej uložte. Nekopírujte vnější pole JSON jako jednu položku. Pokud použijete uživatelské rozhraní pro hromadné nahrávání, ověřte, že importuje šest samostatných dokumentů a vytváří nebo zachovává jedinečné řetězcové identifikátory.

![Prozkoumávání ukázkových dat v emulátoru Cosmos DB](../../../../translated_images/cs/cosmosdb-emulator-persons.bf640586a7077c89.webp)

#### Dotazování dokumentových dat pomocí emulátoru Cosmos DB

Na ukázková data se můžeme také dotazovat kliknutím na nové tlačítko SQL Query (druhé tlačítko zleva).

`SELECT * FROM c` , které vrátí všechny dokumenty v kontejneru. Přidejme klauzuli where a najděme všechny osoby mladší než 40 let.

`SELECT * FROM c where c.age < 40`

 ![Spuštění dotazu SELECT nad ukázkovými daty v emulátoru Cosmos DB, který vyhledává dokumenty s hodnotou pole age menší než 40](../../../../translated_images/cs/cosmosdb-emulator-persons-query.6905ebb497e3cd04.webp)

U šesti přiložených osob dotaz vrátí **čtyři** dokumenty: Christophe, Prema, Arthur a Zoe. Starší snímek obrazovky ukazuje jinou ukázkovou sadu; výsledky by měly odpovídat přiloženým záznamům.

#### JSON a dokumenty

JSON představuje objekty, pole a primitivní hodnoty. Soubor `PersonsData.json` obsahuje výše uvedených šest objektů. Před importem ověřte jedinečné řetězcové identifikátory a klíč oddílu; odpověď JSON není automaticky platnou položkou databáze.

Odpověď JSON rozhraní API může před použitím jako položka databáze vyžadovat úpravu: zkontrolujte její strukturu, identifikátor, klíč oddílu a rezervovaná pole. Níže uvedený historický příklad představuje jeden tweet získaný z účtu Microsoftu na Twitteru a uložený jako dokument.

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

Pole, která nás v tomto dokumentu zajímají: `created_at`, `id`a `text`.

Jde o **historický snímek Twitteru z roku 2021**, , nikoli o pokyn k volání dnešního rozhraní API X/Twitteru. Účet API není potřeba. Při importu dodaných objektů tweetů zachovejte jejich řetězcové hodnoty `id`, `text` a `created_at`; vynechte metadata generovaná Cosmos DB `_rid`, `_self`, `_etag`, `_attachments` a `_ts` . Emulátor vytváří vlastní metadata.

## 🚀 Výzva


Použijte deset historických záznamů v souboru `TwitterData.json` v samostatném kontejneru:

1. Vytvořte samostatnou pracovní kopii souboru JSON. U každého objektu ponechte `id`, `text` a `created_at`; odeberte pole generovaná Cosmos DB uvedená výše.
1. Vyberte **New Container**, zvolte stávající `SampleDB` databázi a pojmenujte kontejner `Tweets`.
1. Nastavte klíč oddílu na `/id`. Ověřte, že používáte **místní emulátor**, , nikoli zpoplatněný účet Azure.
1. Otevřete `Tweets` a použijte **Upload Item** k importu upravené kopie. Pokud vaše varianta emulátoru hromadné nahrávání nepodporuje, použijte pro každý objekt možnost **New Item** .
1. Spusťte `SELECT * FROM c` a ověřte **deset samostatných položek**, , z nichž každá má svůj původní jedinečný řetězec `id`. Neukládejte vnější pole jako jednu položku.

Zkuste spustit několik dotazů select a vyhledat dokumenty, které obsahují Microsoft v textovém poli. Nápověda: zkuste použít klíčové slovo [LIKE](https://docs.microsoft.com/en-us/azure/cosmos-db/sql/sql-query-keywords#using-like-with-the--wildcard-character)

Referenční dotaz: `SELECT c.id, c.text FROM c WHERE c.text LIKE '%Microsoft%'`. Použijte přesně uvedenou velikost písmen: šest z deseti dodaných objektů tweetů obsahuje `Microsoft`. Pokud emulátor není k dispozici, můžete si přesto prohlédnout JSON a použít ekvivalentní filtr Pythonu (`'Microsoft' in item['text']`) k porozumění datům, ale tím **neověříte** provádění dotazů Cosmos.

### Volitelné ověření za běhu

Pomocný skript správce [`validate_cosmos.py`](../../../../2-Working-With-Data/tests/validate_cosmos.py) provádí tyto importy a dotazy vůči již spuštěnému koncovému bodu **NoSQL** . V režimu emulátoru vytvoří jedinečně pojmenovanou ověřovací databázi, zkontroluje `/id` klíče oddílů a zpětné načtení dokumentů a poté odstraní pouze tuto databázi. Ověří také, že duplicitní položka bude odmítnuta s HTTP 409 a nesprávně formovaný dotaz s HTTP 400. Nenainstaluje emulátor, nezřídí účet Azure ani neověří uživatelské rozhraní Data Explorer.

V kořenovém adresáři úložiště nainstalujte volitelné závislosti do izolovaného prostředí:

```shell
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python 2-Working-With-Data/tests/validate_cosmos.py --run
```

Před spuštěním zadejte `COSMOS_KEY` soukromě prostřednictvím prostředí a nastavte `COSMOS_ENDPOINT` na koncový bod HTTPS emulátoru (výchozí hodnota je `https://localhost:8081/`). Postupujte podle oficiálních pokynů k importu certifikátu; `COSMOS_CA_BUNDLE` může odkazovat na důvěryhodný svazek certifikátů PEM. Nikdy nevypínejte ověřování TLS ani neukládejte klíče do úložiště. Očekávané počty jsou **6 osob, 4 mladší 40 let, 10 tweetů a 6 shod s Microsoftem rozlišujících velikost písmen**. Chybějící závislosti nebo konfigurace znamenají, že kontrola je blokována, nikoli úspěšná.

Testování v cloudu je samostatná, výslovně autorizovaná cesta pro správce a používá **bezklíčové ověřování Microsoft Entra**, nikoli `COSMOS_KEY`. Autorizovaný správce musí nejprve připravit vyhrazený `dsbeg-validate-*` účet NoSQL, `dsbeg-validation-*` databázi a prázdné `Persons`/`Tweets` kontejnery s klíčem oddílu `/id` pomocí rozhraní API pro správu Azure. Oprávnění Entra pro datovou rovinu nenahrazují oprávnění ke správě potřebná k vytváření databází a kontejnerů. Použijte [pokyny k nativním rolím Cosmos DB pro datovou rovinu](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control)a omezte předdefinovanou roli Přispěvatel dat pouze na tuto vyhrazenou databázi.

Po ověření identity přihlášené v CLI a předplatného bezpečně zadejte koncový bod a spusťte:

```shell
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription "<verified-subscription>" --database "<dedicated-database>" --report "<report-path>"
```

V tomto režimu pomocný nástroj pouze importuje a dotazuje data; připravenou databázi nevytváří ani nemaže. Vlastník prostředků musí odstranit vyhrazený účet/skupinu prostředků v rámci cesty pro `finally` čištění a nezávisle ověřit, že prostředky již neexistují, a to i v případě, že ověření selže. Úspěšné hlášení rozhraní API nepotvrzuje, že čištění proběhlo. Pro tuto kontrolu nikdy neudělujte oprávnění pro celé předplatné.

Testování v cloudu může být zpoplatněno a jeho výsledek nedokazuje, že místní emulátor nebo jeho uživatelské rozhraní funguje. Běžné žádosti o začlenění změn nesmějí zřizovat cloudové prostředky ani získat přihlašovací údaje Azure. Mohou spouštět testy přípravku ze standardní knihovny a testy izolace s využitím `python -m unittest discover -s 2-Working-With-Data/tests -p test_cosmos.py -v`.

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ds/quiz/11)



## Opakování a samostudium

- Tato tabulka obsahuje další možnosti formátování a funkce, kterým se tato lekce nevěnuje. Microsoft nabízí [rozsáhlou knihovnu dokumentace a videí](https://support.microsoft.com/excel) o Excelu, pokud se chcete dozvědět více.

- Tato architektonická dokumentace podrobně popisuje vlastnosti různých typů nerelačních dat: [Nerelační data a NoSQL](https://docs.microsoft.com/en-us/azure/architecture/data-guide/big-data/non-relational-data)

- Cosmos DB je cloudová nerelační databáze, která může ukládat také různé typy NoSQL zmíněné v této lekci. Více se o těchto typech dozvíte v tomto [výukovém modulu Microsoft Learn o Cosmos DB](https://docs.microsoft.com/en-us/learn/paths/work-with-nosql-data-in-azure-cosmos-db/)

## Zadání

[Zisky ze sody](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->