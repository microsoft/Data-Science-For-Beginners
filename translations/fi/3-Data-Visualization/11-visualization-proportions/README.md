# Suhteiden visualisointi

|![ Sketchnoten tekijä [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/fi/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Suhteiden visualisointi – _Sketchnoten tekijä [@nitya](https://twitter.com/nitya)_ |

Tässä oppitunnissa visualisoit **osuuksia**: luokkien lukumääriä jaettuna havaintojen kokonaismäärällä. Agaricus/Lepiota-sieniaineisto sisältää 8 124 hypoteettista näytettä, joissa on 23 saraketta. Rivien määrä ei kerro eri lajien määrää eikä niiden runsaudesta luonnossa.

Nämä näytteet on tarkoitettu data-analyysin harjoitteluun, eivätkä ne auta päättämään, onko oikea sieni turvallista syödä. Vertailet kolmea tapaa esittää kokonaisuuden osia:

- Ympyräkaaviot 🥧
- Rengaskaaviot 🍩
- Waffle-kaaviot 🧇

> 💡 Tutustu sieniaineistoon tämän oppitunnin Matplotlib- ja PyWaffle-esimerkkien avulla. Microsoftin [Charticulator-arkisto](https://github.com/microsoft/charticulator) on arkistoitu; sen vanhat opetusohjelmat eivät ole pakollinen tai ylläpidetty oppimispolku.

## [Oppituntia edeltävä koe](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Tutustu sieniin 🍄

Sienet ovat hyvin kiinnostavia. Tuodaan aineisto analysoitavaksi:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Tulosteena saadaan taulukko, jossa on hyödyllistä analysoitavaa dataa:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

Sarakkeet kuvaavat luokkia tekstimuodossa. Suhteiden piirtämistä varten laske kunkin luokan rivit; luokkien nimille ei tarvitse määrittää mielivaltaisia numeroita. Kurssin pandas 2.3 -opetusympäristössä nämä tekstisarakkeet käyttävät tyyppiä `object` dtype ((tietotyyppi)):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Tuloste on seuraava:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Uudemmat pandas-versiot saattavat päätellä erillisen merkkijonotyypin, joten yllä oleva luettelo voi olla erilainen. Seuraava valinnainen muunnos muuttaa tunnistetut tekstisarakkeet pandas-tyypiksi `category` ; laskentavaiheet toimivat sekä teksti- että kategoriasarakkeilla.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` on uusi yhteenveto, joka on ryhmitelty syötävien ja/myrkyllisten luokan mukaan; alkuperäiset rivit `mushrooms` ovat edelleen käytettävissä. `count()` laskee kunkin sarakkeen puuttumattomat arvot. Tässä lukumäärät täsmäävät, koska kaavioissa käytetyissä sarakkeissa ei ole puuttuvia arvoja.


| Luokka | Näytteiden määrä | Osuus 8 124 näytteestä |
| --- | ---: | ---: |
| Edible | 4,208 | 51.8% |
| Poisonous | 3,916 | 48.2% |

Tämä tiivis taulukko kokoaa alla käytetyt lukumäärät. Lähteen `population` sarake sisältää luokkien nimiä, kuten ”Scattered”; `edibleclass['population']` sisältää **puuttumattomien arvojen lukumäärän**, eikä mitattua sienipopulaatiota.

Jos määrität luokkien nimet tässä taulukossa esitetyssä järjestyksessä, voit luoda ympyräkaavion:

## Ympyräkaaviot!

Yksi **ympyräkaavio** jakaa ympyrän viipaleisiin, joiden koot ovat verrannollisia lukumääriin. Käytä luokkia, jotka eivät ole päällekkäisiä ja muodostavat yhdessä ilmoitetun kokonaisuuden. Sijoita kaavion viereen lukumäärätaulukko, jotta lukijoiden ei tarvitse arvioida arvoja viipaleiden kulmista.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Voilà, ympyräkaavio, joka näyttää tämän aineiston suhteet näiden kahden sieniluokan mukaan. Nimien järjestyksen on tärkeää olla oikein, etenkin tässä tapauksessa, joten varmista, että tunnistetaulukko on muodostettu oikeassa järjestyksessä.!

![ympyräkaavio](../../../../translated_images/fi/pie1-wb.e201f2fcc3354131.webp)

## Rengaskaaviot!

Visuaalisesti hieman kiinnostavampi ympyräkaavio on rengaskaavio, jossa ympyrän keskellä on reikä. Tarkastellaan aineistoa tällä menetelmällä.

Tarkastele erilaisia elinympäristöjä, joissa sieniä kasvaa:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Tässä ryhmittelet datan elinympäristön mukaan. Niitä on lueteltu 7, joten käytä niitä rengaskaavion tunnisteina:

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![rengaskaavio](../../../../translated_images/fi/donut-wb.be3c12a22712302b.webp)

Tämä koodi lisää valkoisen ympyrän piirakan keskelle. Muuta arvoa `0.40` reiän säteen säätämiseksi, älä varsinaisten osuuksien. Seitsemän luokan kohdalla nimetty vaakasuuntainen pylväskaavio on usein helpompi vertailla kuin viipaleet.

Rengaskaavioita voi muokata monella tavalla, esimerkiksi muuttamalla tunnisteita. Tunnisteita voi erityisesti korostaa luettavuuden parantamiseksi. Lue lisää [dokumentaatiosta](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Nyt kun osaat ryhmitellä datasi ja esittää sen ympyrä- tai rengaskaaviona, voit tutustua muihin kaaviotyyppeihin. Kokeile waffle-kaaviota, joka on toinen tapa tarkastella määriä.

## Waffle-kaaviot!

Waffle-kaavio esittää osuudet neliöruudukkona. Käytä [PyWafflea](https://pywaffle.readthedocs.io/) kurssin [jaetusta ympäristöstä](../../INSTALLATION.md); valmistele se ennen muistikirjan avaamista sen sijaan, että asentaisit paketteja analyysisoluissa.

Valitse datastasi ryhmiteltävä osa:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Luo waffle-kaavio muodostamalla tunnisteet ja ryhmittelemällä data:

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

Kukin 1 000 ruudusta vastaa noin 0,1 %:a havainnoista. Tarkkojen kiintiöiden pyöristäminen alaspäin ja jäljelle jäävien ruutujen jakaminen suurimpien desimaaliosien mukaan pitää kokonaismäärän täsmälleen 1 000:ssa; kunkin luokan osuus poikkeaa tarkasta osuudestaan alle yhden ruudun verran. Tunnisteet ja värit noudattavat samaa luokkaindeksiä, joten ne eivät voi huomaamatta joutua erilleen toisistaan. Nämä hypoteettiset näytteet on tarkoitettu analysointiin, eivätkä ne koskaan ole ohjeita sienten syötävyydestä.

![waffle-kaavio](../../../../translated_images/fi/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle tukee myös sen mukana toimitetuista Font Awesome -resursseista löytyviä kuvakkeita; käytettävissä olevat kuvakkeet riippuvat asennetusta versiosta. Jos kokeilet kuvakkeita, pidä niiden koko yhdenmukaisena ja ilmoita lukumäärät tai prosenttiosuudet myös tekstinä sen sijaan, että luottaisit pelkästään väreihin.

Olet harjoitellut kolmea tapaa esittää kokonaisuuden osia. Tarkista ennen kaavion valintaa, etteivät luokat ole päällekkäisiä ja että niiden lukumäärät summautuvat ilmoitettuun kokonaismäärään. Pidä tarkat lukumäärät saatavilla ja käytä pylväskaaviota, kun täsmälliset vertailut ovat tärkeämpiä kuin osien esittäminen suhteessa kokonaisuuteen.

## 🚀 Haaste

Vertaa Matplotlibin avulla samoja luokkien lukumääriä ympyrä- ja pylväskaaviossa. Pidä luokkien nimet ja värit samoina ja kerro, kumman kaavion avulla pieniä eroja on helpompi vertailla.

## [Oppitunnin jälkeinen koe](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Kertaus ja itsenäinen opiskelu

Aina ei ole selvää, milloin kannattaa käyttää ympyrä-, rengas- tai waffle-kaaviota. Lue aiheesta seuraavia artikkeleita:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Etsi lisätietoja tästä hankalasta valinnasta.

## Tehtävä

[Kokeile Excelissä](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->