# పంపిణీలను దృశ్యీకరించడం

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/te/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| పంపిణీలను దృశ్యీకరించడం - _Sketchnote by [@nitya](https://twitter.com/nitya)_ |

మునుపటి పాఠంలో, అనుమానాస్పదమైన రెక్కల విస్తీర్ణ విలువలను పరిశీలించి, పక్షుల వర్గాలను పొడవు ఆధారంగా పోల్చారు. ఇక్కడ జాబితాలో ఉన్న జాతుల మధ్య కొలతలు ఎలా పంపిణీ అయ్యాయో పరిశీలిస్తారు. అనుమానాస్పద విలువను పరిశీలించాలి; అయితే అసాధారణ విలువ అనేది తప్పు అని వెంటనే నిర్ధారించలేం.

## [పాఠం ముందు క్విజ్](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## పక్షుల డేటాసెట్‌ను అన్వేషించండి

డేటాను లోతుగా పరిశీలించే మరో మార్గం దాని పంపిణీని చూడటం, లేదా డేటా ఒక అక్షం మీద ఎలా ఏర్పాటు చేయబడిందో చూడటం. ఉదాహరణకు, మీరు ఈ డేటాసెట్ కోసం మినెసోటా పక్షుల గరిష్ట రెక్కపట్టు లేదా గరిష్ట శరీర ద్రవ్యరాశి యొక్క సాధారణ పంపిణీ గురించి తెలుసుకోవాలనుకోవచ్చు.

ఈ డేటాసెట్‌లో డేటా పంపిణీల గురించి కొన్ని విషయాలను కనుగొనండి. ఈ పాఠం ఫోల్డర్ రూట్‌లో ఉన్న _notebook.ipynb_ ఫైల్‌లో, Pandas, Matplotlib మరియు మీ డేటాను దిగుమతి చేసుకోండి:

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


సాధారణంగా, మీరు డేటా ఎలా పంపిణీ చేయబడిందో త్వరగా చూడటానికి మునుపటి పాఠంలో చేసినట్లుగా స్కాటర్ ప్లాట్ ఉపయోగించవచ్చు:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![max length per order](../../../../translated_images/te/scatter-wb.9d98b0ed7f0388af.webp)

ప్రతి బిందువు ఒక జాతి యొక్క గరిష్ఠ పొడవును సెంటీమీటర్లలో సూచిస్తుంది; జీవ వర్గీకరణ క్రమాల వారీగా సమూహపరచబడింది. ఒక కొలతలోని ప్రతి పరిధిలో ఎన్ని జాతులు ఉన్నాయో చూడటానికి హిస్టోగ్రామ్‌ను ఉపయోగించండి.

## హిస్టోగ్రామ్‌లతో పని చేయడం

ఒక **హిస్టోగ్రామ్** సంఖ్యాత్మక విలువలను విరామాలుగా విభజిస్తుంది, వాటిని **బిన్‌లు అని పిలుస్తారు**, ఆపై ప్రతి విరామంలోని పరిశీలనలను లెక్కిస్తుంది. పేరున్న వర్గాల బార్ చార్ట్‌లా కాకుండా, దాని అడ్డ అక్షం సంఖ్యా ప్రమాణాన్ని అనుసరిస్తుంది. ఇక్కడ, `kind='hist'` గరిష్ఠ శరీర ద్రవ్యరాశికి సంబంధించిన హిస్టోగ్రామ్‌ను రూపొందిస్తుంది; ప్రతి వరుస ఒక్క జాతిని లెక్కిస్తుంది, ఒక్క పక్షిని కాదు.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribution over the entire dataset](../../../../translated_images/te/dist1-wb.0d0cac82e2974fbb.webp)

జాబితాలోని చాలా జాతుల గరిష్ఠ శరీర ద్రవ్యరాశి 2,000 g కంటే తక్కువగా ఉంటుంది. మరింత సూక్ష్మమైన వివరాలను చూడటానికి 10 బిన్‌లకు బదులుగా 30 బిన్‌లను ప్రయత్నించండి. బిన్‌ల ఎంపికలు ప్రదర్శనను మాత్రమే మారుస్తాయి, అంతర్లీన పరిశీలనలను కాదు:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![distribution over the entire dataset with larger bins param](../../../../translated_images/te/dist2-wb.2c0a7a3499b2fbf5.webp)

పూర్తి పంపిణీ **కుడివైపు వంగి ఉంది**: చాలా పరిశీలనలు తక్కువ విలువల వద్ద ఉంటాయి, పెద్ద ద్రవ్యరాశుల వైపు పొడవైన తోక ఉంటుంది. చిన్న జాతులను అధ్యయనం చేయడానికి, ఒక ఉపసమితిని ఎంచుకోండి—కానీ ఫిల్టర్‌ను స్పష్టంగా వివరించండి, ఎందుకంటే కొత్త చార్ట్ ఇకపై అన్ని జాతులనూ సూచించదు.

గరిష్ఠ శరీర ద్రవ్యరాశి 1 g కంటే ఎక్కువగా, 60 g కంటే తక్కువగా ఉన్న జాతులను ఎంచుకుని, 40 బిన్‌లను ఉపయోగించండి:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![filtered histogram](../../../../translated_images/te/dist3-wb.64b88db7f9780200.webp)

✅ పూర్తి పంపిణీని తిరిగి పొందడానికి, `birds['MaxBodyMass']` ను ప్లాట్ చేయండి, `filteredBirds['MaxBodyMass']`కు బదులుగా. కాలమ్‌ను ఎంచుకోవడం మరియు వరుసలను ఫిల్టర్ చేయడం వేర్వేరు చర్యలు.

హిస్టోగ్రామ్ కొన్ని మంచి రంగు మరియు లేబులింగ్ మెరుగుదలలను కూడా అందిస్తుంది:

ఒక **2D హిస్టోగ్రామ్** రెండు సంఖ్యాత్మక అక్షాలను దీర్ఘచతురస్రాకార బిన్‌లుగా విభజిస్తుంది. ప్రతి దీర్ఘచతురస్రం యొక్క రంగు, ఆ పరిధుల జతలోకి వచ్చే పరిశీలనల సంఖ్యను చూపిస్తుంది. గ్రాముల్లో గరిష్ఠ శరీర ద్రవ్యరాశిని, సెంటీమీటర్లలో గరిష్ఠ పొడవుతో పోల్చండి:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

రంగు పట్టీ సహసంబంధం ఎంత బలంగా ఉందో కాకుండా, జాతుల సంఖ్యను చూపిస్తుంది. పరిశీలనలు ఎక్కడ గుంపులుగా ఉన్నాయో చూడండి; ఆ తర్వాత బిన్‌లను వేర్వేరుగా ఎంచుకున్నప్పటికీ కనిపిస్తున్న సంబంధం కొనసాగుతుందో లేదో తనిఖీ చేయండి.

![2D plot](../../../../translated_images/te/2D-wb.ae22fdd33936507a.webp)

హిస్టోగ్రామ్‌లు సంఖ్యాత్మక డేటాకు డిఫాల్ట్‌గా బాగా పనిచేస్తాయి. మీరు టెక్స్ట్ డేటా ప్రకారం పంపిణీలను చూడాలనుకుంటే ఏమవుతుంది?

## టెక్స్ట్ డేటా ఉపయోగించి పంపిణీల కోసం డేటాసెట్‌ను అన్వేషించండి

ఈ డేటాసెట్‌లో పక్షుల వర్గం, జనస్, జాతి, కుటుంబం మరియు సంరక్షణ స్థితి గురించి మంచి సమాచారం కూడా ఉంది. ఈ సంరక్షణ సమాచారాన్ని లోతుగా పరిశీలిద్దాం. పక్షులు వారి సంరక్షణ స్థితి ప్రకారం ఎలా పంపిణీ అవుతాయి?

> ✅ డేటాసెట్‌లో, సంరక్షణ స్థితిని వివరించడానికి కొన్ని సంక్షిప్త రూపాలు ఉపయోగించబడ్డాయి. ఈ సంక్షిప్త రూపాలు [IUCN రెడ్ లిస్ట్ కేటగిరీలు](https://www.iucnredlist.org/) నుండి వచ్చాయి, ఇది జాతుల స్థితిని నమోదు చేసే సంస్థ.
> 
> - CR: తీవ్రంగా ప్రమాదంలో ఉన్నది
> - EN: ప్రమాదంలో ఉన్నది
> - EX: అంతరించిపోయింది
> - LC: తక్కువ ఆందోళన
> - NT: సమీప ప్రమాదంలో ఉన్నది
> - VU: సున్నితమైనది

సంరక్షణ స్థితి ఆధారంగా కనిష్ఠ రెక్కల విస్తీర్ణాల సంఖ్యాత్మక విలువలను సమూహాలుగా విభజించండి. ప్రతి సమూహానికి ఒకే బిన్ సరిహద్దులను ఉపయోగించండి, తద్వారా గణనలను పోల్చవచ్చు. ఇక్కడ మనం **పేర్చిన** లెక్కలు: ప్రతి బిన్‌లోని మొత్తం ఎత్తు, ఆ బిన్‌లోని అన్ని జాతుల సంఖ్యను సూచిస్తుంది. ఒక **ఓవర్లే**, దీనికి విరుద్ధంగా, పారదర్శకమైన బార్‌లను వాటి ఎత్తులను కలపకుండా ఒకదానిపై మరొకటి గీస్తుంది. y అక్షం రెక్కల విస్తీర్ణం లేదా బరువు కాదు, గణనను సూచిస్తుంది.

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

![wingspan and conservation collation](../../../../translated_images/te/histogram-conservation-wb.3c40450eb072c14d.webp)

వడపోసిన నమూనాలో 179 LC, 10 NT, 3 VU మరియు 1 EN జాతులు ఉన్నాయి; EX మరియు CRలో సున్నా పరిశీలనలు ఉన్నాయి. కాబట్టి ముడి లెక్కలు ప్రధానంగా LC సమూహాన్నే ప్రతిబింబిస్తాయి; రెక్కల విస్తృతి సంరక్షణ స్థితిని అంచనా వేస్తుందనడానికి అవి ఆధారం కావు. ఏదైనా నిర్ధారణకు వచ్చే ముందు నిష్పత్తులను లేదా ఇతర వడపోతలను పోల్చండి. పైనున్న చారిత్రక చిత్రణ, ఒకే బిన్‌లను పంచుకునే స్టాక్‌డ్ రూపానికి ముందుది; మీ ప్రస్తుత చార్ట్‌లో కోడ్‌లో పేర్కొన్న లేబుళ్లు, లెక్కలు ఉండాలి.

## డెన్సిటీ ప్లాట్లు

ఒక **కెర్నల్ సాంద్రత అంచనా (KDE)** సంఖ్యాత్మక పంపిణీకి మృదువైన అంచనాను చూపిస్తుంది. దీని నిలువు అక్షం సంభావ్యత సాంద్రతను సూచిస్తుంది, లెక్కింపును కాదు: సాధారణీకరించిన వక్రరేఖ కింద విస్తీర్ణం 1. దీనికి పక్షుల జనాభా సాంద్రతతో సంబంధం లేదు; దానికి ప్రతి యూనిట్ విస్తీర్ణానికి ఉన్న వ్యక్తిగత పక్షుల సంఖ్య అవసరం.

డెన్సిటీ ప్లాట్లతో పని చేయడానికి, మీరు కొత్త ప్లాటింగ్ లైబ్రరీ అయిన [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) ను పరిచయం చేసుకోండి.

Seaborn లోడ్ చేసి, ఒక ప్రాథమిక డెన్సిటీ ప్లాట్ ప్రయత్నించండి:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Density plot](../../../../translated_images/te/density1.8801043bd4af2567.webp)

ఈ వక్రరేఖ హిస్టోగ్రామ్‌లో ఉన్న అదే కనిష్ఠ రెక్కల విస్తీర్ణ విలువలను సంక్షిప్తంగా చూపిస్తుంది, కానీ దాని ఎత్తును గణన బార్‌తో నేరుగా పోల్చలేం. ఈ విషయాన్ని [Seaborn డాక్యుమెంటేషన్](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) వివరిస్తున్నట్లుగా, స్మూతింగ్ డేటాలోని నిర్మాణాన్ని దాచవచ్చు లేదా చెల్లుబాటు అయ్యే పరిధులకు మించి విస్తరించవచ్చు. అసాధారణ పరిశీలనలు డేటాను పరిశోధించడానికి ఒక కారణం; వాటిని ఆటోమేటిక్‌గా తొలగించడానికి కారణం కాదు.

ఇప్పుడు గరిష్ఠ శరీర ద్రవ్యరాశి పంపిణీని అంచనా వేయండి. ఇది అసలు పరిశీలనల నుంచి సాంద్రతను అంచనా వేస్తుంది; ఇప్పటికే ఉన్న హిస్టోగ్రామ్ ఎత్తులను స్మూత్ చేయదు:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![smooth bodymass line](../../../../translated_images/te/density2.8e7647257060ff54.webp)

ఈ **బ్యాండ్‌విడ్త్** స్మూతింగ్‌ను నియంత్రిస్తుంది. తక్కువ `bw_adjust` స్థానిక వైవిధ్యాన్ని మరింతగా చూపిస్తుంది; ఎక్కువ విలువ మరింత స్మూత్ చేస్తుంది. ఏ సెట్టింగ్ కూడా స్వయంచాలకంగా మరింత ఖచ్చితమైనది కాదు:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![less smooth bodymass line](../../../../translated_images/te/density3.84ae27da82f31e6b.webp)

✅ ఈ రకమైన ప్లాట్ కోసం అందుబాటులో ఉన్న పారామీటర్ల గురించి చదవండి మరియు ప్రయోగాలు చేయండి!

జీవశాస్త్ర క్రమం ప్రకారం శరీర ద్రవ్యరాశి పంపిణీలను పోల్చండి. ఈ ఎంపికతో `common_norm=False`, ప్రతి సమూహం యొక్క వక్రరేఖకు విస్తీర్ణం 1 ఉంటుంది, కాబట్టి సమూహాల పరిమాణాల కంటే ఆకృతులను పోల్చగలరు. ప్రతి వక్రరేఖకు ఆధారంగా ఉన్న డేటా పరిమాణాన్ని చూపించడానికి, ప్లాట్ పక్కన గణన పట్టికను ఉంచండి:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![bodymass per order](../../../../translated_images/te/density4.e9d6c033f15c500f.webp)

మీరు రెండు వేరియబుల్స్‌ను కూడా పోల్చవచ్చు. కెర్నల్ డెన్సిటీ ఎస్టిమేట్ (KDE) కు తగినంత వైవిధ్యమున్న పరిశీలనలు అవసరం. అన్ని జాతులను పాయింట్లుగా ఉంచండి, కానీ కనీసం ఐదు పరిశీలనలు మరియు సింగ్యులర్ కాని కోవేరియెన్స్ ఉన్న సమూహాలకే డెన్సిటీని అంచనా వేయండి (రెండు దిశల్లోనూ వైవిధ్యం). ఈ బోధనా జాగ్రత్త గణాంకపరమైన విశ్వసనీయతకు హామీ కాదు.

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

![multiple densities, superimposed](../../../../translated_images/te/multi.56548caa9eae8d0f.webp)

మూడు Vulnerable పరిశీలనలు మరియు ఒక Endangered పరిశీలన నమ్మదగని సాంద్రత ఆకృతులుగా కాకుండా, బిందువులుగా కనిపిస్తూనే ఉంటాయి. కనిపిస్తున్న సమూహీకరణను అర్థం చేసుకునే ముందు, పెద్ద నమూనా దానికి మద్దతు ఇస్తుందో పరిశోధించండి.

## 🚀 సవాలు

మరో రంగంలో ఉపయోగించే హిస్టోగ్రామ్‌ల ఉదాహరణలను కనుగొనండి. ఏ కొలతను గ్రాఫ్‌లో చూపించారు, ప్రతి బిన్‌లో దేనిని లెక్కించారు, బిన్ వెడల్పు దాని ద్వారా చెప్పే విషయాన్ని ఎలా ప్రభావితం చేస్తుంది? మరింత సంక్లిష్టమైన చార్ట్ తప్పనిసరిగా మరింత ఉపయోగకరమైనదని కాదు.

## [పాఠం తర్వాత క్విజ్](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## సమీక్ష & స్వీయ అధ్యయనం

ఈ పాఠంలో, మీరు Matplotlib ఉపయోగించి Seaborn తో మరింత సాంకేతిక చార్ట్లను చూపడం ప్రారంభించారు. Seaborn లో `kdeplot` గురించి కొంత పరిశోధన చేయండి, ఇది "ఒక లేదా ఎక్కువ కొలతలలో నిరంతర సంభావ్యత డెన్సిటీ వక్రరేఖ". ఇది ఎలా పనిచేస్తుందో అర్థం చేసుకోవడానికి [డాక్యుమెంటేషన్](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) చదవండి.

## అసైన్‌మెంట్

[మీ నైపుణ్యాలను వర్తించండి](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->