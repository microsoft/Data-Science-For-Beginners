# Utangulizi Mfupi wa Takwimu na Uwezekano

|![ Mchoro wa muhtasari uliochorwa na [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sw/04-Statistics-Probability.cfc569d84a9f1867.webp)|
|:---:|
| Takwimu na Uwezekano - _Mchoro wa muhtasari uliochorwa na [@nitya](https://twitter.com/nitya)_ |

Nadharia ya Takwimu na Uwezekano ni maeneo mawili ya Hisabati yanayohusiana sana na yanayotumika sana katika Sayansi ya Data. Inawezekana kufanya kazi na data bila kuwa na uelewa wa kina wa hisabati, lakini bado ni bora kujua angalau dhana za msingi. Hapa tutatoa utangulizi mfupi utakaokusaidia kuanza.

[![Video ya Utangulizi](../../../../translated_images/sw/video-prob-and-stats.e4282e5efa2f2543.webp)](https://youtu.be/Z5Zy85g4Yjw)


## Malengo ya kujifunza na masharti ya awali

Tumia wastani na grafu kufupisha data, tafsiri vipindi vya kujiamini na thamani za p kwa uangalifu, na tofautisha uhusiano wa mstari na sababu. Kufahamu somo la 03 na hesabu za msingi kunatosha kwa usomaji huu. Kwa mazoezi ya Python, fuata [mwongozo wa usakinishaji](../../INSTALLATION.md) na uendeshe daftari kuu kutoka kwenye saraka hii (kazi ya rejea kutoka `solution`).

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/6)

## Uwezekano na Vigeu Nasibu

**Uwezekano** ni nambari kati ya 0 na 1 inayoonyesha uwezekano wa **tukio** kutokea. Hufafanuliwa kama idadi ya matokeo chanya (yanayosababisha tukio), ikigawanywa kwa jumla ya idadi ya matokeo, tukidhani kwamba matokeo yote yana uwezekano sawa. Kwa mfano, tunaporusha kete, uwezekano wa kupata nambari shufwa ni 3/6 = 0.5.

Tunapozungumzia matukio, tunatumia **vigeu nasibu**. Kwa mfano, kigeu nasibu kinachowakilisha nambari inayopatikana kwa kurusha kete kingechukua thamani kuanzia 1 hadi 6. Seti ya nambari kuanzia 1 hadi 6 huitwa **nafasi ya sampuli**. Tunaweza kuzungumzia uwezekano wa kigeu nasibu kuchukua thamani fulani, kwa mfano P(X=3)=1/6.

Kigeu nasibu katika mfano uliotangulia huitwa **kipevu**, kwa sababu kina nafasi ya sampuli inayohesabika, yaani kuna thamani tofauti zinazoweza kuorodheshwa. Kuna hali ambapo nafasi ya sampuli ni masafa ya nambari halisi, au seti nzima ya nambari halisi. Vigeu hivyo huitwa **endelevu**. Mfano mzuri ni muda ambao basi linafika.

## Mgawanyo wa Uwezekano

Kwa vigeu nasibu vipevu, ni rahisi kueleza uwezekano wa kila tukio kwa kutumia chaguo za kukokotoa P(X). Kwa kila thamani *s* kutoka kwenye nafasi ya sampuli *S* itatoa nambari kati ya 0 na 1, kiasi kwamba jumla ya thamani zote za P(X=s) kwa matukio yote itakuwa 1.

Mgawanyo kipevu unaojulikana zaidi ni **mgawanyo sare**, ambapo nafasi ya sampuli ina vipengele N, na kila kimoja kina uwezekano sawa wa 1/N. 

Ni vigumu zaidi kueleza mgawanyo wa uwezekano wa kigeu endelevu, ambacho thamani zake hutoka katika kipindi fulani [a,b], au seti nzima ya nambari halisi &Ropf;. Fikiria muda wa basi kufika. Kwa hakika, kwa kila muda kamili wa kufika *t*, uwezekano wa basi kufika hasa wakati huo ni 0!

> Sasa unajua kwamba matukio yenye uwezekano wa 0 hutokea, na hutokea mara nyingi sana! Angalau kila mara basi linapofika!

Tunaweza tu kuzungumzia uwezekano wa kigeu kuwa ndani ya kipindi fulani cha thamani, kwa mfano P(t<sub>1</sub>&le;X&lt;t<sub>2</sub>). Katika hali hii, mgawanyo wa uwezekano hufafanuliwa kwa **chaguo za kukokotoa za msongamano wa uwezekano** p(x), kiasi kwamba

![P(t_1\le X<t_2)=\int_{t_1}^{t_2}p(x)dx](../../../../translated_images/sw/probability-density.a8aad29f17a14afb.webp)
  
Kielelezo endelevu cha mgawanyo sare huitwa **mgawanyo sare endelevu**, ambao hufafanuliwa katika kipindi chenye ukomo. Uwezekano kwamba thamani ya X itaangukia katika kipindi chenye urefu l ni sawia na l, na huongezeka hadi kufikia 1.

Mgawanyo mwingine muhimu ni **mgawanyo wa kawaida**, ambao tutazungumzia kwa undani zaidi hapa chini.

## Wastani, Tofauti na Mkengeuko Sanifu

Tuseme tumeona thamani n za kigeu nasibu X: x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>n</sub>. **wastani** (au **wastani wa hesabu**) wao (x<sub>1</sub>+x<sub>2</sub>+...+x<sub>n</sub>)/n. Wastani wa idadi nzima pia huitwa **matumaini**, yanayoonyeshwa kwa **E**(X). Chini ya dhana zinazofaa kuhusu namna ya kuchukua sampuli, wastani wa sampuli hukaribia matumaini haya kadiri sampuli inavyoongezeka; tutarejea kwenye dhana hizo katika sheria ya idadi kubwa.

> Inaweza kuonyeshwa kwamba kwa mgawanyo wowote kipevu wenye thamani {x<sub>1</sub>, x<sub>2</sub>, ..., x<sub>N</sub>} na uwezekano unaolingana p<sub>1</sub>, p<sub>2</sub>, ..., p<sub>N</sub>, matumaini yatakuwa sawa na E(X)=x<sub>1</sub>p<sub>1</sub>+x<sub>2</sub>p<sub>2</sub>+...+x<sub>N</sub>p<sub>N</sub>.

Ili kubaini jinsi thamani zilivyosambaa, tunaweza kukokotoa tofauti &sigma;<sup>2</sup> = &sum;(x<sub>i</sub> - &mu;)<sup>2</sup>/n, ambapo &mu; ni wastani wa mfululizo huo. Thamani hiyo &sigma; huitwa **mkengeuko sanifu**, na &sigma;<sup>2</sup> huitwa **tofauti**.

Fomula hiyo hufafanua tofauti ya thamani tulizoziona (chaguo-msingi la NumPy). Unapokadiria tofauti ya idadi nzima kutokana na sampuli, tumia tofauti ya sampuli yenye kigawanyo `n - 1`; pandas `var()` na `std()` hutumia kanuni hii kwa chaguo-msingi. Tofauti ina vipimo vilivyoinuliwa kwa mraba; mkengeuko sanifu una vipimo vilevile vya awali.

## Hali, Mediani na Robo

Wakati mwingine wastani hauwakilishi ipasavyo thamani ya "kawaida": vipimo vichache vilivyo mbali na vingine vinaweza kuubadilisha sana. **Mediani** ni thamani ya katikati baada ya kupanga; idadi ya vipimo inapokuwa shufwa, kwa kawaida tunapata wastani wa thamani mbili za katikati. Angalau nusu ya vipimo viko chini yake au sawa nayo, na angalau nusu viko juu yake au sawa nayo, ikijumuisha thamani zinazolingana.

Ili kutusaidia kuelewa mgawanyo wa data, ni vizuri kuzungumzia **robo**:

* Robo ya kwanza, au Q1, ni thamani ambayo 25% ya data iko chini yake
* Robo ya tatu, au Q3, ni thamani ambayo 75% ya data iko chini yake

Kwa mchoro tunaweza kuonyesha uhusiano kati ya mediani na robo katika mchoro unaoitwa **mchoro wa kisanduku**:

<img src="../../../../translated_images/sw/boxplot_explanation.4039b7de08780fd4.webp" alt="Box Plot Explanation" width="50%">

Hapa pia tunakokotoa **masafa baina ya robo** IQR=Q3-Q1, na zile zinazoitwa **thamani za nje** - thamani zilizo nje ya mipaka [Q1-1.5*IQR,Q3+1.5*IQR].

Hali **ndiyo** thamani inayoonekana mara nyingi zaidi na ni muhimu kwa data za kategoria kama vile rangi zinazopendwa. Ikiwa nyekundu imepewa msimbo 1 na bluu msimbo 2, wastani wa misimbo hiyo hauonyeshi rangi inayopendwa kwa maana; misimbo hiyo ni lebo za kubuniwa tu. Hali ndiyo rangi inayopendwa na watu wengi zaidi. Ikiwa rangi mbili au zaidi zina idadi kubwa zaidi inayolingana, kuna hali nyingi.

## Data za Ulimwengu Halisi

Tunapochanganua data za maisha halisi, mara nyingi si vigeu nasibu kama hivyo, kwa maana kwamba hatufanyi majaribio yenye matokeo yasiyojulikana. Kwa mfano, fikiria timu ya wachezaji wa besiboli na data zao za miili, kama vile urefu, uzito na umri. Nambari hizo si nasibu hasa, lakini bado tunaweza kutumia dhana zilezile za kihisabati. Kwa mfano, mfululizo wa uzito wa watu unaweza kuchukuliwa kuwa mfululizo wa thamani zilizotolewa kutoka kwa kigeu fulani nasibu. Hapa chini kuna mfululizo wa uzito wa wachezaji halisi wa besiboli kutoka [Ligi Kuu ya Besiboli](http://mlb.mlb.com/index.jsp), uliochukuliwa kutoka [seti hii ya data](http://wiki.stat.ucla.edu/socr/index.php/SOCR_Data_MLB_HeightsWeights) (kwa urahisi wako, thamani 20 za kwanza pekee ndizo zimeonyeshwa):

```text
[180.0, 215.0, 210.0, 210.0, 188.0, 176.0, 209.0, 200.0, 231.0, 180.0, 188.0, 180.0, 185.0, 160.0, 180.0, 185.0, 197.0, 189.0, 185.0, 219.0]
```

> **Kumbuka**: Ili kuona mfano wa kufanya kazi na seti hii ya data, angalia [daftari linaloandamana nayo](notebook.ipynb). Pia kuna changamoto kadhaa katika somo hili, na unaweza kuzitatua kwa kuongeza msimbo kwenye daftari hilo. Ikiwa hujui jinsi ya kufanya kazi na data, usijali - tutarejea kwenye kufanya kazi na data kwa kutumia Python baadaye. Ikiwa hujui jinsi ya kuendesha msimbo katika Jupyter Notebook, angalia [makala hii](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

Huu hapa mchoro wa kisanduku unaoonyesha wastani, mediani na robo za data zetu:

![Mchoro wa Kisanduku wa Uzito](../../../../translated_images/sw/weight-boxplot.1dbab1c03af26f8a.webp)

Kwa kuwa data zetu zina taarifa kuhusu **majukumu**, tofauti ya wachezaji, tunaweza pia kuchora mchoro wa kisanduku kwa kila jukumu - utatusaidia kupata wazo la jinsi thamani za vigezo zinavyotofautiana kati ya majukumu. Safari hii tutazingatia urefu:

![Mchoro wa kisanduku kwa jukumu](../../../../translated_images/sw/boxplot_byrole.036b27a1c3f52d42.webp)

Mchoro huu unaonyesha kwamba wachezaji wa nafasi ya baseman wa kwanza katika sampuli hii ni warefu zaidi kwa wastani kuliko wale wa baseman wa pili. Baadaye tutapima tofauti hiyo kwa njia rasmi zaidi, huku tukieleza dhana na mipaka ya ulinganisho huo.

> Muundo wa uwezekano unaweza kutusaidia kutafakari kuhusu uchunguzi, lakini ni lazima tuzingatie jinsi data ilivyokusanywa. Rekodi zinaweza kutegemeana au zisiwe wakilishi. Kutumia mbinu ya takwimu hakufanyi utabiri uwe wa kuaminika moja kwa moja.

Ili kuona jinsi data zetu zilivyosambaa, tunaweza kuchora grafu inayoitwa **histogramu**. Mhimili wa X ungekuwa na vipindi kadhaa vya uzito (vinavyoitwa **madarasa**), na mhimili wima ungeonyesha idadi ya mara ambazo sampuli ya kigeu chetu nasibu ilikuwa ndani ya kipindi fulani. 

![Histogramu ya data za ulimwengu halisi](../../../../translated_images/sw/weight-histogram.bfd00caf7fc30b14.webp)

Kutokana na histogramu hii unaweza kuona kwamba thamani zote zimejikita karibu na uzito fulani wa wastani, na kadiri tunavyozidi kuondoka kwenye uzito huo, ndivyo uzito wa thamani hizo unavyopatikana mara chache zaidi. Yaani, kuna uwezekano mdogo sana kwamba uzito wa mchezaji wa besiboli utatofautiana sana na uzito wa wastani. Tofauti ya uzito huonyesha kiwango ambacho uzito unaweza kutofautiana na wastani.

> Idadi nyingine, kama vile wanafunzi wa chuo kikuu, inaweza kuwa na wastani na tofauti tofauti **na umbo**. Muundo uliofunzwa kwa wachezaji wa besiboli haufai moja kwa moja kwa idadi hiyo. Hii ni sababu mojawapo ya kuchunguza ni nani anayewakilishwa katika seti ya data.
>
## Mgawanyo wa Kawaida

Mgawanyo wa uzito tulioona hapo juu ni wa kawaida sana, na vipimo vingi kutoka ulimwengu halisi hufuata aina hiyo hiyo ya mgawanyo, lakini vikiwa na wastani na tofauti tofauti. Mgawanyo huu huitwa **mgawanyo wa kawaida**, na una nafasi muhimu sana katika takwimu.

Mgawanyo wa kawaida ni makadirio yenye manufaa kwa baadhi ya vipimo, si kanuni kwamba vipimo vyote huufuata. Baada ya kuthibitisha ukaribu wa makadirio hayo, tunaweza kuiga uzito kwa kutumia wastani na mkengeuko sanifu ulioonekana:

```python
samples = np.random.normal(mean,std,1000)
``` 

Tukichora histogramu ya sampuli zilizozalishwa tutaona mchoro unaofanana sana na ule ulioonyeshwa hapo juu. Na tukiongeza idadi ya sampuli na madarasa, tunaweza kutengeneza mchoro wa mgawanyo wa kawaida ulio karibu zaidi na ulio bora kabisa:

![Mgawanyo wa Kawaida wenye wastani=0 na mkengeuko sanifu=1](../../../../translated_images/sw/normal-histogram.dfae0d67c202137d.webp)

*Mgawanyo wa Kawaida wenye wastani=0 na mkengeuko sanifu=1*

## Vipindi vya Kujiamini

Tunapozungumzia uzito wa wachezaji wa besiboli, tunadhani kuna **kigeu nasibu W** kinacholingana na mgawanyo bora wa uwezekano wa uzito wa wachezaji wote wa besiboli (kinachoitwa **idadi nzima**). Mfululizo wetu wa uzito unalingana na sehemu ya wachezaji wote wa besiboli ambayo tunaiita **sampuli**. Swali la kuvutia ni, je, tunaweza kujua vigezo vya mgawanyo wa W, yaani wastani na tofauti ya idadi nzima?

Jibu rahisi zaidi lingekuwa kukokotoa wastani na tofauti ya sampuli yetu. Hata hivyo, sampuli yetu nasibu huenda isiwe wakilishi sahihi wa idadi nzima. Kwa hiyo ni jambo la maana kuzungumzia **kipindi cha kujiamini**.

> Kipindi cha **kujiamini cha 95%** hupatikana kwa kutumia utaratibu ambao, chini ya dhana zake, ungejumuisha wastani usiobadilika wa idadi nzima katika takriban 95% ya sampuli huru zinazochukuliwa mara kwa mara. Haimaanishi kwamba 95% ya wachezaji wako ndani ya kipindi hicho au kwamba kipindi kilichokokotolewa tayari kina uwezekano wa 95% wa kuwa na wastani huo.

Katika sampuli zinazochukuliwa mara kwa mara, wastani wa sampuli na ncha za kipindi hubadilika; wastani wa idadi nzima &mu; haubadiliki. Tunahitaji mchakato wa kuchukua sampuli wakilishi na dhana zinazofaa za uhuru. Kipindi chembamba hakiwezi kurekebisha upendeleo katika uchukuaji sampuli.

Daftari linatumia **kipindi cha t cha Student**. Kwa uchunguzi huru unaofuata mgawanyo wa kawaida, wastani sanifu wa sampuli unaotumia mkengeuko sanifu uliokadiriwa hufuata mgawanyo wa t wa Student. Kwa idadi nyingine, huu unaweza kuwa ukadiriaji; chunguza ukubwa wa sampuli, mkengeuko wa mgawanyo na utegemezi.

> **Jambo la kuvutia**: Mgawanyo wa Student umepewa jina la mwanahisabati William Sealy Gosset, aliyechapisha makala yake kwa jina bandia la "Student". Alifanya kazi katika kiwanda cha pombe cha Guinness, na kwa mujibu wa mojawapo ya simulizi, mwajiri wake hakutaka umma kwa jumla ujue kwamba walikuwa wakitumia majaribio ya takwimu kubaini ubora wa malighafi.

Kwa kiwango cha uhakika p, chukua thamani chanya ya `(1+p)/2` kiasi A cha usambazaji wa t wa Student chenye `n-1` digrii za uhuru. Kipindi ni X&pm;A*D/&radic;n, ambapo X ni wastani wa sampuli na D ni mkengeuko sanifu wa sampuli.

> **Dokezo**: Pia tunaacha kujadili dhana muhimu ya [digrii za uhuru](https://en.wikipedia.org/wiki/Degrees_of_freedom_(statistics)), ambayo ni muhimu kuhusiana na usambazaji wa Student. Unaweza kurejelea vitabu kamili zaidi vya takwimu ili kuelewa dhana hii kwa undani zaidi.

Mfano wa kukokotoa kipindi cha uhakika cha uzito na urefu umetolewa katika [madaftari yanayoandamana](notebook.ipynb).

| p | Wastani wa uzito |
|-----|-----------|
| 0.85 | 201.69±0.94 |
| 0.90 | 201.69±1.08 |
| 0.95 | 201.69±1.28 |

Uzito umepimwa kwa pauni na urefu kwa inchi. Faili ya TSV iliyojumuishwa huhifadhi **urefu kabla ya uzito**. Tunaacha uzito mmoja ambao haupo badala ya kubuni thamani kutokana na mchezaji aliyetangulia; uzito 1,033 uliopimwa unachangia vipindi hivi.

Kumbuka kwamba kadiri uwezekano wa uhakika unavyokuwa mkubwa, ndivyo kipindi cha uhakika kinavyokuwa kipana. 

## Upimaji wa Nadharia 

Katika seti yetu ya data ya wachezaji wa besiboli, kuna nafasi mbalimbali za wachezaji, ambazo zinaweza kufupishwa kama ilivyo hapa chini (tazama [daftari linaloandamana](notebook.ipynb) ili kuona jinsi jedwali hili linavyoweza kukokotolewa):

| Nafasi | Urefu | Uzito | Idadi |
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

Tunaweza kuona kwamba wastani wa urefu wa wachezaji wa First_Baseman ni mkubwa kuliko ule wa wachezaji wa Second_Baseman. Hivyo, tunaweza kushawishika kuhitimisha kwamba **wachezaji wa First_Baseman ni warefu kuliko wachezaji wa Second_Baseman**.

> Kauli hii inaitwa **nadharia**, kwa sababu hatujui ikiwa ukweli huo ni sahihi au la.

Hata hivyo, si wazi kila mara ikiwa tunaweza kufikia hitimisho hili. Kutokana na mjadala hapo juu tunajua kwamba kila wastani una kipindi chake cha uhakika, na hivyo tofauti hii inaweza kuwa tu kosa la kitakwimu. Tunahitaji njia rasmi zaidi ya kupima nadharia yetu.

Tukokotoe vipindi vya uhakika kando kwa urefu wa wachezaji wa First_Baseman na Second_Baseman:

| Uhakika | Wachezaji wa First_Baseman | Wachezaji wa Second_Baseman |
|------------|---------------|----------------|
| 0.85 | 73.62..74.38 | 71.04..71.69 |
| 0.90 | 73.56..74.44 | 70.99..71.73 |
| 0.95 | 73.47..74.53 | 70.92..71.81 |

Vipindi vilivyoonyeshwa haviingiliani, jambo linalodokeza tofauti. Kulinganisha vipindi tofauti si sawa na kupima tofauti, na hakuna mojawapo ya mbinu hizi inayothibitisha dai kuhusu kila mchezaji au kila kundi la jumla.

Kwa rasmi zaidi, tatizo tunalotatua ni kuona ikiwa **usambazaji wawili wa uwezekano ni sawa**, au angalau wana vigezo sawa. Kulingana na usambazaji, tunahitaji kutumia majaribio tofauti kwa hilo. Tukijua kwamba usambazaji wetu ni wa kawaida, tunaweza kutumia **[jaribio la t la Student](https://en.wikipedia.org/wiki/Student%27s_t-test)**. 

Hapa tunatumia **jaribio la t la Welch la sampuli mbili**, ambalo halidhanii kwamba variansi za makundi ya jumla ni sawa. Nadharia tete yake ni kwamba wastani wa urefu wa makundi hayo mawili ya jumla ni sawa. Takwimu ya t huonyesha tofauti ya wastani iliyozingatiwa ikilinganishwa na kosa sanifu lake lililokadiriwa.

ya SciPy `ttest_ind(..., equal_var=False)` hurejesha takwimu ya t na thamani ya p ya pande mbili. Thamani ya p ni uwezekano, **tukichukulia kwamba nadharia tete na dhana za jaribio ni sahihi**, wa kupata matokeo yaliyo angalau makali kama yale yaliyoonekana. Si uwezekano kwamba nadharia tete ni sahihi. Chagua kiwango cha umuhimu kabla ya kufanya jaribio na uripoti tofauti kwa inchi pamoja na thamani ya p.

Kwa mfano, ulinganisho wetu wa urefu wa wachezaji wa First_Baseman na Second_Baseman unatupa matokeo yafuatayo: 

```python
from scipy.stats import ttest_ind

tval, pval = ttest_ind(df.loc[df['Role']=='First_Baseman',['Height']], df.loc[df['Role']=='Second_Baseman',['Height']],equal_var=False)
print(f"T-value = {tval[0]:.2f}\nP-value: {pval[0]}")
```

```text
T-value = 7.65
P-value: 9.137321189738925e-12
```

Thamani ndogo ya p ni ushahidi dhidi ya usawa wa wastani wa urefu chini ya dhana za jaribio. Katika sampuli hii, wastani wa urefu wa wachezaji wa First_Baseman ni takriban inchi 2.64 zaidi. Ulinganisho huu wa uchunguzi hauthibitishi kwamba kucheza nafasi fulani husababisha tofauti ya urefu.

Pia kuna aina nyingine tofauti za nadharia ambazo tunaweza kutaka kuzipima, kwa mfano:

* Kutathmini ikiwa data zilizozingatiwa zinaendana na usambazaji maalum; kushindwa kuikataa hakuthibitishi usambazaji huo.
* Kupima wastani wa kundi la jumla dhidi ya thamani maalum
* Kulinganisha wastani wa sampuli kadhaa (kwa mfano, tofauti ya viwango vya furaha kati ya vikundi tofauti vya umri ni ipi)

## Sheria ya Idadi Kubwa na Nadharia ya Kikomo cha Kati

Nadharia ya **kikomo cha kati** inaeleza kwa nini makadirio ya kawaida hutokea kwa wastani. Kwa uchunguzi huru wenye usambazaji unaofanana, wenye wastani wenye kikomo &mu; na variansi chanya yenye kikomo &sigma;<sup>2</sup>, wastani wa sampuli uliosanifishwa hukaribia usambazaji wa kawaida kadiri N inavyoongezeka. N inapokuwa kubwa vya kutosha, wastani wa sampuli `(X₁ + ... + Xₙ)/N` unakadiriwa kuwa wa kawaida wenye wastani wa &mu; na variansi ya &sigma;<sup>2</sup>/N.

> Hili linahusu usambazaji wa wastani wa sampuli zinazojirudiwa, si usambazaji wa uchunguzi wa awali. Halitumiki kwa uchunguzi wowote tegemezi au usambazaji wenye variansi isiyo na kikomo bila masharti ya ziada.

Sheria ya **idadi kubwa** ni matokeo tofauti: chini ya dhana zinazofaa, wastani wa sampuli hukaribia &mu; kadiri ukubwa wa sampuli unavyoongezeka. Haihakikishi usawa kamili katika sampuli yenye idadi finiti.

## Ushirikiano na Uhusiano

Mojawapo ya mambo ambayo Sayansi ya Data hufanya ni kutafuta mahusiano kati ya data. Tunasema kwamba mifuatano miwili **ina uhusiano** inapoonyesha tabia inayofanana kwa wakati mmoja, yaani ama inapanda/na kushuka kwa pamoja, au mfuatano mmoja unapanda wakati mwingine unashuka na kinyume chake. Kwa maneno mengine, inaonekana kuna uhusiano kati ya mifuatano hiyo miwili.

> Uhusiano pekee hauonyeshi kwamba kuna uhusiano wa kisababishi. Vigeu vinavyochanganya, athari za uteuzi na bahati vinaweza kusababisha uhusiano. Chora grafu ya data na uchunguze jinsi ilivyokusanywa kabla ya kutafsiri uhusiano.

 Kihisabati, dhana kuu inayoonyesha uhusiano kati ya vigeu viwili nasibu ni **ushirikiano**, ambao hukokotolewa hivi: Cov(X,Y) = **E**\[(X-**E**(X))(Y-**E**(Y))\]. Tunakokotoa mkengeuko wa kila kigeu kutoka kwa thamani yake ya wastani, kisha tunazidisha mikengeuko hiyo. Vigeu vyote viwili vinapokengeuka pamoja, matokeo ya kuzidisha yatakuwa chanya kila mara, hivyo jumla yake itatoa ushirikiano chanya. Ikiwa mikengeuko ya vigeu hivyo viwili hailingani (yaani kimoja kinapokuwa chini ya wastani huku kingine kikiwa juu ya wastani), tutapata nambari hasi kila mara, ambazo jumla yake itatoa ushirikiano hasi. Ikiwa mikengeuko hiyo haitegemeani, jumla yake itakuwa takriban sifuri.

Ushirikiano hutegemea vipimo vinavyotumika. Kugawa kwa mikengeuko sanifu yote miwili hutupa **uhusiano wa Pearson**, kati ya -1 na 1 pale vigeu vyote viwili vinapokuwa na variansi isiyo sifuri. Thamani za 1 na -1 huonyesha mahusiano ya mstari chanya na hasi kamili; 0 humaanisha hakuna uhusiano wa mstari, **si kutokutegemeana**. Kwa mfano, X na X² vinaweza kuwa na uhusiano wa sifuri kwa usambazaji linganifu wa X huku vikiwa tegemezi.

**Mfano**: Tunaweza kukokotoa uhusiano kati ya uzito na urefu wa wachezaji wa besiboli kutoka kwenye seti ya data iliyotajwa hapo juu:

```python
complete = df[['Weight', 'Height']].dropna()
print(complete.corr().to_numpy())
```

Matokeo yake, tunapata **matriki ya uhusiano** kama hii:

```text
[[1.         0.53188586]
 [0.53188586 1.        ]]
```

> Katika matriki ya uhusiano C, C<sub>ij</sub> ni uhusiano kati ya vigeu S<sub>i</sub> na S<sub>j</sub>. Thamani za ulalo ni 1 kigeu kinapokuwa na variansi isiyo sifuri na uchunguzi halali wa kutosha. Safu wima zisizobadilika au zenye uchunguzi usiotosha zinaweza kutoa thamani zisizobainishwa (`NaN`) badala yake.

Katika hali yetu, thamani ya 0.53 inaonyesha kwamba kuna uhusiano fulani kati ya uzito na urefu wa mtu. Tunaweza pia kuchora grafu ya mtawanyiko ya thamani moja dhidi ya nyingine ili kuona uhusiano huo kwa macho:

![Uhusiano kati ya uzito na urefu](../../../../translated_images/sw/weight-height-relationship.3f06bde4ca2aba99.webp)

> Mifano zaidi ya uhusiano na ushirikiano inapatikana katika [daftari linaloandamana](notebook.ipynb).

## Hitimisho

Katika sehemu hii, tumejifunza:

* sifa za msingi za kitakwimu za data, kama vile wastani, variansi, modi na robo
* usambazaji mbalimbali wa vigeu nasibu, ikiwemo usambazaji wa kawaida
* jinsi ya kupata uhusiano kati ya sifa mbalimbali
* jinsi ya kutumia majaribio ya kitakwimu kutathmini ushahidi wa nadharia, bila kudai uthibitisho,
* jinsi ya kukokotoa vipindi vya uhakika vya kigeu nasibu kwa kutumia sampuli ya data

Ingawa hii si orodha kamili ya mada zilizopo katika uwezekano na takwimu, inapaswa kutosha kukupa mwanzo mzuri wa kozi hii.

## 🚀 Changamoto

Tumia msimbo wa sampuli kwenye daftari kupima nadharia nyingine kwamba: 

1. Wachezaji wa First_Baseman ni wakubwa kiumri kuliko wachezaji wa Second_Baseman
2. Wachezaji wa First_Baseman ni warefu kuliko wachezaji wa Third_Baseman
3. Wachezaji wa Shortstop ni warefu kuliko wachezaji wa Second_Baseman

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/7)

## Marudio na Kujisomea

Uwezekano na takwimu ni mada pana sana kiasi kwamba inastahili kozi yake yenyewe. Ikiwa ungependa kuzama zaidi katika nadharia, unaweza kuendelea kusoma baadhi ya vitabu vifuatavyo:

1. [Carlos Fernandez-Granda](https://cims.nyu.edu/~cfgranda/) kutoka Chuo Kikuu cha New York ana mihadhara yenye maelezo mazuri [Uwezekano na Takwimu kwa Sayansi ya Data](https://cims.nyu.edu/~cfgranda/pages/stuff/probability_stats_for_DS.pdf) (inapatikana mtandaoni)
1. [Peter na Andrew Bruce. Takwimu za Kiutendaji kwa Wanasayansi wa Data.](https://www.oreilly.com/library/view/practical-statistics-for/9781491952955/) [[msimbo wa sampuli katika R](https://github.com/andrewgbruce/statistics-for-data-scientists)]. 
1. [James D. Miller. Takwimu kwa Sayansi ya Data](https://www.packtpub.com/product/statistics-for-data-science/9781788290678) [[msimbo wa sampuli katika R](https://github.com/PacktPublishing/Statistics-for-Data-Science)]

## Kazi ya Nyumbani

[Utafiti Mdogo wa Kisukari](assignment.md)

## Shukrani

Somo hili limeandaliwa kwa ♥️ na [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->