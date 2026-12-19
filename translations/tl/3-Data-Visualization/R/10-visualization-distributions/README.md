# Paglalarawan ng mga Distribusyon

|![Sketchnote na nagbubuod sa mga distribusyon at histogram](../../../../../translated_images/tl/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Paglalarawan ng mga Distribusyon - _Sketchnote ni [@nitya](https://twitter.com/nitya)_ |

Sa nakaraang aralin, siniyasat mo ang mga kahina-hinalang halaga ng wingspan at inihambing ang mga kategorya ng ibon batay sa haba. Dito, susuriin mo kung paano ipinamamahagi ang mga sukat sa mga nakalistang species. Dapat siyasatin ang kahina-hinalang halaga; hindi awtomatikong nangangahulugang mali ang isang outlier.

## [Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Suriin ang dataset ng mga ibon

Ang isa pang paraan para masuri ang data ay tingnan ang distribusyon nito, o kung paano nakaayos ang data sa isang axis. Halimbawa, maaaring gusto mong malaman ang pangkalahatang distribusyon sa dataset na ito ng maximum na wingspan o maximum na body mass ng mga ibon sa Minnesota. 

Simulan ang R sa direktoryo ng araling ito gamit ang `ggplot2` na naka-install na (tingnan ang [gabay sa pagse-set up at pagpapatunay ng R](../README.md)). Isama ang lahat ng ibon sa mga histogram ng body mass: hindi naaangkop sa mass ang filter na para sa wingspan lamang sa aralin 09.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Sa pangkalahatan, mabilis mong masusuri kung paano ipinamamahagi ang data gamit ang scatter plot, gaya ng ginawa natin sa nakaraang aralin:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![maximum na haba ayon sa order](../../../../../translated_images/tl/max-length-per-order.e5b283d952c78c12.webp)

Kinakatawan ng bawat punto ang maximum na haba ng isang species sa sentimetro, na pinangkat ayon sa biyolohikal na order. Para makita kung ilang species ang nasa bawat saklaw ng isang sukat, gumamit ng histogram.

## Paggamit ng mga histogram

Ang isang **histogram** ay naghahati sa mga numerikong halaga sa mga agwat na tinatawag na **mga bin**, at binibilang ang mga obserbasyon sa bawat agwat. Di-gaya ng bar chart ng mga pinangalanang kategorya, sumusunod sa numerikong iskala ang pahalang nitong axis. Sa ggplot2, `geom_histogram()` iginuguhit ang mga bar na ito. Dito, binibilang ng bawat row ang isang species, hindi ang isang indibidwal na ibon.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribusyon sa buong dataset](../../../../../translated_images/tl/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Karamihan sa mga nakalistang species ay may maximum na body mass na mas mababa sa 2,000 g. Subukan ang 30 bin sa halip na 10 para makita ang mas detalyadong pagkakaiba. Binabago ng pagpili ng mga bin ang pagpapakita, hindi ang mga batayang obserbasyon:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![distribusyon-gamit-ang-30-bin](../../../../../translated_images/tl/distribution-30bins.6a3921ea7a421bf7.webp)

Ang buong distribusyon ay **nakahilig pakanan**: karamihan sa mga obserbasyon ay malapit sa mababang dulo, na may mahabang buntot patungo sa mas malalaking mass. Para pag-aralan ang mas maliliit na species, pumili ng subset—ngunit malinaw na ilarawan ang filter, dahil hindi na kinakatawan ng bagong chart ang lahat ng species.

I-filter ang data para ang mga ibong may maximum na body mass na higit sa 1 at mas mababa sa 60 gramo lamang ang matira, at magpakita ng 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![na-filter na histogram](../../../../../translated_images/tl/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Para makabalik sa lahat ng 443 species, gamitin ang `data=birds` sa halip na `data=birds_filtered_1`. Panatilihin ang `aes(x=MaxBodyMass)` para piliin ang parehong sukat.

May ilang magagandang pagpapahusay din sa kulay at mga label ng histogram na maaari mong subukan:

Ang **2D histogram** ay naghahati sa dalawang numerikong axis sa mga parihabang bin. Ipinapakita ng kulay ng bawat parihaba kung ilang obserbasyon ang nasa pares na saklaw na iyon. Ihambing ang maximum na body mass sa gramo at maximum na haba sa sentimetro:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Ipinapakita ng iskala ng kulay ang bilang ng mga species, hindi ang lakas ng ugnayan. Suriin kung saan nagkukumpol ang mga obserbasyon, at pagkatapos ay tingnan kung nananatili ang tila ugnayan kapag nag-iba ang mga pagpili ng bin.

![2d plot](../../../../../translated_images/tl/2d-plot.c504786f439bd7eb.webp)

Karaniwang mahusay gumana ang mga histogram para sa numerikong data. Paano kung gusto mong makita ang mga distribusyon batay sa tekstuwal na data? 

## Suriin ang distribusyon ng tekstuwal na data sa dataset 

Mayroon ding kapaki-pakinabang na impormasyon ang dataset na ito tungkol sa kategorya ng ibon, genus, species, at pamilya nito, pati na rin sa katayuan nito sa konserbasyon. Suriin natin ang impormasyong ito tungkol sa konserbasyon. Ano ang distribusyon ng mga ibon ayon sa katayuan ng mga ito sa konserbasyon?

> ✅ Sa dataset, gumagamit ng ilang daglat para ilarawan ang katayuan sa konserbasyon. Nagmula ang mga daglat na ito sa [Mga Kategorya ng IUCN Red List](https://www.iucnredlist.org/), isang organisasyong nagtatala ng katayuan ng mga species.
> 
> - CR: Nasa Kritikal na Panganib
> - EN: Nanganganib
> - EX: Nalipol
> - LC: Pinakamababang Panganib
> - NT: Malapit Nang Malagay sa Panganib
> - VU: Bulnerable

Pangkatin ang minimum na wingspan ayon sa katayuan sa konserbasyon, gamit ang magkakatulad na hangganan ng bin. Pinagsasama ng stacked histogram ang mga bilang nang patayo; pinapatong naman ng overlay ang mga transparent na bar nang hindi pinagdaragdag ang taas ng mga ito. Panatilihin ang orihinal na code ng katayuan at itugma ang mga label ayon sa pangalan, hindi ayon sa nagkataong pagkakasunod-sunod ng mga ito.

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

![pagsasama-sama ng wingspan at katayuan sa konserbasyon](../../../../../translated_images/tl/wingspan-conservation-collation.4024e9aa6910866a.webp)

May 193 species ang subset: LC=179, NT=10, VU=3 at EN=1. Karamihan sa mga hilaw na bilang ay mula sa pangkat na LC; hindi nito pinatutunayang nakapaghuhula ng katayuan sa konserbasyon ang wingspan. Ipinapakita ng mga lumang larawan ang mga naunang bersyon; gamitin ang mga label ng magkakatulad na bin at kabuuan mula sa kasalukuyang code.

## Mga density plot

Ang **kernel density estimate (KDE)** ay gumuguhit ng makinis na pagtatantiya ng numerikong distribusyon. Probability density ang ipinapakita ng patayong axis, hindi bilang: 1 ang lawak sa ilalim ng isang na-normalize na kurba. Wala itong kaugnayan sa densidad ng populasyon ng ibon, na mangangailangan ng bilang ng mga indibidwal na ibon sa bawat yunit ng lawak.

Gamitin ang `geom_density()` para tantiyahin ang distribusyon ng minimum na wingspan:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![density plot](../../../../../translated_images/tl/density-plot.675ccf865b76c690.webp)

Binubuod ng kurba ang parehong mga obserbasyon ng minimum na wingspan gaya ng histogram, ngunit hindi direktang maihahambing sa taas nito ang bilang sa bar. Maaaring matakpan ng pagpapakinis ang estruktura o lumampas ito sa mga wastong hangganan ng sukat. Tantiyahin naman ngayon ang distribusyon ng maximum na body mass mula sa mga obserbasyon nito:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![density ng body mass](../../../../../translated_images/tl/bodymass-smooth.d31ce526d82b0a1f.webp)

Kinokontrol ng **bandwidth** ang pagpapakinis. Mas maraming lokal na pagkakaiba ang `adjust` ipinapakita ng mas maliit na halaga; mas pinapakinis naman ng mas malaking halaga. Walang alinman sa mga setting na ito ang awtomatikong mas tumpak:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![mas kaunting pagpapakinis sa body mass](../../../../../translated_images/tl/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Basahin ang tungkol sa mga parameter na magagamit para sa ganitong uri ng plot at mag-eksperimento!

Ihambing ang mga distribusyon ng body mass ayon sa biyolohikal na order. May lawak na 1 ang kurba ng bawat pangkat, kaya mga hugis ang inihahambing mo, hindi laki ng mga pangkat. Magtabi ng talahanayan ng bilang sa plot para ipakita kung gaano karaming data ang sumusuporta sa bawat kurba:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Mga pangkat lamang na may hindi bababa sa limang nagkakaibang obserbasyon ang bibigyan ng density curve. Iniiwasan ng pananggalang na ito para sa pagtuturo ang pag-aangkop ng makinis na kurba sa iisang obserbasyon; hindi ito garantiyang estadistikal. Suriin na lamang ang maliliit na pangkat gamit ang mga punto.
![body mass ayon sa order](../../../../../translated_images/tl/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Hamon

Maghanap ng mga halimbawa ng histogram na ginagamit sa ibang larangan. Anong sukat ang inilalarawan, ano ang binibilang ng bawat bin, at paano naaapektuhan ng lapad ng bin ang ipinahihiwatig nito? Hindi awtomatikong mas kapaki-pakinabang ang mas komplikadong chart.

## [Pagsusulit pagkatapos ng leksiyon](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Pagbabalik-aral at Sariling Pag-aaral

Ginamit mo ang `ggplot2` para ihambing ang mga numerikong distribusyon. Para sa karagdagang pagsasanay, suriin ang `geom_density_2d()`, na gumuguhit ng mga contour line ng tinantiyang densidad para sa dalawang numerikong baryabol. Basahin ang [dokumentasyon](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) at ihambing ang mga contour sa scatterplot ng parehong mga obserbasyon.

## Takdang-aralin

[Ilapat ang iyong mga kasanayan](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->