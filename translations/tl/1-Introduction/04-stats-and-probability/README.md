# Maikling Panimula sa Estadistika at Probabilidad

|![ Sketchnote ni [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tl/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Estadistika at Probabilidad - _Sketchnote ni [@nitya](https://twitter.com/nitya)_ |

Ang Teorya ng Estadistika at Probabilidad ay dalawang magkaugnay na sangay ng Matematika na mahalaga sa Agham ng Datos. Posibleng magtrabaho gamit ang datos nang walang malalim na kaalaman sa matematika, pero makabubuting malaman pa rin ang ilang pangunahing konsepto. Narito ang maikling panimulang makatutulong sa pagsisimula mo.

[![Panimulang Video](../../../../translated_images/tl/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Mga layunin sa pagkatuto at mga paunang kinakailangan

Gumamit ng mga average at grap upang ibuod ang datos, maingat na bigyang-kahulugan ang mga confidence interval at p-value, at ibukod ang linear na ugnayan sa sanhi-at-bunga. Sapat na para sa babasahing ito ang kaalaman sa aralin 03 at pangunahing aritmetika. Para magsanay sa Python, sundin ang [gabay sa pag-install](../../INSTALLATION.md) at patakbuhin ang pangunahing notebook mula sa direktoryong ito (ang takdang-aralin na sanggunian mula sa `solution`).

## [Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Probabilidad at mga Random na Baryabol

**Ang probabilidad** ay isang numerong nasa pagitan ng 0 at 1 na nagpapahayag kung gaano kalamang ang isang **kaganapan** Ito ay itinatakda bilang bilang ng mga positibong kinalabasan (na nagdudulot ng kaganapan), na hinahati sa kabuuang bilang ng mga kinalabasan, sa pag-aakalang magkakapantay ang posibilidad ng lahat ng kinalabasan. Halimbawa, kapag naghagis tayo ng diyis, 3/6 = 0.5.

Kapag pinag-uusapan natin ang mga kaganapan, gumagamit tayo ng **mga random na baryabol**. Halimbawa, ang random na baryabol na kumakatawan sa numerong makukuha sa paghagis ng diyis ay maaaring magkaroon ng mga halagang 1 hanggang 6. Ang hanay ng mga numerong 1 hanggang 6 ay tinatawag na **sample space**. Maaari nating pag-usapan ang probabilidad na magkaroon ng partikular na halaga ang isang random na baryabol, halimbawa P(X=3)=1/6.

Ang random na baryabol sa naunang halimbawa ay tinatawag na **discrete**, dahil mabibilang ang mga halaga sa sample space nito, ibig sabihin, magkakahiwalay ang mga halagang maaaring ilista. May mga pagkakataong saklaw ng mga tunay na numero, o ng buong hanay ng mga tunay na numero, ang sample space. Ang mga baryabol na ito ay tinatawag na **continuous**. Magandang halimbawa nito ang oras ng pagdating ng bus.

## Distribusyon ng Probabilidad

Para sa mga discrete na random na baryabol, madaling ilarawan ang probabilidad ng bawat kaganapan gamit ang isang function na P(X). Para sa bawat halaga *s* mula sa sample space *S* magbibigay ito ng numerong mula 0 hanggang 1, nang sa gayon ay 1 ang kabuuan ng lahat ng halaga ng P(X=s) para sa lahat ng kaganapan.

Ang pinakakilalang discrete na distribusyon ay ang **unipormeng distribusyon**, kung saan may N elemento ang sample space at magkakapantay ang probabilidad na 1/N para sa bawat isa sa mga ito. 

Mas mahirap ilarawan ang distribusyon ng probabilidad ng isang continuous na baryabol, na ang mga halaga ay mula sa isang pagitan [a,b], o mula sa buong hanay ng mga tunay na numero &Ropf;. Isaalang-alang ang oras ng pagdating ng bus. Sa katunayan, para sa bawat eksaktong oras ng pagdating *t*, ang probabilidad na eksaktong sa oras na iyon dumating ang bus ay 0!

> Alam mo na ngayon na nangyayari ang mga kaganapang may probabilidad na 0, at madalas pa! Hindi bababa sa tuwing dumarating ang bus!

Mapag-uusapan lamang natin ang probabilidad na mapasama ang isang baryabol sa isang takdang pagitan ng mga halaga, halimbawa P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). Sa ganitong kaso, inilalarawan ang distribusyon ng probabilidad sa pamamagitan ng isang **function ng densidad ng probabilidad** p(x), nang sa gayon

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/tl/probability-density.a8aad29f17a14afb.webp)
  
Tinatawag na **continuous uniform**, ang katumbas na continuous ng unipormeng distribusyon, at itinatakda ito sa isang may hangganang pagitan. Proporsiyonal sa haba l ang probabilidad na mapasama ang halagang X sa isang pagitan na may habang l, at umaabot ito sa 1.

Isa pang mahalagang distribusyon ang **normal na distribusyon**, na tatalakayin natin nang mas detalyado sa ibaba.

## Mean, Variance at Standard Deviation

Ipagpalagay na naobserbahan natin ang n halaga ng isang random na baryabol na X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. Ang mga ito ay may **mean** (o **aritmetikong average**) na (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Tinatawag ding **inaasahan**, ang mean ng populasyon, at isinusulat ito bilang **E**(X). Sa ilalim ng angkop na mga palagay tungkol sa pagsasampol, papalapit sa inaasahang halagang ito ang sample mean habang lumalaki ang sample; babalikan natin ang mga palagay na ito sa batas ng malalaking bilang.

> Maipakikita na para sa anumang discrete na distribusyon na may mga halagang {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} at mga katumbas na probabilidad na p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, magiging E ang inaasahan(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Para matukoy kung gaano kalawak ang pagkakakalat ng mga halaga, maaari nating kuwentahin ang variance &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, kung saan &mu; ang mean ng mga halaga ang tinutukoy. Tinatawag na &sigma; ang halagang ito **standard deviation**, at &sigma;<sup>2</sup> tinatawag namang **variance**.

Inilalarawan ng pormulang iyon ang variance ng mga naobserbahang halaga (ang default ng NumPy). Kapag tinatantiya ang variance ng populasyon mula sa isang sample, gamitin ang sample variance na may denominator na `n - 1`; ginagamit ng pandas `var()` at `std()` ang paraang ito bilang default. Mga squared unit ang unit ng variance; orihinal na unit naman ang unit ng standard deviation.

## Mode, Median at mga Quartile

Kung minsan, hindi sapat na kinakatawan ng mean ang isang halagang “karaniwan”: maaari itong mabago nang malaki ng ilang sukdulang obserbasyon. Ang **median** ay ang gitnang halaga kapag inayos na ang mga halaga; kung pares ang bilang ng mga obserbasyon, karaniwan nating kinukuha ang average ng dalawang gitnang halaga. Hindi bababa sa kalahati ng mga obserbasyon ay katumbas o mas mababa rito, at hindi bababa sa kalahati ay katumbas o mas mataas dito, kasama ang magkakapantay na halaga.

Para matulungan tayong maunawaan ang distribusyon ng datos, makatutulong na talakayin ang mga **quartile**:

* Ang unang quartile, o Q1, ay halagang nasa ibaba nito ang 25% ng datos
* Ang ikatlong quartile, o Q3, ay halagang nasa ibaba nito ang 75% ng datos

Maipakikita sa grap ang ugnayan ng median at mga quartile sa isang diagram na tinatawag na **box plot**:

<img src="../../../../translated_images/tl/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Dito rin natin kinukuwenta ang **interquartile range** IQR=Q3-Q1, at ang tinatawag na **mga outlier** —mga halagang nasa labas ng mga hangganan [Q1-1.5*IQR,Q3+1.5*IQR].

Ang **mode** ay ang halagang pinakamadalas maobserbahan at kapaki-pakinabang ito para sa kategoryang datos, gaya ng mga paboritong kulay. Kung itatalaga ang 1 sa pula at 2 sa asul, hindi inilalarawan ng mean ng mga code na iyon ang makahulugang paboritong kulay; mga arbitraryong label lamang ang mga code. Ang mode ang pinakapopular na kulay. Kung magtabla ang dalawa o higit pang kulay sa pinakamataas na bilang, maraming mode ang datos.

## Datos sa Tunay na Mundo

Kapag sinusuri natin ang datos mula sa tunay na buhay, kadalasan ay hindi ito basta mga random na baryabol, dahil hindi tayo nagsasagawa ng mga eksperimentong hindi alam ang magiging resulta. Halimbawa, isaalang-alang ang isang koponan ng mga manlalaro ng baseball at ang datos tungkol sa kanilang katawan, gaya ng taas, timbang at edad. Hindi talaga random ang mga numerong iyon, pero maaari pa rin nating gamitin ang parehong mga konseptong matematikal. Halimbawa, maaaring ituring na sunod-sunod na halagang nagmula sa isang random na baryabol ang sunod-sunod na timbang ng mga tao. Nasa ibaba ang mga timbang ng aktuwal na manlalaro ng baseball mula sa [Major League Baseball](http://mlb.mlb.com/index.jsp), na kinuha mula sa [dataset na ito](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (para sa kaginhawahan mo, unang 20 halaga lang ang ipinakita):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Paalala**: Para makita ang halimbawa ng paggamit sa dataset na ito, tingnan ang [kasamang notebook](notebook.ipynb). May ilan ding pagsasanay sa kabuuan ng araling ito, at maaari mong sagutan ang mga ito sa pamamagitan ng pagdaragdag ng ilang code sa notebook na iyon. Kung hindi ka sigurado kung paano gagamitin ang datos, huwag mag-alala—babalikan natin sa susunod ang pagtatrabaho sa datos gamit ang Python. Kung hindi mo alam kung paano magpatakbo ng code sa Jupyter Notebook, tingnan ang [artikulong ito](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Narito ang box plot na nagpapakita ng mean, median at mga quartile ng ating datos:

![Box Plot ng Timbang](../../../../translated_images/tl/weight-boxplot.1dbab1c03af26f8a.webp)

Dahil naglalaman ang ating datos ng impormasyon tungkol sa iba’t ibang **posisyon ng mga manlalaro**, maaari rin tayong gumawa ng box plot ayon sa posisyon—makatutulong ito para makita kung paano nagkakaiba ang mga halaga ng parameter sa bawat posisyon. Sa pagkakataong ito, titingnan natin ang taas:

![Box plot ayon sa posisyon](../../../../translated_images/tl/boxplot_byrole.036b27a1c3f52d42.webp)

Ipinahihiwatig ng diagram na ito na, sa sample na ito, mas matangkad sa karaniwan ang mga first baseman kaysa sa mga second baseman. Susuriin natin sa susunod ang pagkakaiba sa mas pormal na paraan, habang inilalahad ang mga palagay at limitasyon ng paghahambing na iyon.

> Makakatulong ang isang modelo ng probabilidad para mangatwiran tungkol sa mga obserbasyon, pero dapat nating isaalang-alang kung paano kinolekta ang datos. Maaaring magkakaugnay o hindi kumakatawan sa populasyon ang mga rekord. Hindi awtomatikong nagiging maaasahan ang isang prediksiyon dahil lamang gumamit ng pamamaraang estadistikal.

Para makita ang distribusyon ng ating datos, maaari tayong magplota ng grap na tinatawag na **histogram**. Magpapakita ang x-axis ng ilang magkakaibang pagitan ng timbang (na tinatawag na **mga bin**), at ipapakita naman ng vertical axis kung ilang beses napabilang ang sample ng ating random na baryabol sa isang partikular na pagitan. 

![Histogram ng datos mula sa tunay na mundo](../../../../translated_images/tl/weight-histogram.bfd00caf7fc30b14.webp)

Makikita sa histogram na ito na nakasentro ang lahat ng halaga sa isang tiyak na mean na timbang, at habang lumalayo tayo sa timbang na iyon, mas kaunti ang mga timbang na gayon ang halaga. Ibig sabihin, napakaliit ng posibilidad na lubhang naiiba sa mean na timbang ang timbang ng isang manlalaro ng baseball. Ipinakikita ng variance ng mga timbang kung gaano kalamang na lumihis ang mga ito mula sa mean.

> Maaaring magkaroon ng ibang mean at variance ang ibang populasyon, gaya ng mga estudyante sa unibersidad, **at ibang hugis ng distribusyon**. Hindi awtomatikong angkop sa populasyong iyon ang modelong sinanay gamit ang mga manlalaro ng baseball. Isa ito sa mga dahilan kung bakit dapat suriin kung sino ang kinakatawan sa isang dataset.
>
## Normal na Distribusyon

Karaniwan ang distribusyon ng mga timbang na nakita natin sa itaas, at sumusunod sa parehong uri ng distribusyon ang maraming sukat sa tunay na mundo, bagaman nagkakaiba ang mean at variance ng mga ito. Tinatawag na **normal na distribusyon**, ang distribusyong ito, at napakahalaga nito sa estadistika.

Kapaki-pakinabang na pagtatantiya ang normal na distribusyon para sa ilang sukat, pero hindi ito tuntuning sinusunod ng lahat ng sukat. Matapos tiyakin kung angkop ang pagtatantiyang ito, maaari tayong magsimulang gayahin ng mga timbang gamit ang naobserbahang mean at standard deviation:

```python
samples = np.random.normal(mean,std,1000)
``` 

Kung ipapakita natin sa histogram ang mga nabuong sample, makakakita tayo ng larawang halos kapareho ng ipinakita sa itaas. At kung dadagdagan natin ang bilang ng mga sample at bin, makagagawa tayo ng larawang mas malapit sa ideal na normal na distribusyon:

![Normal na Distribusyon na may mean=0 at std.dev=1](../../../../translated_images/tl/normal-histogram.dfae0d67c202137d.webp)

*Normal na Distribusyon na may mean=0 at std.dev=1*

## Mga Confidence Interval

Kapag pinag-uusapan natin ang mga timbang ng mga manlalaro ng baseball, ipinapalagay natin na may isang partikular na **random na baryabol na W** na tumutugma sa ideal na distribusyon ng probabilidad ng mga timbang ng lahat ng manlalaro ng baseball (na tinatawag na **populasyon**). Ang sunod-sunod na timbang natin ay tumutugma sa isang subset ng lahat ng manlalaro ng baseball na tinatawag nating **sample**. Isang kawili-wiling tanong: malalaman ba natin ang mga parameter ng distribusyon ng W, ibig sabihin, ang mean at variance ng populasyon?

Pinakamadaling sagot ang kuwentahin ang mean at variance ng ating sample. Gayunman, maaaring hindi tumpak na kumatawan sa buong populasyon ang ating random na sample. Kaya makatuwirang pag-usapan ang **confidence interval**.

> Ang isang **95% confidence interval** ay nalilikha ng pamamaraang maglalaman sa nakapirming mean ng populasyon sa humigit-kumulang 95% ng mga paulit-ulit at nagsasariling sample, kung natutugunan ang mga palagay nito. Hindi ito nangangahulugang nasa loob ng interval ang 95% ng mga manlalaro o may 95% na probabilidad na kasama sa nakuwentang interval ang mean.

Sa mga paulit-ulit na sample, nag-iiba ang sample mean at mga endpoint ng interval; hindi nag-iiba ang mean ng populasyon &mu; . Kailangan natin ng prosesong nagsasampol nang kumakatawan sa populasyon at ng angkop na mga palagay tungkol sa pagiging independent ng mga obserbasyon. Hindi maitatama ng makitid na interval ang pagkiling sa pagsasampol.

Gumagamit ang notebook ng **Student's t interval**. Para sa mga independent na obserbasyong may normal na distribusyon, sumusunod sa Student's t distribution ang standardized sample mean na gumagamit ng tinantiyang standard deviation. Para sa ibang populasyon, maaaring pagtatantiya lamang ito; suriin ang laki ng sample, skew at pagkakaugnay ng mga obserbasyon.

> **Kawili-wiling katotohanan**: ipinangalan ang Student distribution sa matematikong si William Sealy Gosset, na naglathala ng kaniyang papel gamit ang sagisag-panulat na “Student.” Nagtrabaho siya sa serbeserya ng Guinness at, ayon sa isa sa mga salaysay, ayaw ng kaniyang employer na malaman ng publiko na gumagamit sila ng mga pagsusuring estadistikal para matukoy ang kalidad ng mga hilaw na materyales.

positibong `(1+p)/2` quantile A ng t-distribution ni Student na may `n-1` degrees of freedom. Ang pagitan ay X&pm;A*D/&radic;n, kung saan ang X ay mean ng sample at ang D ay standard deviation ng sample.

> **Paalala**: Hindi rin natin tatalakayin ang mahalagang konsepto ng [degrees of freedom](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), na mahalaga kaugnay ng distribusyon ni Student. Sumangguni sa mas kumpletong mga aklat sa estadistika upang mas maunawaan ang konseptong ito.

May halimbawa ng pagkalkula ng confidence interval para sa timbang at taas sa [kasamang mga notebook](notebook.ipynb).

| p | Mean ng timbang |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Nasa libra ang mga timbang at nasa pulgada ang mga taas. Nakaimbak sa pinagsamang TSV ang **taas bago ang timbang**. Hindi natin isinama ang isang nawawalang timbang sa halip na mag-imbento ng halaga batay sa naunang manlalaro; 1,033 na naobserbahang timbang ang ginamit sa mga interval na ito.

Pansinin na habang tumataas ang posibilidad ng confidence, lalong lumalawak ang confidence interval. 

## Pagsusuri ng Hypothesis 

Sa dataset natin ng mga manlalaro ng baseball, may iba't ibang posisyon ng mga manlalaro, na maaaring ibuod sa ibaba (tingnan ang [kasamang notebook](notebook.ipynb) upang makita kung paano maaaring kalkulahin ang talahanayang ito):

| Posisyon | Taas | Timbang | Bilang |
|------|--------|--------|-------|
| Catcher | 72.723684 | 204.328947 | 76 |
| Designated_Hitter | 74.222222 | 220.888889 | 18 |
| First_Baseman | 74.000000 | 213.109091 | 55 |
| Outfielder | 73.010309 | 199.113402 | 194 |
| Relief_Pitcher | 74.374603 | 203.517460 | 315 |
| Second_Baseman | 71.362069 | 184.344828 | 58 |
| Shortstop | 71.903846 | 182.923077 | 52 |
| Starting_Pitcher | 74.719457 | 205.163636 | 221 |
| Third_Baseman | 73.044444 | 200.955556 | 45 |

Mapapansin natin na mas mataas ang mean ng taas ng mga manlalaro sa unang base kaysa sa mga nasa ikalawang base. Kaya maaari tayong matuksong maghinuha na **mas matangkad ang mga manlalaro sa unang base kaysa sa mga nasa ikalawang base**.

> Tinatawag na **hypothesis**, ang pahayag na ito dahil hindi natin alam kung totoo nga ang katotohanang ito o hindi.

Gayunman, hindi laging malinaw kung maaari nating gawin ang konklusyong ito. Batay sa talakayan sa itaas, alam nating may kaugnay na confidence interval ang bawat mean, kaya maaaring estadistikal na kamalian lamang ang pagkakaibang ito. Kailangan natin ng mas pormal na paraan upang subukan ang ating hypothesis.

Kalkulahin natin nang magkahiwalay ang mga confidence interval para sa taas ng mga manlalaro sa una at ikalawang base:

| Confidence | Mga manlalaro sa unang base | Mga manlalaro sa ikalawang base |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Hindi nagsasapawan ang mga ipinakitang interval, na nagpapahiwatig ng pagkakaiba. Hindi katumbas ng pagsusuri sa pagkakaiba ang paghahambing ng magkakahiwalay na interval, at wala sa dalawang paraang ito ang nagpapatunay ng pahayag tungkol sa bawat manlalaro o sa buong populasyon.

Sa mas pormal na paraan, ang problemang nilulutas natin ay alamin kung **magkapareho ang dalawang probability distribution**, o kung magkapareho man lamang ang mga parameter ng mga ito. Depende sa distribusyon, kailangan nating gumamit ng iba't ibang pagsusuri. Kung alam nating normal ang mga distribusyon natin, maaari nating gamitin ang **[t-test ni Student](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Dito, ginagamit natin ang **two-sample t-test ni Welch**, na hindi nagpapalagay na magkapareho ang mga variance ng populasyon. Ipinapalagay ng null hypothesis nito na magkapareho ang mean na taas ng dalawang populasyon. Ipinapakita ng t-statistic ang naobserbahang pagkakaiba ng mga mean kaugnay ng tinatayang standard error nito.

Ang `ttest_ind(..., equal_var=False)` ng SciPy ay nagbabalik ng t-statistic at two-sided p-value. Ang p-value ay posibilidad ng resultang kasing sukdulan o mas sukdulan pa kaysa sa naobserbahan, **kung ipagpapalagay na tama ang null hypothesis at natutupad ang mga palagay ng pagsusuri**, . Hindi ito ang posibilidad na totoo ang null hypothesis. Pumili ng antas ng kabuluhan bago magsagawa ng pagsusuri at iulat kapwa ang pagkakaiba sa pulgada at ang p-value.

Halimbawa, ganito ang mga resultang nakuha natin sa paghahambing ng taas ng mga manlalaro sa una at ikalawang base: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Katibayan ito laban sa magkaparehong mean na taas, batay sa mga palagay ng pagsusuri, dahil maliit ang p-value. Sa sample na ito, humigit-kumulang 2.64 pulgada ang lamang ng average na taas ng mga manlalaro sa unang base. Hindi pinatutunayan ng obserbasyonal na paghahambing na ito na sanhi ng pagkakaiba sa taas ang paglalaro sa isang posisyon.

May iba pang uri ng hypothesis na maaari nating gustuhing subukan, halimbawa:

* Suriin kung tugma ang naobserbahang datos sa isang tinukoy na distribusyon; hindi patunay ng distribusyong iyon ang hindi pagtanggi sa hypothesis.
* Subukan ang mean ng populasyon laban sa isang tinukoy na halaga
* Paghambingin ang mga mean ng ilang sample (hal., ano ang pagkakaiba ng antas ng kaligayahan sa iba't ibang pangkat ng edad)

## Batas ng Malalaking Bilang at Teorema ng Sentral na Limitasyon

Ipinapaliwanag ng **teorema ng sentral na limitasyon** kung bakit lumilitaw ang mga pagtatayang normal para sa mga average. Para sa mga obserbasyong magkakahiwalay at magkapareho ang distribusyon, na may hangganang mean &mu; at may hangganan at positibong variance &sigma;<sup>2</sup>, papalapit sa normal na distribusyon ang standardized mean ng sample habang lumalaki ang N. Kapag sapat na kalaki ang N, ang mean ng sample `(X₁ + ... + Xₙ)/N` ay tinatayang normal na may mean na &mu; at variance na &sigma;<sup>2</sup>/N.

> Tumutukoy ito sa distribusyon ng paulit-ulit na mga mean ng sample, hindi sa distribusyon ng mga orihinal na obserbasyon. Hindi ito naaangkop sa mga obserbasyong basta-basta umaasa sa isa't isa o sa mga distribusyong may walang-hanggang variance nang walang karagdagang kundisyon.

Iba naman ang **batas ng malalaking bilang** : sa ilalim ng angkop na mga palagay, lalong lumalapit ang mean ng sample sa &mu; habang lumalaki ang laki ng sample. Hindi nito ipinapangako ang eksaktong pagkakapantay sa isang may hangganang sample.

## Covariance at Correlation

Isa sa mga ginagawa ng Data Science ay paghahanap ng mga ugnayan sa pagitan ng datos. Sinasabi nating nagkakaugnay ang dalawang sequence **correlate** kapag magkahawig ang kilos ng mga ito sa parehong panahon, ibig sabihin, sabay silang tumataas/o sabay bumababa, o tumataas ang isang sequence habang bumababa naman ang isa pa, at kabaliktaran. Sa madaling salita, tila may ugnayan ang dalawang sequence.

> Hindi sapat ang correlation lamang upang patunayan ang ugnayang sanhi at bunga. Maaaring magbunga ng pagkakaugnay ang mga nakalilitong baryabol, epekto ng pagpili at pagkakataon. I-plot ang datos at suriin kung paano ito nakalap bago bigyang-kahulugan ang correlation.

 Sa matematika, ang pangunahing konseptong nagpapakita ng ugnayan sa pagitan ng dalawang random variable ay ang **covariance**, na kinakalkula nang ganito: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Kinakalkula natin ang paglihis ng bawat baryabol mula sa kani-kanilang mean, at pagkatapos ay minumultiply ang mga paglihis na iyon. Kung sabay ang paglihis ng dalawang baryabol, laging positibo ang produkto, kaya magdaragdag ito sa positibong covariance. Kung hindi sabay ang paglihis ng mga ito (ibig sabihin, bumababa ang isa sa ibaba ng average habang tumataas naman ang isa sa itaas ng average), palagi tayong makakakuha ng mga negatibong bilang, na magdaragdag sa negatibong covariance. Kung hindi magkakaugnay ang mga paglihis, halos sero ang kabuuan ng mga ito.

Nakadepende ang covariance sa mga yunit ng pagsukat. Kapag hinati ito sa parehong standard deviation, makukuha ang **Pearson correlation**, na nasa pagitan ng -1 at 1 kapag hindi sero ang variance ng parehong baryabol. Ipinapahiwatig ng mga halagang 1 at -1 ang perpektong positibo at negatibong linear na ugnayan; ang 0 ay nangangahulugang walang linear na ugnayan, **hindi kawalan ng pagkakadepende**. . Halimbawa, maaaring sero ang correlation ng X at X² para sa simetrikong distribusyon ng X kahit na nakadepende ang mga ito.

**Halimbawa**: Makakalkula natin ang correlation ng timbang at taas ng mga manlalaro ng baseball mula sa dataset na nabanggit sa itaas:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Bilang resulta, makukuha natin ang **correlation matrix** na ganito:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> Sa correlation matrix na C, ang C<sub>ij</sub> ay ang correlation sa pagitan ng mga baryabol na S<sub>i</sub> at S<sub>j</sub>. Ang mga entry sa dayagonal ay 1 kapag hindi sero ang variance ng baryabol at may sapat na wastong obserbasyon. Sa halip, maaaring hindi matukoy ang mga entry para sa mga column na pare-pareho ang halaga o kulang ang mga obserbasyon (`NaN`) .

Sa kaso natin, ipinahihiwatig ng halagang 0.53 na may kaunting correlation ang timbang at taas ng isang tao. Maaari rin nating iguhit ang scatter plot ng isang halaga laban sa isa pa upang makita ang ugnayan:

![Ugnayan sa pagitan ng timbang at taas](../../../../translated_images/tl/weight-height-relationship.3f06bde4ca2aba99.webp)

> Makakakita ng iba pang halimbawa ng correlation at covariance sa [kasamang notebook](notebook.ipynb).

## Konklusyon

Sa bahaging ito, natutuhan natin ang:

* mga pangunahing estadistikal na katangian ng datos, tulad ng mean, variance, mode at quartile
* iba't ibang distribusyon ng mga random variable, kabilang ang normal distribution
* kung paano hanapin ang correlation sa pagitan ng iba't ibang katangian
* kung paano gumamit ng mga estadistikal na pagsusuri upang suriin ang katibayan para sa mga hypothesis, nang hindi nag-aangking may patunay,
* kung paano kalkulahin ang mga confidence interval para sa isang random variable batay sa sample ng datos

Hindi ito tiyak na kumpletong listahan ng mga paksang saklaw ng probability at statistics, ngunit sapat na ito upang mabigyan ka ng magandang panimula sa kursong ito.

## 🚀 Hamon

Gamitin ang sample code sa notebook upang subukan ang iba pang mga hypothesis na: 

1. Mas matanda ang mga manlalaro sa unang base kaysa sa mga nasa ikalawang base
2. Mas matangkad ang mga manlalaro sa unang base kaysa sa mga nasa ikatlong base
3. Mas matangkad ang mga shortstop kaysa sa mga manlalaro sa ikalawang base

## [Pagsusulit pagkatapos ng leksiyon](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Pagrepaso at Sariling Pag-aaral

Napakalawak ng probability at statistics kaya nararapat itong magkaroon ng sarili nitong kurso. Kung nais mong palalimin ang pag-aaral ng teorya, maaari mong ipagpatuloy ang pagbabasa ng ilan sa mga sumusunod na aklat:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) mula sa New York University ay may magagandang tala para sa mga leksiyon [Probability and Statistics for Data Science](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (na mababasa online)
1. [Peter at Andrew Bruce. Practical Statistics for Data Scientists.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[sample code sa R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Statistics for Data Science](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[sample code sa R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Takdang-Aralin

[Maliit na Pag-aaral sa Diabetes](assignment.md)

## Mga Pasasalamat

Isinulat ang araling ito ni [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->