# Delo s podatki: priprava podatkov

|![ Sketchnote: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sl/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Priprava podatkov – _Sketchnote: [@nitya](https://twitter.com/nitya)_ |

## [Preverjanje pred predavanjem](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Surovi podatki lahko glede na vir vsebujejo nedoslednosti, ki otežujejo analizo in modeliranje. Z drugimi besedami, te podatke lahko označimo kot »nečiste« in jih je treba očistiti. Ta lekcija se osredotoča na tehnike čiščenja in preoblikovanja podatkov za obravnavo težav z manjkajočimi, netočnimi ali nepopolnimi podatki. Teme, obravnavane v tej lekciji, bodo uporabljale Python in knjižnico Pandas, prikazane pa bodo [v zvezku](notebook.ipynb) v tem imeniku.

Uporabite korenske zahteve za Python in zaženite iz imenika te lekcije. Zvezek namerno sproži izjemo `TypeError` pri seštevanju polja, ki vsebuje `None`; preberite razlago in nato nadaljujte z naslednjo celico. Ta posamezna celica je označena kot `raises-exception` za omejeno preverjanje. Celice za vajo, ki vsebujejo samo komentarje, in končna TODO-naloga ostanejo delo za študente, niso že rešene.

Izpolnjene stolpce dodelite izrecno, na primer `df['age'] = df['age'].fillna(df['age'].median())`. Ne uporabljajte `df['age'].fillna(..., inplace=True)`: spreminjanje izbrane Series ne posodobi zanesljivo nadrejene strukture, zlasti pri Pandas Copy-on-Write. Zapolnjevanje naprej in/nazaj uporablja `.ffill()` in `.bfill()`; uporabite ga le, kadar je vrstni red vrstic smiselno povezan.

Pri skoraj podvojenih vrednostih `.str.strip()` odstrani le presledke na začetku in koncu; `.str.replace(r'\s+', ' ', regex=True).str.strip()` strne tudi notranje presledke. Ujemajoča se imena so kandidati za pregled, **ne pa enolični ID-ji oseb**. Zvezek označi kandidate in ohrani različne ID-je ter zapise o nakupih, namesto da bi osebe tiho izbrisal.

## Učni cilji in predpogoji

Po 7. lekciji boste pregledali manjkajoče vrednosti, izbrali in utemeljili strategijo čiščenja ter razlikovali med podvojenim zapisom in morebitnim ujemanjem imen. Korensko okolje Python zagotavlja potrebne knjižnice; račun za storitev ni potreben. Ohranite izvirne vrednosti in pojasnite vsako pretvorbo, da lahko druga oseba pregleda vaše odločitve.

## Pomen čiščenja podatkov

- **Enostavna uporaba in ponovna uporaba**: Če so podatki ustrezno urejeni in normalizirani, jih je lažje iskati, uporabljati in deliti z drugimi.

- **Doslednost**: Podatkovna znanost pogosto zahteva delo z več kot enim naborom podatkov, pri čemer je treba nabore iz različnih virov združiti. Če zagotovimo, da je vsak posamezen nabor podatkov enotno standardiziran, bodo podatki ostali uporabni tudi po združitvi v en nabor.

- **Kakovost modela**: Ustrezno čiščenje lahko izboljša kakovost modela; neupravičeno nadomeščanje ali brisanje pa lahko povzroči pristranskost. Naučeno predobdelavo prilagodite samo učnim podatkom in ocenite njen učinek, namesto da predpostavljate, da je vsak korak čiščenja koristen.

## Pogosti cilji in strategije čiščenja

- **Raziskovanje nabora podatkov**: Raziskovanje podatkov, ki je obravnavano v [poznejši lekciji](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) vam lahko pomaga odkriti podatke, ki jih je treba očistiti. Vizualni pregled vrednosti v naboru podatkov vam lahko pomaga oblikovati pričakovanja o tem, kakšen je preostali del nabora, ali odkriti težave, ki jih je mogoče odpraviti. Raziskovanje lahko vključuje osnovno poizvedovanje, vizualizacije in vzorčenje.

-  **Oblikovanje**: Podatki so lahko glede na vir predstavljeni na nedosleden način. To lahko povzroča težave pri iskanju in prikazovanju vrednosti: vrednost je sicer prisotna v naboru podatkov, vendar ni ustrezno prikazana v vizualizacijah ali rezultatih poizvedb. Pogoste težave pri oblikovanju vključujejo odvečne presledke, datume in podatkovne tipe. Reševanje težav z oblikovanjem je običajno naloga tistih, ki uporabljajo podatke. Standardi za zapis datumov in števil se na primer lahko razlikujejo med državami. 

- **Podvojeni zapisi**: Ponavljajoče se vrstice so lahko posledica nenamernega ponovnega uvoza, legitimnega ponovljenega dogodka ali združitve »ena proti mnogo«. Preden karkoli odstranite, določite, kaj predstavlja en zapis. Preverite identifikatorje in vsote, da ločite podvojene zapise od ponovljenih vrednosti.

- **Manjkajoči podatki**: Manjkajoči podatki lahko povzročijo netočnosti ter šibke ali pristranske rezultate. Včasih jih je mogoče odpraviti s ponovnim »nalaganjem« podatkov, z dopolnjevanjem manjkajočih vrednosti z izračuni in kodo, na primer v Pythonu, ali preprosto z odstranitvijo vrednosti in pripadajočih podatkov. Razlogov za manjkajoče podatke je veliko, ukrepi za odpravo teh manjkajočih vrednosti pa so lahko odvisni od tega, kako in zakaj so sploh izginile. 

## Pregled informacij v DataFrame
>
> **Učni cilj:** Ob koncu tega podpoglavja boste znali poiskati splošne informacije o podatkih, shranjenih v objektih DataFrame knjižnice pandas.

Ko podatke naložite v pandas, bodo najverjetneje v obliki objekta DataFrame(glejte prejšnjo [lekcijo](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) za podroben pregled). Če pa ima nabor podatkov v vašem objektu DataFrame 60.000 vrstic in 400 stolpcev, kako sploh začeti ugotavljati, s čim delate? Na srečo [pandas](https://pandas.pydata.org/) ponuja priročna orodja za hiter pregled splošnih informacij o objektu DataFrame ter prvih in zadnjih nekaj vrstic.

Za preizkus te funkcionalnosti bomo uvozili knjižnico scikit-learn za Python in uporabili ikonični nabor podatkov: **nabor podatkov Iris**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |dolžina čašnega lista (cm)|širina čašnega lista (cm)|dolžina cvetnega lista (cm)|širina cvetnega lista (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Za začetek se metoda `info()` uporablja za izpis povzetka vsebine, ki je na voljo v objektu `DataFrame`. Oglejmo si ta nabor podatkov in preverimo, kaj vsebuje:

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

Iz tega izvemo, da ima nabor podatkov *Iris* 150 vnosov v štirih stolpcih in nobenega vnosa null. Vsi podatki so shranjeni kot 64-bitna števila s plavajočo vejico.

- **DataFrame.head()**: Nato za pregled dejanske vsebine objekta `DataFrame`uporabimo metodo `head()` . Poglejmo, kako je videti prvih nekaj vrstic našega `iris_df` :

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

- **DataFrame.tail()**: Nasprotno pa za pregled zadnjih nekaj vrstic objekta `DataFrame`uporabimo metodo `tail()` :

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

> **Ključna ugotovitev:** Že s pregledom metapodatkov o informacijah v objektu DataFrame ali njegovih prvih in zadnjih nekaj vrednosti lahko takoj dobite predstavo o velikosti, obliki in vsebini podatkov, s katerimi delate.

## Obravnava manjkajočih podatkov
>
> **Učni cilj:** Ob koncu tega podpoglavja boste znali nadomestiti ali odstraniti vrednosti null iz objektov DataFrame.

Številni nabori podatkov vsebujejo manjkajoče vrednosti. Način njihove obravnave lahko vpliva tako na vašo analizo kot na odločitve, ki temeljijo na njej.

Ena od oznak, ki ste jo že spoznali, je `NaN`, oziroma NaN. To je posebna vrednost s plavajočo vejico, ki jo pandas običajno uporablja za predstavitev manjkajočega številskega opazovanja.

Oznaka manjkajoče vrednosti je odvisna od dtype: stolpci s plavajočo vejico običajno uporabljajo `NaN`, stolpci z datumi in časi uporabljajo `NaT`, tipi pandas, ki dopuščajo vrednosti null, pa lahko uporabljajo `pd.NA`. Pythonova vrednost `None` se lahko pojavi tudi v stolpcih object ali pa se pretvori v oznako manjkajoče vrednosti stolpca. Namesto neposredne primerjave vrednosti s temi oznakami uporabite `isna()`/`notna()` in pred izbiro operacije preverite dtype.

Raziščite `NaN` in `None` v zvezku te lekcije [zvezek](notebook.ipynb). Namerni primer `TypeError` prikazuje polje object iz NumPy, ne pa vedenja pri vseh operacijah združevanja v pandas.

- **Zaznavanje vrednosti null**: V `pandas`so metodi `isnull()` in `notnull()` glavni metodi za zaznavanje podatkov null. Obe vrneta logične maske za vaše podatke. Za vrednosti bomo uporabili `numpy` metodo `NaN` :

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

Pozorno si oglejte rezultat. Ničla je veljavno število, ne manjkajoča vrednost. Tudi prazen niz `''` se v tem primeru obravnava kot prisotna vrednost. Če vaš vir uporablja prazen niz za pomen »neznano«, to pravilo zabeležite in ga pred analizo izrecno pretvorite v oznako manjkajoče vrednosti.

Zdaj pa obrnimo postopek in uporabimo te metode na način, ki je bolj podoben praktični uporabi. Logične maske lahko uporabite neposredno kot ``Series`` ali ``DataFrame`` indeks, kar je lahko uporabno pri delu z osamljenimi manjkajočimi (ali prisotnimi) vrednostmi.

> **Ključna ugotovitev**: Metodi `isnull()` in `notnull()` dasta podobne rezultate, kadar ju uporabite v `DataFrame`: prikažeta rezultate in indekse teh rezultatov, kar vam bo zelo pomagalo pri delu s podatki.

- **Odstranjevanje vrednosti null**: pandas lahko odstrani manjkajoče vnose iz objekta `Series` ali vrstice in stolpce iz objekta `DataFrame`. Sama velikost nabora podatkov ni zadosten razlog za brisanje: najprej razmislite, zakaj vrednosti manjkajo in ali bi njihova odstranitev povzročila pristranskost rezultatov. Za ogled postopka se vrnite k `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Preden rezultat dodelite nazaj, `example1.dropna()` izbere enake vrednosti kot `example1[example1.notnull()]`. Z dodelitvijo rezultata spremenljivko nadomestimo s filtriranim objektom Series; preostale oznake indeksov so še vedno 0 in 2.

Ker imajo `DataFrame`dve dimenziji, je na voljo več možnosti za odstranjevanje podatkov.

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

(Ste opazili, da je pandas dva stolpca pretvoril v števila s plavajočo vejico, da bi lahko vanju vključil vrednosti `NaN`?)

Iz objekta `DataFrame`ne morete odstraniti posamezne vrednosti, zato morate odstraniti celotne vrstice ali stolpce. Glede na to, kaj počnete, boste morda želeli eno ali drugo možnost, zato pandas ponuja obe. Ker v podatkovni znanosti stolpci običajno predstavljajo spremenljivke, vrstice pa opazovanja, boste verjetneje odstranili vrstice podatkov; privzeta nastavitev za `dropna()` odstrani vse vrstice, ki vsebujejo katerokoli vrednost null:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Po potrebi lahko vrednosti NA odstranite iz stolpcev. Za to uporabite `axis=1` :

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Upoštevajte, da lahko s tem odstranite veliko podatkov, ki bi jih morda želeli ohraniti, zlasti v manjših naborih podatkov. Kaj pa, če želite odstraniti samo vrstice ali stolpce, ki vsebujejo več vrednosti null ali celo samo vrednosti null? Te nastavitve določite v `dropna` z uporabo parametrov `how` in `thresh` .

Privzeto `how='any'`. Za pregled razpoložljivih možnosti uporabite `help(example2.dropna)` . Z nastavitvijo `how='all'` se odstranijo samo vrstice ali stolpci, katerih vrednosti so vse manjkajoče. V naš primer dodajmo stolpec, v katerem vse vrednosti manjkajo:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Parameter `thresh` omogoča natančnejši nadzor: določite število *nemanjkajočih* vrednosti, ki jih mora vsebovati vrstica ali stolpec, da se ohrani:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

V tem primeru sta bili odstranjeni prva in zadnja vrstica, ker vsebujeta samo dve nemanjkajoči vrednosti.

- **Zapolnjevanje manjkajočih vrednosti**: Glede na vaš nabor podatkov je včasih smiselneje manjkajoče vrednosti zapolniti z veljavnimi, kot pa jih odstraniti. Za to lahko uporabite `isnull` da jih zapolnite neposredno, vendar je to lahko zamudno, zlasti če morate zapolniti veliko vrednosti. Ker je to v podatkovni znanosti zelo pogosta naloga, pandas ponuja `fillna`, ki vrne kopijo `Series` ali `DataFrame` z manjkajočimi vrednostmi, nadomeščenimi z vrednostjo po vaši izbiri. Ustvarimo še en primer `Series` in si oglejmo, kako to deluje v praksi.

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

Vse manjkajoče vnose lahko zapolnite z eno samo vrednostjo, na primer `0`:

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

Lahko uporabite **zapolnjevanje naprej** manjkajočih vrednosti, pri čemer zadnjo veljavno vrednost uporabite za zapolnitev manjkajoče:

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

Lahko uporabite tudi **zapolnjevanje nazaj** manjkajočih vrednosti, tako da naslednjo veljavno vrednost prenesete nazaj in z njo zapolnite manjkajočo:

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

Pri `DataFrame`, lahko določite `axis` po kateri želite zapolniti manjkajoče vrednosti. Znova uporabimo `example2` :

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Upoštevajte, da če prejšnja vrednost za zapolnjevanje naprej ni na voljo, manjkajoča vrednost ostane.

To je zgolj mehanski prikaz, ne priporočilo za kopiranje vrednosti med nepovezanimi stolpci. Zapolnjevanje manjkajoče temperature z vrednostjo iz sosednjega stolpca s številom prebivalcev ne bi imelo smisla. Vrednosti zapolnjujte naprej le, če to upravičujeta vrstni red in pomen opazovanj.

> **Ključna ugotovitev:** V naborih podatkov lahko manjkajoče vrednosti obravnavate na več načinov. Konkretno strategijo (odstranjevanje, nadomeščanje ali celo način nadomeščanja) morajo narekovati posebnosti teh podatkov. Bolje boste znali obravnavati manjkajoče vrednosti, čim več boste delali z nabori podatkov in jih raziskovali.

## Odstranjevanje podvojenih podatkov

> **Učni cilj:** Ob koncu tega podpoglavja boste znali prepoznati in odstraniti podvojene vrednosti iz objektov DataFrame.

Poleg manjkajočih podatkov boste v naborih podatkov iz resničnega sveta pogosto naleteli tudi na podvojene podatke. Na srečo `pandas` omogoča preprosto zaznavanje in odstranjevanje podvojenih vnosov.

- **Prepoznavanje dvojnikov: `duplicated`**: Podvojene vrednosti lahko preprosto prepoznate z uporabo metode `duplicated` v pandas, ki vrne logično masko, ki označuje, ali je vnos v objektu `DataFrame` podvojen glede na prejšnji vnos. Ustvarimo še en primer `DataFrame` in si oglejmo, kako to deluje.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |črke|števila|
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

- **Odstranjevanje dvojnikov: `drop_duplicates`:** preprosto vrne kopijo podatkov, v kateri so vse `duplicated` vrednosti `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Obe `duplicated` in `drop_duplicates` privzeto upoštevata vse stolpce, vendar lahko določite, naj pregledata samo podmnožico stolpcev v svojem `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Ključna ugotovitev:** Preden odstranite podvojene zapise, jih raziščite. Ponavljajoče se transakcije, meritve ali enaka imena so lahko upravičeni. Določite ključ zapisa in preverite vpliv na vsote; dokumentirajte vse odstranjene vrstice.


## 🚀 Izziv

Vse obravnavano gradivo je na voljo kot [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Poleg tega so za vsakim razdelkom na voljo vaje, ki jih lahko preizkusite!

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Ponovitev in samostojno učenje

Podatke, ki jih želite analizirati in uporabiti za modeliranje, lahko odkrivate in pripravljate na veliko načinov; čiščenje podatkov je pomemben praktični korak. Preizkusite te izzive na Kaggleu in raziščite tehnike, ki jih ta lekcija ni obravnavala.

- [Izziv čiščenja podatkov: razčlenjevanje datumov](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Izziv čiščenja podatkov: spreminjanje merila in normalizacija podatkov](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Naloga

[Vrednotenje podatkov iz obrazca](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->