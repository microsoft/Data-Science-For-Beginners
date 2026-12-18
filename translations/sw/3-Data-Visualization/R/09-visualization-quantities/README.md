# Kutazama Kiasi kwa Picha

|![Sketchnoti inayofupisha njia za kutazama kiasi kwa picha](../../../../../translated_images/sw/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Kutazama Kiasi kwa Picha - _Sketchnoti ya [@nitya](https://twitter.com/nitya)_ |

Katika somo hili, utatumia R kulinganisha vipimo na kuhesabu kategoria katika seti ya data ya spishi za ndege wa Minnesota. Kila moja ya safu 443 inaelezea spishi, si ndege mmoja mmoja wala utafiti wa idadi ya ndege. Pia utachunguza vipimo vinavyotiliwa shaka badala ya kudhani kuwa seti ya data iliyoandaliwa haina makosa.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Chunguza upana wa mabawa kwa kutumia ggplot2

Maktaba bora ya kuunda michoro na chati rahisi na changamano za aina mbalimbali ni [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Kwa ujumla, mchakato wa kuchora data kwa kutumia maktaba hizi unahusisha kutambua sehemu za dataframe yako unazotaka kulenga, kufanya mabadiliko yoyote yanayohitajika kwenye data hiyo, kuipa thamani za mhimili wa x na y, kuamua aina ya mchoro wa kuonyesha, kisha kuonyesha mchoro huo.

`ggplot2` hufuata [Sarufi ya Michoro](https://en.wikipedia.org/wiki/Ggplot2): njia ya kuelezea chati kama data, uwasilishaji wa kuona na tabaka. U **uunganishaji wa sifa za kuona** huunganisha safu wima na sifa ya kuona, kama vile nafasi ya mlalo au rangi. Aina ya **jiometri** hufafanua alama za kuchora, kama vile nukta, mistari au pau.

> ✅ Mchoro = Data + Sifa za Kuona + Jiometri
>
> - Data inarejelea seti ya data
> - Sifa za kuona huonyesha vigezo vitakavyochunguzwa (vigezo vya x na y)
> - Jiometri inarejelea aina ya mchoro (mchoro wa mstari, mchoro wa pau, n.k.)

Chagua jiometri inayofaa zaidi (aina ya mchoro) kulingana na data yako na simulizi unalotaka kueleza kupitia mchoro huo. 

> - Kuchanganua mienendo kwa muda: mstari
> - Kulinganisha thamani za kategoria: pau au safu wima
> - Kuonyesha jinsi sehemu zinavyohusiana na kitu kizima: duara
> - Kuonyesha usambazaji wa thamani za nambari: histogramu au mchoro wa kisanduku
> - Kuonyesha uhusiano kati ya vipimo viwili: mchoro wa mtawanyiko

✅ Unaweza pia kutazama [karatasi ya marejeo ya haraka](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) hii ya ggplot2.

## Unda mchoro wa mstari wa thamani za upana wa mabawa ya ndege

Fungua koni ya R huku saraka ya somo hili ikiwa saraka yako ya kufanya kazi, kisha leta seti ya data. Kabla ya kuanza, tayarisha R kwa kutumia `ggplot2` na `dplyr` kutoka kwenye chanzo cha vifurushi kilichoidhinishwa na taasisi yako. Hakuna mfano unaosakinisha vifurushi; tazama [maelekezo ya uthibitishaji wa R](../README.md).
> Dokezo: Seti ya data imehifadhiwa kwenye mzizi wa repo hii, ndani ya folda ya `/data` folda.

Tulete seti ya data na tukague safu zake za kwanza. Kazi ya R ya `head()` huonyesha safu sita kwa chaguomsingi; jedwali lililo hapa chini ni dondoo la safu tano.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Sehemu ya mwanzo ya data ina mchanganyiko wa maandishi na nambari:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Tuchore thamani za upana wa juu zaidi wa mabawa. Urefu na upana wa mabawa hupimwa kwa sentimita (cm), na uzito wa mwili kwa gramu (g), huku thamani zinazotiliwa shaka zikichunguzwa hapa chini.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Hapa, unapakia kifurushi ambacho tayari kimesakinishwa cha `ggplot2` kwa kutumia `library("ggplot2")`. `ggplot()` hufafanua seti ya data na vigezo vya mihimili; `geom_line()` huongeza mstari. Majina ya ndege si mfuatano wa wakati, kwa hiyo mstari huu wa kwanza ni uchunguzi wa thamani, si ushahidi wa mwelekeo.

![Mchoro wa mstari wa MaxWingspan](../../../../../translated_images/sw/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Unaona nini mara moja? Inaonekana kuna angalau thamani moja isiyo ya kawaida—huo ni upana mkubwa wa mabawa! Upana wa mabawa wa zaidi ya sentimita 2000 ni zaidi ya mita 20—je, Pterodactyl wanazurura Minnesota? Hebu tuchunguze.

Unaweza kupanga vipimo katika Excel ili kupata thamani hizi zisizo za kawaida. Hapa, endelea kuzichunguza moja kwa moja kwenye mchoro; usizirekebishe bila kukagua chanzo na vipimo.

Ongeza lebo kwenye mhimili wa x ili kuonyesha aina ya ndege husika:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Tunabainisha pembe katika `theme` na kubainisha lebo za mihimili ya x na y katika `xlab()` na `ylab()` mtawalia. Kifungu cha `ggtitle()` hutoa jina kwa grafu/mchoro.

![Mchoro wa mstari ulioboreshwa wa MaxWingspan](../../../../../translated_images/sw/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Hata lebo zikiwa zimezungushwa kwa digrii 45, bado ni nyingi mno kusomeka. Tujaribu mbinu tofauti: weka lebo kwa thamani zisizo za kawaida pekee na uziweke ndani ya chati. Unaweza kutumia mchoro wa mtawanyiko ili kupata nafasi zaidi ya kuweka lebo:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Kuna nini hapa? Umetumia `geom_point()` function kuchora nukta za mtawanyiko. Kwa hili, umeongeza lebo za ndege ambao walikuwa na `MaxWingspan > 500` na pia umeficha lebo kwenye mhimili wa x ili kurahisisha mchoro. 

Umegundua nini?

![Mchoro wa mtawanyiko wa MaxWingspan](../../../../../translated_images/sw/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Chuja data yako

Tai mwenye upara na falcon wa nyanda za juu wana vipimo vya upana wa mabawa vilivyoripotiwa kuwa vikubwa isivyo kawaida. Thamani **isiyo ya kawaida** ni thamani iliyo mbali na nyingi ya thamani nyingine; huenda ikatokana na kutolingana kwa vipimo, kosa la kurekodi au uchunguzi halisi. Chati pekee haiwezi kutuambia ni lipi. Unda dataframe tofauti yenye upana wa mabawa chini ya sentimita 500 ili kulinganisha thamani zilizosalia:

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

Tumeunda dataframe tofauti `birds_filtered` kwa mfano huu wa upana wa mabawa. Hifadhi data ya `birds` asili kwa ajili ya hesabu na vipimo vingine: upana wa mabawa unaotiliwa shaka haubatilishi kategoria au uzito wa ndege. Chunguza vipimo kwa kulinganisha na chanzo kabla ya kurekebisha au kuondoa uchunguzi.

![Mchoro wa mtawanyiko ulioboreshwa wa MaxWingspan](../../../../../translated_images/sw/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Sasa kwa kuwa ni rahisi kulinganisha upana wa mabawa uliosalia, rudi kwenye seti kamili ya data kwa maswali mengine.

Ingawa michoro ya mistari na ya mtawanyiko inaweza kuonyesha taarifa kuhusu thamani na usambazaji wa data, tunataka kufikiria kuhusu thamani zilizomo katika seti hii ya data. Unaweza kuunda vielelezo vinavyojibu maswali yafuatayo kuhusu kiasi:

> - Ni spishi ngapi zilizoorodheshwa katika kila kategoria ya ndege?
> - Ni spishi ngapi zilizoorodheshwa zenye kila hali ya uhifadhi iliyorekodiwa?
> - Ni spishi ngapi zilizoorodheshwa katika kila jenasi au oda (makundi ya uainishaji wa kibayolojia)?

## Chunguza chati za pau

Chati za pau zinafaa unapohitaji kuonyesha makundi ya data. Hebu tuchunguze kategoria za ndege zilizopo katika seti hii ya data ili kuona ni ipi inayopatikana zaidi kulingana na idadi.
Tuhesabu spishi katika seti ya data asili. Usijumlishe urefu, uzito na upana wa mabawa pamoja: vipimo vyake tofauti haviwezi kujumlishwa kwa maana.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Kazi ya [dplyr `count()` hurejesha](https://dplyr.tidyverse.org/reference/count.html) safu moja kwa kila kategoria. `geom_col()` hutumia hesabu hizi kuweka urefu wa pau. Jumla yake ni spishi zote 443.

Majina ya kategoria yamebanana kwenye mhimili wa mlalo. Tunaweza kuyafanya yasomeke kwa urahisi zaidi bila kubadilisha hesabu.

Kwa kuwa kuna kategoria nyingi, weka lebo zake kwenye mhimili wima na utumie pau za mlalo:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` huhesabu safu za kila kategoria, na `sort = TRUE` hupanga hesabu kuanzia kubwa zaidi hadi ndogo zaidi. Kuweka viwango vya factor hudumisha mpangilio huu wa kategoria kwenye chati. `coord_flip()` hubadilisha mihimili ili kutoa pau za mlalo.

![Urefu wa kategoria](../../../../../translated_images/sw/category-length.7e34c296690e85d6.webp)

Kategoria ya Bata/Bukini/na Ndege wa majini ndiyo yenye spishi nyingi zaidi zilizoorodheshwa: 45. Hii haimaanishi kuwa ina ndege wengi zaidi mmoja mmoja huko Minnesota; seti ya data haipimi wingi wa ndege. Jumuisha `birds_count` kama jedwali kando ya chati ili wasomaji waweze kupata thamani halisi bila kutegemea picha.

✅ Jaribu hesabu nyingine kwenye seti hii ya data. Kuna jambo lolote linalokushangaza?

## Kulinganisha data

Unaweza kujaribu ulinganisho tofauti wa data iliyowekwa katika makundi kwa kuunda mihimili mipya. Jaribu kulinganisha MaxLength ya ndege kulingana na kategoria yake:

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

Tunatoa muhtasari wa data ya `birds` asili kwa `Category`: urefu wa juu zaidi na urefu wa chini zaidi katika kila kategoria, kwa sentimita. Thamani hizi mbili za mwisho zinaweza kuwa za spishi tofauti; si kipimo cha masafa ya ndege mmoja.

![kulinganisha data](../../../../../translated_images/sw/comparingdata.f486a450d61c7ca5.webp)

Linganisha thamani hizo na matarajio yako kuhusu ndege hawa, lakini kagua jedwali kabla ya kukubali matokeo. Chati inayoonekana kuwa ya kuaminika si uthibitisho kwamba vipimo vya msingi ni sahihi.

Unaweza kuunda vielelezo vya kuvutia zaidi vya chati za pau kwa kuweka data juu ya data nyingine. Hebu tuweke Urefu wa Chini na Urefu wa Juu pamoja kwa kategoria fulani ya ndege:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![thamani zilizowekwa juu ya nyingine](../../../../../translated_images/sw/superimposed-values.5363f0705a1da416.webp)

Pau ya buluu inaonyesha urefu wa juu zaidi uliorekodiwa katika kategoria hiyo; rangi ya chungwa inaonyesha urefu wa chini zaidi uliorekodiwa. Zimewekwa juu ya nyingine, hazijajumlishwa. Weka thamani hizi kwenye jedwali na ueleze rangi hizo ili wasomaji wasilazimike kukisia maana ya pau hizo mbili.

## 🚀 Changamoto

Seti hii ya data ya ndege ina taarifa nyingi kuhusu aina mbalimbali za ndege katika mfumo fulani wa ikolojia. Tafuta kwenye intaneti uone kama unaweza kupata seti nyingine za data zinazohusu ndege. Jizoeze kutengeneza chati na grafu za ndege hawa ili ugundue mambo ambayo hukuyajua.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Mapitio na Kujisomea

Umetumia `ggplot2` kutazama kiasi kwa picha. Kwa mazoezi ya hiari, chunguza maktaba nyingine ya vielelezo, kama vile [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) au [Plotly](https://github.com/plotly/plotly.R#readme), kisha linganisha jinsi inavyowasilisha data hiyo hiyo.

## Kazi ya nyumbani

[Mistari, Michoro ya Mtawanyiko na Pau](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->