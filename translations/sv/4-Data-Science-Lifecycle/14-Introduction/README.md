# Introduktion till datavetenskap Lifecycle

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sv/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Introduktion till datavetenskapens livscykel – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

## [Förhandsquiz](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Lärandemål och förkunskaper

Bygg vidare på lektionerna 1–8: skilj mellan beslut om insamling, bearbetning och underhåll;
ställ mätbara frågor till berörda parter och bedöm om en datauppsättning kan användas för att besvara
dem. Uppgiften använder den medföljande taxi-CSV-filen och grundläggande pandas från lektion 7
(eller ett kalkylbladsprogram). Du behöver inget molnkonto.

Vid det här laget har du förmodligen insett att datavetenskap är en process. Den här processen kan delas in i fem steg:

- Insamling
- Bearbetning
- Analys
- Kommunikation
- Underhåll


Den här lektionen fokuserar på tre delar av livscykeln: insamling, bearbetning och underhåll.

![Diagram över datavetenskapens livscykel](../../../../translated_images/sv/data-science-lifecycle.a1e362637503c4fb.webp)
> Foto av [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Insamling

Innan du börjar med uppgiften använder du kursens Python-miljö och öppnar
`notebook.ipynb` med den här lektionskatalogen som arbetskatalog. Inget Azure-
konto behövs: taxiexemplet finns redan i lagringsplatsen.

Livscykelns första steg är mycket viktigt eftersom de följande stegen är beroende av det. Det är i praktiken två steg sammanslagna till ett: att skaffa data och fastställa syftet och de problem som behöver åtgärdas. 
Att fastställa projektets mål kräver en djupare förståelse av problemet eller frågan. Först behöver vi identifiera och engagera dem som behöver få sitt problem löst. Det kan vara berörda parter i ett företag eller projektets finansiärer, som kan hjälpa till att identifiera vem eller vad som gynnas av projektet, samt vad de behöver och varför. Ett väl definierat mål bör vara mätbart och kvantifierbart, så att ett godtagbart resultat kan fastställas. 

Frågor som en datavetare kan ställa:

-	Har man försökt lösa det här problemet tidigare? Vad kom man fram till?
-	Förstår alla inblandade syftet och målet?
-	Finns det oklarheter, och hur kan de minskas?
-	Vilka begränsningar finns?
-	Hur skulle slutresultatet kunna se ut?
-	Hur mycket resurser ((tid, personal och beräkningskapacitet)) finns tillgängliga?

Nästa steg är att identifiera och samla in data och till sist utforska den data som behövs för att uppnå de fastställda målen. I det här insamlingssteget måste datavetare också utvärdera datamängdens storlek och kvalitet. Det kräver viss datautforskning för att bekräfta att den insamlade datan kan bidra till det önskade resultatet.  

Frågor som en datavetare kan ställa om datan:

-	Vilken data finns redan tillgänglig för mig?
-	Vem äger den här datan?
-	Vilka integritetsfrågor finns? 
-	Har jag tillräckligt med data för att lösa problemet?
-	Är datan av tillräcklig kvalitet för det här problemet?
-	Om jag upptäcker ytterligare information i datan, bör vi överväga att ändra eller omdefiniera målen?

## Bearbetning

Livscykelns bearbetningsfas fokuserar på att hitta mönster i datan och på modellering. Vissa tekniker som används under bearbetningsfasen kräver statistiska metoder för att hitta mönstren. Vanligtvis skulle det vara en tidskrävande uppgift för en människa att utföra med en stor datauppsättning, så datorer får göra grovjobbet för att påskynda processen. Det är också i den här fasen som datavetenskap och maskininlärning möts. Som du lärde dig i den första lektionen är maskininlärning processen att bygga modeller för att förstå data. Modeller är en representation av sambandet mellan variabler i datan som hjälper till att förutsäga utfall.

Vanliga tekniker som används i det här steget behandlas i kursplanen ML for Beginners. Följ länkarna om du vill veta mer:

- [Klassificering](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): Organisera data i kategorier för effektivare användning.
- [Klustring](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): Gruppera data i likartade grupper.
- [Regression](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): Fastställa sambanden mellan variabler för att förutsäga eller prognostisera värden.

## Underhåll

I livscykeldiagrammet kanske du lade märke till att underhåll ligger mellan insamling och bearbetning. Underhåll är en pågående process för att hantera, lagra och skydda data under hela projektet och bör beaktas under projektets samtliga faser. 

### Lagra data

Val av hur och var data lagras kan påverka lagringskostnaden och hur snabbt datan går att komma åt. Sådana beslut fattas sannolikt inte av en datavetare ensam, men hen kan behöva välja hur datan ska hanteras utifrån hur den lagras.

Här är några aspekter av moderna datalagringssystem som kan påverka de här valen: 

**Lokalt kontra externt kontra offentligt eller privat moln**

**Lokalt** innebär att data lagras och hanteras på infrastruktur på din organisations plats; **externt** innebär att den lagras någon annanstans. Leverantörer av offentliga molntjänster delar den underliggande infrastrukturen mellan kunder och håller samtidigt deras resurser logiskt åtskilda. Du behöver fortfarande välja lämpliga regioner, åtkomstkontroller, lagringsinställningar och dataskyddsåtgärder; ansvaret försvinner inte när du använder molnet. Ett privat moln används av en enda organisation och kan finnas lokalt eller externt. Du får utforska de här alternativen i [molnlektionerna](../../5-Data-Science-In-Cloud/README.md).

**Data som används sällan kontra ofta**

När du tränar modellerna kan du behöva mer träningsdata. När du är nöjd med modellen kommer mer data att tillkomma som modellen ska användas på. Oavsett vilket ökar kostnaden för att lagra och komma åt data när du samlar på dig mer. Att skilja data som används sällan, så kallad kall data, från data som används ofta, så kallad varm data, kan vara ett billigare lagringsalternativ med hjälp av maskin- eller programvarutjänster. Om kall data behöver hämtas kan det ta lite längre tid än att hämta varm data.

### Hantera data

När du arbetar med data kan du upptäcka att en del av den behöver rensas med hjälp av tekniker som behandlas i lektionen om [databeredning](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) för att skapa korrekta modeller. När ny data tillkommer behöver några av samma metoder användas för att upprätthålla en jämn kvalitet. Vissa projekt använder ett automatiserat verktyg för rensning, aggregering och komprimering innan datan flyttas till sin slutliga plats. Azure Data Factory är ett exempel på ett sådant verktyg.

### Skydda data

Ett av huvudmålen med att skydda data är att säkerställa att de som arbetar med den har kontroll över vad som samlas in och i vilket sammanhang den används. Att hålla data säker innebär att begränsa åtkomsten till dem som behöver den, följa lokala lagar och regler samt upprätthålla etiska standarder, vilket behandlas i [etiklektionen](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Här är några saker som ett team kan göra för att tänka på säkerheten:

- Bekräfta att all data är krypterad
- Informera kunderna om hur deras data används
- Ta bort dataåtkomst för dem som har lämnat projektet 
- Låt endast vissa projektmedlemmar ändra datan


## 🚀 Utmaning

Det finns många versioner av datavetenskapens livscykel. Stegen kan ha olika namn och vara olika många, men processerna som nämns i den här lektionen ingår i dem alla.

Utforska [Team Data Science Process-livscykeln](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) och [den branschöverskridande standardprocessen för datautvinning](https://www.datascience-pm.com/crisp-dm-2/). Ange tre likheter och skillnader mellan de två.

|Team Data Science Process (TDSP)|Branschöverskridande standardprocess för datautvinning (CRISP-DM)|
|--|--|
|![Team Data Science-livscykeln](../../../../translated_images/sv/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Bild från Data Science Process Alliance](../../../../translated_images/sv/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Bild av [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Bild av [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Efterföreläsningsquiz](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Repetition och självstudier

Att tillämpa datavetenskapens livscykel omfattar flera roller och uppgifter, där vissa kan fokusera på särskilda delar av varje steg. Team Data Science Process erbjuder några resurser som förklarar vilka roller och uppgifter en person kan ha i ett projekt.

* [Roller och uppgifter inom Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Utföra datavetenskapliga uppgifter: utforskning, modellering och driftsättning](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Uppgift

[Utvärdera en datauppsättning](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->