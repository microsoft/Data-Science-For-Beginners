# Práce s daty: Python a knihovna Pandas

| ![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/cs/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Práce s Pythonem - _Sketchnote od [@nitya](https://twitter.com/nitya)_                 |

[![Úvodní video](../../../../translated_images/cs/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

I když databáze nabízejí velmi efektivní způsoby ukládání dat a jejich dotazování pomocí dotazovacích jazyků, nejobecnější způsob zpracování dat je napsat si vlastní program pro manipulaci s daty. V mnoha případech je však efektivnější použít dotaz v databázi. Nicméně v některých případech, kdy je třeba složitější zpracování dat, to nelze snadno provést pomocí SQL.
Zpracování dat lze naprogramovat v jakémkoli programovacím jazyce, ale existují určité jazyky, které jsou vyšší úrovně vzhledem k práci s daty. Data vědci obvykle preferují jeden z následujících jazyků:

* **[Python](https://www.python.org/)**, univerzální programovací jazyk, který je díky své jednoduchosti často považován za jednu z nejlepších možností pro začátečníky. Python nabízí mnoho dalších knihoven, které vám mohou pomoci řešit řadu praktických problémů, například extrahovat data z archivu ZIP nebo převést obrázek do odstínů šedi. Kromě datové vědy se Python často používá také pro vývoj webových aplikací. 
* **[R](https://www.r-project.org/)** je programovací jazyk a prostředí určené pro statistické výpočty a grafiku. Jeho úložiště balíčků CRAN poskytuje mnoho nástrojů pro analýzu.
* **[Julia](https://julialang.org/)** je univerzální jazyk určený pro vysoce výkonné numerické výpočty. Výkon závisí na implementaci a typu úlohy, nejen na jazyce.

V této lekci se zaměříme na použití Pythonu pro jednoduché zpracování dat. Předpokládáme základní znalost jazyka. Pokud chcete hlubší průvodce Pythonem, můžete se obrátit na některý z následujících zdrojů:

* [Naučte se Python zábavnou formou pomocí turtle grafiky a fraktálů](https://github.com/shwars/pycourse) - GitHubový rychlý úvod do programování v Pythonu
* [Udělte své první kroky s Pythonem](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Výuková cesta na [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Data mohou mít mnoho podob. V této lekci zvážíme tři formy dat - **tabulková data**, **text** a **obrázky**.

Zaměříme se na několik příkladů zpracování dat místo poskytování úplného přehledu všech souvisejících knihoven. To vám umožní získat hlavní představu o tom, co je možné, a poskytne vám představu, kde hledat řešení vašich problémů, když je budete potřebovat.

> **Nejužitečnější rada**. Kdykoli potřebujete provést určitou operaci s daty, kterou neznáte, jak provést, zkuste ji vyhledat na internetu. [Stackoverflow](https://stackoverflow.com/) obvykle obsahuje spoustu užitečných ukázek kódu v Pythonu pro mnoho typických úloh.



## [Přednáškový kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Cíle učení a předpoklady

Budete zarovnávat Series podle indexu, filtrovat a seskupovat DataFrames, pracovat s počty indexovanými časem a získávat jednoduché souvýskyty termínů. Základní znalost Pythonu a požadavky z kořenového adresáře jsou předpoklady. Notebooky spouštějte z adresáře této lekce; před použitím volitelných externích dat využijte místní historické/syntetické vstupy.

## Tabulková data a DataFrame

S tabulkovými daty jste se již setkali, když jsme mluvili o relačních databázích. Když máte hodně dat uložených v mnoha propojených tabulkách, určitě má smysl použít SQL pro práci s nimi. Nicméně existuje mnoho případů, kdy máme tabulku dat a potřebujeme získat nějaké **pochopení** nebo **informace** o těchto datech, například rozložení, korelaci mezi hodnotami atd. V datové vědě je mnoho případů, kdy potřebujeme provést nějaké transformace původních dat, následované vizualizací. Oba tyto kroky lze snadno provést pomocí Pythonu.

Existují dvě nejpoužívanější knihovny v Pythonu, které vám pomohou pracovat s tabulkovými daty:

* **[Pandas](https://pandas.pydata.org/)** umožňuje manipulaci s tzv. **Dataframe**, což jsou analogie relačních tabulek. Můžete mít pojmenované sloupce a provádět různé operace s řádky, sloupci a dataframy obecně.
* **[Numpy](https://numpy.org/)** je knihovna pro práci s **tenzory**, tedy vícerozměrnými **poli**. Pole mají hodnoty stejného základního typu a jsou jednodušší než dataframy, ale nabízejí více matematických operací a vytváří méně režie.

Existuje také několik dalších knihoven, které byste měli znát:

* **[Matplotlib](https://matplotlib.org/)** je knihovna používaná pro vizualizaci dat a kreslení grafů
* **[SciPy](https://www.scipy.org/)** je knihovna s některými dalšími vědeckými funkcemi. S touto knihovnou jsme se již setkali při probírání pravděpodobnosti a statistik.

Zde je úryvek kódu, který byste typicky použili na začátku vašeho Python programu pro import těchto knihoven:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas je založen na několika základních konceptech.

### Series

**Series** je posloupnost hodnot, podobná seznamu nebo numpy poli. Hlavní rozdíl je, že series má také **index**, a když operujeme se series (například je sčítáme), index se bere v úvahu. Index může být tak jednoduchý jako celočíselné číslo řádku (to je výchozí index při tvorbě series z listu nebo pole), nebo může mít složitější strukturu, jako např. časový interval.

> **Poznámka**: V doprovodném notebooku [`notebook.ipynb`](notebook.ipynb) se nachází úvodní kód pro Pandas. Zde jen krátce nastíníme několik příkladů a samozřejmě doporučujeme podívat se na celý notebook.

Uvažujme příklad: chceme analyzovat prodeje našeho stánku se zmrzlinou. Vygenerujme sérii prodejních čísel (počet prodaných kusů každý den) za určité časové období:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Časová série - graf](../../../../translated_images/cs/timeseries-1.80de678ab1cf727e.webp)

Nyní předpokládejme, že každý týden pořádáme párty pro přátele, a k tomuto účelu vezmeme navíc 10 balení zmrzliny. Můžeme vytvořit další sérii, indexovanou týdnem, aby to demonstrovala:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Když přidáme dvě série dohromady, dostaneme celkový počet:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Časová série - graf](../../../../translated_images/cs/timeseries-2.aae51d575c55181c.webp)

> **Poznámka** že `items_sold + additional_items` by vedlo k `NaN` (*není číslo*) u dat, která chybí v `additional_items`. pandas zarovnává obě řady podle jejich datových štítků. Zde `fill_value=0` je vhodné, protože chybějící týdenní záznam znamená nulový počet balení navíc, nikoli neznámý počet prodejů.

U časových řad můžeme také **zpětně měřit vzorkování** série s různými časovými intervaly. Například, chcete-li vypočítat průměrný objem prodeje měsíčně, můžeme použít následující kód:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Průměrné měsíční hodnoty časové řady](../../../../translated_images/cs/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

DataFrame je v podstatě kolekce series, které mají stejný index. Můžeme několik series spojit dohromady do DataFrame:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

To vytvoří horizontální tabulku jako tato:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

Můžeme také použít Series jako sloupce a pojmenovat je pomocí slovníku:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

To nám dá tabulku jako tato:

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | I      |
| 1   | 2   | like   |
| 2   | 3   | to     |
| 3   | 4   | use    |
| 4   | 5   | Python |
| 5   | 6   | and    |
| 6   | 7   | Pandas |
| 7   | 8   | very   |
| 8   | 9   | much   |

**Poznámka**, že tuto tabulku můžeme také získat transpozicí předchozí tabulky, např. takto:

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Zde `.T` znamená operaci transpozice DataFrame, tedy změnu řádků a sloupců, a operace `rename` nám umožňuje přejmenovat sloupce tak, aby odpovídaly předchozímu příkladu.

Zde je pár nejdůležitějších operací, které můžeme s DataFrame provádět:

**Výběr sloupců**. Můžeme vybrat jednotlivé sloupce napsáním `df['A']` - tato operace vrací Series. Také můžeme vybrat podmnožinu sloupců do jiného DataFrame, když napíšeme `df[['B','A']]` - to vrátí jiný DataFrame.

**Filtrování** pouze určitých řádků podle kritéria. Například, pokud chceme nechat pouze řádky, kde je hodnota ve sloupci `A` větší než 5, napíšeme `df[df['A']>5]`.

> **Poznámka**: Filtrování funguje takto. Výraz `df['A']<5` vrátí logickou sérii, která označuje, zda je výraz `True` nebo `False` pro každý prvek originální série `df['A']`. Když je logická série použita jako index, vrátí podmnožinu řádků ve DataFrame. Proto nelze použít libovolný Python boolean výraz, např. psaní `df[df['A']>5 and df['A']<7]` by bylo nesprávné. Místo toho byste měli použít speciální operátor `&` na logických sériích, např. `df[(df['A']>5) & (df['A']<7)]` (*závorky jsou zde důležité*).

**Vytváření nových vypočitatelných sloupců**. Můžeme snadno vytvořit nové vypočitatelné sloupce pro náš DataFrame použitím intuitivního výrazu jako je tento:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Tento příklad počítá odchylku sloupce A od jeho průměrné hodnoty. Co se zde vlastně děje, je výpočet series, která je pak přiřazena vlevo, čímž vzniká další sloupec. Tedy nemůžeme použít žádné operace, které nejsou kompatibilní se series, například následující kód je špatně:

```python
# Nesprávný kód -> df['ADescr'] = "Low" pokud df['A'] < 5 jinak "Hi"
df['LenB'] = len(df['B']) # <- Nesprávný výsledek
``` 

Poslední příklad, ač syntakticky správný, dává nesprávný výsledek, protože přiřazuje délku série `B` všem hodnotám ve sloupci, místo délky jednotlivých prvků, jak jsme chtěli.

Pokud potřebujeme vypočítat složitější výrazy, můžeme použít funkci `apply`. Poslední příklad lze zapsat takto:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# nebo
df['LenB'] = df['B'].apply(len)
```

Po operacích výše dostaneme následující DataFrame:

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | I      | -4.0 | 1    |
| 1   | 2   | like   | -3.0 | 4    |
| 2   | 3   | to     | -2.0 | 2    |
| 3   | 4   | use    | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | and    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | very   | 3.0  | 4    |
| 8   | 9   | much   | 4.0  | 4    |

**Výběr řádků podle čísel** lze provést pomocí konstrukce `iloc`. Například pro výběr prvních 5 řádků z DataFrame:

```python
df.iloc[:5]
```

**Seskupování** se často používá k získání výsledku podobného *kontingenčním tabulkám* v Excelu. Předpokládejme, že chceme spočítat průměrnou hodnotu sloupce `A` pro každý daný počet `LenB`. Pak můžeme seskupit náš DataFrame podle `LenB` a zavolat `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Pokud potřebujeme spočítat průměr i počet prvků ve skupině, můžeme použít složitější funkci `aggregate`:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Toto nám dává následující tabulku:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Získávání dat

Ukázali jsme si, jak vytvářet Series a DataFrames z objektů Pythonu. Data mohou pocházet také ze souboru CSV. Pokud příkaz spouštíte z adresáře této lekce, načtěte přiloženou datovou sadu honey pomocí:

```python
df = pd.read_csv('../../data/honey.csv')
```

Uvidíme více příkladů načítání dat, včetně získávání dat z externích webových stránek, v části "Challenge"


### Tisk a grafy

Data Scientist často musí prozkoumávat data, proto je důležité být schopný je vizualizovat. Když je DataFrame velký, často chceme jen mít jistotu, že děláme vše správně, vytištěním několika prvních řádků. To lze udělat zavoláním `df.head()`. Pokud to spouštíte v Jupyter Notebooku, DataFrame se vytiskne v pěkné tabulkové podobě.

Viděli jsme také použití funkce `plot` k vizualizaci některých sloupců. Zatímco `plot` je velmi užitečný pro mnoho úkolů a podporuje mnoho různých typů grafů přes parametr `kind=`, vždy můžete použít přímo knihovnu `matplotlib` k vytvoření něčeho složitějšího. Podrobněji pokryjeme vizualizaci dat v samostatných lekcích kurzu.

Tento přehled pokrývá nejdůležitější koncepty Pandas, avšak knihovna je velmi bohatá a neexistuje žádný limit tomu, co s ní můžete dělat! Nyní tuto znalost použijeme k řešení konkrétního problému.

## 🚀 Výzva 1: Analýza šíření COVID

Nejprve prozkoumejte **historicky hlášené případy COVID-19**, na základě přiloženého snímku Johns Hopkins CSSE zahrnujícího **22. ledna až 15. června 2020**. Tento [zdrojový repozitář](https://github.com/CSSEGISandData/COVID-19) ukončil každodenní aktualizace 10. března 2023. Jde o hlášené počty, nikoli o celkový počet infekcí ani o aktuální sledování. Notebook vypíše rozsah dat a načte místní vyhledávací tabulku počtu obyvatel, takže výchozí analýza funguje offline.

Protože chceme ukázat, jak pracovat s daty, zveme vás k otevření [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) a přečtení od začátku do konce. Můžete také spouštět buňky a vyzkoušet některé výzvy, které jsme pro vás nechali na konci.

![COVID šíření](../../../../translated_images/cs/covidspread.f3d131c4f1d260ab.webp)

> Pokud nevíte, jak spouštět kód v Jupyter Notebooku, podívejte se na [tento článek](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Práce s nestrukturovanými daty

I když data velmi často přicházejí v tabulární podobě, v některých případech je potřeba pracovat s méně strukturovanými daty, například textem nebo obrázky. V takovém případě, abychom mohli aplikovat výše zmíněné techniky zpracování dat, potřebujeme nějakým způsobem **extrahovat** strukturovaná data. Zde je několik příkladů:

* Extrahování klíčových slov z textu a sledování, jak často se tato klíčová slova vyskytují
* Používání neuronových sítí k extrahování informací o objektech na obrázku
* Získávání rozměrů obrázku nebo štítků objektů při kontrole oprávnění a nejistoty

## 🚀 Výzva 2: Analýza COVID publikací

Procvičte si zpracování textu pomocí osmi **vymyšlených abstraktů** vložených do notebooku. Tato malá testovací sada licencovaná stejně jako repozitář umožňuje opakovat výchozí cvičení bez stahování velkého souboru. Nejde o skutečný biomedicínský korpus a nelze ji použít jako podklad pro doporučení léčby.

Volitelná cesta ke skutečným datům využívá historickou [datovou sadu CORD-19](https://github.com/allenai/cord19). Její poslední vydání bylo **2. června 2022**, a podle jejích správců obsahovalo přes milion indexovaných článků. Získejte `metadata.csv` podle oficiálních pokynů k vydání nebo z Kaggle (registrace může být nutná), prohlédněte si licence datové sady i jednotlivých článků a nastavte `CORD19_METADATA` na místní cestu k souboru CSV. Zaznamenejte zdrojovou URL, datum vydání, velikost v bajtech a kontrolní součet SHA-256. Úplný konečný archiv je uveden jako **18,7 GB**; ; nestahujte celé texty jen kvůli získání metadat. K automatickému externímu stahování nedochází.

Obě cesty vyžadují `abstract` a `publish_time` sloupce. Chybějící abstrakty se nahrazují prázdným textem; neparsovatelná data se hlásí a vynechávají z analýz podle data, nikoli však ze všech počtů termínů. Sešit počítá výskyty celých slov a vytváří **matici souvýskytu 11 × 7 s nezápornými prvky**. Společný výskyt není důkazem toho, že lék léčí daný stav; důležité jsou negace, publikační zkreslení a měnící se objemy publikací. Lednové počty se nevynechávají, aby grafy vypadaly plynuleji.

Otevřete [`notebook-papers.ipynb`](notebook-papers.ipynb) a přečtěte si jej od začátku do konce. Můžete také spouštět buňky a vyzkoušet některé výzvy, které pro vás zanechali na konci.

![Covid lékařská léčba](../../../../translated_images/cs/covidtreat.b2ba59f57ca45fbc.webp)

## Zpracování obrazových dat

Nedávno byly vyvinuty velmi výkonné AI modely, které nám umožňují rozumět obrázkům. Existuje mnoho úloh, které lze vyřešit pomocí předtrénovaných neuronových sítí nebo cloudových služeb. Některé příklady zahrnují:

* **Klasifikace obrazu** přiřazuje obrázek do předem definované kategorie.
* **Detekce objektů** lokalizuje objekty a předpovídá jejich kategorie.
* **Detekce obličejů** lokalizuje obličeje; liší se od identifikace osoby a neurčuje její emoce, genderovou identitu ani věk.

Jde o volitelné koncepty, nikoli o požadavek na zřízení cloudové služby. Lekce [počítačového vidění v kurzu AI for Beginners](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) poskytují doplňkovou koncepční studijní cestu. Tento kurz si pro pozdější cloudová cvičení zachovává klasickou datovou vědu a Azure Machine Learning.

**Poznámka ke službě (revidováno v prosinci 2026):** služby Face API [dokumentace atributů](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) uvádí, že možnosti týkající se emocí a pohlaví jsou vyřazeny a možnosti související s věkem jsou omezené. Neřiďte se staršími workshopy, které slibují neomezené odvozování informací. Než začnete zvažovat biometrickou službu, prostudujte si [aktuální přehled](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) a [zásady omezeného přístupu](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) . Funkce rozpoznávání podléhají požadavkům na způsobilost a schválení. Zajistěte odpovídající souhlas, minimalizujte dobu uchovávání a nevyvozujte z vzhledu závěry o vnitřních stavech lidí.

## Závěr

Ať už máte strukturovaná nebo nestrukturovaná data, pomocí Pythonu můžete provádět všechny kroky spojené se zpracováním a porozuměním dat. Je to pravděpodobně nejflexibilnější způsob zpracování dat, a proto většina datových vědců používá Python jako svůj hlavní nástroj. Pokud to s datovou vědou myslíte vážně, hlubší znalost Pythonu je pravděpodobně dobrý nápad!

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Přehled a samostudium

**Knihy**

* [Wes McKinney. Python pro analýzu dat: Data Wrangling s Pandas, NumPy a IPython](https://www.amazon.com/gp/product/1491957662)

**Online zdroje**

* Oficiální [10 minut s Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) výukový kurz
* [Dokumentace k vizualizaci v Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [Strojové učení pro začátečníky: příprava dat pro regresi](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) propojuje tyto tabulky a grafy s klasickou predikcí; jde o doplňkový materiál, nikoli náhradu této lekce.

### Nastavení a referenční výsledky

Použijte kořenovou [instalační příručku](../../INSTALLATION.md) a požadavky, poté spusťte notebooky Pythonu z adresáře této lekce. Žádný notebook neinstaluje balíčky. Základní příklad seskupování vybírá číselné `A` a `DivA` sloupce výslovně; součty skupin dávají devět. `ME` je frekvence převzorkování na konci měsíce. Cesty COVID a synthetic-papers nevyžadují připojení k síti.

Volitelný [notebook R](R/notebook.ipynb) používá jádro R a `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, a `repr` balíčky. Spusťte ho z `R`; používá vygenerovaná data a nebyl ověřen spuštěním v Pythonu. Závislosti R nainstalujte mimo notebook podle pokynů pro vaše prostředí R.

S `Rscript` a těmito šesti balíčky, které jsou již k dispozici, spusťte validační kontrolu bez instalace z kořene repozitáře:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Spouštěč používá k extrakci každé buňky s kódem R beze změn pouze standardní knihovnu Pythonu a poté spustí `Rscript --vanilla` s adresářem tohoto notebooku `R` průměry skupin/počty. Viditelné výrazy ggplot se explicitně vypisují, což odpovídá chování notebooku při zobrazování. Nikdy nevyplňuje cvičení, neinstaluje balíčky ani neupravuje notebook.

Artefakty se ukládají do jedinečného adresáře pod `2-Working-With-Data/tests/artifacts`; použijte `--output-dir <directory>` k výběru jiného kořenového adresáře artefaktů. Chybějící R nebo balíčky se hlásí jako **BLOCKED** s nenulovým stavem, nikoli jako úspěch. Provádění má časový limit 180 sekund. Strukturální testy lze spustit bez R pomocí `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, ale **ne** prokazují, že se příklady v R spouštějí.

**Učení Pythonu**

* [Naučte se Python zábavnou formou s grafikou Turtle a fraktály](https://github.com/shwars/pycourse)
* [Uděláte své první kroky s Pythonem](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Výuková cesta na [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Zadání

[Proveďte podrobnější studii dat pro výše uvedené výzvy](assignment.md)

## Poděkování

Tuto lekci připravil s ♥️ [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->