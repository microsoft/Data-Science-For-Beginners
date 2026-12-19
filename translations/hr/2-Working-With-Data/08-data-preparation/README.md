# Rad s podacima: Priprema podataka

|![ Sketchnote izradio/la [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hr/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Priprema podataka – _Sketchnote izradio/la [@nitya](https://twitter.com/nitya)_ |

## [Kviz prije lekcije](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Ovisno o izvoru, sirovi podaci mogu sadržavati nedosljednosti koje će otežati analizu i modeliranje. Drugim riječima, ti se podaci mogu smatrati „neurednima” i potrebno ih je očistiti. Ova se lekcija usredotočuje na tehnike čišćenja i transformacije podataka radi rješavanja problema s nedostajućim, netočnim ili nepotpunim podacima. Teme obrađene u ovoj lekciji koristit će Python i biblioteku Pandas, a bit će [prikazane u bilježnici](notebook.ipynb) u ovom direktoriju.

Upotrijebite korijenske Python zahtjeve i pokrenite iz direktorija ove lekcije. Bilježnica namjerno izaziva iznimku `TypeError` prilikom zbrajanja polja koje sadrži `None`; pročitajte objašnjenje, a zatim nastavite sa sljedećom ćelijom. Ova je ćelija označena `raises-exception` za ograničenu provjeru valjanosti. Ćelije za vježbu koje sadrže samo komentare i završni TODO ostaju zadatak za polaznike, a ne dovršena rješenja.

Dodijelite vrijednosti popunjenim stupcima izričito, na primjer `df['age'] = df['age'].fillna(df['age'].median())`. Nemojte upotrebljavati `df['age'].fillna(..., inplace=True)`: izmjena odabranog niza ne ažurira pouzdano njegov nadređeni objekt, osobito kada je u Pandasu omogućena funkcija Copy-on-Write. Popunjavanje prema naprijed/i prema natrag upotrebljava `.ffill()` i `.bfill()`; upotrebljavajte ga samo kada redoslijed redaka ima smislen odnos.

Za gotovo identične zapise, `.str.strip()` uklanja samo razmake s krajeva; `.str.replace(r'\s+', ' ', regex=True).str.strip()` uklanja i višestruke unutarnje razmake. Podudarna imena kandidati su za provjeru, **a ne jedinstveni ID-jevi osoba**. Bilježnica označava kandidate i čuva različite ID-jeve i zapise o kupnji umjesto da tiho briše osobe.

## Ciljevi učenja i preduvjeti

Nakon lekcije 07 moći ćete pregledati nedostajuće vrijednosti, odabrati strategiju čišćenja i obrazložiti je te razlikovati duplicirani zapis od mogućeg podudaranja imena. Korijensko Python okruženje sadrži potrebne biblioteke; nije potreban nijedan servisni račun. Sačuvajte izvorne vrijednosti i objasnite svaku transformaciju kako bi druga osoba mogla pregledati vaše odluke.

## Važnost čišćenja podataka

- **Jednostavnost uporabe i ponovne uporabe**: Kada su podaci pravilno organizirani i normalizirani, lakše ih je pretraživati, upotrebljavati i dijeliti s drugima.

- **Dosljednost**: Znanost o podacima često zahtijeva rad s više skupova podataka koje je potrebno spojiti, a koji potječu iz različitih izvora. Zajednička standardizacija svakog pojedinog skupa podataka osigurava da podaci ostanu korisni kada ih spojimo u jedan skup.

- **Kvaliteta modela**: Pravilno čišćenje može poboljšati kvalitetu modela; neopravdana imputacija ili brisanje također može uvesti pristranost. Naučeno predprocesiranje prilagodite samo na podacima za treniranje i procijenite njegov učinak umjesto da pretpostavite kako svaki korak čišćenja pomaže.

## Uobičajeni ciljevi i strategije čišćenja

- **Istraživanje skupa podataka**: Istraživanje podataka, obrađeno u [kasnijoj lekciji](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) može vam pomoći otkriti podatke koje je potrebno očistiti. Vizualni pregled vrijednosti u skupu podataka može stvoriti očekivanja o tome kako će izgledati ostatak skupa ili ukazati na probleme koje je moguće riješiti. Istraživanje može obuhvaćati osnovne upite, vizualizacije i uzorkovanje.

-  **Oblikovanje**: Ovisno o izvoru, način prikaza podataka može biti nedosljedan. To može otežati pretraživanje i prikaz vrijednosti: vrijednost je vidljiva u skupu podataka, ali nije pravilno prikazana u vizualizacijama ili rezultatima upita. Uobičajeni problemi oblikovanja odnose se na razmake, datume i vrste podataka. Rješavanje problema oblikovanja obično je odgovornost osoba koje upotrebljavaju podatke. Primjerice, standardi prikaza datuma i brojeva mogu se razlikovati od zemlje do zemlje. 

- **Duplicirani zapisi**: Ponavljajući retci mogu nastati zbog slučajnog ponovnog uvoza, legitimnog ponavljanja događaja ili spajanja jedan-prema-više. Prije brisanja bilo čega odredite što predstavlja jedan zapis. Provjerite identifikatore i zbrojeve kako biste razlikovali duplicirane zapise od ponavljajućih vrijednosti.

- **Nedostajući podaci**: Nedostajući podaci mogu uzrokovati netočnosti, kao i slabe ili pristrane rezultate. Ponekad se problem može riješiti ponovnim učitavanjem podataka, popunjavanjem nedostajućih vrijednosti izračunima i kodom, primjerice u Pythonu, ili jednostavnim uklanjanjem vrijednosti i pripadajućih podataka. Podaci mogu nedostajati iz brojnih razloga, a postupci za rješavanje tih nedostajućih vrijednosti mogu ovisiti o tome kako i zašto su uopće nestale. 

## Istraživanje informacija o DataFrameu
>
> **Cilj učenja:** Na kraju ovog potpoglavlja trebali biste moći pronaći opće informacije o podacima pohranjenima u pandas DataFrameovima.

Nakon što učitate podatke u pandas, oni će gotovo sigurno biti u obliku DataFramea(pogledajte prethodnu [lekciju](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) za detaljan pregled). Međutim, ako skup podataka u vašem DataFrameu sadrži 60 000 redaka i 400 stupaca, kako uopće možete steći predodžbu o tome s čime radite? Srećom, [pandas](https://pandas.pydata.org/) nudi praktične alate za brz pregled općih informacija o DataFrameu, uz prikaz nekoliko prvih i posljednjih redaka.

Kako bismo istražili tu funkcionalnost, uvest ćemo biblioteku Python scikit-learn i upotrijebiti prepoznatljiv skup podataka: **skup podataka Iris**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |duljina čašičnog listića (cm)|širina čašičnog listića (cm)|duljina latice (cm)|širina latice (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Za početak se metoda `info()` upotrebljava za ispis sažetka sadržaja prisutnog u `DataFrame`. Pogledajmo ovaj skup podataka i provjerimo što sadrži:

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

Iz ovoga znamo da skup podataka *Iris* sadrži 150 zapisa u četiri stupca bez null vrijednosti. Svi su podaci pohranjeni kao 64-bitni brojevi s pomičnim zarezom.

- **DataFrame.head()**: Zatim, da bismo provjerili stvarni sadržaj `DataFrame`, upotrebljavamo metodu `head()` . Pogledajmo kako izgleda prvih nekoliko redaka našeg `iris_df` :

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

- **DataFrame.tail()**: Nasuprot tome, za provjeru posljednjih nekoliko redaka `DataFrame`upotrebljavamo metodu `tail()` :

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

> **Zaključak:** Čak i samo pregledom metapodataka o informacijama u DataFrameu ili nekoliko njegovih prvih i posljednjih vrijednosti možete odmah steći predodžbu o veličini, obliku i sadržaju podataka s kojima radite.

## Rad s nedostajućim podacima
>
> **Cilj učenja:** Na kraju ovog potpoglavlja trebali biste znati zamijeniti ili ukloniti null vrijednosti iz DataFrameova.

Mnogi skupovi podataka sadrže nedostajuće vrijednosti. Način na koji ih obrađujete može utjecati i na vašu analizu i na odluke koje se na njoj temelje.

Jedna oznaka koju ste već vidjeli jest `NaN`, odnosno Not a Number (nije broj). To je posebna vrijednost s pomičnim zarezom koju pandas često upotrebljava za predstavljanje nedostajućeg numeričkog opažanja.

Oznaka nedostajuće vrijednosti ovisi o dtypeu: stupci s pomičnim zarezom obično upotrebljavaju `NaN`, stupci s datumom i vremenom upotrebljavaju `NaT`, a pandasovi nullable tipovi mogu upotrebljavati `pd.NA`. Pythonova vrijednost `None` može se pojaviti i u stupcima vrste object ili se pretvoriti u oznaku nedostajuće vrijednosti tog stupca. Upotrijebite `isna()`/`notna()` umjesto izravne usporedbe vrijednosti s tim oznakama i prije odabira operacije provjerite dtype.

Istražite `NaN` i `None` u bilježnici ove lekcije [bilježnicu](notebook.ipynb). Namjerni `TypeError` primjer prikazuje NumPy polje tipa object, a ne ponašanje svake operacije smanjivanja u pandas.

- **Otkrivanje null vrijednosti**: U `pandas`, metode `isnull()` i `notnull()` glavne su metode za otkrivanje null podataka. Obje vraćaju Booleove maske nad vašim podacima. Upotrijebit ćemo `numpy` za `NaN` vrijednosti:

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

Pažljivo pogledajte izlaz. Nula je valjan broj, a ne nedostajuća vrijednost. Prazan niz `''` ovdje se također smatra prisutnom vrijednošću. Ako vaš izvor upotrebljava prazan niz u značenju „nepoznato”, zabilježite tu konvenciju i izričito ga pretvorite u oznaku nedostajuće vrijednosti prije analize.

Sada ćemo obrnuti pristup i upotrijebiti te metode na način sličniji praktičnoj primjeni. Booleove maske možete izravno upotrebljavati kao ``Series`` ili ``DataFrame`` indeks, što može biti korisno kada želite raditi s izdvojenim nedostajućim (ili prisutnim) vrijednostima.

> **Zaključak**: Metode `isnull()` i `notnull()` daju slične rezultate kada ih upotrijebite u `DataFrame`ovima: prikazuju rezultate i njihove indekse, što će vam znatno olakšati rad s podacima.

- **Uklanjanje null vrijednosti**: pandas može ukloniti nedostajuće zapise iz `Series` ili retke i stupce iz `DataFrame`. Sama veličina skupa podataka nije razlog za brisanje: najprije razmotrite zašto vrijednosti nedostaju i bi li njihovo uklanjanje moglo unijeti pristranost u rezultate. Da biste vidjeli tu operaciju, vratite se na `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Prije nego što rezultat ponovno dodijelite varijabli, `example1.dropna()` odabire iste vrijednosti kao `example1[example1.notnull()]`. Dodjeljivanjem rezultata naša se varijabla zamjenjuje filtriranim nizom; preostale su oznake indeksa i dalje 0 i 2.

Budući da `DataFrame`ovi imaju dvije dimenzije, nude više mogućnosti za uklanjanje podataka.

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

(Jeste li primijetili da je pandas pretvorio dva stupca u tip s pomičnim zarezom kako bi mogao pohraniti vrijednosti `NaN`?)

Ne možete ukloniti samo jednu vrijednost iz `DataFrame`, pa morate ukloniti cijele retke ili stupce. Ovisno o tome što radite, možda ćete htjeti učiniti jedno ili drugo, pa pandas nudi mogućnosti za oboje. Budući da u znanosti o podacima stupci uglavnom predstavljaju varijable, a retci opažanja, vjerojatnije je da ćete uklanjati retke podataka; zadana postavka za `dropna()` uklanja sve retke koji sadrže bilo koju null vrijednost:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Ako je potrebno, možete ukloniti NA vrijednosti iz stupaca. Za to upotrijebite `axis=1` :

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Imajte na umu da se time može ukloniti mnogo podataka koje biste možda željeli sačuvati, osobito u manjim skupovima podataka. Što ako želite ukloniti samo retke ili stupce koji sadrže nekoliko ili čak sve null vrijednosti? Te postavke određujete u `dropna` pomoću parametara `how` i `thresh` .

Zadana je vrijednost `how='any'`. Dostupne mogućnosti pregledajte pomoću `help(example2.dropna)` . Postavka `how='all'` uklanja samo retke ili stupce čije vrijednosti sve nedostaju. Dodajmo našem primjeru stupac u kojem sve vrijednosti nedostaju:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Parametar `thresh` omogućuje precizniju kontrolu: određujete broj *ne-null* vrijednosti koje redak ili stupac mora sadržavati da bi se zadržao:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Ovdje su uklonjeni prvi i posljednji redak jer sadrže samo dvije vrijednosti koje nisu null.

- **Popunjavanje null vrijednosti**: Ovisno o skupu podataka, ponekad ima više smisla popuniti null vrijednosti valjanima nego ih odbaciti. To možete učiniti pomoću `isnull` da biste to učinili na mjestu, no to može biti zamorno, osobito ako imate mnogo vrijednosti za popuniti. Budući da je to vrlo čest zadatak u podatkovnoj znanosti, pandas nudi `fillna`koja vraća kopiju objekta `Series` ili `DataFrame` s nedostajućim vrijednostima zamijenjenima vrijednošću po vašem izboru. Izradimo još jedan primjer `Series` da vidimo kako to funkcionira u praksi.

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

Sve null vrijednosti možete popuniti jednom vrijednošću, primjerice `0`:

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

Možete **popunjavati unaprijed** null vrijednosti, odnosno upotrijebiti posljednju valjanu vrijednost za popunjavanje null vrijednosti:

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

Možete i **popunjavati unatrag** kako biste sljedeću valjanu vrijednost proširili unatrag i popunili null vrijednost:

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

Za objekt `DataFrame`, možete navesti `axis` uzduž kojeg će se popunjavati nedostajuće vrijednosti. Ponovno upotrijebimo `example2` primjer:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Primijetite da, kada prethodna vrijednost nije dostupna za popunjavanje unaprijed, null vrijednost ostaje nepromijenjena.

Ovo je mehanički primjer, a ne preporuka da kopirate vrijednosti između nepovezanih stupaca. Popunjavanje nedostajuće temperature vrijednošću iz susjednog stupca sa stanovništvom ne bi imalo smisla. Popunjavajte unaprijed samo ako to opravdavaju redoslijed i značenje opažanja.

> **Zaključak:** Postoji više načina za postupanje s nedostajućim vrijednostima u skupovima podataka. Konkretna strategija koju odaberete (uklanjanje, zamjena ili čak način na koji ih zamjenjujete) treba ovisiti o posebnostima tih podataka. Što više budete obrađivali skupove podataka i radili s njima, to ćete bolje znati kako postupati s nedostajućim vrijednostima.

## Uklanjanje dupliciranih podataka

> **Cilj učenja:** Do kraja ovog pododjeljka trebali biste moći prepoznati i ukloniti duplicirane vrijednosti iz DataFrameova.

Osim podataka koji nedostaju, u skupovima podataka iz stvarnog svijeta često ćete naići i na duplicirane podatke. Srećom, `pandas` omogućuje jednostavno otkrivanje i uklanjanje dupliciranih zapisa.

- **Prepoznavanje duplikata: `duplicated`**: Duplicirane vrijednosti možete jednostavno uočiti pomoću metode `duplicated` u pandasu, koja vraća Booleovu masku koja pokazuje je li zapis u objektu `DataFrame` duplikat prethodnog zapisa. Izradimo još jedan primjer `DataFrame` da to vidimo na djelu.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |slova|brojevi|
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

- **Uklanjanje duplikata: `drop_duplicates`:** jednostavno vraća kopiju podataka u kojoj su sve vrijednosti `duplicated` duplicirane `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

I `duplicated` po zadanom uzimaju u obzir sve stupce, no možete odrediti da pregledaju samo podskup stupaca u svojem `drop_duplicates` objektu `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Zaključak:** Prije uklanjanja istražite duplicirane zapise. Ponovljene transakcije, mjerenja ili ista imena mogu biti legitimni. Definirajte ključ zapisa i provjerite učinak na ukupne vrijednosti; dokumentirajte sve uklonjene retke.


## 🚀 Izazov

Sav ovdje obrađeni materijal dostupan je u obliku [Jupyter bilježnice](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Osim toga, nakon svakog odjeljka nalaze se vježbe; pokušajte ih riješiti!

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Ponavljanje i samostalno učenje

Postoji mnogo načina za otkrivanje podataka i pristup njihovoj pripremi za analizu i modeliranje, a čišćenje podataka važan je praktični korak. Isprobajte ove izazove s Kagglea kako biste istražili tehnike koje ova lekcija nije obradila.

- [Izazov čišćenja podataka: raščlanjivanje datuma](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Izazov čišćenja podataka: skaliranje i normalizacija podataka](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Zadatak

[Procjena podataka iz obrasca](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->