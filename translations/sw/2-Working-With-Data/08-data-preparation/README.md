# Kufanya kazi na Data: Maandalizi ya Data

|![ Mchoro wa sketchnote na [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sw/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Maandalizi ya Data - _Mchoro wa sketchnote na [@nitya](https://twitter.com/nitya)_ |

## [Jaribio la Kabla ya Somo](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Kulingana na chanzo chake, data ghafi inaweza kuwa na kutolingana kunakosababisha changamoto katika uchanganuzi na uundaji wa modeli. Kwa maneno mengine, data hii inaweza kuainishwa kuwa “chafu” na itahitaji kusafishwa. Somo hili linazingatia mbinu za kusafisha na kubadilisha data ili kushughulikia changamoto za data inayokosekana, isiyo sahihi au isiyokamilika. Mada zinazozungumziwa katika somo hili zitatumia Python na maktaba ya Pandas, na zitakuwa [zikionyeshwa katika daftari](notebook.ipynb) lililo ndani ya saraka hii.

Tumia mahitaji ya Python yaliyo kwenye mzizi na utekeleze kutoka kwenye saraka ya somo hili. Daftari hutoa kimakusudi `TypeError` wakati wa kujumlisha safu iliyo na `None`; soma maelezo, kisha endelea na kisanduku kinachofuata. Kisanduku hiki kimoja kimewekewa lebo ya `raises-exception` kwa ajili ya uthibitishaji wenye mipaka. Visanduku vya mazoezi vilivyo na maoni pekee na TODO ya mwisho ni kazi za mwanafunzi, si suluhisho zilizokamilishwa.

Weka safu wima zilizojazwa waziwazi, kwa mfano `df['age'] = df['age'].fillna(df['age'].median())`. Usitumie `df['age'].fillna(..., inplace=True)`: kubadilisha Series iliyochaguliwa hakuhakikishi kusasisha mzazi wake, hasa wakati wa kutumia pandas Copy-on-Write. Kujaza mbele/na kujaza nyuma hutumia `.ffill()` na `.bfill()`; vitumie tu wakati mpangilio wa safu una uhusiano wenye maana.

Kwa nakala zinazokaribiana, `.str.strip()` hupunguza nafasi za mwanzo na mwisho pekee; `.str.replace(r'\s+', ' ', regex=True).str.strip()` pia huondoa nafasi nyingi za ndani na kuziacha kuwa nafasi moja. Majina yanayolingana ni wagombea wa kukaguliwa, **si vitambulisho vya kipekee vya watu**. Daftari huashiria wagombea na kuhifadhi vitambulisho tofauti na rekodi za ununuzi badala ya kufuta watu kimyakimya.

## Malengo ya kujifunza na maarifa ya awali

Baada ya somo la 07, utakagua thamani zinazokosekana, utachagua na kutoa sababu za mkakati wa usafishaji, na kutofautisha rekodi rudufu na jina linaloweza kushirikiwa na mtu mwingine. Mazingira ya Python ya mzizi yana maktaba zinazohitajika; hakuna akaunti ya huduma inayohitajika. Hifadhi thamani asili na ueleze kila badiliko ili mtu mwingine aweze kukagua maamuzi yako.

## Umuhimu wa kusafisha data

- **Urahisi wa kutumia na kutumia tena**: Data inapopangwa na kusawazishwa ipasavyo, huwa rahisi kuitafuta, kuitumia na kuishiriki na wengine.

- **Ulinganifu**: Sayansi ya data mara nyingi huhitaji kufanya kazi na zaidi ya mkusanyiko mmoja wa data, ambapo mikusanyiko kutoka vyanzo tofauti inahitaji kuunganishwa. Kuhakikisha kwamba kila mkusanyiko wa data una usanifishaji unaofanana kutahakikisha kuwa data bado inafaa inapo katika mkusanyiko mmoja wa data.

- **Ubora wa modeli**: Usafishaji unaofaa unaweza kuboresha ubora wa modeli; kujaza thamani zinazokosekana au kufuta data bila sababu za kutosha kunaweza pia kuleta upendeleo. Jifunze hatua za uchakataji wa awali kwa kutumia data ya mafunzo pekee, na tathmini athari zake badala ya kudhani kuwa kila hatua ya usafishaji husaidia.

## Malengo na mikakati ya kawaida ya usafishaji

- **Kuchunguza mkusanyiko wa data**: Uchunguzi wa data, unaozungumziwa katika [somo la baadaye](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) unaweza kukusaidia kugundua data inayohitaji kusafishwa. Kuangalia thamani katika mkusanyiko wa data kunaweza kukupa matarajio ya jinsi sehemu iliyobaki itakavyoonekana, au kukupa wazo la matatizo yanayoweza kutatuliwa. Uchunguzi unaweza kujumuisha uulizaji wa msingi, taswira na uchukuaji wa sampuli.

-  **Uumbizaji**: Kulingana na chanzo, data inaweza kuwa na kutolingana kwa namna inavyowasilishwa. Hili linaweza kusababisha matatizo katika kutafuta na kuwakilisha thamani, ambapo thamani inaonekana ndani ya mkusanyiko wa data lakini haiwakilishwi ipasavyo kwenye taswira au matokeo ya uulizaji. Matatizo ya kawaida ya uumbizaji yanahusisha kurekebisha nafasi tupu, tarehe na aina za data. Kwa kawaida, watu wanaotumia data ndio huamua jinsi ya kutatua matatizo ya uumbizaji. Kwa mfano, viwango vya uwasilishaji wa tarehe na nambari vinaweza kutofautiana baina ya nchi. 

- **Urudufu**: Safu zilizorudiwa zinaweza kusababishwa na kuingiza data kimakosa mara nyingi, tukio halali lililotokea mara nyingi au muungano wa moja-kwa-nyingi. Bainisha rekodi moja inawakilisha nini kabla ya kuondoa chochote. Kagua vitambulisho na jumla ili kutofautisha rekodi rudufu na thamani zilizojirudia.

- **Data Inayokosekana**: Data inayokosekana inaweza kusababisha makosa pamoja na matokeo dhaifu au yenye upendeleo. Wakati mwingine tatizo hili linaweza kutatuliwa kwa “kupakia upya” data, kujaza thamani zinazokosekana kwa kutumia ukokotoaji na msimbo kama wa Python, au kuondoa tu thamani na data inayohusiana nayo. Kuna sababu nyingi zinazoweza kufanya data ikosekane, na hatua za kutatua hali hiyo zinaweza kutegemea jinsi na kwa nini data hiyo ilikosekana mwanzoni. 

## Kuchunguza taarifa za DataFrame
>
> **Lengo la kujifunza:** Mwishoni mwa sehemu hii ndogo, unapaswa kuwa na ujuzi wa kupata taarifa za jumla kuhusu data iliyohifadhiwa kwenye pandas DataFrames.

Baada ya kupakia data yako kwenye pandas, kuna uwezekano mkubwa kuwa itakuwa katika DataFrame(rejelea [somo lililotangulia](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) kwa muhtasari wa kina). Hata hivyo, ikiwa mkusanyiko wa data katika DataFrame yako una safu 60,000 na safu wima 400, unaanzaje kuelewa unachofanyia kazi? Kwa bahati nzuri, [pandas](https://pandas.pydata.org/) ina zana kadhaa zinazofaa za kuangalia haraka taarifa za jumla kuhusu DataFrame, pamoja na safu chache za mwanzo na za mwisho.

Ili kuchunguza utendakazi huu, tutaingiza maktaba ya Python ya scikit-learn na kutumia mkusanyiko wa data maarufu: **mkusanyiko wa data wa Iris**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |urefu wa sepali (cm)|upana wa sepali (cm)|urefu wa petali (cm)|upana wa petali (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Kuanza, `info()` mbinu hutumika kuchapisha muhtasari wa maudhui yaliyomo kwenye `DataFrame`. Hebu tuangalie mkusanyiko huu wa data tuone una nini:

```python
iris_df.info()
```

```text
RangeIndex: 150 entries, 0 to 149
Data columns (total 4 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   sepal length (cm)  150 non-null    float64
 1   sepal width (cm)   150 non-null    float64
 2   petal length (cm)  150 non-null    float64
 3   petal width (cm)   150 non-null    float64
dtypes: float64(4)
memory usage: 4.8 KB
```

Kutokana na hili, tunajua kuwa mkusanyiko wa data wa *Iris* una rekodi 150 katika safu wima nne bila thamani tupu. Data yote imehifadhiwa kama nambari za desimali za biti 64.

- **DataFrame.head()**: Kisha, ili kuangalia maudhui halisi ya `DataFrame`, tunatumia `head()` mbinu. Hebu tuone jinsi safu chache za mwanzo za `iris_df` zinavyoonekana:

```python
iris_df.head()
```

```text
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2
```

- **DataFrame.tail()**: Kinyume chake, ili kuangalia safu chache za mwisho za `DataFrame`, tunatumia `tail()` mbinu:

```python
iris_df.tail()
```

```text
     sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
145                6.7               3.0                5.2               2.3
146                6.3               2.5                5.0               1.9
147                6.5               3.0                5.2               2.0
148                6.2               3.4                5.4               2.3
149                5.9               3.0                5.1               1.8
```

> **Jambo la kukumbuka:** Hata kwa kuangalia tu metadata kuhusu taarifa katika DataFrame au thamani chache za mwanzo na za mwisho, unaweza kupata mara moja wazo kuhusu ukubwa, umbo na maudhui ya data unayoshughulikia.

## Kushughulikia Data Inayokosekana
>
> **Lengo la kujifunza:** Mwishoni mwa sehemu hii ndogo, unapaswa kujua jinsi ya kubadilisha au kuondoa thamani tupu kwenye DataFrames.

Mikusanyiko mingi ya data ina thamani zinazokosekana. Jinsi unavyozishughulikia inaweza kuathiri uchanganuzi wako na maamuzi yanayotokana nao.

Alama mojawapo ambayo tayari umeiona ni `NaN`, au Not a Number. Ni thamani maalum ya nambari ya desimali ambayo pandas hutumia kwa kawaida kuwakilisha kipimo cha nambari kinachokosekana.

Alama ya thamani inayokosekana hutegemea dtype: safu wima za nambari za desimali kwa kawaida hutumia `NaN`, safu wima za tarehe na saa hutumia `NaT`, na aina za pandas zinazokubali thamani tupu zinaweza kutumia `pd.NA`. Python `None` inaweza pia kutokea katika safu wima za object au kubadilishwa kuwa alama ya thamani inayokosekana ya safu wima. Tumia `isna()`/`notna()` badala ya kulinganisha thamani moja kwa moja na alama hizi, na kagua dtype kabla ya kuchagua utendakazi.

Chunguza `NaN` na `None` katika [daftari la somo hili](notebook.ipynb). Jaribio la kimakusudi `TypeError` linaonyesha safu ya NumPy ya object, si tabia ya kila upunguzaji wa pandas.

- **Kutambua thamani tupu**: Katika `pandas`, mbinu za `isnull()` na `notnull()` ndizo mbinu kuu za kutambua data tupu. Zote hurudisha vinyago vya Boolean kwa data yako. Tutatumia `numpy` kwa `NaN` thamani:

```python
import numpy as np

example1 = pd.Series([0, np.nan, '', None])
example1.isnull()
```

```text
0    False
1     True
2    False
3     True
dtype: bool
```

Angalia matokeo kwa makini. Sufuri ni nambari halali, si thamani inayokosekana. Mfuatano tupu `''` pia unachukuliwa kuwa thamani iliyopo hapa. Ikiwa chanzo chako kinatumia mfuatano tupu kumaanisha “haijulikani”, rekodi utaratibu huo na ubadilishe waziwazi kuwa alama ya thamani inayokosekana kabla ya uchanganuzi.

Sasa, hebu tugeuze hali hii na kutumia mbinu hizi kwa namna inayofanana zaidi na utakavyozitumia katika vitendo. Unaweza kutumia vinyago vya Boolean moja kwa moja kama ``Series`` au ``DataFrame`` faharasa, jambo linaloweza kuwa na manufaa unapojaribu kufanya kazi na thamani zinazokosekana (au zilizopo) .

> **Jambo la kukumbuka**: Mbinu zote mbili za `isnull()` na `notnull()` hutoa matokeo yanayofanana unapotumia katika `DataFrame`s: zinaonyesha matokeo na faharasa ya matokeo hayo, jambo litakalokusaidia sana unapochambua data yako.

- **Kuondoa thamani tupu**: pandas inaweza kuondoa vipengee vinavyokosekana kutoka kwenye `Series` au safu na safu wima kutoka kwenye `DataFrame`. Ukubwa wa mkusanyiko wa data pekee si sababu ya kutosha ya kufuta data: kwanza zingatia kwa nini thamani zinakosekana na kama kuziondoa kutapendelea matokeo yako. Ili kuona utendakazi huo, rudi kwenye `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Kabla ya kukabidhi matokeo tena, `example1.dropna()` huchagua thamani zilezile kama `example1[example1.notnull()]`. Kukabidhi matokeo hubadilisha kigezo chetu na Series iliyochujwa; lebo za faharasa zilizosalia bado ni 0 na 2.

Kwa sababu `DataFrame`zina vipimo viwili, zina chaguo zaidi za kuondoa data.

```python
example2 = pd.DataFrame([[1,      np.nan, 7], 
                         [2,      5,      8], 
                         [np.nan, 6,      9]])
example2
```

|      | 0 | 1 | 2 |
|------|---|---|---|
|0     |1.0|NaN|7  |
|1     |2.0|5.0|8  |
|2     |NaN|6.0|9  |

(Je, umegundua kuwa pandas ilibadilisha aina ya safu wima mbili kuwa nambari za desimali ili kuweza kuhifadhi `NaN`s?)

Huwezi kuondoa thamani moja kutoka kwenye `DataFrame`, kwa hiyo ni lazima uondoe safu au safu wima nzima. Kulingana na unachofanya, unaweza kutaka kufanya mojawapo ya hayo, na hivyo pandas hukupa chaguo kwa yote mawili. Kwa kuwa katika sayansi ya data safu wima kwa kawaida huwakilisha vigezo na safu huwakilisha vipimo, kuna uwezekano mkubwa ukaondoa safu za data; mpangilio chaguomsingi wa `dropna()` ni kuondoa safu zote zilizo na thamani tupu yoyote:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Ikihitajika, unaweza kuondoa thamani za NA kutoka kwenye safu wima. Tumia `axis=1` kufanya hivyo:

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Kumbuka kuwa hii inaweza kuondoa data nyingi unazoweza kutaka kuhifadhi, hasa katika mikusanyiko midogo ya data. Vipi ikiwa unataka tu kuondoa safu au safu wima zilizo na thamani tupu kadhaa au hata zote tupu? Unabainisha mipangilio hiyo katika `dropna` kwa kutumia vigezo vya `how` na `thresh` .

Kwa chaguomsingi, `how='any'`. Tumia `help(example2.dropna)` kukagua chaguo zilizopo. Kuweka `how='all'` huondoa tu safu au safu wima ambazo thamani zake zote hazipo. Hebu tuongeze safu wima iliyo tupu kabisa kwenye mfano wetu:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Kigezo cha `thresh` hukupa udhibiti wa kina zaidi: unaweka idadi ya thamani *zisizokosekana* ambazo safu au safu wima inahitaji kuwa nazo ili ihifadhiwe:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Hapa, safu ya kwanza na ya mwisho zimeondolewa, kwa sababu zina thamani mbili tu ambazo hazikosekani.

- **Kujaza thamani tupu**: Kulingana na seti yako ya data, wakati mwingine inaweza kuwa na maana zaidi kujaza thamani tupu kwa thamani halali badala ya kuziondoa. Unaweza kutumia `isnull` kufanya hivi moja kwa moja, lakini hilo linaweza kuchukua muda mwingi, hasa ikiwa una thamani nyingi za kujaza. Kwa kuwa hili ni jukumu la kawaida sana katika sayansi ya data, pandas hutoa `fillna`, ambayo hurudisha nakala ya `Series` au `DataFrame` ambayo thamani zake zilizokosekana zimebadilishwa na thamani utakayochagua. Hebu tuunde mfano mwingine `Series` ili kuona jinsi hii inavyofanya kazi kwa vitendo.

```python
example3 = pd.Series([1, np.nan, 2, None, 3], index=list('abcde'))
example3
```

```text
a    1.0
b    NaN
c    2.0
d    NaN
e    3.0
dtype: float64
```

Unaweza kujaza maingizo yote matupu kwa thamani moja, kama vile `0`:

```python
example3.fillna(0)
```

```text
a    1.0
b    0.0
c    2.0
d    0.0
e    3.0
dtype: float64
```

Unaweza **kujaza kwa kutumia thamani ya awali** thamani tupu, yaani kutumia thamani halali ya mwisho kujaza thamani tupu:

```python
example3.ffill()
```

```text
a    1.0
b    1.0
c    2.0
d    2.0
e    3.0
dtype: float64
```

Unaweza pia **kujaza kwa kutumia thamani inayofuata** ili kueneza thamani halali inayofuata kurudi nyuma na kujaza thamani tupu:

```python
example3.bfill()
```

```text
a    1.0
b    2.0
c    2.0
d    3.0
e    3.0
dtype: float64
```

Kwa `DataFrame`, unaweza kubainisha `axis` ambayo itatumika kujaza thamani zilizokosekana. Tukitumia `example2` tena:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Kumbuka kwamba thamani ya awali isipopatikana kwa ajili ya kujaza kwa kutumia thamani ya awali, thamani tupu hubaki vilevile.

Huu ni mfano wa kuonyesha utaratibu tu, si pendekezo la kunakili thamani kwenye safu zisizohusiana. Kujaza halijoto iliyokosekana kwa kutumia safu ya idadi ya watu iliyo karibu hakutakuwa na maana. Jaza kwa kutumia thamani ya awali tu pale ambapo mpangilio na maana ya uchunguzi vinaunga mkono hilo.

> **Jambo kuu:** Kuna njia nyingi za kushughulikia thamani zilizokosekana katika seti zako za data. Mkakati mahususi utakaochagua (iwe ni kuziondoa, kuzibadilisha, au hata jinsi utakavyozibadilisha) unapaswa kuamuliwa kwa kuzingatia sifa mahususi za data hiyo. Kadiri unavyoshughulikia na kutumia seti za data, ndivyo utakavyopata uelewa bora zaidi wa jinsi ya kushughulikia thamani zilizokosekana.

## Kuondoa data rudufu

> **Lengo la kujifunza:** Mwisho wa sehemu hii ndogo, unapaswa kuwa na ujuzi wa kutambua na kuondoa thamani rudufu kutoka kwenye DataFrames.

Mbali na data iliyokosekana, mara nyingi utakutana na data iliyorudiwa katika seti za data za ulimwengu halisi. Kwa bahati nzuri, `pandas` hutoa njia rahisi ya kugundua na kuondoa maingizo rudufu.

- **Kutambua rudufu: `duplicated`**: Unaweza kutambua kwa urahisi thamani rudufu kwa kutumia `duplicated` mbinu katika pandas, ambayo hurudisha kinyago cha Boolean kinachoonyesha kama ingizo ni rudufu ya ingizo la awali katika `DataFrame` . Hebu tuunde mfano mwingine `DataFrame` ili kuona jinsi hii inavyofanya kazi.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |herufi|nambari|
|------|-------|-------|
|0     |A      |1      |
|1     |B      |2      |
|2     |A      |1      |
|3     |B      |3      |
|4     |B      |3      |

```python
example4.duplicated()
```

```text
0    False
1    False
2     True
3    False
4     True
dtype: bool
```

- **Kuondoa rudufu: `drop_duplicates`:** hurudisha tu nakala ya data ambamo thamani zote za `duplicated` ni za kipekee `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Zote mbili `duplicated` na `drop_duplicates` kwa chaguomsingi huzingatia safu wima zote, lakini unaweza kubainisha zijumuishe sehemu ndogo tu ya safu wima katika `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Jambo kuu:** Chunguza rekodi rudufu kabla ya kuziondoa. Miamala, vipimo au majina yanayojirudia yanaweza kuwa halali. Bainisha ufunguo wa rekodi na ukague athari kwa jumla; andika kumbukumbu ya safu mlalo zozote zilizoondolewa.


## 🚀 Changamoto

Nyenzo zote zilizojadiliwa zinapatikana kama [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Zaidi ya hayo, kuna mazoezi baada ya kila sehemu; yajaribu!

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Mapitio na kujisomea

Kuna njia nyingi za kugundua na kujiandaa kuchanganua na kuunda mifano kwa kutumia data yako, na kusafisha data ni hatua muhimu inayohitaji kufanya kazi kwa vitendo. Jaribu changamoto hizi kutoka Kaggle ili kuchunguza mbinu ambazo somo hili halikuzijumuisha.

- [Changamoto ya kusafisha data: Kuchanganua tarehe](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Changamoto ya kusafisha data: Kupima upya na kusawazisha data](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Kazi ya nyumbani

[Kutathmini data kutoka kwenye fomu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->