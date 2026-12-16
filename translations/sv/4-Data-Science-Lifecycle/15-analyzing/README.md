# Data Science-livscykeln: analysyzing

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sv/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Data Science-livscykeln: analys – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Lärandemål och förkunskaper

Använd kursens Python-miljö och starta anteckningsboken i den här lektionens
katalog. Med utgångspunkt i lektion 7 och lektion 14 sammanfattar, samplar och
frågar du efter data, identifierar inkonsekvenser och förklarar varför mönster inte i sig
fastställer orsakssamband eller representativitet.

Analysfasen i datalivscykeln undersöker om de tillgängliga uppgifterna kan bidra till att besvara en fråga. Den kan visa att det behövs mer eller annan evidens. I det här steget kan man också utvärdera om en modell löser det avsedda problemet. Den här lektionen fokuserar på explorativ dataanalys (EDA): tekniker för att upptäcka egenskaper, samband och begränsningar innan modellering.

 Vi använder ett exempel på en datamängd från [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) för att visa hur detta kan tillämpas med Python och biblioteket Pandas. Datamängden innehåller ett antal vanliga ord som förekommer i e-postmeddelanden, där källorna till meddelandena är anonyma. Använd [anteckningsboken](notebook.ipynb) i den här katalogen för att följa med.

## Explorativ dataanalys

I insamlingsfasen av livscykeln hämtas data in och de aktuella problemen och frågorna fastställs, men hur vet vi att data kan bidra till det önskade resultatet? 
Kom ihåg att en data scientist kan ställa följande frågor när hen hämtar in data:

-   Har jag tillräckligt med data för att lösa problemet?
-   Är datakvaliteten tillräcklig för det här problemet?
-   Om jag upptäcker ytterligare information genom dessa data, bör vi då överväga att ändra eller omdefiniera målen?
Explorativ dataanalys är processen att lära känna data och kan användas för att besvara dessa frågor och identifiera utmaningarna med att arbeta med datamängden. Vi ska titta på några av teknikerna som används för detta.

## Dataprofilering, deskriptiv statistik och Pandas

Hur utvärderar vi om vi har tillräckligt med data för att lösa problemet? Dataprofilering kan sammanfatta och samla in generell information om vår datamängd med hjälp av deskriptiv statistik. Dataprofilering hjälper oss att förstå vad som finns tillgängligt, och deskriptiv statistik hjälper oss att förstå hur mycket som finns tillgängligt. 

I tidigare lektioner använde vi pandas [`describe()` metod](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) för att sammanfatta numeriska kolumner. Den rapporterar antalet icke-saknade värden, minimi- och maximivärden, medelvärden, standardavvikelser och kvantiler. Sammanfattningarna hjälper dig att granska täckning och ovanliga värden, men fastställer inte i sig att data är tillräckliga eller representativa.

## Sampling och frågor mot data

Det kan vara tidskrävande att utforska en stor datamängd i sin helhet. Ett urval är en mindre del som hjälper oss att granska data. Ett större, väl utformat urval kan minska slumpmässig osäkerhet, men storleken i sig kan inte åtgärda urvalsbias. För att generalisera till en population måste man förstå hur observationerna valdes ut. Anteckningsboken använder `random_state=42` så att granskningen av tio rader kan upprepas; detta gör inte den underliggande e-postkällan representativ.
Pandas har [`sample()` en funktion i biblioteket](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) där du kan ange hur många slumpmässiga urval du vill få och använda. 

Allmänna frågor mot data kan hjälpa dig att besvara allmänna frågor och pröva teorier du kan ha. Till skillnad från sampling ger frågor mot data dig möjlighet att styra och fokusera på specifika delar av datan som du har frågor om. 
Metoden [`query()` metod](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) filtrerar **rader** med ett villkor. I anteckningsboken `email_df.query("the < to")` väljer e-postmeddelanden där ”to” förekommer fler gånger än ”the”. Att välja kolumner är en separat åtgärd, till exempel `email_df[["the", "to"]]`.

## Utforska med visualiseringar

Du behöver inte vänta tills data har rensats och analyserats grundligt för att börja skapa visualiseringar. Att ha en visuell representation medan du utforskar kan faktiskt hjälpa dig att identifiera mönster, samband och problem i data. Visualiseringar gör det dessutom möjligt att kommunicera med personer som inte ansvarar för att hantera data och kan ge tillfälle att dela och klargöra ytterligare frågor som inte togs upp under insamlingsfasen. Se [avsnittet om visualiseringar](../../3-Data-Visualization/README.md) om du vill läsa mer om några populära sätt att utforska data visuellt.

## Utforska för att identifiera inkonsekvenser

Alla ämnen i den här lektionen kan hjälpa till att identifiera saknade eller inkonsekventa värden, men Pandas tillhandahåller funktioner för att kontrollera en del av detta. [isna() eller isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) kan användas för att kontrollera om värden saknas. När du utforskar sådana värden i dina data är det viktigt att undersöka varför de blev som de blev från början. Det kan hjälpa dig att avgöra vilka [åtgärder du ska vidta för att lösa dem](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Uppgift

[Utforska för att hitta svar](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->