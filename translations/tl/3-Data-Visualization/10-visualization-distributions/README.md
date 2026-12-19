# Paglalarawan sa mga Distribusyon

|![ Sketchnote ni [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tl/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Paglalarawan sa mga Distribusyon - _Sketchnote ni [@nitya](https://twitter.com/nitya)_ |

Sa nakaraang aralin, sinuri mo ang mga kahina-hinalang halaga ng wingspan at inihambing ang mga kategorya ng ibon batay sa haba. Dito, aalamin mo kung paano nakapamahagi ang mga sukat sa mga nakalistang species. Dapat siyasatin ang kahina-hinalang halaga; hindi awtomatikong nangangahulugan na mali ang isang outlier.

## [Pagsusulit bago ang aralin](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Suriin ang dataset ng mga ibon

Isa pang paraan ng pagsusuri sa datos ay tingnan ang distribusyon nito, o kung paano nakaayos ang datos sa kahabaan ng isang axis. Halimbawa, maaaring gusto mong malaman ang pangkalahatang distribusyon sa dataset na ito ng maximum na wingspan o maximum na bigat ng katawan ng mga ibon sa Minnesota. 

Tuklasin natin ang ilang katotohanan tungkol sa mga distribusyon ng datos sa dataset na ito. Sa _notebook.ipynb_ na file sa root folder ng folder ng araling ito, i-import ang Pandas, Matplotlib, at ang iyong datos:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


Sa pangkalahatan, mabilis mong makikita ang pagkakabahagi ng datos gamit ang scatter plot, gaya ng ginawa natin sa nakaraang aralin:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![maximum na haba ayon sa order](../../../../translated_images/tl/scatter-wb.9d98b0ed7f0388af.webp)

Kinakatawan ng bawat punto ang maximum na haba sa sentimetro ng isang species, na pinangkat ayon sa biyolohikal na order. Para makita kung ilang species ang nasa bawat saklaw ng isang sukat, gumamit ng histogram.

## Paggamit ng mga histogram

Ang **histogram** ay naghahati sa mga numerikal na halaga sa mga pagitan na tinatawag na **mga bin**, at binibilang ang mga obserbasyon sa bawat pagitan. Di-gaya ng bar chart ng mga pinangalanang kategorya, gumagamit ng numerikal na iskala ang pahalang na axis nito. Dito, `kind='hist'` gumuguhit ng histogram ng maximum na bigat ng katawan; isang species ang binibilang sa bawat hanay, hindi isang indibidwal na ibon.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribusyon sa buong dataset](../../../../translated_images/tl/dist1-wb.0d0cac82e2974fbb.webp)

Mas mababa sa 2,000 g ang maximum na bigat ng katawan ng karamihan sa mga nakalistang species. Subukan ang 30 bin sa halip na 10 para makita ang mas detalyadong pagkakabahagi. Binabago ng pagpili ng mga bin ang ipinapakita, hindi ang mga obserbasyon na pinagbabatayan nito:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribusyon sa buong dataset gamit ang mas malalaking bin](../../../../translated_images/tl/dist2-wb.2c0a7a3499b2fbf5.webp)

Ang buong distribusyon ay **nakahilig pakanan**: karamihan sa mga obserbasyon ay nasa mababang dulo, at may mahabang buntot patungo sa mas mabibigat na halaga. Para pag-aralan ang mas maliliit na species, pumili ng subset—ngunit ilarawan nang malinaw ang filter, dahil hindi na kinakatawan ng bagong chart ang lahat ng species.

Pumili ng mga species na ang maximum na bigat ng katawan ay higit sa 1 g at mas mababa sa 60 g, at gumamit ng 40 bin:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![na-filter na histogram](../../../../translated_images/tl/dist3-wb.64b88db7f9780200.webp)

✅ Para bumalik sa buong distribusyon, i-plot ang `birds['MaxBodyMass']` sa halip na `filteredBirds['MaxBodyMass']`. Magkaibang operasyon ang pagpili ng column at pag-filter ng mga row.

May magagandang pagpapahusay din sa kulay at mga label na maaari mong subukan sa histogram:

Ang **2D histogram** ay naghahati sa dalawang numerikal na axis sa mga parihabang bin. Ipinapakita ng kulay ng bawat parihaba kung ilang obserbasyon ang nasa magkaparis na saklaw na iyon. Ihambing ang maximum na bigat ng katawan sa gramo at ang maximum na haba sa sentimetro:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

Ipinapakita ng color bar ang bilang ng mga species, hindi ang lakas ng ugnayan. Siyasatin kung saan nagkukumpol ang mga obserbasyon, at pagkatapos ay tingnan kung nananatili ang tila ugnayan kapag nag-iba ang pagpili ng mga bin.

![2D plot](../../../../translated_images/tl/2D-wb.ae22fdd33936507a.webp)

Karaniwang mahusay gumana ang mga histogram sa numerikal na datos. Paano kung kailangan mong makita ang mga distribusyon batay sa tekstuwal na datos? 

## Suriin ang distribusyon ng tekstuwal na datos sa dataset 

May kasama ring kapaki-pakinabang na impormasyon ang dataset na ito tungkol sa kategorya ng ibon, genus, species, at pamilya nito, pati na rin sa katayuan nito sa konserbasyon. Suriin natin ang impormasyong ito tungkol sa konserbasyon. Ano ang distribusyon ng mga ibon ayon sa katayuan nila sa konserbasyon?

> ✅ Sa dataset, gumagamit ng ilang daglat para ilarawan ang katayuan sa konserbasyon. Nagmula ang mga daglat na ito sa [Mga Kategorya ng IUCN Red List](https://www.iucnredlist.org/), isang organisasyong nagtatala ng katayuan ng mga species.
> 
> - CR: Lubhang Nanganganib
> - EN: Nanganganib
> - EX: Nalipol
> - LC: Hindi Nanganganib
> - NT: Malapit Nang Manganib
> - VU: Mahina

Pangkatin ang mga numerikal na minimum na wingspan ayon sa katayuan sa konserbasyon. Gamitin ang parehong mga hangganan ng bin para sa bawat pangkat upang maihambing ang mga bilang. Dito, **pinagsasalansan natin** ang mga bilang: kasama sa kabuuang taas ang lahat ng species sa bin na iyon. Samantala, ang **pagpapatong**, ay gumuguhit ng magkakapatong na transparent na bar nang hindi pinagdaragdag ang mga taas ng mga ito. Bilang ang ipinapakita ng y axis, hindi wingspan o bigat.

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

![pagtutugma ng wingspan at katayuan sa konserbasyon](../../../../translated_images/tl/histogram-conservation-wb.3c40450eb072c14d.webp)

May 179 species na LC, 10 na NT, 3 na VU, at 1 na EN sa na-filter na sample; walang obserbasyon para sa EX at CR. Kaya pangunahing sumasalamin ang mga hilaw na bilang sa pangkat na LC, hindi sa ebidensiyang nahuhulaan ng wingspan ang katayuan sa konserbasyon. Ihambing ang mga proporsyon o gumamit ng iba pang filter bago maghinuha. Nauna ang makasaysayang ilustrasyon sa itaas kaysa sa bersiyong gumagamit ng magkakatulad na bin at nagsasalansan ng mga ito; dapat taglay ng kasalukuyan mong chart ang mga label at bilang na tinukoy sa code.

## Mga density plot

Ang **kernel density estimate ((KDE))** ay gumuguhit ng makinis na tantiya ng distribusyon ng numerikal na datos. Densidad ng posibilidad ang ipinapakita ng patayong axis, hindi bilang: 1 ang lawak sa ilalim ng isang normalisadong kurba. Walang kaugnayan ito sa densidad ng populasyon ng mga ibon, na mangangailangan ng bilang ng mga indibidwal na ibon sa bawat yunit ng lawak.

Para gumamit ng mga density plot, kilalanin ang isang bagong plotting library, ang [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Pagkatapos i-load ang Seaborn, subukan ang isang payak na density plot:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Density plot](../../../../translated_images/tl/density1.8801043bd4af2567.webp)

Ibinubuod ng kurba ang kaparehong mga halaga ng minimum na wingspan gaya ng histogram, pero hindi direktang maihahambing ang taas nito sa bilang ng isang bar. Gaya ng [ipinaliliwanag ng dokumentasyon ng Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) , maaaring ikubli ng pagpapakinis ang estruktura o umabot lampas sa mga wastong hangganan. Dapat siyasatin ang di-pangkaraniwang mga obserbasyon sa datos, hindi awtomatikong alisin ang mga ito.

Ngayon, tantiyahin ang distribusyon ng maximum na bigat ng katawan. Tinatantiya nito ang densidad mula sa orihinal na mga obserbasyon; hindi nito pinapakinis ang taas ng dati nang histogram:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![mas pinakinis na linya ng bigat ng katawan](../../../../translated_images/tl/density2.8e7647257060ff54.webp)

Kinokontrol ng **bandwidth** ang pagpapakinis. Mas maraming lokal na pagbabago ang ipinapakita ng mas maliit na `bw_adjust` halaga; mas pinakikinis naman ng mas malaking halaga. Hindi awtomatikong mas tumpak ang alinman sa dalawang setting:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![hindi gaanong pinakinis na linya ng bigat ng katawan](../../../../translated_images/tl/density3.84ae27da82f31e6b.webp)

✅ Basahin ang tungkol sa mga parameter na magagamit para sa ganitong uri ng plot at mag-eksperimento!

Ihambing ang mga distribusyon ng bigat ng katawan ayon sa biyolohikal na order. Gamit ang `common_norm=False`, may lawak na 1 ang kurba ng bawat pangkat, kaya mga hugis ang inihahambing mo sa halip na laki ng mga pangkat. Magtabi ng talahanayan ng bilang sa plot para ipakita kung gaano karaming datos ang pinagbabatayan ng bawat kurba:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![bigat ng katawan ayon sa order](../../../../translated_images/tl/density4.e9d6c033f15c500f.webp)

Maaari mo ring paghambingin ang dalawang baryabol. Kailangan ng kernel density estimate na ((KDE)) ng sapat na bilang ng nagkakaibang obserbasyon. Panatilihing nakikita bilang mga punto ang lahat ng species, pero tantiyahin lamang ang densidad para sa mga pangkat na may hindi bababa sa limang obserbasyon at nonsingular na covariance na may (pagkakaiba-iba sa magkabilang direksiyon). Hindi ginagarantiyahan ng pananggalang na ito sa pagtuturo ang pagiging maaasahan ng estadistika.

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

![maramihang densidad na magkakapatong](../../../../translated_images/tl/multi.56548caa9eae8d0f.webp)

Nananatiling nakikita bilang mga punto ang tatlong obserbasyong Vulnerable at ang iisang obserbasyong Endangered, hindi bilang mga contour ng densidad na hindi maaasahan. Magsaliksik kung susuporta ang mas malaking sample sa tila pagpapangkat bago ito bigyang-kahulugan.

## 🚀 Hamon

Humanap ng mga halimbawa ng histogram na ginagamit sa ibang larangan. Anong sukat ang ipinapakita, ano ang binibilang ng bawat bin, at paano naaapektuhan ng lapad ng bin ang ipinahihiwatig? Hindi awtomatikong mas kapaki-pakinabang ang mas komplikadong chart.

## [Pagsusulit pagkatapos ng aralin](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Pagbabalik-aral at Sariling Pag-aaral

Sa araling ito, ginamit mo ang Matplotlib at sinimulan mong gamitin ang Seaborn para gumawa ng mas sopistikadong mga chart. Magsaliksik tungkol sa `kdeplot` sa Seaborn, isang “tuloy-tuloy na kurba ng densidad ng posibilidad sa isa o higit pang dimensiyon.” Basahin ang [dokumentasyon](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) para maunawaan kung paano ito gumagana.

## Takdang-aralin

[Ilapat ang iyong mga kasanayan](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->