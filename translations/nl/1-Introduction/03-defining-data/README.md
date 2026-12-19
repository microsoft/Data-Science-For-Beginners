# Data Definiëren

|![ Sketchnote door [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/03-DefiningData.f800817186949e07.webp)|
|:---:|
|Data Definiëren - _Sketchnote door [@nitya](https://twitter.com/nitya)_ |

Gegevens bestaan uit feiten, waarnemingen en metingen die worden gebruikt om vragen te verkennen en weloverwogen beslissingen te ondersteunen. Een **gegevenspunt** is één enkele waarneming of waarde binnen een **dataset**, een verzameling verwante gegevens. Datasets hebben verschillende indelingen en structuren, afhankelijk van hun bron en doel. Maandelijkse inkomsten kunnen bijvoorbeeld in een spreadsheet staan, terwijl een smartwatch hartslagmetingen kan vastleggen in JavaScript Object Notation (**JSON**), een tekstindeling voor benoemde waarden en geneste objecten. Eén dataset kan verschillende soorten gegevens bevatten.

Deze les richt zich op het identificeren en classificeren van data op basis van de kenmerken en de bronnen.

## Leerdoelen en voorkennis

Na de de introductielessen classificeer je representaties, onderscheid je hoeveelheden van categoriec codes en leg je vanuit het perspectief van een onderzoeker het verschil uit tussen primaire en secundaire gegevens. Programmeren is niet nodig. Oefen met het onderbouwen van een classificatie in plaats van bestandsextensies uit het hoofd te leren.

## [Pre-Lectuur Quiz](https://ff-quizzes.netlify.app/en/ds/quiz/4)

## Hoe Data Wordt Beschreven

### Ruwe Data

Ruwe data is data die is bewaard in de vorm waarin deze is verzameld, vóór de transformaties die voor een analyse worden toegepast. Ruwe data kan al een structuur hebben: de oorspronkelijke CSV-export van een sensor is nog steeds ruwe data. Controleer het bronformaat, de eenheden en ontbrekende waarden voordat je de data wijzigt, en bewaar een origineel exemplaar. Gestructureerd, semigestructureerd en ongestructureerd beschrijven de organisatie, niet of data is geanalyseerd.

### Kwantitatieve Data

Kwantitatieve data zijn numerieke observaties binnen een dataset en kunnen typisch worden geanalyseerd, gemeten en wiskundig gebruikt. Enkele voorbeelden van kwantitatieve data zijn: de bevolking van een land, de lengte van een persoon of de kwartaalomzet van een bedrijf. Met wat extra analyse kan kwantitatieve data worden gebruikt om seizoensgebonden trends van de Luchtkwaliteitsindex (AQI) te ontdekken of de waarschijnlijkheid van spitsuurverkeer op een typische werkdag te schatten.

### Kwalitatieve Data

Kwalitatieve gegevens beschrijven categorieën of eigenschappen, in plaats van hoeveelheden. Categorieën kunnen objectief worden vastgelegd (het model van een auto) of subjectief (de mening van een persoon). Een telefoonnummer is een identificatiegegeven, geen hoeveelheid: het middelen van telefoonnummers heeft geen zinvolle betekenis. Sla identificatiegegevens op als tekenreeksen om voorloopnullen en internationale netnummers te behouden. Tijdstempels zijn temporele gegevens: verschillen tussen tijdstempels kunnen duren meten. Opmerkingen in vrije tekst zijn kwalitatieve inhoud, maar niet noodzakelijkerwijs een vaste set categorieën.

### Gestructureerde Data

Gestructureerde gegevens volgen een vastgelegd schema, meestal met rijen en kolommen. Elke kolom heeft een benoemde betekenis en een verwacht type. Validatieregels helpen ervoor te zorgen dat waarden bruikbaar zijn: voor een telefoonnummerveld zijn mogelijk een internationaal voorvoegsel en een passend aantal cijfers vereist, terwijl de waarde als tekst wordt opgeslagen om `+` en voorloopnullen te behouden. Een regel moet passen bij het doel en de vertegenwoordigde mensen, in plaats van ervan uit te gaan dat elk land hetzelfde formaat gebruikt.

Een voordeel van gestructureerde data is dat het zo georganiseerd kan worden dat het gerelateerd kan worden aan andere gestructureerde data. Echter, omdat de data is ontworpen om op een specifieke manier georganiseerd te worden, kan het veel moeite kosten om wijzigingen aan te brengen in de algemene structuur. Bijvoorbeeld, het toevoegen van een e-mailkolom aan de klantenspreadsheet die niet leeg mag zijn betekent dat je moet uitzoeken hoe je deze waarden aan de bestaande rijen van klanten in de dataset toevoegt.

Voorbeelden van gestructureerde gegevens zijn een spreadsheet met een consistente tabelindeling, een relationele tabel of geëxporteerde banktransacties met een vast schema. Een telefoonnummer is een veldwaarde, geen gegevensstructuur; een gescand bankafschrift is een afbeelding en geen tabel totdat de inhoud ervan is geëxtraheerd.

### Ongestructureerde Data

Ongestructureerde inhoud past niet rechtstreeks in een vaste tabel met velden. Voorbeelden zijn de tekst in een klantopmerking, een audio-opname of een foto. Deze bestanden hebben nog steeds technische formaten en coderingsregels; ‘ongestructureerd’ betekent niet ‘zonder enige structuur’.

Om deze inhoud als tabel te analyseren, kunt u eerst kenmerken extraheren, zoals woordenaantallen of afbeeldingsafmetingen. Behoud de oorspronkelijke inhoud en documenteer hoe die kenmerken zijn afgeleid. Een sensorrecord met benoemde temperatuur- en drukvelden is doorgaans gestructureerd of semi-gestructureerd, zelfs als sommige waarden ontbreken of ongeldig zijn.

Voorbeelden van ongestructureerde data: tekstbestanden, tekstberichten, videobestanden

### Semi-gestructureerd

Semi-gestructureerde data heeft kenmerken die het een combinatie maken van gestructureerde en ongestructureerde data. Het voldoet meestal niet aan het formaat van rijen en kolommen, maar is georganiseerd op een manier die als gestructureerd wordt beschouwd en kan een vast formaat of reeks regels volgen. De structuur kan variëren tussen bronnen, van een goed gedefinieerde hiërarchie tot iets flexibels dat gemakkelijke integratie van nieuwe informatie toestaat. Metadata zijn indicatoren die helpen te bepalen hoe de data is georganiseerd en opgeslagen en zullen verschillende namen hebben, afhankelijk van het type data. Veelvoorkomende namen voor metadata zijn tags, elementen, entiteiten en attributen. Bijvoorbeeld, een typische e-mail heeft een onderwerp, inhoud en een set ontvangers en kan worden georganiseerd op wie of wanneer het is verzonden.

Voorbeelden van semi-gestructureerde gegevens: HTML en geneste JavaScript Object Notation (JSON). Een CSV met consistente kolommen is doorgaans gestructureerde tabelvormige data; een JSON-document kan ook aan een strikt schema voldoen. Classificeer de daadwerkelijke representatie en velden, niet alleen de bestandsextensie. Eén dataset kan kwantitatieve bedragen, categorische identificatoren en ongestructureerde opmerkingen bevatten.

## Bronnen van Data

Een gegevensbron is de plek waar gegevens zijn gegenereerd of verkregen. **Primaire gegevens** worden rechtstreeks verzameld voor het huidige onderzoek van de onderzoeker; **secundaire gegevens** zijn eerder of door iemand anders verzameld en worden opnieuw gebruikt. Het onderscheid hangt af van wie de vraag stelt en waarom de gegevens zijn verzameld, niet van de vraag of ze via een API of een bestand zijn binnengekomen. Waarnemingen in het regenwoud kunnen primair zijn voor het veldonderzoeksteam en secundair voor een ander team dat ze opnieuw gebruikt.

Databases zijn een veelvoorkomende bron en vertrouwen op een databasebeheersysteem om de data te hosten en te onderhouden waar gebruikers commando's genaamd queries gebruiken om de data te verkennen. Bestanden als databronnen kunnen audio-, beeld- en videobestanden zijn evenals spreadsheets zoals Excel. Internetbronnen zijn een veelvoorkomende locatie voor het hosten van data, waar databases en bestanden te vinden zijn. Application programming interfaces, ook wel API's genoemd, stellen programmeurs in staat manieren te creëren om data te delen met externe gebruikers via het internet, terwijl het proces van web scraping data van een webpagina extraheert. De [lessen in Werken met Data](../../../../../../../../../2-Working-With-Data) richten zich op hoe verschillende databronnen te gebruiken.

## Conclusie

In deze les hebben we geleerd:

- Wat data is
- Hoe data wordt beschreven
- Hoe data wordt geclassificeerd en gecategoriseerd
- Waar data te vinden is

## 🚀 Uitdaging

Gebruik Kaggle's [zoektool voor datasets](https://www.kaggle.com/datasets) om 3–5 datasets te vinden. Controleer de licentie- en toegangsvereisten van elke dataset en classificeer vervolgens de daadwerkelijke inhoud ervan:

- Welke velden zijn kwantitatief, kwalitatief of temporeel? Een dataset kan alle drie bevatten.
- Zijn de gegevens gestructureerd, ongestructureerd of semi-gestructureerd?

## [Post-lectuur quiz](https://ff-quizzes.netlify.app/en/ds/quiz/5)



## Review & Zelfstudie

- Deze Microsoft Learn-unit, getiteld [Identificeer dataformaten](https://learn.microsoft.com/en-us/training/modules/explore-core-data-concepts/2-data-formats?pivots=text) heeft een gedetailleerde uiteenzetting van gestructureerde, semi-gestructureerde en ongestructureerde data.

## Opdracht

[Datasets Classificeren](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->