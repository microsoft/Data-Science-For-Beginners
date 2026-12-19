# Osuuksien visualisointi

|![ Piirrosmuistiinpanot: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/fi/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Osuuksien visualisointi – _Piirrosmuistiinpanot: [@nitya](https://twitter.com/nitya)_ |

Tässä oppitunnissa visualisoit **osuuksia**: luokkien havaintomäärät jaettuna havaintojen kokonaismäärällä. Agaricus/Lepiota-sieniaineisto sisältää 8 124 hypoteettista näytettä ja 23 saraketta. Rivien määrä ei kerro eri lajien määrää eikä ole arvio niiden runsaudesta luonnossa.

Nämä näytteet on tarkoitettu data-analyysin harjoitteluun, ei sen ratkaisemiseen, onko oikea sieni turvallista syödä. Vertailet kolmea tapaa esittää kokonaisuuden osia:

- Ympyräkaaviot 🥧
- Donitsikaaviot 🍩
- Vohvelikaaviot 🧇

> 💡 Tutustu sieniaineistoon tämän oppitunnin ggplot2-esimerkkien avulla. Microsoftin [Charticulator-arkisto](https://github.com/microsoft/charticulator) on arkistoitu; sen historialliset opetusohjelmat eivät ole pakollinen tai ylläpidetty oppimispolku.

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Tutustutaan sieniin 🍄

Käynnistä R tämän oppitunnin hakemistossa komennolla `ggplot2` ja `dplyr` valmiiksi asennettuna; katso [R:n asennus- ja validointiopas](../README.md). Nämä hypoteettiset sieninäytteet opettavat analysointia, eivät turvallista tunnistamista tai syötävyyden arviointia. Tuodaan aineisto:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Tulostuu taulukko, jossa on hienoa analysoitavaa dataa:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Sarakkeet kuvaavat luokkia tekstimuodossa. Piirtääksesi osuuksia laske kunkin luokan rivit; luokkien nimille ei tarvitse antaa mielivaltaisia lukuja. `names()` luettelee sarakkeiden nimet, ei niiden tietotyyppejä. Oletusarvoisesti `read.csv()` muuttaa sarakkeiden nimissä olevat yhdysmerkit pisteiksi, minkä vuoksi koodissa käytetään `cap.color` eikä `cap-color`:

```r
names(mushrooms)
```

Tuloste on seuraava:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

Ryhmittele rivit sarakkeen `class` mukaan ja laske sitten kunkin ryhmän näytteet komennolla `n()` :

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Tulosta uusi yhteenveto `grouped`; alkuperäiset rivit `mushrooms` ovat edelleen käytettävissä:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Jos käytät luokkakategorioiden luomiseen tämän taulukon järjestystä, voit muodostaa ympyräkaavion. 

## Ympyräkaaviot!

Ympyräkaavio **jakaa ympyrän viipaleisiin, joiden koot ovat verrannollisia lukumääriin. Nämä kaksi luokkaa muodostavat yhteensä 8 124 näytteen kokonaisuuden: 51,8 % on syötäviä ja 48,2 % myrkyllisiä. Pidä taulukko kaavion vieressä, jotta lukijoiden ei tarvitse arvioida arvoja viipaleiden kulmista.** Näin syntyy ympyräkaavio, joka näyttää näiden sieniluokkien osuudet aineistossa. Tunnisteiden järjestys on tässä erityisen tärkeä, joten varmista, missä järjestyksessä tunnistetaulukko muodostetaan

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Voilà, ympyräkaavio näyttää tämän aineiston osuudet näiden kahden sieniluokan mukaan. Tunnisteiden järjestys on erityisen tärkeä tässä, joten varmista tunnistetaulukon muodostamisjärjestys!

![ympyräkaavio](../../../../../translated_images/fi/pie1-wb.685df063673751f4.webp)

## Donitsit!

Visuaalisesti hieman kiinnostavampi ympyräkaavio on donitsikaavio, jossa ympyräkaavion keskellä on reikä. Tarkastellaan aineistoa tällä menetelmällä.

Tutki erilaisia elinympäristöjä, joissa sieniä kasvaa:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Tuloste on seuraava:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Tässä ryhmittelet datan elinympäristön mukaan. Elinympäristöjä on seitsemän, joten käytä niitä donitsikaavion tunnisteina:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![donitsikaavio](../../../../../translated_images/fi/donut-wb.34e6fb275da9d834.webp)

Tässä koodissa käytetään vain ggplot2:ta: pinotusta pylväästä muodostuu rengas napakoordinaatistossa. Tunnisteet saadaan samasta elinympäristösarakkeesta kuin lukumäärät.

Seitsemän luokan tapauksessa tunnisteellinen vaakasuuntainen pylväskaavio on usein helpompi tapa vertailla luokkia kuin viipaleet. Pidä elinympäristöjen lukumäärät sisältävä taulukko kaavion vieressä, jotta arvot ovat nähtävillä väreihin tukeutumatta.

Nyt kun osaat ryhmitellä dataa ja esittää sen ympyrä- tai donitsikaaviona, voit tutustua muunlaisiin kaavioihin. Kokeile vohvelikaaviota, joka tarjoaa toisen tavan tarkastella määriä.

## Vohvelikaaviot!

Vohvelikaavio esittää osuudet neliöruudukkona. Voimme luoda sen jo ladatulla ggplot2:lla asentamatta analyysin aikana toista pakettia.

Valitse datastasi osa ryhmittelyä varten:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Luo vohvelikaavio muodostamalla tunnisteet ja ryhmittelemällä data:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

Suurimman jakojäännöksen menetelmä aloittaa kokonaisista ruuduista ja jakaa jäljelle jäävät ruudut suurimmille murto-osille. Tuhat ruutua vastaa yhteensä 100 prosenttia; kunkin kategorian osuus poikkeaa tarkasta osuudestaan alle yhden ruudun verran. Värien nimet on yhdistetty kategorioihin, ei oletettuun lajittelujärjestykseen.

![vohvelikaavio](../../../../../translated_images/fi/waffle.aaa75c5337735a6e.webp)

Olet harjoitellut kolmea tapaa esittää kokonaisuuden osia. Ennen kuin valitset niistä yhden, varmista, etteivät kategoriat ole päällekkäisiä ja että niiden lukumäärät summautuvat ilmoitettuun kokonaismäärään. Pidä tarkat lukumäärät saatavilla ja käytä pylväskaaviota, kun tarkat vertailut ovat tärkeämpiä kuin osien esittäminen kokonaisuudesta.

## 🚀 Haaste

Vertaa ggplot2:lla samoja kategoriamääriä ympyräkaaviossa ja pylväskaaviossa. Käytä kategorioissa samoja tunnisteita ja värejä ja selitä, kummasta kaaviosta pienet erot on helpompi havaita.

## [Jälkikysely](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Kertaus ja itseopiskelu

Aina ei ole selvää, milloin kannattaa käyttää ympyrä-, donitsi- tai vohvelikaaviota. Tässä on aiheesta luettavaa:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Etsi lisätietoa tästä hankalasta valinnasta.

## Tehtävä

[Kokeile Excelissä](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->