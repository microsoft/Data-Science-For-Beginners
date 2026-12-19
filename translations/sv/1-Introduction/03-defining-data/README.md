# Definiera Data

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sv/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Definiera Data - _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

Data består av fakta, observationer och mätningar som används för att undersöka frågor och stödja välgrundade beslut. En **datapunkt** är en enskild observation eller ett värde i en **datamängd**, en samling relaterade data. Datamängder har olika format och strukturer beroende på källa och syfte. Exempelvis kan månadsinkomster finnas i ett kalkylblad, medan en smartklocka kan registrera pulsmätningar i JavaScript Object Notation (**JSON**), ett textformat för namngivna värden och nästlade objekt. En datamängd kan innehålla flera typer av data.

Denna lektion fokuserar på att identifiera och klassificera data efter dess egenskaper och dess källor.

## Lärandemål och förkunskaper

Efter introduktionslektionerna kommer du att klassificera representationer, skilja mellan kvantiteter och kategorikoder samt förklara primärdata kontra sekundärdata ur en forskares perspektiv. Ingen programmering krävs. Öva på att motivera en klassificering i stället för att memorera filändelser.

## [Förföreläsningsquiz](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Hur data beskrivs

### Rå Data

Rådata är data som bevaras i den form den samlades in, innan de omvandlingar som används för en analys. Den kan redan ha en struktur: en sensors ursprungliga CSV-export är fortfarande rådata. Granska källformatet, måttenheterna och saknade värden innan du ändrar den, och bevara en originalkopia. Strukturerade, semistrukturerade och ostrukturerade beskriver organisering, inte huruvida data har analyserats.

### Kvantitativ Data

Kvantitativ data är numeriska observationer inom en dataset och kan vanligen analyseras, mätas och användas matematiskt. Några exempel på kvantitativ data är: ett lands befolkning, en persons längd eller ett företags kvartalsintäkter. Med ytterligare analys kan kvantitativ data användas för att upptäcka säsongstrender av Air Quality Index (AQI) eller uppskatta sannolikheten för rusningstrafik en typisk arbetsdag.

### Kvalitativ Data

Kvalitativa data beskriver kategorier eller egenskaper snarare än mängder. Kategorier kan registreras objektivt (en bilmodell) eller subjektivt (en persons åsikt). Ett telefonnummer är en identifierare, inte en kvantitet: att beräkna medelvärdet av telefonnummer har ingen användbar betydelse. Lagra identifierare som strängar för att bevara inledande nollor och internationella prefix. Tidsstämplar är temporala data: skillnader mellan tidsstämplar kan mäta tidslängder. Fritextkommentarer är kvalitativt innehåll, men inte nödvändigtvis en fast uppsättning kategorier.

### Strukturerad Data

Strukturerade data följer ett definierat schema, vanligtvis med rader och kolumner. Varje kolumn har en namngiven betydelse och en förväntad typ. Valideringsregler hjälper till att säkerställa användbara värden: ett telefonnummerfält kan kräva ett internationellt prefix och ett lämpligt antal siffror, samtidigt som värdet lagras som text för att bevara `+` och inledande nollor. En regel bör passa syftet och personerna som representeras, snarare än att utgå från att alla länders format är likadana.

En fördel med strukturerad data är att den kan organiseras så att den kan relateras till annan strukturerad data. Men eftersom datan är utformad för att organiseras på ett specifikt sätt kan det ta mycket ansträngning att ändra dess övergripande struktur. Till exempel, att lägga till en e-postkolumn till kundkalkylbladet som inte får vara tom betyder att du måste komma på hur du lägger till dessa värden till de befintliga kundraderna i datasetet. 

Exempel på strukturerade data: ett kalkylblad med konsekvent tabellstruktur, en relationstabell eller exporterade banktransaktioner med ett fast schema. Ett telefonnummer är ett fältvärde, inte en datastruktur; ett skannat kontoutdrag är en bild snarare än en tabell tills innehållet har extraherats.

### Ostrukturerad Data

Ostrukturerat innehåll passar inte direkt in i en fast tabell med fält. Exempel är texten i en kundkommentar, en ljudinspelning eller ett fotografi. Dessa filer har fortfarande tekniska format och kodningsregler; ”ostrukturerat” betyder inte ”utan någon struktur”.

För att analysera det här innehållet som en tabell kan du först extrahera egenskaper som antal ord eller bildmått. Bevara originalinnehållet och dokumentera hur dessa egenskaper härleddes. En sensorpost med namngivna fält för temperatur och tryck är vanligtvis strukturerad eller semistrukturerad, även om vissa värden saknas eller är ogiltiga.

Exempel på ostrukturerad data: textfiler, textmeddelanden, videofiler

### Semi-strukturerad

Semi-strukturerad data har egenskaper som gör den till en kombination av strukturerad och ostrukturerad data. Den följer vanligtvis inte ett format med rader och kolumner men är organiserad på ett sätt som anses strukturerat och kan följa ett fast format eller en uppsättning regler. Strukturen varierar mellan källor, från en väl definierad hierarki till något mer flexibelt som tillåter enkel integration av ny information. Metadata är indikatorer som hjälper till att avgöra hur data är organiserad och lagrad och har olika namn beroende på typen av data. Några vanliga namn för metadata är taggar, element, enheter och attribut. Till exempel, ett typiskt e-postmeddelande har en ämnesrad, innehåll och en uppsättning mottagare och kan organiseras efter vem eller när det skickades. 

Exempel på semistrukturerade data: HTML och nästlad JavaScript Object Notation (JSON). En CSV-fil med konsekventa kolumner är normalt strukturerade tabelldata; ett JSON-dokument kan också följa ett strikt schema. Klassificera den faktiska representationen och fälten, inte bara filnamnstillägget. En och samma datamängd kan innehålla kvantitativa mängder, kategoriska identifierare och ostrukturerade kommentarer tillsammans.

## Datakällor 

En datakälla är där data genererades eller hämtades. **Primärdata** samlas in direkt för forskarens aktuella studie; **sekundärdata** samlades in tidigare eller av någon annan och återanvänds. Skillnaden beror på vem som ställer frågan och varför data samlades in, inte på om de kom via ett API eller en fil. Observationer av regnskog kan vara primärdata för fältforskargruppen och sekundärdata för en annan grupp som återanvänder dem.

Databaser är en vanlig källa och förlitar sig på ett databashanteringssystem för att vara värd för och underhålla datan där användare använder kommandon kallade frågor för att utforska datan. Filer som datakällor kan vara ljud-, bild- och videofiler samt kalkylblad som Excel. Internetsidor är en vanlig plats för värd för data, där databaser såväl som filer kan hittas. Programmeringsgränssnitt, även kallade API:er, tillåter programmerare att skapa sätt att dela data med externa användare via internet, medan processen webbskrapning extraherar data från en webbsida. [Lektionerna i Arbete med Data](../../../../../../../../../2-Working-With-Data) fokuserar på hur man använder olika datakällor. 

## Sammanfattning

I denna lektion har vi lärt oss:

- Vad data är
- Hur data beskrivs
- Hur data klassificeras och kategoriseras
- Var data kan hittas

## 🚀 Utmaning

Använd Kaggles [sökverktyg för dataset](https://www.kaggle.com/datasets) för att hitta 3–5 dataset. Kontrollera licensen och åtkomstkraven för varje dataset och klassificera sedan dess faktiska innehåll:

- Vilka fält är kvantitativa, kvalitativa eller tidsmässiga? En datamängd kan innehålla alla tre.
- Är data strukturerade, ostrukturerade eller semistrukturerade?

## [Efterföreläsningsquiz](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Granskning & Självstudier

- Denna Microsoft Learn-enhet, med titeln [Identify data formats](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) har en detaljerad översikt av strukturerad, semi-strukturerad och ostrukturerad data.

## Uppgift

[Klassificering av Dataset](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->