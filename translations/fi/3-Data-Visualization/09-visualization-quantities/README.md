# Määrien visualisointi

|![ Sketchnote-kuvitus: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fi/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Määrien visualisointi – _Sketchnote-kuvitus: [@nitya](https://twitter.com/nitya)_ |

Tässä oppitunnissa vertailet Pythonilla mittauksia ja lasket kategorioiden määriä Minnesotan lintulajeja sisältävässä tietojoukossa. Jokainen 443 rivistä kuvaa lajia, ei yksittäistä lintua tai populaatiolaskentaa. Tutkit myös epäilyttäviä mittaustuloksia sen sijaan, että olettaisit valmiiksi valmistellun tietojoukon olevan virheetön.

## [Ennakkotietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Havainnoi siipien kärkiväliä Matplotlibilla

Erinomainen kirjasto monenlaisten yksinkertaisten ja monimutkaisten kuvaajien luomiseen on [Matplotlib](https://matplotlib.org/stable/index.html). Yleisesti ottaen tietojen kuvaaminen näiden kirjastojen avulla sisältää niiden dataframe-osien tunnistamisen, joita haluat tarkastella, tarvittavien muunnosten tekemisen, x- ja y-akselien arvojen määrittämisen, kuvaajan tyypin valitsemisen ja lopuksi kuvaajan näyttämisen. Matplotlib tarjoaa laajan valikoiman visualisointeja, mutta keskitytään tässä oppitunnissa määrien visualisointiin parhaiten soveltuviin kuvaajiin: viiva-, piste- ja pylväsdiagrammeihin.

> ✅ Valitse kuvaaja, joka sopii parhaiten tietojesi rakenteeseen ja kertomaasi tarinaan. 
>
> - Ajan kuluessa tapahtuvien trendien analysointiin: viivakaavio
> - Kategorioiden arvojen vertailuun: palkki- tai pylväskaavio
> - Osien ja kokonaisuuden välisten suhteiden näyttämiseen: ympyräkaavio
> - Numeerisen jakauman näyttämiseen: histogrammi tai laatikkokaavio
> - Kahden mittauksen välisten suhteiden näyttämiseen: hajontakaavio

Jos sinulla on tietojoukko ja haluat selvittää, kuinka paljon siinä on jotakin tiettyä kohdetta, ensimmäisiin tehtäviisi kuuluu arvojen tarkastelu. 

✅ Matplotlibille on saatavilla erittäin hyviä pikaoppaita [täältä](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Luo viivakaavio lintujen siipien kärkiväleistä

Avaa `notebook.ipynb` tiedosto tämän oppitunnin kansion juuressa ja lisää solu.

> Huomautus: tiedot on tallennettu repositorion juuressa olevaan `/data` kansioon.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Nämä tiedot sisältävät sekä tekstiä että numeroita:


|      | Nimi                         | Tieteellinen nimi         | Kategoria              | Lahko        | Heimo   | Suku       | Suojelun tila | Pituus vähintään | Pituus enintään | Kehon massa vähintään | Kehon massa enintään | Siipien kärkiväli vähintään | Siipien kärkiväli enintään |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Piirretään siipien kärkivälin enimmäisarvot. Tämä ensimmäinen viiva yhdistää rivit tietojoukon järjestyksessä, ei aikajärjestyksessä: yhdysviivat havainnollistavat kuvaajan käyttöä, eivät osoita trendiä. Pituus ja siipien kärkiväli ilmoitetaan senttimetreinä (cm), ja kehon massa grammoina (g). Epäilyttäviä arvoja tutkitaan jäljempänä.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Siipien kärkiväli enintään](../../../../translated_images/fi/max-wingspan-02.e79fd847b2640b89.webp)

Mitä huomaat heti? Näyttää siltä, että joukossa on ainakin yksi poikkeava arvo – siipien kärkiväli on melkoinen! 2300 senttimetrin siipien kärkiväli on 23 metriä – vaeltavatko Minnesotassa pterodaktyylit? Tutkitaan asiaa.

Voit lajitella mittaukset Excelissä löytääksesi nämä epätavalliset arvot. Jatka tässä niiden tutkimista suoraan kuvaajassa. Älä korjaa arvoja tarkistamatta lähdettä ja mittayksiköitä.

Lisää x-akselille tunnisteet, jotka näyttävät, mistä linnuista on kyse:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![siipien kärkiväli tunnisteineen](../../../../translated_images/fi/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Vaikka tunnisteet on käännetty 45 asteen kulmaan, niitä on liikaa luettaviksi. Kokeillaan toista strategiaa: merkitään vain poikkeavat arvot ja sijoitetaan tunnisteet kaavion sisään. Hajontakaavio antaa tunnisteille enemmän tilaa:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

Mistä tässä on kyse? Käytit `tick_params` piilottaaksesi alareunan tunnisteet ja loit sitten silmukan lintujen tietojoukon läpikäyntiin. Piirsit kuvaajan pienillä sinisillä pisteillä käyttämällä `bo`, tarkistit, oliko jonkin linnun siipien kärkivälin enimmäisarvo yli 500, ja näytit tarvittaessa sen tunnisteen pisteen vieressä. Siirsit tunnisteita hieman y-akselin suunnassa (`y * (1 - 0.05)`) ja käytit tunnisteena linnun nimeä.

Mitä sait selville?

![poikkeavat arvot](../../../../translated_images/fi/labeled-wingspan-02.6110e2d2401cd523.webp)

## Suodata tietosi

Kaljukotkalle ja preeriajalohaukalle on kirjattu poikkeuksellisen suuret siipien kärkivälit. Poikkeava **arvo** poikkeaa selvästi useimmista muista arvoista; se voi johtua mittayksiköiden sekoittumisesta, kirjausvirheestä tai aidosta havainnosta. Pelkkä kaavio ei kerro, mikä selitys on oikea. Vertaa tuloksia piirtämällä kuvaaja, josta nämä kaksi lajia jätetään väliaikaisesti pois:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Tämä kuvaaja jättää kaksi epäilyttävää siipien kärkiväliä väliaikaisesti pois; se ei muuta `birds`. Tarkista mittayksiköt lähteestä ennen mittausten korjaamista. Sisällytä kaikki linnut laskelmiin ja pituuksiin, jotka eivät riipu näistä siipien kärkiväleistä.

![siipien kärkivälien hajontakaavio](../../../../translated_images/fi/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Nyt kun jäljelle jääviä siipien kärkivälejä on helpompi vertailla, palataan koko tietojoukkoon ja tarkastellaan muita kysymyksiä.

Viiva- ja hajontakaavioilla voidaan esittää tietojen arvoja ja jakaumia, mutta nyt haluamme tarkastella tähän tietojoukkoon sisältyviä määriä. Voit luoda visualisointeja vastataksesi seuraaviin määrää koskeviin kysymyksiin:

> - Kuinka monta luetelluista lajeista kuuluu kuhunkin lintukategoriaan?
> - Kuinka monelle luetelluista lajeista on merkitty kukin suojelun tila?
> - Kuinka monta luetelluista lajeista kuuluu kuhunkin sukuun tai lahkoon (eli biologisen luokittelun ryhmään)?

## Tutki pylväskaavioita

Pylväskaaviot sopivat hyvin tietoryhmien esittämiseen. Tutkitaan tässä tietojoukossa olevia lintukategorioita ja selvitetään, mikä niistä on yleisin lajimäärän perusteella.

Luo muistikirjatiedostoon yksinkertainen pylväskaavio.

✅ Käytä kategorioiden lukumäärien laskemiseen kaikkia 443 lajihavaintoa. Epäilyttävä siipien kärkiväli ei tee lajin kategoriasta epäluotettavaa.

Valitse määrä, jolla on yksi selkeä mittayksikkö. Laske kunkin kategorian lajit sen sijaan, että pinoaisit yhteen pituuksia ja massoja, joita ei voi mielekkäästi laskea yhteen:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Vaaka-akselille mahtuu paljon kategorioiden nimiä. Käännä pylväät vaakasuuntaisiksi, jotta tunnisteet ovat helpommin luettavissa muuttamatta laskentatuloksia.

✅ Huomaa, että käytät Pandasia tietojen käsittelyyn ja annat sitten Matplotlibin piirtää kaavion.

Koska kategorioita on paljon, sijoita niiden tunnisteet pystyakselille ja käytä vaakasuuntaisia pylväitä:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![kategoria ja pituus](../../../../translated_images/fi/category-counts-02.0b9a0a4de42275ae.webp)

Sorsa-,/hanhi- ja/vesilintukategoriassa on eniten lueteltuja lajeja: 45. Tämä ei tarkoita, että Minnesotassa olisi eniten yksittäisiä tämän kategorian lintuja; tietojoukossa ei mitata yksilömäärää. Lisää kategorioiden lukumäärät taulukkona kaavion viereen, jotta lukijat voivat tarkistaa tarkat arvot ilman, että heidän tarvitsee päätellä niitä kuvasta.

✅ Kokeile laskea tästä tietojoukosta muitakin määriä. Yllättääkö jokin tulos?

## Tietojen vertailu

Voit kokeilla erilaisia ryhmiteltyjen tietojen vertailuja luomalla uusia akseleita. Vertaa linnun MaxLength-arvoa sen kategorian perusteella:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![tietojen vertailu](../../../../translated_images/fi/category-length-02.7304bf519375c980.webp)

Vertaa arvoja siihen, mitä odotat näistä linnuista, mutta tarkista tulokset taulukosta ennen kuin hyväksyt ne. Uskottavalta näyttävä kaavio ei todista, että sen taustalla olevat mittaukset ovat oikein.

Voit luoda kiinnostavampia pylväskaavioita asettamalla tietoja päällekkäin. Asetetaan tietyn lintukategorian vähimmäis- ja enimmäispituudet päällekkäin:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Kussakin kategoriassa on yksi pylväs suurimmalle enimmäispituudelle ja toinen pienimmälle vähimmäispituudelle. Nämä ääriarvot voivat olla eri lajeista, joten niiden välinen ero ei kuvaa yksittäisen linnun kasvuväliä. Historiallisissa kuvissa näkyy aiempia versioita; käytä nykyisessä koodissa näkyvää täsmällistä aggregointia ja selitettä.

![päällekkäiset arvot](../../../../translated_images/fi/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Haaste

Tämä lintutietojoukko tarjoaa runsaasti tietoa eri lintutyypeistä tietyssä ekosysteemissä. Etsi internetistä muita lintuaiheisia tietojoukkoja. Harjoittele kuvaajien ja kaavioiden luomista näiden lintujen tiedoista ja selvitä asioita, joita et tiennyt.

## [Lopputietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Kertaus ja itsenäinen opiskelu

Tässä ensimmäisessä oppitunnissa sait tietoa siitä, miten määrien visualisointiin voi käyttää Matplotlibia. Tutustu muihin tapoihin käsitellä tietojoukkoja visualisointia varten. [Plotly](https://github.com/plotly/plotly.py) on yksi kirjasto, jota emme käsittele näissä oppitunneissa, joten tutustu siihen ja katso, mitä se tarjoaa.

## Tehtävä

[Viivat, hajontakaaviot ja pylväät](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->