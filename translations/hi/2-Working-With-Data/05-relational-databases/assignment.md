# हवाई अड्डों का डेटा प्रदर्शित करना

आपको एक [डेटाबेस](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) पर आधारित [SQLite](https://sqlite.org/index.html) प्रदान किया गया है, जिसमें हवाई अड्डों की जानकारी है। स्कीमा नीचे दिखाया गया है। आप विभिन्न शहरों के हवाई अड्डों की जानकारी प्रदर्शित करने के लिए [SQLite एक्सटेंशन](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) का [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) में उपयोग करेंगे।

## निर्देश

असाइनमेंट शुरू करने के लिए, आपको कुछ चरण पूरे करने होंगे। आपको कुछ टूल इंस्टॉल करने होंगे और नमूना डेटाबेस डाउनलोड करना होगा।

### अपना सिस्टम सेट अप करें

डेटाबेस के साथ काम करने के लिए आप Visual Studio Code और SQLite एक्सटेंशन का उपयोग कर सकते हैं।

1. इस पर जाएँ [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) और Visual Studio Code इंस्टॉल करने के लिए दिए गए निर्देशों का पालन करें
1. इंस्टॉल करें [SQLite एक्सटेंशन](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) Marketplace पेज पर दिए निर्देशों के अनुसार एक्सटेंशन

### डेटाबेस डाउनलोड करें और खोलें

इसके बाद आप डेटाबेस डाउनलोड करके खोलेंगे।

1. डाउनलोड करें [GitHub से डेटाबेस फ़ाइल](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) और इसे किसी डायरेक्टरी में सहेजें
1. Visual Studio Code खोलें
1. SQLite एक्सटेंशन में डेटाबेस खोलने के लिए चुनें **Ctl-Shift-P** (या **Cmd-Shift-P** Mac पर) और टाइप करें `SQLite: Open database`
1. चुनें **फ़ाइल से डेटाबेस चुनें** और उस **airports.db** फ़ाइल को खोलें जिसे आपने पहले डाउनलोड किया था
1. डेटाबेस खोलने के बाद (आपको स्क्रीन पर कोई बदलाव दिखाई नहीं देगा), नया क्वेरी विंडो बनाने के लिए चुनें **Ctl-Shift-P** (या **Cmd-Shift-P** Mac पर) और टाइप करें `SQLite: New query`

खुलने के बाद, नए क्वेरी विंडो का उपयोग डेटाबेस पर SQL स्टेटमेंट चलाने के लिए किया जा सकता है। डेटाबेस पर क्वेरी चलाने के लिए आप कमांड **Ctl-Shift-Q** (या **Cmd-Shift-Q** Mac पर) का उपयोग कर सकते हैं।

> [!NOTE] 
> SQLite एक्सटेंशन के बारे में अधिक जानकारी के लिए, आप इसका [दस्तावेज़ीकरण](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## डेटाबेस स्कीमा

डेटाबेस का स्कीमा उसकी तालिकाओं का डिज़ाइन और संरचना होता है। **airports** डेटाबेस में दो तालिकाएँ हैं, `cities`, जिसमें यूनाइटेड किंगडम और आयरलैंड के शहरों की सूची है, और `airports`, जिसमें सभी हवाई अड्डों की सूची है। चूँकि कुछ शहरों में एक से अधिक हवाई अड्डे हो सकते हैं, इसलिए जानकारी संग्रहीत करने के लिए दो तालिकाएँ बनाई गईं। इस अभ्यास में आप विभिन्न शहरों की जानकारी प्रदर्शित करने के लिए joins का उपयोग करेंगे।

| शहर           |
| ---------------- |
| id (PK, integer) |
| city (text)      |
| country (text)   |

| हवाई अड्डे                         |
| -------------------------------- |
| id (PK, integer)                 |
| name (text)                      |
| code (text)                      |
| city_id (में id का FK **शहर**) |

## असाइनमेंट

निम्नलिखित जानकारी लौटाने वाली क्वेरी बनाएँ:

1. तालिका में शहरों के सभी नाम `Cities` तालिका
1. तालिका में आयरलैंड के सभी शहर `Cities` तालिका
1. सभी हवाई अड्डों के नाम, उनके शहर और देश सहित
1. यूनाइटेड किंगडम के लंदन में स्थित सभी हवाई अड्डे

## मूल्यांकन मानदंड

| उत्कृष्ट | पर्याप्त | सुधार की आवश्यकता |
| --------- | -------- | ----------------- |
| चार निष्पादन योग्य, केवल-पढ़ने वाली क्वेरी अनुरोधित कॉलम और सही पंक्तियाँ लौटाती हैं; बिना मिलान वाले हवाई अड्डों की व्याख्या करती हैं | कम से कम तीन क्वेरी काम करती हैं, लेकिन joins या उनकी व्याख्या को स्पष्ट करने की आवश्यकता है | तीन से कम सही क्वेरी या मेल खाने वाली कुंजी के बिना join |

## संदर्भ क्वेरी और जाँच

रिपॉज़िटरी में पहले से ही `airports.db`शामिल है; क्लोन करने के बाद डाउनलोड करने की आवश्यकता नहीं है। SQLite-सक्षम एडिटर या Python की मानक लाइब्रेरी `sqlite3` का उपयोग करके इसे स्थानीय रूप से क्वेरी किया जा सकता है। गणनाओं को मिलाने के लिए डेटाबेस में बदलाव न करें।

```sql
SELECT city FROM cities ORDER BY city;
SELECT city FROM cities WHERE country = 'Ireland' ORDER BY city;
SELECT airports.name, cities.city, cities.country
FROM airports INNER JOIN cities ON airports.city_id = cities.id
ORDER BY airports.name;
SELECT airports.name, airports.code
FROM airports INNER JOIN cities ON airports.city_id = cities.id
WHERE cities.city = 'London' AND cities.country = 'United Kingdom'
ORDER BY airports.name;
```

शामिल संस्करण के लिए, अपेक्षा करें **170**, **16**, **180** और **6** पंक्तियाँ, क्रमशः। 181 हवाई अड्डे हैं, लेकिन उनमें से एक का कोई मेल खाता शहर नहीं है; inner join उसे बाहर कर देता है। इसे खोजने के लिए `LEFT JOIN` और `WHERE cities.id IS NULL`का उपयोग करें। जब कुंजियाँ अद्वितीय न हों, तो join से पंक्तियों की संख्या भी बढ़ सकती है; इसलिए तालिकाओं के आकार को समान मानने के बजाय हमेशा कुंजियों की जाँच करें।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->