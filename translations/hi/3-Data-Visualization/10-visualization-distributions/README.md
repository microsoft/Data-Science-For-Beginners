# वितरणों का दृश्यांकन

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hi/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| वितरणों का दृश्यांकन - _स्केचनोट: [@nitya](https://twitter.com/nitya)_ |

पिछले पाठ में, आपने पंखों के फैलाव के संदिग्ध मानों की जाँच की और लंबाई के आधार पर पक्षियों की श्रेणियों की तुलना की। यहाँ आप सूचीबद्ध प्रजातियों में मापों के वितरण का पता लगाएंगे। किसी संदिग्ध मान की जाँच करना उचित है; लेकिन आउटलायर अपने-आप में त्रुटि नहीं होता।

## [पाठ-पूर्व प्रश्नोत्तरी](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## पक्षियों के डेटासेट का अन्वेषण करें

डेटा की गहराई से जाँच करने का एक और तरीका है उसके वितरण को देखना, यानी किसी अक्ष पर डेटा किस तरह व्यवस्थित है। उदाहरण के लिए, हो सकता है कि आप इस डेटासेट में मिनेसोटा के पक्षियों के अधिकतम पंख-फैलाव या अधिकतम शरीर-द्रव्यमान का सामान्य वितरण जानना चाहें। 

आइए, इस डेटासेट में डेटा के वितरण के बारे में कुछ तथ्य जानें। इस पाठ फ़ोल्डर के रूट में मौजूद _notebook.ipynb_ फ़ाइल में Pandas, Matplotlib और अपना डेटा इंपोर्ट करें:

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


आमतौर पर, पिछले पाठ की तरह स्कैटर प्लॉट का उपयोग करके आप डेटा के वितरण को तेज़ी से देख सकते हैं:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![गण के अनुसार अधिकतम लंबाई](../../../../translated_images/hi/scatter-wb.9d98b0ed7f0388af.webp)

हर बिंदु एक प्रजाति की अधिकतम लंबाई को सेंटीमीटर में दिखाता है, जिसे जैविक गण के अनुसार समूहित किया गया है। यह देखने के लिए कि किसी माप की हर सीमा में कितनी प्रजातियाँ आती हैं, हिस्टोग्राम का उपयोग करें।

## हिस्टोग्राम के साथ काम करना

एक **हिस्टोग्राम** संख्यात्मक मानों को अंतरालों में बाँटता है, जिन्हें **बिन**, कहा जाता है, फिर हर अंतराल में आने वाले अवलोकनों की गिनती करता है। नाम वाली श्रेणियों के बार चार्ट के विपरीत, इसका क्षैतिज अक्ष संख्यात्मक पैमाने पर होता है। यहाँ, `kind='hist'` अधिकतम शरीर-द्रव्यमान का हिस्टोग्राम बनाता है; हर पंक्ति एक पक्षी के बजाय एक प्रजाति की गिनती करती है।

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![पूरे डेटासेट का वितरण](../../../../translated_images/hi/dist1-wb.0d0cac82e2974fbb.webp)

सूचीबद्ध अधिकांश प्रजातियों का अधिकतम शरीर-द्रव्यमान 2,000 g से कम है। अधिक बारीक विवरण देखने के लिए 10 के बजाय 30 bins आज़माएँ। बिन का चयन दृश्यांकन बदलता है, मूल अवलोकनों को नहीं:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![बड़े बिन पैरामीटर के साथ पूरे डेटासेट का वितरण](../../../../translated_images/hi/dist2-wb.2c0a7a3499b2fbf5.webp)

पूरा वितरण **दाईं ओर झुका हुआ**: है: अधिकांश अवलोकन निचली सीमा के पास हैं और अधिक द्रव्यमानों की ओर एक लंबी पूँछ है। छोटी प्रजातियों का अध्ययन करने के लिए एक उपसमूह चुनें—लेकिन फ़िल्टर का स्पष्ट वर्णन करें, क्योंकि नया चार्ट अब सभी प्रजातियों को नहीं दर्शाता।

ऐसी प्रजातियाँ चुनें जिनका अधिकतम शरीर-द्रव्यमान 1 g से अधिक और 60 g से कम हो, और 40 bins का उपयोग करें:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![फ़िल्टर किया गया हिस्टोग्राम](../../../../translated_images/hi/dist3-wb.64b88db7f9780200.webp)

✅ पूरे वितरण पर लौटने के लिए, `birds['MaxBodyMass']` के बजाय `filteredBirds['MaxBodyMass']`प्लॉट करें। किसी कॉलम को चुनना और पंक्तियों को फ़िल्टर करना अलग-अलग कार्रवाइयाँ हैं।

हिस्टोग्राम में रंग और लेबल के कुछ अच्छे सुधार भी आज़माए जा सकते हैं:

एक **2D हिस्टोग्राम** दो संख्यात्मक अक्षों को आयताकार बिनों में बाँटता है। हर आयत का रंग बताता है कि माप की उन दोनों सीमाओं में कितने अवलोकन आते हैं। अधिकतम शरीर-द्रव्यमान (ग्राम में) की तुलना अधिकतम लंबाई (सेंटीमीटर में) से करें:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

रंग पट्टी प्रजातियों की गिनती बताती है, सहसंबंध की मजबूती नहीं। देखें कि अवलोकन कहाँ समूहित होते हैं, फिर जाँचें कि अलग-अलग बिन विकल्पों के साथ भी दिखने वाला संबंध बना रहता है या नहीं।

![2D प्लॉट](../../../../translated_images/hi/2D-wb.ae22fdd33936507a.webp)

संख्यात्मक डेटा के लिए हिस्टोग्राम आम तौर पर अच्छी तरह काम करते हैं। अगर आपको टेक्स्ट डेटा के अनुसार वितरण देखना हो तो क्या करेंगे? 

## टेक्स्ट डेटा का उपयोग करके डेटासेट के वितरण का अन्वेषण करें 

इस डेटासेट में पक्षियों की श्रेणी, उनके वंश, प्रजाति और परिवार के साथ-साथ संरक्षण स्थिति की भी अच्छी जानकारी है। आइए, संरक्षण संबंधी इस जानकारी की पड़ताल करें। संरक्षण स्थिति के अनुसार पक्षियों का वितरण कैसा है?

> ✅ डेटासेट में संरक्षण स्थिति बताने के लिए कई संक्षिप्ताक्षरों का उपयोग किया गया है। ये संक्षिप्ताक्षर उस [IUCN रेड लिस्ट श्रेणियों](https://www.iucnredlist.org/)से लिए गए हैं, जो प्रजातियों की स्थिति का सूचीकरण करने वाला संगठन है।
> 
> - CR: गंभीर रूप से संकटग्रस्त
> - EN: संकटग्रस्त
> - EX: विलुप्त
> - LC: कम चिंताजनक
> - NT: संकट के निकट
> - VU: असुरक्षित

संरक्षण स्थिति के अनुसार न्यूनतम पंख-फैलाव के संख्यात्मक मानों को समूहित करें। गिनतियों की तुलना करने के लिए हर समूह में बिन की समान सीमाएँ रखें। यहाँ हम गिनतियों को **स्टैक** करते हैं: कुल ऊँचाई उस बिन में सभी प्रजातियों की गिनती बताती है। इसके विपरीत, **ओवरले**, में पारदर्शी बार एक-दूसरे के ऊपर बनाए जाते हैं, लेकिन उनकी ऊँचाइयाँ जोड़ी नहीं जातीं। y अक्ष गिनती दिखाता है, पंख-फैलाव या द्रव्यमान नहीं।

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

![पंख-फैलाव और संरक्षण का संयुक्त दृश्यांकन](../../../../translated_images/hi/histogram-conservation-wb.3c40450eb072c14d.webp)

फ़िल्टर किए गए नमूने में 179 LC, 10 NT, 3 VU और 1 EN प्रजातियाँ हैं; EX और CR के कोई अवलोकन नहीं हैं। इसलिए कच्ची गिनतियाँ मुख्यतः LC समूह को दर्शाती हैं, यह इस बात का प्रमाण नहीं है कि पंख-फैलाव से संरक्षण स्थिति का अनुमान लगाया जा सकता है। कोई निष्कर्ष निकालने से पहले अनुपातों या दूसरे फ़िल्टरों की तुलना करें। ऊपर दिया गया ऐतिहासिक चित्रण साझा-बिन वाले स्टैक्ड संस्करण से पहले का है; आपके मौजूदा चार्ट में कोड में निर्दिष्ट लेबल और गिनतियाँ होनी चाहिए।

## घनत्व प्लॉट

एक **कर्नेल घनत्व अनुमान (KDE)** संख्यात्मक वितरण का एक सहज अनुमान बनाता है। इसका ऊर्ध्वाधर अक्ष प्रायिकता घनत्व दिखाता है, गिनती नहीं: सामान्यीकृत वक्र के नीचे का क्षेत्रफल 1 होता है। इसका पक्षियों के जनसंख्या घनत्व से कोई संबंध नहीं है; उसके लिए प्रति इकाई क्षेत्र में अलग-अलग पक्षियों की गिनती चाहिए।

घनत्व प्लॉट के साथ काम करने के लिए, एक नई प्लॉटिंग लाइब्रेरी से परिचित हों, [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Seaborn लोड करके एक बुनियादी घनत्व प्लॉट आज़माएँ:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![घनत्व प्लॉट](../../../../translated_images/hi/density1.8801043bd4af2567.webp)

यह वक्र हिस्टोग्राम वाले उन्हीं न्यूनतम पंख-फैलाव मानों का सारांश देता है, लेकिन इसकी ऊँचाई की सीधे गिनती वाले बार से तुलना नहीं की जा सकती। जैसा कि [Seaborn दस्तावेज़ीकरण](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) बताता है, स्मूद करने से संरचना छिप सकती है या वैध सीमाओं के बाहर तक विस्तार हो सकता है। असामान्य अवलोकन डेटा की जाँच करने का कारण हैं, उन्हें अपने-आप हटाने का नहीं।

अब अधिकतम शरीर-द्रव्यमान का वितरण अनुमानित करें। यह मूल अवलोकनों से घनत्व का अनुमान लगाता है; यह किसी मौजूदा हिस्टोग्राम की ऊँचाइयों को स्मूद नहीं करता:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![स्मूद शरीर-द्रव्यमान रेखा](../../../../translated_images/hi/density2.8e7647257060ff54.webp)

यह **बैंडविड्थ** स्मूद करने की मात्रा नियंत्रित करती है। छोटी `bw_adjust` से स्थानीय भिन्नताएँ अधिक दिखाई देती हैं; बड़ा मान अधिक स्मूद करता है। कोई भी सेटिंग अपने-आप अधिक सटीक नहीं होती:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![कम स्मूद शरीर-द्रव्यमान रेखा](../../../../translated_images/hi/density3.84ae27da82f31e6b.webp)

✅ इस प्रकार के प्लॉट के लिए उपलब्ध पैरामीटर पढ़ें और प्रयोग करें!

जैविक गण के अनुसार शरीर-द्रव्यमान वितरणों की तुलना करें। `common_norm=False`के साथ, हर समूह के वक्र का क्षेत्रफल 1 होता है, इसलिए आप समूहों के आकार के बजाय उनकी आकृतियों की तुलना करते हैं। हर वक्र के पीछे मौजूद डेटा की मात्रा दिखाने के लिए प्लॉट के साथ गिनती की तालिका भी रखें:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![गण के अनुसार शरीर-द्रव्यमान](../../../../translated_images/hi/density4.e9d6c033f15c500f.webp)

आप दो चर की तुलना भी कर सकते हैं। कर्नेल घनत्व अनुमान (KDE) के लिए पर्याप्त संख्या में अलग-अलग मान वाले अवलोकन चाहिए। सभी प्रजातियों को बिंदुओं के रूप में रखें, लेकिन घनत्व का अनुमान केवल उन समूहों के लिए लगाएँ जिनमें कम-से-कम पाँच अवलोकन हों और जिनका सहप्रसरण एकविमीय न हो (दोनों दिशाओं में भिन्नता)। यह शिक्षण के लिए लगाया गया सुरक्षा नियम सांख्यिकीय विश्वसनीयता की गारंटी नहीं है।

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

![एक-दूसरे पर आरोपित कई घनत्व](../../../../translated_images/hi/multi.56548caa9eae8d0f.webp)

तीन Vulnerable अवलोकन और एक Endangered अवलोकन अविश्वसनीय घनत्व कंटूर के बजाय बिंदुओं के रूप में दिखाई देते हैं। दिखने वाले समूह का अर्थ निकालने से पहले पता करें कि क्या बड़ा नमूना इस निष्कर्ष को समर्थन देगा।

## 🚀 चुनौती

किसी दूसरे क्षेत्र में इस्तेमाल किए गए हिस्टोग्राम के उदाहरण खोजें। कौन-सा माप दिखाया गया है, हर बिन में किसकी गिनती होती है, और बिन की चौड़ाई से प्रस्तुत कहानी पर क्या असर पड़ता है? अधिक जटिल चार्ट अपने-आप अधिक उपयोगी नहीं होता।

## [पाठ-पश्चात प्रश्नोत्तरी](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## समीक्षा और स्व-अध्ययन

इस पाठ में, आपने Matplotlib का उपयोग किया और अधिक परिष्कृत चार्ट दिखाने के लिए Seaborn के साथ काम करना शुरू किया। इस बारे में कुछ शोध करें: `kdeplot` Seaborn में, “एक या अधिक आयामों में सतत प्रायिकता घनत्व वक्र”। इसे समझने के लिए [दस्तावेज़ीकरण](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) पढ़ें।

## असाइनमेंट

[अपने कौशल का उपयोग करें](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->