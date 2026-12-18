# Studijní průvodce: získejte jistotu při práci s daty

Vítejte! Nemusíte rozumět celému oboru datové vědy, než
začnete. Začněte otázkou, která vás zajímá, projděte si jeden malý příklad
a využijte, co jste se naučili, k položení lepší otázky.

Tento průvodce vám pomůže projít [kurikulem o 20 lekcích](README.md#lessons).
Je doplňkem lekcí, nikoli náhradou jejich vysvětlení,
datových sad, kvízů nebo úkolů. Průběžně si dělejte vlastní poznámky.

## Úvod

Datová věda využívá pozorování k prozkoumání otázek. Například seznam
denních teplot vám pomůže popsat týden, ale nedokáže vysvětlit všechny
důvody změny počasí. Umět rozlišit, co data ukazují a co z nich
nelze vyvodit, je stejně důležité jako naučit se psát kód.

Postupně se dostanete od otázek a zodpovědného používání dat k jejich přípravě, grafům
a komunikaci. V pozdějších lekcích se seznámíte s cloudovými službami a strojovým
učením, při kterém se program učí rozpoznávat vzorce z příkladů. Nejprve si projděte místní
aktivity; k začátku nepotřebujete účet Azure.

## Cíle učení

Cílem je vysvětlit své volby, nejen zopakovat výstup. Užitečný
výsledek uvádí otázku, použitá data, provedené kroky a omezení
vašeho závěru.

Pomocí následujících cílů ověřte svůj pokrok. Pokud vám některý stále připadá neznámý,
vraťte se k příslušné lekci a vyzkoušejte menší příklad, než budete pokračovat.

- **Položte užitečnou otázku**: Určete, co se chcete dozvědět a zda vám dostupná
  pozorování mohou pomoci najít odpověď.
- **Pracujte s daty zodpovědně**: Ověřte si oprávnění, soukromí a možnou předpojatost,
  tedy systematické zkreslení dat nebo způsobu jejich interpretace.
- **Připravte a prozkoumejte pozorování**: Najděte chybějící hodnoty, porovnejte skupiny a
  zvolte výpočty odpovídající otázce.
- **Jasně vysvětlete výsledek**: Zvolte vhodný graf, popište jeho jednotky
  a netvrďte, že vztah mezi veličinami dokazuje příčinnou souvislost.
- **Zajistěte reprodukovatelnost své práce**: Zaznamenejte dostatek informací, aby někdo další mohl
  se stejnými daty a softwarem vaše kroky zopakovat.

## Nezbytné základy

Nejprve si projděte [instalační příručku](INSTALLATION.md), poté spusťte jeden z
[úvodních příkladů](examples/README.md). Tyto malé programy vám umožní
ověřit nastavení, než otevřete delší notebook.

Notebook kombinuje vysvětlení se spustitelnými buňkami kódu. Jeho *jádro* je
proces, který spouští kód a uchovává hodnoty mezi buňkami. Restartování
jádra a spuštění buněk popořadě pomáhá odhalit kroky, které nechtěně
závisí na dřívějším experimentu.

- **Základy Pythonu**: Procvičte si ukládání hodnot, práci se seznamem položek a volání
  funkce, což je pojmenovaná operace, která může přijímat vstupy a vracet
  výsledek. Lekce 07 na těchto základech staví, neučí celý Python.
- **Samostatné prostředí**: Používejte zdokumentované prostředí Pythonu pro tento kurz,
  tedy soubor balíčků oddělený od ostatních projektů. Řiďte se
  podporovanými verzemi a bezpečnostními pokyny v instalační příručce, místo abyste
  instalovali libovolné dostupné verze.
- **Místo pro vaši práci**: Poznámky a kopie cvičení uchovávejte odděleně od
  referenčních řešení. Při sdílení forku do něj nevkládejte přihlašovací údaje, soukromé záznamy ani vygenerované
  výstupy.

## Naplánujte si cestu

Kurz doporučuje deset týdnů se dvěma lekcemi týdně. Berte to jako pomůcku
pro plánování, ne jako termín: statistika nebo nový programovací nástroj si mohou
vyžádat další studijní lekci.

Tabulka uvádí malý cíl, ke kterému můžete v každé fázi směřovat. Dokončete také
aktivity v samotné lekci; tyto krátké kontrolní body nenahrazují její
úkol ani pokyny k hodnocení.

| Týden | Lekce | Užitečný kontrolní bod |
| --- | --- | --- |
| 1 | [01: Definování datové vědy](1-Introduction/01-defining-data-science/README.md) a [02: Etika](1-Introduction/02-ethics/README.md) | Sepište otázku a určete, koho by mohlo používání dat ovlivnit. |
| 2 | [03: Definování dat](1-Introduction/03-defining-data/README.md) a [04: Statistika a pravděpodobnost](1-Introduction/04-stats-and-probability/README.md) | Popište typy hodnot v datové sadě a vysvětlete jeden souhrnný ukazatel, aniž byste tvrdili, že jde o příčinnou souvislost. |
| 3 | [05: Relační data](2-Working-With-Data/05-relational-databases/README.md) a [06: Nerelační data](2-Working-With-Data/06-non-relational/README.md) | Vysvětlete, kdy se pro danou otázku hodí propojené tabulky nebo záznamy ve formě dokumentů. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) a [08: Příprava](2-Working-With-Data/08-data-preparation/README.md) | Načtěte tabulku, prohlédněte si chybějící hodnoty a vysvětlete rozhodnutí o čištění dat. |
| 5 | [09: Množství](3-Data-Visualization/09-visualization-quantities/README.md) a [10: Rozdělení](3-Data-Visualization/10-visualization-distributions/README.md) | Porovnejte skupiny a znázorněte rozložení měření. |
| 6 | [11: Poměry](3-Data-Visualization/11-visualization-proportions/README.md) a [12: Vztahy](3-Data-Visualization/12-visualization-relationships/README.md) | Označte srovnání části a celku a vysvětlete, proč korelace nedokazuje příčinnou souvislost. |
| 7 | [13: Smysluplné vizualizace](3-Data-Visualization/13-meaningful-visualizations/README.md) a [14: Životní cyklus datové vědy](4-Data-Science-Lifecycle/14-Introduction/README.md) | Vyberte graf vhodný pro cílovou skupinu a zaznamenejte původ dat. |
| 8 | [15: Analýza](4-Data-Science-Lifecycle/15-analyzing/README.md) a [16: Komunikace](4-Data-Science-Lifecycle/16-communication/README.md) | Představte jeden poznatek spolu s podklady a omezeními. |
| 9 | [17: Koncepty cloudu](5-Data-Science-In-Cloud/17-Introduction/README.md) a [18: Strojové učení bez kódu](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Vysvětlete, kdy jsou cloudové prostředky užitečné, a určete potřebná oprávnění, náklady a požadavky na úklid. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) a [20: Příklady z reálného světa](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Rozlišujte trénování (učení vzorců) od inference (použití natrénovaného modelu k předpovědím)a vyhodnoťte tvrzení z reálného světa. |

Pokud chcete místo toho používat jiný jazyk pro tvorbu grafů,
[kurz vizualizace v R](3-Data-Visualization/R/README.md) pokrývá lekce 09–12.
Použijte jeho vlastní pokyny k nastavení; funkční prostředí Pythonu nenainstaluje R.

## Vytvořte si rutinu pro lekce

Nyní máte připravenou cestu kurzem. Díky opakovatelné rutině snáze poznáte,
zda potíže souvisejí s novou myšlenkou, daty, nebo vaším nastavením.

U každé lekce zkuste stejnou posloupnost. Kvízy vám pomohou zjistit,
k čemu se ještě potřebujete vrátit; nejsou důvodem spěchat ani srovnávat své tempo
s tempem někoho jiného.

1. **Zkuste kvíz před lekcí** a poznamenejte si neznámé pojmy.
2. **Čtěte lekci po menších částech**, a každou novou myšlenku si vysvětlete vlastními
   slovy, než zkopírujete její kód.
3. **Spusťte příklad v jeho zdokumentovaném prostředí a pracovním adresáři**.
   Pracovní adresář je složka používaná k určení cest k souborům relativních vůči adresáři.
4. **Změňte jeden vstup a předpovězte výsledek**. Srovnejte svou předpověď s
   tím, co se skutečně stane, a pak zkuste vypracovat úkol, než otevřete jeho řešení.
5. **Vyplňte závěrečný kvíz a zapište si krátké zamyšlení**: co se povedlo,
   co vás překvapilo a k čemu se chcete vrátit.

Nedokončená buňka cvičení může být někdy záměrná. Řiďte se
pokyny k lekci a [příručkou k ověření](VALIDATION.md) a rozlište úlohu
TODO pro studenta od referenčního příkladu, který by měl běžet beze změn.

## Procvičte si jednoduchý výpočet

Než začnete pracovat s větší datovou sadou, zkuste výpočet, který můžete ověřit ručně.
Níže uvedené tři hmotnosti ptáků jsou **vymyšlené cvičné hodnoty v gramech**, nikoli
pozorování z datové sady ptáků v kurzu ani vzorek skutečné populace.

Každý příklad spusťte ve vlastní buňce Pythonu. Každý blok obsahuje potřebné vstupy,
takže jej můžete spustit i samostatně. Nejprve spočítáme počet pozorování,
poté jejich průměr a nakonec výpočet zobecníme pro opakované použití.

### Krok 1: spočítejte počet pozorování

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Hranaté závorky vytvoří *seznam*, , tedy uspořádanou kolekci hodnot.
`len` počítá jeho položky a `print` zobrazí výsledek: `3`. Představte si to jako
kontrolu počtu měření na záznamovém listu před jejich shrnutím.

### Krok 2: vypočítejte průměr

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Aritmetický *průměr* je součet měření dělený jejich počtem.
V tomto případě `20 + 35 + 45` je `100`a `100 / 3` činí přibližně `33.3` gramů.
Můžete si také představit, že se celková hmotnost rozdělí rovným dílem mezi tři pozorování.

Program vypíše `Mean mass: 33.3 g`. Znak `f` před uvozovkami
umožňuje zobrazit v textu hodnotu uvnitř složených závorek; `:.1f` zobrazí jedno desetinné
místo. Zaokrouhlení při zobrazení nemění uložený výpočet.

### Krok 3: použijte výpočet znovu

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` definuje funkci a `masses` pojmenovává seznam předaný při jejím
volání. `return` vrací vypočítaný průměr volajícímu kódu. Výsledek je
stále `Mean mass: 33.3 g`, ale nyní můžete stejnou operaci znovu použít s jiným
seznamem číselných měření v gramech.

`if not masses` ověřuje, zda je seznam prázdný. V takovém případě
`raise ValueError(...)` program skončí s jasným hlášením, místo aby dělil nulou.
Prázdný seznam neznamená průměr nula; znamená, že z dodaných pozorování
nelze vypočítat žádný průměr.

## Vše dohromady

Tento malý příklad se řídí stejným postupem jako rozsáhlejší analýza: položit
otázku, prozkoumat pozorování, provést vhodný výpočet a vysvětlit,
co výsledek znamená. Graf nebo natrénovaný model tento postup rozšiřuje o další nástroje;
neodstraňuje však potřebu úsudku.

Pomocí tohoto cyklu propojte jednotlivé části kurzu. Oprávnění, soukromí a možná
předpojatost jsou důležité po celou dobu a neočekávaný výsledek vás může vrátit
k původní otázce.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Diagram je vytvořen v Mermaid, textovém formátu diagramů podporovaném GitHubem.
Pokud čtečka místo diagramu zobrazí jeho zdrojový kód, čtěte jednotlivé kroky takto:
otázka, data, příprava, analýza, komunikace a poté další otázka.

## Řízené procvičování

Spočítali jste počet pozorování a vypočítali průměr. Nyní změňte vstupy,
abyste zjistili, které části výsledku závisí na datech a které na jejich
pořadí.

Před každou změnou si vytvořte předpověď a pak znovu spusťte třetí příklad.
Původní hodnoty si poznamenejte, abyste mohli výsledky porovnat, místo abyste
se je snažili zapamatovat.

1. Přidejte `100` do cvičného seznamu. Předpovězte, zda se průměr zvýší, nebo sníží.
2. Obnovte původní hodnoty a seřaďte je jinak jako `[45, 20, 35]`. Předpovězte,
   zda změna pořadí ovlivní průměr.
3. Vyzkoušejte `mean_mass([])` po definování funkce. Přečtěte si chybové hlášení
   a vysvětlete, proč by bylo zavádějící vracet nulu.
4. Napište dvě věty: jednu popisující vypočítaný průměr a druhou
   vysvětlující, proč tato vymyšlená pozorování nemohou popisovat všechny ptáky.

Jako další krok s opravdovými daty z kurzu zkuste
[příklady načtení a analýzy](examples/README.md). Než začnete hodnotu interpretovat, ověřte její zdroj,
popisy sloupců a jednotky.

## Průvodce řešením

Až si procvičování vyzkoušíte, porovnejte své uvažování s těmito vysvětleními.
Neočekávaný výsledek je užitečný důkaz: zkontrolujte vstupní hodnoty a
operaci, než usoudíte, že potřebujete složitější metodu.

Stejná funkce zvládne první dvě změny, protože jako
vstup přijímá seznam. Třetí změna záměrně ověřuje kontrolu prázdného vstupu; tato
chyba je očekávaná, nikoli známka toho, že je instalace nefunkční.

- **Přidání větší hodnoty pozorování**: Součet bude `200` a počet
  bude `4`, takže průměr bude `50.0 g`. Větší hodnota může průměr
  výrazně posunout, a to je jeden z důvodů, proč je třeba prohlédnout si i rozdělení.
- **Změna pořadí**: Součet a počet zůstávají `100` a `3`, takže
  zobrazený průměr zůstává `33.3 g`.
- **Odebrání všech pozorování**: Funkce vyvolá výjimku `ValueError` s hlášením
  `Provide at least one mass in grams.` Před výpočtem průměru shromážděte nebo zadejte platná pozorování
  .
- **Vysvětlení omezení**: Mohli byste napsat: „Průměr těchto tří cvičných
  hodnot je přibližně 33,3 g. Byly vymyšleny pro toto cvičení, takže neurčují
  průměrnou hmotnost žádné ptačí populace.“

## Ověření znalostí

Zastavte se a vysvětlete tyto myšlenky bez nahlížení do kódu. Schopnost podat
jednoduché vysvětlení je užitečným ověřením, že vám výpočet dává
smysl.

Pokud je vaše odpověď nejasná, vraťte se k malému příkladu místo přidávání dalších
nástrojů. Své uvažování můžete porovnat s navrženými odpověďmi níže.

1. Proč by prázdný seznam neměl mít průměr nula?
2. Pokud mají dvě měření tendenci růst současně, dokazuje to, že jedno způsobuje změnu
   toho druhého?

<details>
<summary>Porovnejte své uvažování</summary>

Prázdný seznam neobsahuje žádná pozorování. Nula je možný naměřený výsledek,
nenahrazuje chybějící důkazy.

Ne. Vztah může odrážet jiné vlivy, způsob, jakým byla pozorování
vybrána, nebo náhodu. Prokázání příčinné souvislosti vyžaduje další důkazy a
vhodný návrh studie.

</details>

## Oslavte svůj pokrok a zvolte další krok

Máte studijní plán, opakovatelný postup lekcí a malý výpočet, který
dokážete vysvětlit a upravit. Tyto návyky si zachovejte, i když budou datové sady větší:
prohlédněte vstupní data, zkontrolujte operaci a uveďte omezení výsledku.

Než přidáte další platformu, pokračujte následující lekcí kurikula.
Cloudové aktivity vyžadují vlastní oprávnění a následný úklid a úspěšná
místní nebo automatická kontrola neznamená, že jsou všechny hostované služby
pro váš účet dostupné.

- **Prohlubte si znalosti klasického strojového učení**: Pokračujte kurzem
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  až budete chtít více procvičovat výběr a vyhodnocování modelů.
- **Seznamte se s širšími koncepty umělé inteligence**: Použijte kurz
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) ke studiu
  přístupů, které přesahují tento kurz datové vědy.
- **Samostatně prozkoumejte generativní AI**: Použijte kurz
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  pro systémy, které generují obsah. Toto volitelné rozšíření nenahrazuje
  klasickou část kurzu věnovanou Azure Machine Learning.

Pokud nějaký krok nefunguje, podívejte se na [řešení problémů](TROUBLESHOOTING.md) a
[podporu](SUPPORT.md), nebo se zeptejte ve
[vyhrazeném kanálu Discord](https://aka.ms/foundry/discord).
Když žádáte o pomoc, uveďte lekci, příkaz,
verze softwaru a chybovou zprávu, ale odstraňte přihlašovací údaje a osobní údaje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->