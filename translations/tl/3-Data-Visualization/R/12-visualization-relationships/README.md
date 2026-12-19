# Paglalarawan sa mga Ugnayan: Lahat Tungkol sa Pulot 🍯

|![ Sketchnote ni [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/tl/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Paglalarawan sa mga Ugnayan – _Sketchnote ni [@nitya](https://twitter.com/nitya)_ |

Bilang pagpapatuloy sa ating mga halimbawang nakatuon sa kalikasan, suriin ang mga ugnayan ng produksyon ng pulot, dami ng kolonya, ani, at presyo gamit ang dataset na nagmula sa [Kagawaran ng Agrikultura ng Estados Unidos](https://www.nass.usda.gov/About_NASS/index.php). Mga estado at taon ang inilalarawan ng mga hanay, hindi mga uri ng pulot.

May laman ang dataset na 626 na obserbasyon ng estado/at taon mula 1998–2012. Itinatala ng mga column nito ang bilang ng kolonya, ani sa bawat kolonya, kabuuang produksyon, stock, presyo bawat libra, at halaga ng produksyon. Hindi lumilitaw ang bawat estado sa bawat taon.

Maaari mong itanong kung paano nag-iiba ang produksyon at presyo sa loob ng isang estado, o ihambing ang ani sa bawat kolonya sa pagitan ng mga estado. Sumasaklaw ang panahong ito sa mga ulat tungkol sa [karamdaman sa pagbagsak ng kolonya](https://npic.orst.edu/envir/ccd.html), ngunit walang direktang sukat ang dataset na ito para sa karamdamang iyon, sakit, o kalusugan ng mga indibidwal na bubuyog.

## [Pagsusulit bago ang lektura](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Gamitin ang `geom_point()` at `geom_line()` ng ggplot2 upang tuklasin ang [mga ugnayang estadistikal](https://ggplot2.tidyverse.org/). Magsimula sa mga indibidwal na obserbasyon, saka tahasang ibuod ang mga halagang kailangan para sa taunang linya.

## Mga scatterplot

Gumamit ng scatterplot upang ipakita kung paano nagbago ang presyo ng pulot taun-taon sa bawat estado. Maginhawang pinagsasama ng ggplot2, gamit ang `ggplot` at `geom_point`, ang datos ng mga estado at ipinapakita ang mga punto ng datos para sa kategoryal at numerikal na datos. 

Magsimula tayo sa pag-import ng datos:

Simulan ang R sa direktoryo ng araling ito na may naka-install nang `ggplot2` ; tingnan ang [gabay sa pag-setup at pagpapatunay ng R](../README.md). Saklaw ng 626 na obserbasyon ang 44 na estadong nag-ulat mula 1998–2012, na may pabagu-bagong saklaw bawat taon. Sinusukat ang produksyon sa libra, ang ani sa libra bawat kolonya, at ang mga presyo sa nominal na USD bawat libra (hindi isinasaayos ayon sa implasyon). Hindi matutukoy ng makasaysayang dataset na ito ang mga sanhi ng pagbabago sa kalusugan ng bubuyog o mailalarawan ang kasalukuyang kalagayan.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Mapapansin mong may ilang kawili-wiling column ang datos tungkol sa pulot, kabilang ang taon at presyo bawat libra. Suriin natin ang datos na ito, na pinangkat ayon sa estado sa U.S.:

| estado | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | taon |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Gumawa ng payak na scatterplot upang ipakita ang ugnayan ng presyo ng pulot bawat libra at ng estadong pinagmulan nito sa U.S. Tiyaking sapat ang taas ng `y` axis upang maipakita ang lahat ng estado:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![scatterplot 1](../../../../../translated_images/tl/scatter1.86b8900674d88b26.webp)

Ngayon, imapa ang taon sa tuloy-tuloy na iskala ng kulay upang ipakita kung kailan naitala ang bawat obserbasyon:

> ✅ Alamin ang tungkol sa mga iskala ng [viridis](https://ggplot2.tidyverse.org/reference/scale_viridis.html), na idinisenyo upang manatiling kapaki-pakinabang sa mga karaniwang uri ng kakulangan sa paningin ng kulay.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![scatterplot 2](../../../../../translated_images/tl/scatter2.4d1cbc693bad20e2.webp)

Suriin ang aktuwal na mga halaga ng isang estado sa halip na umasa lamang sa mga kulay. Mas mataas ang nominal na presyo sa Arizona sa dulo ng panahong ito kaysa sa simula, ngunit hindi ito tumataas bawat taon. Panatilihin ang talahanayan sa tabi ng tsart bilang madaling paraan upang makita muli ang mga eksaktong halaga:

| estado | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | taon |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Ang isa pang paraan ng pag-encode sa taon ay ang laki ng tuldok. Mas huling mga taon ang kinakatawan ng malalaking tuldok, hindi mas mataas na presyo; ipinapakita pa rin ng pahalang na posisyon ang presyo. Panatilihin ang legend ng laki upang maiba ang mga encoding na ito.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Makikita mong unti-unting lumalaki ang mga tuldok.

![scatterplot 3](../../../../../translated_images/tl/scatter3.722d21e6f20b3ea2.webp)

Makakatulong kaya ang mga pagbabago sa produksyon na ipaliwanag ang mga padron ng presyo? Isa itong tanong na dapat siyasatin, hindi isang konklusyon. Hindi sapat ang mga rekord na ito lamang upang ihiwalay ang epekto ng suplay, demand, implasyon, pagbabago sa pag-uulat, o mga salik sa kapaligiran. Magsimula sa paghahambing ng mga taunang buod.

## Mga line chart

Tanong: May malinaw bang taunang pagtaas sa presyo ng pulot bawat libra? Pinakamadali itong matutuklasan sa paggawa ng iisang line chart:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` ay hindi tinimbang na mean ng mga presyong iniulat ng mga estado, hindi pambansang presyong tinimbang ayon sa dami. `totalprod` at `numcol` ay mga kabuuang iniulat ng mga estado; `yieldpercol` ay kabuuang produksyon na hinati sa kabuuang bilang ng kolonya. `geom_line()` ikinokonekta ang mga tahasang taunang buod na ito nang walang pagpapakinis o confidence band. Hindi susukat ng kawalang-katiyakan tungkol sa pambansang kabuuan ang pagitan sa paligid ng mga mean ng estado.

Karaniwang tumataas ang mean na presyo ng mga estado sa kabuuan ng panahong ito, ngunit hindi ito tumataas bawat taon. Halimbawa, tumataas ito mula sa humigit-kumulang $1.37/bawat libra noong 2002 hanggang $1.49/bawat libra noong 2003, saka bumababa sa $1.28/bawat libra noong 2004. Nagbago rin ang bilang ng mga estadong nag-ulat mula 44 tungong 41 noong 2004.

![line chart 1](../../../../../translated_images/tl/line1.299b576fbb2a59e6.webp)

Tumaas o bumaba ba ang produksyon ng pulot ng mga estadong nag-ulat mula 2002 hanggang 2003? Ihambing ang mga taunang kabuuan:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![line chart 2](../../../../../translated_images/tl/line2.3b18fcda7176ceba.webp)

Tumaas ang produksyon mula 171,265,000 lb noong 2002 tungong 181,372,000 lb noong 2003, at 44 na estado ang nag-ulat sa dalawang taon. Parehong tumaas ang produksyon at mean na presyo ng mga estado sa panahong iyon; hindi inilalarawan ng payak na paliwanag na “mas kaunting produksyon ang nangangahulugan ng mas mataas na presyo” ang paghahambing na ito.

Hindi tinutukoy ng paghahambing na ito ang sanhi ng pagbabago sa presyo. Susunod, suriin ang mga obserbasyon sa antas ng estado upang makita kung aling mga padron ang natatago ng mga taunang kabuuan.

## Mga facet grid

Ang isang **facet grid** ay inuulit ang parehong tsart sa magkakahiwalay na panel para sa mga pangkat ng obserbasyon (dito, isang taon bawat panel). Gamitin ang parehong mga baryabol at iskala sa axis upang mas madaling makapaghambing. Ipinapakita ng ggplot2 ang bawat obserbasyon ng estado/bilang punto; huwag pagdugtungin ng linya ang magkakaibang estado dahil wala silang likas na pagkakasunod-sunod sa axis na ito.

Gumawa ng facet grid gamit ang `facet_wrap` gaya ng inirerekomenda ng [dokumentasyon ng ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

Sa biswalisasyong ito, maihahambing mo nang magkatabi ang ani sa bawat kolonya at ang bilang ng kolonya sa bawat taon, na nakabalot sa mga column nang tig-3:

![facet grid](../../../../../translated_images/tl/facet.491ad90d61c2a7cc.webp)

Maghanap ng mga estadong may di-pangkaraniwang dami ng kolonya o ani, at tiyakin sa talahanayan ang anumang puntong nais siyasatin. Hindi pinatutunayan ng magkakahawig na panel na walang nagbago sa mga kalagayan.

## Mga Dual-line Plot

Ang isang **line chart na may dalawang axis** ay may iisang pahalang na axis ngunit magkahiwalay na iskala sa patayong axis para sa bawat serye. Ang `par()` at `plot()` ng R ay nagbibigay-daan sa paghahambing ng kabuuang bilang ng kolonya at ani sa bawat kolonya, na magkaiba ang mga yunit. Basahin ang bawat linya ayon sa sarili nitong may-label na axis:


```r
old_par <- par(mar=c(5, 4, 4, 4) + 0.3)
plot(annual$year, annual$numcol, col="blue", type="l",
     xlab="Year", ylab="Reporting-state colonies")
par(new=TRUE)
plot(annual$year, annual$yieldpercol, col="red", type="l",
     axes=FALSE, xlab="", ylab="")
axis(side=4, at=pretty(range(annual$yieldpercol)))
mtext("Colony-weighted yield (lb)", side=4, line=3)
legend("topright", c("Total colonies", "Weighted yield"), col=c("blue", "red"), lty=1)
par(old_par)
```

![magkakapatong na plot](../../../../../translated_images/tl/dual-line.fc4665f360a54018.webp)

Magkakahiwalay na pinipili ang mga iskala ng dalawang axis; hindi nangangahulugan ng magkapantay na halaga o sanhi ang pagkrus ng mga ito. Subukan bilang alternatibo ang magkakahiwalay na plot na magkakahanay nang patayo. Nauna pa sa tahasang mga kabuuan at scatter facet ang mga makasaysayang larawan sa itaas: bigyang-kahulugan ang kasalukuyang code, ang panahong 1998–2012, at ang pabagu-bagong saklaw ng mga estadong nag-ulat, hindi ang kalusugan ng mga bubuyog sa kasalukuyan.

Sige, mga bubuyog, sige!

🐝❤️

## 🚀 Hamon

Sa araling ito, natutuhan mo ang ilan pang gamit ng mga scatterplot at line grid, kabilang ang mga facet grid. Hamunin ang sarili na gumawa ng facet grid gamit ang ibang dataset, marahil ay isa sa mga ginamit mo bago ang mga araling ito. Pansinin kung gaano katagal gawin ang mga ito at kung bakit kailangang pag-isipang mabuti kung ilang grid ang dapat iguhit gamit ang mga paraang ito.

## [Pagsusulit pagkatapos ng lektura](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Pagbabalik-aral at Sariling Pag-aaral

Maaaring simple o masalimuot ang mga line plot. Magbasa pa nang kaunti sa [dokumentasyon ng ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) tungkol sa iba't ibang paraang magagamit mo sa paggawa ng mga ito. Subukang pagandahin ang mga line chart na ginawa mo sa araling ito gamit ang iba pang paraang nakalista sa dokumentasyon.

## Takdang-aralin

[Sumisid sa bahay-pukyutan](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->