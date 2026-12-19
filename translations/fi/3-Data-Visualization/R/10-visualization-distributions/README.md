# Jakaumien visualisointi

|![Sketchnote jakaumista ja histogrammeista](../../../../../translated_images/fi/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Jakaumien visualisointi – _Sketchnote, tekijä [@nitya](https://twitter.com/nitya)_ |

Edellisessä oppitunnissa tutkit epäilyttäviä siipien kärkivälin arvoja ja vertailit linturyhmiä pituuden perusteella. Tässä tarkastelet, miten mitta-arvot jakautuvat lueteltujen lajien kesken. Epäilyttävä arvo kannattaa tutkia, mutta poikkeava arvo ei ole automaattisesti virhe.

## [Ennakkotietovisa](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Tutki lintuaineistoa

Toinen tapa perehtyä aineistoon on tarkastella sen jakaumaa eli sitä, miten aineisto jakautuu akselille. Haluaisit ehkä esimerkiksi selvittää Minnesotan lintujen enimmäissiipien kärkivälin tai enimmäisruumiinpainon yleisen jakauman. 

Käynnistä R tämän oppitunnin hakemistossa niin, että `ggplot2` on jo asennettu (katso [R:n asennus- ja validointiopasta](../README.md)). Säilytä kaikki linnut ruumiinpainoa kuvaavissa histogrammeissa: oppitunnin 09 suodatus, joka rajasi aineiston vain siipien kärkivälin arvoihin, ei koske ruumiinpainoa.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Nimi                         | Tieteellinen nimi         | Luokka              | Lahko        | Heimo   | Suku       | Suojelun tila | Vähimmäispituus | Enimmäispituus | Vähimmäisruumiinpaino | Enimmäisruumiinpaino | Vähimmäissiipien kärkiväli | Enimmäissiipien kärkiväli |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Yleisesti ottaen voit tarkastella nopeasti aineiston jakaumaa hajontakuvion avulla, kuten teimme edellisessä oppitunnissa:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![lahkoittaiset enimmäispituudet](../../../../../translated_images/fi/max-length-per-order.e5b283d952c78c12.webp)

Kukin piste kuvaa yhden lajin enimmäispituutta senttimetreinä, ryhmiteltynä biologisen lahkon mukaan. Jos haluat nähdä, kuinka moni laji sijoittuu mittausarvojen eri vaihteluväleihin, käytä histogrammia.

## Histogrammien käyttö

Histogrammi **histogrammi** jakaa numeeriset arvot väleihin, joita kutsutaan **luokiksi**, ja laskee havaintojen määrän kussakin välissä. Toisin kuin nimettyjä luokkia kuvaavassa pylväskaaviossa, sen vaaka-akseli noudattaa numeerista asteikkoa. ggplot2:ssa `geom_histogram()` piirtää nämä pylväät. Tässä kukin rivi vastaa yhtä lajia, ei yksittäistä lintua.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![jakauma koko aineistossa](../../../../../translated_images/fi/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Useimpien lueteltujen lajien enimmäisruumiinpaino on alle 2 000 g. Kokeile 30 luokkaa 10:n sijaan, niin näet tarkempia yksityiskohtia. Luokkien valinta muuttaa esitystä, ei taustalla olevia havaintoja:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![jakauma-30-luokkaa](../../../../../translated_images/fi/distribution-30bins.6a3921ea7a421bf7.webp)

Koko jakauma on **oikealle vino**: suurin osa havainnoista on pienessä päässä, ja suurempiin massoihin ulottuu pitkä häntä. Jos haluat tutkia pienempiä lajeja, valitse osajoukko – mutta kuvaile suodatus selkeästi, sillä uusi kaavio ei enää kuvaa kaikkia lajeja.

Suodata aineistosta mukaan vain linnut, joiden enimmäisruumiinpaino on yli 1 ja alle 60 grammaa, ja näytä 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![suodatettu histogrammi](../../../../../translated_images/fi/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Palataksesi kaikkiin 443 lajiin, käytä `data=birds` tämän sijaan `data=birds_filtered_1`. Säilytä `aes(x=MaxBodyMass)` valitaksesi saman mittauksen.

Histogrammiin voi myös kokeilla mukavia väri- ja otsikointiparannuksia:

Kaksiulotteinen histogrammi **2D-histogrammi** jakaa kaksi numeerista akselia suorakulmaisiin luokkiin. Kunkin suorakulmion väri ilmaisee, kuinka monta havaintoa kyseiseen vaihteluvälien pariin osuu. Vertaa enimmäisruumiinpainoa grammoina ja enimmäispituutta senttimetreinä:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Väriasteikko kertoo lajien määrän, ei korrelaation voimakkuutta. Tarkastele, mihin havainnot kasaantuvat, ja selvitä sitten, säilyykö näennäinen yhteys, kun luokkien valintaa muutetaan.

![2D-kuvaaja](../../../../../translated_images/fi/2d-plot.c504786f439bd7eb.webp)

Histogrammit toimivat oletusarvoisesti hyvin numeeriselle aineistolle. Entä jos haluat tarkastella tekstimuotoisten tietojen mukaisia jakaumia? 

## Tutki tekstimuotoisten tietojen jakaumia aineistossa 

Aineisto sisältää myös hyödyllisiä tietoja lintujen luokasta, suvusta, lajista ja heimosta sekä suojelun tilasta. Perehdytään näihin suojelutietoihin. Miten lintujen jakauma vaihtelee suojelun tilan mukaan?

> ✅ Aineistossa suojelun tilaa kuvataan useilla lyhenteillä. Nämä lyhenteet ovat peräisin organisaation [IUCN:n uhanalaisuusluokituksesta](https://www.iucnredlist.org/), joka luetteloi lajien suojelutilanteita.
> 
> - CR: äärimmäisen uhanalainen
> - EN: erittäin uhanalainen
> - EX: hävinnyt
> - LC: elinvoimainen
> - NT: silmälläpidettävä
> - VU: vaarantunut

Ryhmittele vähimmäissiipien kärkivälit suojelun tilan mukaan käyttämällä yhteisiä luokkarajoja. Pinottu histogrammi lisää lukumäärät pystysuunnassa; päällekkäin piirretyssä histogrammissa läpinäkyvät pylväät asetetaan toistensa päälle lisäämättä niiden korkeuksia yhteen. Säilytä alkuperäiset suojeluluokkakoodit ja yhdistä nimet nimien, älä niiden sattumanvaraisen järjestyksen, perusteella.

```r
status_labels <- c(EX="Extinct", CR="Critically Endangered", EN="Endangered",
                   NT="Near Threatened", VU="Vulnerable", LC="Least Concern")
status_colors <- c(EX="red", CR="orange", EN="gold", NT="green", VU="blue", LC="grey")
bin_edges <- seq(min(birds_filtered_1$MinWingspan), max(birds_filtered_1$MinWingspan), length.out=21)
ggplot(data=birds_filtered_1, aes(x = MinWingspan, fill = ConservationStatus)) +
  geom_histogram(position="stack", breaks=bin_edges) +
  scale_fill_manual(name="Conservation status", values=status_colors, labels=status_labels) +
  labs(x="Minimum wingspan (cm)", y="Number of species")
```

![siipien kärkiväli ja suojelutietojen yhdistäminen](../../../../../translated_images/fi/wingspan-conservation-collation.4024e9aa6910866a.webp)

Lajien 193 yksilön osajoukossa LC=179, NT=10, VU=3 ja EN=1. Raakalukemat kuvastavat pääasiassa LC-ryhmää; ne eivät todista, että siipien kärkiväli ennustaisi suojelun tilaa. Historialliset kuvat näyttävät aiempia versioita; käytä nykyisen koodin yhteisiä luokkamerkintöjä ja summia.

## Tiheyskuvaajat

Ytimen tiheysestimaatti **ytimen tiheysestimaatti (KDE)** piirtää numeerisen jakauman tasoitetun estimaatin. Pystyakseli kuvaa todennäköisyystiheyttä, ei lukumäärää: normalisoidun käyrän alainen pinta-ala on 1. Tämä ei liity lintupopulaation tiheyteen, joka edellyttäisi yksittäisten lintujen määrän laskemista pinta-alayksikköä kohti.

Käytä `geom_density()` arvioidaksesi vähimmäissiipien kärkivälin jakaumaa:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![tiheyskuvaaja](../../../../../translated_images/fi/density-plot.675ccf865b76c690.webp)

Käyrä tiivistää samat vähimmäissiipien kärkiväliä koskevat havainnot kuin histogrammi, mutta sen korkeus ei ole suoraan verrattavissa pylvään lukumäärään. Tasoittaminen voi peittää rakenteita tai ulottaa käyrän mittauksen sallittujen rajojen ulkopuolelle. Arvioi nyt enimmäisruumiinpainon jakauma sen havaintojen perusteella:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![ruumiinpainon tiheys](../../../../../translated_images/fi/bodymass-smooth.d31ce526d82b0a1f.webp)

Kaistanleveys **kaistanleveys** säätelee tasoitusta. Pienempi `adjust` tuo esiin paikallista vaihtelua tarkemmin; suurempi arvo tasoittaa enemmän. Kumpikaan asetus ei ole automaattisesti tarkempi:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![vähemmän tasoitettu ruumiinpaino](../../../../../translated_images/fi/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Lue tämän tyyppisen kuvaajan käytettävissä olevista parametreista ja kokeile niitä!

Vertaa ruumiinpainon jakaumia biologisen lahkon mukaan. Kunkin ryhmän käyrän alainen pinta-ala on 1, joten vertailet muotoja ryhmien kokojen sijaan. Pidä kuvaajan rinnalla lukumäärätaulukko, josta näkyy, kuinka paljon aineistoa kunkin käyrän taustalla on:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Tiheyskäyrä piirretään vain ryhmille, joissa on vähintään viisi toisistaan poikkeavaa havaintoa. Tämä opetustarkoituksiin tehty rajaus estää tasoitetun käyrän sovittamisen yhteen havaintoon; se ei ole tilastollinen takuu. Tarkastele pieniä ryhmiä sen sijaan pisteiden avulla.
![ruumiinpaino lahkoittain](../../../../../translated_images/fi/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Haaste

Etsi esimerkkejä histogrammien käytöstä jollakin toisella alalla. Mitä mittausta kuvataan, mitä kukin luokka laskee ja miten luokan leveys vaikuttaa tulkintaan? Monimutkaisempi kaavio ei ole automaattisesti hyödyllisempi.

## [Loppukysely](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Kertaus ja itseopiskelu

Käytit `ggplot2` numeeristen jakaumien vertailuun. Harjoittele lisää tutkimalla `geom_density_2d()`, joka piirtää kahden numeerisen muuttujan estimoidun tiheyden tasa-arvokäyriä. Lue [dokumentaatio](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) ja vertaa tasa-arvokäyriä samoista havainnoista tehtyyn hajontakuvioon.

## Tehtävä

[Sovella taitojasi](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->