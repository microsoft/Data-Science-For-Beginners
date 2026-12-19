# Práce s daty: relační databáze

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/cs/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Práce s daty: relační databáze – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

Je pravděpodobné, že jste někdy v minulosti použili tabulku k ukládání informací. Měli jste sadu řádků a sloupců, přičemž řádky obsahovaly informace (neboli data)a sloupce tyto informace popisovaly (někdy označovaná jako metadata). Relační databáze vychází z tohoto základního principu sloupců a řádků v tabulkách a umožňuje rozložit informace do více tabulek. Díky tomu můžete pracovat se složitějšími daty, předcházet duplicitám a flexibilněji data zkoumat. Pojďme se seznámit s pojmy souvisejícími s relačními databázemi.

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Všechno začíná tabulkami

Základem relační databáze jsou tabulky. Stejně jako v tabulce se i tabulka skládá ze sloupců a řádků. Řádek obsahuje data neboli informace, se kterými chceme pracovat, například název města nebo množství srážek. Sloupce popisují ukládaná data.

Začněme naše zkoumání vytvořením tabulky, do které uložíme informace o městech. Mohli bychom začít jejich názvem a zemí. Tyto údaje bychom mohli uložit do tabulky takto:

| Město     | Země       |
| -------- | ------------- |
| Tokio    | Japonsko         |
| Atlanta  | Spojené státy |
| Auckland | Nový Zéland   |

Všimněte si, že názvy sloupců **Město** a **Země** popisují ukládaná data a každý řádek obsahuje informace o jednom městě.

## Nevýhody přístupu s jedinou tabulkou

Výše uvedená tabulka vám pravděpodobně připadá docela známá. Zkusme do naší rozrůstající se databáze přidat další údaje – roční srážky (v milimetrech). Zaměříme se na roky 2018, 2019 a 2020. Kdybychom je přidali pro Tokio, mohlo by to vypadat takto:

| Město  | Země | Rok | Množství |
| ----- | ------- | ---- | ------ |
| Tokio | Japonsko   | 2020 | 1690   |
| Tokio | Japonsko   | 2019 | 1874   |
| Tokio | Japonsko   | 2018 | 1445   |

Čeho si v naší tabulce všímáte? Možná jste si všimli, že název a zemi města opakujeme stále dokola. Zabírá to poměrně hodně místa a ukládání více kopií je z velké části zbytečné. Koneckonců, Tokio má jen jeden název, který nás zajímá.

Dobře, zkusme něco jiného. Přidejme pro každý rok nový sloupec:

| Město     | Země       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokio    | Japonsko         | 1445 | 1874 | 1690 |
| Atlanta  | Spojené státy | 1779 | 1111 | 1683 |
| Auckland | Nový Zéland   | 1386 | 942  | 1176 |

Tím sice předejdeme duplikaci řádků, ale přibudou další problémy. Pokaždé, když nastane nový rok, bychom museli upravit strukturu tabulky. Navíc s rostoucím objemem dat budou roky ve sloupcích komplikovat načítání a výpočty hodnot.

Proto potřebujeme více tabulek a vztahy mezi nimi. Rozdělením dat můžeme předcházet duplicitám a získat větší flexibilitu při práci s nimi.

## Pojmy související se vztahy

Vraťme se k našim datům a rozhodněme, jak je chceme rozdělit. Víme, že chceme ukládat názvy a země měst, takže nejvhodnější bude jedna tabulka.

| Město     | Země       |
| -------- | ------------- |
| Tokio    | Japonsko         |
| Atlanta  | Spojené státy |
| Auckland | Nový Zéland   |

Než ale vytvoříme další tabulku, musíme zjistit, jak na jednotlivá města odkazovat. Potřebujeme nějaký identifikátor, ID nebo (v terminologii technických databází) primární klíč. Primární klíč je hodnota sloužící k identifikaci konkrétního řádku v tabulce. Mohl by sice vycházet ze samotné hodnoty (například bychom mohli použít název města), téměř vždy by však mělo jít o číslo nebo jiný identifikátor. Nechceme, aby se ID někdy změnilo, protože by se tím narušil vztah. Ve většině případů zjistíte, že primární klíč neboli ID je automaticky generované číslo.

> ✅ Primární klíč se často zkracuje jako PK

### města

| city_id | Město     | Země       |
| ------- | -------- | ------------- |
| 1       | Tokio    | Japonsko         |
| 2       | Atlanta  | Spojené státy |
| 3       | Auckland | Nový Zéland   |

> ✅ V těchto tabulkách je každý `city_id` primárním klíčem: musí být jedinečný a nesmí mít hodnotu NULL. Index pandas DataFrame, který bude představen později, není automaticky primárním klíčem; pandas povoluje duplicitní štítky indexu, pokud jejich jedinečnost neověříte nebo neomezíte.

Po vytvoření tabulky měst uložme údaje o srážkách. Místo opakování úplného popisu každého města můžeme odkazovat na jeho ID. Každému záznamu o srážkách zde přiřadíme `rainfall_id` primární klíč. Primární klíč může také sestávat z několika sloupců: pokud pro každé město existuje jedno roční měření, `(city_id, year)` může jít o jedinečnou kombinaci.

### srážky

| rainfall_id | city_id | Rok | Množství |
| ----------- | ------- | ---- | ------ |
| 1           | 1       | 2018 | 1445   |
| 2           | 1       | 2019 | 1874   |
| 3           | 1       | 2020 | 1690   |
| 4           | 2       | 2018 | 1779   |
| 5           | 2       | 2019 | 1111   |
| 6           | 2       | 2020 | 1683   |
| 7           | 3       | 2018 | 1386   |
| 8           | 3       | 2019 | 942    |
| 9           | 3       | 2020 | 1176   |

Všimněte si **city_id** sloupce v nově vytvořené tabulce **srážek** . Tento sloupec obsahuje hodnoty odkazující na ID v tabulce **měst** . V odborné terminologii relačních databází se tomu říká **cizí klíč**; ; jde o primární klíč z jiné tabulky. Můžete si ho jednoduše představit jako odkaz nebo ukazatel. **city_id** 1 odkazuje na Tokio.

> [!NOTE] 
> Cizí klíč se často zkracuje jako FK

## Načítání dat

Když máme data rozdělená do dvou tabulek, možná vás zajímá, jak je načíst. Pokud používáme relační databázi, například MySQL, SQL Server nebo Oracle, můžeme použít jazyk zvaný Structured Query Language neboli SQL. SQL (někdy vyslovované jako „síkvel“) je standardní jazyk používaný k načítání a úpravám dat v relační databázi.

K načtení dat použijte příkaz `SELECT`. V zásadě **vyberete** sloupce, které chcete zobrazit, **z** tabulky, ve které se nacházejí. Pokud byste chtěli zobrazit pouze názvy měst, mohli byste použít následující příkaz:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` zde uvedete sloupce a `FROM` zde uvedete tabulky.

> [!NOTE] 
> Syntaxe SQL nerozlišuje malá a velká písmena, což znamená, že `select` a `SELECT` znamenají totéž. V závislosti na typu používané databáze se však u sloupců a tabulek mohou rozlišovat malá a velká písmena. Proto je osvědčeným postupem vždy v programování předpokládat, že se rozlišují. Při psaní dotazů SQL je běžnou konvencí zapisovat klíčová slova velkými písmeny.

Výše uvedený dotaz zobrazí všechna města. Představme si, že chceme zobrazit pouze města na Novém Zélandu. Potřebujeme nějaký filtr. Klíčové slovo SQL, které k tomu slouží, je `WHERE`, tedy „kde platí určitá podmínka“.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Cíle výuky a předpoklady

Pomocí výše uvedených tabulek budete vybírat sloupce, filtrovat řádky a spojovat záznamy podle klíčů. Ke čtení nepotřebujete účet ani databázový server. K vypracování úkolu použijte přiložený soubor SQLite a místního klienta SQLite; referenční dotazy vysvětlují očekávané počty záznamů i řádky, které se nespárují.

## Spojování dat

Dosud jsme načítali data z jediné tabulky. Nyní chceme spojit data z tabulek **měst** a **srážek**. . To provedeme tak, že je *spojíme* dohromady. V podstatě vytvoříte rozhraní mezi dvěma tabulkami a spárujete hodnoty ze sloupce každé z nich.

V našem příkladu spárujeme sloupec **city_id** v tabulce **srážek** se sloupcem **city_id** v tabulce **měst**. . Tím se hodnota srážek přiřadí odpovídajícímu městu. Použijeme typ spojení zvaný *vnitřní* spojení, což znamená, že se nezobrazí žádné řádky, které neodpovídají žádnému řádku v druhé tabulce. V našem případě má každé město záznam o srážkách, takže se zobrazí vše.

Načtěme údaje o srážkách za rok 2019 pro všechna naše města.

Postupujeme po krocích. Nejprve spojíme data určením sloupců, které tvoří rozhraní – **city_id** jak už bylo uvedeno výše.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Zvýraznili jsme dva sloupce, které chceme použít, a také skutečnost, že chceme tabulky spojit podle **city_id**. Nyní můžeme přidat příkaz `WHERE` a vyfiltrovat pouze rok 2019.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id
WHERE rainfall.year = 2019;

-- Output

-- city     | amount
-- -------- | ------
-- Tokyo    | 1874
-- Atlanta  | 1111
-- Auckland |  942
```

## Shrnutí

Relační databáze jsou založeny na rozdělení informací do více tabulek, které se následně spojují pro zobrazení a analýzu. To poskytuje vysokou míru flexibility při provádění výpočtů a dalších úpravách dat. Seznámili jste se se základními pojmy relačních databází a s tím, jak spojit dvě tabulky.

## 🚀 Výzva

Na internetu je k dispozici mnoho relačních databází. Data můžete prozkoumat pomocí dovedností, které jste se naučili výše.

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Opakování a samostatné studium

K dispozici je několik zdrojů na webu [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) které vám umožní dále zkoumat SQL a pojmy související s relačními databázemi

- [Popište pojmy relačních dat](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Začínáme s dotazováním pomocí Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL je varianta jazyka SQL)
- [Obsah o SQL na webu Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Úkol

[Zobrazení údajů o letištích](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->