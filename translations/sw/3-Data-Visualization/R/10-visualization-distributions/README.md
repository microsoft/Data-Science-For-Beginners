# Kuonyesha Usambazaji

|![Mchoro wa sketchnote unaofupisha usambazaji na histogramu](../../../../../translated_images/sw/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Kuonyesha Usambazaji - _Mchoro wa sketchnote wa [@nitya](https://twitter.com/nitya)_ |

Katika somo lililopita, ulichunguza thamani za kutiliwa shaka za upana wa mabawa na kulinganisha kategoria za ndege kwa urefu. Hapa utachunguza jinsi vipimo vinavyosambazwa miongoni mwa spishi zilizoorodheshwa. Thamani ya kutiliwa shaka inastahili kuchunguzwa; thamani potovu si kosa moja kwa moja.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Chunguza mkusanyiko wa data wa ndege

Njia nyingine ya kuchunguza data ni kuangalia usambazaji wake, au jinsi data inavyopangwa kwenye mhimili. Kwa mfano, unaweza kutaka kujifunza kuhusu usambazaji wa jumla wa upana wa juu zaidi wa mabawa au uzito wa juu zaidi wa mwili wa ndege wa Minnesota katika mkusanyiko huu wa data. 

Anzisha R katika saraka ya somo hili ukiwa na `ggplot2` tayari imesakinishwa (tazama [mwongozo wa usanidi na uthibitishaji wa R](../README.md)). Jumuisha ndege wote kwa histogramu za uzito wa mwili: kichujio cha somo la 09 cha upana wa mabawa pekee hakitumiki kwa uzito.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Jina                         | Jina la kisayansi         | Kategoria              | Oda        | Familia   | Jenasi       | Hali ya uhifadhi | Urefu wa chini | Urefu wa juu | Uzito wa chini wa mwili | Uzito wa juu wa mwili | Upana wa chini wa mabawa | Upana wa juu wa mabawa |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Bata-buswitusi mwenye tumbo jeusi | Dendrocygna autumnalis | Bata/Bukini/Ndege wa majini | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Bata-buswitusi wa rangi ya hudhurungi       | Dendrocygna bicolor    | Bata/Bukini/Ndege wa majini | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Bukini wa theluji                   | Anser caerulescens     | Bata/Bukini/Ndege wa majini | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Bukini wa Ross                 | Anser rossii           | Bata/Bukini/Ndege wa majini | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Bukini mwenye paji la uso jeupe mkubwa  | Anser albifrons        | Bata/Bukini/Ndege wa majini | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Kwa ujumla, unaweza kuangalia haraka jinsi data inavyosambazwa kwa kutumia mchoro wa mtawanyiko kama tulivyofanya katika somo lililopita:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![urefu wa juu zaidi kwa oda](../../../../../translated_images/sw/max-length-per-order.e5b283d952c78c12.webp)

Kila nukta inawakilisha urefu wa juu zaidi wa spishi moja, kwa sentimita, zikiwa zimepangwa kwa oda ya kibayolojia. Ili kuona ni spishi ngapi ziko ndani ya kila masafa ya kipimo, tumia histogramu.

## Kufanya kazi na histogramu

A **histogramu** hugawanya thamani za nambari katika vipindi vinavyoitwa **vipindi**, kisha huhesabu vielezi katika kila kipindi. Tofauti na chati ya pau ya kategoria zilizopewa majina, mhimili wake wa mlalo hufuata kipimo cha nambari. Katika ggplot2, `geom_histogram()` huchora pau hizi. Hapa, kila safu huhesabu spishi moja, si ndege mmoja.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![usambazaji katika mkusanyiko wote wa data](../../../../../translated_images/sw/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Spishi nyingi zilizoorodheshwa zina uzito wa juu zaidi wa mwili ulio chini ya g 2,000. Jaribu vipindi 30 badala ya 10 ili kuona maelezo zaidi. Chaguo la vipindi hubadilisha mwonekano, si vielezi vya msingi:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![usambazaji wa vipindi 30](../../../../../translated_images/sw/distribution-30bins.6a3921ea7a421bf7.webp)

Usambazaji wote **umejipinda kuelekea kulia**: vielezi vingi viko karibu na mwisho wa chini, huku mkia mrefu ukielekea kwenye uzito mkubwa zaidi. Ili kuchunguza spishi ndogo zaidi, chagua sehemu ndogo ya data—lakini eleza kichujio waziwazi, kwa sababu chati mpya haiwakilishi tena spishi zote.

Chuja data yako ili kupata ndege tu ambao uzito wao wa juu zaidi wa mwili ni zaidi ya gramu 1 na chini ya gramu 60, kisha uonyeshe vipindi 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![histogramu iliyochujwa](../../../../../translated_images/sw/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Ili kurudi kwenye spishi zote 443, tumia `data=birds` badala ya `data=birds_filtered_1`. Tumia `aes(x=MaxBodyMass)` ili kuchagua kipimo kilekile.

Histogramu pia inatoa maboresho mazuri ya rangi na uwekaji wa lebo ya kujaribu:

A **histogramu ya pande mbili** hugawanya mihimili miwili ya nambari katika vipindi vya mstatili. Rangi ya kila mstatili huonyesha ni vielezi vingapi vilivyo katika jozi hiyo ya masafa. Linganisha uzito wa juu zaidi wa mwili kwa gramu na urefu wa juu zaidi kwa sentimita:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Kipimo cha rangi huonyesha idadi ya spishi, si nguvu ya uhusiano. Chunguza mahali vielezi vinapokusanyika, kisha hakikisha kama uhusiano unaoonekana bado upo unapobadilisha chaguo la vipindi.

![mchoro wa pande mbili](../../../../../translated_images/sw/2d-plot.c504786f439bd7eb.webp)

Histogramu hufanya kazi vizuri kwa kawaida na data ya nambari. Je, ukihitaji kuona usambazaji kulingana na data ya maandishi? 

## Chunguza usambazaji wa data ya maandishi katika mkusanyiko wa data 

Mkusanyiko huu wa data pia una taarifa nzuri kuhusu kategoria ya ndege na jenasi, spishi na familia yake, pamoja na hali yake ya uhifadhi. Tuchunguze taarifa hii ya uhifadhi. Ndege husambazikaje kulingana na hali yao ya uhifadhi?

> ✅ Katika mkusanyiko wa data, vifupisho kadhaa hutumiwa kueleza hali ya uhifadhi. Vifupisho hivi vinatoka kwenye [Kategoria za Orodha Nyekundu ya IUCN](https://www.iucnredlist.org/), shirika linaloorodhesha hali za spishi.
> 
> - CR: Hatarini Kutoweka Sana
> - EN: Hatarini Kutoweka
> - EX: Imetoweka
> - LC: Haiko Hatarini
> - NT: Karibu Kutishiwa
> - VU: Hatarini

Panga upana wa chini wa mabawa kwa hali ya uhifadhi, ukitumia mipaka ya vipindi inayofanana. Histogramu iliyopangwa kwa safu huongeza hesabu kwa wima; histogramu iliyowekwa juu ya nyingine huchora pau zenye uwazi moja juu ya nyingine bila kuongeza urefu. Hifadhi misimbo ya hali ilivyo na panga lebo kwa majina, si kwa mpangilio wake wa bahati nasibu.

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

![ulinganisho wa upana wa mabawa na uhifadhi](../../../../../translated_images/sw/wingspan-conservation-collation.4024e9aa6910866a.webp)

Sehemu ndogo ya spishi 193 ina LC=179, NT=10, VU=3 na EN=1. Hesabu ghafi zinaakisi zaidi kundi la LC; hazithibitishi kuwa upana wa mabawa hutabiri hali ya uhifadhi. Picha za kihistoria zinaonyesha matoleo ya awali; tumia lebo na jumla za vipindi vya pamoja za msimbo wa sasa.

## Michoro ya msongamano

Makadirio ya **msongamano wa kiini (KDE)** huchora makadirio laini ya usambazaji wa nambari. Mhimili wake wima ni msongamano wa uwezekano, si hesabu: eneo lililo chini ya mkunjo uliosanifishwa ni 1. Hili halihusiani na msongamano wa idadi ya ndege, ambao ungehitaji hesabu ya ndege binafsi kwa kila eneo.

Tumia `geom_density()` kukadiria usambazaji wa upana wa chini wa mabawa:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![mchoro wa msongamano](../../../../../translated_images/sw/density-plot.675ccf865b76c690.webp)

Mkunjo huu unafupisha vielezi vilevile vya upana wa chini wa mabawa vilivyo kwenye histogramu, lakini urefu wake haulinganishwi moja kwa moja na pau za hesabu. Ulainishaji unaweza kuficha muundo au kuenea nje ya mipaka halali ya vipimo. Sasa kadiria usambazaji wa uzito wa juu zaidi wa mwili kutokana na vielezi vyake:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![msongamano wa uzito wa mwili](../../../../../translated_images/sw/bodymass-smooth.d31ce526d82b0a1f.webp)

Kipimo cha **upana wa bendi** hudhibiti ulainishaji. Thamani ndogo ya `adjust` huonyesha tofauti zaidi za eneo husika; thamani kubwa hulainisha zaidi. Hakuna mpangilio unaokuwa sahihi zaidi moja kwa moja:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![uzito wa mwili ulio lainishwa kidogo](../../../../../translated_images/sw/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Soma kuhusu vigezo vinavyopatikana kwa aina hii ya mchoro na ujaribu!

Linganisha usambazaji wa uzito wa mwili kwa oda ya kibayolojia. Mkunjo wa kila kundi una eneo la 1, kwa hiyo unalinganisha maumbo badala ya ukubwa wa makundi. Weka jedwali la hesabu kando ya mchoro ili kuonyesha kiasi cha data kinachounga mkono kila mkunjo:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Makundi yenye vielezi vinavyotofautiana visivyopungua vitano pekee ndiyo hupata mkunjo wa msongamano. Kizuizi hiki cha kufundishia huzuia kuweka mkunjo laini kwenye kielezi kimoja; si hakikisho la kitakwimu. Chunguza makundi madogo kwa kutumia nukta badala yake.
![uzito wa mwili kwa oda](../../../../../translated_images/sw/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Changamoto

Tafuta mifano ya histogramu zinazotumiwa katika taaluma nyingine. Ni kipimo gani kinachoonyeshwa, kila kipindi huhesabu nini, na upana wa kipindi huathirije simulizi? Chati changamano zaidi si lazima iwe na manufaa zaidi.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Mapitio na kujisomea

Umetumia `ggplot2` kulinganisha usambazaji wa nambari. Kwa mazoezi zaidi, chunguza `geom_density_2d()`, inayochora mistari ya kontua ya makadirio ya msongamano wa vigezo viwili vya nambari. Soma [nyaraka](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) na ulinganishe kontua hizo na mchoro wa mtawanyiko wa vielezi vilevile.

## Kazi ya nyumbani

[Tumia ujuzi wako](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->