# Kuonyesha Usambazaji

|![ Mchoro wa muhtasari na [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sw/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Kuonyesha Usambazaji - _Mchoro wa muhtasari na [@nitya](https://twitter.com/nitya)_ |

Katika somo lililopita, ulichunguza thamani za mabawa zilizotiliwa shaka na kulinganisha makundi ya ndege kwa urefu. Hapa utachunguza jinsi vipimo vinavyosambaa katika spishi zilizoorodheshwa. Thamani inayotia shaka inahitaji kuchunguzwa; thamani potovu si lazima iwe kosa.

## [Jaribio kabla ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Chunguza seti ya data ya ndege

Njia nyingine ya kuchunguza data ni kuangalia usambazaji wake, au jinsi data inavyopangwa kwenye mhimili. Kwa mfano, huenda ungependa kujua usambazaji wa jumla wa upana wa juu zaidi wa mabawa au uzito wa juu zaidi wa mwili wa ndege wa Minnesota katika seti hii ya data. 

Hebu tugundue baadhi ya ukweli kuhusu usambazaji wa data katika seti hii ya data. Katika faili ya _notebook.ipynb_ iliyo kwenye mzizi wa folda hii ya somo, leta Pandas, Matplotlib na data yako:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Jina                         | Jina la Kisayansi         | Aina              | Oda        | Familia   | Jenasi       | Hali ya Uhifadhi | Urefu wa Chini | Urefu wa Juu | Uzito wa Chini wa Mwili | Uzito wa Juu wa Mwili | Upana wa Chini wa Mabawa | Upana wa Juu wa Mabawa |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Bata-mluzi mwenye tumbo jeusi | Dendrocygna autumnalis | Bata/Bukini/Ndege wa majini | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Bata-mluzi wa rangi ya manjano       | Dendrocygna bicolor    | Bata/Bukini/Ndege wa majini | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Bukini wa theluji                   | Anser caerulescens     | Bata/Bukini/Ndege wa majini | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Bukini wa Ross                 | Anser rossii           | Bata/Bukini/Ndege wa majini | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Bukini mwenye uso mweupe mkubwa  | Anser albifrons        | Bata/Bukini/Ndege wa majini | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


Kwa ujumla, unaweza kuona kwa haraka jinsi data inavyosambaa kwa kutumia grafu ya vitone kama tulivyofanya katika somo lililopita:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![urefu wa juu zaidi kwa oda](../../../../translated_images/sw/scatter-wb.9d98b0ed7f0388af.webp)

Kila nukta inawakilisha urefu wa juu zaidi wa spishi moja kwa sentimita, zilizopangwa kulingana na oda ya kibayolojia. Ili kuona ni spishi ngapi ziko ndani ya kila masafa ya kipimo, tumia histogramu.

## Kufanya kazi na histogramu

Histogramu **histogramu** hugawa thamani za nambari katika vipindi vinavyoitwa **mapipa**, kisha huhesabu uchunguzi katika kila kipindi. Tofauti na chati ya pau ya kategoria zilizopewa majina, mhimili wake wa mlalo hufuata kipimo cha nambari. Hapa, `kind='hist'` huchora histogramu ya uzito wa juu zaidi wa mwili; kila mstari huhesabu spishi moja, si ndege mmoja.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![usambazaji katika seti nzima ya data](../../../../translated_images/sw/dist1-wb.0d0cac82e2974fbb.webp)

Spishi nyingi zilizoorodheshwa zina uzito wa juu zaidi wa mwili ulio chini ya g 2,000. Jaribu mapipa 30 badala ya 10 ili kuona maelezo zaidi. Chaguo la mapipa hubadilisha mwonekano, si uchunguzi wa msingi:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![usambazaji katika seti nzima ya data wenye param ya mapipa makubwa zaidi](../../../../translated_images/sw/dist2-wb.2c0a7a3499b2fbf5.webp)

Usambazaji mzima **umepindapinda kuelekea kulia**: uchunguzi mwingi uko karibu na upande wa chini, huku mkia mrefu ukielekea kwenye uzito mkubwa zaidi. Ili kuchunguza spishi ndogo zaidi, chagua sehemu ndogo ya data—lakini eleza kichujio wazi, kwa sababu chati mpya haiwakilishi tena spishi zote.

Chagua spishi ambazo uzito wa juu zaidi wa mwili ni zaidi ya g 1 na chini ya g 60, kisha utumie mapipa 40:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![histogramu iliyochujwa](../../../../translated_images/sw/dist3-wb.64b88db7f9780200.webp)

✅ Ili kurudi kwenye usambazaji mzima, chora `birds['MaxBodyMass']` badala ya `filteredBirds['MaxBodyMass']`. Kuchagua safu wima na kuchuja safu ni shughuli tofauti.

Histogramu pia ina maboresho mazuri ya rangi na uwekaji lebo unayoweza kujaribu:

Histogramu ya **2D** hugawa mihimili miwili ya nambari katika mapipa ya mstatili. Rangi ya kila mstatili huonyesha idadi ya uchunguzi ulio katika jozi hiyo ya masafa. Linganisha uzito wa juu zaidi wa mwili kwa gramu na urefu wa juu zaidi kwa sentimita:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Upau wa rangi huonyesha idadi ya spishi, si nguvu ya uhusiano. Kagua mahali uchunguzi unapokusanyika, kisha hakikisha kama uhusiano unaoonekana unaendelea kuwepo unapobadilisha chaguo za mapipa.

![Chati ya 2D](../../../../translated_images/sw/2D-wb.ae22fdd33936507a.webp)

Kwa kawaida histogramu hufanya kazi vizuri kwa data ya nambari. Vipi ikiwa unahitaji kuona usambazaji kulingana na data ya maandishi? 

## Chunguza usambazaji wa data ya maandishi katika seti ya data 

Seti hii ya data pia ina taarifa nzuri kuhusu kategoria ya ndege, jenasi, spishi na familia yake, pamoja na hali yake ya uhifadhi. Hebu tuchunguze taarifa hii ya uhifadhi. Usambazaji wa ndege kulingana na hali yao ya uhifadhi ukoje?

> ✅ Katika seti ya data, vifupisho kadhaa vinatumika kueleza hali ya uhifadhi. Vifupisho hivi vinatoka kwenye [Makundi ya Orodha Nyekundu ya IUCN](https://www.iucnredlist.org/), shirika linaloorodhesha hali za spishi.
> 
> - CR: Hatarini Kutoweka Sana
> - EN: Hatarini Kutoweka
> - EX: Imetoweka
> - LC: Haina Wasiwasi Mkubwa
> - NT: Karibu Hatarini
> - VU: Inaweza Kuwa Hatarini

Panga upana wa chini wa mabawa wa nambari kulingana na hali ya uhifadhi. Tumia mipaka ileile ya mapipa kwa kila kundi ili idadi iweze kulinganishwa. Hapa tun **panga kwa tabaka** idadi: jumla ya urefu huhesabu spishi zote katika pipa hilo. Kinyume chake, **kuwekelea**, huchora pau zenye uwazi juu ya nyingine bila kujumlisha urefu wake. Mhimili wa y unaonyesha idadi, si upana wa mabawa wala uzito.

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![ulinganisho wa upana wa mabawa na hali ya uhifadhi](../../../../translated_images/sw/histogram-conservation-wb.3c40450eb072c14d.webp)

Sampuli iliyochujwa ina spishi 179 za LC, 10 za NT, 3 za VU na 1 ya EN; EX na CR hazina uchunguzi. Kwa hiyo, idadi ghafi huakisi hasa kundi la LC, si ushahidi kwamba upana wa mabawa unatabiri hali ya uhifadhi. Linganisha uwiano au vichujio vingine kabla ya kutoa hitimisho. Mchoro wa kihistoria hapo juu ulitengenezwa kabla ya toleo la pamoja lenye mapipa yanayofanana na upangaji kwa tabaka; chati yako ya sasa inapaswa kuwa na lebo na idadi zilizoainishwa kwenye msimbo.

## Grafu za msongamano

Makadirio ya **msongamano wa kiini (KDE)** huchora makadirio laini ya usambazaji wa nambari. Mhimili wake wa wima ni msongamano wa uwezekano, si idadi: eneo chini ya mkunjo uliosawazishwa ni 1. Hili halihusiani na msongamano wa idadi ya ndege, ambao ungehitaji kuhesabu ndege mmoja mmoja kwa kila eneo.

Ili kufanya kazi na grafu za msongamano, jifahamishe na maktaba mpya ya kuchora grafu, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Baada ya kupakia Seaborn, jaribu grafu rahisi ya msongamano:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Grafu ya msongamano](../../../../translated_images/sw/density1.8801043bd4af2567.webp)

Mkunjo huu unatoa muhtasari wa thamani zilezile za upana wa chini wa mabawa kama histogramu, lakini urefu wake hauwezi kulinganishwa moja kwa moja na pau ya idadi. Kama [nyaraka za Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) zinavyoeleza, ulainishaji unaweza kuficha muundo au kuendelea nje ya mipaka halali. Uchunguzi usio wa kawaida ni sababu ya kuchunguza data, si sababu ya kuiondoa moja kwa moja.

Sasa kadiria usambazaji wa uzito wa juu zaidi wa mwili. Hii hukadiria msongamano kutoka kwenye uchunguzi asilia; hailainishi urefu wa histogramu iliyopo:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![mstari wa uzito wa mwili uliolainishwa](../../../../translated_images/sw/density2.8e7647257060ff54.webp)

Kipimo cha **upana wa bendi** hudhibiti ulainishaji. Thamani ndogo ya `bw_adjust` huonyesha tofauti za karibu zaidi; thamani kubwa hulainisha zaidi. Hakuna mpangilio kati ya hii ulio sahihi zaidi moja kwa moja:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![mstari wa uzito wa mwili usiolainishwa sana](../../../../translated_images/sw/density3.84ae27da82f31e6b.webp)

✅ Soma kuhusu vigezo vinavyopatikana kwa aina hii ya grafu na ujaribu!

Linganisha usambazaji wa uzito wa mwili kulingana na oda ya kibayolojia. Kwa kutumia `common_norm=False`, eneo la mkunjo wa kila kundi ni 1, kwa hiyo unalinganisha maumbo badala ya ukubwa wa makundi. Weka jedwali la idadi kando ya grafu ili kuonyesha kiasi cha data kinachounga mkono kila mkunjo:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![uzito wa mwili kwa oda](../../../../translated_images/sw/density4.e9d6c033f15c500f.webp)

Unaweza pia kulinganisha vigezo viwili. Makadirio ya msongamano wa kiini (KDE) yanahitaji uchunguzi wa kutosha wenye utofauti. Hifadhi spishi zote kama nukta, lakini kadiria msongamano kwa makundi yenye angalau uchunguzi tano na kovariansi isiyo ya umoja (tofauti katika mielekeo yote miwili). Kizuizi hiki cha kufundishia hakihakikishi kutegemeka kwa takwimu.

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![msongamano mwingi, uliowekwa juu kwa juu](../../../../translated_images/sw/multi.56548caa9eae8d0f.webp)

Uchunguzi tatu vya spishi zilizo katika hatari ya kutoweka na uchunguzi mmoja wa spishi iliyo hatarini kutoweka vinaendelea kuonekana kama nukta, wala si mikunjo ya msongamano isiyotegemeka. Chunguza kama sampuli kubwa zaidi inaweza kuunga mkono mpangilio unaoonekana kabla ya kuutafsiri.

## 🚀 Changamoto

Tafuta mifano ya histogramu zinazotumika katika nyanja nyingine. Ni kipimo gani kinachoonyeshwa, kila pipa huhesabu nini, na upana wa pipa huathirije ujumbe? Chati changamani zaidi si lazima iwe na manufaa zaidi.

## [Jaribio baada ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Mapitio na Kujisomea

Katika somo hili, ulitumia Matplotlib na kuanza kufanya kazi na Seaborn ili kuonyesha chati za kisasa zaidi. Fanya utafiti kuhusu `kdeplot` katika Seaborn, “mkunjo endelevu wa msongamano wa uwezekano katika kipimo kimoja au zaidi”. Soma [nyaraka](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) ili kuelewa jinsi inavyofanya kazi.

## Kazi ya kufanya

[Tumia ujuzi wako](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->