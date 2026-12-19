# Jakaumien visualisointi

|![ Sketchnote-kuvitus: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fi/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Jakaumien visualisointi – _Sketchnote-kuvitus: [@nitya](https://twitter.com/nitya)_ |

Edellisessä oppitunnissa tutkit epäilyttäviä siipien kärkivälin arvoja ja vertailit linturyhmiä pituuden mukaan. Tässä tarkastelet sitä, miten lueteltujen lajien mittaustulokset jakautuvat. Epäilyttävä arvo kannattaa tutkia; poikkeava arvo ei ole automaattisesti virhe.

## [Ennakkotietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Tutki lintuaineistoa

Toinen tapa perehtyä aineistoon on tarkastella sen jakaumaa eli sitä, miten aineisto sijoittuu akselille. Haluaisit esimerkiksi ehkä selvittää, miten Minnesotan lintujen suurin siipien kärkiväli tai suurin ruumiinpaino yleensä jakautuu tässä aineistossa. 

Selvitetään joitakin tämän aineiston jakaumiin liittyviä asioita. Tämän oppitunnin kansion juuressa olevassa _notebook.ipynb_ -tiedostossa tuo Pandas, Matplotlib ja aineistosi käyttöön:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Mustavatsaviheltäjäsorsa | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Lumihanhi                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Rossinhanhi                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Isotäplähanhi  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


Yleisesti ottaen voit tarkastella nopeasti aineiston jakaumaa hajontakaavion avulla, kuten teimme edellisessä oppitunnissa:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![suurin pituus lahkoittain](../../../../translated_images/fi/scatter-wb.9d98b0ed7f0388af.webp)

Kukin piste edustaa yhden lajin enimmäispituutta senttimetreinä ryhmiteltynä biologisen lahkon mukaan. Voit tarkastella, kuinka monta lajia osuu mittausarvon kuhunkin vaihteluväliin, käyttämällä histogrammia.

## Histogrammien käyttö

A **histogrammi** jakaa numeeriset arvot väleihin, joita kutsutaan **luokiksi**, ja laskee sitten havaintojen määrän jokaisessa välissä. Toisin kuin nimettyjen luokkien pylväskaaviossa, histogrammin vaaka-akseli noudattaa numeerista asteikkoa. Tässä `kind='hist'` piirtää suurimman ruumiinpainon histogrammin; kullakin rivillä lasketaan yksi laji, ei yksittäisiä lintuja.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![jakauma koko aineistossa](../../../../translated_images/fi/dist1-wb.0d0cac82e2974fbb.webp)

Useimpien lueteltujen lajien enimmäisruumiinpaino on alle 2 000 g. Kokeile 10 luokan sijaan 30 luokkaa, niin näet yksityiskohdat tarkemmin. Luokkien valinta muuttaa kaavion esitystapaa, ei sen taustalla olevia havaintoja:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![jakauma koko aineistossa suurempien luokkien parametrilla](../../../../translated_images/fi/dist2-wb.2c0a7a3499b2fbf5.webp)

Koko jakauma on **oikealle vino**: suurin osa havainnoista on asteikon alapäässä, ja jakaumalla on pitkä häntä suurempiin painoihin päin. Voit tarkastella pienempiä lajeja valitsemalla osajoukon, mutta kuvaile suodatus selkeästi, sillä uusi kaavio ei enää kuvaa kaikkia lajeja.

Valitse lajit, joiden enimmäisruumiinpaino on yli 1 g ja alle 60 g, ja käytä 40 luokkaa:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![suodatettu histogrammi](../../../../translated_images/fi/dist3-wb.64b88db7f9780200.webp)

✅ Voit palata koko jakaumaan piirtämällä `birds['MaxBodyMass']` -kuvaajan sijaan `filteredBirds['MaxBodyMass']`. Sarakkeen valitseminen ja rivien suodattaminen ovat eri toimintoja.

Histogrammiin voi kokeilla myös mukavia väri- ja seliteparannuksia:

2D- **histogrammi** jakaa kaksi numeerista akselia suorakulmaisiin luokkiin. Kunkin suorakulmion väri ilmaisee, kuinka monta havaintoa osuu kyseiseen vaihteluvälipariin. Vertaa enimmäisruumiinpainoa grammoina ja enimmäispituutta senttimetreinä:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Väripalkki näyttää lajien määrän, ei korrelaation voimakkuutta. Tarkastele, mihin havainnot keskittyvät, ja tarkista sitten, säilyykö näennäinen yhteys, kun luokkien valintaa muutetaan.

![2D-kaavio](../../../../translated_images/fi/2D-wb.ae22fdd33936507a.webp)

Histogrammit sopivat yleensä hyvin numeeriselle aineistolle. Entä jos jakaumaa pitää tarkastella tekstimuotoisen aineiston perusteella? 

## Tutki tekstimuotoisen aineiston jakaumia 

Tämä aineisto sisältää myös hyödyllistä tietoa lintujen luokasta, suvusta, lajista ja heimosta sekä niiden suojelustilanteesta. Tutkitaan tätä suojelutietoa. Miten lintujen jakauma vaihtelee suojelustilanteen mukaan?

> ✅ Aineistossa suojelutilannetta kuvaillaan useilla lyhenteillä. Nämä lyhenteet ovat peräisin järjestön [IUCN:n uhanalaisuusluokitus](https://www.iucnredlist.org/)luokituksesta. Järjestö luetteloi lajien suojelutilanteen.
> 
> - CR: äärimmäisen uhanalainen
> - EN: erittäin uhanalainen
> - EX: hävinnyt
> - LC: elinvoimainen
> - NT: silmälläpidettävä
> - VU: vaarantunut

Ryhmittele pienimmät numeeriset siipien kärkivälit suojelutilanteen mukaan. Käytä kaikille ryhmille samoja luokkarajoja, jotta määriä voi vertailla keskenään. Tässä **pinoamme** määrät: kokonaiskorkeus kertoo kyseisen luokan kaikkien lajien määrän. Sen sijaan **päällekkäin asettaminen**, piirtää läpinäkyvät pylväät toistensa päälle laskematta niiden korkeuksia yhteen. Y-akseli kuvaa havaintomäärää, ei siipien kärkiväliä tai painoa.

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![siipien kärkiväli ja suojelutilanne ryhmiteltyinä](../../../../translated_images/fi/histogram-conservation-wb.3c40450eb072c14d.webp)

Suodatetussa otoksessa on 179 LC-, 10 NT-, 3 VU- ja 1 EN-lajia; EX- ja CR-luokissa ei ole havaintoja. Raakamäärät kuvastavat siksi enimmäkseen LC-ryhmää, eivät sitä, että siipien kärkiväli ennustaisi suojelutilannetta. Vertaa osuuksia tai kokeile muita suodatuksia ennen johtopäätösten tekemistä. Yllä oleva historiallinen kuva ei käytä yhteisiä luokkarajoja eikä pinottua esitystapaa; nykyisessä kaaviossasi pitäisi näkyä koodissa määritellyt selitteet ja määrät.

## Tiheyskuvaajat

A **ytimen tiheysestimaatti (KDE)** piirtää numeerisesta jakaumasta tasaisen arvion. Sen pystyakseli kuvaa todennäköisyystiheyttä, ei havaintomäärää: normalisoidun käyrän alapuolinen pinta-ala on 1. Tällä ei ole yhteyttä lintukannan tiheyteen, jonka laskeminen vaatisi yksittäisten lintujen määrän pinta-alayksikköä kohti.

Tutustu tiheyskuvaajien tekemiseen perehtymällä uuteen piirto­kirjastoon, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Kun olet ladannut Seabornin, kokeile yksinkertaista tiheyskuvaajaa:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Tiheyskuvaaja](../../../../translated_images/fi/density1.8801043bd4af2567.webp)

Käyrä tiivistää samat siipien kärkivälin minimiarvot kuin histogrammi, mutta sen korkeutta ei voi verrata suoraan pylvään havaintomäärään. Kuten [Seabornin dokumentaatiossa](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) selitetään, tasoitus voi peittää rakennetta tai jatkua kelvollisten rajojen ulkopuolelle. Epätavalliset havainnot ovat syy tutkia aineistoa, eivät automaattisesti poistaa niitä.

Arvioi nyt enimmäisruumiinpainon jakauma. Tässä tiheys arvioidaan alkuperäisistä havainnoista; olemassa olevan histogrammin pylväiden korkeuksia ei tasoiteta:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![tasaisempi ruumiinpainokäyrä](../../../../translated_images/fi/density2.8e7647257060ff54.webp)

Parametri **kaistanleveys** säätelee tasoitusta. Pienempi arvo `bw_adjust` tuo esiin paikallisempaa vaihtelua, kun taas suurempi arvo tasoittaa enemmän. Kumpikaan asetus ei ole automaattisesti tarkempi:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![vähemmän tasoitettu ruumiinpainokäyrä](../../../../translated_images/fi/density3.84ae27da82f31e6b.webp)

✅ Lue tämän tyyppisen kuvaajan käytettävissä olevista parametreista ja kokeile!

Vertaa ruumiinpainon jakaumia biologisen lahkon mukaan. Kun käytössä on `common_norm=False`, kunkin ryhmän käyrän pinta-ala on 1, joten vertailet muotoja ryhmäkokojen sijaan. Näytä kunkin käyrän taustalla olevan aineiston määrä myös kuvaajan rinnalla olevassa lukumäärätaulukossa:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![ruumiinpaino lahkoittain](../../../../translated_images/fi/density4.e9d6c033f15c500f.webp)

Voit myös vertailla kahta muuttujaa. Ytimen tiheysestimaatti eli (KDE) vaatii riittävästi vaihtelevia havaintoja. Näytä kaikki lajit pisteinä, mutta arvioi tiheys vain ryhmille, joissa on vähintään viisi havaintoa ja singulaariton kovarianssi (vaihtelua molempiin suuntiin). Tämä opetustarkoitukseen tehty tarkistus ei takaa tilastollista luotettavuutta.

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![useita päällekkäisiä tiheyskäyriä](../../../../translated_images/fi/multi.56548caa9eae8d0f.webp)

Kolme VU-luokan havaintoa ja yksi EN-luokan havainto näkyvät edelleen pisteinä, eivät epäluotettavina tiheyskäyrinä. Selvitä, tukisiko suurempi otos näennäistä ryhmittymistä ennen sen tulkitsemista.

## 🚀 Haaste

Etsi esimerkkejä histogrammien käytöstä jollakin toisella alalla. Mitä mittausta kuvataan, mitä kunkin luokan määrä kertoo ja miten luokan leveys vaikuttaa tulkintaan? Monimutkaisempi kaavio ei ole automaattisesti hyödyllisempi.

## [Jälkitietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Kertaus ja itseopiskelu

Tässä oppitunnissa käytit Matplotlibiä ja aloitit Seabornin käytön kehittyneempien kaavioiden tekemiseen. Tutki `kdeplot` Seabornin toimintoa, joka tuottaa ”jatkuvan todennäköisyystiheyskäyrän yhdessä tai useammassa ulottuvuudessa”. Lue [dokumentaatio](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) ymmärtääksesi, miten se toimii.

## Tehtävä

[Sovella osaamistasi](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->