# Kuonyesha Mahusiano kwa Picha: Yote Kuhusu Asali 🍯

|![ Sketchnote ya [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/sw/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Kuonyesha Mahusiano kwa Picha - _Sketchnote ya [@nitya](https://twitter.com/nitya)_ |

Tukiendelea na mifano yetu inayolenga mazingira asilia, chunguza mahusiano kati ya uzalishaji wa asali, idadi ya makundi ya nyuki, mavuno na bei kwa kutumia seti ya data iliyotokana na [Idara ya Kilimo ya Marekani](https://www.nass.usda.gov/About_NASS/index.php). Safu zinaelezea majimbo na miaka, si aina za asali.

Seti ya data ina uchunguzi 626 wa jimbo/la ripoti na mwaka kuanzia 1998–2012. Safu zake zinarekodi idadi ya makundi ya nyuki, mavuno kwa kila kundi, jumla ya uzalishaji, akiba, bei kwa kila pauni na thamani ya uzalishaji. Si kila jimbo limeorodheshwa katika kila mwaka.

Unaweza kuuliza jinsi uzalishaji na bei zinavyobadilika ndani ya jimbo, au kulinganisha mavuno kwa kila kundi la nyuki kati ya majimbo. Kipindi hiki kinaingiliana na ripoti za [ugonjwa wa kuporomoka kwa makundi ya nyuki](https://npic.orst.edu/envir/ccd.html), lakini seti hii ya data haina vipimo vya moja kwa moja vya ugonjwa huo, magonjwa au afya ya nyuki mmoja mmoja.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Tumia za ggplot2 `geom_point()` na `geom_line()` kuchunguza [mahusiano ya takwimu](https://ggplot2.tidyverse.org/). Anza na uchunguzi mmoja mmoja, kisha fanya muhtasari wazi wa thamani zinazohitajika kwa mstari wa kila mwaka.

## Michoro ya mtawanyiko

Tumia mchoro wa mtawanyiko kuonyesha jinsi bei ya asali ilivyobadilika mwaka baada ya mwaka, kwa kila jimbo. ggplot2, kwa kutumia `ggplot` na `geom_point`, hupanga data ya majimbo kwa urahisi na kuonyesha nukta za data za data za kategoria na za nambari. 

Tuanze kwa kuingiza data:

Anzisha R katika saraka ya somo hili huku `ggplot2` ikiwa tayari imesakinishwa; tazama [mwongozo wa usanidi na uthibitishaji wa R](../README.md). Uchunguzi 626 unahusu majimbo 44 yaliyoripoti data katika kipindi cha 1998–2012, huku upatikanaji wa data ukitofautiana kwa mwaka. Uzalishaji hupimwa kwa pauni, mavuno kwa pauni kwa kila kundi la nyuki, na bei kwa USD ya kawaida kwa pauni (bila kurekebishwa kulingana na mfumuko wa bei). Seti hii ya kihistoria ya data haiwezi kubainisha visababishi vya mabadiliko ya afya ya nyuki au kuelezea hali za sasa.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Unaona kuwa data ya asali ina safu kadhaa za kuvutia, zikiwemo mwaka na bei kwa kila pauni. Tuchunguze data hii, tukiipanga kwa jimbo la Marekani:

| jimbo | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | mwaka |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Tengeneza mchoro rahisi wa mtawanyiko kuonyesha uhusiano kati ya bei kwa kila pauni ya asali na jimbo la Marekani ilikotoka. Fanya mhimili wa `y` uwe mrefu vya kutosha kuonyesha majimbo yote:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![mchoro wa mtawanyiko 1](../../../../../translated_images/sw/scatter1.86b8900674d88b26.webp)

Sasa weka mwaka kwenye kipimo cha rangi endelevu ili kuonyesha wakati ambapo kila uchunguzi ulirekodiwa:

> ✅ Jifunze kuhusu vipimo vya [viridis vinavyolingana na utambuzi wa rangi](https://ggplot2.tidyverse.org/reference/scale_viridis.html), vilivyoundwa ili viendelee kuwa na manufaa kwa watu wenye aina za kawaida za upungufu wa uwezo wa kuona rangi.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![mchoro wa mtawanyiko 2](../../../../../translated_images/sw/scatter2.4d1cbc693bad20e2.webp)

Angalia thamani halisi za jimbo badala ya kutegemea rangi pekee. Bei ya kawaida ya Arizona mwishoni mwa kipindi ni ya juu kuliko mwanzoni, lakini haiongezeki kila mwaka. Weka jedwali pamoja na chati ili iwe rahisi kurejelea thamani halisi:

| jimbo | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | mwaka |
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


Njia nyingine ya kuonyesha mwaka ni ukubwa wa nukta. Nukta kubwa zaidi zinawakilisha miaka ya baadaye, si bei za juu zaidi; nafasi ya mlalo bado inaonyesha bei. Weka ufafanuzi wa ukubwa ili kutofautisha namna hizi za uwasilishaji.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Unaweza kuona ukubwa wa nukta ukiongezeka taratibu.

![mchoro wa mtawanyiko 3](../../../../../translated_images/sw/scatter3.722d21e6f20b3ea2.webp)

Je, mabadiliko ya uzalishaji yanaweza kusaidia kueleza mifumo ya bei? Hili ni swali la kuchunguza, si hitimisho. Rekodi hizi pekee haziwezi kutenganisha athari za ugavi, mahitaji, mfumuko wa bei, mabadiliko ya uripoti au mazingira. Anza kwa kulinganisha muhtasari wa kila mwaka.

## Chati za mistari

Swali: Je, kuna ongezeko dhahiri la bei ya asali kwa kila pauni mwaka baada ya mwaka? Njia rahisi zaidi ya kuligundua ni kutengeneza chati moja ya mstari:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` ni wastani usio na uzani wa bei zilizoripotiwa na majimbo, si bei ya kitaifa yenye uzani. `totalprod` na `numcol` ni jumla za majimbo yaliyoripoti data; `yieldpercol` ni jumla ya uzalishaji iliyogawanywa kwa jumla ya makundi ya nyuki. `geom_line()` huunganisha muhtasari huu wa kila mwaka uliofafanuliwa waziwazi bila kulainisha data wala kutumia ukanda wa uaminifu. Kipindi cha kuzunguka wastani wa majimbo hakingepima kutokuwa na uhakika kuhusu jumla ya kitaifa.

Kwa ujumla, wastani wa bei za majimbo hupanda katika kipindi chote, lakini si kila mwaka. Kwa mfano, hupanda kutoka takribani $1.37/kwa pauni mwaka 2002 hadi $1.49/kwa pauni mwaka 2003, kisha hushuka hadi $1.28/kwa pauni mwaka 2004. Idadi ya majimbo yaliyoripoti data pia hubadilika kutoka 44 hadi 41 mwaka 2004.

![chati ya mstari 1](../../../../../translated_images/sw/line1.299b576fbb2a59e6.webp)

Je, uzalishaji wa asali katika majimbo yaliyoripoti data uliongezeka au kupungua kutoka 2002 hadi 2003? Linganisha jumla za kila mwaka:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![chati ya mstari 2](../../../../../translated_images/sw/line2.3b18fcda7176ceba.webp)

Uzalishaji huongezeka kutoka pauni 171,265,000 mwaka 2002 hadi pauni 181,372,000 mwaka 2003, huku majimbo 44 yakiripoti data katika miaka yote miwili. Uzalishaji na wastani wa bei za majimbo vilipanda katika kipindi hicho; maelezo rahisi ya “uzalishaji mdogo humaanisha bei ya juu” hayaelezi ulinganisho huu.

Ulinganisho huu haubainishi chanzo cha mabadiliko ya bei. Kisha, chunguza uchunguzi wa kila jimbo ili kuona mifumo inayofichwa na jumla za kila mwaka.

## Mielekeo ya paneli

A **mpangilio wa paneli** hurudia chati ileile katika paneli tofauti za makundi ya uchunguzi (hapa, paneli moja kwa kila mwaka). Tumia vigeu na mizani ileile ya mihimili ili kurahisisha ulinganisho. ggplot2 huonyesha kila uchunguzi wa jimbo/wa mwaka kama nukta; usiunganishe majimbo tofauti kwa mstari, kwa sababu hayana mpangilio wa asili kwenye mhimili huu.

Tengeneza mpangilio wa paneli kwa kutumia `facet_wrap` kama inavyopendekezwa na [hati za ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

Katika taswira hii, unaweza kulinganisha mavuno kwa kila kundi la nyuki na idadi ya makundi mwaka baada ya mwaka, kwa kuweka paneli kando kando na mpangilio wa safu wima ukiwa 3:

![mpangilio wa paneli](../../../../../translated_images/sw/facet.491ad90d61c2a7cc.webp)

Tafuta majimbo yenye idadi isiyo ya kawaida ya makundi ya nyuki au mavuno, kisha thibitisha nukta yoyote inayokuvutia kwa kuangalia jedwali. Paneli zinazoonekana kufanana hazithibitishi kuwa hali hazikubadilika.

## Chati za Mistari zenye Mihimili Miwili

Chati ya mstari yenye **mihimili miwili** hutumia mhimili mmoja wa mlalo lakini huipa kila mfululizo mizani yake ya wima. Vipengele vya R vya `par()` na `plot()` hukuwezesha kulinganisha jumla ya idadi ya makundi ya nyuki na mavuno kwa kila kundi, ambayo hutumia vipimo tofauti. Soma kila mstari kwa kutumia mhimili wake wenye lebo:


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

![chati zilizowekwa juu ya nyingine](../../../../../translated_images/sw/dual-line.fc4665f360a54018.webp)

Mihimili miwili hutumia mizani iliyochaguliwa kivyake; makutano yake hayamaanishi thamani zilizo sawa wala uhusiano wa kisababishi. Jaribu pia chati tofauti zilizopangwa wima. Picha za kihistoria hapo juu zilitangulia jumla zilizoainishwa waziwazi na mielekeo ya paneli za mtawanyiko: tafsiri msimbo wa sasa, kipindi cha 1998–2012 na mabadiliko ya majimbo yaliyoripoti data, wala si afya ya nyuki ya leo.

Nendeni, nyuki, nendeni!

🐝❤️

## 🚀 Changamoto

Katika somo hili, umejifunza zaidi kuhusu matumizi mengine ya michoro ya mtawanyiko na gridi za mistari, ikiwemo mielekeo ya paneli. Jipe changamoto ya kutengeneza mpangilio wa paneli kwa kutumia seti tofauti ya data, labda ile uliyotumia kabla ya masomo haya. Angalia inachukua muda gani kuitengeneza na kumbuka kuwa mwangalifu kuhusu idadi ya gridi unazohitaji kuchora kwa kutumia mbinu hizi.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Mapitio na Kujisomea

Michoro ya mistari inaweza kuwa rahisi au changamano sana. Soma kidogo katika [hati za ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) kuhusu njia mbalimbali za kuitengeneza. Jaribu kuboresha chati za mistari ulizotengeneza katika somo hili kwa kutumia mbinu nyingine zilizoorodheshwa kwenye hati.

## Kazi ya nyumbani

[Ingia ndani ya mzinga](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->