# Pagpapakita ng mga Proporsyon

|![ Sketchnote ni [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tl/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Pagpapakita ng mga Proporsyon - _Sketchnote ni [@nitya](https://twitter.com/nitya)_ |

Sa araling ito, ipapakita mo ang **mga proporsyon**: mga bilang ng kategorya na hinati sa kabuuang bilang ng mga obserbasyon. Ang dataset ng kabuteng Agaricus/Lepiota ay naglalaman ng 8,124 kathang-isip na sample na may 23 kolum. Hindi bilang ng magkakaibang espesye o tantiya ng dami ng mga ito sa kalikasan ang bilang ng mga hilera.

Para sa pag-aaral ng pagsusuri ng datos ang mga sample na ito, hindi para pagpasyahan kung ligtas kainin ang isang totoong kabute. Ihahambing mo ang tatlong paraan ng pagpapakita ng mga bahagi ng kabuuan:

- Mga pie chart 🥧
- Mga donut chart 🍩
- Mga waffle chart 🧇

> 💡 Gamitin ang mga halimbawa ng Matplotlib at PyWaffle sa araling ito para suriin ang dataset ng kabute. Naka-archive ang [repositoryo ng Charticulator](https://github.com/microsoft/charticulator) ng Microsoft; hindi kinakailangan o pinananatiling napapanahon ang mga makasaysayang tutorial nito bilang landas sa pag-aaral.

## [Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Kilalanin ang mga kabute 🍄

Napakakawili-wili ng mga kabute. Mag-import tayo ng dataset para pag-aralan ang mga ito:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

May inilimbag na talahanayan na naglalaman ng ilang kapaki-pakinabang na datos para sa pagsusuri:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Makamandag | Matambok    | Makinis      | Kayumanggi     | May pasa | Masangsang | Malaya            | Magkakalapit        | Makitid    | Itim      | Lumalapad   | Magkapantay      | Makinis                   | Makinis                   | Puti                  | Puti                  | Bahagya   | Puti      | Isa         | Nakabiting   | Itim             | Kalát-kalát  | Lungsod   |
| Nakakain    | Matambok    | Makinis      | Dilaw    | May pasa | Almendras  | Malaya            | Magkakalapit        | Malapad     | Itim      | Lumalapad   | Pamalo       | Makinis                   | Makinis                   | Puti                  | Puti                  | Bahagya   | Puti      | Isa         | Nakabiting   | Kayumanggi             | Napakarami   | Mga damuhan |
| Nakakain    | Kampana      | Makinis      | Puti     | May pasa | Anis   | Malaya            | Magkakalapit        | Malapad     | Kayumanggi      | Lumalapad   | Pamalo       | Makinis                   | Makinis                   | Puti                  | Puti                  | Bahagya   | Puti      | Isa         | Nakabiting   | Kayumanggi             | Napakarami   | Mga parang |
| Makamandag | Matambok    | Kaliskisin       | Puti     | May pasa | Masangsang | Malaya            | Magkakalapit        | Makitid    | Kayumanggi      | Lumalapad   | Magkapantay      | Makinis                   | Makinis                   | Puti                  | Puti                  | Bahagya   | Puti      | Isa         | Nakabiting   | Itim             | Kalát-kalát  | Lungsod   |

Inilalarawan ng mga kolum ang mga kategorya gamit ang teksto. Para mag-plot ng mga proporsyon, bilangin ang mga hilera sa bawat kategorya; hindi mo kailangang magtalaga ng mga di-makatwirang numero sa mga pangalan ng kategorya. Sa pandas 2.3 na profile sa pagtuturo ng kurso, ginagamit ng mga tekstong kolum na ito ang `object` dtype (uri ng datos):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Ganito ang output:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Maaaring awtomatikong maghinuha ng nakalaang string dtype ang mga mas bagong bersyon ng pandas, kaya maaaring magkaiba ang listahan sa itaas. Binabago ng sumusunod na opsyonal na conversion ang mga natukoy na tekstong kolum para gamitin ang pandas `category` dtype; gumagana ang mga hakbang sa pagbibilang sa mga tekstuwal o kategoryang kolum.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` ay isang bagong buod na nakagrupo ayon sa nakakain at/makamandag na klase; nananatiling magagamit ang mga orihinal na hilera sa `mushrooms` . `count()` binibilang ang mga hindi nawawalang entry sa bawat kolum. Magkakatugma rito ang mga bilang dahil walang nawawalang entry ang mga kolum na ginamit para sa mga chart na ito.


| Klase | Bilang ng mga sample | Bahagi ng 8,124 sample |
| --- | ---: | ---: |
| Nakakain | 4,208 | 51.8% |
| Makamandag | 3,916 | 48.2% |

Binubuod ng maikling talahanayang ito ang mga bilang na gagamitin sa ibaba. Naglalaman ang pinagmulang `population` kolum ng mga label ng kategorya gaya ng “Kalát-kalát”; `edibleclass['population']` naglalaman ng **bilang ng mga hindi nawawalang entry**, hindi ng nasukat na populasyon ng kabute.

Kung susundin mo ang pagkakasunod-sunod sa talahanayang ito para likhain ang mga label ng kategorya ng klase, makakagawa ka ng pie chart:

## Pie!

Ang **pie chart** ay naghahati ng bilog sa mga hiwang proporsyonal sa mga bilang. Gumamit ng mga kategoryang hindi nagsasapawan at kapag pinagsama ay bumubuo sa nakasaad na kabuuan. Magtabi ng talahanayan ng bilang sa tabi ng chart para hindi na kailangang tantiyahin ng mga mambabasa ang mga halaga batay sa anggulo ng mga hiwa.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Ayan, isang pie chart na nagpapakita ng mga proporsyon ng datos na ito ayon sa dalawang klaseng kabute. Napakahalagang tama ang pagkakasunod-sunod ng mga label, lalo na rito, kaya tiyaking beripikahin ang pagkakasunod-sunod ng pagbuo sa hanay ng mga label!

![pie chart](../../../../translated_images/tl/pie1-wb.e201f2fcc3354131.webp)

## Mga donut!

Ang donut chart ay isang medyo mas kawili-wiling tingnang pie chart na may butas sa gitna. Tingnan natin ang datos natin gamit ang paraang ito.

Tingnan ang iba't ibang tirahan kung saan tumutubo ang mga kabute:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Dito, pinapangkat mo ang datos ayon sa tirahan. May 7 nakalistang tirahan, kaya gamitin ang mga iyon bilang mga label para sa donut chart:

```python
labels=habitat.index

plt.pie(habitat['class'], labels=labels,
        autopct='%1.1f%%', pctdistance=0.85)
  
center_circle = plt.Circle((0, 0), 0.40, fc='white')
fig = plt.gcf()

fig.gca().add_artist(center_circle)
  
plt.title('Mushroom Habitats')
  
plt.show()
```

![donut chart](../../../../translated_images/tl/donut-wb.be3c12a22712302b.webp)

Nagdaragdag ang code na ito ng puting bilog sa gitna ng pie. Baguhin ang `0.40` para isaayos ang radyus ng butas, hindi ang mga pinagbabatayang proporsyon. Para sa pitong kategorya, kadalasang mas madaling paghambingin ang mga kategorya sa may-label na pahalang na bar chart kaysa sa mga hiwa.

Maaaring baguhin sa iba't ibang paraan ang mga label ng donut chart. Lalo nang maaaring i-highlight ang mga label para mas madaling basahin. Alamin pa sa [dokumentasyon](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Ngayong alam mo na kung paano igrupo ang datos at ipakita ito bilang pie o donut, maaari ka nang sumubok ng iba pang uri ng chart. Subukan ang waffle chart, na isa pang paraan ng pagsusuri sa dami.

## Mga waffle!

Ipinapakita ng 'waffle' chart ang mga proporsyon bilang parilya ng mga parisukat. Gamitin ang [PyWaffle](https://pywaffle.readthedocs.io/) mula sa [pinagsasaluhang kapaligiran ng kurso](../../INSTALLATION.md); ihanda ito bago buksan ang notebook sa halip na mag-install ng mga package sa loob ng mga cell ng pagsusuri.

Pumili ng bahagi ng datos na pagpapangkatin:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Gumawa ng waffle chart sa pamamagitan ng paglikha ng mga label at pagkatapos ay pagpapangkat ng datos:

```python
import numpy as np
from pywaffle import Waffle

quotas = capcolor['class'] / capcolor['class'].sum() * 1000
waffle_counts = np.floor(quotas).astype(int)
remainder = 1000 - waffle_counts.sum()
largest = (quotas - waffle_counts).sort_values(ascending=False, kind='stable').index[:remainder]
waffle_counts.loc[largest] += 1
palette = {'Brown': 'brown', 'Buff': 'tan', 'Cinnamon': 'maroon', 'Green': 'green',
           'Pink': 'pink', 'Purple': 'purple', 'Red': 'red', 'White': 'whitesmoke', 'Yellow': 'yellow'}
fig = plt.figure(
    FigureClass=Waffle, rows=20, columns=50,
    values=waffle_counts.to_dict(), labels=list(waffle_counts.index),
    figsize=(12, 6), colors=[palette[name] for name in waffle_counts.index],
    legend={'loc': 'upper left', 'bbox_to_anchor': (1.02, 1)},
    title={'label': 'Mushroom cap colors — each tile ≈ 0.1%'},
)
```

Kumakatawan ang bawat isa sa 1,000 tile sa humigit-kumulang 0.1% ng mga obserbasyon. Tinitiyak ng pag-round down sa eksaktong mga quota at pagtatalaga ng natitirang mga tile sa pinakamalalaking desimal na tira na eksaktong 1,000 ang kabuuan; mas mababa sa isang tile ang diperensiya ng bawat kategorya sa eksaktong bahagi nito. Magkakatugma ang mga label at kulay sa iisang index ng kategorya, kaya hindi maaaring hindi namamalayang magkahiwalay ang mga ito. Para sa pagsusuri ang mga kathang-isip na sample na ito, hindi kailanman gabay sa pagtukoy kung nakakain ang kabute.

![waffle chart](../../../../translated_images/tl/waffle.5455dbae4ccf17d5.webp)

✅ Sinusuportahan din ng PyWaffle ang mga icon mula sa nakapaloob nitong mga mapagkukunan ng Font Awesome; nakadepende sa naka-install na bersyon kung aling mga icon ang magagamit. Kung susubukan mo ang mga icon, panatilihing magkakapareho ang laki ng mga ito at magbigay ng mga bilang o porsiyento sa teksto sa halip na umasa lamang sa kulay.

Nasubukan mo na ang tatlong paraan ng pagpapakita ng mga bahagi ng kabuuan. Bago pumili ng isa, tiyaking hindi nagsasapawan ang mga kategorya at kapag pinagsama ang mga bilang ng mga ito ay katumbas ng nakasaad na kabuuan. Panatilihing madaling makuha ang mga eksaktong bilang at gumamit ng bar chart kapag mas mahalaga ang eksaktong paghahambing kaysa sa pagpapakita ng mga bahagi ng kabuuan.

## 🚀 Hamon

Gamitin ang Matplotlib para paghambingin ang bilang ng parehong mga kategorya sa pie chart at bar chart. Panatilihing magkakatugma ang mga label at kulay ng kategorya, at ipaliwanag kung aling chart ang nagpapadali sa paghahambing ng maliliit na pagkakaiba.

## [Pagsusulit pagkatapos ng leksiyon](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Pagbabalik-aral at sariling pag-aaral

Minsan, hindi agad malinaw kung kailan gagamit ng pie, donut, o waffle chart. Narito ang ilang artikulong mababasa tungkol dito:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Magsaliksik pa para makahanap ng karagdagang impormasyon tungkol sa mahirap na pagpapasyang ito.

## Takdang-aralin

[Subukan ito sa Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->