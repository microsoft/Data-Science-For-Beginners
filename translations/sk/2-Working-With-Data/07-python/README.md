# Práca s dátami: Python a knižnica Pandas

| ![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Práca s Python - _Sketchnote od [@nitya](https://twitter.com/nitya)_                 |

[![Úvodné video](../../../../translated_images/sk/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Kým databázy ponúkajú veľmi efektívne spôsoby ukladania dát a ich dotazovania pomocou dotazovacích jazykov, najflexibilnejším spôsobom spracovania dát je napísanie vlastného programu na manipuláciu s dátami. V mnohých prípadoch by však bolo efektívnejšie použiť dotaz do databázy. Avšak v niektorých prípadoch, keď je potrebné zložitejšie spracovanie dát, to nie je jednoduché vykonať pomocou SQL.
Spracovanie dát možno naprogramovať v akomkoľvek programovacom jazyku, no existujú určité jazyky, ktoré sú z hľadiska práce s dátami na vyššej úrovni. Vedci pracujúci s dátami zvyčajne uprednostňujú jeden z nasledujúcich jazykov:

* **[Python](https://www.python.org/)**, univerzálny programovací jazyk, ktorý sa často považuje za jednu z najlepších možností pre začiatočníkov vďaka svojej jednoduchosti. Python má množstvo ďalších knižníc, ktoré vám môžu pomôcť vyriešiť mnohé praktické problémy, napríklad extrahovať údaje z archívu ZIP alebo previesť obrázok na odtiene sivej. Okrem dátovej vedy sa Python často používa aj na vývoj webových aplikácií. 
* **[R](https://www.r-project.org/)** je programovací jazyk a prostredie určené na štatistické výpočty a tvorbu grafiky. Jeho repozitár balíkov CRAN poskytuje množstvo nástrojov na analýzu.
* **[Julia](https://julialang.org/)** je univerzálny jazyk určený na vysokovýkonné numerické výpočty. Výkon závisí od implementácie a pracovnej záťaže, nielen od jazyka.

V tejto lekcii sa zameriame na použitie Pythonu pre jednoduché spracovanie dát. Predpokladáme základnú znalosť jazyka. Ak chcete detailnejšie štúdium Pythonu, môžete sa obrátiť na niektorý z nasledujúcich zdrojov:

* [Naučte sa Python hravou formou s Turtle grafikou a fraktálmi](https://github.com/shwars/pycourse) - Rýchly úvodný kurz do programovania v Pythone na GitHub-e
* [Urobte svoje prvé kroky s Pythonom](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Výuková cesta na [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Dáta môžu mať rôzne formy. V tejto lekcii zvážime tri formy dát - **tabuľkové dáta**, **text** a **obrázky**.

Zameriame sa na niekoľko príkladov spracovania dát namiesto poskytovania kompletného prehľadu všetkých súvisiacich knižníc. Toto vám umožní získať základnú predstavu o tom, čo je možné, a zároveň pochopiť, kde nájsť riešenia vašich problémov, keď ich budete potrebovať.

> **Najdôležitejšia rada**. Ak potrebujete vykonať nejakú operáciu s dátami, ktorú neviete, ako spraviť, skúste ju vyhľadať na internete. [Stackoverflow](https://stackoverflow.com/) zvyčajne obsahuje veľa užitočných príkladov kódu v Pythone pre mnohé typické úlohy.



## [Prednáškový kvíz](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Ciele učenia a predpoklady

Budete zarovnávať objekty Series podľa indexu, filtrovať a zoskupovať DataFrames, pracovať s počtami indexovanými podľa času a získavať jednoduché súvýskyty termínov. Predpokladom sú základy jazyka Python a požiadavky v koreňovom adresári. Notebooky spúšťajte z adresára tejto lekcie; pred pokusom o použitie voliteľných externých údajov použite lokálne historické/syntetické vstupy.

## Tabuľkové dáta a Dataframes

Už ste sa stretli s tabuľkovými dátami, keď sme hovorili o relačných databázach. Ak máte veľa dát a tieto sú uložené v mnohých rôznych prepojených tabuľkách, určite dáva zmysel použiť SQL na ich spracovanie. Existuje však veľa prípadov, keď máme tabuľku s dátami a potrebujeme získať nejaké **pochopenie** alebo **prehľad** o týchto dátach, napríklad o rozložení, korelácii medzi hodnotami a pod. V dátovej vede je mnoho prípadov, keď potrebujeme vykonať nejaké transformácie pôvodných dát, nasledované vizualizáciou. Obe tieto kroky je možné ľahko vykonať pomocou Pythonu.

V Pythone existujú dve najpoužívanejšie knižnice, ktoré vám pomôžu pracovať s tabuľkovými dátami:

* **[Pandas](https://pandas.pydata.org/)** umožňuje manipulovať takzvanými **Dataframes**, ktoré sú analogické relačným tabuľkám. Môžete mať pomenované stĺpce a vykonávať rôzne operácie nad riadkami, stĺpcami a dataframe-ami všeobecne.
* **[Numpy](https://numpy.org/)** je knižnica na prácu s **tenzormi**, teda viacrozmernými **polami**. Pole obsahuje hodnoty rovnakého podkladového typu a je jednoduchšie ako dataframe, no ponúka viac matematických operácií a vytvára menší režijný náklad.

Existuje tiež niekoľko ďalších knižníc, ktoré by ste mali poznať:

* **[Matplotlib](https://matplotlib.org/)** je knižnica používaná na vizualizáciu dát a kreslenie grafov
* **[SciPy](https://www.scipy.org/)** je knižnica s niektorými ďalšími vedeckými funkciami. Už sme sa s ňou stretli pri rozprave o pravdepodobnosti a štatistike

Tu je kúsok kódu, ktorý by ste typicky na začiatku svojho Python programu použili na import týchto knižníc:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas je založený na niekoľkých základných konceptoch.

### Series

**Series** je postupnosť hodnôt, podobná zoznamu alebo numpy poľu. Hlavný rozdiel je v tom, že séria má tiež **index** a pri operáciách na sériách (napríklad sčítanie) sa berie do úvahy index. Index môže byť jednoduchý ako celé číslo riadku (čo je štandardný index pri vytváraní série zo zoznamu alebo poľa), alebo môže mať zložitejšiu štruktúru, napríklad dátumový interval.

> **Poznámka**: Úvodný kód pre Pandas je dostupný v priloženom notebooku [`notebook.ipynb`](notebook.ipynb). Tu iba načrtneme niektoré príklady, no určite si môžete pozrieť celý notebook.

Vezmime si príklad: chceme analyzovať predaje nášho stánku s nanukmi. Vygenerujme sériu predajných čísel (počet predaných kusov za každý deň) za isté časové obdobie:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Graf časovej série](../../../../translated_images/sk/timeseries-1.80de678ab1cf727e.webp)

Predstavme si, že každý týždeň organizujeme párty pre priateľov a k tomu vezmeme ďalších 10 balíčkov nanukov. Môžeme vytvoriť inú sériu s indexom podľa týždňov, ktorá to ukáže:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Keď sčítame dve série dokopy, dostaneme celkový počet:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Graf časovej série](../../../../translated_images/sk/timeseries-2.aae51d575c55181c.webp)

> **Všimnite si** že `items_sold + additional_items` by viedlo k `NaN` (*Nie je číslo*) v dátumoch, ktoré chýbajú v `additional_items`. pandas zarovnáva obe série podľa ich dátumových označení. Tu `fill_value=0` je vhodné, pretože chýbajúci týždenný záznam znamená nulový počet balení navyše, nie neznámy počet predajov.

Pri časových radoch môžeme tiež **resamplovať** sériu s inými časovými intervalmi. Napríklad, keď chceme vypočítať priemerný objem predaja mesačne, môžeme použiť nasledujúci kód:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Mesačné priemery časových radov](../../../../translated_images/sk/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

DataFrame je v podstate kolekcia sérií so spoločným indexom. Môžeme spojiť niekoľko sérií do DataFrame:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Toto vytvorí horizontálnu tabuľku takúto:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

Môžeme tiež použiť séria ako stĺpce a pomenovať ich pomocou slovníka:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Toto nám dá tabuľku takúto:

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

**Poznámka**: túto rozloženie tabuľky môžeme získať aj transpozíciou predchádzajúcej tabuľky, napríklad takto

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Tu `.T` znamená operáciu transpozície DataFrame, teda výmenu riadkov a stĺpcov, a operácia `rename` nám umožňuje premenovať stĺpce, aby zodpovedali predchádzajúcemu príkladu.

Tu je niekoľko najdôležitejších operácií, ktoré môžeme na DataFrame vykonať:

**Výber stĺpcov**. Môžeme vybrať jednotlivé stĺpce zapísaním `df['A']` - táto operácia vráti Series. Tiež môžeme vybrať podmnožinu stĺpcov do iného DataFrame zapísaním `df[['B','A']]` - to vráti ďalší DataFrame.

**Filtrovanie** iba určitých riadkov podľa kritérií. Napríklad, aby sme vybrali len riadky so stĺpcom `A` väčším ako 5, môžeme zapísať `df[df['A']>5]`.

> **Poznámka**: Filtrovanie prebieha takto. Výraz `df['A']<5` vracia boolovskú sériu, ktorá ukazuje, či je výraz pre každý prvok pôvodnej série `df['A']` pravdivý alebo nepravdivý. Keď sa boolovská séria použije ako index, vráti podmnožinu riadkov v DataFrame. Preto nie je možné použiť ľubovoľný boolovský výraz v Pythone, napríklad `df[df['A']>5 and df['A']<7]` by bolo nesprávne. Namiesto toho treba použiť špeciálnu operáciu `&` na boolovské série, teda `df[(df['A']>5) & (df['A']<7)]` (*zátvorky sú tu dôležité*).

**Vytváranie nových vypočítateľných stĺpcov**. Jednoducho môžeme vytvárať nové stĺpce počítané pre náš DataFrame pomocou intuitívnych výrazov ako tento:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Tento príklad vypočíta odchýlku A od jej priemernej hodnoty. V skutočnosti tu počítame sériu a potom ju priradíme na ľavú stranu, čím vytvoríme ďalší stĺpec. Preto nemôžeme použiť žiadne operácie, ktoré nie sú kompatibilné so sériami, napríklad tento kód nižšie je nesprávny:

```python
# Nesprávny kód -> df['ADescr'] = "Low" ak df['A'] < 5 inak "Hi"
df['LenB'] = len(df['B']) # <- Nesprávny výsledok
``` 

Posledný príklad, hoci je syntakticky správny, dáva nesprávny výsledok, pretože priraďuje dĺžku série `B` ku všetkým hodnotám v stĺpci, a nie dĺžku jednotlivých prvkov, ako sme zamýšľali.

Ak potrebujeme počítať zložité výrazy, môžeme použiť funkciu `apply`. Posledný príklad môžeme zapísať takto:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# alebo
df['LenB'] = df['B'].apply(len)
```

Po vykonaní týchto operácií skončíme s nasledujúcim DataFrame:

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

**Výber riadkov podľa pozície** môžeme vykonať pomocou konštruktu `iloc`. Napríklad na výber prvých 5 riadkov z DataFrame:

```python
df.iloc[:5]
```

**Zoskupovanie** sa často používa na získanie výsledku podobného *kontingenčným tabuľkám* v Exceli. Predpokladajme, že chceme vypočítať priemernú hodnotu stĺpca `A` pre každú danú hodnotu `LenB`. V takom prípade môžeme DataFrame zoskupiť podľa `LenB` a zavolať `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Ak potrebujeme vypočítať priemer aj počet prvkov v skupine, môžeme použiť zložitejšiu funkciu `aggregate`:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Toto nám dá nasledujúcu tabuľku:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Získavanie dát

Videli sme, ako vytvárať Series a DataFrames z objektov Pythonu. Dáta môžu pochádzať aj zo súboru CSV. Spustite nasledujúci príkaz z adresára tejto lekcie a načítajte pribalenú množinu údajov o mede:

```python
df = pd.read_csv('../../data/honey.csv')
```

Uvidíme viac príkladov načítania dát, vrátane ich získavania z externých web stránok, v sekcii "Výzva"


### Tlač a grafy

Data Scientist často musí skúmať dáta, preto je dôležité ich vedieť vizualizovať. Keď je DataFrame veľký, často chceme len overiť, že všetko robíme správne, vytlačením prvých niekoľkých riadkov. To sa dá urobiť zavolaním `df.head()`. Ak to spúšťate v Jupyter Notebooku, vytlačí DataFrame v peknej tabuľkovej forme.

Videli sme tiež použitie funkcie `plot` na vizualizáciu niektorých stĺpcov. Zatiaľ čo `plot` je veľmi užitočný pre mnoho úloh a podporuje mnoho rôznych typov grafov pomocou parametra `kind=`, vždy môžete použiť priamo knižnicu `matplotlib` na vykreslenie niečoho zložitejšieho. Podrobne budeme vizualizáciu dát pokrývať v samostatných lekciách kurzu.

Tento prehľad zahŕňa najdôležitejšie koncepty Pandas, avšak knižnica je veľmi bohatá a neexistuje žiadny limit tomu, čo s ňou môžete robiť! Teraz aplikujme tieto poznatky na riešenie konkrétneho problému.

## 🚀 Výzva 1: Analýza šírenia COVID

Najprv preskúmajte **historické nahlásené prípady COVID-19**, pomocou pribaleného snímka Johns Hopkins CSSE pokrývajúceho **22. januára – 15. júna 2020**. Nadriadené [úložisko](https://github.com/CSSEGISandData/COVID-19) prestalo denne aktualizovať 10. marca 2023. Ide o nahlásené počty, nie o všetky infekcie ani o aktuálne epidemiologické monitorovanie. Zápisník vypíše rozsah dátumov a načíta lokálnu tabuľku populácie, takže predvolená analýza funguje offline.

Keďže chceme ukázať, ako pracovať s dátami, pozývame vás otvoriť [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) a prečítať ho od začiatku po koniec. Môžete tiež vykonávať bunky a riešiť niektoré výzvy, ktoré sme vám nechali na konci.

![COVID Spread](../../../../translated_images/sk/covidspread.f3d131c4f1d260ab.webp)

> Ak neviete, ako spustiť kód v Jupyter Notebooku, pozrite si [tento článok](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Práca s nestruktúrovanými dátami

Hoci dáta veľmi často prichádzajú v tabuľkovej forme, v niektorých prípadoch musíme pracovať s menej štruktúrovanými dátami, napríklad textom alebo obrázkami. V takom prípade, aby sme mohli použiť techniky spracovania dát, ktoré sme videli vyššie, musíme nejako **extrahovať** štruktúrované dáta. Tu je niekoľko príkladov:

* Vyťaženie kľúčových slov z textu a zistenie, ako často sa vyskytujú
* Použitie neurónových sietí na získanie informácií o objektoch na obrázku
* Získavanie rozmerov obrázka alebo označení objektov pri kontrole oprávnení a miery neistoty

## 🚀 Výzva 2: Analýza COVID článkov

Precvičte si spracovanie textu pomocou ôsmich **vymyslených abstraktov** vložených v zápisníku. Tento malý testovací súbor s licenciou v repozitári umožňuje reprodukovať predvolené cvičenie bez nutnosti sťahovať veľký súbor. Nejde o skutočný biomedicínsky korpus a nemožno ho použiť na odporúčania týkajúce sa liečby.

Voliteľná cesta k reálnym dátam využíva historický [dataset CORD-19](https://github.com/allenai/cord19). Jeho posledné vydanie bolo **2. júna 2022**, s viac ako miliónom indexovaných článkov podľa jeho správcov. Získajte `metadata.csv` podľa oficiálnych pokynov k vydaniu alebo na Kaggle ((môže byť potrebná registrácia)), skontrolujte licencie datasetu a jednotlivých článkov a nastavte `CORD19_METADATA` na lokálnu cestu k súboru CSV. Zaznamenajte zdrojovú URL, dátum vydania, veľkosť v bajtoch a kontrolný súčet SHA-256. Posledný úplný archív je uvedený s veľkosťou **18,7 GB**; nesťahujte celé texty iba kvôli získaniu metadát. Žiadne externé sťahovanie sa nevykonáva automaticky.

Obe cesty vyžadujú `abstract` a `publish_time` stĺpce. Chýbajúce abstrakty sa nahrádzajú prázdnym textom; neparsovateľné dátumy sa uvádzajú ako chyby a vynechávajú sa z analýz podľa dátumu, nie však zo všetkých počtov výskytov výrazov. Zápisník počíta výskyty celých slov a vytvára **nezápornú maticu súbežného výskytu s rozmermi 11 × 7**. Spoločný výskyt nedokazuje, že liek lieči dané ochorenie; dôležité sú negácia, publikačné skreslenie a meniaci sa objem publikácií. Počty za január sa nevymazávajú s cieľom vyhladiť grafy.

Otvorte [`notebook-papers.ipynb`](notebook-papers.ipynb) a prečítajte ho od začiatku po koniec. Môžete tiež spúšťať bunky a riešiť výzvy, ktoré sme vám nechali na konci.

![Covid Medical Treatment](../../../../translated_images/sk/covidtreat.b2ba59f57ca45fbc.webp)

## Spracovanie obrazových dát

Nedávno boli vyvinuté veľmi výkonné AI modely, ktoré nám umožňujú rozumieť obrázkom. Existuje mnoho úloh, ktoré je možné vyriešiť pomocou predtrénovaných neurónových sietí alebo cloudových služieb. Niekoľko príkladov:

* **Klasifikácia obrázkov** priraďuje obrázok do vopred definovanej kategórie.
* **Detekcia objektov** lokalizuje objekty a predpovedá ich kategórie.
* **Detekcia tvárí** lokalizuje tváre; líši sa od identifikácie osoby a neurčuje jej emócie, rodovú identitu ani vek.

Ide o voliteľné koncepty, nie o požiadavku na zriadenie cloudovej služby. [Lekcie počítačového videnia v kurze AI for Beginners](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) poskytujú doplnkovú koncepčnú cestu. Tento kurz si pre neskoršie cloudové cvičenia zachováva klasickú dátovú vedu a Azure Machine Learning.

**Poznámka k službe (preskúmané v decembri 2026):** V dokumentácii služby Face API [o atribútoch](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) sa uvádza, že funkcie na rozpoznávanie emócií a pohlavia boli ukončené a možnosti týkajúce sa veku sú obmedzené. Nespoliehajte sa na staršie workshopy, ktoré sľubujú neobmedzené odvodzovanie. Pred zvážením biometrickej služby si pozrite [aktuálny prehľad](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) a [zásady obmedzeného prístupu](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) Zvážte tiež požiadavky na oprávnenosť a schválenie funkcií rozpoznávania. Získajte príslušný súhlas, minimalizujte uchovávanie údajov a neodvodzujte vnútorné rozpoloženie ľudí z ich vzhľadu.

## Záver

Či už máte štruktúrované alebo nestruktúrované dáta, pomocou Pythonu môžete vykonávať všetky kroky súvisiace so spracovaním a pochopením dát. Je to pravdepodobne najflexibilnejší spôsob spracovania dát, a preto väčšina dátových vedcov používa Python ako svoj primárny nástroj. Hlbšie učenie Pythonu je určite dobrý nápad, ak to so svojou dátovou vedeckou cestou myslíte vážne!

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Prehľad a samostatné štúdium

**Knihy**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Online zdroje**

* Oficiálny [10 minút s Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) tutoriál
* [Dokumentácia k vizualizácii v Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [Strojové učenie pre začiatočníkov: príprava údajov na regresiu](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) prepája tieto tabuľky a grafy s klasickou predikciou; ide o doplnok, nie náhradu tejto lekcie.

### Nastavenie a referenčné výsledky

Použite koreňovú [príručku inštalácie](../../INSTALLATION.md) a požiadavky, potom spúšťajte notebooky Pythonu z adresára tejto lekcie. Žiadny notebook neinštaluje balíky. Základný príklad zoskupovania vyberá číselné `A` a `DivA` stĺpce explicitne; počet skupín je spolu deväť. `ME` je frekvencia prevzorkovania na konci mesiaca. Cesty COVID a syntetických článkov nevyžadujú pripojenie k sieti.

Voliteľný [zápisník R](R/notebook.ipynb) používa jadro R a `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, a `repr` balíky. Spustite ho z `R`; používa vygenerované údaje a jeho spustenie v Pythone ho neoveruje. Závislosti R nainštalujte mimo zápisníka podľa pokynov pre vaše prostredie R.

S `Rscript` a so šiestimi balíkmi, ktoré už máte k dispozícii, spustite validačnú kontrolu bez inštalácie z koreňového adresára repozitára:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Spúšťač používa iba štandardnú knižnicu Pythonu na extrahovanie každej bunky s kódom R bez zmien a potom spustí `Rscript --vanilla` s adresárom tohto notebooku `R` adresár ako svoj pracovný adresár. Kontroluje dátumy priestupných rokov, 52 pridaní nedieľ, spracovanie chýbajúcich hodnôt, mesačné priemery, priemery skupín/počty a päť jednostranových grafov vo formáte PDF. Viditeľné výrazy ggplot sa explicitne vypisujú, čím sa napodobňuje správanie zobrazovania v notebooku. Nikdy nevypĺňa cvičenia, neinštaluje balíky ani neupravuje notebook.

Artefakty sa ukladajú do jedinečného adresára v rámci `2-Working-With-Data/tests/artifacts`; použite `--output-dir <directory>` na výber iného koreňového adresára artefaktov. Ak chýba R alebo balíky, hlási sa **BLOCKED** s nenulovým stavom, nie ako úspech. Spustenie má časový limit 180 sekúnd. Štrukturálne testy možno spustiť bez R pomocou `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, ale **nepreukazujú** že sa príklady v R vykonajú.

**Učenie sa Pythonu**

* [Naučte sa Python zábavnou formou cez Turtle Graphics a Fraktály](https://github.com/shwars/pycourse)
* [Urobte prvé kroky s Python](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Learning Path na [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Zadanie

[Vykonajte detailnejšiu štúdiu dát pre vyššie uvedené výzvy](assignment.md)

## Zdroje

Túto lekciu pripravil s ♥️ [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->