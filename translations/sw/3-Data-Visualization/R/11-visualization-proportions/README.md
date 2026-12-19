# Kuonyesha Uwiano

|![ Mchoro wa sketchnote wa [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/sw/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Kuonyesha Uwiano - _Mchoro wa sketchnote wa [@nitya](https://twitter.com/nitya)_ |

Katika somo hili, utaonyesha **uwiano**: idadi za kategoria zikigawanywa kwa jumla ya idadi ya uchunguzi. Seti ya data ya uyoga ya Agaricus/Lepiota ina sampuli dhahania 8,124 zenye safu wima 23. Idadi ya safu mlalo si idadi ya spishi tofauti wala makadirio ya wingi wake katika mazingira ya asili.

Sampuli hizi ni za kujifunza uchanganuzi wa data, si za kuamua kama uyoga halisi ni salama kuliwa. Utalinganisha njia tatu za kuonyesha sehemu za kitu kizima:

- Chati za pai 🥧
- Chati za donati 🍩
- Chati za waffle 🧇

> 💡 Tumia mifano ya ggplot2 katika somo hili kuchunguza seti ya data ya uyoga. Hifadhi ya Microsoft ya [Charticulator](https://github.com/microsoft/charticulator) imehifadhiwa kwenye kumbukumbu; mafunzo yake ya kihistoria si njia ya lazima wala inayodumishwa ya kujifunza.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Zifahamu uyoga wako 🍄

Anzisha R katika saraka ya somo hili ukiwa na `ggplot2` na `dplyr` tayari zimesakinishwa; tazama [mwongozo wa usanidi na uthibitishaji wa R](../README.md). Sampuli hizi dhahania za uyoga zinafundisha uchanganuzi, si utambuzi salama au uhalali wa kuliwa. Tuziingize:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Jedwali lenye data nzuri ya uchanganuzi limechapishwa:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Safu wima zinaeleza kategoria kwa kutumia maandishi. Ili kuchora uwiano, hesabu safu mlalo katika kila kategoria; huhitaji kuzipa majina ya kategoria nambari za kiholela. `names()` huorodhesha majina ya safu wima, si aina za data zake. Kwa chaguomsingi, `read.csv()` hubadilisha vistari katika majina ya safu wima kuwa nukta, ndiyo maana msimbo unatumia `cap.color` badala ya `cap-color`:

```r
names(mushrooms)
```

Matokeo ni:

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

Panga safu mlalo kulingana na safu wima ya `class` , kisha tumia `n()` kuhesabu sampuli katika kila kundi:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Chapisha muhtasari mpya `grouped`; safu mlalo za awali katika `mushrooms` zinaendelea kupatikana:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Ukifuata mpangilio uliowasilishwa katika jedwali hili ili kuunda lebo za kategoria za aina ya uyoga, unaweza kutengeneza chati ya pai. 

## Pai!

Chati ya **pai** hugawanya duara katika vipande vinavyolingana na idadi. Kategoria hizi mbili zinaunda jumla ya sampuli 8,124: 51.8% zinaweza kuliwa na 48.2% zina sumu. Weka jedwali karibu na chati ili wasomaji wasilazimike kukadiria thamani kutokana na pembe za vipande.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Haya basi, chati ya pai inayoonyesha uwiano wa data hii kulingana na aina hizi mbili za uyoga. Ni muhimu sana kuweka lebo katika mpangilio sahihi, hasa hapa, kwa hiyo hakikisha unathibitisha mpangilio uliotumika kuunda safu ya lebo!

![chati ya pai](../../../../../translated_images/sw/pie1-wb.685df063673751f4.webp)

## Donati!

Chati ya pai inayoonekana kuvutia zaidi kidogo ni chati ya donati, ambayo ni chati ya pai yenye tundu katikati. Hebu tuangalie data yetu kwa kutumia njia hii.

Angalia makazi mbalimbali ambako uyoga hukua:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Matokeo ni:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Hapa, unapanga data yako kulingana na makazi. Yameorodheshwa 7, kwa hiyo yatumie kama lebo za chati yako ya donati:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![chati ya donati](../../../../../translated_images/sw/donut-wb.34e6fb275da9d834.webp)

Msimbo huu unatumia ggplot2 pekee: safu wima zilizopangwa kwa mrundikano huwa pete katika viwianishi vya polar. Lebo zinatokana na safu wima ileile ya makazi kama hesabu.

Kwa kategoria saba, chati ya pau mlalo yenye lebo mara nyingi hurahisisha kulinganisha kuliko vipande vya duara. Weka jedwali la hesabu za makazi karibu na mojawapo ya chati hizo ili thamani zake ziendelee kupatikana bila kutegemea rangi.

Sasa kwa kuwa unajua jinsi ya kupanga data yako na kisha kuionyesha kama chati ya pai au donati, unaweza kuchunguza aina nyingine za chati. Jaribu chati ya waffle, ambayo ni njia nyingine tu ya kuchunguza kiasi.

## Waffle!

Chati ya waffle huonyesha uwiano kama gridi ya visanduku. Tunaweza kuitengeneza kwa kutumia ggplot2 ambayo tayari imepakiwa, bila kusakinisha kifurushi kingine wakati wa uchanganuzi.

Chagua sehemu ya data yako ya kupanga:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Tengeneza chati ya waffle kwa kuunda lebo na kisha kupanga data yako:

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

Mbinu ya salio kubwa zaidi huanza na vigae vizima, kisha hugawa vigae vilivyosalia kwa sehemu kubwa zaidi. Vigae vyote 1,000 kwa pamoja ni 100%; tofauti ya kila kategoria na sehemu yake halisi ni chini ya kigae kimoja. Majina ya rangi yamefungamanishwa na kategoria, si mpangilio unaodhaniwa.

![chati ya waffle](../../../../../translated_images/sw/waffle.aaa75c5337735a6e.webp)

Umejifunza njia tatu za kuonyesha sehemu za kitu kizima. Kabla ya kuchagua moja, hakikisha kategoria haziingiliani na kwamba hesabu zake zinajumlisha hadi jumla iliyotajwa. Hakikisha hesabu kamili zinapatikana, na utumie chati ya pau pale ambapo ulinganisho sahihi ni muhimu zaidi kuliko kuonyesha sehemu ya jumla.

## 🚀 Changamoto

Tumia ggplot2 kulinganisha hesabu za kategoria zilezile katika chati ya pai na chati ya pau. Dumisha lebo na rangi zilezile kwa kategoria, kisha eleza ni chati ipi inayorahisisha kulinganisha tofauti ndogo.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Marudio na Kujisomea

Wakati mwingine si dhahiri ni lini utumie chati ya pai, donati au waffle. Hapa kuna makala za kusoma kuhusu mada hii:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Fanya utafiti ili kupata maelezo zaidi kuhusu uamuzi huu mgumu.

## Zoezi

[Ijaribu katika Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->