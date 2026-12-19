# Inleiding tot datawetenschap in de cloud

|![ Sketchnote door [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Datawetenschap in de cloud: inleiding - _Sketchnote door [@nitya](https://twitter.com/nitya)_ |


In deze les leer je de basisprincipes van de cloud. Vervolgens ontdek je waarom het interessant kan zijn om clouddiensten te gebruiken voor je datawetenschapsprojecten en bekijken we enkele voorbeelden van datawetenschapsprojecten die in de cloud zijn uitgevoerd. 


## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Wat is de cloud?

De cloud, of cloudcomputing, is het leveren van een breed scala aan computerbronnen via internet, gehost op een infrastructuur, waarbij je betaalt naar gebruik. De diensten omvatten oplossingen zoals opslag, databases, netwerken, software, analyses en intelligente diensten. 

We maken doorgaans het volgende onderscheid tussen openbare, private en hybride clouds: 

* Openbare cloud: een openbare cloud is eigendom van en wordt beheerd door een externe cloudserviceprovider die zijn computerbronnen via internet aan het publiek beschikbaar stelt. 
* Private cloud: verwijst naar cloudcomputingbronnen die exclusief door één bedrijf of organisatie worden gebruikt, met diensten en infrastructuur die op een privénetwerk worden onderhouden. 
* Hybride cloud: verbindt een private-cloud- of on-premisesinfrastructuur met openbare clouddiensten, zodat organisaties kunnen kiezen waar verschillende workloads en gegevens thuishoren.

De meeste cloudcomputingdiensten vallen in drie categorieën: infrastructuur als dienst (IaaS), platform als dienst (PaaS) en software als dienst (SaaS).

* Infrastructuur als dienst (IaaS): gebruikers huren een IT-infrastructuur, zoals servers en virtuele machines (VM's), opslag, netwerken en besturingssystemen 
* Platform als dienst (PaaS): gebruikers huren een omgeving voor het ontwikkelen, testen, leveren en beheren van softwaretoepassingen. Ze hoeven zich geen zorgen te maken over het opzetten of beheren van de onderliggende infrastructuur van servers, opslag, netwerken en databases die nodig is voor ontwikkeling. 
* Software als dienst (SaaS): gebruikers krijgen op aanvraag en doorgaans op basis van een abonnement toegang tot softwaretoepassingen via internet. Ze hoeven zich geen zorgen te maken over het hosten en beheren van de softwaretoepassing, de onderliggende infrastructuur of het onderhoud, zoals software-upgrades en beveiligingspatches. 

Enkele van de grootste cloudproviders zijn Amazon Web Services, Google Cloud Platform en Microsoft Azure.

De verantwoordelijkheid wordt gedeeld: zelfs wanneer een provider servers en software-updates beheert
heb je nog steeds de juiste gegevensmachtigingen, toegangscontroles, configuratie- en bewaarkeuzes nodig.
Betalen naar gebruik is geen uitgavenlimiet.
Opslag en een ingerichte inference-endpoint kunnen kosten blijven opleveren wanneer er geen trainingstaak
wordt uitgevoerd.

## Waarom kiezen voor de cloud voor datawetenschap? 

Ontwikkelaars en IT-professionals kiezen om veel redenen voor werken met de cloud, waaronder de volgende:

* Innovatie: je kunt je toepassingen versterken door innovatieve diensten van cloudproviders rechtstreeks in je apps te integreren.
* Flexibiliteit: je betaalt alleen voor de diensten die je nodig hebt en kunt kiezen uit een breed scala aan diensten. Doorgaans betaal je naar gebruik en pas je de diensten aan je veranderende behoeften aan. 
* Budget: je hoeft niet vooraf te investeren in de aanschaf van hardware en software en het opzetten en beheren van lokale datacenters; je betaalt gewoon voor wat je gebruikt. 
* Schaalbaarheid: je bronnen kunnen meegroeien met de behoeften van je project. Dat betekent dat je apps hun rekenkracht, opslag en bandbreedte op elk moment kunnen aanpassen aan externe factoren. 
* Productiviteit: je kunt je richten op je bedrijf in plaats van tijd te besteden aan taken die iemand anders kan beheren, zoals het beheren van datacenters. 
* Betrouwbaarheid: cloudcomputing biedt verschillende manieren om voortdurend een back-up van je gegevens te maken. Je kunt ook plannen voor noodherstel opstellen om je bedrijf en diensten draaiende te houden, zelfs in crisistijden.
* Beveiliging: je kunt profiteren van beleid, technologieën en maatregelen die de beveiliging van je project versterken. 

 Dit zijn enkele van de meest voorkomende redenen waarom mensen clouddiensten gebruiken. Nu we beter begrijpen wat de cloud is en wat de belangrijkste voordelen ervan zijn, gaan we specifieker kijken naar het werk van datawetenschappers en ontwikkelaars die met gegevens werken, en naar hoe de cloud hen kan helpen bij de verschillende uitdagingen waarmee ze te maken kunnen krijgen: 

* Grote hoeveelheden gegevens opslaan: in plaats van grote servers aan te schaffen, te beheren en te beveiligen, kun je je gegevens rechtstreeks in de cloud opslaan met oplossingen zoals Azure Cosmos DB, Azure SQL Database en Azure Data Lake Storage.
* Gegevensintegratie uitvoeren: gegevensintegratie is een essentieel onderdeel van datawetenschap en maakt de overgang mogelijk van gegevens verzamelen naar actie ondernemen. Met gegevensintegratiediensten in de cloud kun je gegevens uit verschillende bronnen verzamelen, transformeren en integreren in één datawarehouse, met Data Factory. 
* Gegevens verwerken: grote hoeveelheden gegevens verwerken vereist veel rekenkracht, en niet iedereen heeft toegang tot machines die krachtig genoeg zijn. Daarom kiezen veel mensen ervoor om de enorme rekenkracht van de cloud rechtstreeks te benutten om hun oplossingen uit te voeren en te implementeren. 
* Gegevensanalysediensten gebruiken: clouddiensten zoals Azure Synapse Analytics, Azure Stream Analytics en Azure Databricks helpen je om bruikbare inzichten uit je gegevens te halen. 
* Machinelearning- en data-intelligentiediensten gebruiken: in plaats van helemaal opnieuw te beginnen, kun je machinelearningalgoritmen van de cloudprovider gebruiken, met diensten zoals AzureML. Je kunt ook cognitieve diensten gebruiken, zoals spraak-naar-tekst, tekst-naar-spraak, computervisie en meer.

## Leerdoelen en vereiste voorkennis

Bouw voort op de levenscyclus van gegevens om uit te leggen wanneer rekenkracht op afstand/en opslag nuttig zijn,
vergelijk de verantwoordelijkheden en kosten van clouddiensten en bepaal wanneer lokale
analyse volstaat. Dit is een lees- en/onderzoeksles: er is geen account, implementatie
of betaalde bron nodig. De volgende twee lessen blijven gericht op Azure Machine
Learning voor klassieke ML met tabelgegevens.

## Voorbeelden van datawetenschap in de cloud 

Laten we dit concreter maken aan de hand van enkele scenario's. 
 
### Realtime sentimentanalyse van sociale media

Dit is een historische architectuurillustratie, geen uitvoerbare oefening. Op het moment van
de cursusbeoordeling (11 december 2026)is voor live X-/Twitter-gegevens afzonderlijke,
geverifieerde API-toegang, voorwaarden, privacy-/en toestemmingsbeslissingen en betaling vereist. Azure-streamingbronnen
kunnen ook kosten met zich meebrengen. Richt ze niet in voor de onderzoeksopdracht van deze les;
gebruik een statische voorbeeldset met de juiste licentie om het ontwerp te bespreken.

We beginnen met een scenario dat vaak wordt bestudeerd door mensen die met machine learning beginnen: realtime sentimentanalyse van sociale media. 

Stel dat je een nieuwswebsite beheert en live gegevens wilt benutten om te begrijpen in welke inhoud je lezers mogelijk geïnteresseerd zijn. Om daar meer over te weten te komen, kun je een programma bouwen dat realtime sentimentanalyses uitvoert op gegevens uit Twitter-berichten over onderwerpen die relevant zijn voor je lezers. 

De belangrijkste indicatoren waar je naar kijkt, zijn het aantal tweets over specifieke onderwerpen (hashtags) en sentiment, dat wordt vastgesteld met analysetools die sentimentanalyses uitvoeren over de opgegeven onderwerpen. 

De benodigde stappen om dit project te maken zijn als volgt: 

* Maak een event hub voor streaminginvoer, die gegevens van Twitter verzamelt 
* Configureer en start een Twitter-clienttoepassing die de Twitter Streaming API's aanroept 
* Maak een Stream Analytics-taak 
* Geef de taakinput en query op 
* Maak een uitvoerdoel en geef de taakuitvoer op 
* Start de taak 

Bekijk het volledige proces in de [documentatie](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Analyse van wetenschappelijke artikelen

Laten we een ander voorbeeld bekijken van een project dat is gemaakt door [Dmitry Soshnikov](http://soshnikov.com), een van de auteurs van dit lesmateriaal. 

Dmitry heeft een tool gemaakt die COVID-artikelen analyseert. Door dit project te bekijken, zie je hoe je een tool kunt maken die kennis uit wetenschappelijke artikelen haalt, inzichten oplevert en onderzoekers helpt efficiënt door grote verzamelingen artikelen te navigeren.

Laten we de verschillende gebruikte stappen bekijken: 

* Informatie extraheren en voorbewerken met [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Gebruik [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) om de verwerking te parallelliseren
* Informatie opslaan en opvragen met [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Maak een interactief dashboard voor gegevensverkenning en -visualisatie met Power BI

Bekijk het volledige proces op [Dmitry's blog](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Zoals je ziet, kunnen we clouddiensten op veel manieren benutten om datawetenschap uit te voeren. 

## Voetnoot

Bronnen:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Quiz na afloop van de les

## [Quiz na afloop van de les](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Opdracht

[Marktonderzoek](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->