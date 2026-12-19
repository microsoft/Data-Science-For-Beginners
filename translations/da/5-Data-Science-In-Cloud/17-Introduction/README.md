# Introduktion til datavidenskab i skyen

|![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Datavidenskab i skyen: Introduktion - _Sketchnote af [@nitya](https://twitter.com/nitya)_ |


I denne lektion lærer du skyens grundlæggende principper. Derefter kan du se, hvorfor det kan være interessant for dig at bruge skytjenester til at køre dine datavidenskabsprojekter, og vi ser på nogle eksempler på datavidenskabsprojekter, der køres i skyen. 


## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Hvad er skyen?

Skyen, eller cloud computing, er levering af en bred vifte af computertjenester, der hostes på en infrastruktur over internettet, og som betales efter forbrug. Tjenesterne omfatter løsninger som lagring, databaser, netværk, software, analyse og intelligente tjenester. 

Vi skelner normalt mellem offentlige, private og hybride skyer på følgende måde: 

* Offentlig sky: En offentlig sky ejes og drives af en tredjepartsudbyder af skytjenester, som leverer sine computerressourcer over internettet til offentligheden. 
* Privat sky: Henviser til cloud computing-ressourcer, der udelukkende bruges af en enkelt virksomhed eller organisation, med tjenester og infrastruktur, der vedligeholdes på et privat netværk. 
* Hybrid sky: Forbinder privat sky- eller lokal infrastruktur med offentlige skytjenester, så organisationer kan vælge, hvor forskellige arbejdsbelastninger og data skal placeres.

De fleste cloud computing-tjenester falder i tre kategorier: Infrastruktur som en tjeneste (IaaS), platform som en tjeneste (PaaS) og software som en tjeneste (SaaS).

* Infrastruktur som en tjeneste (IaaS): Brugere lejer en IT-infrastruktur såsom servere og virtuelle maskiner (VM'er), lagring, netværk og operativsystemer 
* Platform som en tjeneste (PaaS): Brugere lejer et miljø til at udvikle, teste, levere og administrere softwareapplikationer. Brugerne behøver ikke bekymre sig om at opsætte eller administrere den underliggende infrastruktur af servere, lagring, netværk og databaser, der kræves til udvikling. 
* Software som en tjeneste (SaaS): Brugere får adgang til softwareapplikationer over internettet efter behov og typisk via et abonnement. Brugerne behøver ikke bekymre sig om hosting og administration af softwareapplikationen, den underliggende infrastruktur eller vedligeholdelse såsom softwareopgraderinger og sikkerhedsrettelser. 

Nogle af de største cloududbydere er Amazon Web Services, Google Cloud Platform og Microsoft Azure.

Ansvaret er delt: Selv når en udbyder administrerer servere og software
opdateringer, skal du stadig sørge for passende datatilladelser, adgangskontroller,
konfiguration og beslutninger om opbevaring. Betaling efter forbrug er ikke et udgiftsloft.
Lagring og et klargjort inferensslutpunkt kan fortsat koste penge, selvom der ikke kører
noget træningsjob.

## Hvorfor vælge skyen til datavidenskab? 

Udviklere og IT-medarbejdere vælger at arbejde med skyen af mange grunde, blandt andet følgende:

* Innovation: Du kan styrke dine applikationer ved at integrere innovative tjenester, som cloududbydere har skabt, direkte i dine apps.
* Fleksibilitet: Du betaler kun for de tjenester, du har brug for, og kan vælge blandt et bredt udvalg af tjenester. Du betaler typisk efter forbrug og tilpasser dine tjenester efter dine skiftende behov. 
* Budget: Du behøver ikke foretage indledende investeringer i hardware og software eller opsætte og drive datacentre på stedet; du betaler blot for det, du bruger. 
* Skalerbarhed: Dine ressourcer kan skaleres efter projektets behov. Det betyder, at dine apps til enhver tid kan bruge mere eller mindre computerkraft, lagerplads og båndbredde ved at tilpasse sig eksterne faktorer. 
* Produktivitet: Du kan fokusere på din virksomhed i stedet for at bruge tid på opgaver, som andre kan håndtere, såsom administration af datacentre. 
* Pålidelighed: Cloud computing tilbyder flere måder løbende at sikkerhedskopiere dine data på, og du kan opsætte katastrofeberedskabsplaner, så din virksomhed og dine tjenester kan fortsætte, selv i krisetider.
* Sikkerhed: Du kan drage fordel af politikker, teknologier og kontroller, der styrker sikkerheden i dit projekt. 

 Dette er nogle af de mest almindelige grunde til, at folk vælger at bruge skytjenester. Nu hvor vi bedre forstår, hvad skyen er, og hvad dens vigtigste fordele er, kan vi se nærmere på dataforskeres og udvikleres arbejde med data, og hvordan skyen kan hjælpe dem med flere af de udfordringer, de kan møde: 

* Lagring af store datamængder: I stedet for at købe, administrere og beskytte store servere kan du lagre dine data direkte i skyen med løsninger som Azure Cosmos DB, Azure SQL Database og Azure Data Lake Storage.
* Udførelse af dataintegration: Dataintegration er en vigtig del af datavidenskab, som gør det muligt at gå fra dataindsamling til handling. Med dataintegrationstjenester, der tilbydes i skyen, kan du indsamle, transformere og integrere data fra forskellige kilder i ét datavarehus med Data Factory. 
* Databehandling: Behandling af enorme datamængder kræver stor computerkraft, og ikke alle har adgang til tilstrækkeligt kraftige maskiner. Derfor vælger mange at udnytte skyens enorme computerkraft direkte til at køre og implementere deres løsninger. 
* Brug af dataanalysetjenester: Skytjenester som Azure Synapse Analytics, Azure Stream Analytics og Azure Databricks kan hjælpe dig med at omsætte dine data til handlingsrettet indsigt. 
* Brug af maskinlærings- og dataintelligenstjenester: I stedet for at starte fra bunden kan du bruge maskinlæringsalgoritmer, der tilbydes af cloududbyderen, med tjenester som AzureML. Du kan også bruge kognitive tjenester såsom tale til tekst, tekst til tale, computersyn med mere.

## Læringsmål og forudsætninger

Byg videre på dataenes livscyklus for at forklare, hvornår fjernbaseret computerkraft/og lagring er nyttige,
sammenlign ansvarsfordeling og omkostninger ved skytjenester, og identificer, hvornår lokal
analyse er tilstrækkelig. Dette er en læse- og/undersøgelseslektion: Der kræves ingen konto, implementering
eller betalte ressourcer. De næste to lektioner handler fortsat om Azure Machine
Learning og klassisk ML med tabeldata.

## Eksempler på datavidenskab i skyen 

Lad os gøre dette mere konkret ved at se på et par scenarier. 
 
### Analyse af stemninger på sociale medier i realtid

Dette er en historisk arkitekturillustration, ikke en øvelse, der kan køres. På tidspunktet for
gennemgangen af kurset (11. december 2026), kræver live X/Twitter-data separat
verificeret API-adgang, vilkår, beslutninger om beskyttelse af personlige oplysninger og/prissætning. Azure-streaming
ressourcer kan også medføre omkostninger. Klargør dem ikke til denne lektions undersøgelsesopgave;
brug et statisk eksempel med passende licens til at drøfte designet.

Vi starter med et scenarie, som ofte studeres af folk, der begynder med maskinlæring: sentimentanalyse af sociale medier i realtid. 

Lad os sige, at du driver et nyhedsmedie på nettet og vil udnytte live data til at forstå, hvilket indhold dine læsere kunne være interesserede i. For at få mere at vide kan du bygge et program, der udfører sentimentanalyse i realtid af data fra Twitter-opslag om emner, der er relevante for dine læsere. 

De vigtigste indikatorer, du vil undersøge, er mængden af tweets om bestemte emner (hashtags) og sentiment, som fastslås ved hjælp af analyseværktøjer, der udfører sentimentanalyse af de angivne emner. 

De nødvendige trin til at oprette dette projekt er følgende: 

* Opret en eventhub til streaminginput, som indsamler data fra Twitter 
* Konfigurer og start et Twitter-klientprogram, der kalder Twitters Streaming-API'er 
* Opret et Stream Analytics-job 
* Angiv jobbets input og forespørgsel 
* Opret en outputdestination, og angiv jobbets output 
* Start jobbet 

Se den fulde proces i [dokumentationen](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Analyse af videnskabelige artikler

Lad os se på et andet eksempel på et projekt, der er oprettet af [Dmitry Soshnikov](http://soshnikov.com), en af forfatterne til dette pensum. 

Dmitry oprettede et værktøj, der analyserer COVID-artikler. Ved at gennemgå dette projekt kan du se, hvordan du kan oprette et værktøj, der udtrækker viden fra videnskabelige artikler, skaber indsigt og hjælper forskere med effektivt at navigere i store samlinger af artikler.

Lad os se på de forskellige trin, der blev brugt: 

* Udtræk og forbehandling af oplysninger med [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Brug af [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) til at parallelisere behandlingen
* Lagring og forespørgsler på oplysninger med [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Opret et interaktivt dashboard til dataudforskning og visualisering med Power BI

Se hele processen på [Dmitrys blog](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Som du kan se, kan vi udnytte skytjenester på mange måder til at udføre datavidenskab. 

## Fodnote

Kilder:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Quiz efter lektionen

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Opgave

[Markedsundersøgelse](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->