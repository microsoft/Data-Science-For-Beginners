# నిష్పత్తులను దృశ్యరూపంలో చూపించడం

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/te/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|నిష్పత్తులను దృశ్యరూపంలో చూపించడం - _స్కెచ్‌నోట్ రూపొందించినవారు [@nitya](https://twitter.com/nitya)_ |

ఈ పాఠంలో, మీరు దృశ్యరూపంలో చూపించేది **నిష్పత్తులు**: మొత్తం పరిశీలనల సంఖ్యతో భాగించిన వర్గాల సంఖ్యలు. Agaricus/Lepiota పుట్టగొడుగుల డేటాసెట్‌లో 23 నిలువ వరుసలతో కూడిన 8,124 ఊహాత్మక నమూనాలు ఉన్నాయి. వరుసల సంఖ్య ప్రత్యేక జాతుల సంఖ్యను లేదా ప్రకృతిలో వాటి సమృద్ధి అంచనాను సూచించదు.

ఈ నమూనాలు డేటా విశ్లేషణ నేర్చుకోవడానికి మాత్రమే; నిజమైన పుట్టగొడుగు తినడానికి సురక్షితమో కాదో నిర్ణయించడానికి కాదు. మొత్తంలో భాగాలను చూపించే మూడు పద్ధతులను మీరు పోల్చి చూస్తారు:

- పై చార్ట్‌లు 🥧
- డోనట్ చార్ట్‌లు 🍩
- వాఫిల్ చార్ట్‌లు 🧇

> 💡 పుట్టగొడుగుల డేటాసెట్‌ను అన్వేషించడానికి ఈ పాఠంలోని ggplot2 ఉదాహరణలను ఉపయోగించండి. Microsoft వారి [Charticulator రిపాజిటరీ](https://github.com/microsoft/charticulator) ఆర్కైవ్ చేయబడింది; దాని పాత ట్యుటోరియల్స్ తప్పనిసరి లేదా నిర్వహించబడుతున్న అభ్యాస మార్గం కావు.

## [పాఠానికి ముందు క్విజ్](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## మీ పుట్టగొడుగుల గురించి తెలుసుకోండి 🍄

ఈ పాఠం డైరెక్టరీలో Rను ప్రారంభించండి, దీనితో `ggplot2` మరియు `dplyr` ఇప్పటికే ఇన్‌స్టాల్ అయి ఉన్నాయి; చూడండి [R సెటప్ మరియు ధృవీకరణ మార్గదర్శిని](../README.md). ఈ ఊహాత్మక పుట్టగొడుగుల నమూనాలు విశ్లేషణ నేర్పడానికే; సురక్షితంగా గుర్తించడం లేదా తినదగినదో తెలుసుకోవడానికి కాదు. వాటిని దిగుమతి చేసుకుందాం:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

విశ్లేషణకు ఉపయోగపడే కొన్ని గొప్ప డేటాతో కూడిన పట్టిక ముద్రించబడుతుంది:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
నిలువ వరుసలు వర్గాలను పదాల రూపంలో వివరిస్తాయి. నిష్పత్తులను గ్రాఫ్‌లో చూపించడానికి, ప్రతి వర్గంలోని వరుసలను లెక్కించండి; వర్గాల పేర్లకు యాదృచ్ఛిక సంఖ్యలను కేటాయించాల్సిన అవసరం లేదు. `names()` నిలువ వరుస పేర్లను చూపిస్తుంది, వాటి డేటా రకాలను కాదు. డిఫాల్ట్‌గా, `read.csv()` నిలువ వరుస పేర్లలోని హైఫన్‌లను చుక్కలుగా మారుస్తుంది; అందుకే కోడ్‌లో `cap.color` బదులుగా ఉపయోగించబడుతుంది `cap-color`:

```r
names(mushrooms)
```

ఫలితం:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

వరుసలను ఈ `class` నిలువ వరుస ఆధారంగా సమూహపరచి, ఆపై ప్రతి సమూహంలోని నమూనాలను లెక్కించడానికి `n()` ఉపయోగించండి:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


కొత్త సారాంశాన్ని ముద్రించండి `grouped`లోని అసలు వరుసలు `mushrooms` అందుబాటులోనే ఉంటాయి:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



ఈ పట్టికలో చూపిన క్రమాన్నే మీ వర్గ లేబుళ్లకు ఉపయోగిస్తే, మీరు పై చార్ట్‌ను రూపొందించవచ్చు. 

## పై చార్ట్!

ఒక **పై చార్ట్** గణనలకు అనుపాతంగా వృత్తాన్ని ముక్కలుగా విభజిస్తుంది. ఈ రెండు వర్గాలు కలిపి 8,124 నమూనాల మొత్తం: 51.8% తినదగినవి, 48.2% విషపూరితమైనవి. ముక్కల కోణాల నుంచి విలువలను అంచనా వేయాల్సిన అవసరం పాఠకులకు లేకుండా, పట్టికను చార్ట్ పక్కనే ఉంచండి.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

ఇదిగో, ఈ రెండు పుట్టగొడుగుల వర్గాల ప్రకారం డేటా నిష్పత్తులను చూపించే పై చార్ట్. లేబుళ్ల క్రమం సరిగ్గా ఉండటం చాలా ముఖ్యం, ముఖ్యంగా ఇక్కడ; కాబట్టి లేబుల్ శ్రేణి ఏ క్రమంలో రూపొందించబడిందో తప్పక ధృవీకరించండి!

![పై చార్ట్](../../../../../translated_images/te/pie1-wb.685df063673751f4.webp)

## డోనట్‌లు!

దృశ్యపరంగా కాస్త ఆసక్తికరంగా ఉండే పై చార్ట్ డోనట్ చార్ట్; ఇది మధ్యలో రంధ్రం ఉన్న పై చార్ట్. ఈ పద్ధతిని ఉపయోగించి మన డేటాను చూద్దాం.

పుట్టగొడుగులు పెరిగే వివిధ ఆవాసాలను చూడండి:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

ఫలితం:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


ఇక్కడ, మీరు మీ డేటాను ఆవాసం ఆధారంగా సమూహపరుస్తున్నారు. జాబితాలో 7 ఆవాసాలు ఉన్నాయి; కాబట్టి మీ డోనట్ చార్ట్‌కు వాటినే లేబుళ్లుగా ఉపయోగించండి:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![డోనట్ చార్ట్](../../../../../translated_images/te/donut-wb.34e6fb275da9d834.webp)

ఈ కోడ్ ggplot2ను మాత్రమే ఉపయోగిస్తుంది: నిలువుగా పేర్చిన నిలువు బార్, ధ్రువ నిర్దేశాంకాల్లో వలయంగా మారుతుంది. లేబుళ్లు, గణనలు రెండూ ఒకే habitat నిలువ వరుస నుంచి తీసుకోబడ్డాయి.

ఏడు వర్గాల కోసం, ముక్కల కంటే లేబుళ్లతో కూడిన అడ్డ పట్టీ చార్ట్‌ను పోల్చడం తరచుగా సులభం. రంగులపై ఆధారపడకుండా విలువలను అందుబాటులో ఉంచడానికి, ఏ చార్ట్‌తో పాటైనా ఆవాసాల గణన పట్టికను ఉంచండి.

మీ డేటాను ఎలా సమూహపరచి, ఆపై దాన్ని పై లేదా డోనట్ చార్ట్‌గా చూపించాలో ఇప్పుడు మీకు తెలుసు. ఇతర రకాల చార్ట్‌లను కూడా అన్వేషించవచ్చు. పరిమాణాన్ని అన్వేషించడానికి మరో మార్గమైన వాఫిల్ చార్ట్‌ను ప్రయత్నించండి.

## వాఫిల్ చార్ట్‌లు!

వాఫిల్ చార్ట్ నిష్పత్తులను చతురస్రాల గ్రిడ్ రూపంలో చూపిస్తుంది. విశ్లేషణ సమయంలో మరొక ప్యాకేజీని ఇన్‌స్టాల్ చేయకుండా, ఇప్పటికే లోడ్ చేసిన ggplot2తో దీన్ని రూపొందించవచ్చు.

సమూహపరించడానికి మీ డేటాలోని ఒక భాగాన్ని ఎంచుకోండి:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

లేబుళ్లను రూపొందించి, ఆపై మీ డేటాను సమూహపరచడం ద్వారా వాఫిల్ చార్ట్‌ను సృష్టించండి:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

అతిపెద్ద మిగులు పద్ధతి ముందుగా పూర్తిస్థాయి టైల్స్‌తో మొదలై, మిగిలిన టైల్స్‌ను అతిపెద్ద భిన్నాలకు కేటాయిస్తుంది. 1,000 టైల్స్ మొత్తం 100% అవుతాయి; ప్రతి వర్గం దాని ఖచ్చితమైన వాటా నుంచి ఒక టైల్ కంటే తక్కువగా మాత్రమే భిన్నంగా ఉంటుంది. రంగుల పేర్లు వర్గాలకు అనుసంధానించబడ్డాయి; ఊహించిన క్రమానికి కాదు.

![వాఫిల్ చార్ట్](../../../../../translated_images/te/waffle.aaa75c5337735a6e.webp)

మొత్తంలోని భాగాలను చూపించే మూడు పద్ధతులను మీరు అభ్యసించారు. ఒకదాన్ని ఎంచుకునే ముందు, వర్గాలు ఒకదానితో మరొకటి అతివ్యాప్తి చెందవని, వాటి గణనల మొత్తం పేర్కొన్న మొత్తానికి సమానమని నిర్ధారించండి. ఖచ్చితమైన గణనలను అందుబాటులో ఉంచండి; మొత్తం-భాగాల దృశ్యరూపం కంటే ఖచ్చితమైన పోలికలు ముఖ్యమైనప్పుడు బార్ చార్ట్‌ను ఉపయోగించండి.

## 🚀 సవాలు

ఒకే వర్గ గణనలను పై చార్ట్‌లోనూ బార్ చార్ట్‌లోనూ పోల్చడానికి ggplot2ను ఉపయోగించండి. వర్గ లేబుళ్లు, రంగులను ఒకేలా ఉంచి, చిన్న తేడాలను ఏ చార్ట్ సులభంగా పోల్చేలా చేస్తుందో వివరించండి.

## [పాఠం తర్వాత క్విజ్](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## పునశ్చరణ మరియు స్వయంఅధ్యయనం

పై, డోనట్ లేదా వాఫిల్ చార్ట్‌ను ఎప్పుడు ఉపయోగించాలో కొన్నిసార్లు స్పష్టంగా తెలియకపోవచ్చు. ఈ అంశంపై చదవడానికి కొన్ని వ్యాసాలు ఇక్కడ ఉన్నాయి:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

ఈ క్లిష్టమైన నిర్ణయం గురించి మరింత సమాచారం కోసం పరిశోధించండి.

## అసైన్‌మెంట్

[Excelలో ప్రయత్నించండి](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->