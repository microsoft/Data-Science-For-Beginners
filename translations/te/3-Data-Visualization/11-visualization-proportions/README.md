# భాగాలను దృశ్యీకరించడం

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/te/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|భాగాలను దృశ్యీకరించడం - _స్కెచ్ నోట్ [@nitya](https://twitter.com/nitya) ద్వారా_ |

ఈ పాఠంలో, మీరు దృశ్యరూపంలో చూపించబోయేది **నిష్పత్తులు**: మొత్తం పరిశీలనల సంఖ్యతో భాగించిన వర్గాల గణనలు. Agaricus/Lepiota పుట్టగొడుగుల డేటాసెట్‌లో 23 నిలువు వరుసలతో కూడిన 8,124 ఊహాత్మక నమూనాలు ఉన్నాయి. వరుసల సంఖ్య ప్రత్యేక జాతుల సంఖ్యను లేదా ప్రకృతిలో వాటి సమృద్ధి అంచనాను సూచించదు.

ఈ నమూనాలు డేటా విశ్లేషణ నేర్చుకోవడం కోసం మాత్రమే; నిజమైన పుట్టగొడుగును తినడం సురక్షితమో కాదో నిర్ణయించడానికి కాదు. మొత్తంలోని భాగాలను చూపించే మూడు విధానాలను మీరు పోల్చి చూస్తారు:

- పై చార్ట్లు 🥧
- డోనట్ చార్ట్లు 🍩
- వాఫిల్ చార్ట్లు 🧇

> 💡 ఈ పాఠంలోని Matplotlib మరియు PyWaffle ఉదాహరణలను ఉపయోగించి mushroom డేటాసెట్‌ను అన్వేషించండి. Microsoft యొక్క [Charticulator రిపాజిటరీ](https://github.com/microsoft/charticulator) ఆర్కైవ్ చేయబడింది; దాని చారిత్రక ట్యుటోరియల్‌లు తప్పనిసరి లేదా నిర్వహించబడే అభ్యాస మార్గం కావు.

## [పాఠం ముందు క్విజ్](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## మీ మష్రూమ్‌లను తెలుసుకోండి 🍄

మష్రూమ్‌లు చాలా ఆసక్తికరమైనవి. వాటిని అధ్యయనం చేయడానికి ఒక dataset ను దిగుమతి చేద్దాం:

```python
import pandas as pd
import matplotlib.pyplot as plt
mushrooms = pd.read_csv('../../data/mushrooms.csv')
mushrooms.head()
```

 ఒక పట్టిక విశ్లేషణకు మంచి డేటాతో ముద్రించబడింది:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex    | Scaly       | White     | Bruises | Pungent | Free            | Close        | Narrow    | Brown      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |

నిలువు వరుసలు వర్గాలను వచనంతో వివరిస్తాయి. నిష్పత్తులను చూపించడానికి, ప్రతి వర్గంలోని వరుసలను లెక్కించండి; వర్గాల పేర్లకు ఇష్టానుసార సంఖ్యలను కేటాయించాల్సిన అవసరం లేదు. కోర్సు యొక్క pandas 2.3 బోధనా ప్రొఫైల్‌లో, ఈ వచన నిలువు వరుసలు ఉపయోగించేది `object` dtype (డేటా రకం):

```python
print(mushrooms.select_dtypes(["object"]).columns)
```

ఫలితం:

```output
Index(['class', 'cap-shape', 'cap-surface', 'cap-color', 'bruises', 'odor',
       'gill-attachment', 'gill-spacing', 'gill-size', 'gill-color',
       'stalk-shape', 'stalk-root', 'stalk-surface-above-ring',
       'stalk-surface-below-ring', 'stalk-color-above-ring',
       'stalk-color-below-ring', 'veil-type', 'veil-color', 'ring-number',
       'ring-type', 'spore-print-color', 'population', 'habitat'],
      dtype='object')
```

కొత్త pandas సంచికలు బదులుగా ప్రత్యేక string dtype‌ను ఊహించవచ్చు, కాబట్టి పై జాబితా భిన్నంగా ఉండవచ్చు. క్రింది ఐచ్ఛిక మార్పిడి గుర్తించిన టెక్స్ట్ కాలమ్‌లను pandas యొక్క `category` dtype‌కు మారుస్తుంది; లెక్కింపు దశలు టెక్స్ట్ లేదా వర్గీకరణ కాలమ్‌లతో రెండింటిలోనూ పనిచేస్తాయి.

```python
cols = mushrooms.select_dtypes(["object"]).columns
mushrooms[cols] = mushrooms[cols].astype('category')
```

```python
edibleclass=mushrooms.groupby('class', observed=True).count()
edibleclass
```

`edibleclass` తినదగిన వర్గం ప్రకారం సమూహీకరించిన కొత్త సారాంశం/విషపూరిత వర్గం; లోని అసలు వరుసలు `mushrooms` అందుబాటులోనే ఉన్నాయి. `count()` ప్రతి నిలువు వరుసలోని ఖాళీ కాని ఎంట్రీలను లెక్కిస్తుంది. ఇక్కడ ఆ లెక్కలు ఒకేలా ఉంటాయి, ఎందుకంటే ఈ చార్ట్‌ల కోసం ఉపయోగించిన నిలువు వరుసల్లో తప్పిపోయిన విలువలు లేవు.


| వర్గం | నమూనాల సంఖ్య | 8,124 నమూనాల్లో వాటా |
| --- | ---: | ---: |
| తినదగినవి | 4,208 | 51.8% |
| విషపూరితమైనవి | 3,916 | 48.2% |

ఈ సంక్షిప్త పట్టిక క్రింద ఉపయోగించే గణనలను సారాంశం చేస్తుంది. మూల `population` కాలమ్‌లో “చెల్లాచెదురుగా” వంటి వర్గ లేబుళ్లు ఉంటాయి; `edibleclass['population']` లోని **ఖాళీ కాని నమోదుల సంఖ్య**, కొలిచిన పుట్టగొడుగుల జనాభా కాదు.

ఈ పట్టికలో చూపించిన క్రమాన్ని అనుసరించి మీ class category లేబుల్స్ సృష్టిస్తే, మీరు పై చార్ట్ తయారు చేయవచ్చు:

## పై!

ఒక **పై చార్ట్** సంఖ్యలకు అనుపాతంగా ఉండే ముక్కలుగా వృత్తాన్ని విభజిస్తుంది. పరస్పరం అతివ్యాప్తి చెందకుండా, కలిపితే పేర్కొన్న మొత్తాన్ని ఇచ్చే వర్గాలను ఉపయోగించండి. ముక్కల కోణాల ఆధారంగా విలువలను పాఠకులు అంచనా వేయాల్సిన అవసరం లేకుండా, చార్ట్ పక్కన సంఖ్యల పట్టికను ఉంచండి.

```python
labels=edibleclass.index
plt.pie(edibleclass['population'],labels=labels,autopct='%.1f %%')
plt.title('Edible?')
plt.show()
```

ఇది, ఈ రెండు మష్రూమ్ తరగతుల ప్రకారం ఈ డేటా భాగాలను చూపించే పై చార్ట్. లేబుల్స్ క్రమం సరిగ్గా ఉండటం చాలా ముఖ్యం, కాబట్టి లేబుల్ అర్రే ఎలా నిర్మించబడిందో నిర్ధారించుకోండి!

![pie chart](../../../../translated_images/te/pie1-wb.e201f2fcc3354131.webp)

## డోనట్స్!

కొంతమేర దృశ్యంగా ఆసక్తికరమైన పై చార్ట్ డోనట్ చార్ట్, ఇది మధ్యలో రంధ్రం ఉన్న పై చార్ట్. ఈ పద్ధతిని ఉపయోగించి మన డేటాను చూద్దాం.

మష్రూమ్‌లు పెరుగుతున్న వివిధ వాతావరణాలను పరిశీలించండి:

```python
habitat=mushrooms.groupby('habitat', observed=True).count()
habitat
```

ఇక్కడ, మీరు మీ డేటాను వాతావరణం ప్రకారం వర్గీకరిస్తున్నారు. 7 వాతావరణాలు ఉన్నాయి, కాబట్టి వాటిని మీ డోనట్ చార్ట్ లేబుల్స్‌గా ఉపయోగించండి:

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

![donut chart](../../../../translated_images/te/donut-wb.be3c12a22712302b.webp)

ఈ కోడ్ పై చార్ట్ మధ్యలో తెల్లని వృత్తాన్ని జోడిస్తుంది. మార్చండి `0.40` ను సర్దుబాటు చేయడానికి—అంతర్లీన నిష్పత్తులను కాదు—రంధ్రం యొక్క వ్యాసార్థాన్ని. ఏడు వర్గాల కోసం, లేబుళ్లతో కూడిన అడ్డ బార్ చార్ట్‌ను ముక్కలతో పోలిస్తే తరచుగా సులభంగా పోల్చవచ్చు.

డోనట్ చార్ట్లను లేబుల్స్ మార్చడానికి అనేక విధాలుగా సవరించవచ్చు. ముఖ్యంగా లేబుల్స్ పఠనీయత కోసం హైలైట్ చేయవచ్చు. మరింత తెలుసుకోండి [డాక్స్](https://matplotlib.org/stable/gallery/pie_and_polar_charts/pie_and_donut_labels.html?highlight=donut).

ఇప్పుడు మీరు మీ డేటాను వర్గీకరించి దాన్ని పై లేదా డోనట్‌గా ప్రదర్శించడం ఎలా చేయాలో తెలుసుకున్నారంటే, మీరు ఇతర రకాల చార్ట్లను అన్వేషించవచ్చు. వాఫిల్ చార్ట్ ప్రయత్నించండి, ఇది కేవలం పరిమాణాన్ని అన్వేషించే వేరే విధానం.

## వాఫిల్స్!

వాఫిల్ చార్ట్ నిష్పత్తులను చతురస్రాల గ్రిడ్‌గా చూపిస్తుంది. ఉపయోగించండి [PyWaffle](https://pywaffle.readthedocs.io/) ను [భాగస్వామ్య కోర్సు వాతావరణం నుండి](../../INSTALLATION.md); నోట్‌బుక్‌ను తెరవడానికి ముందే దాన్ని సిద్ధం చేయండి; విశ్లేషణ సెల్‌లలో ప్యాకేజీలను ఇన్‌స్టాల్ చేయవద్దు.

మీ డేటా ఒక భాగాన్ని ఎంచుకోండి:

```python
capcolor=mushrooms.groupby('cap-color', observed=True).count()
capcolor
```

లేబుల్స్ సృష్టించి డేటాను వర్గీకరించి వాఫిల్ చార్ట్ సృష్టించండి:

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

1,000 పలకల్లో ప్రతి ఒక్కటి పరిశీలనల్లో సుమారు 0.1%ను సూచిస్తుంది. ఖచ్చితమైన కోటాలను కిందికి రౌండ్ చేసి, మిగిలిన పలకలను అతిపెద్ద భిన్న భాగాల క్రమంలో కేటాయించడం వల్ల మొత్తం ఖచ్చితంగా 1,000గా ఉంటుంది; ప్రతి వర్గం దాని ఖచ్చితమైన వాటాకు ఒక పలక కంటే తక్కువ తేడాతో ఉంటుంది. లేబుళ్లు, రంగులు ఒకే వర్గ సూచికను అనుసరిస్తాయి కాబట్టి, అవి గుర్తించకుండా పరస్పరం వేరుపడవు. ఈ ఊహాత్మక నమూనాలు విశ్లేషణ కోసం మాత్రమే; పుట్టగొడుగులు తినదగినవో కాదో తెలిపే మార్గదర్శకం కావు.

![waffle chart](../../../../translated_images/te/waffle.5455dbae4ccf17d5.webp)

✅ PyWaffle దానితో పాటు బండిల్‌గా వచ్చే Font Awesome వనరుల నుంచి ఐకాన్‌లను కూడా సపోర్ట్ చేస్తుంది; అందుబాటులో ఉన్న ఐకాన్‌లు ఇన్‌స్టాల్ చేసిన వెర్షన్‌పై ఆధారపడి ఉంటాయి. ఐకాన్‌లను ప్రయత్నిస్తే, వాటి పరిమాణాన్ని ఒకేలా ఉంచండి; రంగుపైనే ఆధారపడకుండా, లెక్కలు లేదా శాతాలను టెక్స్ట్‌లో అందించండి.

మొత్తంలో భాగాలను చూపించే మూడు మార్గాలను మీరు అభ్యసించారు. వాటిలో ఒకదాన్ని ఎంచుకునే ముందు, వర్గాలు ఒకదానితో ఒకటి అతివ్యాప్తి చెందకుండా ఉన్నాయో, వాటి సంఖ్యల మొత్తం పేర్కొన్న మొత్తానికి సమానంగా ఉందో చూసుకోండి. ఖచ్చితమైన సంఖ్యలను అందుబాటులో ఉంచండి; భాగం-మొత్తం సంబంధాన్ని చూపించడం కంటే ఖచ్చితమైన పోలికలు ముఖ్యమైనప్పుడు బార్ చార్ట్‌ను ఉపయోగించండి.

## 🚀 సవాలు

అదే వర్గాల సంఖ్యలను పై చార్ట్‌లోనూ బార్ చార్ట్‌లోనూ పోల్చడానికి Matplotlibను ఉపయోగించండి. వర్గాల లేబుళ్లు, రంగులు రెండింటిలోనూ ఒకేలా ఉంచండి; చిన్న తేడాలను పోల్చడం ఏ చార్ట్‌లో సులభమో వివరించండి.

## [పాఠం తర్వాత క్విజ్](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## సమీక్ష & స్వీయ అధ్యయనం

ఎప్పుడైతే పై, డోనట్ లేదా వాఫిల్ చార్ట్ ఉపయోగించాలో స్పష్టంగా తెలియదు. ఈ విషయంపై చదవడానికి కొన్ని వ్యాసాలు:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

ఈ క్లిష్ట నిర్ణయం గురించి మరింత సమాచారం కోసం పరిశోధన చేయండి.

## అసైన్‌మెంట్

[Excel లో ప్రయత్నించండి](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->