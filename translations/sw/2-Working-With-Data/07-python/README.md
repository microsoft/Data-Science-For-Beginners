# Kufanya kazi na Data: Python na Maktaba ya Pandas

| ![ Sketchnote na [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sw/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Kufanya Kazi na Python - _Sketchnote na [@nitya](https://twitter.com/nitya)_                 |

[![Video ya Utangulizi](../../../../translated_images/sw/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Wakati hifadhidata zinatoa njia za ufanisi sana kuhifadhi data na kuziuliza kwa kutumia lugha za kuuliza, njia yenye kubadilika zaidi ya usindikaji data ni kuandika programu yako mwenyewe ya kudhibiti data. Katika kesi nyingi, kufanya kuuliza hifadhidata itakuwa njia bora zaidi. Hata hivyo, katika baadhi ya matukio ambapo usindikaji wa data wa kina unahitajika, haunawezi kufanyika kwa urahisi kwa kutumia SQL. 
Usindikaji wa data unaweza kuprogramiwa kwa lugha yoyote ya programu, lakini kuna baadhi ya lugha ambazo ni za kiwango cha juu zaidi kwa lengo la kufanya kazi na data. Wanasayansi wa data kawaida hupendelea mojawapo ya lugha zifuatazo:

* **[Python](https://www.python.org/)**, lugha ya programu ya matumizi ya jumla, ambayo mara nyingi huchukuliwa kuwa mojawapo ya chaguo bora kwa wanaoanza kutokana na urahisi wake. Python ina maktaba nyingi za ziada zinazoweza kukusaidia kutatua matatizo mengi ya vitendo, kama vile kutoa data yako kutoka kwenye kumbukumbu ya ZIP au kubadilisha picha iwe ya rangi ya kijivu. Mbali na sayansi ya data, Python pia hutumiwa mara nyingi katika uundaji wa wavuti. 
* **[R](https://www.r-project.org/)** ni lugha ya programu na mazingira yaliyoundwa kwa ajili ya kompyuta za kitakwimu na michoro. Hifadhi yake ya vifurushi ya CRAN hutoa zana nyingi za uchanganuzi.
* **[Julia](https://julialang.org/)** ni lugha ya matumizi ya jumla iliyoundwa kwa ajili ya kompyuta za nambari zenye utendaji wa juu. Utendaji hutegemea utekelezaji na aina ya kazi, si lugha pekee.

Katika somo hili, tutazingatia matumizi ya Python kwa usindikaji rahisi wa data. Tutachukua kuwa una uelewa wa msingi wa lugha hii. Ikiwa unataka mafunzo ya kina zaidi ya Python, unaweza kurejelea mojawapo ya rasilimali zifuatazo:

* [Jifunze Python kwa Njia ya Kufurahisha kwa Turtle Graphics na Fractals](https://github.com/shwars/pycourse) - Kozi fupi ya utangulizi kwa Python kwenye GitHub
* [Chukua Hatua Zako za Kwanza na Python](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Njia ya Kujifunza kwenye [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Data inaweza kuja katika aina mbalimbali. Katika somo hili, tutaangazia aina tatu za data - **data ya jedwali**, **maandishi** na **picha**.

Tutazingatia mifano michache ya usindikaji data, badala ya kutoa muhtasari kamili wa maktaba zote zinazohusiana. Hii itakuwezesha kupata wazo kuu la kile kinachowezekana, na pia kuelewa wapi pa kupata suluhisho la matatizo yako unayohitaji.

> **Ushauri Muhimu Sana**. Unapohitaji kufanya operesheni fulani kwa data ambayo hujui jinsi ya kufanya, jaribu kuitafuta mtandaoni. [Stackoverflow](https://stackoverflow.com/) kawaida huwa na mifano mingi ya msimbo wa Python kwa kazi nyingi za kawaida. 



## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Malengo ya kujifunza na mahitaji ya awali

Utalinganisha Series kwa faharasa, kuchuja na kupanga DataFrames katika vikundi, kushughulikia hesabu zilizo na faharasa ya muda, na kutoa mifumo rahisi ya istilahi zinazotokea pamoja. Ujuzi wa msingi wa Python na mahitaji ya root ni sharti la awali. Endesha notibuku kutoka saraka ya somo hili; tumia data za ndani za kihistoria za/kubuni kabla ya kujaribu data za hiari za nje.

## Data ya Jedwali na Dataframes

Tayari umekutana na data za jedwali tulipokuwa tukizungumza kuhusu hifadhidata za uhusiano. Wakati una data nyingi, na ziko katika meza nyingi tofauti zenye uhusiano, ni wazi ina maana kutumia SQL kufanya kazi nazo. Hata hivyo, kuna matukio mengi ambapo tunapokuwa na jedwali la data, na tunahitaji kupata **uelewa** au **uelewa wa kina** juu ya data hii, kama vile mgawanyo, uhusiano kati ya thamani, n.k. Katika sayansi ya data, kuna matukio mengi ambapo tunahitaji kufanya mabadiliko fulani ya data ya awali, ikifuatiwa na uchoraji wa grafu. Hatua hizi mbili zinaweza kufanyika kwa urahisi kwa kutumia Python.

Kuna maktaba kuu mbili zinazosaidia sana Python kwa kazi na data za jedwali:

* **[Pandas](https://pandas.pydata.org/)** hakuwezesha kudhibiti kinachoitwa **Dataframes**, ambavyo vinafananishwa na meza za uhusiano. Unaweza kuwa na safu zenye majina, na kufanya operesheni tofauti juu ya safu, safu za kolamu na dataframes kwa ujumla. 
* **[Numpy](https://numpy.org/)** ni maktaba ya kufanya kazi na **tensors**, yaani **matindi** yenye vipimo zaidi. Matindi yana thamani za aina ile ile ya msingi, na ni rahisi zaidi kuliko dataframe, lakini yanatoa operesheni zaidi za kihisabati, na huleta mzigo mdogo zaidi.

Pia kuna maktaba zingine chache unazopaswa kujua:

* **[Matplotlib](https://matplotlib.org/)** ni maktaba inayotumiwa kwa uchoraji wa data na kuchora michoro
* **[SciPy](https://www.scipy.org/)** ni maktaba yenye baadhi ya kazi za kisayansi za ziada. Tayari tumekutana na maktaba hii tulipokuwa tukizungumza kuhusu nafasi na takwimu

Hapa kuna kipande cha msimbo ambacho mara nyingi utatumia kuleta maktaba haya mwanzoni mwa programu yako ya Python:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas inalenga dhana chache za msingi.

### Msururu (Series)

**Series** ni mkusanyo wa thamani, sawa na orodha au array ya numpy. Tofauti kuu ni kwamba series pia ina **index**, na tunapofanya operesheni kwenye series (mfano, kuongeza), index huzingatiwa. Index inaweza kuwa nambari rahisi ya mstari (hiyo ndiyo index inayotumika kwa kawaida wakati wa kuunda series kutoka orodha au array), au inaweza kuwa na muundo tata, kama kipindi cha tarehe.

> **Kumbuka**: Kuna msimbo wa utangulizi wa Pandas katika daftari linaloambatana [`notebook.ipynb`](notebook.ipynb). Hapa tunatoa baadhi ya mifano, na ukaribishwa kabisa kuangalia daftari kamili.

Chukulia mfano: tunataka kuchambua mauzo ya duka letu la barafu. Hebu tungoje msururu wa nambari za mauzo (idadi ya vitu vilivyouzwa kila siku) kwa kipindi fulani cha muda:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Mchoro wa Msururu wa Wakati](../../../../translated_images/sw/timeseries-1.80de678ab1cf727e.webp)

Sasa tuseme kwamba kila wiki tunandaa sherehe kwa marafiki, na tunachukua vifurushi 10 vya ziada vya barafu kwa sherehe hiyo. Tunaweza kuunda msururu mwingine, wenye index ya wiki, kuonyesha hilo:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Tunapoongeza misururu miwili pamoja, tunapata jumla ya idadi:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Mchoro wa Msururu wa Wakati](../../../../translated_images/sw/timeseries-2.aae51d575c55181c.webp)

> **Kumbuka** kwamba `items_sold + additional_items` ingetoa `NaN` (*Si Nambari*) katika tarehe zisizopatikana kwenye `additional_items`. pandas hulinganisha Series mbili kwa kutumia lebo zao za tarehe. Hapa `fill_value=0` inafaa kwa sababu kutokuwepo kwa ingizo la kila wiki kunamaanisha pakiti za ziada ni sifuri, si idadi isiyojulikana ya mauzo.

Kwa misururu ya wakati, tunaweza pia **kufanya sampuli upya** msururu huo kwa vipindi tofauti vya wakati. Kwa mfano, tuseme tunataka kuhesabu wastani wa mauzo kila mwezi. Tunaweza kutumia msimbo ifuatayo:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Wastani wa Msururu wa Wakati Kila Mwezi](../../../../translated_images/sw/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

DataFrame ni mkusanyo wa misururu yenye index ile ile. Tunaweza kuunganisha misururu kadhaa pamoja kuwa DataFrame:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Hii itaunda jedwali la wima kama hili:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

Tunaweza pia kutumia Series kama safu za kolamu, na kubainisha majina ya kolamu kwa kutumia kamusi:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Hii itatupa jedwali kama hili:

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | I      |
| 1   | 2   | like   |
| 2   | 3   | to     |
| 3   | 4   | use    |
| 4   | 5   | Python |
| 5   | 6   | and    |
| 6   | 7   | Pandas |
| 7   | 8   | very   |
| 8   | 9   | much   |

**Kumbuka** kwamba tunaweza pia kupata mpangilio huu wa jedwali kwa kubadilisha jedwali la awali kwa kugeuza mistari na safu, mfano kwa kuandika 

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Hapa `.T` inamaanisha operesheni ya kugeuza DataFrame, yaani kubadilisha mistari na safu, na operesheni ya `rename` inatuwezesha kubadilisha majina ya safu ili yaendane na mfano uliopita.

Hapa kuna baadhi ya operesheni muhimu tunaweza kufanya kwa DataFrames:

**Uchaguzi wa kolamu**. Tunaweza kuchagua kolamu moja moja kwa kuandika `df['A']` - operesheni hii inarudisha Series. Tunaweza pia kuchagua sehemu ya safu ndani ya DataFrame nyingine kwa kuandika `df[['B','A']]` - hii inarudisha DataFrame nyingine.

**Kuchuja** mistari fulani kwa kigezo. Kwa mfano, kuacha mistari tu yenye kolamu `A` kubwa kuliko 5, tunaweza kuandika `df[df['A']>5]`.

> **Kumbuka**: Njia ya kuchuja ni ifuatayo. Kauli `df['A']<5` inarudisha series ya boolean, ambayo inaonyesha kama kauli ni `True` au `False` kwa kila kipengele cha series ya awali `df['A']`. Wakati series ya boolean inapotumika kama index, inarudisha sehemu ya mistari katika DataFrame. Kwa hivyo si sahihi kutumia kauli za boolean za Python moja kwa moja, mfano kuandika `df[df['A']>5 and df['A']<7]` itakuwa kosa. Badala yake, unapaswa kutumia operesheni maalum ya `&` kwenye series za boolean, kwa kuandika `df[(df['A']>5) & (df['A']<7)]` (*mabano ni muhimu hapa*).

**Kuunda safu mpya zinazohesabika**. Tunaweza kwa urahisi kuunda safu mpya za DataFrame yetu kwa kutumia kauli yenye mantiki kama hii:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Mfano huu huhesabu utofauti wa A kutoka wastani wake. Kinachotokea hapa ni kwamba tunahesabu series, kisha kuipa upande wa kushoto, na kuunda safu nyingine. Kwa hivyo, hatuwezi kutumia operesheni zozote ambazo hazilingani na series, mfano, msimbo ufuatao ni mbaya:

```python
# Msimbo mbaya -> df['ADescr'] = "Chini" ikiwa df['A'] < 5 vinginevyo "Juu"
df['LenB'] = len(df['B']) # <- Matokeo mabaya
``` 

Mfano huu wa mwisho, ingawa ni sahihi kihisabati, hututoa matokeo mabaya, kwa sababu unapeleka urefu wa series `B` kwa thamani zote kwenye safu, badala ya urefu wa vipengele binafsi kama tulivyokusudia.

Ikiwa tunahitaji kufanya hesabu za kauli ngumu kama hizi, tunaweza kutumia kazi ya `apply`. Mfano wa mwisho unaweza kuandikwa kama ifuatavyo:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# au
df['LenB'] = df['B'].apply(len)
```

Baada ya operesheni zilizo juu, tutakuwa na DataFrame ifuatayo:

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | I      | -4.0 | 1    |
| 1   | 2   | like   | -3.0 | 4    |
| 2   | 3   | to     | -2.0 | 2    |
| 3   | 4   | use    | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | and    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | very   | 3.0  | 4    |
| 8   | 9   | much   | 4.0  | 4    |

**Kuchagua mistari kulingana na nambari** inaweza kufanyika kwa kutumia `iloc`. Kwa mfano, kuchagua mistari 5 ya kwanza kutoka DataFrame:

```python
df.iloc[:5]
```

**Kukusanya pamoja (Grouping)** hutumika kupata matokeo yanayofanana na *jedwali la mzunguko* katika Excel. Tuseme tunataka kuhesabu wastani wa kolamu `A` kwa kila idadi ya `LenB`. Kisha tunaweza kupeleka DataFrame yetu kulingana na `LenB`, na kuitisha `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Ikiwa tunahitaji kuhesabu wastani na idadi ya vipengele katika kundi, tunaweza kutumia kazi ya `aggregate` ngumu zaidi:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Hii inatupa jedwali ifuatayo:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Kupata Data

Tumeona jinsi ya kuunda Series na DataFrames kutoka kwa vitu vya Python. Data inaweza pia kutoka kwenye faili la CSV. Ukiwa kwenye saraka ya somo hili, pakia seti ya data ya asali iliyojumuishwa kwa kutumia:

```python
df = pd.read_csv('../../data/honey.csv')
```

Tutaona mifano zaidi ya kupakia data, ikijumuisha kuipeleka kutoka tovuti za nje, katika sehemu ya "Changamoto"


### Kuchapisha na Kuchora Mchoro

Mtaalamu wa Sayansi ya Data mara nyingi huhitaji kuchunguza data, hivyo ni muhimu kuweza kuionyesha kwa kuona. Wakati DataFrame ni kubwa, mara nyingi tunataka tu kuhakikisha tunafanya kila kitu kwa usahihi kwa kuchapisha mistari michache ya mwanzo. Hii inaweza kufanywa kwa kuitisha `df.head()`. Ikiwa unaendesha kutoka Jupyter Notebook, itachapisha DataFrame katika muundo mzuri wa jedwali.

Pia tumeona matumizi ya kipengele `plot` kuonyesha baadhi ya safu. Wakati `plot` ni muhimu sana kwa kazi nyingi, na inaunga mkono aina nyingi tofauti za michoro kupitia vigezo `kind=`, unaweza kila mara kutumia maktaba safi ya `matplotlib` kuchora kitu ngumu zaidi. Tutagusia uoneshaji wa data kwa undani katika somo tofauti za kozi.

Muhtasari huu unajumuisha dhana muhimu zaidi za Pandas, hata hivyo, maktaba ni tajiri sana, na hakuna kikomo cha kile unachoweza kufanya nayo! Sasa tuchukue maarifa haya kutatua tatizo fulani maalum.

## 🚀 Changamoto 1: Kuchambua Mgawanyo wa COVID

Kwanza, chunguza **visa vya kihistoria vya COVID-19 vilivyoripotiwa**, kwa kutumia nakala ya data ya Johns Hopkins CSSE iliyojumuishwa, inayohusu **22 Januari–15 Juni 2020**. Hazina ya [awali](https://github.com/CSSEGISandData/COVID-19) ilisitisha masasisho ya kila siku tarehe 10 Machi 2023. Hizi ni idadi zilizoripotiwa, si maambukizi yote wala ufuatiliaji wa sasa. Daftari huchapisha kipindi chake cha tarehe na kusoma jedwali la ndani la idadi ya watu, kwa hivyo uchanganuzi chaguomsingi hufanya kazi bila mtandao.

Kwa sababu tunataka kuonyesha jinsi ya kushughulikia data, tunakuomba ufungue [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) na kuisoma kutoka juu hadi chini. Unaweza pia kuendesha seli, na kutekeleza changamoto tulizokuachia mwishoni.

![Mgawanyo wa COVID](../../../../translated_images/sw/covidspread.f3d131c4f1d260ab.webp)

> Ikiwa hujui jinsi ya kuendesha msimbo katika Jupyter Notebook, angalia [makala hii](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Kufanya kazi na Data Isiyo na Muundo

Ingawa data mara nyingi huja katika muundo wa jedwali, katika baadhi ya matukio tunahitaji kushughulikia data zisizo na muundo mzuri, kwa mfano, maandishi au picha. Katika hali hii, ili kutumia mbinu za kusindika data tulizoziona hapo juu, tunahitaji kwa namna fulani **kutoa** data iliyojengwa vizuri. Hapa kuna mifano michache:

* Kutoa maneno muhimu kutoka kwa maandishi na kuona mara ngapi maneno hayo yanatokea
* Kutumia mitandao ya neva kutoa taarifa kuhusu vitu vilivyo kwenye picha
* Kutoa vipimo vya picha au lebo za vitu, huku ukikagua ruhusa na kutokuwa na uhakika

## 🚀 Changamoto 2: Kuchambua Makala za COVID

Jizoeze kuchakata maandishi kwa kutumia seti ya nane **muhtasari wa kubuni** zilizojumuishwa kwenye daftari. Sampuli hii ndogo, yenye leseni ya hazina ya msimbo, hufanya zoezi la kawaida liweze kurudiwa bila upakuaji mkubwa. Si mkusanyiko halisi wa data za biomedicine na haiwezi kutumika kutoa mapendekezo ya matibabu.

Njia ya hiari ya data halisi hutumia seti ya kihistoria ya [data ya CORD-19](https://github.com/allenai/cord19). Toleo lake la mwisho lilitolewa **2 Juni 2022**, ikiwa na zaidi ya makala milioni moja zilizoorodheshwa kulingana na wasimamizi wake. Pata `metadata.csv` kutoka kwenye maagizo rasmi ya toleo au Kaggle (huenda usajili ukahitajika), kagua leseni za seti ya data na za kila makala, na uweke `CORD19_METADATA` kuwa njia ya faili ya CSV ya ndani. Rekodi URL ya chanzo, tarehe ya toleo, ukubwa wa baiti na digest ya SHA-256. Kumbukumbu kamili ya mwisho imeorodheshwa kuwa **GB 18.7**; epuka kupakua maandishi kamili ili kupata metadata tu. Hakuna upakuaji wa nje unaofanyika kiotomatiki.

Njia zote mbili zinahitaji `abstract` na `publish_time` safu wima. Muhtasari usiopatikana hubadilishwa kuwa maandishi tupu; tarehe zisizoweza kuchanganuliwa huripotiwa na kuondolewa kwenye uchanganuzi unaotegemea tarehe, si kwenye hesabu zote za istilahi. Daftari huhesabu kutajwa kwa maneno kamili na kutoa **matriki ya 11 × 7 ya matukio ya pamoja isiyo na thamani hasi**. Kutajwa pamoja si ushahidi kwamba dawa hutibu hali fulani; ukanushaji, upendeleo wa uchapishaji na mabadiliko ya idadi ya machapisho ni muhimu. Hesabu za Januari hazifutwi ili kufanya michoro ionekane laini zaidi.

Fungua [`notebook-papers.ipynb`](notebook-papers.ipynb) na usome kutoka juu hadi chini. Unaweza pia kuendesha seli, na kutekeleza changamoto tulizokuachia mwishoni.

![Matibabu ya Covid Katika Matibabu](../../../../translated_images/sw/covidtreat.b2ba59f57ca45fbc.webp)

## Kusindika Data za Picha

Hivi majuzi, mifano ya AI yenye nguvu imeundwa ambayo inaturuhusu kuelewa picha. Kuna kazi nyingi zinazoweza kutatuliwa kwa kutumia mitandao ya neva iliyofundishwa awali, au huduma za wingu. Mifano mingine ni:

* **Uainishaji wa picha** huiweka picha katika kategoria iliyobainishwa mapema.
* **Ugunduzi wa vitu** hubaini mahali vilipo vitu na kutabiri kategoria zake.
* **Ugunduzi wa nyuso** hubaini mahali zilipo nyuso; ni tofauti na kumtambua mtu na hauthibitishi hisia, utambulisho wa kijinsia, au umri wake.

Hizi ni dhana za hiari, si sharti la kusanidi huduma ya wingu. [Masomo ya maono ya kompyuta ya AI for Beginners](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) hutoa njia ya ziada ya kujifunza dhana. Kozi hii inajumuisha sayansi ya data ya jadi na Azure Machine Learning kwa mazoezi yake ya baadaye ya wingu.

**Dokezo la huduma (lililokaguliwa Desemba 2026):** Kuhusu Face API, [nyaraka za sifa](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) zinasema kwamba vipengele vya kutambua hisia na jinsia vimeondolewa, na uwezo unaohusiana na umri umepunguzwa. Usifuate warsha za zamani zinazoahidi kufanya makisio bila vizuizi. Angalia [muhtasari wa sasa](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) na [sera ya ufikiaji wenye vikwazo](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) kabla ya kuzingatia huduma ya bayometriki. Vipengele vya utambuzi vina masharti ya kustahiki na kuidhinishwa. Pata idhini inayofaa, punguza muda wa kuhifadhi data, na epuka kukisia hali za ndani za watu kutokana na mwonekano wao.

## Hitimisho

Iwe tayari una data yenye muundo au isiyo na muundo, kwa kutumia Python unaweza kufanya hatua zote zinazohusiana na usindikaji na uelewa wa data. Hii labda ndiyo njia yenye kubadilika zaidi ya kusindika data, na ndio sababu wataalamu wengi wa sayansi ya data hutumia Python kama chombo chao kikuu. Kujifunza Python kwa undani labda ni wazo zuri ikiwa una nia ya dhati ya safari yako ya sayansi ya data!

## [Mtihani baada ya mhadhara](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Mapitio & Kujisomea

**Vitabu**

* [Wes McKinney. Python kwa Uchambuzi wa Data: Kusafisha Data kwa Pandas, NumPy, na IPython](https://www.amazon.com/gp/product/1491957662)

**Rasilimali Mtandaoni**

* Rasmi [Dakika 10 za Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) mafunzo
* [Nyaraka kuhusu uoneshaji wa data kwa Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [ML kwa wanaoanza: kuandaa data kwa regression](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) huunganisha majedwali na grafu hizi na utabiri wa kawaida; ni nyenzo ya ziada, si mbadala wa somo hili.

### Matokeo ya usanidi na marejeleo

Tumia mwongozo mkuu wa usakinishaji [mwongozo wa usakinishaji](../../INSTALLATION.md) na mahitaji, kisha endesha madaftari ya Python kutoka kwenye saraka hii ya somo. Hakuna daftari linalosakinisha vifurushi. Mfano wa msingi wa kupanga katika vikundi huchagua safu wima za nambari `A` na `DivA` waziwazi; jumla ya hesabu za vikundi ni tisa. `ME` ni masafa ya kusampuli upya mwishoni mwa mwezi. Njia za COVID na synthetic-papers hazihitaji mtandao.

Kwa hiari, [daftari la R](R/notebook.ipynb) hutumia kernel ya R na vifurushi vya `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, na `repr` vifurushi. Iendeshe kutoka `R`; hutumia data iliyozalishwa na haijathibitishwa kwa kuiendesha kwa Python. Sakinisha vitegemezi vya R nje ya daftari, ukifuata maagizo ya mazingira yako ya R.

Kwa `Rscript` na vifurushi hivyo sita vikiwa tayari vinapatikana, endesha kigezo cha uthibitishaji kisichohitaji usakinishaji kutoka kwenye mzizi wa hazina:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Kikimbizaji hutumia maktaba ya kawaida ya Python pekee kutoa kila kisanduku cha msimbo wa R bila kukibadilisha, kisha huendesha `Rscript --vanilla` kwa kutumia daftari hili `R` saraka kama saraka yake ya kufanya kazi. Hukagua tarehe za miaka mirefu, nyongeza 52 za Jumapili, ushughulikiaji wa thamani zinazokosekana, wastani wa kila mwezi, wastani wa vikundi/hesabu, na michoro mitano ya PDF ya ukurasa mmoja. Vielezi vya ggplot vinavyoonekana huchapishwa waziwazi, kulingana na jinsi daftari linavyoonyesha matokeo. Haijazi kamwe mazoezi, haisakinishi vifurushi, wala kuhariri daftari.

Faili za matokeo huhifadhiwa kwenye saraka ya kipekee iliyo chini ya `2-Working-With-Data/tests/artifacts`; tumia `--output-dir <directory>` ili kuchagua mzizi mwingine wa matokeo. Kukosekana kwa R au vifurushi huripoti **IMEZUIWA** kwa hali ya kutoka isiyo sifuri, si mafanikio. Utekelezaji una muda wa kuisha wa sekunde 180. Majaribio ya kimuundo yanaweza kuendeshwa bila R kwa kutumia `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, lakini **hazithibitishi** kwamba mifano ya R inaendeshwa.

**Kujifunza Python**

* [Jifunze Python kwa Njia ya Mchezo na Michoro ya Turtle na Fractals](https://github.com/shwars/pycourse)
* [Chukua Hatua Zako za Kwanza na Python](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Njia ya Kujifunza katika [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Kazi ya Nyumbani

[Fanya utafiti wa kina zaidi kwa changamoto zilizo hapo juu](assignment.md)

## Sifa

Somo hili limeandikwa kwa upendo ♥️ na [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->