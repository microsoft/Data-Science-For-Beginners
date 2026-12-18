# Práce s daty: Příprava dat

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/cs/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Příprava dat – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/14)



V závislosti na zdroji mohou nezpracovaná data obsahovat nesrovnalosti, které způsobí potíže při analýze a modelování. Jinými slovy, tato data lze označit jako „nečistá“ a bude nutné je vyčistit. Tato lekce se zaměřuje na techniky čištění a transformace dat, které řeší problémy s chybějícími, nepřesnými nebo neúplnými údaji. Témata probíraná v této lekci využívají Python a knihovnu Pandas a budou [předvedena v notebooku](notebook.ipynb) v tomto adresáři.

Použijte kořenové požadavky Pythonu a spusťte notebook z adresáře této lekce. Notebook záměrně vyvolá chybu `TypeError` při sčítání pole obsahujícího `None`; přečtěte si vysvětlení a pak pokračujte další buňkou. Tato jediná buňka je označena jako `raises-exception` pro omezené ověření. Cvičné buňky obsahující pouze komentáře a závěrečný TODO zůstávají úkolem pro studenty, nejde o hotová řešení.

Přiřazujte vyplněné sloupce explicitně, například `df['age'] = df['age'].fillna(df['age'].median())`. Nepoužívejte `df['age'].fillna(..., inplace=True)`: změna vybraného Series nemusí spolehlivě aktualizovat jeho nadřazený objekt, zejména při použití funkce Copy-on-Write v pandas. Doplnění dopředným/nebo zpětným vyplněním využívá `.ffill()` a `.bfill()`; používejte je pouze tehdy, když pořadí řádků odpovídá smysluplné souvislosti.

U téměř duplicitních hodnot `.str.strip()` odstraňuje pouze mezery na začátku a na konci; `.str.replace(r'\s+', ' ', regex=True).str.strip()` také slučuje vnitřní bílé znaky. Shodná jména jsou kandidáty ke kontrole, **nikoli jedinečnými identifikátory osob**. Notebook označuje kandidáty ke kontrole a zachovává odlišná ID i záznamy o nákupech, místo aby osoby bez upozornění mazal.

## Cíle výuky a předpoklady

Po lekci 07 budete zkoumat chybějící hodnoty, vybírat a zdůvodňovat strategii čištění a rozlišovat duplicitní záznam od možného shodného jména. Kořenové prostředí Pythonu obsahuje potřebné knihovny; účet služby není potřeba. Zachovávejte původní hodnoty a vysvětlujte každou transformaci, aby mohl někdo další vaše rozhodnutí zkontrolovat.

## Důležitost čištění dat

- **Snadné používání a opětovné využití**: Když jsou data správně uspořádaná a normalizovaná, snáze se vyhledávají, používají a sdílejí s ostatními.

- **Konzistence**: Datová věda často vyžaduje práci s více než jedním souborem dat, které je nutné spojit, přestože pocházejí z různých zdrojů. Zajištěním společné standardizace jednotlivých souborů dat se postaráte o to, že data zůstanou užitečná i po sloučení do jednoho souboru.

- **Kvalita modelu**: Vhodné čištění může zlepšit kvalitu modelu; neodůvodněná imputace nebo mazání však může také zavést zkreslení. Naučené předzpracování přizpůsobujte pouze trénovacím datům a vyhodnoťte jeho vliv, místo abyste předpokládali, že každý krok čištění pomáhá.

## Běžné cíle a strategie čištění

- **Zkoumání datové sady**: Zkoumání dat, kterému se věnuje [pozdější lekce](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) vám může pomoci odhalit data, která je třeba vyčistit. Vizuální pozorování hodnot v datové sadě může utvořit představu o tom, jak vypadají ostatní data, nebo naznačit problémy, které lze vyřešit. Zkoumání může zahrnovat základní dotazování, vizualizace a výběr vzorků.

-  **Formátování**: V závislosti na zdroji mohou být data prezentována nekonzistentně. To může ztěžovat vyhledávání hodnot a jejich zobrazení: v datové sadě se sice nacházejí, ale ve vizualizacích nebo výsledcích dotazů nejsou správně reprezentovány. Mezi běžné problémy s formátováním patří bílé znaky, data a datové typy. Řešení problémů s formátováním obvykle závisí na lidech, kteří data používají. Například standardy pro zápis dat a čísel se mohou v jednotlivých zemích lišit. 

- **Duplicitní záznamy**: Opakované řádky mohou vzniknout nechtěným opakovaným importem, legitimně opakovanou událostí nebo spojením jedna ku mnoha. Než cokoli odstraníte, určete, co představuje jeden záznam. Zkontrolujte identifikátory a součty, abyste odlišili duplicitní záznamy od opakujících se hodnot.

- **Chybějící data**: Chybějící data mohou způsobit nepřesnosti i slabé nebo zkreslené výsledky. Někdy lze problém vyřešit opětovným načtením dat, doplněním chybějících hodnot výpočtem a kódem, například v Pythonu, nebo jednoduše odstraněním hodnoty a souvisejících dat. Existuje řada důvodů, proč mohou data chybět, a kroky k nápravě mohou záviset na tom, jak a proč k jejich chybění původně došlo. 

## Zkoumání informací o DataFrame
>
> **Cíl výuky:** Na konci této části byste měli umět zjistit obecné informace o datech uložených v objektech DataFrame knihovny pandas.

Po načtení dat do pandas budou s největší pravděpodobností uložena v objektu DataFrame(podrobnější přehled najdete v [předchozí](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) lekci). Pokud však datová sada v objektu DataFrame obsahuje 60 000 řádků a 400 sloupců, jak vůbec začít získávat přehled o tom, s čím pracujete? Naštěstí [pandas](https://pandas.pydata.org/) nabízí několik praktických nástrojů, které rychle zobrazí obecné informace o objektu DataFrame i několik jeho prvních a posledních řádků.

Abychom prozkoumali tuto funkcionalitu, naimportujeme knihovnu scikit-learn pro Python a použijeme ikonickou datovou sadu: **datovou sadu Iris**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |délka kališního lístku (cm)|šířka kališního lístku (cm)|délka korunního lístku (cm)|šířka korunního lístku (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Nejprve se metoda `info()` používá k výpisu souhrnu obsahu objektu `DataFrame`. Podívejme se na tuto datovou sadu, abychom zjistili, co obsahuje:

```python
iris_df.info()
```

```text
RangeIndex: 150 entries, 0 to 149
Data columns (total 4 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   sepal length (cm)  150 non-null    float64
 1   sepal width (cm)   150 non-null    float64
 2   petal length (cm)  150 non-null    float64
 3   petal width (cm)   150 non-null    float64
dtypes: float64(4)
memory usage: 4.8 KB
```

Z toho víme, že datová sada *Iris* obsahuje 150 záznamů ve čtyřech sloupcích bez chybějících hodnot. Všechna data jsou uložena jako 64bitová čísla s plovoucí desetinnou čárkou.

- **DataFrame.head()**: Dále ke kontrole skutečného obsahu objektu `DataFrame`použijeme metodu `head()` . Podívejme se, jak vypadají první řádky našeho `iris_df` :

```python
iris_df.head()
```

```text
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2
```

- **DataFrame.tail()**: Naopak ke kontrole posledních řádků objektu `DataFrame`použijeme metodu `tail()` :

```python
iris_df.tail()
```

```text
     sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
145                6.7               3.0                5.2               2.3
146                6.3               2.5                5.0               1.9
147                6.5               3.0                5.2               2.0
148                6.2               3.4                5.4               2.3
149                5.9               3.0                5.1               1.8
```

> **Shrnutí:** Už pouhý pohled na metadata o informacích v objektu DataFrame nebo na několik jeho prvních a posledních hodnot vám může okamžitě napovědět, jaká je velikost, struktura a obsah dat, se kterými pracujete.

## Práce s chybějícími daty
>
> **Cíl výuky:** Na konci této části byste měli vědět, jak nahradit nebo odstranit nulové hodnoty z objektů DataFrame.

Mnoho datových sad obsahuje chybějící hodnoty. Způsob, jakým s nimi naložíte, může ovlivnit analýzu i rozhodnutí, která z ní vyplynou.

Jedním z příznaků, se kterými jste se již setkali, je `NaN`, tedy Not a Number neboli „není číslo“. Jde o speciální hodnotu s plovoucí desetinnou čárkou, kterou pandas běžně používá k reprezentaci chybějícího číselného údaje.

Značka chybějící hodnoty závisí na datovém typu: sloupce s plovoucí desetinnou čárkou běžně používají `NaN`, sloupce s datem a časem používají `NaT`a typy pandas podporující hodnoty null mohou používat `pd.NA`. Pythonovské `None` se může vyskytovat také ve sloupcích typu object nebo být převedeno na značku chybějící hodnoty daného sloupce. Místo přímého porovnávání hodnot s těmito značkami používejte `isna()`/`notna()` a před výběrem operace zkontrolujte datový typ.

V tomto `NaN` lekce si prohlédněte `None` a [notebook](notebook.ipynb). Záměrná chyba `TypeError` ukazuje objektové pole NumPy, nikoli chování každé redukční operace pandas.

- **Zjišťování nulových hodnot**: V `pandas`jsou metody `isnull()` a `notnull()` základními metodami pro zjišťování chybějících dat. Obě vracejí booleovské masky nad vašimi daty. Pro hodnoty `numpy` budeme používat `NaN` :

```python
import numpy as np

example1 = pd.Series([0, np.nan, '', None])
example1.isnull()
```

```text
0    False
1     True
2    False
3     True
dtype: bool
```

Pozorně si prohlédněte výstup. Nula je platné číslo, nikoli chybějící hodnota. I prázdný řetězec `''` je zde považován za přítomnou hodnotu. Pokud váš zdroj používá prázdný řetězec ve významu „neznámé“, zaznamenejte tuto konvenci a před analýzou jej výslovně převeďte na značku chybějící hodnoty.

Nyní postupujme obráceně a použijme tyto metody způsobem, který se více podobá jejich praktickému použití. Booleovské masky můžete přímo použít jako ``Series`` nebo ``DataFrame`` index, což se může hodit, když chcete pracovat s jednotlivými chybějícími (nebo přítomnými) hodnotami.

> **Shrnutí**: Metody `isnull()` a `notnull()` vytvářejí podobné výsledky, když je použijete v `DataFrame`: zobrazí výsledky i jejich index, což vám výrazně usnadní práci s daty.

- **Odstraňování nulových hodnot**: pandas může odstranit chybějící položky z objektu `Series` nebo řádky a sloupce z objektu `DataFrame`. Samotná velikost datové sady není důvodem k mazání: nejprve zvažte, proč hodnoty chybí a zda by jejich odstranění nezkreslilo výsledky. Prohlédněte si tuto operaci tak, že se vrátíte k `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Než výsledek přiřadíte zpět, `example1.dropna()` vybírá stejné hodnoty jako `example1[example1.notnull()]`. Přiřazením výsledku nahradíte naši proměnnou filtrovanou řadou Series; zbývající popisky indexu jsou stále 0 a 2.

Protože objekty `DataFrame`s mají dvě dimenze, nabízejí více možností odstraňování dat.

```python
example2 = pd.DataFrame([[1,      np.nan, 7], 
                         [2,      5,      8], 
                         [np.nan, 6,      9]])
example2
```

|      | 0 | 1 | 2 |
|------|---|---|---|
|0     |1.0|NaN|7  |
|1     |2.0|5.0|8  |
|2     |NaN|6.0|9  |

(Všimli jste si, že pandas převedl dva sloupce na typ float, aby mohl pojmout hodnoty `NaN`?)

Z objektu `DataFrame`nelze odstranit jedinou hodnotu, takže musíte odstranit celé řádky nebo sloupce. Podle toho, co děláte, můžete chtít odstranit jedno, nebo druhé, a proto pandas nabízí možnosti pro obojí. V datové vědě sloupce obecně představují proměnné a řádky pozorování, takže pravděpodobněji budete odstraňovat řádky dat; výchozím nastavením funkce `dropna()` je odstranění všech řádků, které obsahují alespoň jednu nulovou hodnotu:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

V případě potřeby můžete odstranit hodnoty NA ze sloupců. Použijte `axis=1` :

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Všimněte si, že tím můžete odstranit mnoho dat, která byste si možná chtěli ponechat, zvláště u menších datových sad. Co když chcete odstranit pouze řádky nebo sloupce obsahující několik, nebo dokonce všechny nulové hodnoty? Tato nastavení určíte ve funkci `dropna` pomocí parametrů `how` a `thresh` .

Ve výchozím nastavení `how='any'`. Dostupné možnosti si prohlédněte pomocí `help(example2.dropna)` . Nastavením parametru `how='all'` odstraníte pouze řádky nebo sloupce, jejichž hodnoty jsou všechny chybějící. Přidejme do našeho příkladu sloupec tvořený výhradně chybějícími hodnotami:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Parametr `thresh` umožňuje přesnější řízení: nastavíte počet *nechybějících* hodnot, které musí řádek nebo sloupec obsahovat, aby zůstal zachován:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Zde byly odstraněny první a poslední řádek, protože obsahují pouze dvě nechybějící hodnoty.

- **Vyplňování hodnot null**: V závislosti na vašem datasetu může někdy dávat větší smysl nahradit hodnoty null platnými hodnotami než je zahazovat. K tomu můžete použít `isnull` a provést změnu přímo, ale může to být pracné, zejména pokud potřebujete vyplnit mnoho hodnot. Protože jde o velmi běžný úkol v datové vědě, pandas nabízí `fillna`, která vrací kopii `Series` nebo `DataFrame` s chybějícími hodnotami nahrazenými hodnotou podle vašeho výběru. Vytvořme další příklad `Series` a podívejme se, jak to funguje v praxi.

```python
example3 = pd.Series([1, np.nan, 2, None, 3], index=list('abcde'))
example3
```

```text
a    1.0
b    NaN
c    2.0
d    NaN
e    3.0
dtype: float64
```

Všechny položky null můžete vyplnit jedinou hodnotou, například `0`:

```python
example3.fillna(0)
```

```text
a    1.0
b    0.0
c    2.0
d    0.0
e    3.0
dtype: float64
```

Můžete **vyplnit dopředu** hodnoty null, tedy použít poslední platnou hodnotu k vyplnění hodnoty null:

```python
example3.ffill()
```

```text
a    1.0
b    1.0
c    2.0
d    2.0
e    3.0
dtype: float64
```

Můžete také **vyplnit zpětně** a přenést následující platnou hodnotu zpět, aby vyplnila hodnotu null:

```python
example3.bfill()
```

```text
a    1.0
b    2.0
c    2.0
d    3.0
e    3.0
dtype: float64
```

U `DataFrame`můžete zadat `axis` směr, kterým se mají chybějící hodnoty doplňovat. Znovu použijeme `example2` :

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Všimněte si, že pokud při vyplňování dopředu není k dispozici předchozí hodnota, hodnota null zůstane.

Jde o mechanickou ukázku, nikoli o doporučení kopírovat hodnoty mezi nesouvisejícími sloupci. Doplnit chybějící teplotu hodnotou z vedlejšího sloupce s počtem obyvatel by nedávalo smysl. Hodnoty vyplňujte dopředu pouze tehdy, když to odůvodňuje pořadí a význam pozorování.

> **Hlavní myšlenka:** V datasetech můžete s chybějícími hodnotami naložit několika způsoby. Konkrétní strategii, kterou zvolíte, (ať už je odstraníte, nahradíte, nebo zvolíte způsob jejich nahrazení,) by měly určovat specifika daných dat. Čím více budete s datasety pracovat a seznamovat se s nimi, tím lépe si osvojíte, jak s chybějícími hodnotami zacházet.

## Odstraňování duplicitních dat

> **Cíl výuky:** Na konci této podkapitoly byste měli umět identifikovat a odstraňovat duplicitní hodnoty z DataFrames.

Kromě chybějících dat se v datasetech z reálného světa často setkáte také s duplicitními daty. Naštěstí `pandas` nabízí snadný způsob, jak duplicitní záznamy odhalit a odstranit.

- **Identifikace duplicit: `duplicated`**: Duplicitní hodnoty snadno rozpoznáte pomocí metody `duplicated` v pandas, která vrací booleovskou masku označující, zda je položka v `DataFrame` duplicitou některé předchozí položky. Vytvořme další příklad `DataFrame` a podívejme se, jak to funguje.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |písmena|čísla|
|------|-------|-------|
|0     |A      |1      |
|1     |B      |2      |
|2     |A      |1      |
|3     |B      |3      |
|4     |B      |3      |

```python
example4.duplicated()
```

```text
0    False
1    False
2     True
3    False
4     True
dtype: bool
```

- **Odstranění duplicit: `drop_duplicates`:** jednoduše vrací kopii dat, v níž jsou všechny hodnoty `duplicated` unikátní `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Obě metody, `duplicated` i `drop_duplicates` ve výchozím nastavení zohledňují všechny sloupce, ale můžete určit, aby zkoumaly pouze podmnožinu sloupců ve vašem `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Hlavní myšlenka:** Než odstraníte duplicitní záznamy, prozkoumejte je. Opakované transakce, měření nebo shodná jména mohou být legitimní. Určete klíč záznamu a ověřte dopad na součty; všechny odstraněné řádky zdokumentujte.


## 🚀 Výzva

Všechny probírané materiály jsou k dispozici jako [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Po každé části jsou navíc připravena cvičení, zkuste si je!

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Opakování a samostudium

Existuje mnoho způsobů, jak připravit data k analýze a modelování, a čištění dat je důležitý krok, který vyžaduje praktickou zkušenost. Vyzkoušejte tyto výzvy na Kaggle a prozkoumejte techniky, kterým se tato lekce nevěnovala.

- [Výzva k čištění dat: Parsování dat](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Výzva k čištění dat: Škálování a normalizace dat](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Zadání

[Vyhodnocování dat z formuláře](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->