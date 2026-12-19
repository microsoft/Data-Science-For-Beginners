# प्रमाणांचे दृश्यरूप

|![ स्केचनोट: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/mr/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|प्रमाणांचे दृश्यरूप - _स्केचनोट: [@nitya](https://twitter.com/nitya)_ |

या धड्यात तुम्ही दृश्यरूपात दाखवाल **प्रमाणे**: निरीक्षणांच्या एकूण संख्येने भागलेली वर्गांची संख्या. Agaricus/Lepiota मशरूम डेटासेटमध्ये 23 स्तंभांसह 8,124 काल्पनिक नमुने आहेत. ओळींची संख्या ही वेगवेगळ्या प्रजातींची संख्या किंवा निसर्गातील त्यांच्या विपुलतेचा अंदाज नाही.

हे नमुने डेटा विश्लेषण शिकण्यासाठी आहेत; वास्तविक मशरूम खाण्यास सुरक्षित आहे की नाही हे ठरवण्यासाठी नाहीत. पूर्ण समूहातील भाग दाखवण्याच्या तीन पद्धतींची तुम्ही तुलना कराल:

- पाय चार्ट 🥧
- डोनट चार्ट 🍩
- वॅफल चार्ट 🧇

> 💡 मशरूम डेटासेटचा अभ्यास करण्यासाठी या धड्यातील ggplot2 उदाहरणे वापरा. Microsoft चे [Charticulator रेपॉझिटरी](https://github.com/microsoft/charticulator) संग्रहित केलेले आहे; त्याची जुनी ट्युटोरियल्स शिकण्यासाठी आवश्यक किंवा देखभाल केली जाणारी अभ्यासपद्धती नाहीत.

## [व्याख्यानपूर्व प्रश्नमंजुषा](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## तुमच्या मशरूमची ओळख करून घ्या 🍄

या धड्याच्या डिरेक्टरीमध्ये R सुरू करा, `ggplot2` आणि `dplyr` आधीच स्थापित केलेले आहे; यासाठी पहा [R सेटअप आणि प्रमाणीकरण मार्गदर्शक](../README.md). हे काल्पनिक मशरूम नमुने विश्लेषण शिकवतात, सुरक्षित ओळख किंवा खाण्यायोग्यता नाही. चला, ते आयात करूया:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

विश्लेषणासाठी उपयुक्त डेटा असलेला तक्ता छापला जातो:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
स्तंभांमध्ये मजकूर वापरून वर्ग दर्शवले आहेत. प्रमाणे आलेखात दाखवण्यासाठी प्रत्येक वर्गातील ओळी मोजा; वर्गांच्या नावांना मनमानी संख्या देण्याची गरज नाही. `names()` स्तंभांची नावे दाखवते, त्यांच्या डेटा प्रकारांची नाही. डीफॉल्टनुसार, `read.csv()` स्तंभांच्या नावांमधील हायफनच्या जागी ठिपके वापरते, म्हणून कोडमध्ये `cap.color` ऐवजी वापरले आहे `cap-color`:

```r
names(mushrooms)
```

आउटपुट असे आहे:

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

यातील स्तंभानुसार ओळींचे गट करा `class` नंतर नमुने मोजण्यासाठी वापरा `n()` प्रत्येक गटातील नमुने मोजण्यासाठी:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


नवीन सारांश छापा `grouped`; मधील मूळ ओळी `mushrooms` उपलब्ध राहतात:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



या तक्त्यात दिलेल्या क्रमाने वर्गांची लेबले तयार केल्यास, तुम्ही पाय चार्ट बनवू शकता. 

## पाय!

एक **पाय चार्ट** वर्तुळाचे मोजणीच्या प्रमाणात तुकडे करून दाखवतो. दोन्ही वर्ग मिळून 8,124 नमुन्यांचा पूर्ण समूह होतो: 51.8% खाण्यायोग्य आणि 48.2% विषारी. तक्ता चार्टच्या बाजूला ठेवा, जेणेकरून वाचकांना तुकड्यांच्या कोनांवरून मूल्यांचा अंदाज बांधावा लागणार नाही.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

छान! या दोन मशरूम वर्गांनुसार डेटाचे प्रमाण दाखवणारा पाय चार्ट तयार झाला आहे. लेबलांचा क्रम योग्य ठेवणे विशेषतः येथे महत्त्वाचे आहे; त्यामुळे लेबलांची अॅरे ज्या क्रमाने तयार केली आहे तो नक्की तपासा!

![पाय चार्ट](../../../../../translated_images/mr/pie1-wb.685df063673751f4.webp)

## डोनट चार्ट!

मधोमध छिद्र असलेला पाय चार्ट म्हणजे डोनट चार्ट; तो दिसायला थोडा अधिक आकर्षक असतो. या पद्धतीने आपला डेटा पाहूया.

मशरूम वाढणाऱ्या विविध अधिवासांकडे पाहा:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

आउटपुट असे आहे:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


येथे तुम्ही अधिवासानुसार डेटाचे गट करत आहात. सात अधिवास दिले आहेत, त्यामुळे डोनट चार्टसाठी त्यांची लेबले वापरा:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![डोनट चार्ट](../../../../../translated_images/mr/donut-wb.34e6fb275da9d834.webp)

या कोडमध्ये फक्त ggplot2 वापरले आहे: ध्रुवीय निर्देशांकांमध्ये स्तंभांचा रचलेला आलेख वलय बनतो. लेबले आणि मोजण्या एकाच habitat स्तंभातून घेतल्या आहेत.

सात वर्गांसाठी, तुकड्यांपेक्षा लेबलांसह आडवा बार चार्ट वापरून तुलना करणे अनेकदा सोपे असते. दोन्हींपैकी कोणताही चार्ट वापरताना अधिवासांचा मोजणीचा तक्ता सोबत ठेवा, म्हणजे रंगांवर अवलंबून न राहता मूल्ये उपलब्ध राहतील.

डेटाचे गट कसे करायचे आणि ते पाय किंवा डोनट चार्टने कसे दाखवायचे हे आता तुम्हाला माहीत आहे; त्यामुळे इतर प्रकारचे चार्टही पाहू शकता. प्रमाण समजून घेण्याची वेगळी पद्धत असलेला वॅफल चार्ट वापरून पाहा.

## वॅफल चार्ट!

वॅफल चार्टमध्ये प्रमाण चौरसांच्या जाळ्याद्वारे दाखवले जाते. आधीच लोड केलेले ggplot2 वापरून, विश्लेषणादरम्यान दुसरे पॅकेज स्थापित न करता आपण तो तयार करू शकतो.

गट करण्यासाठी तुमच्या डेटामधील एक भाग निवडा:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

लेबले तयार करून आणि नंतर डेटाचे गट करून वॅफल चार्ट तयार करा:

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

सर्वात मोठा शेष पद्धतीत आधी पूर्ण टाइल्स घेतल्या जातात, मग उरलेल्या टाइल्स सर्वात मोठ्या अपूर्णांकांना दिल्या जातात. 1,000 टाइल्सची बेरीज 100% होते; प्रत्येक वर्गाचा फरक त्याच्या अचूक वाट्यापेक्षा एका टाइलपेक्षा कमी असतो. रंगांची नावे वर्गांशी जोडलेली आहेत, गृहीत धरलेल्या क्रमवारीशी नाहीत.

![वॅफल चार्ट](../../../../../translated_images/mr/waffle.aaa75c5337735a6e.webp)

पूर्ण समूहातील भाग दाखवण्याच्या तीन पद्धतींचा तुम्ही सराव केला आहे. एखादी पद्धत निवडण्यापूर्वी, वर्ग एकमेकांवर आच्छादित होत नाहीत आणि त्यांची मोजणी घोषित एकूण संख्येशी जुळते याची खात्री करा. अचूक मोजण्या उपलब्ध ठेवा; पूर्ण समूहातील भाग दाखवण्यापेक्षा नेमकी तुलना महत्त्वाची असेल, तेव्हा बार चार्ट वापरा.

## 🚀 आव्हान

समान वर्ग-मोजण्यांची तुलना पाय चार्ट आणि बार चार्टमध्ये करण्यासाठी ggplot2 वापरा. वर्गांची लेबले आणि रंग समान ठेवा आणि लहान फरकांची तुलना कोणत्या चार्टमुळे अधिक सोपी होते ते स्पष्ट करा.

## [व्याख्यानानंतरची प्रश्नमंजुषा](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## पुनरावलोकन आणि स्व-अभ्यास

पाय, डोनट किंवा वॅफल चार्ट कधी वापरायचा हे कधीकधी स्पष्ट नसते. या विषयावर वाचण्यासाठी काही लेख येथे आहेत:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

या कठीण निर्णयाबद्दल अधिक माहिती मिळवण्यासाठी संशोधन करा.

## असाइनमेंट

[Excel मध्ये करून पाहा](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->