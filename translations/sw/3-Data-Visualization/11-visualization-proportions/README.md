# Kuonyesha Uwiano

|![ Mchoro wa muhtasari wa [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sw/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Kuonyesha Uwiano - _Mchoro wa muhtasari wa [@nitya](https://twitter.com/nitya)_ |

Katika somo hili, utaonyesha **uwiano**: idadi za kategoria zikigawanywa kwa jumla ya idadi ya uchunguzi. Seti ya data ya uyoga ya Agaricus/Lepiota ina sampuli dhahania 8,124 zenye safu wima 23. Idadi ya safu mlalo si idadi ya spishi tofauti wala makadirio ya wingi wake katika mazingira ya asili.

Sampuli hizi ni za kujifunza uchanganuzi wa data, si za kuamua kama uyoga halisi ni salama kuliwa. Utalinganisha njia tatu za kuonyesha sehemu za kitu kizima:

- Chati za pai 🥧
- Chati za donati 🍩
- Chati za waffle 🧇

> 💡 Tumia mifano ya Matplotlib na PyWaffle katika somo hili kuchunguza seti ya data ya uyoga. Hifadhi ya Microsoft ya [Charticulator](https://github.com/microsoft/charticulator) imehifadhiwa; mafunzo yake ya zamani si njia ya lazima wala inayodumishwa ya kujifunza.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Zifahamu uyoga wako 🍄

Uyoga unavutia sana. Tuagize seti ya data ili kuichunguza:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

Jedwali limechapishwa likiwa na data nzuri ya uchanganuzi:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

Safu wima zinaeleza kategoria kwa kutumia maandishi. Ili kuchora uwiano, hesabu safu mlalo katika kila kategoria; huhitaji kuzipa majina ya kategoria nambari za kubuni. Katika mazingira ya ufundishaji wa pandas 2.3 ya kozi hii, safu wima hizi za maandishi hutumia `object` dtype (aina ya data):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

Matokeo ni:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

Matoleo mapya zaidi ya pandas yanaweza kutambua badala yake aina maalumu ya data ya mfuatano wa herufi, kwa hiyo orodha iliyo juu inaweza kutofautiana. Ubadilishaji huu wa hiari hubadilisha safu wima za maandishi zilizotambuliwa kuwa za pandas `category` dtype; hatua za kuhesabu hufanya kazi kwa safu wima za maandishi au za kategoria.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` ni muhtasari mpya uliopangwa kwa kundi la darasa la uyoga unaoliwa/na wenye sumu; safu mlalo asili katika `mushrooms` zinaendelea kupatikana. `count()` huhesabu thamani zisizokosekana katika kila safu wima. Hapa idadi hizo zinafanana kwa sababu safu wima zilizotumika kwa chati hizi hazina thamani zinazokosekana.


| Darasa | Idadi ya sampuli | Sehemu ya sampuli 8,124 |
| --- | ---: | ---: |
| Unaoliwa | 4,208 | 51.8% |
| Wenye sumu | 3,916 | 48.2% |

Jedwali hili fupi linafupisha idadi zilizotumika hapa chini. Safu wima ya chanzo `population` ina majina ya kategoria kama “Scattered”; `edibleclass['population']` ina **idadi ya thamani zisizokosekana**, wala si idadi iliyopimwa ya uyoga.

Ukifuata mpangilio ulioonyeshwa kwenye jedwali hili kuunda lebo za kategoria za darasa lako, unaweza kutengeneza chati ya pai:

## Pai!

Chati ya **pai** hugawanya duara katika vipande vilivyo sawia na idadi. Tumia kategoria zisizopishana na ambazo kwa pamoja zinajumuisha kitu kizima kilichotajwa. Weka jedwali la idadi kando ya chati ili wasomaji wasilazimike kukadiria thamani kutokana na pembe za vipande.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

Voilà, hii ni chati ya pai inayoonyesha uwiano wa data hii kulingana na madarasa haya mawili ya uyoga. Ni muhimu sana kuweka lebo katika mpangilio sahihi, hasa hapa, kwa hiyo hakikisha umethibitisha mpangilio ambao safu ya lebo imeundwa nao!

![chati ya pai](../../../../translated_images/sw/pie1-wb.e201f2fcc3354131.webp)

## Donati!

Chati ya pai inayovutia zaidi kwa mwonekano ni chati ya donati, ambayo ni chati ya pai yenye tundu katikati. Hebu tuangalie data yetu kwa kutumia njia hii.

Tazama makazi mbalimbali ambako uyoga hukua:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

Hapa, unapanga data yako kwa makazi. Yameorodheshwa 7, kwa hiyo yatumie kama lebo za chati yako ya donati:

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

![chati ya donati](../../../../translated_images/sw/donut-wb.be3c12a22712302b.webp)

Msimbo huu huweka duara jeupe juu ya katikati ya chati ya pai. Badilisha `0.40` ili kurekebisha ukubwa wa tundu, wala si uwiano wa data ya msingi. Kwa kategoria saba, chati ya pau ya mlalo yenye lebo mara nyingi hurahisisha kulinganisha kuliko vipande.

Chati za donati zinaweza kurekebishwa kwa njia kadhaa ili kubadilisha lebo. Hasa, lebo zinaweza kuangaziwa ili zisomeke kwa urahisi. Pata maelezo zaidi katika [nyaraka](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

Sasa kwa kuwa unajua kupanga data yako katika makundi na kuionyesha kama chati ya pai au donati, unaweza kuchunguza aina nyingine za chati. Jaribu chati ya waffle, ambayo ni njia tofauti tu ya kuchunguza kiasi.

## Waffle!

Chati ya ‘waffle’ huonyesha uwiano kama gridi ya miraba. Tumia [PyWaffle](https://pywaffle.readthedocs.io/) kutoka kwenye [mazingira ya kozi yanayotumiwa pamoja](../../INSTALLATION.md); itayarishe kabla ya kufungua daftari badala ya kusakinisha vifurushi ndani ya visanduku vya uchanganuzi.

Chagua sehemu ya data yako ya kuiweka katika kundi:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

Tengeneza chati ya waffle kwa kuunda lebo kisha kupanga data yako katika makundi:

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

Kila moja ya vigae 1,000 inawakilisha takriban 0.1% ya uchunguzi. Kuzungusha chini viwango halisi na kugawa vigae vilivyosalia kwa sehemu za desimali zilizo kubwa zaidi huhakikisha jumla ni 1,000 kamili; kila kategoria hutofautiana na sehemu yake halisi kwa chini ya kigae kimoja. Lebo na rangi hufuata faharasa ileile ya kategoria, kwa hiyo haziwezi kutengana bila kutambuliwa. Sampuli hizi dhahania ni za uchanganuzi tu, na si mwongozo wa kujua kama uyoga unafaa kuliwa.

![chati ya waffle](../../../../translated_images/sw/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle pia hutumia aikoni kutoka kwenye rasilimali zake za Font Awesome zilizojumuishwa; aikoni zinazopatikana hutegemea toleo lililosakinishwa. Ukijaribu aikoni, hakikisha ukubwa wake unalingana na uonyeshe idadi au asilimia kwa maandishi badala ya kutegemea rangi pekee.

Umejifunza njia tatu za kuonyesha sehemu za kitu kizima. Kabla ya kuchagua mojawapo, hakikisha kategoria haziingiliani na kwamba jumla ya idadi zake ni sawa na jumla iliyotajwa. Hakikisha idadi sahihi zinapatikana, na utumie chati ya pau pale ambapo ulinganisho sahihi ni muhimu zaidi kuliko kuonyesha sehemu za kitu kizima.

## 🚀 Changamoto

Tumia Matplotlib kulinganisha idadi za kategoria zilezile katika chati ya pai na chati ya pau. Dumisha lebo na rangi zinazolingana, kisha eleza ni chati ipi inayorahisisha kulinganisha tofauti ndogo.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Marudio na kujisomea

Wakati mwingine haibainiki wazi ni wakati gani wa kutumia chati ya pai, donati au waffle. Hapa kuna makala za kusoma kuhusu mada hii:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Fanya utafiti ili kupata maelezo zaidi kuhusu uamuzi huu mgumu.

## Kazi ya nyumbani

[Ijaribu katika Excel](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->