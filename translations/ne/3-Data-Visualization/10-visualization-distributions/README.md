# वितरणहरूको दृश्यचित्रण

|![ स्केच नोट: [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ne/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| वितरणहरूको दृश्यचित्रण - _स्केच नोट: [@nitya](https://twitter.com/nitya)_ |

अघिल्लो पाठमा, तपाईंले शङ्कास्पद पखेटाको फैलावटका मानहरू जाँच्नुभयो र चराहरूका समूहहरूलाई लम्बाइका आधारमा तुलना गर्नुभयो। यहाँ तपाईंले सूचीबद्ध प्रजातिहरूका मापनहरू कसरी वितरित छन् भनेर अन्वेषण गर्नुहुनेछ। शङ्कास्पद मानको जाँच गर्नुपर्छ; बाह्य मान सधैँ त्रुटि नै हुन्छ भन्ने छैन।

## [पाठअघिको प्रश्नोत्तरी](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## चराहरूको डेटासेट अन्वेषण गर्नुहोस्

डेटा बुझ्ने अर्को तरिका भनेको यसको वितरण हेर्नु हो, अर्थात् कुनै अक्षमा डेटा कसरी व्यवस्थित छ भन्ने कुरा। उदाहरणका लागि, मिनेसोटाका चराहरूका लागि यो डेटासेटमा अधिकतम पखेटाको फैलावट वा अधिकतम शरीरको भारको समग्र वितरणबारे जान्न चाहनुहोला। 

यस डेटासेटमा रहेका तथ्याङ्कहरूको वितरणबारे केही कुरा पत्ता लगाऔँ। पाठको यो फोल्डरको मूलमा रहेको _notebook.ipynb_ फाइलमा Pandas, Matplotlib र आफ्नो डेटा आयात गर्नुहोस्:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | नाम                         | वैज्ञानिक नाम         | श्रेणी              | गण        | कुल   | वंश       | संरक्षण स्थिति | न्यूनतम लम्बाइ | अधिकतम लम्बाइ | न्यूनतम शरीरको भार | अधिकतम शरीरको भार | न्यूनतम पखेटाको फैलावट | अधिकतम पखेटाको फैलावट |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


सामान्यतया, अघिल्लो पाठमा जस्तै बिन्दुचित्र प्रयोग गरेर डेटा कसरी वितरित छ भनेर छिट्टै हेर्न सकिन्छ:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![गणअनुसार अधिकतम लम्बाइ](../../../../translated_images/ne/scatter-wb.9d98b0ed7f0388af.webp)

प्रत्येक बिन्दुले जैविक गणअनुसार समूहबद्ध गरिएको, सेन्टिमिटरमा एउटा प्रजातिको अधिकतम लम्बाइ जनाउँछ। मापनको प्रत्येक दायरामा कति प्रजाति पर्छन् भनेर हेर्न हिस्टोग्राम प्रयोग गर्नुहोस्।

## हिस्टोग्रामसँग काम गर्ने

एउटा **हिस्टोग्रामले** अङ्कीय मानहरूलाई अन्तरालहरूमा विभाजन गर्छ, जसलाई **बिन**, भनिन्छ, र त्यसपछि प्रत्येक अन्तरालमा भएका अवलोकनहरू गन्छ। नाम दिइएका श्रेणीहरूको स्तम्भचित्रभन्दा फरक, यसको तेर्सो अक्षले अङ्कीय मापन पछ्याउँछ। यहाँ, `kind='hist'` ले अधिकतम शरीरको भारको हिस्टोग्राम बनाउँछ; प्रत्येक पङ्क्तिले एउटा व्यक्तिगत चरालाई होइन, एउटा प्रजातिलाई गन्छ।

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![सम्पूर्ण डेटासेटको वितरण](../../../../translated_images/ne/dist1-wb.0d0cac82e2974fbb.webp)

सूचीबद्ध अधिकांश प्रजातिको अधिकतम शरीरको भार २,००० ग्रामभन्दा कम छ। अझ सूक्ष्म विवरण हेर्न १० को सट्टा ३० बिन प्रयोग गर्नुहोस्। बिनको छनोटले दृश्य बदल्छ, तर मूल अवलोकनहरू बदल्दैन:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![ठूला बिन प्यारामिटर प्रयोग गरिएको सम्पूर्ण डेटासेटको वितरण](../../../../translated_images/ne/dist2-wb.2c0a7a3499b2fbf5.webp)

सम्पूर्ण वितरण **दायाँतिर ढल्केको छ**: अधिकांश अवलोकनहरू तल्लो छेउमा छन् र बढी भारतर्फ लामो पुच्छर छ। साना प्रजातिहरूको अध्ययन गर्न एउटा उपसमूह छान्नुहोस्—तर फिल्टर स्पष्ट रूपमा वर्णन गर्नुहोस्, किनकि नयाँ चार्टले अब सबै प्रजाति प्रतिनिधित्व गर्दैन।

अधिकतम शरीरको भार १ ग्रामभन्दा बढी र ६० ग्रामभन्दा कम भएका प्रजाति छान्नुहोस् र ४० बिन प्रयोग गर्नुहोस्:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![फिल्टर गरिएको हिस्टोग्राम](../../../../translated_images/ne/dist3-wb.64b88db7f9780200.webp)

✅ पूर्ण वितरणमा फर्कन, यसको सट्टा `birds['MaxBodyMass']` प्रयोग गर्नुहोस् `filteredBirds['MaxBodyMass']`। स्तम्भ चयन गर्नु र पङ्क्तिहरू फिल्टर गर्नु फरक कार्यहरू हुन्।

हिस्टोग्राममा केही राम्रा रङ तथा लेबलसम्बन्धी सुधारहरू पनि प्रयोग गरेर हेर्न सकिन्छ:

एउटा **२डी हिस्टोग्रामले** दुई अङ्कीय अक्षलाई आयताकार बिनहरूमा विभाजन गर्छ। प्रत्येक आयतको रङले ती दायराहरूको जोडीमा कति अवलोकन छन् भन्ने देखाउँछ। ग्राममा अधिकतम शरीरको भारलाई सेन्टिमिटरमा अधिकतम लम्बाइसँग तुलना गर्नुहोस्:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

रङ पट्टीले प्रजातिको सङ्ख्या देखाउँछ, सहसम्बन्धको बल होइन। अवलोकनहरू कहाँ समूहित छन् हेर्नुहोस्, त्यसपछि फरक बिन छनोट गर्दा पनि देखिएको सम्बन्ध कायम रहन्छ कि रहँदैन जाँच्नुहोस्।

![२डी प्लट](../../../../translated_images/ne/2D-wb.ae22fdd33936507a.webp)

अङ्कीय डेटाका लागि हिस्टोग्रामहरू पूर्वनिर्धारित रूपमा राम्ररी काम गर्छन्। पाठ डेटाअनुसारका वितरणहरू हेर्नुपरेमा के गर्ने? 

## पाठ डेटा प्रयोग गरी वितरणहरूका लागि डेटासेट अन्वेषण गर्नुहोस् 

यस डेटासेटमा चराहरूको श्रेणी, वंश, प्रजाति र कुलका साथै संरक्षण स्थितिबारे पनि उपयोगी जानकारी छ। संरक्षणसम्बन्धी यो जानकारी अझ बुझौँ। संरक्षण स्थितिअनुसार चराहरूको वितरण कस्तो छ?

> ✅ डेटासेटमा संरक्षण स्थिति जनाउन केही संक्षिप्त रूपहरू प्रयोग गरिएका छन्। यी संक्षिप्त रूपहरू [IUCN Red List Categories](https://www.iucnredlist.org/)बाट आएका हुन्, जुन प्रजातिहरूको स्थिति सूचीकृत गर्ने संस्था हो।
> 
> - CR: अति सङ्कटापन्न
> - EN: सङ्कटापन्न
> - EX: लोप भएको
> - LC: न्यून चिन्ताको
> - NT: सङ्कटको नजिक
> - VU: जोखिममा

संरक्षण स्थितिअनुसार पखेटाको न्यूनतम फैलावटका अङ्कीय मानहरू समूहबद्ध गर्नुहोस्। गणनाहरू तुलना गर्न सकियोस् भनेर प्रत्येक समूहका लागि उही बिन किनाराहरू प्रयोग गर्नुहोस्। यहाँ हामी गणनाहरूलाई **थुपार्छौँ** : कुल उचाइले त्यस बिनमा भएका सबै प्रजाति गन्छ। यसको विपरीत, **ओभरले**, ले पारदर्शी स्तम्भहरूलाई एकअर्कामाथि कोर्छ, तर तिनका उचाइहरू जोड्दैन। y-अक्षले गणना देखाउँछ, पखेटाको फैलावट वा भार होइन।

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

![पखेटाको फैलावट र संरक्षणको संयोजन](../../../../translated_images/ne/histogram-conservation-wb.3c40450eb072c14d.webp)

फिल्टर गरिएको नमुनामा LC का १७९, NT का १०, VU का ३ र EN को १ प्रजाति छन्; EX र CR का कुनै अवलोकन छैनन्। त्यसैले कच्चा गणनाहरूले मुख्यतः LC समूह प्रतिबिम्बित गर्छन्, पखेटाको फैलावटले संरक्षण स्थिति अनुमान गर्छ भन्ने प्रमाण होइनन्। दाबी गर्नुअघि अनुपात वा अन्य फिल्टरहरू तुलना गर्नुहोस्। माथिको ऐतिहासिक चित्र साझा-बिन र थुपारिएको संस्करणभन्दा अघिको हो; तपाईंको हालको चार्टमा कोडमा तोकिएका लेबल र गणनाहरू हुनुपर्छ।

## घनत्व प्लटहरू

एउटा **कर्नेल घनत्व अनुमानले (KDE)** अङ्कीय वितरणको सहज अनुमान बनाउँछ। यसको ठाडो अक्ष सम्भाव्यता घनत्व हो, गणना होइन: सामान्यीकृत वक्रमुनिको क्षेत्रफल १ हुन्छ। यसको चराको जनघनत्वसँग सम्बन्ध छैन; जनघनत्वका लागि प्रति क्षेत्रफल व्यक्तिगत चराहरूको गणना चाहिन्छ।

घनत्व प्लटसँग काम गर्न, नयाँ प्लटिङ लाइब्रेरी [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

सँग परिचित हुनुहोस्। Seaborn लोड गरेर आधारभूत घनत्व प्लट बनाउने प्रयास गर्नुहोस्:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![घनत्व प्लट](../../../../translated_images/ne/density1.8801043bd4af2567.webp)

यो वक्रले हिस्टोग्रामकै पखेटाको न्यूनतम फैलावटका मानहरूलाई सारांशित गर्छ, तर यसको उचाइलाई गणना देखाउने स्तम्भसँग प्रत्यक्ष तुलना गर्न मिल्दैन। [Seaborn दस्तावेजीकरणले](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) बताएअनुसार, स्मूथिङले संरचना लुकाउन वा वैध सीमाभन्दा बाहिर विस्तार हुन सक्छ। असामान्य अवलोकनहरू डेटा जाँच्ने कारण हुन्, तिनलाई स्वतः हटाउने कारण होइनन्।

अब अधिकतम शरीरको भारको वितरण अनुमान गर्नुहोस्। यसले मूल अवलोकनहरूबाट घनत्व अनुमान गर्छ; पहिल्यै बनेको हिस्टोग्रामका उचाइहरूलाई स्मूथ गर्दैन:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![कम स्मूथ गरिएको शरीरको भारको रेखा](../../../../translated_images/ne/density2.8e7647257060ff54.webp)

यस **ब्यान्डविथले** स्मूथिङ नियन्त्रण गर्छ। सानो मानले `bw_adjust` स्थानीय भिन्नता बढी देखाउँछ; ठूलो मानले बढी स्मूथ गर्छ। कुनै पनि सेटिङ स्वतः बढी सटीक हुँदैन:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![झन् कम स्मूथ गरिएको शरीरको भारको रेखा](../../../../translated_images/ne/density3.84ae27da82f31e6b.webp)

✅ यस प्रकारको प्लटका लागि उपलब्ध प्यारामिटरहरूबारे पढ्नुहोस् र प्रयोग गरेर हेर्नुहोस्!

जैविक गणअनुसार शरीरको भारको वितरण तुलना गर्नुहोस्। `common_norm=False`सँग, प्रत्येक समूहको वक्रमुनिको क्षेत्रफल १ हुन्छ, त्यसैले समूहको आकारभन्दा आकृतिहरू तुलना गर्नुहुन्छ। प्रत्येक वक्रलाई कति डेटाले आधार दिएको छ भनेर देखाउन प्लटसँगै गणनाको तालिका राख्नुहोस्:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![गणअनुसार शरीरको भार](../../../../translated_images/ne/density4.e9d6c033f15c500f.webp)

तपाईं दुई चरहरू पनि तुलना गर्न सक्नुहुन्छ। कर्नेल घनत्व अनुमान (KDE) का लागि पर्याप्त सङ्ख्यामा फरक-फरक अवलोकन चाहिन्छ। सबै प्रजातिलाई बिन्दुका रूपमा राख्नुहोस्, तर कम्तीमा पाँच अवलोकन र एकल नहुने सहप्रसरण भएका समूहहरूको मात्र घनत्व अनुमान गर्नुहोस् (दुवै दिशामा भिन्नता)। यो शिक्षणका लागि राखिएको सुरक्षा जाँचले सांख्यिकीय विश्वसनीयताको प्रत्याभूति गर्दैन।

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

![एकअर्कामाथि राखिएका बहुविध घनत्वहरू](../../../../translated_images/ne/multi.56548caa9eae8d0f.webp)

जोखिममा रहेका तीन अवलोकन र सङ्कटापन्न एउटै अवलोकन अविश्वसनीय घनत्व समोच्चका रूपमा होइन, बिन्दुका रूपमा देखिन्छन्। देखिएको समूहगत ढाँचाको व्याख्या गर्नुअघि ठूलो नमुनाले त्यसलाई समर्थन गर्छ कि गर्दैन भन्ने अनुसन्धान गर्नुहोस्।

## 🚀 चुनौती

अर्को क्षेत्रमा प्रयोग गरिएका हिस्टोग्रामका उदाहरणहरू खोज्नुहोस्। कुन मापन देखाइएको छ, प्रत्येक बिनले के गन्छ, र बिनको चौडाइले प्रस्तुत कथालाई कसरी असर गर्छ? अझ जटिल चार्ट सधैँ बढी उपयोगी हुँदैन।

## [पाठपछिको प्रश्नोत्तरी](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## पुनरावलोकन र स्व-अध्ययन

यस पाठमा तपाईंले Matplotlib प्रयोग गर्नुभयो र अझ परिष्कृत चार्टहरू देखाउन Seaborn प्रयोग गर्न थाल्नुभयो। यसबारे केही अध्ययन गर्नुहोस्: `kdeplot` Seaborn मा, “एक वा बढी आयाममा निरन्तर सम्भाव्यता घनत्व वक्र”। यसले कसरी काम गर्छ भन्ने बुझ्न [दस्तावेजीकरण](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) पढ्नुहोस्।

## असाइनमेन्ट

[आफ्ना सीपहरू प्रयोग गर्नुहोस्](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->