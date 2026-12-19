# Pagpapakita sa mga Ugnayan: Lahat Tungkol sa Pulot 🍯

|![ Sketchnote ni [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tl/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Pagpapakita sa mga Ugnayan – _Sketchnote ni [@nitya](https://twitter.com/nitya)_ |

Bilang pagpapatuloy ng mga halimbawang nakatuon sa kalikasan, tuklasin ang mga ugnayan ng produksyon ng pulot, dami ng kolonya, ani, at presyo gamit ang dataset na nagmula sa [Kagawaran ng Agrikultura ng Estados Unidos](https://www.nass.usda.gov/About_NASS/index.php). Mga estado at taon ang inilalarawan ng mga row, hindi mga uri ng pulot.

Ang makasaysayang dataset na ito ay may 626 obserbasyon mula sa 44 na estado ng U.S. noong 1998–2012, na may isang row para sa bawat estado at taon na nag-ulat ng datos/. Nag-iiba-iba ang saklaw ng datos sa bawat taon. Mga nominal na USD kada libra ang mga presyo (hindi isinaayos ayon sa implasyon); sinusukat ang produksyon sa libra at ang ani sa libra kada kolonya. Maaaring magpakita ng mga ugnayan ang mga obserbasyong ito, pero hindi nito mapatutunayan kung ano ang sanhi ng mga pagbabago sa kalusugan ng mga bubuyog o mailalarawan ang mga kondisyon sa kasalukuyan.

Maaari mong alamin kung paano nag-iiba ang produksyon at presyo sa loob ng isang estado, o ihambing ang ani kada kolonya sa iba't ibang estado. Nagkakapatong ang panahong ito at ang mga ulat tungkol sa [colony collapse disorder](https://npic.orst.edu/envir/ccd.html), pero walang direktang sukat ang dataset na ito tungkol sa karamdamang iyon, mga sakit, o kalusugan ng mga indibidwal na bubuyog.

## [Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Sa leksiyong ito, maaari mong gamitin ang Seaborn, na nagamit mo na dati, bilang mahusay na aklatan para mailarawan ang mga ugnayan ng mga baryabol. Partikular na kapaki-pakinabang ang paggamit ng `relplot` function na nagbibigay-daan sa mabilis na paglikha ng mga scatter plot at line plot upang mailarawan ang “[mga ugnayang estadistikal](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)”, na tumutulong sa data scientist na higit na maunawaan kung paano nagkakaugnay ang mga baryabol.

## Mga scatterplot

Gumamit ng scatterplot upang ipakita kung paano nagbago ang presyo ng pulot sa bawat estado, taon-taon. Gamit ang `relplot`ng Seaborn, maginhawang pinagsasama-sama ang datos ng mga estado at ipinapakita ang mga data point para sa parehong kategorya at numerikong datos. 

Magsimula tayo sa pag-import ng datos at Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Mapapansin mong may ilang kawili-wiling column ang datos tungkol sa pulot, kabilang ang taon at presyo kada libra. Suriin natin ang datos na ito, na pinagsama-sama ayon sa estado sa U.S.:

| estado | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | taon |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Gumawa ng payak na scatterplot upang ipakita ang ugnayan ng presyo kada libra ng pulot at ng estadong pinagmulan nito sa U.S. Gawing sapat ang taas ng `y` axis upang maipakita ang lahat ng estado:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![scatterplot 1](../../../../translated_images/tl/scatter1.5e1aa5fd6706c5d1.webp)

Ngayon, ipakita ang parehong datos gamit ang paleta ng kulay-pulot upang ipakita kung paano nagbabago ang presyo sa paglipas ng mga taon. Magagawa mo ito sa pamamagitan ng pagdaragdag ng parameter na 'hue' upang ipakita ang pagbabago taon-taon:

> ✅ Para sa mga nakaayos na halaga gaya ng taon, pumili ng sunod-sunod na paleta na may malinaw na paglipat mula maliwanag tungo sa madilim. Tingnan ang [gabay sa mga paleta ng kulay ng Seaborn](https://seaborn.pydata.org/tutorial/color_palettes.html). Panatilihin ang legend at magbigay ng alternatibong talahanayan; hindi naa-access ng lahat ng mambabasa ang impormasyong kulay lang ang gamit.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![scatterplot 2](../../../../translated_images/tl/scatter2.c0041a58621ca702.webp)

Suriin ang aktuwal na mga halaga ng isang estado sa halip na umasa lamang sa mga kulay. Mas mataas ang nominal na presyo sa Arizona sa dulo ng panahong ito kaysa sa simula, pero hindi ito tumataas taun-taon:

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


Ang isa pang paraan ng pag-encode sa taon ay laki ng tuldok sa halip na kulay. Ipinapakita ng mas malalaking tuldok ang mas huling mga taon, hindi ang mas mataas na presyo; ipinapakita pa rin ng pahalang na posisyon ang presyo. Makakatulong ang legend ng laki upang maiba ng mga mambabasa ang dalawang encoding:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Makikita mong unti-unting lumalaki ang mga tuldok.

![scatterplot 3](../../../../translated_images/tl/scatter3.3c160a3d1dcb36b3.webp)

Makatutulong ba ang mga pagbabago sa produksyon upang maipaliwanag ang mga padron ng presyo? Isa itong tanong na dapat siyasatin, hindi isang konklusyon. Hindi kayang paghiwa-hiwalayin ng mga rekord na ito lamang ang mga epekto ng suplay, demand, implasyon, pagbabago sa pag-uulat, o kapaligiran. Magsimula sa paghahambing ng mga buod kada taon.

## Mga line chart

Tanong: May malinaw bang pagtaas sa presyo ng pulot kada libra taon-taon? Pinakamadali itong malaman sa paggawa ng iisang line chart:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Karaniwang tumataas ang karaniwang presyo ng mga estado sa kabuuan ng panahong ito, pero hindi ito tumataas bawat taon. Halimbawa, tumataas ito mula sa humigit-kumulang $1.37/kada libra noong 2002 hanggang $1.49/kada libra noong 2003, pagkatapos ay bumababa sa $1.28/kada libra noong 2004. Nagbabago rin ang bilang ng mga estadong nag-ulat ng datos mula 44 tungo sa 41 noong 2004.

![line chart 1](../../../../translated_images/tl/line1.f36eb465229a3b1f.webp)

✅ Tahasan nating pinagsasama-sama ang datos bago ito iguhit: `mean_price` ang hindi tinitimbang na karaniwang presyo ng mga estadong nag-ulat ng datos, hindi ang presyong pambansa na tinimbang ayon sa produksyon. `totalprod` at `numcol` ay mga kabuuan mula sa mga estadong nag-ulat ng datos. `yieldpercol` ang kabuuang produksyon na hinati sa kabuuang bilang ng mga kolonya (ani na tinimbang ayon sa bilang ng kolonya). `estimator=None, errorbar=None` upang maiwasan ang pangalawang pagsasama-sama o bootstrap confidence band. Hindi maipapakita ng pagitan sa paligid ng karaniwang halaga ng mga estado ang kawalang-katiyakan ng pambansang kabuuan. Tingnan ang [tutorial ng Seaborn tungkol sa mga ugnayan](https://seaborn.pydata.org/tutorial/relational.html).

Tumaas ba o bumaba ang produksyon ng pulot ng mga estadong nag-ulat mula 2002 hanggang 2003? Ihambing ang mga kabuuan kada taon:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![line chart 2](../../../../translated_images/tl/line2.a5b3493dc01058af.webp)

Tumaas ang produksyon mula 171,265,000 lb noong 2002 tungo sa 181,372,000 lb noong 2003, kung saan 44 na estado ang nag-ulat sa parehong taon. Parehong tumaas ang produksyon at karaniwang presyo ng mga estado sa panahong iyon; hindi inilalarawan ng payak na paliwanag na “nagdudulot ng mas mataas na presyo ang mas mababang produksyon” ang paghahambing na ito.

Hindi natutukoy ng paghahambing na ito ang sanhi ng pagbabago sa presyo. Susunod, suriin ang mga obserbasyon sa antas ng estado upang makita kung aling mga padron ang natatakpan ng mga taunang kabuuan.

## Mga facet grid

Ang **facet grid** ay inuulit ang parehong chart sa magkakahiwalay na panel para sa mga pangkat ng obserbasyon. Dito, ipinapakita ng bawat panel ang isang taon gamit ang parehong mga baryabol at iskala sa mga axis, kaya mas madaling paghambingin ang mga ito. Marami na ang labinlimang panel para sa mga taon: iwasang hatiin ayon sa estado at taon nang sabay maliban kung masusundan pa rin ng mga mambabasa ang resulta.

Gumawa ng facet grid sa pamamagitan ng patuloy na paggamit ng `relplot` gaya ng inirerekomenda ng [dokumentasyon ng Seaborn](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Ang bawat punto ay obserbasyon ng isang estado/at taon. Huwag pagdugtungin ng linya ang magkakaibang estado: wala silang likas na pagkakasunod-sunod sa axis na ito. Ihambing ang ani at bilang ng kolonya sa bawat taon, na may tatlong facet bawat hanay:

![facet grid](../../../../translated_images/tl/facet.6a34851dcd540050.webp)

Hanapin ang mga estadong may di-pangkaraniwang dami ng kolonya o ani, at beripikahin sa talahanayan ang anumang puntong nais siyasatin. Hindi pinatutunayan ng magkakahawig na panel na hindi nagbago ang mga kondisyon.

## Mga chart na may dalawang linya

Ang **line chart na may dalawang axis** ay gumagamit ng iisang pahalang na axis ngunit may magkahiwalay na iskala sa patayong axis para sa bawat serye. Ang [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) ng Matplotlib ay nagbibigay-daan sa paghahambing ng kabuuang bilang ng kolonya at ani kada kolonya, na may magkaibang yunit. Basahin ang bawat linya gamit ang sarili nitong axis na may label:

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

![mga nakapatong na plot](../../../../translated_images/tl/dual-line.a4c28ce659603fab.webp)

Magkakahiwalay ang mga iskala ng dalawang axis: hindi nangangahulugan ng magkapantay na halaga o sanhi ang pagkakasalubong ng mga linya. Subukan ang magkahiwalay at patayong magkatapat na chart bilang alternatibong mas madaling unawain. Ipinapakita ng mga makasaysayang larawan sa itaas ang mga naunang bersyon; ipinapakita naman ngayon ng mga halimbawang maaaring patakbuhin ang tahasang mga kabuuan ng mga estadong nag-ulat, tinimbang na ani, at mga scatter facet. Unawain lamang ang panahong 1998–2012 at tingnan kung may pagbabago sa `annual['states']` saklaw ng datos.

Sige, mga bubuyog, sige!

🐝❤️

## 🚀 Hamon

Sa leksiyong ito, higit mong natutuhan ang iba pang gamit ng mga scatterplot at line grid, kabilang ang mga facet grid. Hamunin ang sarili na gumawa ng facet grid gamit ang ibang dataset, marahil ay dataset na ginamit mo bago ang mga leksiyong ito. Pansinin kung gaano katagal gawin ang mga ito at kung bakit kailangang pag-isipang mabuti kung ilang grid ang iguguhit gamit ang mga paraang ito.

## [Pagsusulit pagkatapos ng leksiyon](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Pagbabalik-aral at sariling pag-aaral

Maaaring simple o masalimuot ang mga line plot. Magbasa pa sa [dokumentasyon ng Seaborn](https://seaborn.pydata.org/generated/seaborn.lineplot.html) tungkol sa iba't ibang paraang magagamit mo sa paggawa ng mga ito. Subukang pagandahin ang mga line chart na ginawa mo sa leksiyong ito gamit ang iba pang paraang nakalista sa dokumentasyon.

## Takdang-aralin

[Sumisid sa pugad ng bubuyog](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->