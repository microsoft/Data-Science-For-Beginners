# Pagpapakita ng mga Proporsyon

|![ Guhit ni [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/tl/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Pagpapakita ng mga Proporsyon - _Guhit ni [@nitya](https://twitter.com/nitya)_ |

Sa araling ito, ipapakita mo sa isang biswal na paraan ang **mga proporsyon**: mga bilang ng mga kategoryang hinati sa kabuuang bilang ng mga obserbasyon. Ang dataset ng kabuteng Agaricus/Lepiota ay naglalaman ng 8,124 na hipotetikal na sample na may 23 column. Hindi bilang ng natatanging species o tantiya ng dami ng mga ito sa kalikasan ang bilang ng mga row.

Para sa pag-aaral ng pagsusuri ng datos ang mga sample na ito, hindi para pagpasiyahan kung ligtas kainin ang isang totoong kabute. Ihahambing mo ang tatlong paraan ng pagpapakita ng mga bahagi ng kabuuan:

- Mga pie chart 🥧
- Mga donut chart 🍩
- Mga waffle chart 🧇

> 💡 Gamitin ang mga halimbawa ng ggplot2 sa araling ito para tuklasin ang dataset ng kabute. Naka-archive na ang [repositoryo ng Charticulator](https://github.com/microsoft/charticulator) ng Microsoft; hindi kinakailangang sundan o pinananatili ang mga makasaysayang tutorial nito bilang landas ng pag-aaral.

## [Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Kilalanin ang mga kabute 🍄

Simulan ang R sa direktoryo ng araling ito gamit ang `ggplot2` at `dplyr` na naka-install na; tingnan ang [gabay sa pagse-set up at pagpapatunay ng R](../README.md). Itinuturo ng mga hipotetikal na sample ng kabute na ito ang pagsusuri ng datos, hindi ang ligtas na pagtukoy o pagiging nakakain ng mga kabute. I-import natin ang mga ito:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

May inilimbag na talahanayan na naglalaman ng magagandang datos na masusuri:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Inilalarawan ng mga column ang mga kategorya gamit ang teksto. Para iguhit ang mga proporsyon, bilangin ang mga row sa bawat kategorya; hindi kailangang magtalaga ng mga di-makatwirang numero sa mga pangalan ng kategorya. `names()` ang mga pangalan ng column ang inililista nito, hindi ang mga uri ng datos ng mga ito. Bilang default, `read.csv()` pinapalitan nito ng tuldok ang mga gitling sa mga pangalan ng column, kaya `cap.color` ang ginagamit sa code sa halip na `cap-color`:

```r
names(mushrooms)
```

Ganito ang output:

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

Pangkatin ang mga row ayon sa column na `class` at gamitin ang `n()` para bilangin ang mga sample sa bawat pangkat:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Ilimbag ang bagong buod `grouped`; mananatiling magagamit ang mga orihinal na row sa `mushrooms` :

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Kung susundin mo ang pagkakasunod-sunod na ipinakita sa talahanayang ito sa paggawa ng mga label para sa kategorya ng class, makakabuo ka ng pie chart. 

## Pie chart!

Ang **pie chart** ay naghahati sa isang bilog sa mga hiwang proporsyonal sa mga bilang. Binubuo ng dalawang klase ang kabuuang 8,124 sample: 51.8% nakakain at 48.2% nakalalason. Ilagay ang talahanayan sa tabi ng chart para hindi na tantiyahin ng mga mambabasa ang mga halaga batay sa mga anggulo ng hiwa.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Ayan, isang pie chart na nagpapakita ng mga proporsyon ng datos na ito ayon sa dalawang klase ng kabute. Napakahalagang tama ang pagkakasunod-sunod ng mga label, lalo na rito, kaya tiyaking beripikahin ang pagkakasunod-sunod ng pagbuo sa hanay ng mga label!

![pie chart](../../../../../translated_images/tl/pie1-wb.685df063673751f4.webp)

## Mga donut chart!

Ang donut chart ay isang mas kaakit-akit tingnan na pie chart, na may butas sa gitna. Tingnan natin ang datos natin gamit ang paraang ito.

Tingnan ang iba't ibang tirahan kung saan tumutubo ang mga kabute:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Ganito ang output:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Dito, pinapangkat mo ang datos ayon sa tirahan. May 7 na nakalista, kaya gamitin ang mga iyon bilang mga label ng donut chart mo:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![donut chart](../../../../../translated_images/tl/donut-wb.34e6fb275da9d834.webp)

ggplot2 lang ang ginagamit ng code na ito: nagiging singsing ang isang nakasalansang column kapag inilagay sa mga polar coordinate. Mula sa iisang column ng tirahan kinukuha ang mga label at bilang.

Para sa pitong kategorya, kadalasang mas madaling ihambing ang mga kategorya gamit ang may-label na pahalang na bar chart kaysa sa mga hiwa. Panatilihing kasama ng alinman sa mga chart ang talahanayan ng bilang ayon sa tirahan para makita pa rin ang mga halaga nang hindi umaasa sa kulay.

Ngayong alam mo na kung paano pagpangkatin at ipakita ang datos bilang pie o donut chart, maaari mo nang tuklasin ang iba pang uri ng chart. Subukan ang waffle chart, na isa pang paraan ng pagsusuri sa dami.

## Mga waffle chart!

Ipinapakita ng waffle chart ang mga proporsyon bilang parilya ng mga parisukat. Magagawa natin ito gamit ang ggplot2 na na-load na, nang hindi nag-i-install ng ibang package habang sinusuri ang datos.

Pumili ng bahagi ng datos na papangkatin:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Gumawa ng waffle chart sa pamamagitan ng paglikha ng mga label at pagpapangkat sa datos:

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

Nagsisimula ang pamamaraang pinakamalaking natitira sa mga buong tile, saka inilalaan ang natitirang mga tile sa pinakamalalaking bahagi. Ang kabuuan ng 1,000 tile ay 100%; wala pang isang tile ang diperensiya ng bawat kategorya sa eksaktong bahagi nito. Itinatakda ang mga pangalan ng kulay sa mga kategorya, hindi sa ipinagpalagay na pagkakasunod-sunod ng pag-aayos.

![waffle chart](../../../../../translated_images/tl/waffle.aaa75c5337735a6e.webp)

Nagsanay ka ng tatlong paraan para ipakita ang mga bahagi ng kabuuan. Bago pumili ng isa, tiyaking hindi nagkakapatong ang mga kategorya at ang kabuuan ng mga bilang ng mga ito ay katumbas ng nakasaad na kabuuan. Panatilihing madaling makita ang mga eksaktong bilang at gumamit ng bar chart kapag mas mahalaga ang eksaktong paghahambing kaysa sa pagpapakita ng mga bahagi ng kabuuan.

## 🚀 Hamon

Gamitin ang ggplot2 para ihambing ang mga bilang ng parehong mga kategorya sa pie chart at bar chart. Panatilihing pare-pareho ang mga label at kulay ng kategorya, at ipaliwanag kung aling chart ang nagpapadali sa paghahambing ng maliliit na pagkakaiba.

## [Pagsusulit pagkatapos ng leksiyon](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Pagbabalik-aral at Sariling Pag-aaral

Kung minsan, hindi agad malinaw kung kailan gagamit ng pie, donut, o waffle chart. Narito ang ilang artikulong mababasa tungkol dito:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Magsaliksik pa para makahanap ng karagdagang impormasyon tungkol sa mahirap pagpasyahang ito.

## Takdang-aralin

[Subukan ito sa Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->