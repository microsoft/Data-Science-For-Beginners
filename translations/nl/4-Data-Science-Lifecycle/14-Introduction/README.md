# Inleiding tot de levenscyclus van datawetenschap

|![ Schetsnotitie door [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Inleiding tot de levenscyclus van datawetenschap - _Schetsnotitie door [@nitya](https://twitter.com/nitya)_ |

## [Quiz vóór de les](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Leerdoelen en vereisten

Bouw voort op lessen 1–8: maak onderscheid tussen beslissingen over het verzamelen, verwerken en onderhouden van gegevens;
stel meetbare vragen aan belanghebbenden; en beoordeel of een dataset deze vragen kan beantwoorden.
Voor de opdracht gebruik je het meegeleverde taxibestand in CSV-indeling en de basiskennis van pandas uit les 7
(of een spreadsheetviewer). Je hebt geen cloudaccount nodig.

Waarschijnlijk heb je inmiddels ingezien dat datawetenschap een proces is. Dit proces kan worden opgedeeld in 5 fasen:

- Verzamelen
- Verwerken
- Analyseren
- Communiceren
- Onderhouden


Deze les richt zich op 3 onderdelen van de levenscyclus: verzamelen, verwerken en onderhouden.

![Diagram van de levenscyclus van datawetenschap](../../../../translated_images/nl/data-science-lifecycle.a1e362637503c4fb.webp)
> Foto door [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Verzamelen

Voordat je aan de opdracht begint, gebruik je de Python-omgeving van de cursus en open je
`notebook.ipynb` met deze lesmap als werkmap. Er is geen Azure-account
nodig: het taxivoorbeeld is al opgenomen in de repository.

De eerste fase van de levenscyclus is erg belangrijk, omdat de volgende fasen ervan afhankelijk zijn. Het zijn in feite twee fasen die zijn samengevoegd: de gegevens verzamelen en het doel en de problemen bepalen die moeten worden aangepakt. 
Het bepalen van de projectdoelen vereist een grondiger inzicht in het probleem of de vraag. Eerst moeten we vaststellen wie hulp nodig heeft bij het oplossen van hun probleem en contact met hen leggen. Dit kunnen belanghebbenden binnen een bedrijf zijn of sponsors van het project. Zij kunnen helpen bepalen wie of wat baat heeft bij dit project en wat er nodig is en waarom. Een goed gedefinieerd doel moet meetbaar en kwantificeerbaar zijn, zodat een aanvaardbaar resultaat kan worden vastgesteld. 

Vragen die een datawetenschapper kan stellen:

-	Is dit probleem eerder aangepakt? Wat is er ontdekt?
-	Begrijpt iedereen die erbij betrokken is het doel en de bedoeling?
-	Is er sprake van onduidelijkheid, en hoe kunnen we die verminderen?
-	Wat zijn de beperkingen?
-	Hoe zou het eindresultaat eruit kunnen zien?
-	Hoeveel middelen ((tijd, mensen, rekenkracht)) zijn beschikbaar?

Vervolgens identificeren en verzamelen we de gegevens die nodig zijn om deze vastgestelde doelen te bereiken, waarna we ze verkennen. Tijdens deze verzamelstap moeten datawetenschappers ook de hoeveelheid en kwaliteit van de gegevens beoordelen. Hiervoor moeten ze de gegevens verkennen om te bevestigen dat de verzamelde gegevens het gewenste resultaat kunnen opleveren.  

Vragen die een datawetenschapper over de gegevens kan stellen:

-	Welke gegevens zijn al voor mij beschikbaar?
-	Wie is eigenaar van deze gegevens?
-	Welke privacykwesties spelen er? 
-	Heb ik genoeg gegevens om dit probleem op te lossen?
-	Zijn de gegevens van voldoende kwaliteit voor dit probleem?
-	Als ik via deze gegevens aanvullende informatie ontdek, moeten we dan overwegen de doelen te wijzigen of opnieuw te definiëren?

## Verwerken

De verwerkingsfase van de levenscyclus is gericht op het ontdekken van patronen in de gegevens en op het modelleren. Voor sommige technieken in deze fase zijn statistische methoden nodig om patronen te ontdekken. Dit zou doorgaans voor een mens een tijdrovende taak zijn bij een grote dataset. Daarom wordt het zware werk aan computers overgelaten om het proces te versnellen. In deze fase komen datawetenschap en machine learning ook samen. Zoals je in de eerste les hebt geleerd, is machine learning het proces waarbij modellen worden gebouwd om de gegevens te begrijpen. Modellen geven de verbanden tussen variabelen in de gegevens weer en helpen uitkomsten te voorspellen.

Veelgebruikte technieken in deze fase komen aan bod in het lesprogramma ML for Beginners. Volg de links voor meer informatie:

- [Classificatie](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): gegevens indelen in categorieën zodat ze efficiënter kunnen worden gebruikt.
- [Clustering](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): gegevens groeperen in vergelijkbare groepen.
- [Regressie](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): de verbanden tussen variabelen bepalen om waarden te voorspellen of te ramen.

## Onderhouden

In het diagram van de levenscyclus is je misschien opgevallen dat onderhoud tussen verzamelen en verwerken staat. Onderhoud is een doorlopend proces van het beheren, opslaan en beveiligen van gegevens gedurende een project. Hiermee moet gedurende het hele project rekening worden gehouden. 

### Gegevens opslaan

Overwegingen over waar en hoe gegevens worden opgeslagen, kunnen van invloed zijn op de opslagkosten en op de snelheid waarmee de gegevens toegankelijk zijn. Zulke beslissingen worden waarschijnlijk niet door een datawetenschapper alleen genomen, maar die kan wel keuzes moeten maken over hoe met de gegevens wordt gewerkt, afhankelijk van de manier waarop ze zijn opgeslagen.

Hier volgen enkele aspecten van moderne gegevensopslagsystemen die deze keuzes kunnen beïnvloeden: 

**Op locatie versus buiten locatie versus openbare of private cloud**

**Op locatie** betekent dat gegevens worden gehost en beheerd op infrastructuur op de locatie van je organisatie; **buiten locatie** betekent dat ze elders worden gehost. Aanbieders van openbare clouds delen de onderliggende infrastructuur tussen klanten, terwijl hun resources logisch van elkaar gescheiden blijven. Je moet nog steeds passende regio's, toegangsbeheer, bewaartermijnen en maatregelen voor gegevensbescherming kiezen; het gebruik van de cloud neemt die verantwoordelijkheden niet weg. Een private cloud dient één organisatie en kan op of buiten de locatie worden gehost. Je verkent deze mogelijkheden in de [cloudlessen](../../5-Data-Science-In-Cloud/README.md).

**Koude versus warme gegevens**

Bij het trainen van je modellen heb je mogelijk meer trainingsgegevens nodig. Als je tevreden bent met je model, blijven er meer gegevens binnenkomen die het model kan gebruiken om zijn doel te dienen. Hoe dan ook stijgen de kosten voor het opslaan en toegankelijk maken van gegevens naarmate je er meer verzamelt. Door weinig gebruikte gegevens, ook wel koude gegevens genoemd, te scheiden van vaak geraadpleegde warme gegevens, kun je met hardware- of softwarediensten goedkoper gegevens opslaan. Als koude gegevens nodig zijn, kan het ophalen ervan wat langer duren dan bij warme gegevens.

### Gegevens beheren

Tijdens het werken met gegevens ontdek je misschien dat sommige ervan moeten worden opgeschoond met behulp van technieken uit de les over [gegevensvoorbereiding](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) om nauwkeurige modellen te bouwen. Wanneer nieuwe gegevens binnenkomen, zijn sommige van dezelfde toepassingen nodig om de kwaliteit consistent te houden. Bij sommige projecten wordt een geautomatiseerd hulpprogramma gebruikt om gegevens op te schonen, samen te voegen en te comprimeren voordat ze naar hun definitieve locatie worden verplaatst. Azure Data Factory is een voorbeeld van zo'n hulpprogramma.

### Gegevens beveiligen

Een van de belangrijkste doelen van gegevensbeveiliging is ervoor te zorgen dat degenen die ermee werken, zeggenschap hebben over wat er wordt verzameld en in welke context het wordt gebruikt. Gegevens beveiligen houdt in dat de toegang wordt beperkt tot degenen die deze nodig hebben, dat lokale wet- en regelgeving wordt nageleefd en dat ethische normen worden gehandhaafd, zoals besproken in de [les over ethiek](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Hier volgen enkele maatregelen die een team kan nemen met het oog op beveiliging:

- Bevestig dat alle gegevens zijn versleuteld
- Informeer klanten over hoe hun gegevens worden gebruikt
- Trek de toegang tot gegevens in voor mensen die het project hebben verlaten 
- Sta alleen bepaalde projectleden toe de gegevens te wijzigen


## 🚀 Uitdaging

Er bestaan veel versies van de levenscyclus van datawetenschap. De namen en het aantal fasen kunnen per stap verschillen, maar de versies omvatten dezelfde processen als in deze les.

Bekijk de levenscyclus van [Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) en de [Cross-industry standard process for data mining](https://www.datascience-pm.com/crisp-dm-2/). Noem 3 overeenkomsten en verschillen tussen de twee.

|Team Data Science Process (TDSP)|Cross-industry standard process for data mining (CRISP-DM)|
|--|--|
|![Levenscyclus van Team Data Science](../../../../translated_images/nl/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Afbeelding van Data Science Process Alliance](../../../../translated_images/nl/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Afbeelding door [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Afbeelding door [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Herhaling en zelfstudie

Bij het toepassen van de levenscyclus van datawetenschap zijn meerdere rollen en taken betrokken. Sommige daarvan richten zich mogelijk op specifieke onderdelen van elke fase. Team Data Science Process biedt enkele hulpmiddelen die uitleggen welke soorten rollen en taken iemand binnen een project kan hebben.

* [Rollen en taken van Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Datawetenschapstaken uitvoeren: verkennen, modelleren en implementeren](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Opdracht

[Een dataset beoordelen](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->