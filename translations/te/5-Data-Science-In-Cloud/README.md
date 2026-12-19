# క్లౌడ్‌లో డేటా సైన్స్

![cloud-picture](../../../translated_images/te/cloud-picture.f5526de3c6c6387b.webp)

> ఫోటో [Jelleke Vanooteghem](https://unsplash.com/@ilumire) నుండి [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

డేటా లేదా శిక్షణ పనిభారాలు ల్యాప్‌టాప్ సామర్థ్యాన్ని మించినప్పుడు, క్లౌడ్ వనరులు సహాయపడగలవు.
ఈ మూడు పాఠాలు క్లౌడ్‌ను పరిచయం చేసి, ఆపై సాంప్రదాయ పట్టికల
వర్గీకరణను Azure Machine Learning Studio మరియు మద్దతు ఉన్న Python SDK
v2 (`azure-ai-ml`). చారిత్రక గుండె వైఫల్య డేటాసెట్‌లో నమోదు చేయబడిన విషయం **ఫాలో-అప్ సమయంలో మరణం
గుండె వైఫల్యంతో బాధపడుతున్న రోగులలో**, గుండెపోటులు లేదా ప్రారంభం కాదు
గుండె వైఫల్యం. ఇది విద్యాపరమైన ఉదాహరణ మాత్రమే; వైద్య నిర్ణయ సాధనం కాదు.

రెండు మార్గాలూ ఒక డేటా/స్కీమా ఒప్పందాన్ని మరియు ఐచ్ఛికంగా నిర్వహిత HTTPS అమలును పంచుకుంటాయి.
స్థానిక సన్నద్ధతకు, SDK ఆబ్జెక్ట్ తనిఖీలకు Azure ఖాతా అవసరం లేదు. ప్రత్యక్ష శిక్షణ
మరియు అమలుకు స్పష్టమైన వర్క్‌స్పేస్, అనుమతులు, కోటా, బడ్జెట్
ఆమోదం అవసరం; అవి **లేదు** ఆఫ్‌లైన్ తనిఖీల ద్వారా ధృవీకరించబడ్డాయి.

![project-schema](../../../translated_images/te/project-schema.420e56d495624541.webp)

## విషయాలు

1. [డేటా సైన్స్ కోసం క్లౌడ్ ఎందుకు ఉపయోగించాలి?](17-Introduction/README.md)
2. [క్లౌడ్‌లో డేటా సైన్స్: "లో కోడ్/నో కోడ్" విధానం](18-Low-Code/README.md)
3. [క్లౌడ్‌లో డేటా సైన్స్: "Azure ML SDK" విధానం](19-Azure/README.md)

## ఐచ్ఛిక అదనపు అభ్యాసం

Microsoft యొక్క [ప్రారంభకుల కోసం జనరేటివ్ AI](https://github.com/microsoft/generative-ai-for-beginners)
జనరేటివ్ AI అప్లికేషన్‌లను నిర్మించడాన్ని ఇది పరిశీలిస్తుంది. ఇది ఒక ప్రత్యేకమైన, ఐచ్ఛిక అభ్యాస
మార్గం—ఈ మాడ్యూల్‌లోని సాంప్రదాయ పట్టిక MLకు ముందస్తు అవసరం లేదా ప్రత్యామ్నాయం కాదు
Azure Machine Learning Studio మరియు SDK v2తో.

## క్రెడిట్‌లు

ఈ పాఠాలు ☁️ మరియు 💕 తో [Maud Levy](https://twitter.com/maudstweets) మరియు [Tiffany Souterre](https://twitter.com/TiffanySouterre) రచించారు

క్లౌడ్ ఉదాహరణలు ఉపయోగించేది [UCI Heart failure clinical records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
దీని కింద లైసెన్స్ పొందినది [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
పాఠం 19, రెండు క్లౌడ్
పాఠాలు ఉపయోగించే ఖచ్చితమైన మూల ఫైల్ మరియు చెక్సమ్‌ను గుర్తిస్తుంది. డేటాసెట్‌కు ఒక [Larxel పంచుకున్న Kaggle మిర్రర్](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
పరిశీలించిన మూలానికి బదులుగా మిర్రర్‌లోని బైట్‌లను మౌనంగా ఉపయోగించవద్దు.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->