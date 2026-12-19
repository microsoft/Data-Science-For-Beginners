# Paggawa ng Trabaho sa Data: Python at ang Pandas Library

| ![ Sketchnote ni [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tl/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Paggawa ng Trabaho sa Python - _Sketchnote ni [@nitya](https://twitter.com/nitya)_                 |

[![Intro Video](../../../../translated_images/tl/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Habang ang mga database ay nag-aalok ng napakaepektibong mga paraan upang mag-imbak ng data at mag-query gamit ang mga query na wika, ang pinaka-mabisang paraan ng pagproseso ng data ay ang pagsusulat ng sarili mong programa upang manipulahin ang data. Sa maraming kaso, ang paggawa ng database query ay magiging mas epektibong paraan. Gayunpaman, sa ilang mga kaso kung kailan kailangan ang mas kumplikadong pagproseso ng data, hindi ito madaling magawa gamit ang SQL.
Ang pagproseso ng data ay maaaring i-program sa anumang programming language, ngunit may ilang mga wika na mas mataas ang antas pagdating sa pakikipagtrabaho sa data. Karaniwang pinipili ng mga data scientist ang isa sa mga sumusunod na wika:

* **[Python](https://www.python.org/)**, isang pangkalahatang layuning programming language na madalas ituring na isa sa mga pinakamahusay na opsyon para sa mga nagsisimula dahil sa pagiging simple nito. Marami itong karagdagang library na makatutulong sa paglutas ng iba’t ibang praktikal na problema, gaya ng pagkuha ng data mula sa ZIP archive o pag-convert ng larawan sa grayscale. Bukod sa data science, madalas ding ginagamit ang Python sa web development. 
* **[R](https://www.r-project.org/)** ay isang programming language at environment na dinisenyo para sa pagkukuwentang estadistikal at mga grapiko. Nagbibigay ang CRAN package repository nito ng maraming tool para sa pagsusuri.
* **[Julia](https://julialang.org/)** ay isang pangkalahatang layuning language na dinisenyo para sa mataas ang pagganap na pagkukuwentang numerikal. Nakadepende ang pagganap sa implementasyon at workload, hindi lamang sa language.

Sa araling ito, tututok tayo sa paggamit ng Python para sa simpleng pagproseso ng data. Ipagpapalagay natin ang basic na pamilyaridad sa wika. Kung nais mo ng mas malalim na paglalakbay sa Python, maaari kang tumingin sa isa sa mga sumusunod na resources:

* [Matutunan ang Python sa Masayang Paraan gamit ang Turtle Graphics at Fractals](https://github.com/shwars/pycourse) - Mabilisang GitHub-based intro sa Python Programming
* [Simulan ang Iyong Mga Unang Hakbang sa Python](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Learning Path sa [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Ang data ay maaaring dumating sa maraming anyo. Sa araling ito, pag-uusapan natin ang tatlong anyo ng data - **tabular data**, **teksto** at **mga larawan**.

Tututok tayo sa ilang mga halimbawa ng pagproseso ng data, sa halip na magbigay ng buong pangkalahatang ideya ng lahat ng kaugnay na mga library. Ito ay magpapahintulot sa iyo na makuha ang pangunahing ideya ng kung ano ang posible, at bibigyan ka ng pang-unawa kung saan hahanapin ang mga solusyon sa iyong mga problema kapag kailangan mo ito.

> **Pinaka-kapaki-pakinabang na payo**. Kapag kailangan mong magsagawa ng tiyak na operasyon sa data na hindi mo alam kung paano gawin, subukang maghanap nito sa internet. Karaniwan, maraming kapaki-pakinabang na sample na code sa Python para sa maraming tipikal na gawain sa [Stackoverflow](https://stackoverflow.com/).



## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Mga layunin sa pagkatuto at mga paunang kinakailangan

I-a-align mo ang Series ayon sa index, magfi-filter at maggugrupo ng DataFrames, hahawak ng mga bilang na naka-index ayon sa oras, at kukuha ng mga simpleng magkakasabay na paglitaw ng termino. Paunang kailangan ang batayang Python at ang mga kinakailangan sa root. Patakbuhin ang mga notebook mula sa direktoryo ng araling ito; gamitin ang lokal na makasaysayang/sintetikong mga input bago subukan ang opsyonal na panlabas na data.

## Tabular Data at Dataframes

Nakilala mo na ang tabular data nang pinag-usapan natin ang relational databases. Kapag marami kang data, at ito ay nasa maraming magkakaugnay na mga talahanayan, tiyak na makatuwiran na gamitin ang SQL para gawin ang trabaho. Gayunpaman, maraming kaso kung kailan mayroon tayong isang talahanayan ng data, at kailangan nating magkaroon ng ilang **pag-unawa** o **insights** tungkol sa data na ito, tulad ng distribusyon, ugnayan ng mga halaga, at iba pa. Sa data science, maraming pagkakataon na kailangan nating magsagawa ng mga transformasyon sa orihinal na data, kasunod ang visualization. Parehong madaling gawin ang mga hakbang na ito gamit ang Python.

May dalawang pinaka-kapaki-pakinabang na mga library sa Python na makakatulong sa iyo sa paghawak ng tabular data:

* **[Pandas](https://pandas.pydata.org/)** ay nagbibigay-daan sa iyo upang manipulahin ang tinatawag na **Dataframes**, na katulad ng mga relational tables. Maaari kang magkaroon ng mga pangalan ng kolum, at magsagawa ng iba't ibang operasyon sa mga row, column, at mga dataframes sa pangkalahatan.
* **[Numpy](https://numpy.org/)** ay isang library para sa pakikipagtrabaho sa **tensors**, ibig sabihin ay multi-dimensional **arrays**. Ang array ay may mga halaga ng parehong uri, at ito ay mas simple kaysa sa dataframe, ngunit nag-aalok ng mas maraming matematikal na operasyon, at nagdudulot ng mas mababang overhead.

Mayroon ding ilang iba pang mga library na dapat mong malaman:

* **[Matplotlib](https://matplotlib.org/)** ay isang library na ginagamit para sa data visualization at pagguhit ng mga grap
* **[SciPy](https://www.scipy.org/)** ay isang library na may ilang karagdagang siyentipikong mga function. Nakilala na natin ang library na ito nang pag-usapan ang probabilidad at estadistika

Narito ang isang piraso ng code na karaniwang ginagamit upang i-import ang mga librariyang ito sa simula ng iyong Python na programa:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Ang Pandas ay nakasentro sa ilang pangunahing konsepto.

### Series

**Series** ay isang sunud-sunod ng mga halaga, katulad ng listahan o numpy array. Ang pangunahing pagkakaiba ay ang series ay may isang **index**, at kapag nagpapatakbo tayo sa series (halimbawa, nagdaragdag), isinaalang-alang ang index. Ang index ay maaaring kasing-simpleng bilang ng hilera (ito ang default na index kapag gumawa ng series mula sa listahan o array), o maaari itong magkaroon ng mas kumplikadong istraktura, tulad ng interval ng petsa.

> **Tandaan**: May ilang panimulang Pandas na code sa kasamaang notebook [`notebook.ipynb`](notebook.ipynb). Dito ay inilalahad lamang ang ilan sa mga halimbawa, at malugod kang inaanyayahang tingnan ang buong notebook.

Isaalang-alang ang isang halimbawa: nais nating suriin ang mga benta ng ating ice-cream na lugar. Gumawa tayo ng series ng mga bilang ng benta (bilang ng mga item na naibenta bawat araw) para sa ilang panahon:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Time Series Plot](../../../../translated_images/tl/timeseries-1.80de678ab1cf727e.webp)

Ngayon sabihin na bawat linggo ay nag-oorganisa tayo ng party para sa mga kaibigan, at kumukuha tayo ng dagdag na 10 pakete ng ice-cream para sa party. Maaari tayong gumawa ng isa pang series, na naka-index sa linggo, upang ipakita ito:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Kapag pinag-add natin ang dalawang series, makukuha natin ang kabuuang bilang:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Time Series Plot](../../../../translated_images/tl/timeseries-2.aae51d575c55181c.webp)

> **Tandaan** na `items_sold + additional_items` ay magbubunga ng `NaN` (*Not a Number*) sa mga petsang wala sa `additional_items`. Iniaayon ng pandas ang dalawang Series batay sa mga label ng petsa ng mga ito. Dito `fill_value=0` ay angkop dahil ang kawalan ng lingguhang entry ay nangangahulugang walang dagdag na pakete, hindi hindi alam ang bilang ng mga benta.

Sa mga time series, maaari rin nating **i-resample** ang series gamit ang iba't ibang mga time interval. Halimbawa, sabihin na nais nating kalkulahin ang mean na dami ng benta buwan-buwan. Maaari nating gamitin ang sumusunod na code:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Monthly Time Series Averages](../../../../translated_images/tl/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

Ang DataFrame ay isang koleksyon ng mga series na may parehong index. Maaari nating pagsamahin ang ilang mga series sa isang DataFrame:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Ito ay gagawa ng isang horizontal na talahanayan na ganito:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

Maaari rin nating gamitin ang Series bilang mga kolum, at tukuyin ang mga pangalan ng kolum gamit ang diksyunaryo:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Ito ay magbibigay sa atin ng isang talahanayan na ganito:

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

**Tandaan** na maaari rin nating makuha ang layout ng talahanayang ito sa pamamagitan ng pag-transpose ng naunang talahanayan, halimbawa sa pagsusulat ng 

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Dito ang `.T` ay nangangahulugang operasyon ng pag-transpose ng DataFrame, ibig sabihin ang pagpapalit ng mga hilera at kolum, at ang `rename` na operasyon ay nagpapahintulot sa atin na palitan ang pangalan ng mga kolum upang tumugma sa naunang halimbawa.

Narito ang ilang mga pinaka-mahalagang operasyon na maaari nating gawin sa DataFrames:

**Pagpili ng kolum**. Maaari tayong pumili ng indibidwal na kolum sa pamamagitan ng pagsusulat ng `df['A']` - ang operasyong ito ay nagbabalik ng isang Series. Maaari rin tayong pumili ng subset ng mga kolum papunta sa isa pang DataFrame sa pamamagitan ng pagsusulat ng `df[['B','A']]` - ito ay nagbabalik ng isa pang DataFrame.

**Pag-filter** lamang ng ilang mga hilera ayon sa mga pamantayan. Halimbawa, upang mapanatili lamang ang mga hilera kung saan ang kolum `A` ay mas malaki sa 5, maaari nating isulat ang `df[df['A']>5]`.

> **Tandaan**: Ang paraan ng pag-filter ay ang sumusunod. Ang expression na `df['A']<5` ay nagbabalik ng boolean series, na nagsasaad kung ang expression ay `True` o `False` para sa bawat elemento ng orihinal na series `df['A']`. Kapag ginamit ang boolean series bilang index, ibinabalik nito ang subset ng mga hilera sa DataFrame. Kaya hindi pwedeng gumamit ng arbitrary Python boolean expression, halimbawa ang pagsusulat ng `df[df['A']>5 and df['A']<7]` ay mali. Sa halip, dapat gamitin ang espesyal na `&` na operasyon sa boolean series, isusulat ang `df[(df['A']>5) & (df['A']<7)]` (*mahalaga ang mga panaklong dito*).

**Paglikha ng mga bagong computable na kolum**. Madali tayong makalikha ng mga bagong computable na kolum para sa ating DataFrame gamit ang intuitive na expression tulad nito:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Ang halimbawang ito ay nagkalkula ng divergence ng A mula sa mean value nito. Ang tunay na nangyayari dito ay kinukwenta natin ang isang series, at pagkatapos ay iniaassign ang series na ito sa kaliwang bahagi, na lumilikha ng isa pang kolum. Kaya hindi natin pwedeng gamitin ang mga operasyon na hindi compatible sa series, halimbawa, ang code sa ibaba ay mali:

```python
# Mali na code -> df['ADescr'] = "Mababa" kung ang df['A'] < 5 kung hindi naman ay "Mataas"
df['LenB'] = len(df['B']) # <- Maling resulta
``` 

Ang huling halimbawa, bagama't tama ang sintaks, ay nagbibigay ng maling resulta, dahil inaassign nito ang haba ng series `B` sa lahat ng halaga sa kolum, at hindi ang haba ng bawat indibidwal na elemento gaya ng ating nilayon.

Kung kailangan nating magcompute ng mga kumplikadong expression tulad nito, maaari nating gamitin ang function na `apply`. Ang huling halimbawa ay maaaring isulat tulad ng sumusunod:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# o
df['LenB'] = df['B'].apply(len)
```

Pagkatapos ng mga operasyon sa itaas, makakakuha tayo ng sumusunod na DataFrame:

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

**Pagpili ng mga hilera base sa mga numero** ay maaaring gawin gamit ang `iloc` na konstruksyon. Halimbawa, upang pumili ng unang 5 hilera mula sa DataFrame:

```python
df.iloc[:5]
```

**Pagrupo** ay madalas gamitin upang makakuha ng resulta na katulad ng *pivot tables* sa Excel. Sabihin na nais nating kalkulahin ang mean na halaga ng kolum `A` para sa bawat bilang ng `LenB`. Maaari nating i-group ang ating DataFrame sa pamamagitan ng `LenB`, at tawagin ang `mean`:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Kung kailangan nating kalkulahin ang mean at bilang ng mga elemento sa grupo, maaari nating gamitin ang mas kumplikadong `aggregate` function:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Ito ay nagbibigay sa atin ng sumusunod na talahanayan:

| LenB | Count | Mean     |
| ---- | ----- | -------- |
| 1    | 1     | 1.000000 |
| 2    | 1     | 3.000000 |
| 3    | 2     | 5.000000 |
| 4    | 3     | 6.333333 |
| 6    | 2     | 6.000000 |

### Pagkuha ng Data

Nakita na natin kung paano bumuo ng Series at DataFrames mula sa mga Python object. Maaari ring manggaling ang data sa isang CSV file. Mula sa direktoryo ng araling ito, i-load ang kasamang honey dataset gamit ang:

```python
df = pd.read_csv('../../data/honey.csv')
```

Makikita natin ang higit pang mga halimbawa ng pag-load ng data, kabilang ang pagkuha nito mula sa mga panlabas na website, sa seksyong "Challenge"


### Pag-print at Pag-plot

Madalas kailangan ng isang Data Scientist na siyasatin ang data, kaya mahalagang makita ito nang biswal. Kapag malaki ang DataFrame, kadalasan gusto lang nating siguraduhin na tama ang ginagawa natin sa pamamagitan ng pag-print ng unang ilang mga hilera. Magagawa ito sa pamamagitan ng pagtawag sa `df.head()`. Kung isinasagawa mo ito mula sa Jupyter Notebook, ipo-print nito ang DataFrame sa magandang tabular na anyo.

Nakita rin natin ang paggamit ng `plot` function upang i-visualize ang ilang column. Habang napaka-kapaki-pakinabang ng `plot` para sa maraming gawain, at sinusuportahan ang maraming iba't ibang uri ng graph sa pamamagitan ng parameter na `kind=`, palagi kang maaaring gumamit ng raw `matplotlib` library upang mag-plot ng mas kumplikadong bagay. Tatalakayin natin nang detalyado ang data visualization sa hiwalay na mga aralin.

Sinasaklaw ng overview na ito ang pinakamahalagang mga konsepto ng Pandas, gayunpaman, napakayaman ng library, at walang hangganan sa maaari mong gawin dito! Ngayon ay ilalapat natin ang kaalaman na ito para lutasin ang isang espesipikong problema.

## 🚀 Hamon 1: Pagsusuri ng Pagkalat ng COVID

Una, suriin **mga iniulat na kaso ng COVID-19 sa nakaraan**, gamit ang naka-bundle na snapshot ng Johns Hopkins CSSE na sumasaklaw mula **22 Enero–15 Hunyo 2020**. Ang [repositoryong pinagmulan](https://github.com/CSSEGISandData/COVID-19) ay huminto sa pang-araw-araw na pag-update noong 10 Marso 2023. Mga iniulat na bilang ang mga ito, hindi ang kabuuan ng lahat ng impeksiyon o ang kasalukuyang pagsubaybay. Ipinapakita ng notebook ang saklaw ng petsa nito at binabasa ang lokal na talahanayan ng populasyon, kaya gumagana offline ang default na pagsusuri.

Dahil nais nating ipakita kung paano harapin ang data, iniimbitahan ka naming buksan ang [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) at basahin ito mula sa simula hanggang dulo. Maaari mo ring patakbuhin ang mga cell, at gawan ang ilang mga hamon na iniwan namin para sa iyo sa dulo.

![COVID Spread](../../../../translated_images/tl/covidspread.f3d131c4f1d260ab.webp)

> Kung hindi mo alam kung paano patakbuhin ang code sa Jupyter Notebook, tingnan ang [artikulong ito](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Paggawa sa Hindi Istrakturadong Data

Bagaman madalas na dumarating ang data sa tabular na anyo, sa ilang mga kaso kailangan nating harapin ang hindi gaanong istrakturadong data, halimbawa, teksto o mga larawan. Sa kasong ito, upang magamit ang mga teknik sa pagproseso ng data na nakita natin sa itaas, kailangan nating **kunin** ang istrakturadong data. Narito ang ilang mga halimbawa:

* Pagkuha ng mga keyword mula sa teksto at pag-alam kung gaano kadalas lumilitaw ang mga keyword na iyon
* Paggamit ng mga neural network upang kumuha ng impormasyon tungkol sa mga bagay sa larawan
* Pagkuha ng mga dimensyon ng larawan o mga label ng mga bagay, habang sinusuri ang mga pahintulot at kawalan ng katiyakan

## 🚀 Hamon 2: Pagsusuri ng mga Papel tungkol sa COVID

Magsanay sa pagproseso ng teksto gamit ang walong **kathang-isip na abstrak** na naka-embed sa notebook. Ginagawang madaling ulitin ng maliit na fixture na ito na lisensyado ng repository ang default na ehersisyo nang hindi nangangailangan ng malaking download. Hindi ito tunay na biomedical corpus at hindi ito maaaring pagbatayan ng mga rekomendasyon sa paggamot.

Ang opsyonal na landas para sa totoong datos ay gumagamit ng makasaysayang [CORD-19 dataset](https://github.com/allenai/cord19). Ang huling release nito ay **2 Hunyo 2022**, na may mahigit isang milyong naka-index na papel ayon sa mga tagapangasiwa nito. Kunin `metadata.csv` mula sa opisyal na mga tagubilin sa release o Kaggle (maaaring kailanganin ang pagpaparehistro), suriin ang dataset at mga lisensya ng bawat papel, at itakda `CORD19_METADATA` sa isang lokal na CSV path. Itala ang source URL, petsa ng release, laki sa byte, at SHA-256 digest. Nakalista ang huling kumpletong archive bilang **18.7 GB**; iwasang mag-download ng buong teksto para lamang makuha ang metadata. Walang awtomatikong nagaganap na panlabas na pag-download.

Nangangailangan ang parehong landas ng `abstract` at `publish_time` mga column. Nagiging walang laman na teksto ang mga nawawalang abstract; iniuulat ang mga petsang hindi ma-parse at inaalis ang mga ito sa mga pagsusuring may petsa, pero hindi sa lahat ng bilang ng termino. Binibilang ng notebook ang mga pagbanggit sa buong salita at bumubuo ng **11 × 7 na di-negatibong matrix ng sabayang paglitaw**. Hindi patunay ang magkasamang pagbanggit na ginagamot ng isang gamot ang isang kondisyon; mahalaga ang negasyon, bias sa publikasyon, at pabago-bagong dami ng publikasyon. Hindi binubura ang mga bilang sa Enero para lang maging mas makinis ang mga plot.

Buksan ang [`notebook-papers.ipynb`](notebook-papers.ipynb) at basahin ito mula sa taas hanggang baba. Maaari mo ring patakbuhin ang mga cell, at gawan ang ilang mga hamon na iniwan namin para sa iyo sa dulo.

![Covid Medical Treatment](../../../../translated_images/tl/covidtreat.b2ba59f57ca45fbc.webp)

## Pagproseso ng Data ng Larawan

Kamakailan, nakabuo ng napakalakas na mga modelo ng AI na nagpapahintulot sa atin na maintindihan ang mga larawan. Maraming mga gawain ang maaaring malutas gamit ang mga pre-trained neural networks, o cloud services. Ilan sa mga halimbawa ay:

* **Pag-uuri ng larawan** nagtatalaga ng larawan sa isang paunang itinakdang kategorya.
* **Pagtukoy ng mga bagay** hinahanap ang mga bagay at hinuhulaan ang mga kategorya ng mga ito.
* **Pagtukoy ng mukha** hinahanap ang mga mukha; iba ito sa pagtukoy kung sino ang isang tao at hindi nito itinatakda ang kanilang emosyon, pagkakakilanlang pangkasarian, o edad.

Mga opsyonal na konsepto ang mga ito, hindi kinakailangan para maglaan ng serbisyo sa cloud. Ang [mga aralin sa computer vision ng AI for Beginners](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) ay nagbibigay ng karagdagang landas para maunawaan ang mga konsepto. Pinananatili ng kursong ito ang klasikal na data science at Azure Machine Learning para sa mga susunod nitong pagsasanay sa cloud.

**Paalala sa serbisyo (sinuri noong Disyembre 2026):** Face API [dokumentasyon ng mga attribute](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) ay nagsasaad na hindi na available ang mga kakayahan para sa emosyon at kasarian, at limitado ang mga kakayahang may kaugnayan sa edad. Huwag sundin ang mga lumang workshop na nangangakong walang limitasyong paghihinuha. Tingnan ang [kasalukuyang pangkalahatang-ideya](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) at [patakaran sa limitadong pag-access](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) bago isaalang-alang ang isang serbisyong biometriko. May mga kinakailangan sa pagiging kwalipikado at pag-apruba ang mga feature ng pagkilala. Kumuha ng naaangkop na pahintulot, bawasan ang panahong pinananatili ang data, at iwasang maghinuha ng mga panloob na kalagayan ng mga tao batay sa kanilang hitsura.

## Konklusyon

Kahit mayroon ka nang istrakturadong o hindi istrakturadong data, gamit ang Python maaari mong gawin ang lahat ng hakbang na may kaugnayan sa pagproseso at pag-unawa sa data. Marahil ito ang pinaka flexible na paraan ng pagproseso ng data, at ito ang dahilan kung bakit karamihan sa mga data scientist ay gumagamit ng Python bilang pangunahing kasangkapan nila. Ang pag-aaral ng Python nang malalim ay marahil isang magandang ideya kung seryoso ka sa iyong paglalakbay sa data science!

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Pagsusuri at Sariling Pag-aaral

**Mga Aklat**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Mga Online na Mapagkukunan**

* Opisyal [10 minuto para sa Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) na tutorial
* [Dokumentasyon tungkol sa Visualization ng Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [ML para sa mga Nagsisimula: paghahanda ng datos para sa regression](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) Iniuugnay nito ang mga talahanayan at plot na ito sa klasikong prediksyon; pandagdag ito, hindi pamalit sa araling ito.

### Pag-setup at mga resulta ng sanggunian

Gamitin ang root [gabay sa pag-install](../../INSTALLATION.md) at mga kinakailangan, pagkatapos ay patakbuhin ang mga Python notebook mula sa direktoryo ng araling ito. Walang notebook na nag-i-install ng mga package. Pinipili ng pangunahing halimbawa ng pagpapangkat ang mga numerikong `A` at `DivA` na column nang tahasan; siyam ang kabuuang bilang ng mga pangkat. `ME` ay ang dalas ng resampling sa katapusan ng buwan. Hindi nangangailangan ng network ang mga path na COVID at synthetic-papers.

Ang opsyonal na [R notebook](R/notebook.ipynb) ay gumagamit ng R kernel at ng `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, at `repr` mga package. Patakbuhin ito mula sa `R`; gumagamit ito ng nabuong datos at hindi ito napatutunayan sa pamamagitan ng pagpapatakbo ng Python. I-install ang mga dependency ng R sa labas ng notebook ayon sa mga tagubilin para sa iyong kapaligiran ng R.

Kung mayroon nang `Rscript` at available na ang anim na package na iyon, patakbuhin ang validation gate na hindi nangangailangan ng pag-install mula sa root ng repository:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

Gumagamit lamang ang runner ng standard library ng Python upang kunin nang walang pagbabago ang bawat cell ng R code, pagkatapos ay tinatawag nito ang `Rscript --vanilla` gamit ang `R` direktoryo ng notebook na ito bilang direktoryo nito sa pagtatrabaho. Sinusuri nito ang mga petsa sa leap year, 52 pagdaragdag ng araw ng Linggo, paghawak sa mga nawawalang value, mga buwanang mean, mga mean ayon sa grupo/mga bilang, at limang PDF plot na tig-isang pahina. Tahasan nitong ipinapakita ang mga nakikitang ggplot expression, alinsunod sa gawi ng notebook sa pagpapakita. Hindi ito kailanman nagsasagot ng mga ehersisyo, nag-i-install ng mga package, o nag-e-edit ng notebook.

Iniimbak ang mga artifact sa isang natatanging direktoryo sa ilalim ng `2-Working-With-Data/tests/artifacts`; gamitin ang `--output-dir <directory>` upang pumili ng ibang root directory para sa mga artifact. Iniuulat ang kawalan ng R o mga package bilang **BLOCKED** na may hindi serong status, hindi bilang pumasa. May 180 segundong timeout ang execution. Maaaring patakbuhin ang mga structural test nang walang R gamit ang `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, ngunit hindi nila **napatutunayan** na naisasagawa ang mga halimbawa sa R.

**Pag-aaral ng Python**

* [Matuto ng Python sa Masayang Paraan gamit ang Turtle Graphics at Fractals](https://github.com/shwars/pycourse)
* [Umpisahan ang Iyong Unang Hakbang sa Python](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Learning Path sa [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Takdang Aralin

[Gumawa ng mas detalyadong pag-aaral ng data para sa mga hamon sa itaas](assignment.md)

## Mga Pinagmulan

Ang araling ito ay isinulat nang may ♥️ ni [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->