# విమానాశ్రయ డేటా ప్రదర్శన

మీకు విమానాశ్రయాల గురించి సమాచారం కలిగిన [డేటాబేస్](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) అందించబడింది, ఇది [SQLite](https://sqlite.org/index.html) పై నిర్మించబడింది. స్కీమా క్రింద చూపబడింది. మీరు [Visual Studio Code](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum)లో [SQLite విస్తరణ](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) ఉపయోగించి వివిధ నగరాల విమానాశ్రయాల గురించి సమాచారం ప్రదర్శించవచ్చు.

## సూచనలు

అసైన్‌మెంట్ ప్రారంభించడానికి, మీరు కొన్ని దశలను అనుసరించాలి. మీరు కొంత టూలింగ్ ఇన్‌స్టాల్ చేసి నమూనా డేటాబేస్‌ను డౌన్లోడ్ చేసుకోవాలి.

### మీ సిస్టమ్ సెటప్ చేయండి

మీరు Visual Studio Code మరియు SQLite విస్తరణను ఉపయోగించి డేటాబేస్‌తో ఇంటరాక్ట్ చేయవచ్చు.

1. [code.visualstudio.com](https://code.visualstudio.com?WT.mc_id=academic-77958-bethanycheum) కు వెళ్లి Visual Studio Code ఇన్‌స్టాల్ చేయడానికి సూచనలను అనుసరించండి
1. మార్కెట్‌ప్లేస్ పేజీలో సూచించినట్లుగా [SQLite విస్తరణ](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) ఇన్‌స్టాల్ చేయండి

### డేటాబేస్ డౌన్లోడ్ చేసి తెరవండి

తర్వాత మీరు డేటాబేస్‌ను డౌన్లోడ్ చేసి తెరవాలి.

1. [GitHub నుండి డేటాబేస్ ఫైల్ డౌన్లోడ్ చేయండి](https://raw.githubusercontent.com/Microsoft/Data-Science-For-Beginners/main/2-Working-With-Data/05-relational-databases/airports.db) మరియు దాన్ని ఒక డైరెక్టరీలో సేవ్ చేయండి
1. Visual Studio Code తెరవండి
1. **Ctl-Shift-P** (లేదా Mac లో **Cmd-Shift-P**) నొక్కి `SQLite: Open database` టైప్ చేసి SQLite విస్తరణలో డేటాబేస్ తెరవండి
1. **Choose database from file** ఎంచుకుని మీరు ముందుగా డౌన్లోడ్ చేసిన **airports.db** ఫైల్‌ను తెరవండి
1. డేటాబేస్ తెరవబడిన తర్వాత (స్క్రీన్‌లో అప్‌డేట్ కనిపించదు), కొత్త క్వెరీ విండో సృష్టించడానికి **Ctl-Shift-P** (లేదా Mac లో **Cmd-Shift-P**) నొక్కి `SQLite: New query` టైప్ చేయండి

ఒకసారి తెరవబడిన తర్వాత, కొత్త క్వెరీ విండోను డేటాబేస్‌పై SQL స్టేట్మెంట్లు నడపడానికి ఉపయోగించవచ్చు. డేటాబేస్‌పై క్వెరీలు నడపడానికి **Ctl-Shift-Q** (లేదా Mac లో **Cmd-Shift-Q**) ఆదేశాన్ని ఉపయోగించవచ్చు.

> [!NOTE]  
> SQLite విస్తరణ గురించి మరింత సమాచారం కోసం, మీరు [డాక్యుమెంటేషన్](https://marketplace.visualstudio.com/items?itemName=alexcvzz.vscode-sqlite&WT.mc_id=academic-77958-bethanycheum) ను చూడవచ్చు

## డేటాబేస్ స్కీమా

డేటాబేస్ స్కీమా అనేది దాని పట్టిక రూపకల్పన మరియు నిర్మాణం. **airports** డేటాబేస్‌లో రెండు పట్టికలు ఉన్నాయి, `cities`, ఇది యునైటెడ్ కింగ్‌డమ్ మరియు ఐర్లాండ్‌లోని నగరాల జాబితాను కలిగి ఉంది, మరియు `airports`, ఇది అన్ని విమానాశ్రయాల జాబితాను కలిగి ఉంది. కొన్ని నగరాలకు బహుళ విమానాశ్రయాలు ఉండవచ్చు కాబట్టి, సమాచారం నిల్వ చేయడానికి రెండు పట్టికలు సృష్టించబడ్డాయి. ఈ వ్యాయామంలో మీరు వివిధ నగరాల సమాచారం ప్రదర్శించడానికి జాయిన్లను ఉపయోగిస్తారు.

| Cities           |
| ---------------- |
| id (PK, integer) |
| city (text)      |
| country (text)   |

| Airports                         |
| -------------------------------- |
| id (PK, integer)                 |
| name (text)                      |
| code (text)                      |
| city_id (FK to id in **Cities**) |

## అసైన్‌మెంట్

క్రింది సమాచారాన్ని తిరిగి ఇవ్వడానికి క్వెరీలు సృష్టించండి:

1. `Cities` పట్టికలోని అన్ని నగరాల పేర్లు
1. `Cities` పట్టికలోని ఐర్లాండ్‌లోని అన్ని నగరాలు
1. వారి నగరం మరియు దేశంతో కూడిన అన్ని విమానాశ్రయాల పేర్లు
1. లండన్, యునైటెడ్ కింగ్‌డమ్‌లోని అన్ని విమానాశ్రయాలు

## రూబ్రిక్

| ఆదర్శప్రాయమైన | తగినంత | మెరుగుదల అవసరం |
| --------- | -------- | ----------------- |
| అమలు చేయగల, చదవడానికి మాత్రమే పరిమితమైన నాలుగు క్వెరీలు కోరిన కాలమ్‌లు, సరైన వరుసలను అందిస్తాయి; సరిపోలని విమానాశ్రయాలను వివరిస్తాయి | కనీసం మూడు క్వెరీలు పనిచేస్తాయి, కానీ జాయిన్‌లు లేదా వాటి అర్థాన్ని స్పష్టం చేయాలి | మూడు కంటే తక్కువ క్వెరీలు సరైనవి, లేదా సరిపోలే కీ లేకుండా జాయిన్ చేయబడింది |

## రిఫరెన్స్ ప్రశ్నలు మరియు తనిఖీలు

రిపోజిటరీ ఇప్పటికే కలిగి ఉంది `airports.db`; క్లోన్ చేసిన తర్వాత డౌన్‌లోడ్ చేయాల్సిన అవసరం లేదు. SQLiteకు మద్దతు ఉన్న ఎడిటర్ లేదా Python యొక్క ప్రామాణిక లైబ్రరీ `sqlite3` దాన్ని స్థానికంగా క్వెరీ చేయగలదు. గణనలు సరిపోలేలా చేయడానికి డేటాబేస్‌ను సవరించవద్దు.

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

బండిల్ చేసిన వెర్షన్‌లో, ఈ సంఖ్యలను ఆశించండి **170**, **16**, **180** మరియు **6** వరుసలు, వరుసగా. 181 విమానాశ్రయాలు ఉన్నాయి, కానీ ఒకదానికి సరిపోలే నగరం లేదు; ఇన్నర్ జాయిన్ దాన్ని మినహాయిస్తుంది. దాన్ని ఒక `LEFT JOIN` మరియు `WHERE cities.id IS NULL`. కీల విలువలు ప్రత్యేకమైనవి కాకపోతే జాయిన్ వరుసల సంఖ్యను కూడా పెంచవచ్చు, కాబట్టి పట్టికల పరిమాణాలు సమానంగా ఉంటాయని అనుకోకుండా కీలను ఎల్లప్పుడూ పరిశీలించండి.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->