# विमानतळांचा डेटा प्रदर्शित करणे

तुम्हाला एक [डेटाबेस](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) यावर तयार केलेला [SQLite](https://sqlite.org/index.html) प्रदान केला आहे. त्यात विमानतळांची माहिती आहे. स्कीमा खाली दर्शविला आहे. वेगवेगळ्या शहरांतील विमानतळांची माहिती प्रदर्शित करण्यासाठी तुम्ही [SQLite विस्तार](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) चा [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) मध्ये वापर कराल.

## सूचना

हा असाइनमेंट सुरू करण्यासाठी तुम्हाला काही पायऱ्या पूर्ण कराव्या लागतील. काही साधने स्थापित करावी लागतील आणि नमुना डेटाबेस डाउनलोड करावा लागेल.

### तुमची प्रणाली सेट अप करा

डेटाबेसशी संवाद साधण्यासाठी तुम्ही Visual Studio Code आणि SQLite विस्तार वापरू शकता.

1. येथे जा [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) आणि Visual Studio Code स्थापित करण्यासाठी दिलेल्या सूचनांचे पालन करा
1. स्थापित करा [SQLite विस्तार](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) Marketplace पृष्ठावरील सूचनांनुसार

### डेटाबेस डाउनलोड करून उघडा

पुढे तुम्ही डेटाबेस डाउनलोड करून उघडाल.

1. डाउनलोड करा [GitHub वरील डेटाबेस फाइल](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) आणि ती एखाद्या निर्देशिकेत जतन करा
1. Visual Studio Code उघडा
1. SQLite विस्तारामध्ये डेटाबेस उघडण्यासाठी हे निवडा **Ctl-Shift-P** (किंवा **Cmd-Shift-P** Mac वर) आणि टाइप करा `SQLite: Open database`
1. निवडा **फाइलमधून डेटाबेस निवडा** आणि तुम्ही आधी डाउनलोड केलेली **airports.db** फाइल उघडा
1. डेटाबेस उघडल्यानंतर (तुम्हाला स्क्रीनवर कोणताही बदल दिसणार नाही), नवीन क्वेरी विंडो तयार करण्यासाठी हे निवडा **Ctl-Shift-P** (किंवा **Cmd-Shift-P** Mac वर) आणि टाइप करा `SQLite: New query`

नवीन क्वेरी विंडो उघडल्यानंतर, डेटाबेसवर SQL स्टेटमेंट चालवण्यासाठी ती वापरता येते. डेटाबेसवर क्वेरी चालवण्यासाठी तुम्ही ही कमांड वापरू शकता **Ctl-Shift-Q** (किंवा **Cmd-Shift-Q** Mac वर) .

> [!NOTE] 
> SQLite विस्ताराविषयी अधिक माहितीसाठी, तुम्ही त्याचे [दस्तऐवजीकरण](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum)

## डेटाबेस स्कीमा

डेटाबेसचा स्कीमा म्हणजे त्याच्या तक्त्यांची रचना आणि मांडणी. या **airports** डेटाबेसमध्ये दोन तक्ते आहेत, `cities`, ज्यामध्ये युनायटेड किंगडम आणि आयर्लंडमधील शहरांची यादी आहे, आणि `airports`, ज्यामध्ये सर्व विमानतळांची यादी आहे. काही शहरांमध्ये एकापेक्षा जास्त विमानतळ असू शकतात, म्हणून माहिती साठवण्यासाठी दोन तक्ते तयार केले आहेत. या सरावात वेगवेगळ्या शहरांची माहिती प्रदर्शित करण्यासाठी तुम्ही जोड (joins) वापराल.

| शहरे           |
| ---------------- |
| id (PK, integer) |
| शहर (text)      |
| देश (text)   |

| विमानतळ                         |
| -------------------------------- |
| id (PK, integer)                 |
| नाव (text)                      |
| कोड (text)                      |
| city_id (यातील id शी FK **Cities**) |

## असाइनमेंट

खालील माहिती परत मिळवण्यासाठी क्वेरी तयार करा:

1. मधील शहरांची सर्व नावे `Cities` तक्ता
1. मधील आयर्लंडमधील सर्व शहरे `Cities` तक्ता
1. शहर आणि देशासह सर्व विमानतळांची नावे
1. युनायटेड किंगडममधील लंडन येथील सर्व विमानतळ

## मूल्यांकन निकष

| उत्कृष्ट | समाधानकारक | सुधारणा आवश्यक |
| --------- | -------- | ----------------- |
| चार कार्यान्वित करता येण्याजोग्या, केवळ-वाचन क्वेरींमधून मागितलेले स्तंभ आणि योग्य पंक्ती मिळतात; जुळणी न झालेले विमानतळ स्पष्ट केले आहेत | किमान तीन क्वेरी कार्य करतात, परंतु जोड किंवा अर्थ लावण्याबाबत स्पष्टीकरण आवश्यक आहे | तीनपेक्षा कमी क्वेरी योग्य आहेत किंवा जुळणारी की नसताना जोड केली आहे |

## संदर्भ क्वेरी आणि तपासण्या

रेपॉझिटरीमध्ये आधीपासूनच `airports.db`आहे; क्लोन केल्यानंतर डाउनलोड करण्याची गरज नाही. SQLite-सक्षम संपादक किंवा Python ची मानक लायब्ररी `sqlite3` वापरून स्थानिक पातळीवर त्यावर क्वेरी चालवता येतात. संख्या जुळवण्यासाठी डेटाबेसमध्ये बदल करू नका.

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

सोबत दिलेल्या आवृत्तीसाठी, पुढील संख्यांची अपेक्षा करा: **170**, **16**, **180** आणि **6** पंक्ती अनुक्रमे. येथे 181 विमानतळ आहेत, परंतु एका विमानतळाचा कोणत्याही शहराशी मेळ बसत नाही; इनर जॉइनमध्ये तो वगळला जातो. तो शोधण्यासाठी `LEFT JOIN` आणि `WHERE cities.id IS NULL`वापरा. की अद्वितीय नसल्यास जोडमुळे पंक्तींची संख्याही वाढू शकते, त्यामुळे तक्त्यांचा आकार समान आहे असे गृहीत धरण्याऐवजी नेहमी की तपासा.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->