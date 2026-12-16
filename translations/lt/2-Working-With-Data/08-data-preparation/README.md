# Darbas su duomenimis: duomenų paruošion

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/lt/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Duomenų paruošimas – _Sketchnote: [@nitya](https://twitter.com/nitya)_ |

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Atsižvelgiant į šaltinį, neapdorotuose duomenyse gali būti neatitikimų, kurie apsunkina analizę ir modeliavimą. Kitaip tariant, šie duomenys gali būti „nešvarūs“, todėl juos reikės išvalyti. Šioje pamokoje aptariami duomenų valymo ir transformavimo metodai, padedantys spręsti trūkstamų, netikslių ar neišsamių duomenų problemas. Šioje pamokoje aptariamos temos bus nagrinėjamos naudojant Python ir Pandas biblioteką ir bus [pademonstruotos bloknote](notebook.ipynb) šiame kataloge.

Naudokite pagrindines Python priklausomybes ir paleiskite iš šios pamokos katalogo. Bloknote tyčia sukeliama klaida `TypeError` sumuojant masyvą, kuriame yra `None`; perskaitykite paaiškinimą, tada tęskite nuo kitos langelio. Šis vienintelis langelis pažymėtas kaip `raises-exception` ribotam patikrinimui. Praktiniai langeliai, kuriuose yra tik komentarai, ir galutinis TODO lieka mokinio užduotimis, o ne užbaigtais sprendimais.

Priskirkite užpildytus stulpelius aiškiai, pavyzdžiui, `df['age'] = df['age'].fillna(df['age'].median())`. Nenaudokite `df['age'].fillna(..., inplace=True)`: pakeitus pasirinktą Series, pakeitimai ne visada patikimai pritaikomi pirminiam objektui, ypač kai naudojama pandas Copy-on-Write. Užpildant reikšmes pirmyn/arba atgal naudojama `.ffill()` ir `.bfill()`; naudokite tai tik tada, kai eilučių tvarka turi prasmingą ryšį.

Panašiems įrašų dublikatams `.str.strip()` pašalina tik tarpus galuose; `.str.replace(r'\s+', ' ', regex=True).str.strip()` taip pat sutraukia vidinius tarpus. Sutampantys vardai yra kandidatai peržiūrai, **o ne unikalūs asmens ID**. Bloknotas pažymi kandidatus ir išsaugo atskirus ID bei pirkimo įrašus, o ne tyliai pašalina žmones.

## Mokymosi tikslai ir būtinos žinios

Baigę 07 pamoką, tikrinsite trūkstamas reikšmes, pasirinksite ir pagrįsite valymo strategiją bei atskirsite pasikartojantį įrašą nuo galimai sutampančio vardo. Reikiamos bibliotekos yra pagrindinėje Python aplinkoje; paslaugos paskyros nereikia. Išsaugokite pradines reikšmes ir paaiškinkite kiekvieną transformaciją, kad kitas žmogus galėtų peržiūrėti jūsų sprendimus.

## Duomenų valymo svarba

- **Paprasta naudoti ir pakartotinai panaudoti**: Tinkamai sutvarkytus ir normalizuotus duomenis lengviau ieškoti, naudoti ir bendrinti su kitais.

- **Nuoseklumas**: Duomenų moksle dažnai tenka dirbti su keliais duomenų rinkiniais, kuriuos iš skirtingų šaltinių reikia sujungti. Užtikrinus, kad kiekviename atskirame duomenų rinkinyje būtų taikomas bendras standartas, sujungti duomenys išliks naudingi.

- **Modelio kokybė**: Tinkamas valymas gali pagerinti modelio kokybę, tačiau nepagrįstas trūkstamų reikšmių užpildymas ar duomenų šalinimas taip pat gali įvesti šališkumą. Išmokstamą išankstinį apdorojimą pritaikykite tik mokymo duomenims ir įvertinkite jo poveikį, užuot darę prielaidą, kad kiekvienas valymo veiksmas padeda.

## Dažni valymo tikslai ir strategijos

- **Duomenų rinkinio tyrinėjimas**: Duomenų tyrinėjimas, aptariamas [vėlesnėje pamokoje](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) gali padėti rasti duomenis, kuriuos reikia išvalyti. Vizualiai apžiūrėję duomenų rinkinio reikšmes galite susidaryti vaizdą, ko tikėtis likusioje jo dalyje, arba pastebėti problemas, kurias galima išspręsti. Tyrinėjant galima atlikti paprastas užklausas, kurti vizualizacijas ir imti imtis.

-  **Formatavimas**: Atsižvelgiant į šaltinį, duomenys gali būti pateikti nenuosekliai. Dėl to gali kilti problemų ieškant ir pateikiant reikšmes: jos matomos duomenų rinkinyje, bet netinkamai atvaizduojamos vizualizacijose ar užklausų rezultatuose. Dažniausiai pasitaikančios formatavimo problemos susijusios su tarpais, datomis ir duomenų tipais. Formatavimo problemas paprastai sprendžia duomenų naudotojai. Pavyzdžiui, datų ir skaičių pateikimo standartai skirtingose šalyse gali skirtis. 

- **Dublikatai**: Pasikartojančios eilutės gali atsirasti dėl netyčinio pakartotinio importavimo, teisėto pasikartojančio įvykio arba vienas-su-daugeliu sujungimo. Prieš ką nors šalindami, apibrėžkite, ką reiškia vienas įrašas. Patikrinkite identifikatorius ir sumas, kad atskirtumėte pasikartojančius įrašus nuo pasikartojančių reikšmių.

- **Trūkstami duomenys**: Trūkstami duomenys gali lemti netikslumus, taip pat silpnus ar šališkus rezultatus. Kartais problemą galima išspręsti duomenis įkėlus iš naujo, trūkstamas reikšmes užpildžius skaičiavimais ir kodu, pavyzdžiui, Python, arba tiesiog pašalinus reikšmę ir susijusius duomenis. Duomenų gali trūkti dėl daugybės priežasčių, o veiksmai, kurių imamasi trūkstamoms reikšmėms tvarkyti, gali priklausyti nuo to, kaip ir kodėl jų pritrūko. 

## DataFrame informacijos tyrinėjimas
>
> **Mokymosi tikslas:** Baigę šį poskyrį, gebėsite rasti bendrą informaciją apie pandas DataFrame saugomus duomenis.

Įkėlus duomenis į pandas, jie greičiausiai bus pateikti DataFrame formatu(žr. ankstesnę [pamoką](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) išsamiai apžvalgai). Tačiau jei DataFrame yra 60 000 eilučių ir 400 stulpelių, kaip pradėti suprasti, su kokiais duomenimis dirbate? Laimei, [pandas](https://pandas.pydata.org/) turi patogių įrankių, leidžiančių greitai peržiūrėti bendrą informaciją apie DataFrame ir pirmąsias bei paskutines kelias jo eilutes.

Norėdami išbandyti šią funkciją, importuosime Python scikit-learn biblioteką ir naudosime klasikinį duomenų rinkinį: **Iris duomenų rinkinį**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |taurėlapio ilgis (cm)|taurėlapio plotis (cm)|vainiklapio ilgis (cm)|vainiklapio plotis (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Pirmiausia `info()` metodas naudojamas spausdinti `DataFrame`turinio suvestinę. Pažiūrėkime į šį duomenų rinkinį ir išsiaiškinkime, ką jame turime:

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

Iš to sužinome, kad *Iris* duomenų rinkinyje yra 150 įrašų keturiuose stulpeliuose ir nėra nulinių reikšmių. Visi duomenys saugomi kaip 64 bitų slankiojo kablelio skaičiai.

- **DataFrame.head()**: Toliau, norėdami patikrinti tikrąjį `DataFrame`turinį, naudojame `head()` metodą. Pažiūrėkime, kaip atrodo pirmosios kelios mūsų `iris_df` eilutės:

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

- **DataFrame.tail()**: Ir atvirkščiai, norėdami patikrinti paskutines kelias `DataFrame`eilutes, naudojame `tail()` metodą:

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

> **Svarbiausia mintis:** Net vien iš DataFrame metaduomenų arba kelių pirmųjų ir paskutinių reikšmių galite iškart susidaryti vaizdą apie duomenų, su kuriais dirbate, dydį, formą ir turinį.

## Trūkstamų duomenų tvarkymas
>
> **Mokymosi tikslas:** Baigę šį poskyrį, žinosite, kaip pakeisti arba pašalinti nulines reikšmes iš DataFrame.

Daugelyje duomenų rinkinių yra trūkstamų reikšmių. Nuo to, kaip jas tvarkysite, gali priklausyti ir jūsų analizė, ir ja pagrįsti sprendimai.

Vienas iš jau matytų žymeklių yra `NaN`arba „Not a Number“ (ne skaičius). Tai speciali slankiojo kablelio reikšmė, kurią pandas dažnai naudoja trūkstamam skaitiniam stebėjimui žymėti.

Trūkstamos reikšmės žymeklis priklauso nuo dtype: slankiojo kablelio stulpeliuose dažniausiai naudojama `NaN`, datos ir laiko stulpeliuose – `NaT`, o pandas tipuose, palaikančiuose nulines reikšmes, gali būti naudojama `pd.NA`. Python `None` taip pat gali būti objektinio tipo stulpeliuose arba paversta stulpelio trūkstamos reikšmės žymekliu. Užuot tiesiogiai lyginę reikšmes su šiais žymekliais, naudokite `isna()`/`notna()` ir prieš pasirinkdami operaciją patikrinkite dtype.

Išnagrinėkite `NaN` ir `None` šios pamokos [bloknote](notebook.ipynb). Sąmoningai įtraukta `TypeError` parodo NumPy objektų masyvą, o ne kiekvienos pandas agregavimo operacijos elgseną.

- **Nulinių reikšmių aptikimas**: Naudojant `pandas`, `isnull()` ir `notnull()` metodai yra pagrindiniai būdai aptikti nulinius duomenis. Abu grąžina logines kaukes duomenims. Čia naudosime `numpy` reikšmėms `NaN` :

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

Atidžiai peržiūrėkite išvestį. Nulis yra tinkama reikšmė, o ne trūkstamas duomuo. Tuščia eilutė `''` čia taip pat laikoma esančia reikšme. Jei jūsų šaltinyje tuščia eilutė reiškia „nežinoma“, užrašykite šią taisyklę ir prieš analizę aiškiai paverskite ją trūkstamos reikšmės žymekliu.

Dabar apverskime situaciją ir naudokime šiuos metodus praktiškesniu būdu. Logines kaukes galite tiesiogiai naudoti kaip ``Series`` arba ``DataFrame`` indeksą, o tai gali būti naudinga, kai norite dirbti tik su atskiromis trūkstamomis (arba esančiomis) reikšmėmis.

> **Svarbiausia mintis**: Abu metodai `isnull()` ir `notnull()` duoda panašius rezultatus, kai naudojami su `DataFrame`s: jie pateikia rezultatus ir jų indeksą, o tai labai padės analizuojant duomenis.

- **Nulinių reikšmių šalinimas**: pandas gali pašalinti trūkstamus įrašus iš `Series` arba eilutes ir stulpelius iš `DataFrame`. Vien duomenų rinkinio dydis nepateisina duomenų šalinimo: pirmiausia apsvarstykite, kodėl reikšmių trūksta ir ar jų pašalinimas neiškreiptų rezultatų. Norėdami pamatyti operaciją, grįžkite prie `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Prieš priskirdami rezultatą atgal, `example1.dropna()` parenka tas pačias reikšmes kaip `example1[example1.notnull()]`. Priskyrus rezultatą, mūsų kintamasis pakeičiamas filtruota Series; likusios indekso žymos yra 0 ir 2.

Kadangi `DataFrame`s turi du matmenis, galima pasirinkti daugiau duomenų šalinimo būdų.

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

(Ar pastebėjote, kad pandas du stulpelius pakeitė į slankiojo kablelio tipo stulpelius, kad galėtų talpinti `NaN`s?)

Negalite pašalinti vienos reikšmės iš `DataFrame`, todėl turite pašalinti visas eilutes arba stulpelius. Atsižvelgiant į tai, ką darote, gali prireikti vieno arba kito būdo, todėl pandas siūlo abu. Duomenų moksle stulpeliai paprastai reiškia kintamuosius, o eilutės – stebėjimus, tad labiau tikėtina, kad šalinsite duomenų eilutes; numatytoji `dropna()` nuostata – pašalinti visas eilutes, kuriose yra bent viena nulinė reikšmė:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Jei reikia, galite pašalinti NA reikšmes iš stulpelių. Tam naudokite `axis=1` :

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Atkreipkite dėmesį, kad taip gali būti pašalinta daug duomenų, kuriuos norėtumėte išsaugoti, ypač mažesniuose duomenų rinkiniuose. O jei norite pašalinti tik tas eilutes arba stulpelius, kuriuose trūksta kelių ar net visų reikšmių? Šiuos nustatymus nurodykite `dropna` naudodami parametrus `how` ir `thresh` .

Pagal numatytuosius nustatymus, `how='any'`. Naudokite `help(example2.dropna)` galimoms parinktims peržiūrėti. Nustačius `how='all'` pašalinamos tik tos eilutės arba stulpeliai, kuriuose trūksta visų reikšmių. Įtraukime į pavyzdį visiškai trūkstamą stulpelį:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Parametras `thresh` leidžia tiksliau valdyti: nustatote, kiek *netrūkstamų* reikšmių turi būti eilutėje arba stulpelyje, kad jis būtų išsaugotas:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Čia pašalintos pirmoji ir paskutinė eilutės, nes jose yra tik dvi netrūkstamos reikšmės.

- **Trūkstamų reikšmių užpildymas**: Atsižvelgiant į duomenų rinkinį, kartais gali būti prasmingiau trūkstamas reikšmes užpildyti tinkamomis, o ne jas pašalinti. Tam galima naudoti `isnull` tai atlikti vietoje, tačiau tai gali būti varginantis darbas, ypač jei reikia užpildyti daug reikšmių. Kadangi tai dažna duomenų mokslo užduotis, pandas pateikia `fillna`, kuri grąžina `Series` arba `DataFrame` su trūkstamomis reikšmėmis, pakeistomis jūsų pasirinktomis reikšmėmis. Sukurkime dar vieną pavyzdį `Series` ir pažiūrėkime, kaip tai veikia praktiškai.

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

Galite užpildyti visus trūkstamus įrašus viena reikšme, pavyzdžiui, `0`:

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

Galite **užpildyti pirmyn** trūkstamas reikšmes, t. y. užpildyti jas paskutine galiojančia reikšme:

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

Taip pat galite **užpildyti atgal** kad trūkstama reikšmė būtų užpildyta kita galiojančia reikšme, perkeliant ją atgal:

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

Jei naudojate `DataFrame`, galite nurodyti `axis` ašį, kuria užpildyti trūkstamas reikšmes. Vėl naudokime `example2` :

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Atkreipkite dėmesį, kad jei užpildant pirmyn nėra ankstesnės reikšmės, trūkstama reikšmė lieka.

Tai mechaninis pavyzdys, o ne rekomendacija kopijuoti reikšmes tarp nesusijusių stulpelių. Trūkstamą temperatūros reikšmę užpildyti gretimo populiacijos stulpelio reikšme būtų beprasmiška. Užpildykite reikšmes pirmyn tik tada, kai tai pagrindžia stebėjimų tvarka ir prasmė.

> **Svarbiausia:** Duomenų rinkiniuose trūkstamas reikšmes galima tvarkyti įvairiais būdais. Konkrečią strategiją, kurią pasirinksite, (ar jas pašalinsite, pakeisite, ar net tai, kaip jas pakeisite,) turėtų lemti konkretaus duomenų rinkinio ypatybės. Kuo daugiau dirbsite su duomenų rinkiniais ir juos nagrinėsite, tuo geriau suprasite, kaip tvarkyti trūkstamas reikšmes.

## Pasikartojančių duomenų šalinimas

> **Mokymosi tikslas:** Baigę šį poskyrį turėtumėte gebėti atpažinti ir pašalinti pasikartojančias reikšmes iš DataFrame objektų.

Be trūkstamų duomenų, realiuose duomenų rinkiniuose dažnai pasitaiko ir pasikartojančių duomenų. Laimei, `pandas` pateikia paprastą būdą aptikti ir pašalinti pasikartojančius įrašus.

- **Pasikartojančių įrašų atpažinimas: `duplicated`**: Pasikartojančias reikšmes lengvai pastebėsite naudodami pandas metodą `duplicated` , kuris grąžina loginę kaukę, nurodančią, ar įrašas `DataFrame` yra ankstesnio įrašo dublikatas. Sukurkime dar vieną pavyzdį `DataFrame` ir pažiūrėkime, kaip tai veikia.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |raidės|skaičiai|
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

- **Dublikatų šalinimas: `drop_duplicates`:** paprasčiausiai grąžina duomenų kopiją, kurioje visos `duplicated` reikšmės yra `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Pagal numatytuosius nustatymus abu metodai `duplicated` ir `drop_duplicates` atsižvelgia į visus stulpelius, tačiau galite nurodyti, kad jie tikrintų tik pasirinktą stulpelių poaibį jūsų `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Svarbiausia:** Prieš šalindami pasikartojančius įrašus, juos išnagrinėkite. Pasikartojantys sandoriai, matavimai ar vienodi vardai gali būti teisėti. Apibrėžkite įrašo raktą ir patikrinkite poveikį sumoms; dokumentuokite pašalintas eilutes.


## 🚀 Iššūkis

Visa aptarta medžiaga pateikta kaip [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Be to, po kiekvieno skyriaus pateikiamos užduotys – išbandykite jas!

## [Paskaitos pabaigos testas](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Apžvalga ir savarankiškas mokymasis

Yra daug būdų, kaip rasti duomenis ir pasirengti juos analizuoti bei modeliuoti, o duomenų valymas yra svarbus praktinis etapas. Išbandykite šiuos Kaggle iššūkius ir susipažinkite su šioje pamokoje neaptartais metodais.

- [Duomenų valymo iššūkis: datų analizavimas](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Duomenų valymo iššūkis: mastelio keitimas ir normalizavimas](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Užduotis

[Formos duomenų vertinimas](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->