# Paglalarawan ng mga Dami

|![Sketchnote na nagbubuod ng mga paraan para ilarawan ang mga dami](../../../../../translated_images/tl/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Paglalarawan ng mga Dami - _Sketchnote ni [@nitya](https://twitter.com/nitya)_ |

Sa araling ito, gagamit ka ng R para paghambingin ang mga sukat at bilangin ang mga kategorya sa isang dataset ng mga species ng ibon sa Minnesota. Bawat isa sa 443 row ay naglalarawan ng isang species, hindi ng isang indibidwal na ibon o ng isang survey ng populasyon. Sisiyasatin mo rin ang mga kahina-hinalang sukat sa halip na ipalagay na walang mali ang isang inihandang dataset.

## [Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Suriin ang haba ng pakpak gamit ang ggplot2

Isang mahusay na library para gumawa ng simple at masalimuot na iba’t ibang plot at chart ay ang [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Sa pangkalahatan, kabilang sa proseso ng pag-plot ng datos gamit ang mga library na ito ang pagtukoy sa mga bahagi ng iyong dataframe na gusto mong pagtuunan, pagsasagawa ng anumang kailangang pagbabago sa datos, pagtatalaga ng mga halaga sa x at y axis, pagpapasya kung anong uri ng plot ang ipapakita, at pagkatapos ay pagpapakita nito.

`ggplot2` sumusunod sa [Grammar of Graphics](https://en.wikipedia.org/wiki/Ggplot2): isang paraan ng paglalarawan sa chart bilang datos, mga biswal na pagmamapa, at mga layer. Ang **aesthetic mapping** ay nag-uugnay ng column sa isang biswal na katangian, gaya ng pahalang na posisyon o kulay. Ang **geometry** ang tumutukoy sa mga markang iguguhit, gaya ng mga punto, linya, o bar.

> ✅ Plot = Datos + Mga Aesthetics + Geometry
>
> - Tumutukoy ang datos sa dataset
> - Ipinapakita ng mga aesthetics ang mga variable na susuriin (mga variable na x at y)
> - Tumutukoy ang geometry sa uri ng plot (line plot, bar plot, atbp.)

Piliin ang pinakaangkop na geometry (uri ng plot) batay sa iyong datos at sa kuwentong nais mong ipahayag sa pamamagitan ng plot. 

> - Para suriin ang mga trend sa paglipas ng panahon: line
> - Para paghambingin ang mga halaga ng kategorya: bar o column
> - Para ipakita kung paano bumubuo ng kabuuan ang mga bahagi: pie
> - Para ipakita ang distribusyon ng mga numerikal na halaga: histogram o box plot
> - Para ipakita ang ugnayan ng dalawang sukat: scatterplot

✅ Maaari mo ring tingnan ang mapaglarawang [cheatsheet](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) na ito para sa ggplot2.

## Gumawa ng line plot tungkol sa haba ng pakpak ng mga ibon

Buksan ang R console habang nakatakda ang direktoryo ng araling ito bilang iyong working directory, at i-import ang dataset. Bago magsimula, ihanda ang R gamit ang `ggplot2` at `dplyr` mula sa aprubadong source ng package ng iyong institusyon. Walang package na ini-install ang mga halimbawa; tingnan ang [mga tagubilin sa validation ng R](../README.md).
> Tandaan: Nakaimbak ang dataset sa root ng repo na ito, sa `/data` folder.

I-import natin ang dataset at tingnan ang mga unang row nito. Bilang default, anim na row ang ipinapakita ng R `head()` ; sipi ng limang row ang nasa talahanayan sa ibaba.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

May halong teksto at numero ang mga unang row ng datos:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

I-plot natin ang pinakamahabang naitalang haba ng pakpak. Itinuturing na sentimetro ang mga haba at haba ng pakpak (cm), at gramo naman ang bigat ng katawan (g), at susuriin sa ibaba ang mga kahina-hinalang halaga.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Dito, ilo-load mo ang naka-install na `ggplot2` package gamit ang `library("ggplot2")`. `ggplot()` ang tumutukoy sa dataset at mga variable ng axis; `geom_line()` nagdagdag naman ng linya. Hindi serye ng panahon ang mga pangalan ng ibon, kaya pagsisiyasat lamang ito sa mga halaga, hindi patunay ng trend.

![MaxWingspan-lineplot](../../../../../translated_images/tl/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Ano agad ang napapansin mo? Mukhang may kahit isang outlier—napakahaba naman ng pakpak na iyon! Ang haba ng pakpak na lampas 2000 sentimetro ay mahigit 20 metro—may mga Pterodactyl ba na gumagala sa Minnesota? Siyasatin natin ito.

Maaari mong ayusin ang mga sukat sa Excel para makita ang mga di-pangkaraniwang halagang ito. Dito, ipagpatuloy ang pagsisiyasat sa mga ito nang direkta sa plot; huwag itama ang mga ito nang hindi muna tinitingnan ang pinagmulan at mga yunit.

Magdagdag ng mga label sa x-axis para ipakita kung anong mga ibon ang tinutukoy:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Tinutukoy natin ang anggulo sa `theme` at tinutukoy ang mga label ng x at y axis sa `xlab()` at `ylab()` ayon sa pagkakasunod-sunod. Ang `ggtitle()` ang nagbibigay ng pangalan sa graph/plot.

![MaxWingspan-lineplot-improved](../../../../../translated_images/tl/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Kahit nakatagilid nang 45 degree ang mga label, napakarami pa rin para mabasa. Subukan natin ang ibang paraan: lagyan lang ng label ang mga outlier at ilagay ang mga label sa loob ng chart. Maaari kang gumamit ng scatter chart para magkaroon ng mas maraming puwang para sa mga label:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Ano ang nangyayari rito? Ginamit mo ang `geom_point()` function para i-plot ang mga scatter point. Gamit nito, nagdagdag ka ng mga label para sa mga ibong may `MaxWingspan > 500` at itinago rin ang mga label sa x axis para hindi masyadong magulo ang plot. 

Ano ang natuklasan mo?

![MaxWingspan-scatterplot](../../../../../translated_images/tl/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## I-filter ang iyong datos

May di-pangkaraniwang habang naitala sa pakpak ang Bald eagle at Prairie falcon. Ang **outlier** ay halagang malayo sa karamihan ng iba pang halaga; maaaring sanhi ito ng hindi pagtutugma ng mga yunit, pagkakamali sa pagtatala, o tunay na obserbasyon. Hindi masasabi ng chart lamang kung alin dito. Gumawa ng hiwalay na dataframe na may mga haba ng pakpak na mas mababa sa 500 cm para maihambing ang natitirang mga halaga:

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

Gumawa tayo ng hiwalay na dataframe `birds_filtered` para sa halimbawang ito ng haba ng pakpak. Panatilihin ang orihinal na `birds` datos para sa mga bilang at iba pang sukat: hindi nangangahulugang walang bisa ang kategorya o bigat ng ibon dahil lang kahina-hinala ang haba ng pakpak nito. Suriin ang mga yunit batay sa pinagmulan bago itama o alisin ang isang obserbasyon.

![MaxWingspan-scatterplot-improved](../../../../../translated_images/tl/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Ngayong mas madaling paghambingin ang natitirang mga haba ng pakpak, bumalik sa buong dataset para sa iba pang mga tanong.

Bagama't naipapakita ng mga line at scatter plot ang impormasyon tungkol sa mga halaga ng datos at sa mga distribusyon ng mga ito, nais nating pag-isipan ang mga halagang likas na nasa dataset na ito. Maaari kang gumawa ng mga biswalisasyon para sagutin ang mga sumusunod na tanong tungkol sa dami:

> - Ilang nakalistang species ang kabilang sa bawat kategorya ng ibon?
> - Ilang nakalistang species ang may bawat naitalang katayuan sa konserbasyon?
> - Ilang nakalistang species ang kabilang sa bawat genus o order (mga pangkat sa biyolohikal na klasipikasyon)?

## Siyasatin ang mga bar chart

Praktikal ang mga bar chart kapag kailangan mong ipakita ang mga pagpapangkat ng datos. Siyasatin natin ang mga kategorya ng ibon sa dataset na ito para malaman kung alin ang pinakakaraniwan batay sa bilang.
Bilangin natin ang mga species sa orihinal na dataset. Huwag pagsama-samahin sa isang kabuuan ang haba, bigat at haba ng pakpak: hindi makabuluhang pagsamahin ang mga ito dahil magkaiba ang mga yunit.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Ang [dplyr `count()` function](https://dplyr.tidyverse.org/reference/count.html) ay nagbabalik ng isang row para sa bawat kategorya. `geom_col()` ginagamit ang mga bilang na ito bilang taas ng mga bar. Ang kabuuan ng mga ito ay 443 species.

Siksikan ang mga pangalan ng kategorya sa pahalang na axis. Mapapadali natin ang pagbasa sa mga ito nang hindi binabago ang mga bilang.

Dahil maraming kategorya, ilagay ang mga label ng mga ito sa patayong axis at gumamit ng mga pahalang na bar:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` binibilang ang mga row para sa bawat kategorya, at `sort = TRUE` inaayos ang mga bilang mula pinakamalaki hanggang pinakamaliit. Napapanatili ng pagtatakda ng mga antas ng factor ang pagkakasunod-sunod ng mga kategoryang ito sa chart. `coord_flip()` pinagpapalit ang mga axis para makagawa ng mga pahalang na bar.

![category-length](../../../../../translated_images/tl/category-length.7e34c296690e85d6.webp)

Ang kategoryang Ducks/Geese/Waterfowl ang may pinakamaraming nakalistang species: 45. Hindi ito nangangahulugang ito ang may pinakamaraming indibidwal na ibon sa Minnesota; hindi sinusukat ng dataset ang dami ng mga ibon. Isama ang `birds_count` bilang talahanayan kasabay ng chart para makita ng mga mambabasa ang eksaktong mga halaga nang hindi umaasa sa larawan.

✅ Subukan ang iba pang mga bilang sa dataset na ito. May nakakagulat ba sa iyo?

## Paghahambing ng datos

Maaari mong subukan ang iba’t ibang paghahambing ng mga nakapangkat na datos sa pamamagitan ng paggawa ng mga bagong axis. Subukang paghambingin ang MaxLength ng isang ibon batay sa kategorya nito:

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

Binubuod natin ang orihinal na `birds` datos ayon sa `Category`: ang pinakamahabang maximum na haba at pinakamaikling minimum na haba sa bawat kategorya, na nasa sentimetro. Maaaring magmula sa magkaibang species ang dalawang sukdulang halagang ito; hindi ito ang saklaw ng haba ng iisang ibon.

![paghahambing ng datos](../../../../../translated_images/tl/comparingdata.f486a450d61c7ca5.webp)

Ihambing ang mga halaga sa inaasahan mo tungkol sa mga ibong ito, pero tingnan muna ang talahanayan bago tanggapin ang resulta. Hindi patunay na tama ang mga sukat sa pinagbabatayang datos ang isang chart na mukhang kapani-paniwala.

Maaari kang gumawa ng mas kawili-wiling mga bar chart sa pamamagitan ng pagpapatong ng datos. Patungan natin ang Minimum at Maximum Length sa isang kategorya ng ibon:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![mga halagang pinagpatong](../../../../../translated_images/tl/superimposed-values.5363f0705a1da416.webp)

Ipinapakita ng asul na bar ang pinakamahabang naitalang maximum na haba sa kategorya; ipinapakita naman ng kahel ang pinakamaikling naitalang minimum na haba. Pinagpatong ang mga ito, hindi pinag-add. Ilahad ang mga halagang ito sa isang talahanayan at ipaliwanag ang mga kulay para hindi na kailangang hulaan ng mga mambabasa ang kahulugan ng dalawang bar.

## 🚀 Hamon

Maraming impormasyong makukuha sa dataset ng mga ibon na ito tungkol sa iba’t ibang uri ng ibon sa isang partikular na ecosystem. Maghanap sa internet ng iba pang mga dataset tungkol sa mga ibon. Magsanay gumawa ng mga chart at graph tungkol sa mga ibong ito para makatuklas ng mga bagay na hindi mo pa alam.

## [Pagsusulit pagkatapos ng leksiyon](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Pagbabalik-aral at sariling pag-aaral

Nagamit mo ang `ggplot2` para ilarawan ang mga dami. Para sa opsyonal na pagsasanay, sumubok ng ibang library para sa biswalisasyon, gaya ng [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) o [Plotly](https://github.com/plotly/plotly.R#readme), at paghambingin kung paano ipinapakita ng mga ito ang parehong datos.

## Takdang-aralin

[Mga Linya, Scatter at Bar](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->