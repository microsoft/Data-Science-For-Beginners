# Määrien visualisointi

|![Sketchnote, joka kokoaa yhteen tapoja visualisoida määriä](../../../../../translated_images/fi/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Määrien visualisointi – _Sketchnote, laatija [@nitya](https://twitter.com/nitya)_ |

Tässä oppitunnissa käytät R:ää mittausten vertailuun ja luokkien lukumäärien laskemiseen Minnesotan lintulajeja sisältävästä aineistosta. Kukin 443 rivistä kuvaa yhtä lajia, ei yksittäistä lintua tai populaatiolaskentaa. Tutkit myös epäilyttäviä mittaustuloksia sen sijaan, että olettaisit valmiin aineiston olevan virheetön.

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Tarkastele siipien kärkiväliä ggplot2:lla

Erinomainen kirjasto monenlaisten yksinkertaisten ja kehittyneiden kuvaajien luomiseen on [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Yleisesti ottaen tietojen kuvaaminen näiden kirjastojen avulla edellyttää, että määrität kohteeksi haluamasi dataframe-osat, teet niille tarvittavat muunnokset, määrität x- ja y-akselien arvot, päätät käytettävän kuvaajatyypin ja luot sitten kuvaajan.

`ggplot2` noudattaa [grafiikan kielioppia](https://en.wikipedia.org/wiki/Ggplot2): tapaa kuvata kaavio datana, visuaalisina määrityksinä ja tasoina. Esteettinen **määritys** liittää sarakkeen visuaaliseen ominaisuuteen, kuten vaakasijaintiin tai väriin. Geometria **määrittää** piirrettävät merkit, kuten pisteet, viivat tai palkit.

> ✅ Kuvaaja = data + esteettiset määritykset + geometria
>
> - Data tarkoittaa aineistoa
> - Esteettiset määritykset osoittavat tutkittavat muuttujat (x- ja y-muuttujat)
> - Geometria tarkoittaa kuvaajatyyppiä (viivakuvaaja, pylväskaavio jne.)

Valitse sopivin geometria (kuvaajatyyppi) datasi ja kuvaajalla kerrottavan tarinan mukaan. 

> - Ajan kuluessa tapahtuvien trendien analysointiin: viiva
> - Luokkien arvojen vertailuun: palkki- tai pylväskaavio
> - Osien ja kokonaisuuden suhteen esittämiseen: ympyräkaavio
> - Numeerisen jakauman esittämiseen: histogrammi tai laatikkokaavio
> - Kahden mittauksen välisten suhteiden esittämiseen: hajontakaavio

✅ Voit tutustua myös tähän kuvailevaan [lunttilappuun](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) ggplot2:sta.

## Luo viivakuvaaja lintujen siipien kärkiväleistä

Avaa R-konsoli niin, että tämän oppitunnin hakemisto on työhakemistona, ja tuo aineisto. Ennen aloittamista valmistele R käyttäen `ggplot2` ja `dplyr` oppilaitoksesi hyväksymää pakettivarastoa. Esimerkeissä ei asenneta paketteja; katso [R:n validointiohjeet](../README.md).
> Huomautus: aineisto on tämän repositorion juuressa olevassa `/data` kansiossa.

Tuodaan aineisto ja tarkastellaan sen ensimmäisiä rivejä. R:n `head()` näyttää oletusarvoisesti kuusi riviä; alla oleva taulukko sisältää viiden rivin otteen.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Aineiston alku sisältää sekä tekstiä että numeroita:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Mustavatsaviheltäjäsorsa | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Ruskeaviheltäjäsorsa       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Lumihanhi                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Rossinhanhi                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Preeriahanhi  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Kuvataan siipien kärkivälin enimmäisarvot. Pituudet ja siipien kärkivälit ilmoitetaan senttimetreinä (cm), ja ruumiinpaino grammoina (g). Epäilyttäviä arvoja tutkitaan jäljempänä.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Tässä ladataan jo asennettu `ggplot2` paketti komennolla `library("ggplot2")`. `ggplot()` määrittää aineiston ja akselimuuttujat; `geom_line()` lisää viivan. Lintujen nimet eivät muodosta aikasarjaa, joten tämä ensimmäinen viivakuvaaja havainnollistaa arvoja eikä osoita trendiä.

![MaxWingspan-lineplot](../../../../../translated_images/fi/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Mitä huomaat heti? Ainakin yksi arvo näyttää poikkeavalta – onpa melkoinen siipien kärkiväli! Yli 2 000 senttimetrin siipien kärkiväli on yli 20 metriä – lenteleekö Minnesotassa pterodaktyylejä? Tutkitaan asiaa.

Voisit järjestää mittaukset Excelissä löytääksesi nämä poikkeavat arvot. Jatka tässä niiden tutkimista suoraan kuvaajassa; älä korjaa arvoja tarkistamatta ensin lähdettä ja yksiköitä.

Lisää x-akselille merkinnät, jotka osoittavat, mistä linnuista on kyse:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Kulma määritetään komennossa `theme` ja x- ja y-akselien otsikot määritetään komennoissa `xlab()` ja `ylab()` vastaavasti. Komento `ggtitle()` antaa kaaviolle nimen/kuvaaja.

![MaxWingspan-lineplot-improved](../../../../../translated_images/fi/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Vaikka merkintöjen kierto on asetettu 45 asteeseen, niitä on liikaa luettavaksi. Kokeillaan toista tapaa: merkitään vain poikkeavat arvot ja sijoitetaan merkinnät itse kaavioon. Hajontakaavio antaa merkinnöille enemmän tilaa:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Mitä tässä tapahtuu? Käytit funktiota `geom_point()` hajontapisteiden piirtämiseen. Lisäksi lisäsit merkinnät linnuille, joiden `MaxWingspan > 500` ja piilotit myös x-akselin merkinnät, jotta kuvaaja olisi selkeämpi. 

Mitä saat selville?

![MaxWingspan-scatterplot](../../../../../translated_images/fi/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Suodata aineisto

Valkopäämerikotkan ja preeriahaukan siipien kärkiväleiksi on kirjattu poikkeuksellisen suuria arvoja. Poikkeava **havainto** on useimmista muista arvoista kaukana oleva arvo; se voi johtua yksiköiden ristiriidasta, kirjausvirheestä tai aidosta havainnosta. Pelkkä kaavio ei kerro, mistä on kyse. Luo erillinen dataframe siipien kärkiväleille, jotka ovat alle 500 cm, jotta voit vertailla jäljelle jääviä arvoja:

```r
birds_filtered <- subset(birds, MaxWingspan < 500)

ggplot(data=birds_filtered, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  ylab("Wingspan (CM)") +
  xlab("Birds") +
  ggtitle("Max Wingspan in Centimeters") + 
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) +
  theme(axis.text.x=element_blank(), axis.ticks.x=element_blank())
```

Loimme erillisen dataframen `birds_filtered` tätä siipien kärkivälin havainnollistusta varten. Säilytä alkuperäinen `birds` data lukumääriä ja muita mittoja varten: epäilyttävä siipien kärkiväli ei tee linnun luokasta tai massasta epäluotettavaa. Tarkista yksiköt lähteestä ennen kuin korjaat tai poistat havainnon.

![MaxWingspan-scatterplot-improved](../../../../../translated_images/fi/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Nyt kun jäljelle jääviä siipien kärkivälejä on helpompi vertailla, palataan koko aineistoon muiden kysymysten tarkastelua varten.

Viiva- ja hajontakuvaajilla voidaan esittää tietojen arvoja ja jakaumia, mutta haluamme tarkastella myös tämän aineiston luontaisia arvoja. Voit luoda visualisointeja, joilla vastataan seuraaviin määriä koskeviin kysymyksiin:

> - Kuinka monta luetteloitua lajia kuuluu kuhunkin lintuluokkaan?
> - Kuinka monelle luetteloidulle lajille on kirjattu kukin suojelutaso?
> - Kuinka monta luetteloitua lajia kuuluu kuhunkin sukuun tai lahkoon (biologisen luokittelun ryhmät)?

## Tutki pylväskaavioita

Pylväskaaviot ovat käteviä, kun haluat esittää datan ryhmittelyjä. Tutkitaan, mitkä tämän aineiston lintuluokat ovat yleisimpiä lajien lukumäärän perusteella.
Lasketaan lajit alkuperäisestä aineistosta. Älä pinoa yhteen pituuksia, massoja ja siipien kärkivälejä: niiden eri yksiköitä ei voi mielekkäästi laskea yhteen.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Paketti [dplyr `count()` -funktio](https://dplyr.tidyverse.org/reference/count.html) palauttaa yhden rivin kutakin luokkaa kohti. `geom_col()` käyttää näitä lukumääriä pylväiden korkeuksina. Niiden summa on kaikkien 443 lajin lukumäärä.

Luokkien nimet ovat ahtaasti vaaka-akselilla. Voimme tehdä niistä helpommin luettavia muuttamatta lukumääriä.

Koska luokkia on paljon, sijoitetaan niiden nimet pystyakselille ja käytetään vaakasuuntaisia palkkeja:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` laskee kunkin luokan rivit, ja `sort = TRUE` järjestää lukumäärät suurimmasta pienimpään. Faktoritasojen määrittäminen säilyttää tämän luokkajärjestyksen kaaviossa. `coord_flip()` vaihtaa akseleiden paikat ja muodostaa vaakasuuntaiset palkit.

![category-length](../../../../../translated_images/fi/category-length.7e34c296690e85d6.webp)

Sorsien/hanhien/Waterfowl-luokassa on eniten luetteloituja lajeja: 45. Tämä ei tarkoita, että Minnesotassa olisi eniten kyseisen luokan yksittäisiä lintuja; aineistossa ei mitata runsautta. Lisää `birds_count` kaavion rinnalle taulukko, jotta lukijat näkevät tarkat arvot ilman, että heidän tarvitsee päätellä niitä kuvasta.

✅ Kokeile laskea tästä aineistosta muitakin lukumääriä. Yllättääkö jokin?

## Datan vertailu

Voit kokeilla ryhmitellyn datan erilaisia vertailuja luomalla uusia akseleita. Vertaa linnun MaxLength-arvoa sen luokan perusteella:

```r
birds_grouped <- birds %>%
  group_by(Category) %>%
  summarise(
  MaxLength = max(MaxLength, na.rm = T),
  MinLength = min(MinLength, na.rm = TRUE),
  .groups = "drop"
           ) %>%
  arrange(Category)
  
ggplot(birds_grouped,aes(Category,MaxLength))+geom_bar(stat="identity")+coord_flip()
```

Tiivistämme alkuperäisen `birds` datan luokittain käyttämällä `Category`: kunkin luokan suurinta enimmäispituutta ja pienintä vähimmäispituutta senttimetreinä. Nämä kaksi ääriarvoa voivat kuulua eri lajeille; ne eivät ole yhden linnun pituusväli.

![datan vertailu](../../../../../translated_images/fi/comparingdata.f486a450d61c7ca5.webp)

Vertaa arvoja siihen, mitä odotat näistä linnuista, mutta tarkista taulukko ennen kuin hyväksyt tuloksen. Uskottavan näköinen kaavio ei todista, että sen taustalla olevat mittaukset ovat oikein.

Voit luoda kiinnostavampia pylväskaavioita asettamalla dataa päällekkäin. Asetetaan tietyn lintuluokan vähimmäis- ja enimmäispituudet päällekkäin:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![päällekkäiset arvot](../../../../../translated_images/fi/superimposed-values.5363f0705a1da416.webp)

Sininen palkki näyttää luokan pisimmän kirjatun enimmäispituuden; oranssi näyttää lyhimmän kirjatun vähimmäispituuden. Palkit ovat päällekkäin, eikä niitä ole laskettu yhteen. Esitä nämä arvot taulukossa ja selitä värit, jotta lukijoiden ei tarvitse arvailla, mitä palkit tarkoittavat.

## 🚀 Haaste

Tämä lintuaineisto tarjoaa runsaasti tietoa eri lintutyypeistä tietyssä ekosysteemissä. Etsi internetistä muita lintuihin liittyviä aineistoja. Harjoittele kuvaajien ja kaavioiden tekemistä lintudatasta, niin voit löytää yllättäviä asioita.

## [Luentokysely](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Kertaus ja itsenäinen opiskelu

Olet käyttänyt `ggplot2` määrien visualisointiin. Voit halutessasi harjoitella tutkimalla toista visualisointikirjastoa, kuten [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) tai [Plotly](https://github.com/plotly/plotly.R#readme), ja vertailla, miten se esittää samat tiedot.

## Tehtävä

[Viiva-, hajonta- ja pylväskaaviot](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->