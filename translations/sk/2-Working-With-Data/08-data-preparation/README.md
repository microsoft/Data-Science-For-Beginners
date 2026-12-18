# Práca s údajmi: príprava údajov

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Príprava údajov – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ds/quiz/14)



V závislosti od zdroja môžu nespracované údaje obsahovať nezrovnalosti, ktoré spôsobia problémy pri analýze a modelovaní. Inými slovami, tieto údaje možno označiť ako „špinavé“ a bude potrebné ich vyčistiť. Táto lekcia sa zameriava na techniky čistenia a transformácie údajov, ktoré pomáhajú zvládnuť problémy s chýbajúcimi, nepresnými alebo neúplnými údajmi. Témy tejto lekcie využívajú Python a knižnicu Pandas a budú [predvedené v notebooku](notebook.ipynb) v tomto adresári.

Použite koreňové požiadavky Pythonu a spúšťajte kód z adresára tejto lekcie. Notebook zámerne vyvolá chybu `TypeError` pri sčítaní poľa obsahujúceho `None`; prečítajte si vysvetlenie a potom pokračujte ďalšou bunkou. Táto jediná bunka je označená `raises-exception` na účely obmedzeného overovania. Cvičebné bunky obsahujúce iba komentáre a záverečná TODO úloha zostávajú prácou študenta, nie hotovými riešeniami.

Priradzujte vyplnené stĺpce explicitne, napríklad `df['age'] = df['age'].fillna(df['age'].median())`. Nepoužívajte `df['age'].fillna(..., inplace=True)`: zmena vybranej Series spoľahlivo neaktualizuje nadradený objekt, najmä pri pandas Copy-on-Write. Dopredné/a spätné dopĺňanie používa `.ffill()` a `.bfill()`; používajte ho iba vtedy, keď má poradie riadkov zmysluplný vzťah.

Pri takmer duplicitných záznamoch `.str.strip()` odstraňuje iba medzery na okrajoch; `.str.replace(r'\s+', ' ', regex=True).str.strip()` odstraňuje aj nadbytočné medzery vo vnútri. Zhodné mená sú kandidátmi na kontrolu, **nie jedinečnými identifikátormi osôb**. Notebook označí kandidátov a zachová odlišné ID a nákupné záznamy namiesto toho, aby ľudí potichu odstránil.

## Ciele vzdelávania a predpoklady

Po lekcii 07 budete skúmať chýbajúce hodnoty, vyberať a zdôvodňovať stratégiu čistenia a rozlišovať medzi duplicitným záznamom a možným menom viacerých osôb. Koreňové prostredie Pythonu obsahuje potrebné knižnice; nie je potrebný žiadny servisný účet. Zachovávajte pôvodné hodnoty a vysvetľujte každú transformáciu, aby niekto iný mohol vaše rozhodnutia skontrolovať.

## Dôležitosť čistenia údajov

- **Jednoduché používanie a opätovné použitie**: Keď sú údaje správne usporiadané a normalizované, ľahšie sa v nich vyhľadáva, používajú sa a zdieľajú s ostatnými.

- **Konzistentnosť**: V dátovej vede je často potrebné pracovať s viacerými množinami údajov, pričom množiny z rôznych zdrojov treba spájať. Ak zabezpečíme, že každá jednotlivá množina údajov používa spoločnú štandardizáciu, zostanú údaje užitočné aj po ich zlúčení do jednej množiny.

- **Kvalita modelu**: Vhodné čistenie môže zlepšiť kvalitu modelu; neodôvodnená imputácia alebo odstraňovanie údajov môže tiež vniesť skreslenie. Naučené predspracovanie prispôsobujte iba tréningovým údajom a vyhodnocujte jeho vplyv namiesto predpokladu, že každý krok čistenia pomáha.

## Bežné ciele a stratégie čistenia

- **Skúmanie množiny údajov**: Skúmanie údajov, ktorému sa venuje [neskoršia lekcia](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) vám môže pomôcť odhaliť údaje, ktoré je potrebné vyčistiť. Vizuálne pozorovanie hodnôt v množine údajov vám môže napovedať, ako by mal vyzerať jej zvyšok, alebo poukázať na problémy, ktoré možno vyriešiť. Skúmanie môže zahŕňať základné dopytovanie, vizualizácie a vzorkovanie.

-  **Formátovanie**: V závislosti od zdroja môžu byť údaje prezentované nekonzistentne. To môže spôsobovať problémy pri vyhľadávaní a reprezentácii hodnôt, ktoré sa v množine údajov nachádzajú, ale nie sú správne zobrazené vo vizualizáciách alebo výsledkoch dopytov. Bežné problémy s formátovaním zahŕňajú medzery, dátumy a dátové typy. Riešenie problémov s formátovaním zvyčajne závisí od ľudí, ktorí údaje používajú. Napríklad štandardy pre zápis dátumov a čísel sa môžu v jednotlivých krajinách líšiť. 

- **Duplikáty**: Opakované riadky môžu vzniknúť náhodným opakovaným importom, legitímnou opakovanou udalosťou alebo spojením typu one-to-many. Pred odstránením čohokoľvek si určte, čo predstavuje jeden záznam. Skontrolujte identifikátory a súčty, aby ste rozlíšili duplicitné záznamy od opakujúcich sa hodnôt.

- **Chýbajúce údaje**: Chýbajúce údaje môžu spôsobovať nepresnosti, ako aj slabé alebo skreslené výsledky. Niekedy sa to dá vyriešiť opätovným načítaním údajov, doplnením chýbajúcich hodnôt pomocou výpočtov a kódu, napríklad v Pythone, alebo jednoducho odstránením hodnoty a súvisiacich údajov. Existuje mnoho dôvodov, prečo môžu údaje chýbať, a kroky na vyriešenie týchto chýbajúcich hodnôt môžu závisieť od toho, ako a prečo sa stratili. 

## Skúmanie informácií o DataFrame
>
> **Cieľ vzdelávania:** Na konci tejto podkapitoly by ste mali vedieť zistiť všeobecné informácie o údajoch uložených v objektoch pandas DataFrame.

Po načítaní údajov do pandas budú s najväčšou pravdepodobnosťou uložené v objekte DataFrame(pozrite si predchádzajúcu [lekciu](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) kde nájdete podrobný prehľad). Ak však množina údajov v objekte DataFrame obsahuje 60 000 riadkov a 400 stĺpcov, ako vôbec začať zisťovať, s čím pracujete? Našťastie [pandas](https://pandas.pydata.org/) ponúka niekoľko praktických nástrojov, pomocou ktorých možno rýchlo získať všeobecné informácie o objekte DataFrame a zobraziť aj niekoľko prvých a posledných riadkov.

Na preskúmanie týchto funkcií importujeme knižnicu scikit-learn pre Python a použijeme známy súbor údajov: **množinu údajov Iris**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |dĺžka kališného lístka (cm)|šírka kališného lístka (cm)|dĺžka korunného lístka (cm)|šírka korunného lístka (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Na začiatok sa používa metóda `info()` na výpis súhrnu obsahu objektu `DataFrame`. Pozrime sa na túto množinu údajov a zistime, čo obsahuje:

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

Z toho vieme, že množina údajov *Iris* obsahuje 150 záznamov v štyroch stĺpcoch bez hodnôt null. Všetky údaje sú uložené ako 64-bitové čísla s pohyblivou desatinnou čiarkou.

- **DataFrame.head()**: Ďalej si na kontrolu skutočného obsahu objektu `DataFrame`použijeme metódu `head()` . Pozrime sa, ako vyzerá prvých niekoľko riadkov nášho objektu `iris_df` :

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

- **DataFrame.tail()**: Naopak, na kontrolu posledných niekoľkých riadkov objektu `DataFrame`použijeme metódu `tail()` :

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

> **Zhrnutie:** Už len pohľadom na metadáta o informáciách v objekte DataFrame alebo na jeho prvých a posledných niekoľko hodnôt môžete okamžite získať predstavu o veľkosti, tvare a obsahu údajov, s ktorými pracujete.

## Práca s chýbajúcimi údajmi
>
> **Cieľ vzdelávania:** Na konci tejto podkapitoly by ste mali vedieť nahradiť alebo odstrániť hodnoty null z objektov DataFrame.

Mnohé množiny údajov obsahujú chýbajúce hodnoty. Spôsob, akým s nimi naložíte, môže ovplyvniť analýzu aj rozhodnutia, ktoré z nej vyplynú.

Jedným z označení, s ktorým ste sa už stretli, je `NaN`alebo Not a Number. Ide o špeciálnu hodnotu s pohyblivou desatinnou čiarkou, ktorú pandas bežne používa na označenie chýbajúceho číselného pozorovania.

Označenie chýbajúcej hodnoty závisí od dátového typu: stĺpce s pohyblivou desatinnou čiarkou zvyčajne používajú `NaN`, stĺpce s dátumom a časom používajú `NaT`a typy pandas umožňujúce hodnotu null môžu používať `pd.NA`. Python `None` sa môže vyskytovať aj v stĺpcoch typu object alebo sa môže previesť na označenie chýbajúcej hodnoty daného stĺpca. Namiesto priameho porovnávania hodnôt s týmito označeniami použite `isna()`/`notna()` a pred výberom operácie skontrolujte dátový typ.

Vyskúšajte `NaN` a `None` v notebooku k tejto lekcii [notebook](notebook.ipynb). Zámerná ukážka `TypeError` predstavuje objektové pole NumPy, nie správanie každej agregácie pandas.

- **Zisťovanie hodnôt null**: V `pandas`sú hlavnými metódami na zisťovanie chýbajúcich údajov metódy `isnull()` a `notnull()` . Obe vracajú booleovské masky pre vaše údaje. Budeme používať `numpy` pre hodnoty `NaN` :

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

Pozorne si prezrite výstup. Nula je platné číslo, nie chýbajúca hodnota. Aj prázdny reťazec `''` sa tu považuje za prítomnú hodnotu. Ak váš zdroj používa prázdny reťazec vo význame „neznáme“, zaznamenajte túto konvenciu a pred analýzou ho explicitne preveďte na označenie chýbajúcej hodnoty.

Teraz to obráťme a použime tieto metódy spôsobom, ktorý sa viac podobá ich praktickému využitiu. Booleovské masky môžete použiť priamo ako ``Series`` alebo ``DataFrame`` index, čo môže byť užitočné pri práci s izolovanými chýbajúcimi (alebo prítomnými) hodnotami.

> **Zhrnutie**: Metódy `isnull()` a `notnull()` poskytujú podobné výsledky, keď ich použijete v objektoch `DataFrame`: zobrazia výsledky aj ich index, čo vám výrazne pomôže pri práci s údajmi.

- **Odstraňovanie hodnôt null**: pandas môže odstrániť chýbajúce položky z objektu `Series` alebo riadky a stĺpce z objektu `DataFrame`. Samotná veľkosť množiny údajov neospravedlňuje odstraňovanie: najprv zvážte, prečo hodnoty chýbajú a či by ich odstránenie neskreslilo výsledky. Ak chcete operáciu vyskúšať, vráťte sa k `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Pred priradením výsledku späť `example1.dropna()` vyberá rovnaké hodnoty ako `example1[example1.notnull()]`. Priradením výsledku sa naša premenná nahradí filtrovanou Series; zostávajúce označenia indexu sú stále 0 a 2.

Keďže objekty `DataFrame`majú dva rozmery, ponúkajú viac možností odstraňovania údajov.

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

(Všimli ste si, že pandas previedol dva stĺpce na typ float, aby mohol obsahovať hodnoty `NaN`?)

Z objektu `DataFrame`nemôžete odstrániť jednu hodnotu, preto musíte odstrániť celé riadky alebo stĺpce. Podľa toho, čo robíte, môžete chcieť odstrániť jedno alebo druhé, a preto pandas ponúka obe možnosti. Keďže v dátovej vede stĺpce vo všeobecnosti predstavujú premenné a riadky pozorovania, pravdepodobnejšie budete odstraňovať riadky údajov; predvolené nastavenie metódy `dropna()` odstráni všetky riadky, ktoré obsahujú aspoň jednu hodnotu null:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

V prípade potreby môžete odstrániť hodnoty NA zo stĺpcov. Použite `axis=1` :

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Všimnite si, že takto môžete stratiť veľa údajov, ktoré by ste si možno chceli ponechať, najmä v menších množinách údajov. Čo ak chcete odstrániť iba riadky alebo stĺpce, ktoré obsahujú viacero či dokonca všetky hodnoty null? Tieto nastavenia určíte v `dropna` pomocou parametrov `how` a `thresh` .

Predvolene `how='any'`. Dostupné možnosti si môžete prezrieť pomocou `help(example2.dropna)` . Nastavením hodnoty `how='all'` sa odstránia iba riadky alebo stĺpce, ktorých hodnoty sú všetky chýbajúce. Pridajme do nášho príkladu úplne prázdny stĺpec:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Parameter `thresh` umožňuje presnejšie riadenie: nastavíte počet *nechýbajúcich* hodnôt, ktoré musí riadok alebo stĺpec obsahovať, aby sa zachoval:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Tu boli odstránené prvý a posledný riadok, pretože obsahujú iba dve nechýbajúce hodnoty.

- **Dopĺňanie chýbajúcich hodnôt**: V závislosti od vášho súboru údajov môže niekedy dávať väčší zmysel doplniť chýbajúce hodnoty platnými hodnotami, než ich odstrániť. Môžete na to použiť `isnull` a vykonať zmenu priamo, no môže to byť zdĺhavé, najmä ak máte veľa hodnôt, ktoré treba doplniť. Keďže ide o veľmi častú úlohu v oblasti dátovej vedy, pandas poskytuje `fillna`, ktorá vráti kópiu objektu `Series` alebo `DataFrame` s chýbajúcimi hodnotami nahradenými hodnotou podľa vášho výberu. Vytvorme ďalší príklad `Series` a pozrime sa, ako to funguje v praxi.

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

Všetky chýbajúce hodnoty môžete doplniť jednou hodnotou, napríklad `0`:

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

Môžete tiež použiť **doplnenie dopredu** chýbajúcich hodnôt, pri ktorom sa na doplnenie chýbajúcej hodnoty použije posledná platná hodnota:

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

Môžete tiež použiť **doplnenie dozadu** a šíriť nasledujúcu platnú hodnotu smerom dozadu, aby sa doplnila chýbajúca hodnota:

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

V prípade `DataFrame`, môžete určiť `axis` pozdĺž ktorej sa majú doplniť chýbajúce hodnoty. Znova použijeme `example2` :

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Všimnite si, že ak pri dopĺňaní dopredu nie je k dispozícii predchádzajúca hodnota, chýbajúca hodnota zostane nezmenená.

Ide o mechanickú ukážku, nie o odporúčanie kopírovať hodnoty medzi nesúvisiacimi stĺpcami. Doplnenie chýbajúcej teploty z vedľajšieho stĺpca s počtom obyvateľov by nedávalo zmysel. Hodnoty dopĺňajte dopredu iba vtedy, keď to odôvodňuje poradie a význam pozorovaní.

> **Hlavné ponaučenie:** S chýbajúcimi hodnotami vo vašich súboroch údajov sa dá pracovať viacerými spôsobmi. Konkrétna stratégia, ktorú použijete, (či už ich odstránite, nahradíte alebo sa rozhodnete, ako ich nahradiť,) by sa mala riadiť konkrétnymi vlastnosťami daných údajov. Čím viac budete so súbormi údajov pracovať a skúmať ich, tým lepšie pochopíte, ako riešiť chýbajúce hodnoty.

## Odstraňovanie duplicitných údajov

> **Cieľ učenia:** Na konci tejto podkapitoly by ste mali vedieť identifikovať a odstraňovať duplicitné hodnoty z objektov DataFrame.

Okrem chýbajúcich údajov sa v súboroch údajov z reálneho sveta často stretnete aj s duplicitnými údajmi. Našťastie `pandas` poskytuje jednoduchý spôsob, ako odhaliť a odstrániť duplicitné záznamy.

- **Identifikácia duplikátov: `duplicated`**: Duplicitné hodnoty môžete jednoducho nájsť pomocou metódy `duplicated` v knižnici pandas, ktorá vráti booleovskú masku určujúcu, či je záznam v objekte `DataFrame` duplikátom niektorého z predchádzajúcich záznamov. Vytvorme ďalší príklad `DataFrame` a pozrime sa, ako to funguje.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |písmená|čísla|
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

- **Odstraňovanie duplikátov: `drop_duplicates`:** jednoducho vráti kópiu údajov, v ktorej sú všetky hodnoty `duplicated` jedinečné `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Metódy `duplicated` a `drop_duplicates` predvolene zohľadňujú všetky stĺpce, ale môžete určiť, aby skúmali iba podmnožinu stĺpcov v objekte `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Hlavné ponaučenie:** Pred odstránením duplicitných záznamov ich preskúmajte. Opakované transakcie, merania alebo rovnaké mená môžu byť legitímne. Určte kľúč záznamu a skontrolujte vplyv na súčty; všetky odstránené riadky zdokumentujte.


## 🚀 Výzva

Všetky preberané materiály sú k dispozícii ako [poznámkový blok Jupyter](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Okrem toho sú po každej časti pripravené cvičenia, skúste si ich!

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Opakovanie a samostatné štúdium

Existuje mnoho spôsobov, ako odhaľovať a pripravovať údaje na analýzu a modelovanie, pričom čistenie údajov je dôležitý krok, ktorý si vyžaduje praktické skúsenosti. Vyskúšajte tieto výzvy na Kaggle a preskúmajte techniky, ktorým sa táto lekcia nevenovala.

- [Výzva na čistenie údajov: spracovanie dátumov](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Výzva na čistenie údajov: škálovanie a normalizácia údajov](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Zadanie

[Vyhodnocovanie údajov z formulára](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->