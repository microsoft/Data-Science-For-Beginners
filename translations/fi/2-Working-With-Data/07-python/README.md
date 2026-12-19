# Työskentely datan kanssa: Python ja Pandas-kirjasto

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fi/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Työskentely Pythonin kanssa - _Sketchnote by [@nitya](https://twitter.com/nitya)_                 |

[![Esittelyvideo](../../../../translated_images/fi/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Vaikka tietokannat tarjoavat erittäin tehokkaita tapoja tallentaa dataa ja kysellä sitä kyselykielten avulla, joustavin tapa datan käsittelyyn on kirjoittaa oma ohjelma datan käsittelemiseksi. Monissa tapauksissa tietokantakysely olisi tehokkaampi tapa. Kuitenkin joissain tapauksissa, kun tarvitaan monimutkaisempaa datan käsittelyä, sitä ei voi tehdä helposti SQL:llä.
Datan käsittely voidaan ohjelmoida millä tahansa ohjelmointikielellä, mutta tietyt kielet ovat korkeamman tason datan käsittelyn näkökulmasta. Data-analyytikot suosivat yleensä jotakin seuraavista kielistä:

* **[Python](https://www.python.org/)**, yleiskäyttöinen ohjelmointikieli, jota pidetään usein yhtenä parhaista vaihtoehdoista aloittelijoille sen yksinkertaisuuden vuoksi. Pythonissa on paljon lisäkirjastoja, joiden avulla voit ratkaista monia käytännön ongelmia, kuten purkaa tietoja ZIP-arkistosta tai muuntaa kuvan harmaasävyiseksi. Data-analytiikan lisäksi Pythonia käytetään usein myös verkkokehitykseen. 
* **[R](https://www.r-project.org/)** on tilastolliseen laskentaan ja grafiikkaan suunniteltu ohjelmointikieli ja ympäristö. Sen CRAN-pakettivarasto tarjoaa monia analyysityökaluja.
* **[Julia](https://julialang.org/)** on yleiskäyttöinen kieli, joka on suunniteltu suorituskykyiseen numeeriseen laskentaan. Suorituskyky riippuu toteutuksesta ja työkuormasta, ei pelkästään kielestä.

Tässä oppitunnissa keskitymme Pythonin käyttöön yksinkertaisessa datan käsittelyssä. Oletamme perustason tutustumisen kieleen. Jos haluat syvällisemmän Pythonin katsauksen, voit tutustua johonkin seuraavista resursseista:

* [Opiskele Pythonia hauskasti Turtle Graphicsin ja fraktaalien avulla](https://github.com/shwars/pycourse) - GitHub-pohjainen pikaopas Python-ohjelmointiin
* [Ota ensimmäiset askeleesi Pythonin kanssa](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Oppimispolku Microsoft Learnissa

Data voi olla monessa muodossa. Tässä oppitunnissa käsittelemme kolmea datan muotoa - **taulukkodata**, **teksti** ja **kuvat**.

Keskitymme muutamiin esimerkkeihin datan käsittelystä sen sijaan, että antaisimme täydellisen yleiskatsauksen kaikista aiheeseen liittyvistä kirjastoista. Tämä antaa sinulle pääidean siitä, mitä on mahdollista tehdä, ja auttaa sinua ymmärtämään, mistä löydät ratkaisumat ongelmiisi, kun sitä tarvitset.

> **Yleisin hyödyllinen neuvoni**. Kun sinun täytyy suorittaa jokin tietty operaatio datalle, jota et osaa tehdä, yritä etsiä ratkaisu internetistä. [Stackoverflow](https://stackoverflow.com/) sisältää yleensä paljon hyödyllisiä Python-koodiesimerkkejä moniin tyypillisiin tehtäviin.



## [Ennakkotehtävä](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Oppimistavoitteet ja esitiedot

Kohdistat Series-sarjoja indeksin mukaan, suodatat ja ryhmittelet DataFrameja, käsittelet aikaperusteisia lukumääriä ja poimit yksinkertaisia termien yhteisesiintymiä. Pythonin perusteet ja juurihakemiston requirements-tiedosto ovat edellytyksiä. Suorita notebookit tämän oppitunnin hakemistosta; käytä paikallisia historiallisia/synteettisiä syötteitä ennen kuin kokeilet valinnaista ulkoista dataa.

## Taulukkodata ja DataFrame

Olet jo tavannut taulukkodataa puhuttaessa relaatiotietokannoista. Kun sinulla on paljon dataa ja se on monissa eri linkitetyissä tauluissa, SQL:n käyttäminen on ehdottomasti järkevää. Kuitenkin on monia tapauksia, joissa meillä on joukko dataa taulukkona ja tarvitsemme jonkinlaista **ymmärrystä** tai **näkemyksiä** tästä datasta, kuten jakaumaa, arvojen välistä korrelaatiota, jne. Data-analyysissä on usein tarpeen tehdä alkuperäiselle datalle muutoksia, joita seuraa visualisointi. Molemmat vaiheet voidaan helposti tehdä Pythonilla.

Pythonissa on kaksi eniten käytettyä kirjastoa, jotka auttavat käsittelemään taulukkodataa:

* **[Pandas](https://pandas.pydata.org/)** antaa sinun käsitellä niin kutsuttuja **Dataframeja**, jotka ovat analoogisia relaatiotietokannan tauluille. Voit käyttää nimettyjä sarakkeita ja suorittaa erilaisia operaatioita riveillä, sarakkeilla ja dataframella yleisesti.
* **[Numpy](https://numpy.org/)** on kirjasto **tensoreiden**, eli moniulotteisten **taulukoiden** käsittelyyn. Taulukolla on samantyyppisiä arvoja, ja se on yksinkertaisempi kuin dataframe, mutta tarjoaa enemmän matemaattisia operaatioita ja luo vähemmän ylikuormitusta.

On myös pari muuta kirjastoa, jotka sinun kannattaa tuntea:

* **[Matplotlib](https://matplotlib.org/)** on kirjasto datan visualisointiin ja kuvaajien piirtämiseen
* **[SciPy](https://www.scipy.org/)** on kirjasto, jossa on lisätieteellisiä funktioita. Olemme törmänneet tähän kirjastoon jo puhuttaessa todennäköisyydestä ja tilastotieteestä

Tässä on koodinpätkä, jonka tyypillisesti käytät näiden kirjastojen tuomiseksi Python-ohjelman alkuun:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas-kirjasto perustuu muutamaan peruskäsitteeseen.

### Series

**Series** on arvojono, joka on samanlainen kuin lista tai numpy-taulukko. Tärkein ero on, että series sisältää myös **indeksin**, ja kun operoimme serieseillä (esim. lisäämme niitä), indeksi otetaan huomioon. Indeksi voi olla yksinkertainen kokonaislukurivi (tämä on oletuksena kun tehdään series listasta tai taulukosta), tai se voi olla monimutkaisempi rakenne, kuten aikaväli.

> **Huom**: On olemassa johdantokoodia Pandasista mukana tulevassa muistikirjassa [`notebook.ipynb`](notebook.ipynb). Tässä esittelemme vain joitain esimerkkejä, mutta olet tervetullut tutustumaan koko muistikirjaan.

Otetaan esimerkki: haluamme analysoida jäätelökauppamme myyntiä. Luodaan sarja myyntilukuja (päivittäinen myytyjen tuotteiden määrä) jollekin aikajaksolle:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Aikasarjakuva](../../../../translated_images/fi/timeseries-1.80de678ab1cf727e.webp)

Oletetaan, että joka viikko järjestämme kaveriporukalle juhlat, ja otamme ylimääräiset 10 pakettia jäätelöä juhlia varten. Voimme luoda toisen seriesin, jonka indeksi on viikko, näyttämään tämän:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Kun lisäämme kaksi seriesiä yhteen, saamme kokonaismäärän:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Aikasarjakuva](../../../../translated_images/fi/timeseries-2.aae51d575c55181c.webp)

> **Huomaa** että `items_sold + additional_items` tuottaisi `NaN` (*ei-luku*) päivinä, joilta `additional_items`. pandas kohdistaa kaksi Series-oliota päivämäärätunnisteiden perusteella. Tässä `fill_value=0` on sopiva, koska viikoittaisen merkinnän puuttuminen tarkoittaa nollaa ylimääräistä pakkausta, ei tuntematonta myyntimäärää.

Aikasarjojen kanssa voimme myös **uudelleenotantaa (resample)** seriesia eri aikaväleillä. Esimerkiksi, jos haluamme laskea kuukausittaiset keskimääräiset myyntimäärät, voimme käyttää seuraavaa koodia:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Kuukausittaiset aikasarjan keskiarvot](../../../../translated_images/fi/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

DataFrame on pohjimmiltaan useiden samankaltaisten indeksoitujen seriesien kokoelma. Voimme yhdistää useita serieseitä yhdeksi DataFrameksi:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Tämä luo vaakasuoran taulukon, joka näyttää tältä:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

Voimme myös käyttää Serieseitä sarakkeina, ja nimetä sarakkeet sanakirjan avulla:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Tämä antaa meille taulukon, joka näyttää tältä:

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

**Huomaa**, että voimme myös saada tämän taulukon muodon kääntämällä edellisen taulukon, esimerkiksi kirjoittamalla

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Tästä `.T` tarkoittaa DataFramen transponointia, eli rivien ja sarakkeiden vaihtamista, ja `rename` operaatiolla voimme nimetä sarakkeet uudelleen vastaamaan edellistä esimerkkiä.

Tässä muutamia tärkeimpiä operaatioita, joita voimme tehdä DataFrameillä:

**Sarakkeiden valinta**. Voimme valita yksittäisen sarakkeen kirjoittamalla `df['A']` - tämä operaatio palauttaa Seriesin. Voimme myös valita osan sarakkeista toiseksi DataFrameksi kirjoittamalla `df[['B','A']]` - tämä palauttaa toisen DataFramen.

**Suodattaminen** vain tiettyjen rivien perusteella kriteerillä. Esimerkiksi, jos haluamme jättää vain ne rivit, joiden sarakkeen `A` arvo on suurempi kuin 5, voimme kirjoittaa `df[df['A']>5]`.

> **Huom**: Suodatus toimii seuraavasti. Lauseke `df['A']<5` palauttaa boole-tyyppisen seriesin, joka ilmaisee onko ehto `True` vai `False` kullekin alkuperäisen seriesin `df['A']` alkiolle. Kun tätä boole-seriesiä käytetään indeksinä, se palauttaa DataFramesta niiden rivien osajoukon, joille ehto on tosi. Siksi ei ole mahdollista käyttää mielivaltaista Pythonin boolean lauseketta, esimerkiksi `df[df['A']>5 and df['A']<7]` olisi virheellinen. Sen sijaan pitää käyttää erityistä `&` operaatiota boolean-seriesien välillä, kirjoittaen `df[(df['A']>5) & (df['A']<7)]` (*sulkeet ovat tärkeitä tässä*).

**Uusien laskettavien sarakkeiden luominen**. Voimme helposti luoda uusia laskettavia sarakkeita DataFrameemme intuitiivisella lausekkeella kuten:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Tämä esimerkki laskee sarakkeen A poikkeaman sen keskiarvosta. Käytännössä laskemme seriesin ja asetamme sen vasemmalle puolelle, jolloin syntyy uusi sarake. Tämän vuoksi emme voi käyttää operaatioita, jotka eivät ole yhteensopivia seriesin kanssa, esimerkiksi alla oleva koodi on väärin:

```python
# Väärä koodi -> df['ADescr'] = "Low" jos df['A'] < 5 muuten "Hi"
df['LenB'] = len(df['B']) # <- Väärä tulos
``` 

Viimeinen esimerkki, vaikka syntaksillisesti oikea, antaa väärän tuloksen, koska se asettaa sarakkeen B pituuden arvoon kaikille riveille, eikä yksittäisten alkioiden pituuksiin kuten tarkoitimme.

Jos tarvitsemme monimutkaisempia laskutoimituksia, voimme käyttää `apply` funktiota. Viimeinen esimerkki voidaan kirjoittaa näin:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# tai
df['LenB'] = df['B'].apply(len)
```

Operaatioiden jälkeen päädymme seuraavaan DataFrameen:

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

**Rivien valinta numeroiden perusteella** onnistuu käyttämällä `iloc`-rakennetta. Esimerkiksi, valitaksemme ensimmäiset 5 riviä DataFramesta:

```python
df.iloc[:5]
```

**Ryhmittely** on yleinen tapa saada vastaava tulos kuin Excelin *pivot-taulukot*. Oletetaan, että haluamme laskea sarakkeen `A` keskiarvon kullekin arvolle sarakkeessa `LenB`. Silloin voimme ryhmitellä DataFramen `LenB` mukaan ja kutsua `mean`-funktiota:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Jos tarvitsemme sekä keskiarvon että ryhmän jäsenten lukumäärän, voimme käyttää monimutkaisempaa `aggregate`-funktiota:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Tämä antaa seuraavan taulukon:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Datan hankinta

Olemme nähneet, miten Series- ja DataFrame-objekteja muodostetaan Python-objekteista. Dataa voi tuoda myös CSV-tiedostosta. Lataa tähän oppituntihakemistoon sisältyvä hunajadatasetti suorittamalla:

```python
df = pd.read_csv('../../data/honey.csv')
```

Näemme lisää esimerkkejä datan lataamisesta, mukaan lukien datan hakeminen ulkoisilta verkkosivuilta, kohdassa "Haaste"


### Tulostaminen ja Visualisointi

Data scientistin täytyy usein tutkia dataa, joten on tärkeää pystyä visualisoimaan sitä. Kun DataFrame on suuri, monesti haluamme vain varmistaa, että teemme kaiken oikein tulostamalla muutaman ensimmäisen rivin. Tämä onnistuu kutsumalla `df.head()`. Jos ajat sen Jupyter Notebookissa, DataFrame tulostuu siistissä taulukkomuodossa.

Olemme myös nähneet `plot`-funktion käytön joidenkin sarakkeiden visualisoimiseen. Vaikka `plot` on monissa tehtävissä erittäin hyödyllinen ja tukee monia erilaisia kaaviotyyppejä parametrilla `kind=`, voit aina käyttää raakaa `matplotlib`-kirjastoa monimutkaisempien asioiden piirtämiseen. Käsittelemme datan visualisointia tarkemmin erillisissä kurssin osioissa.

Tämä yleiskatsaus kattaa Pandasin tärkeimmät käsitteet, mutta kirjasto on hyvin laaja, eikä rajaa sille, mitä voit tehdä, ole! Sovelletaanpa nyt tätä tietoa ratkomaan konkreettinen ongelma.

## 🚀 Haaste 1: COVID-leviämisen analysointi

Tutki ensin **historiallisesti ilmoitettuja COVID-19-tapauksia**, käyttäen mukana toimitettua Johns Hopkins CSSE -aineistokopiota, joka kattaa **22. tammikuuta–15. kesäkuuta 2020**. Ylävirran [repositorio](https://github.com/CSSEGISandData/COVID-19) lopetti päivittäiset päivitykset 10. maaliskuuta 2023. Nämä ovat ilmoitettuja lukumääriä, eivät kaikkia tartuntoja tai ajantasaista seurantaa. Muistikirja tulostaa aikavälinsä ja lukee paikallisen väestöhakemiston, joten oletusanalyysi toimii ilman verkkoyhteyttä.

Koska haluamme näyttää, miten dataa käsitellään, kutsumme sinut avaamaan [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) ja lukemaan sen alusta loppuun. Voit myös suorittaa soluja ja tehdä joitakin haasteita, jotka olemme jättäneet sinulle lopuksi.

![COVID Spread](../../../../translated_images/fi/covidspread.f3d131c4f1d260ab.webp)

> Jos et tiedä, miten koodi ajetaan Jupyter Notebookissa, tutustu [tähän artikkeliin](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Työskentely strukturoimattoman datan kanssa

Vaikka data tulee hyvin usein taulukkomuodossa, joissakin tapauksissa meidän täytyy käsitellä vähemmän strukturoitua dataa, kuten tekstiä tai kuvia. Tässä tapauksessa voidaksemme soveltaa yllä näkemäämme datankäsittelyä, meidän täytyy jotenkin **uoria** strukturoitua dataa. Tässä muutama esimerkki:

* Avainsanojen poimiminen tekstistä ja sen tarkasteleminen, kuinka usein niitä esiintyy
* Neuroverkkojen käyttäminen kuvassa olevia kohteita koskevien tietojen poimimiseen
* Kuvan mittojen tai kohteiden tunnisteiden poimiminen samalla, kun tarkistetaan käyttöoikeudet ja epävarmuus

## 🚀 Haaste 2: COVID-tutkimuspapereiden analysointi

Harjoittele tekstinkäsittelyä kahdeksalla **keksityllä tiivistelmällä** jotka on upotettu muistikirjaan. Tämä pieni, tietovaraston lisenssin alainen testiaineisto tekee oletusharjoituksesta toistettavan ilman suurta latausta. Se ei ole todellinen biolääketieteellinen korpus, eikä sen perusteella voi antaa hoitosuosituksia.

Valinnaisessa todellisen datan polussa käytetään historiallista [CORD-19-aineistoa](https://github.com/allenai/cord19). Sen viimeinen julkaisu oli **2. kesäkuuta 2022**, , jolloin ylläpitäjien mukaan aineistossa oli yli miljoona indeksoitua artikkelia. Hanki `metadata.csv` virallisista julkaisuohjeista tai Kagglesta (rekisteröityminen voi olla tarpeen), tarkista aineisto ja yksittäisten artikkelien lisenssit sekä määritä `CORD19_METADATA` paikallisen CSV-tiedoston poluksi. Kirjaa lähteen URL-osoite, julkaisupäivä, tavukoko ja SHA-256-tiiviste. Viimeisen täydellisen arkiston kooksi ilmoitetaan **18,7 Gt**; älä lataa kokotekstejä pelkästään metatietojen saamiseksi. Ulkoista latausta ei tehdä automaattisesti.

Molemmat polut edellyttävät `abstract` ja `publish_time` sarakkeita. Puuttuvat tiivistelmät tulkitaan tyhjiksi teksteiksi; jäsentymättömistä päivämääristä ilmoitetaan, ja ne jätetään pois päivämääräperusteisista analyyseistä, mutta ei kaikista termilaskennoista. Muistikirja laskee kokonaisten sanojen maininnat ja tuottaa **11 × 7:n epänegatiivisen yhteisesiintymämatriisin**. Yhteismaininta ei ole näyttöä siitä, että lääke hoitaa sairautta; kieltomuodot, julkaisuharha ja julkaisumäärien muuttuminen ovat merkityksellisiä. Tammikuun lukemia ei poisteta kuvaajien silottamiseksi.

Avaa [`notebook-papers.ipynb`](notebook-papers.ipynb) ja lue se kokonaan. Voit myös suorittaa soluja ja tehdä joitakin haasteita, jotka olemme jättäneet sinulle lopuksi.

![Covid Medical Treatment](../../../../translated_images/fi/covidtreat.b2ba59f57ca45fbc.webp)

## Kuvadatan käsittely

Viime aikoina on kehitetty hyvin tehokkaita tekoälymalleja, jotka antavat meille ymmärrystä kuvista. Monia tehtäviä voidaan ratkaista valmiiksi koulutetuilla neuroverkoilla tai pilvipalveluilla. Esimerkkejä ovat:

* **Kuvan luokittelu** määrittää kuvalle ennalta määritetyn luokan.
* **Kohteiden tunnistus** paikantaa kohteet ja ennustaa niiden luokat.
* **Kasvojen havaitseminen** paikantaa kasvot; se eroaa henkilön tunnistamisesta eikä määritä henkilön tunnetilaa, sukupuoli-identiteettiä tai ikää.

Nämä ovat valinnaisia käsitteitä, eivät edellytys pilvipalvelun käyttöönotolle. [AI for Beginners -kurssin konenäköä käsittelevät oppitunnit](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) tarjoavat täydentävän käsitteellisen opintopolun. Tämä kurssi säilyttää klassisen datatieteen ja Azure Machine Learningin myöhempiä pilviharjoituksia varten.

**Palvelua koskeva huomautus (tarkistettu joulukuussa 2026):** Face API:n [attribuutteja koskeva dokumentaatio](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) kertoo, että tunne- ja sukupuoliominaisuudet on poistettu käytöstä ja ikään liittyviä ominaisuuksia on rajoitettu. Älä noudata vanhempia työpajoja, joissa luvataan rajoittamatonta päättelyä. Tarkista [nykyinen yleiskatsaus](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) ja [rajoitetun pääsyn käytäntö](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) ennen biometrisen palvelun harkitsemista. Tunnistusominaisuuksiin liittyy kelpoisuus- ja hyväksyntävaatimuksia. Hanki asianmukainen suostumus, minimoi tietojen säilytysaika äläkä päättele ihmisten sisäisiä tunnetiloja ulkonäön perusteella.

## Yhteenveto

Olipa sinulla jo strukturoitua tai strukturoimatonta dataa, Pythonin avulla voit suorittaa kaikki datankäsittelyyn ja ymmärtämiseen liittyvät vaiheet. Se on luultavasti joustavin tapa datankäsittelyyn, ja siksi suurin osa data scientistien käyttää Pythonia ensisijaisena työkalunaan. Pythonin opetteleminen perusteellisesti on hyvä idea, jos olet tosissasi data science -matkallasi!

## [Luentojälkeinen tietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Kertaus & Itsestä oppiminen

**Kirjat**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Verkkoresurssit**

* Virallinen [10 minuuttia Pandasiin](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) opas
* [Pandas-visualisoinnin dokumentaatio](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [Koneoppimista aloittelijoille: datan valmistelu regressiota varten](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) yhdistää nämä taulukot ja kuvaajat klassiseen ennustamiseen; se on täydentävää materiaalia, ei tämän oppitunnin korvike.

### Asennus ja viitetulokset

Käytä juurihakemiston [asennusopasta](../../INSTALLATION.md) ja vaatimuksia, ja suorita sitten Python-muistikirjoja tästä oppituntihakemistosta. Mikään muistikirja ei asenna paketteja. Perusryhmittelyesimerkissä valitaan numeeriset `A` ja `DivA` sarakkeet nimenomaisesti; ryhmien lukumäärien summa on yhdeksän. `ME` on kuukauden lopun uudelleennäytteistystaajuus. COVID- ja synteettisten artikkelien polut eivät vaadi verkkoyhteyttä.

Valinnainen [R-muistikirja](R/notebook.ipynb) käyttää R-ydintä ja `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, ja `repr` paketteja. Suorita se hakemistosta `R`; siinä käytetään generoituja tietoja, eikä sitä validoida Python-ajossa. Asenna R-riippuvuudet muistikirjan ulkopuolella R-ympäristösi ohjeiden mukaisesti.

Kun `Rscript` ja nämä kuusi pakettia ovat jo saatavilla, suorita asennukseton validointitarkistus repositorion juuresta:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Suoritusohjelma käyttää vain Pythonin vakiokirjastoa kaikkien R-koodisolujen poimimiseen muuttumattomina ja käynnistää `Rscript --vanilla` tämän muistikirjan `R` hakemistoa työhakemistona. Se tarkistaa karkausvuosien päivämäärät, 52 sunnuntailisäystä, puuttuvien arvojen käsittelyn, kuukausikeskiarvot ja ryhmäkeskiarvot/lukumäärät sekä viisi yksisivuista PDF-kuvaajaa. Näkyvät ggplot-lausekkeet tulostetaan erikseen muistikirjan näyttötapaa vastaavasti. Ohjelma ei täytä harjoituksia, asenna paketteja eikä muokkaa muistikirjaa.

Artefaktit tallennetaan yksilölliseen alihakemistoon sijainnissa `2-Working-With-Data/tests/artifacts`; käytä `--output-dir <directory>` Jos R tai tarvittavat paketit puuttuvat, raportoidaan **BLOCKED** ja palautetaan nollasta poikkeava tilakoodi; kyse ei ole hyväksytystä tuloksesta. Suoritukselle on asetettu 180 sekunnin aikakatkaisu. Rakennetestit voidaan suorittaa ilman R:ää komennolla `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, mutta ne **eivät** osoita, että R-esimerkit suoritetaan.

**Pythonin oppiminen**

* [Opi Pythonia hauskalla tavalla Turtle Graphicsin ja Fraktaalien avulla](https://github.com/shwars/pycourse)
* [Ota ensiaskeleet Pythonissa](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Opintopolku Microsoft Learnissä (http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Tehtävä

[Suorita tarkempi datatutkimus yllä oleviin haasteisiin](assignment.md)

## Tekijänoikeudet

Tämä oppitunti on kirjoitettu ♥️ kirjoittanut [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->