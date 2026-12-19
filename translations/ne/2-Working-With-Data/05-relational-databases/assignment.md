# विमानस्थलसम्बन्धी डेटा देखाउँदै

तपाईंलाई एउटा [डेटाबेस](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) मा निर्मित [SQLite](https://sqlite.org/index.html) प्रदान गरिएको छ, जसमा विमानस्थलसम्बन्धी जानकारी छ। यसको स्किमा तल देखाइएको छ। विभिन्न सहरका विमानस्थलसम्बन्धी जानकारी देखाउन तपाईं [SQLite एक्स्टेन्सन](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) लाई [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) मा प्रयोग गर्नुहुनेछ।

## निर्देशनहरू

यो असाइनमेन्ट सुरु गर्न तपाईंले केही चरणहरू पूरा गर्नुपर्नेछ। केही उपकरणहरू इन्स्टल गर्नुपर्नेछ र नमुना डेटाबेस डाउनलोड गर्नुपर्नेछ।

### आफ्नो प्रणाली सेटअप गर्नुहोस्

डेटाबेससँग काम गर्न तपाईं Visual Studio Code र SQLite एक्स्टेन्सन प्रयोग गर्न सक्नुहुन्छ।

1. यहाँ जानुहोस् [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) र Visual Studio Code इन्स्टल गर्न दिइएका निर्देशनहरू पालना गर्नुहोस्
1. इन्स्टल गर्नुहोस् [SQLite एक्स्टेन्सन](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) र Marketplace पृष्ठमा दिइएका निर्देशनहरू पालना गर्नुहोस्

### डेटाबेस डाउनलोड गरेर खोल्नुहोस्

अब तपाईं डेटाबेस डाउनलोड गरेर खोल्नुहुनेछ।

1. डाउनलोड गर्नुहोस् [GitHub बाट डेटाबेस फाइल](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) र यसलाई कुनै निर्देशिकामा सुरक्षित गर्नुहोस्
1. Visual Studio Code खोल्नुहोस्
1. SQLite एक्स्टेन्सनमा डेटाबेस खोल्न **Ctl-Shift-P** (वा **Cmd-Shift-P** Mac मा) चयन गरेर टाइप गर्नुहोस् `SQLite: Open database`
1. छान्नुहोस् **फाइलबाट डेटाबेस छान्नुहोस्** र तपाईंले पहिले डाउनलोड गर्नुभएको **airports.db** फाइल खोल्नुहोस्
1. डेटाबेस खोलेपछि (स्क्रिनमा कुनै परिवर्तन देख्नुहुने छैन), नयाँ क्वेरी विन्डो बनाउन चयन गर्नुहोस् **Ctl-Shift-P** (वा **Cmd-Shift-P** Mac मा) र टाइप गर्नुहोस् `SQLite: New query`

खोलेपछि, नयाँ क्वेरी विन्डो डेटाबेसमा SQL कथनहरू चलाउन प्रयोग गर्न सकिन्छ। डेटाबेसमा क्वेरी चलाउन तपाईं यो आदेश प्रयोग गर्न सक्नुहुन्छ **Ctl-Shift-Q** (वा **Cmd-Shift-Q** Mac मा) .

> [!NOTE] 
> SQLite एक्स्टेन्सनबारे थप जानकारीका लागि, तपाईं यसको [दस्तावेज](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## डेटाबेस स्किमा

डेटाबेसको स्किमा भनेको यसको तालिकाको डिजाइन र संरचना हो। **airports** डेटाबेसमा दुईवटा तालिका छन्, `cities`, जसमा युनाइटेड किङ्डम र आयरल्यान्डका सहरहरूको सूची छ, र `airports`, जसमा सबै विमानस्थलहरूको सूची छ। केही सहरमा एकभन्दा बढी विमानस्थल हुन सक्ने भएकाले जानकारी भण्डारण गर्न दुईवटा तालिका बनाइएका छन्। यो अभ्यासमा तपाईं विभिन्न सहरहरूको जानकारी देखाउन जोड (join) प्रयोग गर्नुहुनेछ।

| सहरहरू           |
| ---------------- |
| id (PK, integer) |
| city (text)      |
| country (text)   |

| विमानस्थलहरू                         |
| -------------------------------- |
| id (PK, integer)                 |
| name (text)                      |
| code (text)                      |
| city_id (को FK **Cities**) |

## असाइनमेन्ट

निम्न जानकारी फर्काउने क्वेरीहरू बनाउनुहोस्:

1. तालिकाका सबै सहरका नामहरू `Cities` तालिकामा
1. तालिकामा रहेका आयरल्यान्डका सबै सहरहरू `Cities` तालिकामा
1. सहर र देशसहित सबै विमानस्थलका नामहरू
1. युनाइटेड किङ्डमको लन्डनका सबै विमानस्थलहरू

## मूल्याङ्कन मापदण्ड

| उत्कृष्ट | पर्याप्त | सुधार आवश्यक |
| --------- | -------- | ----------------- |
| चारवटा चलाउन मिल्ने, पढ्ने-मात्र क्वेरीले अनुरोध गरिएका स्तम्भ र सही पङ्क्तिहरू फर्काउँछन्; मेल नखाने विमानस्थलहरूबारे व्याख्या गर्छन् | कम्तीमा तीनवटा क्वेरीले काम गर्छन्, तर जोड वा व्याख्याबारे थप स्पष्टता आवश्यक छ | तीनभन्दा कम क्वेरी सही छन् वा मिल्ने कुञ्जीबिनाको जोड गरिएको छ |

## सन्दर्भ क्वेरीहरू र जाँचहरू

रिपोजिटरीमा पहिले नै `airports.db`समावेश छ; क्लोन गरेपछि डाउनलोड गर्न आवश्यक छैन। SQLite चलाउन सक्ने सम्पादक वा Python को मानक लाइब्रेरीको `sqlite3` प्रयोग गरेर यसलाई स्थानीय रूपमा क्वेरी गर्न सकिन्छ। संख्या मिलाउन डेटाबेस सम्पादन नगर्नुहोस्।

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

सँगै दिइएको संस्करणका लागि, अपेक्षा गर्नुहोस् **170**, **16**, **180** र **6** पङ्क्तिहरू क्रमशः। त्यहाँ 181 वटा विमानस्थल छन्, तर एउटाको पनि मिल्ने सहर छैन; इनर जोइनले त्यसलाई हटाउँछ। यसलाई खोज्न `LEFT JOIN` र `WHERE cities.id IS NULL`प्रयोग गर्नुहोस्। कुञ्जीहरू अद्वितीय नभए जोडले पङ्क्तिहरूको सङ्ख्या पनि बढाउन सक्छ, त्यसैले तालिकाको आकार समान हुन्छ भनेर मान्नुको सट्टा सधैँ कुञ्जीहरू जाँच्नुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->