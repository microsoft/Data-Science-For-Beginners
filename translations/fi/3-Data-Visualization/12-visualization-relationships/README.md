# Suhteiden visualisointi: kaikki hunajasta 🍯

|![ Sketchnoten tekijä [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fi/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Suhteiden visualisointi – _Sketchnoten tekijä [@nitya](https://twitter.com/nitya)_ |

Jatketaan luontoaiheisia esimerkkejä tutkimalla hunajantuotannon, pesäkkeiden määrän, sadon ja hinnan välisiä suhteita käyttämällä aineistoa, joka on johdettu lähteestä [Yhdysvaltain maatalousministeriö](https://www.nass.usda.gov/About_NASS/index.php). Rivit kuvaavat osavaltioita ja vuosia, eivät hunajalajikkeita.

Tämä historiallinen aineisto sisältää 626 havaintoa 44 Yhdysvaltain osavaltiosta vuosilta 1998–2012; jokainen rivi koskee yhtä raportoinutta osavaltiota/vuotta. Kattavuus vaihtelee vuosittain. Hinnat ovat nimellisiä Yhdysvaltain dollareita paunaa kohti (eikä niitä ole korjattu inflaation mukaan); tuotanto ilmoitetaan paunoina ja sato paunoina pesäkettä kohti. Havainnot voivat osoittaa yhteyksiä, mutta niiden avulla ei voida selvittää, mikä aiheutti muutoksia mehiläisten terveydessä, eikä kuvata nykytilannetta.

Voit selvittää, miten tuotanto ja hinta vaihtelevat osavaltion sisällä, tai verrata pesäkekohtaista satoa osavaltioiden välillä. Ajanjakso osuu yhteen raporttien kanssa, jotka koskevat ilmiötä nimeltä [yhdyskuntien romahtamishäiriö](https://npic.orst.edu/envir/ccd.html), mutta tämä aineisto ei sisällä suoria mittauksia kyseisestä häiriöstä, sairauksista tai yksittäisten mehiläisten terveydestä.

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Tässä oppitunnissa voit käyttää Seabornia, jota olet käyttänyt aiemminkin, hyvänä kirjastona muuttujien välisten suhteiden visualisointiin. Erityisen kiinnostava on Seabornin `relplot` funktio, jonka avulla hajontakaaviot ja viivakaaviot voivat visualisoida nopeasti ”[tilastollisia suhteita](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)”, joiden avulla datatieteilijä voi ymmärtää paremmin, miten muuttujat liittyvät toisiinsa.

## Hajontakaaviot

Käytä hajontakaaviota näyttääksesi, miten hunajan hinta on kehittynyt osavaltioittain vuodesta toiseen. Seaborn ryhmittelee osavaltioiden tiedot kätevästi käyttämällä `relplot`-parametria ja näyttää sekä luokittelu- että numeeristen tietojen datapisteet. 

Aloitetaan tuomalla aineisto ja Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Huomaat, että hunaja-aineistossa on useita kiinnostavia sarakkeita, kuten vuosi ja hinta paunaa kohti. Tutkitaan näitä tietoja osavaltioittain ryhmiteltyinä:

| osavaltio | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Luo yksinkertainen hajontakaavio, joka näyttää hunajan paunakohtaisen hinnan ja sen alkuperäisen Yhdysvaltain osavaltion välisen suhteen. Aseta `y` akselin korkeus niin, että kaikki osavaltiot mahtuvat siihen:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![hajontakaavio 1](../../../../translated_images/fi/scatter1.5e1aa5fd6706c5d1.webp)

Näytä samat tiedot nyt hunajanvärisellä värimaailmalla, jotta hinnan kehitys vuosien mittaan näkyy. Voit tehdä tämän lisäämällä muutosta vuosi vuodelta näyttävän ”hue”-parametrin:

> ✅ Valitse järjestetyille arvoille, kuten vuosille, peräkkäinen väripaletti, jossa sävy etenee selkeästi vaaleasta tummaan. Katso [Seabornin väripalettiopas](https://seaborn.pydata.org/tutorial/color_palettes.html). Säilytä selite ja taulukkomuotoinen vaihtoehto; väri yksinään ei ole kaikkien lukijoiden saavutettavissa.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![hajontakaavio 2](../../../../translated_images/fi/scatter2.c0041a58621ca702.webp)

Tarkista osavaltion todelliset arvot sen sijaan, että luottaisit vain väreihin. Arizonan nimellinen hinta on jakson lopussa korkeampi kuin alussa, mutta se ei nouse joka vuosi:

| osavaltio | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Vuoden voi esittää myös pisteen koolla värin sijasta. Suuremmat pisteet tarkoittavat myöhempiä vuosia, eivät korkeampia hintoja; vaaka-akselin sijainti näyttää edelleen hinnan. Kokoselite auttaa lukijoita erottamaan nämä kaksi esitystapaa:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Näet, kuinka pisteiden koko kasvaa vähitellen.

![hajontakaavio 3](../../../../translated_images/fi/scatter3.3c160a3d1dcb36b3.webp)

Voisivatko tuotannon muutokset auttaa selittämään hintakuvioita? Tämä on tutkittava kysymys, ei johtopäätös. Pelkkien näiden tietojen perusteella ei voida erottaa toisistaan tarjonnan, kysynnän, inflaation, raportointimuutosten tai ympäristövaikutusten merkitystä. Aloita vertailemalla vuosittaisia yhteenvetoja.

## Viivakaaviot

Kysymys: Nouseeko hunajan paunakohtainen hinta selvästi vuodesta toiseen? Sen voi selvittää helpoimmin luomalla yhden viivakaavion:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Osavaltioiden keskihinta nousee yleisesti koko ajanjaksolla, mutta ei joka vuosi. Esimerkiksi se nousee noin arvoista $1.37/paunaa kohti vuonna 2002 arvoihin $1.49/paunaa kohti vuonna 2003 ja laskee sitten arvoon $1.28/paunaa kohti vuonna 2004. Myös raportoivien osavaltioiden määrä muuttuu vuoden 2004 44:stä 41:een.

![viivakaavio 1](../../../../translated_images/fi/line1.f36eb465229a3b1f.webp)

✅ Kokoamme tiedot ennen kuvaajan piirtämistä: `mean_price` on raportoivien osavaltioiden hintojen painottamaton keskiarvo, ei tuotannolla painotettu kansallinen hinta. `totalprod` ja `numcol` ovat raportoivien osavaltioiden summia. `yieldpercol` on kokonaistuotanto jaettuna pesäkkeiden kokonaismäärällä (pesäkkeillä painotettu sato). `estimator=None, errorbar=None` estää toisen aggregoinnin tai bootstrap-luottamusvälin lisäämisen. Osavaltioiden keskiarvon ympärillä oleva väli ei kuvaisi kansalliseen kokonaismäärään liittyvää epävarmuutta. Katso [Seabornin relaatio-opas](https://seaborn.pydata.org/tutorial/relational.html).

Kasvoiko vai vähenikö raportoivien osavaltioiden hunajantuotanto vuosien 2002 ja 2003 välillä? Vertaa vuosisummia:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![viivakaavio 2](../../../../translated_images/fi/line2.a5b3493dc01058af.webp)

Tuotanto kasvoi 171 265 000 paunasta vuonna 2002 181 372 000 paunaan vuonna 2003, ja molempina vuosina raportoivia osavaltioita oli 44. Sekä tuotanto että osavaltioiden keskihinta nousivat tuona aikana; yksinkertainen selitys ”pienempi tuotanto tarkoittaa korkeampaa hintaa” ei kuvaa tätä vertailua.

Tämä vertailu ei selvitä hinnanmuutoksen syytä. Tarkastele seuraavaksi osavaltiotason havaintoja nähdäksesi, mitä vuosisummat peittävät.

## Fasettiruudukot

Fasettiruudukko **fasettiruudukko** toistaa saman kaavion havaintoryhmien erillisissä paneeleissa. Tässä kukin paneeli näyttää yhden vuoden samoilla akselimuuttujilla ja mittakaavoilla, mikä helpottaa vertailua. Viisitoista vuosipaneelia on jo paljon: vältä jakamista sekä osavaltion että vuoden mukaan, elleivät lukijat silti pysty seuraamaan tulosta.

Luo fasettiruudukko jatkamalla kirjaston `relplot` käyttöä, kuten [Seabornin dokumentaatiossa suositellaan](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Jokainen piste on osavaltion/vuoden havainto. Älä yhdistä eri osavaltioita viivalla: niillä ei ole tämän akselin suhteen luontaista järjestystä. Vertaa satoa ja pesäkkeiden määrää kunkin vuoden aikana ja sijoita kolme fasettia kullekin riville:

![fasettiruudukko](../../../../translated_images/fi/facet.6a34851dcd540050.webp)

Etsi osavaltioita, joissa pesäkkeiden määrä tai sato on poikkeuksellisen suuri, ja tarkista kiinnostavat pisteet taulukosta. Samannäköiset paneelit eivät todista, etteivät olosuhteet olisi muuttuneet.

## Kaksiakseliset viivakaaviot

Kaksiakselinen viivakaavio **kaksiakselinen viivakaavio** käyttää yhteistä vaaka-akselia, mutta antaa kummallekin aikasarjalle oman pystysuuntaisen asteikon. Matplotlibin [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) avulla voit verrata pesäkkeiden kokonaismäärää ja pesäkekohtaista satoa, joiden yksiköt ovat erilaiset. Lue kumpikin viiva sen oman nimetyn akselin mukaan:

```python
fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(data=annual, x='year', y='numcol', ax=ax, estimator=None, errorbar=None,
             label='Reporting-state colonies', legend=False)
ax.set(xlabel='Year', ylabel='Total colonies', title='Honey production, 1998–2012')

ax2 = ax.twinx()
sns.lineplot(data=annual, x='year', y='yieldpercol', ax=ax2, color='r',
             estimator=None, errorbar=None, label='Colony-weighted yield', legend=False)
ax2.set_ylabel('Yield per colony (lb)')
ax.figure.legend();
```

![päällekkäiset kuvaajat](../../../../translated_images/fi/dual-line.a4c28ce659603fab.webp)

Kaksiakselisten kaavioiden asteikot valitaan toisistaan riippumatta: viivojen risteäminen ei tarkoita yhtä suuria arvoja tai syy-yhteyttä. Kokeile vaihtoehtona erillisiä, pystysuuntaisesti linjattuja kaavioita, jotka ovat vähemmän monitulkintaisia. Yllä olevat historialliset kuvat havainnollistavat aiempia versioita; suoritettavat esimerkit näyttävät nyt raportoitujen osavaltioiden summat, painotetun sadon ja hajontakaaviot fasetteina. Tee tulkintoja vain vuosien 1998–2012 ajanjaksosta ja tarkista `annual['states']` kattavuuden muutokset.

Menkää, mehiläiset, menkää!

🐝❤️

## 🚀 Haaste

Tässä oppitunnissa opit lisää hajontakaavioiden ja viivakaavioiden käyttötavoista, myös fasettiruudukoista. Haasta itsesi luomaan fasettiruudukko toisesta aineistosta, ehkä sellaisesta, jota käytit ennen näitä oppitunteja. Kiinnitä huomiota siihen, kuinka kauan niiden luominen kestää ja miksi on tärkeää harkita, kuinka monta ruudukkoa näillä tekniikoilla kannattaa piirtää.

## [Loppukysely](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Kertaus ja itsenäinen opiskelu

Viivakaaviot voivat olla yksinkertaisia tai varsin monimutkaisia. Tutustu hieman [Seabornin dokumentaatioon](https://seaborn.pydata.org/generated/seaborn.lineplot.html) ja erilaisiin tapoihin, joilla niitä voi rakentaa. Kokeile täydentää tässä oppitunnissa luomiasi viivakaavioita dokumentaatiossa luetelluilla muilla menetelmillä.

## Tehtävä

[Sukella mehiläispesään](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->