# Kuonyesha Mahusiano: Yote Kuhusu Asali 🍯

|![ Mchoro wa sketchnote na [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sw/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Kuonyesha Mahusiano - _Mchoro wa sketchnote na [@nitya](https://twitter.com/nitya)_ |

Tukiendelea na mifano yetu inayolenga mazingira ya asili, chunguza mahusiano kati ya uzalishaji wa asali, idadi ya makundi ya nyuki, mavuno na bei kwa kutumia mkusanyiko wa data uliotokana na [Idara ya Kilimo ya Marekani](https://www.nass.usda.gov/About_NASS/index.php). Safu zinaeleza majimbo na miaka, si aina za asali.

Mkusanyiko huu wa data wa kihistoria una rekodi 626 kutoka majimbo 44 ya Marekani kati ya 1998–2012, ukiwa na safu moja kwa kila jimbo lililoripoti kwa kila/mwaka. Kiasi cha data kinatofautiana kulingana na mwaka. Bei ni USD za kawaida kwa kila pauni (hazijarekebishwa kulingana na mfumuko wa bei); uzalishaji hupimwa kwa pauni na mavuno kwa pauni kwa kila kundi la nyuki. Rekodi hizi zinaweza kuonyesha uhusiano, lakini haziwezi kuthibitisha kilichosababisha mabadiliko katika afya ya nyuki wala kueleza hali za sasa.

Unaweza kuuliza jinsi uzalishaji na bei zinavyotofautiana ndani ya jimbo, au kulinganisha mavuno kwa kila kundi la nyuki kati ya majimbo. Kipindi hiki kinaingiliana na ripoti za [ugonjwa wa kuporomoka kwa makundi ya nyuki](https://npic.orst.edu/envir/ccd.html), lakini mkusanyiko huu wa data hauna vipimo vya moja kwa moja vya ugonjwa huo, magonjwa, au afya ya nyuki mmoja mmoja.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Katika somo hili, unaweza kutumia Seaborn, ambayo umewahi kutumia, kama maktaba nzuri ya kuonyesha mahusiano kati ya vigeu. Kinachovutia hasa ni matumizi ya `relplot` kitendaji kinachowezesha michoro ya mtawanyiko na michoro ya mistari kuonyesha haraka “[mahusiano ya kitakwimu](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)”, yanayomwezesha mwanasayansi wa data kuelewa vizuri zaidi jinsi vigeu vinavyohusiana.

## Michoro ya mtawanyiko

Tumia mchoro wa mtawanyiko kuonyesha jinsi bei ya asali ilivyobadilika mwaka baada ya mwaka katika kila jimbo. Seaborn, kwa kutumia `relplot`, hupanga data za majimbo kwa urahisi na kuonyesha nukta za data za data za kategoria na za nambari. 

Tuanze kwa kuleta data na Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Unaona kuwa data za asali zina safu kadhaa zinazovutia, zikiwemo mwaka na bei kwa kila pauni. Tuchunguze data hizi, zikiwa zimepangwa kulingana na jimbo la Marekani:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Unda mchoro wa msingi wa mtawanyiko ili kuonyesha uhusiano kati ya bei kwa kila pauni ya asali na jimbo la asili la Marekani. Fanya `y` mhimili uwe mrefu vya kutosha kuonyesha majimbo yote:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![mchoro wa mtawanyiko 1](../../../../translated_images/sw/scatter1.5e1aa5fd6706c5d1.webp)

Sasa, onyesha data zilezile kwa mpangilio wa rangi za asali ili kuonyesha jinsi bei inavyobadilika kadiri miaka inavyopita. Unaweza kufanya hivi kwa kuongeza kigezo cha ‘hue’ ili kuonyesha mabadiliko ya mwaka hadi mwaka:

> ✅ Kwa thamani zilizopangwa kama miaka, chagua ubao wa rangi mfululizo wenye mabadiliko yaliyo wazi kutoka rangi nyepesi hadi nyeusi. Tazama [mwongozo wa Seaborn wa ubao wa rangi](https://seaborn.pydata.org/tutorial/color_palettes.html). Weka ufunguo wa rangi na mbadala wa jedwali; rangi pekee haifikiki kwa kila msomaji.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![mchoro wa mtawanyiko 2](../../../../translated_images/sw/scatter2.c0041a58621ca702.webp)

Kagua thamani halisi za jimbo badala ya kutegemea rangi pekee. Bei ya kawaida ya Arizona ni ya juu zaidi mwishoni mwa kipindi kuliko mwanzoni, lakini haiongezeki kila mwaka:

| state | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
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


Njia nyingine ya kuwakilisha mwaka ni kutumia ukubwa wa nukta badala ya rangi. Nukta kubwa zaidi zinawakilisha miaka ya baadaye, si bei za juu zaidi; nafasi ya mlalo bado inaonyesha bei. Ufunguo wa ukubwa huwasaidia wasomaji kutofautisha njia hizi mbili za uwasilishaji:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Unaweza kuona ukubwa wa nukta ukiongezeka hatua kwa hatua.

![mchoro wa mtawanyiko 3](../../../../translated_images/sw/scatter3.3c160a3d1dcb36b3.webp)

Je, mabadiliko ya uzalishaji yanaweza kusaidia kueleza mifumo ya bei? Hili ni swali la kuchunguza, si hitimisho. Rekodi hizi pekee haziwezi kutenganisha athari za ugavi, mahitaji, mfumuko wa bei, mabadiliko ya kuripoti, au mazingira. Anza kwa kulinganisha muhtasari wa kila mwaka.

## Chati za mistari

Swali: Je, kuna ongezeko dhahiri la bei ya asali kwa kila pauni mwaka baada ya mwaka? Njia rahisi zaidi ya kubaini hilo ni kuunda chati moja ya mstari:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Bei ya wastani ya majimbo kwa ujumla huongezeka katika kipindi chote, lakini si kila mwaka. Kwa mfano, huongezeka kutoka takriban $1.37/pauni mwaka 2002 hadi $1.49/pauni mwaka 2003, kisha hushuka hadi $1.28/pauni mwaka 2004. Idadi ya majimbo yaliyoripoti pia hubadilika kutoka 44 hadi 41 mwaka 2004.

![chati ya mstari 1](../../../../translated_images/sw/line1.f36eb465229a3b1f.webp)

✅ Tunajumlisha data kwa uwazi kabla ya kuchora: `mean_price` ni wastani usio na uzani wa bei za majimbo yaliyoripoti, si bei ya kitaifa yenye uzani wa uzalishaji. `totalprod` na `numcol` ni jumla za majimbo yaliyoripoti. `yieldpercol` ni jumla ya uzalishaji iliyogawanywa kwa jumla ya makundi ya nyuki (mavuno yenye uzani wa idadi ya makundi ya nyuki). `estimator=None, errorbar=None` huzuia ujumlishaji wa pili au bendi ya kujiamini ya bootstrap. Kipindi kinachozunguka wastani wa majimbo hakitaonyesha kutokuwa na uhakika kuhusu jumla ya kitaifa. Tazama [mafunzo ya Seaborn kuhusu mahusiano](https://seaborn.pydata.org/tutorial/relational.html).

Je, uzalishaji wa asali katika majimbo yaliyoripoti uliongezeka au ulipungua kutoka 2002 hadi 2003? Linganisha jumla za kila mwaka:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![chati ya mstari 2](../../../../translated_images/sw/line2.a5b3493dc01058af.webp)

Uzalishaji unaongezeka kutoka pauni 171,265,000 mwaka 2002 hadi pauni 181,372,000 mwaka 2003, huku majimbo 44 yakiripoti katika miaka yote miwili. Uzalishaji na bei ya wastani ya majimbo viliongezeka katika kipindi hicho; maelezo rahisi ya kwamba “uzalishaji mdogo husababisha bei ya juu” hayaelezi ulinganisho huu.

Ulinganisho huu hautambui chanzo cha mabadiliko ya bei. Kisha, kagua rekodi za kila jimbo ili kuona mifumo inayofichwa na jumla za mwaka.

## Gridi za vipengele

A **gridi ya vipengele** hurudia chati ileile katika paneli tofauti za vikundi vya rekodi. Hapa, kila paneli inaonyesha mwaka mmoja kwa kutumia vigeu na mizani ileile ya shoka, hivyo kurahisisha ulinganisho. Paneli 15 za kila mwaka tayari ni nyingi: epuka kugawa kwa jimbo na mwaka kwa pamoja isipokuwa wasomaji bado wanaweza kufuatilia matokeo.

Unda gridi ya vipengele kwa kuendelea kutumia `relplot` kama ilivyopendekezwa na [nyaraka za Seaborn](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Kila nukta ni rekodi ya jimbo ya/mwaka. Usiunganishe majimbo tofauti kwa mstari: hayana mpangilio wa asili kwenye mhimili huu. Linganisha mavuno na idadi ya makundi ya nyuki kwa kila mwaka, kwa kutumia vipengele vitatu kwa kila safu:

![gridi ya vipengele](../../../../translated_images/sw/facet.6a34851dcd540050.webp)

Tafuta majimbo yenye idadi ya makundi ya nyuki au mavuno yasiyo ya kawaida kwa wingi, na uthibitishe nukta yoyote inayokuvutia kwa kutumia jedwali. Paneli zinazoonekana kufanana hazithibitishi kuwa hali hazikubadilika.

## Chati za Mistari zenye Mihimili Miwili

Chati ya **mstari yenye mihimili miwili** hutumia mhimili mmoja wa mlalo lakini kila mfululizo una kipimo chake cha mhimili wima. Kazi ya Matplotlib ya [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) inakuruhusu kulinganisha jumla ya idadi ya makundi ya nyuki na mavuno kwa kila kundi, ambavyo vina vipimo tofauti. Soma kila mstari kwa kutumia mhimili wake wenye lebo:

```python
fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(data=annual, x='year', y='numcol', ax=ax, estimator=None, errorbar=None,
             label='Reporting-state colonies', legend=False)
ax.set(xlabel='Year', ylabel='Total colonies', title='Honey production, 1998–2012')

ax2 = ax.twinx()
sns.lineplot(data=annual, x='year', y='yieldpercol', ax=ax2, color='r',
             estimator=None, errorbar=None, label='Colony-weighted yield', legend=False)
ax2.set_ylabel('Yield per colony (lb)')
ax.figure.legend();
```

![michoro iliyowekwa juu ya nyingine](../../../../translated_images/sw/dual-line.a4c28ce659603fab.webp)

Mihimili miwili ina mizani iliyochaguliwa kivyake: mistari kuvukana hakumaanishi kuwa thamani ni sawa au kuna uhusiano wa kisababishi. Jaribu chati tofauti zilizopangwa wima kama mbadala usioleta utata mwingi. Picha za kihistoria hapo juu zinaonyesha matoleo ya awali; mifano inayoweza kutekelezwa sasa inaonyesha jumla zilizo wazi za majimbo yaliyoripoti, mavuno yenye uzani, na vipengele vya mtawanyiko. Tafsiri kipindi cha 1998–2012 pekee na kagua `annual['states']` mabadiliko ya wigo wa data.

Nendeni, nyuki, nendeni!!

🐝❤️

## 🚀 Changamoto

Katika somo hili, umejifunza zaidi kuhusu matumizi mengine ya michoro ya mtawanyiko na gridi za mistari, zikiwemo gridi za vipengele. Jipe changamoto ya kuunda gridi ya vipengele kwa kutumia mkusanyiko tofauti wa data, labda ulioutumia kabla ya masomo haya. Angalia muda unaochukua kuziunda na uzingatie idadi ya gridi unazohitaji kuchora kwa kutumia mbinu hizi.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Marudio na Kujisomea

Michoro ya mistari inaweza kuwa rahisi au changamano sana. Soma kidogo katika [nyaraka za Seaborn](https://seaborn.pydata.org/generated/seaborn.lineplot.html) kuhusu njia mbalimbali za kuiunda. Jaribu kuboresha chati za mistari ulizounda katika somo hili kwa kutumia mbinu nyingine zilizoorodheshwa kwenye nyaraka.

## Kazi ya nyumbani

[Ingia ndani ya mzinga](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->