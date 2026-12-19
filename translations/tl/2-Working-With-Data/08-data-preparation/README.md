# Paggawa gamit ang Data: Paghahanda ng Data

|![ Sketchnote ni [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tl/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Paghahanda ng Data - _Sketchnote ni [@nitya](https://twitter.com/nitya)_ |

## [Pagsusulit Bago ang Aralin](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Depende sa pinagmulan nito, maaaring may mga hindi pagkakatugma ang hilaw na data na magdudulot ng mga hamon sa pagsusuri at pagmomodelo. Sa madaling salita, maaaring maikategorya ang data na ito bilang “marumi” at kailangang linisin. Nakatuon ang araling ito sa mga teknik sa paglilinis at pagbabago ng data upang matugunan ang mga hamon dulot ng nawawala, hindi tumpak, o hindi kumpletong data. Gagamitin sa mga paksang saklaw ng araling ito ang Python at ang library na Pandas, at [ipapakita sa notebook](notebook.ipynb) sa loob ng direktoryong ito.

Gamitin ang mga kinakailangan ng Python sa ugat ng proyekto at patakbuhin ito mula sa direktoryo ng araling ito. Sadyang nagdudulot ng `TypeError` ang notebook kapag nagsusuma ng array na naglalaman ng `None`; basahin ang paliwanag, saka magpatuloy sa susunod na cell. Nilagyan ng tag ang iisang cell na ito bilang `raises-exception` para sa pagpapatunay na may takdang hangganan. Gawain pa rin ng mga mag-aaral ang mga cell ng pagsasanay na puro komento at ang panghuling TODO; hindi kumpletong mga solusyon ang mga ito.

Tahasan italaga ang mga napunong column, halimbawa `df['age'] = df['age'].fillna(df['age'].median())`. Huwag gamitin ang `df['age'].fillna(..., inplace=True)`: hindi maaasahang nababago ng pagbabago sa napiling Series ang parent nito, lalo na kapag ginagamit ang Copy-on-Write ng pandas. Gumagamit ang forward fill at/backward fill ng `.ffill()` at `.bfill()`; gamitin lamang ito kapag may makabuluhang kaugnayan ang pagkakasunod-sunod ng mga row.

Para sa mga halos magkaparehong entry, `.str.strip()` dulo lamang ang pinuputol ng `.str.replace(r'\s+', ' ', regex=True).str.strip()` at pinagsasama rin nito ang panloob na whitespace. Mga kandidato para sa pagsusuri ang mga pangalang magkatugma, **hindi mga natatanging ID ng tao**. Itinatala ng notebook ang mga kandidato at pinananatili ang magkakaibang ID at tala ng pagbili sa halip na tahimik na magtanggal ng mga tao.

## Mga layunin sa pagkatuto at mga paunang kailangan

Pagkatapos ng aralin 07, susuriin mo ang mga nawawalang value, pipili at magbibigay-katwiran sa isang estratehiya sa paglilinis, at makikilala ang pagkakaiba ng dobleng tala at posibleng magkaparehong pangalan. Nasa kapaligiran ng Python sa ugat ng proyekto ang mga library; hindi kailangan ng service account. Panatilihin ang mga orihinal na value at ipaliwanag ang bawat pagbabago upang masuri ng ibang tao ang iyong mga pasya.

## Kahalagahan ng paglilinis ng data

- **Kadalian ng paggamit at muling paggamit**: Kapag maayos ang pagkakaayos at normalisasyon ng data, mas madali itong hanapin, gamitin, at ibahagi sa iba.

- **Pagkakatugma**: Madalas kailangang gumamit ang data science ng mahigit sa isang dataset, at kailangang pagsamahin ang mga dataset mula sa magkakaibang pinagmulan. Kung titiyakin na may iisang pamantayan ang bawat dataset, mananatiling kapaki-pakinabang ang data kapag pinagsama-sama ang mga ito sa isang dataset.

- **Kalidad ng modelo**: Mapapahusay ng angkop na paglilinis ang kalidad ng modelo; maaari ring magpasok ng pagkiling ang walang sapat na batayan na paglalagay ng tantiya sa mga nawawalang value o pagtanggal ng data. Iangkop lamang sa training data ang natutuhang preprocessing, at suriin ang epekto nito sa halip na ipagpalagay na nakabubuti ang bawat hakbang ng paglilinis.

## Mga karaniwang layunin at estratehiya sa paglilinis

- **Pagsisiyasat sa isang dataset**: Makakatulong ang pagsisiyasat sa data, na tatalakayin sa isang [susunod na aralin](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) upang matuklasan ang data na kailangang linisin. Makakatulong ang biswal na pagmamasid sa mga value sa loob ng dataset upang mabuo ang inaasahan mo sa itsura ng iba pang bahagi nito, o upang matukoy ang mga problemang maaaring malutas. Maaaring kabilang sa pagsisiyasat ang mga batayang query, visualization, at sampling.

-  **Pag-format**: Depende sa pinagmulan, maaaring hindi pare-pareho ang pagkakalahad ng data. Maaari itong magdulot ng mga problema sa paghahanap at pagpapakita ng value: nakikita ito sa dataset ngunit hindi naipapakita nang wasto sa mga visualization o resulta ng query. Kabilang sa mga karaniwang problema sa pag-format ang pag-aayos ng whitespace, mga petsa, at mga uri ng data. Karaniwang nasa mga gumagamit ng data ang pagpapasya kung paano lulutasin ang mga problema sa pag-format. Halimbawa, maaaring magkaiba ang mga pamantayan sa pagpapakita ng mga petsa at numero sa bawat bansa. 

- **Mga pag-uulit**: Maaaring magmula ang mga paulit-ulit na row sa aksidenteng muling pag-import, lehitimong paulit-ulit na pangyayari, o one-to-many na join. Tukuyin muna kung ano ang kinakatawan ng isang tala bago magtanggal ng anuman. Suriin ang mga identifier at kabuuan upang maiba ang mga dobleng tala sa mga paulit-ulit na value.

- **Nawawalang Data**: Maaaring magdulot ng mga kamalian at mahina o may kinikilingang resulta ang nawawalang data. Kung minsan, malulutas ito sa pamamagitan ng “muling pag-load” ng data, pagkalkula at paggamit ng code gaya ng Python upang punan ang mga nawawalang value, o simpleng pagtanggal sa value at kaugnay na data. Maraming dahilan kung bakit maaaring nawawala ang data, at maaaring nakadepende sa kung paano at bakit ito nawala ang mga hakbang na gagawin upang malutas ang problemang ito. 

## Pagsisiyasat sa impormasyon ng DataFrame
>
> **Layunin sa pagkatuto:** Sa pagtatapos ng bahaging ito, dapat ay komportable ka nang maghanap ng pangkalahatang impormasyon tungkol sa data na nakaimbak sa mga pandas DataFrame.

Kapag na-load mo na ang data mo sa pandas, malamang na nasa isang DataFrame ito(sumangguni sa naunang [aralin](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) para sa detalyadong pangkalahatang-ideya). Gayunman, kung may 60,000 row at 400 column ang dataset sa iyong DataFrame, paano mo sisimulang unawain kung ano ang ginagamit mo? Mabuti na lang at [nagbibigay ang pandas](https://pandas.pydata.org/) ng ilang maginhawang tool upang mabilis na makita ang pangkalahatang impormasyon tungkol sa DataFrame, bukod pa sa mga unang row at huling row nito.

Upang tuklasin ang mga kakayahang ito, ii-import natin ang Python library na scikit-learn at gagamit tayo ng isang tanyag na dataset: ang **dataset ng Iris**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |haba ng sepal (cm)|lapad ng sepal (cm)|haba ng petal (cm)|lapad ng petal (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Bilang panimula, ginagamit ang `info()` method upang mag-print ng buod ng nilalaman ng isang `DataFrame`. Tingnan natin ang dataset na ito para malaman kung ano ang laman nito:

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

Batay rito, alam nating ang *Iris* dataset ay may 150 entry sa apat na column na walang null entry. Nakaimbak ang lahat ng data bilang 64-bit na floating-point number.

- **DataFrame.head()**: Sunod, upang suriin ang aktuwal na nilalaman ng `DataFrame`, ginagamit natin ang `head()` method. Tingnan natin kung ano ang hitsura ng unang ilang row ng ating `iris_df` :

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

- **DataFrame.tail()**: Sa kabilang banda, upang suriin ang huling ilang row ng `DataFrame`, ginagamit natin ang `tail()` method:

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

> **Pangunahing punto:** Sa pagtingin pa lamang sa metadata tungkol sa impormasyon sa isang DataFrame, o sa unang at huling ilang value nito, agad mong malalaman ang laki, hugis, at nilalaman ng data na ginagamit mo.

## Pangangasiwa sa Nawawalang Data
>
> **Layunin sa pagkatuto:** Sa pagtatapos ng bahaging ito, dapat alam mo na kung paano palitan o alisin ang mga null value sa mga DataFrame.

Maraming dataset ang may mga nawawalang value. Maaaring makaapekto sa pagsusuri mo at sa mga pasyang ibabatay rito ang paraan ng pangangasiwa mo sa mga ito.

Isang palatandaang nakita mo na ay `NaN`, o Not a Number. Isa itong espesyal na floating-point value na karaniwang ginagamit ng pandas upang kumatawan sa nawawalang numerikong obserbasyon.

Nakadepende sa dtype ang palatandaan ng nawawalang value: karaniwang ginagamit ng mga floating-point column ang `NaN`, ginagamit ng mga datetime column ang `NaT`, at maaaring gumamit ng `pd.NA`ang mga nullable na uri ng pandas. Maaari ring lumitaw ang Python `None` sa mga object column o maaari itong gawing palatandaan ng nawawalang value ng column. Gamitin ang `isna()`/`notna()` sa halip na direktang paghambingin ang mga value sa mga palatandaang ito, at suriin ang dtype bago pumili ng operasyon.

Siyasatin ang `NaN` at `None` sa [notebook](notebook.ipynb)ng araling ito. Ipinapakita ng sinadyang `TypeError` ang isang NumPy object array, hindi ang asal ng lahat ng reduction sa pandas.

- **Pagtukoy sa mga null value**: Sa `pandas`, ang mga method na `isnull()` at `notnull()` ang pangunahing ginagamit mo upang matukoy ang null data. Pareho silang nagbabalik ng mga Boolean mask para sa data mo. Gagamitin natin ang `numpy` para sa mga `NaN` value:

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

Pagmasdan nang mabuti ang output. Wastong numero ang zero, hindi nawawalang value. Itinuturing ding umiiral na value rito ang walang laman na string na `''` . Kung ginagamit ng pinagmulan mo ang walang lamang string upang mangahulugang “hindi alam,” itala ang konbensyong iyon at tahasang palitan ito ng palatandaan ng nawawalang value bago magsuri.

Ngayon, baligtarin natin ito at gamitin ang mga method na ito sa paraang mas kahawig ng aktuwal mong paggamit sa mga ito. Maaari mong gamitin nang tuwiran ang mga Boolean mask bilang ``Series`` o ``DataFrame`` index, na maaaring makatulong kapag nagtatrabaho sa magkakahiwalay na nawawalang (o umiiral na) value.

> **Pangunahing punto**: Magkakatulad ang mga resulta ng mga method na `isnull()` at `notnull()` kapag ginamit mo ang mga ito sa mga `DataFrame`: ipinapakita ng mga ito ang mga resulta at ang index ng mga resultang iyon, na malaking tulong habang sinusuri mo ang data mo.

- **Pag-aalis ng mga null value**: Maaaring alisin ng pandas ang mga nawawalang entry mula sa isang `Series` o mga row at column mula sa isang `DataFrame`. Hindi sapat na dahilan para magtanggal ang laki lamang ng dataset: pag-isipan muna kung bakit nawawala ang mga value at kung magdudulot ng pagkiling sa mga resulta mo ang pag-aalis ng mga ito. Upang makita ang operasyon, bumalik sa `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Bago italaga muli ang resulta, `example1.dropna()` pinipili ng `example1[example1.notnull()]`ang mga value ring pinipili ng

. Kapag itinalaga ang resulta, napapalitan ng na-filter na Series ang variable natin; nananatili pa rin ang mga label ng natitirang index na 0 at 2. `DataFrame`Dahil may dalawang dimensyon ang mga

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

(Napansin mo ba na ginawang float ng pandas ang dalawa sa mga column upang maisama ang mga `NaN`?)

Hindi ka maaaring mag-alis ng iisang value mula sa isang `DataFrame`, kaya kailangan mong mag-alis ng buong row o column. Depende sa ginagawa mo, maaaring gusto mong gawin ang isa o ang isa pa, kaya may mga opsyon ang pandas para sa dalawa. Dahil sa data science, karaniwang kumakatawan sa mga variable ang mga column at sa mga obserbasyon ang mga row, mas malamang na mag-aalis ka ng mga row ng data; bilang default, inaalis ng `dropna()` ang lahat ng row na may kahit isang null value:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Kung kinakailangan, maaari mong alisin ang mga NA value sa mga column. Gamitin ang `axis=1` upang gawin ito:

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Pansinin na maaari nitong alisin ang maraming data na maaaring gusto mong panatilihin, lalo na sa maliliit na dataset. Paano kung gusto mo lamang alisin ang mga row o column na may ilan o kahit lahat ng null value? Itinatakda mo ang mga opsyong iyon sa `dropna` gamit ang mga parameter na `how` at `thresh` .

Bilang default, `how='any'`. Gamitin ang `help(example2.dropna)` upang suriin ang mga magagamit na opsyon. Itinatakda ng `how='all'` na mga row o column lamang na ang lahat ng value ay nawawala ang aalisin. Magdagdag tayo ng column na puro nawawalang value sa ating halimbawa:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Nagbibigay ang parameter na `thresh` ng mas masusing kontrol: itinatakda mo ang bilang ng mga *hindi null na* value na kailangang taglayin ng isang row o column upang mapanatili ito:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Dito, inalis ang una at huling row dahil tig-dalawang hindi null na value lamang ang taglay ng mga ito.

- **Pagpuno sa mga null na value**: Depende sa iyong dataset, kung minsan ay mas makabubuting punan ng mga wastong value ang mga null na value kaysa alisin ang mga ito. Maaari mong gamitin ang `isnull` para gawin ito nang direkta, pero maaari itong maging matrabaho, lalo na kung marami kang value na pupunan. Dahil karaniwang gawain ito sa data science, nagbibigay ang pandas ng `fillna`, na nagbabalik ng kopya ng `Series` o `DataFrame` na pinapalitan ang mga nawawalang value ng value na pipiliin mo. Gumawa tayo ng isa pang halimbawa `Series` para makita kung paano ito gumagana sa pagsasagawa.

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

Maaari mong punan ang lahat ng null na entry gamit ang iisang value, gaya ng `0`:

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

Maaari mong **punan pasulong** ang mga null na value, ibig sabihin ay gamitin ang huling wastong value para punan ang isang null:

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

Maaari mo ring **punan paatras** para ipasa pabalik ang susunod na wastong value at punan ang isang null:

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

Para sa isang `DataFrame`, maaari kang tumukoy ng `axis` na gagamiting direksyon sa pagpuno sa mga nawawalang value. Gamit muli ang `example2` :

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Pansinin na kapag walang naunang value na magagamit para sa pagpuno pasulong, mananatili ang null na value.

Pagpapakita lamang ito ng mekanikal na proseso, hindi rekomendasyong magopya ng mga value sa magkakaugnay na column. Walang saysay na punan ang nawawalang temperatura gamit ang katabing column ng populasyon. Gamitin lamang ang pagpuno pasulong kapag makatwiran ito batay sa pagkakasunod-sunod at kahulugan ng mga obserbasyon.

> **Pangunahing punto:** Maraming paraan para harapin ang mga nawawalang value sa iyong mga dataset. Ang partikular na estratehiyang gagamitin mo (ang pag-aalis sa mga ito, pagpapalit sa mga ito, o maging ang paraan ng pagpapalit sa mga ito) ay dapat ibatay sa mga detalye ng naturang datos. Habang mas marami kang dataset na hinahawakan at sinusuri, mas mahahasa ang iyong kakayahang harapin ang mga nawawalang value.

## Pag-aalis ng mga dobleng datos

> **Layunin sa pagkatuto:** Sa pagtatapos ng bahaging ito, dapat ay kaya mo nang tukuyin at alisin ang mga dobleng value sa mga DataFrame.

Bukod sa nawawalang datos, madalas ka ring makakakita ng dobleng datos sa mga dataset mula sa totoong mundo. Mabuti na lang at `pandas` nagbibigay ng madaling paraan para makita at alisin ang mga dobleng entry.

- **Pagtukoy sa mga dobleng entry: `duplicated`**: Madali mong matutukoy ang mga dobleng value gamit ang paraang `duplicated` sa pandas, na nagbabalik ng Boolean mask na nagsasaad kung ang isang entry sa isang `DataFrame` ay dobleng kopya ng naunang entry. Gumawa tayo ng isa pang halimbawa `DataFrame` para makita ito sa aktuwal.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |mga titik|mga numero|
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

- **Pag-aalis ng mga dobleng entry: `drop_duplicates`:** nagbabalik lamang ng kopya ng datos kung saan ang lahat ng `duplicated` value ay `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Parehong `duplicated` at `drop_duplicates` ay nagde-default sa pagsasaalang-alang sa lahat ng column, pero maaari mong tukuying subset lang ng mga column ang susuriin nila sa iyong `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Pangunahing punto:** Siyasatin ang mga dobleng tala bago alisin ang mga ito. Maaaring lehitimo ang mga paulit-ulit na transaksyon, sukat, o magkakaparehong pangalan. Tukuyin ang susi ng tala at suriin ang epekto nito sa mga kabuuan; idokumento ang anumang row na inalis.


## 🚀 Hamon

Ang lahat ng materyal na tinalakay ay nasa isang [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). May mga pagsasanay din pagkatapos ng bawat seksyon; subukan mong sagutan ang mga ito!

## [Pagsusulit pagkatapos ng lektura](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Pagrepaso at Sariling Pag-aaral

Maraming paraan para tuklasin at ihanda ang iyong datos para sa pagsusuri at pagmomodelo, at mahalagang hakbang ang paglilinis ng datos na nangangailangan ng aktuwal na pagsasanay. Subukan ang mga hamong ito mula sa Kaggle para matuklasan ang mga teknik na hindi natalakay sa araling ito.

- [Hamon sa Paglilinis ng Datos: Pag-parse ng mga Petsa](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Hamon sa Paglilinis ng Datos: Pag-scale at Pag-normalize ng Datos](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Takdang-aralin

[Pagsusuri sa Datos mula sa Isang Form](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->