# Introduktion till datavetenskap i the Cloud

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sv/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Datavetenskap i molnet: Introduktion – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |


I den här lektionen får du lära dig molnets grundprinciper. Sedan går vi igenom varför det kan vara intressant att använda molntjänster för att köra dina datavetenskapsprojekt och tittar på några exempel på datavetenskapsprojekt som körs i molnet. 


## [Förkunskapstest](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Vad är molnet?

Molnet, eller molnbaserad databehandling, innebär att ett brett utbud av databehandlingstjänster tillhandahålls via internet från en infrastruktur, mot betalning efter användning. Tjänsterna omfattar bland annat lagring, databaser, nätverk, programvara, analys och intelligenta tjänster. 

Vi brukar skilja mellan offentliga, privata och hybrida moln enligt följande: 

* Offentligt moln: ett offentligt moln ägs och drivs av en tredjepartsleverantör av molntjänster, som tillhandahåller sina beräkningsresurser till allmänheten via internet. 
* Privat moln: avser molnbaserade beräkningsresurser som används uteslutande av ett enda företag eller en organisation, med tjänster och infrastruktur som underhålls i ett privat nätverk. 
* Hybridmoln: kopplar samman privat molninfrastruktur eller lokal infrastruktur med offentliga molntjänster, så att organisationer kan välja var olika arbetsbelastningar och data ska hanteras.

De flesta molnbaserade databehandlingstjänster delas in i tre kategorier: infrastruktur som tjänst (IaaS), plattform som tjänst (PaaS) och programvara som tjänst (SaaS).

* Infrastruktur som tjänst (IaaS): användare hyr en IT-infrastruktur, till exempel servrar och virtuella maskiner (VM), lagring, nätverk och operativsystem 
* Plattform som tjänst (PaaS): användare hyr en miljö för att utveckla, testa, leverera och hantera programvaruapplikationer. Användarna behöver inte bekymra sig om att konfigurera eller hantera den underliggande infrastrukturen av servrar, lagring, nätverk och databaser som behövs för utvecklingen. 
* Programvara som tjänst (SaaS): användare får tillgång till programvaruapplikationer via internet, på begäran och vanligtvis genom en prenumeration. Användarna behöver inte bekymra sig om att vara värd för och hantera programvaruapplikationen, den underliggande infrastrukturen eller underhållet, till exempel programvaruuppdateringar och säkerhetskorrigeringar. 

Några av de största molnleverantörerna är Amazon Web Services, Google Cloud Platform och Microsoft Azure.

Ansvaret delas: även när en leverantör hanterar servrar och programvaru
uppdateringar behöver du fortfarande hantera lämpliga dataåtkomstbehörigheter, åtkomstkontroller,
konfiguration och beslut om datalagring. Betalning efter användning innebär inte ett kostnadstak.
Lagring och en etablerad inferensslutpunkt kan fortsätta att medföra kostnader även när inget tränings
jobb körs.

## Varför välja molnet för datavetenskap? 

Utvecklare och IT-experter väljer att arbeta med molnet av många anledningar, bland annat följande:

* Innovation: du kan ge dina applikationer kraft genom att direkt integrera innovativa tjänster från molnleverantörer i dem.
* Flexibilitet: du betalar bara för de tjänster du behöver och kan välja bland ett stort utbud av tjänster. Vanligtvis betalar du efter användning och anpassar tjänsterna efter dina föränderliga behov. 
* Budget: du behöver inte göra några initiala investeringar i hårdvara och programvara eller konfigurera och driva datacenter på plats. Du kan helt enkelt betala för det du använder. 
* Skalbarhet: dina resurser kan skalas efter projektets behov. Det innebär att dina applikationer kan använda mer eller mindre beräkningskraft, lagring och bandbredd genom att anpassas till yttre faktorer när som helst. 
* Produktivitet: du kan fokusera på din verksamhet i stället för att lägga tid på uppgifter som någon annan kan hantera, till exempel att sköta datacenter. 
* Tillförlitlighet: molnbaserad databehandling erbjuder flera sätt att säkerhetskopiera dina data kontinuerligt, och du kan konfigurera haveriberedskapsplaner för att hålla verksamheten och tjänsterna igång även i kristider.
* Säkerhet: du kan dra nytta av policyer, tekniker och kontroller som stärker säkerheten i ditt projekt. 

 Det här är några av de vanligaste anledningarna till att människor väljer att använda molntjänster. Nu när vi bättre förstår vad molnet är och vilka dess främsta fördelar är ska vi titta närmare på datavetarnas och datautvecklarnas arbetsuppgifter och på hur molnet kan hjälpa dem med flera av de utmaningar de kan ställas inför: 

* Lagra stora mängder data: i stället för att köpa, hantera och skydda stora servrar kan du lagra dina data direkt i molnet med lösningar som Azure Cosmos DB, Azure SQL Database och Azure Data Lake Storage.
* Utföra dataintegrering: dataintegrering är en viktig del av datavetenskapen som gör det möjligt att gå från datainsamling till att vidta åtgärder. Med dataintegreringstjänster i molnet kan du samla in, omvandla och integrera data från olika källor i ett enda datalager med Data Factory. 
* Bearbeta data: bearbetning av stora datamängder kräver mycket beräkningskraft, och alla har inte tillgång till tillräckligt kraftfulla datorer. Därför väljer många att använda molnets enorma beräkningskraft direkt för att köra och distribuera sina lösningar. 
* Använda dataanalystjänster: molntjänster som Azure Synapse Analytics, Azure Stream Analytics och Azure Databricks hjälper dig att omvandla dina data till användbara insikter. 
* Använda maskininlärnings- och dataintelligenstjänster: i stället för att börja från grunden kan du använda maskininlärningsalgoritmer som erbjuds av molnleverantören, med tjänster som AzureML. Du kan också använda kognitiva tjänster som tal till text, text till tal, datorseende med mera.

## Lärandemål och förkunskaper

Utgå från datalivscykeln för att förklara när fjärrbaserad databehandling och/lagring är användbara,
jämför molntjänsternas ansvarsfördelning och kostnader, och avgör när lokal
analys räcker. Det här är en läs- och/researchlektion: inget konto, ingen distribution
och inga betaltjänster krävs. De kommande två lektionerna handlar fortsatt om Azure Machine
Learning för klassisk tabulär ML.

## Exempel på datavetenskap i molnet 

Vi gör det här mer konkret genom att titta på ett par scenarier. 
 
### Sentimentanalys av sociala medier i realtid

Det här är en historisk illustration av en arkitektur, inte en övning som går att köra. Enligt
kursgranskningen (11 december 2026)live X/Twitter-data kräver separat
verifierad API-åtkomst, villkors-, integritets-/och samtyckesbeslut samt prissättning. Azure-strömnings
resurser kan också medföra kostnader. Etablera dem inte för den här lektionens research
uppgift; använd ett statiskt exempel med lämplig licens för att diskutera utformningen.

Vi börjar med ett scenario som ofta studeras av personer som börjar med maskininlärning: sentimentanalys av sociala medier i realtid. 

Anta att du driver en nyhetswebbplats och vill använda livedata för att förstå vilket innehåll dina läsare kan vara intresserade av. För att ta reda på det kan du skapa ett program som utför sentimentanalys i realtid av data från Twitter-inlägg om ämnen som är relevanta för dina läsare. 

De viktigaste indikatorerna du tittar på är antalet tweets om specifika ämnen (hashtaggar) och sentiment, som fastställs med analysverktyg som utför sentimentanalys av de angivna ämnena. 

Stegen för att skapa det här projektet är följande: 

* Skapa en Event Hub för strömmad indata, som samlar in data från Twitter 
* Konfigurera och starta ett Twitter-klientprogram som anropar Twitters strömnings-API:er 
* Skapa ett Stream Analytics-jobb 
* Ange jobbets indata och fråga 
* Skapa en utdatamottagare och ange jobbets utdata 
* Starta jobbet 

Se hela processen i [dokumentationen](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Analys av vetenskapliga artiklar

Vi tar ett annat exempel på ett projekt som skapats av [Dmitry Soshnikov](http://soshnikov.com), en av författarna till den här läroplanen. 

Dmitry skapade ett verktyg som analyserar artiklar om covid-19. Genom att granska det här projektet får du se hur du kan skapa ett verktyg som hämtar kunskap från vetenskapliga artiklar, ger insikter och hjälper forskare att effektivt navigera i stora artikelsamlingar.

Vi går igenom de olika stegen: 

* Extrahera och förbehandla information med [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Använda [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) för att parallellisera bearbetningen
* Lagra och söka i information med [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Skapa en interaktiv instrumentpanel för datautforskning och visualisering med Power BI

Se hela processen på [Dmitrys blogg](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Som du ser kan vi använda molntjänster på många olika sätt för att utföra datavetenskapligt arbete. 

## Fotnot

Källor:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Eftertest

## [Eftertest](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Uppgift

[Marknadsundersökning](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->