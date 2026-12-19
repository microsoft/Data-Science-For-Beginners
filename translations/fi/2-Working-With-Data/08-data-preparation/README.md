# Datan käsittely&#58; datan valmistelu

|![ Hahmotelman teki [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fi/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Datan valmistelu – _Hahmotelman teki [@nitya](https://twitter.com/nitya)_ |

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Lähteestä riippuen raakadata voi sisältää ristiriitaisuuksia, jotka vaikeuttavat analysointia ja mallintamista&#46; Toisin sanoen dataa voidaan pitää ”likaisena”, ja se on siivottava&#46; Tässä oppitunnissa keskitytään datan puhdistus&#45; ja muunnostekniikoihin, joilla käsitellään puuttuvasta, virheellisestä tai puutteellisesta datasta aiheutuvia haasteita&#46; Oppitunnin aiheissa hyödynnetään Pythonia ja Pandas&#45;kirjastoa, ja ne [esitellään tämän hakemiston](notebook.ipynb) muistikirjassa&#46;

Käytä juuritason Python&#45;vaatimuksia ja suorita notebook tästä oppitunnin hakemistosta&#46; Notebook aiheuttaa tarkoituksella poikkeuksen `TypeError` summattaessa taulukkoa, joka sisältää arvon `None`; lue selitys ja jatka sitten seuraavaan soluun&#46; Tämä yksittäinen solu on merkitty `raises-exception` rajattua validointia varten&#46; Vain kommentteja sisältävät harjoitussolut ja viimeinen TODO ovat opiskelijan tehtäviä, eivät valmiita ratkaisuja&#46;

Määritä täytetyt sarakkeet eksplisiittisesti, esimerkiksi `df['age'] = df['age'].fillna(df['age'].median())`&#46; Älä käytä `df['age'].fillna(..., inplace=True)`&#58; valitun Series&#45;olion muuttaminen ei päivitä luotettavasti sen emo&#45;oliota, etenkään pandas Copy&#45;on&#45;Write &#45;toiminnon kanssa&#46; Eteenpäin&#45; ja/taaksepäin täytössä käytetään `.ffill()` ja `.bfill()`; käytä niitä vain, jos rivijärjestyksellä on mielekäs yhteys&#46;

Lähes samanlaisten arvojen kohdalla `.str.strip()` poistaa vain alku&#45; ja loppuvälilyönnit; `.str.replace(r'\s+', ' ', regex=True).str.strip()` poistaa myös sisäiset ylimääräiset välilyönnit&#46; Samannimiset henkilöt ovat tarkistettavia ehdokkaita, **eivät yksilöllisiä henkilötunnisteita**. Notebook merkitsee ehdokkaat ja säilyttää erilliset tunnisteet ja ostotapahtumat sen sijaan, että poistaisi henkilöitä huomaamatta&#46;

## Oppimistavoitteet ja esitiedot

Oppitunnin 07 jälkeen osaat tarkastella puuttuvia arvoja, valita ja perustella puhdistusstrategian sekä erottaa kaksoistietueen mahdollisesta samannimisestä henkilöstä&#46; Juuritason Python&#45;ympäristö sisältää tarvittavat kirjastot; palvelutiliä ei tarvita&#46; Säilytä alkuperäiset arvot ja selitä jokainen muunnos, jotta toinen henkilö voi arvioida valintojasi&#46;

## Datan puhdistamisen tärkeys

- **Helppokäyttöisyys ja uudelleenkäyttö**: Kun data on järjestetty ja normalisoitu asianmukaisesti, sitä on helpompi hakea, käyttää ja jakaa muiden kanssa&#46;

- **Yhdenmukaisuus**: Datatieteessä on usein työskenneltävä useamman kuin yhden tietojoukon kanssa, ja eri lähteistä peräisin olevat tietojoukot täytyy yhdistää&#46; Kun varmistetaan, että kaikissa tietojoukoissa noudatetaan yhteisiä standardeja, data pysyy käyttökelpoisena myös yhdistämisen jälkeen&#46;

- **Mallin laatu**: Asianmukainen puhdistus voi parantaa mallin laatua, mutta perusteeton imputointi tai poistaminen voi myös aiheuttaa harhaa&#46; Sovita opitut esikäsittelyvaiheet vain koulutusdataan ja arvioi niiden vaikutus sen sijaan, että olettaisit jokaisen puhdistusvaiheen olevan hyödyllinen&#46;

## Yleiset puhdistustavoitteet ja &#45;strategiat

- **Tietojoukon tutkiminen**: Datan tutkiminen, jota käsitellään [myöhemmässä oppitunnissa](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) voi auttaa löytämään puhdistusta vaativaa dataa&#46; Tietojoukon arvojen visuaalinen tarkastelu voi antaa odotuksia siitä, miltä muu data näyttää, tai auttaa hahmottamaan ratkaistavia ongelmia&#46; Tutkimiseen voi kuulua yksinkertaisia kyselyitä, visualisointeja ja otantoja&#46;

-  **Muotoilu**: Lähteestä riippuen datan esitystavassa voi olla epäjohdonmukaisuuksia&#46; Tämä voi vaikeuttaa arvojen hakemista ja esittämistä&#58; arvo näkyy tietojoukossa, mutta sitä ei esitetä oikein visualisoinneissa tai kyselyiden tuloksissa&#46; Yleisiä muotoiluongelmia ovat välilyönnit, päivämäärät ja tietotyypit&#46; Muotoiluongelmien ratkaiseminen jää yleensä dataa käyttävien vastuulle&#46; Esimerkiksi päivämäärien ja lukujen esitystavat voivat vaihdella maittain&#46; 

- **Kaksoiskappaleet**: Toistuvat rivit voivat johtua vahingossa tehdystä tuontitoistosta, aidosti toistuvasta tapahtumasta tai yksi&#45;moneen&#45;liitoksesta&#46; Määritä, mitä yksi tietue tarkoittaa, ennen kuin poistat mitään&#46; Tarkista tunnisteet ja summat, jotta voit erottaa kaksoistietueet toistuvista arvoista&#46;

- **Puuttuva data**: Puuttuva data voi aiheuttaa epätarkkuuksia sekä heikkoja tai harhaisia tuloksia&#46; Joskus ongelman voi ratkaista lataamalla datan uudelleen, täyttämällä puuttuvat arvot laskennallisesti esimerkiksi Python&#45;koodilla tai yksinkertaisesti poistamalla arvon ja siihen liittyvän datan&#46; Data voi puuttua monista syistä, ja puuttuvien arvojen käsittelytapa voi riippua siitä, miksi ja miten ne alun perin puuttuivat&#46; 

## DataFrame&#45;tietojen tarkastelu
>
> **Oppimistavoite:** Tämän osion lopussa osaat etsiä yleistietoa pandas DataFrame &#45;olioihin tallennetusta datasta&#46;

Kun olet ladannut datasi pandasiin, se on todennäköisesti DataFrame&#45;oliossa(katso edellinen [oppitunti](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) yksityiskohtaisen yleiskatsauksen saamiseksi)&#46; Mutta jos DataFrame&#45;tietojoukossasi on 60 000 riviä ja 400 saraketta, mistä aloittaisit sen hahmottamisen, mitä olet käsittelemässä? Onneksi [pandas](https://pandas.pydata.org/) tarjoaa käteviä työkaluja DataFrame&#45;olion yleisten tietojen sekä ensimmäisten ja viimeisten rivien nopeaan tarkasteluun&#46;

Tämän toiminnallisuuden tutkimiseksi tuomme Pythonin scikit&#45;learn&#45;kirjaston ja käytämme tunnettua tietojoukkoa&#58; **Iris&#45;tietojoukkoa**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |verholehden pituus (cm)|verholehden leveys (cm)|terälehden pituus (cm)|terälehden leveys (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Aluksi `info()` &#45;metodia käytetään tulostamaan yhteenveto `DataFrame`&#45;olion sisällöstä&#46; Katsotaan, mitä tästä tietojoukosta löytyy&#58;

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

Tästä tiedämme, että *Iris&#45;* tietojoukossa on 150 havaintoa neljässä sarakkeessa, eikä tyhjiä arvoja ole&#46; Kaikki data on tallennettu 64&#45;bittisinä liukulukuina&#46;

- **DataFrame.head()**: Seuraavaksi tarkistamme `DataFrame`&#45;olion varsinaisen sisällön käyttämällä `head()` &#45;metodia&#46; Katsotaan, miltä `iris_df` muutamat ensimmäiset rivit näyttävät&#58;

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

- **DataFrame.tail()**: Vastaavasti tarkistamme `DataFrame`&#45;olion viimeiset rivit käyttämällä `tail()` &#45;metodia&#58;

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

> **Yhteenveto:** Jo pelkästään tarkastelemalla DataFrame&#45;olion metatietoja tai sen ensimmäisiä ja viimeisiä arvoja saat välittömästi käsityksen käsittelemäsi datan koosta, muodosta ja sisällöstä&#46;

## Puuttuvan datan käsittely
>
> **Oppimistavoite:** Tämän osion lopussa osaat korvata tai poistaa DataFrame&#45;olioiden tyhjät arvot&#46;

Monissa tietojoukoissa on puuttuvia arvoja&#46; Niiden käsittely voi vaikuttaa sekä analyysiisi että sen perusteella tehtäviin päätöksiin&#46;

Yksi jo näkemäsi puuttuvan arvon merkintätapa on `NaN`, eli Not a Number &#40;ei luku&#41;&#46; Se on erityinen liukulukuarvo, jota pandas käyttää usein puuttuvan numeerisen havainnon esittämiseen&#46;

Puuttuvan arvon merkintä riippuu tietotyypistä&#58; liukulukusarakkeissa käytetään yleensä arvoa `NaN`, datetime&#45;sarakkeissa arvoa `NaT`ja pandas&#45;tyyppien sallimissa tyhjäarvoissa arvoa `pd.NA`&#46; Pythonin `None` arvoa voi esiintyä myös object&#45;sarakkeissa, tai se voidaan muuntaa sarakkeen puuttuvan arvon merkinnäksi&#46; Käytä `isna()`/`notna()` sen sijaan, että vertaisit arvoja suoraan näihin merkintöihin, ja tarkista tietotyyppi ennen toiminnon valitsemista&#46;

Tutustu `NaN` &#45; ja `None` &#45;toimintoihin tämän oppitunnin [notebookissa](notebook.ipynb)&#46; Tarkoituksellinen `TypeError` esittelee NumPy&#45;olio&#45;taulukon, ei kaikkien pandas&#45;koosteiden toimintaa&#46;

- **Tyhjien arvojen tunnistaminen**: Pandasissa `pandas`&#45; ja `isnull()` &#45;metodit ovat ensisijaiset keinot tyhjän datan tunnistamiseen&#46; Molemmat palauttavat datastasi totuusarvomaskit&#46; Käytämme metodia `notnull()` arvojen `numpy` tarkistamiseen&#58; `NaN` Katso tulostetta tarkasti&#46; Nolla on kelvollinen luku, ei puuttuva arvo&#46; Myös tyhjä merkkijono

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

tulkitaan tässä läsnä olevaksi arvoksi&#46; Jos lähteessäsi tyhjä merkkijono tarkoittaa ”tuntematonta”, kirjaa tämä käytäntö ylös ja muunna tyhjä merkkijono erikseen puuttuvan arvon merkinnäksi ennen analysointia&#46; `''` Käännetään nyt asetelma ja käytetään näitä metodeja käytännönläheisemmin&#46; Voit käyttää totuusarvomaskia suoraan

&#45; tai ``Series`` indeksinä, mikä voi olla hyödyllistä, kun halutaan käsitellä erikseen puuttuvia ``DataFrame`` tai läsnä olevia (arvoja&#46;) Yhteenveto

> **Sekä**: &#45; että `isnull()` &#45;metodit tuottavat samanlaisia tuloksia, kun käytät niitä `notnull()` &#45;olioissa&#58; ne näyttävät tulokset ja niiden indeksit, mikä auttaa huomattavasti datan käsittelyssä&#46; `DataFrame`Puuttuvien arvojen poistaminen

- **pandas voi poistaa puuttuvia arvoja**: &#45;oliosta tai rivejä ja sarakkeita `Series` &#45;oliosta&#46; Pelkkä tietojoukon koko ei oikeuta poistamista&#58; selvitä ensin, miksi arvot puuttuvat ja voisiko poistaminen vääristää tuloksia&#46; Kokeillaan toimintoa palaamalla `DataFrame`Ennen kuin sijoitat tuloksen takaisin, `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

valitsee samat arvot kuin `example1.dropna()` &#46; Tuloksen sijoittaminen korvaa muuttujamme suodatetulla Series&#45;oliolla; jäljelle jäävät indeksimerkinnät ovat edelleen 0 ja 2&#46; `example1[example1.notnull()]`Koska

&#45;olioissa on kaksi ulottuvuutta, niiden datan poistamiseen on enemmän vaihtoehtoja&#46; `DataFrame`NaN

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
|2     |Huomasitko, että pandas muutti kaksi saraketta liukuluvuiksi, jotta ne pystyivät sisältämään|6.0|9  |

(&#45;arvoja? `NaN`Yksittäistä arvoa ei voi poistaa)

&#45;oliosta, joten on poistettava kokonaisia rivejä tai sarakkeita&#46; Tehtävästä riippuen saatat haluta tehdä jommankumman, ja siksi pandas tarjoaa vaihtoehtoja molempiin&#46; Koska datatieteessä sarakkeet edustavat yleensä muuttujia ja rivit havaintoja, rivejä poistetaan todennäköisemmin&#46; Metodin `DataFrame`oletusasetus on poistaa kaikki rivit, jotka sisältävät tyhjiä arvoja&#58; `dropna()` Tarvittaessa voit poistaa NA&#45;arvoja sarakkeista&#46; Käytä siihen

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

&#45;metodia&#58; `axis=1` Huomaa, että tällä tavoin voi menettää paljon dataa, jonka haluaisit säilyttää, erityisesti pienissä tietojoukoissa&#46; Entä jos haluat poistaa vain sellaiset rivit tai sarakkeet, joissa on useita tai jopa pelkästään tyhjiä arvoja? Määritä nämä asetukset

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

&#45;metodissa `dropna` &#45; ja `how` &#45;parametreilla&#46; `thresh` Oletusarvoisesti

&#46; Tarkista käytettävissä olevat vaihtoehdot metodilla `how='any'`&#46; Asetus `help(example2.dropna)` poistaa vain sellaiset rivit tai sarakkeet, joiden kaikki arvot puuttuvat&#46; Lisätään esimerkkiimme kokonaan tyhjä sarake&#58; `how='all'` NaN

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |&#45;parametri mahdollistaa tarkemman hallinnan&#58; asetat|

ei&#45;tyhjien `thresh` arvojen määrän, joka rivillä tai sarakkeella täytyy olla, jotta se säilytetään&#58; *Tässä ensimmäinen ja viimeinen rivi on poistettu, koska niissä on vain kaksi ei&#45;tyhjää arvoa&#46;* Here, the first and last row have been dropped, because they contain only two non&#45;null values&#46;

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Tässä ensimmäinen ja viimeinen rivi on poistettu, koska niissä on vain kaksi ei&#45;tyhjää arvoa&#46;

- **Puuttuvien arvojen täyttäminen**: Aineistostasi riippuen puuttuvat arvot voi joskus olla järkevämpää korvata kelvollisilla arvoilla kuin poistaa. Voit käyttää `isnull` tähän suoraan alkuperäiseen dataan, mutta se voi olla työlästä etenkin, jos täytettäviä arvoja on paljon. Koska tämä on datatieteessä hyvin yleinen tehtävä, pandas tarjoaa `fillna`, joka palauttaa kopion kohteesta `Series` tai `DataFrame` puuttuvat arvot korvattuasi haluamallasi arvolla. Luodaan vielä toinen esimerkki `Series` nähdäksemme, miten tämä toimii käytännössä.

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

Voit täyttää kaikki puuttuvat arvot yhdellä arvolla, kuten `0`:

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

Voit **täyttää eteenpäin** puuttuvat arvot eli käyttää viimeistä kelvollista arvoa puuttuvan arvon täyttämiseen:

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

Voit myös **täyttää taaksepäin** levittää seuraavan kelvollisen arvon taaksepäin puuttuvan arvon täyttämiseksi:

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

Jos kyseessä on `DataFrame`, voit määrittää `axis` akselin `example2` puuttuvien arvojen täyttämiseen. Käytetään

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Huomaa, että jos eteenpäin täytettävää edeltävää arvoa ei ole saatavilla, puuttuva arvo säilyy.

Tämä on tekninen havainnollistus, ei suositus kopioida arvoja toisiinsa liittymättömien sarakkeiden välillä. Puuttuvan lämpötilan täyttäminen viereisen väestösarakkeen arvolla olisi merkityksetöntä. Käytä eteenpäin täyttämistä vain, kun havaintojen järjestys ja merkitys perustelevat sen.

> **Keskeinen huomio:** Aineistojen puuttuvia arvoja voi käsitellä monella tavalla. Valitsemasi strategian (poistetaanko arvot, korvataanko ne tai miten ne korvataan) tulisi määräytyä kyseisen aineiston erityispiirteiden perusteella. Opit käsittelemään puuttuvia arvoja paremmin, mitä enemmän käsittelet aineistoja ja työskentelet niiden kanssa.

## Kaksoiskappaleiden poistaminen

> **Oppimistavoite:** Tämän osion lopuksi osaat tunnistaa ja poistaa DataFrame-kehysten kaksoiskappaleet.

Puuttuvien tietojen lisäksi kohtaat usein myös kaksoiskappaleita tosielämän aineistoissa. Onneksi `pandas` tarjoaa helpon tavan havaita ja poistaa kaksoiskappaleita.

- **Kaksoiskappaleiden tunnistaminen: `duplicated`**: Kaksoiskappaleet on helppo tunnistaa pandas-kirjaston `duplicated` menetelmällä, joka palauttaa totuusarvomaskin ja ilmaisee, onko DataFrame-kehyksen arvo `DataFrame` aiemman arvon kaksoiskappale. Luodaan vielä toinen esimerkki `DataFrame` nähdäksemme, miten tämä toimii käytännössä.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |kirjaimet|numerot|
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

- **Kaksoiskappaleiden poistaminen: `drop_duplicates`:** palauttaa yksinkertaisesti kopion datasta, jossa kaikki `duplicated` arvot ovat `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Molemmat menetelmät `duplicated` ja `drop_duplicates` huomioivat oletusarvoisesti kaikki sarakkeet, mutta voit määrittää niiden tarkastelevan vain osaa `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Keskeinen huomio:** Tutki kaksoiskappaleina näyttävät tietueet ennen niiden poistamista. Toistuvat tapahtumat, mittaukset tai yhteiset nimet voivat olla täysin kelvollisia. Määritä tietueen avain ja tarkista vaikutus summiin; dokumentoi poistamasi rivit.


## 🚀 Haaste

Kaikki käsitellyt materiaalit ovat saatavilla muodossa [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Lisäksi kunkin osion jälkeen on tehtäviä, joita kannattaa kokeilla!

## [Luennon jälkeinen tietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Kertaus ja itsenäinen opiskelu

Analyysia ja mallintamista varten datan valmisteluun ja käsittelyyn on monia tapoja, ja datan puhdistaminen on tärkeä, käytännönläheistä tekemistä vaativa vaihe. Tutustu tekniikoihin, joita tällä oppitunnilla ei käsitelty, kokeilemalla näitä Kaggle-haasteita.

- [Datan puhdistushaaste: päivämäärien jäsentäminen](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Datan puhdistushaaste: skaalauksen ja normalisoinnin](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Tehtävä

[Lomakkeesta saatavan datan arviointi](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->