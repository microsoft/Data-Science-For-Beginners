# Data science definiëren

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Data science definiëren - _Sketchnote door [@nitya](https://twitter.com/nitya)_               |

---

[![Video over de definitie van data science](../../../../translated_images/nl/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Wat zijn data?
In ons dagelijks leven zijn we voortdurend omringd door data. De tekst die je nu leest, is data. De lijst met telefoonnummers van je vrienden op je smartphone is data, net als de huidige tijd op je horloge. Als mensen werken we van nature met data, bijvoorbeeld door ons geld te tellen of brieven aan onze vrienden te schrijven.

Met de komst van computers werden data echter veel belangrijker. De belangrijkste taak van computers is het uitvoeren van berekeningen, maar daarvoor hebben ze data nodig. Daarom moeten we begrijpen hoe computers data opslaan en verwerken.

Met de opkomst van het internet nam de rol van computers als apparaten voor dataverwerking toe. Als je erover nadenkt, gebruiken we computers nu steeds vaker voor dataverwerking en communicatie, in plaats van voor daadwerkelijke berekeningen. Wanneer we een e-mail aan een vriend schrijven of informatie op het internet zoeken, creëren, bewaren, verzenden en bewerken we in feite data.
> Kun je je herinneren wanneer je voor het laatst een computer hebt gebruikt om daadwerkelijk iets te berekenen? 

## Wat is data science?

Op [Wikipedia](https://en.wikipedia.org/wiki/Data_science), **Data Science** wordt gedefinieerd als *een wetenschappelijk vakgebied dat wetenschappelijke methoden gebruikt om kennis en inzichten uit gestructureerde en ongestructureerde data te halen, en die kennis en bruikbare inzichten uit data in een breed scala aan toepassingsgebieden toe te passen*. 

Deze definitie benadrukt de volgende belangrijke aspecten van data science:

* Het belangrijkste doel van data science is om **kennis te halen** uit data, oftewel om **inzicht te krijgen in** data, verborgen verbanden te vinden en een **model te bouwen**.
* Data science gebruikt **wetenschappelijke methoden**, zoals kansrekening en statistiek. Toen de term *data science* voor het eerst werd geïntroduceerd, beweerden sommigen zelfs dat data science slechts een nieuwe, modieuze naam voor statistiek was. Tegenwoordig is duidelijk dat het vakgebied veel breder is.    
* Verworven kennis moet worden toegepast om **bruikbare inzichten**, te verkrijgen, oftewel praktische inzichten die je in echte bedrijfssituaties kunt toepassen.
* We moeten kunnen werken met zowel **gestructureerde** als **ongestructureerde** data. Later in de cursus komen we terug op de verschillende soorten data.
* **Toepassingsgebied** is een belangrijk begrip en data scientists hebben vaak ten minste enige deskundigheid nodig in het betreffende probleemgebied, bijvoorbeeld financiën, geneeskunde of marketing.

> Een ander belangrijk aspect van data science is dat het onderzoekt hoe data met behulp van computers kunnen worden verzameld, opgeslagen en verwerkt. Terwijl statistiek ons de wiskundige basis geeft, past data science wiskundige concepten toe om daadwerkelijk inzichten uit data te halen.

Een manier (toegeschreven aan [Jim Gray](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) om naar data science te kijken, is het te beschouwen als een afzonderlijk wetenschappelijk paradigma:
* **Empirisch**, waarbij we vooral vertrouwen op waarnemingen en resultaten van experimenten
* **Theoretisch**, waarbij nieuwe concepten voortkomen uit bestaande wetenschappelijke kennis
* **Computationeel**, waarbij we nieuwe principes ontdekken op basis van computationele experimenten
* **Datagedreven**, gebaseerd op het ontdekken van verbanden en patronen in de data  

## Andere verwante vakgebieden

Omdat data overal aanwezig zijn, is data science zelf ook een breed vakgebied dat aan veel andere disciplines raakt.

<dl>
<dt>Databases</dt>
<dd>
Een belangrijke vraag is <b>hoe de data moeten worden opgeslagen</b> oftewel hoe ze zo kunnen worden gestructureerd dat ze sneller kunnen worden verwerkt. Er zijn verschillende soorten databases voor gestructureerde en ongestructureerde data, die <a href="../../2-Working-With-Data/README.md">we in onze cursus zullen behandelen</a>.
</dd>
<dt>Big data</dt>
<dd>
Vaak moeten we zeer grote hoeveelheden data met een relatief eenvoudige structuur opslaan en verwerken. Er zijn speciale methoden en hulpmiddelen om die data gedistribueerd op een cluster van computers op te slaan en efficiënt te verwerken.
</dd>
<dt>Machine learning</dt>
<dd>
Een manier om inzicht te krijgen in data is om <b>een model te bouwen</b> dat een gewenste uitkomst kan voorspellen. Het ontwikkelen van modellen op basis van data wordt <b>machine learning</b>genoemd. Bekijk eventueel ons curriculum <a href="https://aka.ms/ml-beginners">Machine Learning for Beginners</a> om er meer over te leren.
</dd>
<dt>Kunstmatige intelligentie</dt>
<dd>
Kunstmatige intelligentie (AI) is ook afhankelijk van data en omvat het bouwen van zeer complexe modellen die menselijke denkprocessen nabootsen. Machine learning is een onderdeel van AI. Met AI-methoden kunnen we ongestructureerde data (bijvoorbeeld natuurlijke taal) vaak omzetten in gestructureerde inzichten.
</dd>
<dt>Visualisatie</dt>
<dd>
Grote hoeveelheden data zijn voor mensen moeilijk te bevatten, maar door nuttige visualisaties van die data te maken, kunnen we ze beter begrijpen en conclusies trekken. Daarom is het belangrijk om veel manieren te kennen om informatie te visualiseren. Dit behandelen we in <a href="../../3-Data-Visualization/README.md">sectie 3</a> van onze cursus. Verwante vakgebieden zijn onder meer <b>infographics</b>en <b>mens-computerinteractie</b> in het algemeen. 
</dd>
</dl>

## Soorten data

Zoals we al hebben vermeld, zijn data overal. We moeten ze alleen op de juiste manier vastleggen!  Het is nuttig onderscheid te maken tussen **gestructureerde** en **ongestructureerde** data. De eerste worden meestal in een goed gestructureerde vorm weergegeven, vaak als een of meer tabellen, terwijl de tweede slechts een verzameling bestanden zijn. Soms spreken we ook over **semigestructureerde** data, die een bepaalde structuur hebben die sterk kan variëren.

| Gestructureerd                                                                   | Semigestructureerd                                                                                | Ongestructureerd                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Lijst met personen en hun telefoonnummers                                      | Wikipedia-pagina's met links                                                                     | Tekst van de Encyclopaedia Britannica        |
| Temperatuur in alle kamers van een gebouw, elke minuut gedurende de afgelopen 20 jaar | Verzameling wetenschappelijke artikelen in JSON-formaat met auteurs, publicatiedatum en samenvatting | Gedeelde bestandsopslag met bedrijfsdocumenten     |
| Data over de leeftijd en het geslacht van alle personen die het gebouw betreden                  | Internetpagina's                                                                                 | Ruwe videostream van een beveiligingscamera |

## Waar vind je data?

Er zijn veel mogelijke databronnen en het is onmogelijk om ze allemaal op te sommen! Laten we echter enkele gebruikelijke bronnen noemen waar je data kunt vinden:

* **Gestructureerd**
  - **Internet of Things** (IoT), waaronder data van verschillende sensoren, zoals temperatuur- of druksensoren, levert veel nuttige data op. Als een kantoorgebouw bijvoorbeeld is uitgerust met IoT-sensoren, kunnen we de verwarming en verlichting automatisch regelen om de kosten te beperken. 
  - **Enquêtes** die we gebruikers vragen in te vullen na een aankoop of een bezoek aan een website.
  - **Gedragsanalyse** kan ons bijvoorbeeld helpen begrijpen hoe ver een gebruiker een site verkent en wat doorgaans de reden is om de site te verlaten.
* **Ongestructureerd**
  - **Teksten** kunnen een rijke bron van inzichten zijn, zoals een algemene **sentimentscore**, of geëxtraheerde trefwoorden en semantische betekenis.
  - **Afbeeldingen** of **video**. Een video van een beveiligingscamera kan worden gebruikt om de verkeersdrukte op de weg te schatten en mensen te informeren over mogelijke files.
  - Webserver **logs** kunnen worden gebruikt om te achterhalen welke pagina's van onze site het vaakst worden bezocht en voor hoelang.
* Semigestructureerd
  - **Sociale netwerk** grafen kunnen waardevolle databronnen zijn voor informatie over de persoonlijkheid van gebruikers en hun mogelijke effectiviteit bij het verspreiden van informatie.
  - Als we een verzameling foto's van een feest hebben, kunnen we proberen **groepsdynamiek** data te verkrijgen door een graaf te maken van mensen die samen op foto's staan.

Door verschillende mogelijke databronnen te kennen, kun je nadenken over scenario's waarin data-sciencetechnieken kunnen worden toegepast om de situatie beter te begrijpen en bedrijfsprocessen te verbeteren. 

## Wat je met data kunt doen

In data science richten we ons op de volgende stappen van het datatraject:

<dl>
<dt>1) Dataverzameling</dt>
<dd>
De eerste stap is het verzamelen van de data. Hoewel dit vaak een eenvoudig proces kan zijn, zoals wanneer data vanuit een webapplicatie in een database terechtkomen, moeten we soms speciale technieken gebruiken. Data van IoT-sensoren kunnen bijvoorbeeld overweldigend zijn. Het is dan verstandig om bufferende eindpunten zoals IoT Hub te gebruiken om alle data te verzamelen voordat ze verder worden verwerkt.
</dd>
<dt>2) Dataopslag</dt>
<dd>
Het opslaan van data kan lastig zijn, vooral als het om big data gaat. Bij de keuze voor een opslagmethode is het verstandig rekening te houden met de manier waarop je de data later wilt bevragen. Er zijn verschillende manieren om data op te slaan:
<ul>
<li>Een relationele database slaat een verzameling tabellen op en gebruikt een speciale taal, SQL, om die te bevragen. Tabellen worden doorgaans ingedeeld in verschillende groepen, schema's genoemd. In veel gevallen moeten we de data vanuit hun oorspronkelijke vorm omzetten zodat ze in het schema passen.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">Een NoSQL</a> database, zoals <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>, dwingt geen schema's af voor data en maakt het mogelijk complexere data op te slaan, bijvoorbeeld hiërarchische JSON-documenten of grafen. NoSQL-databases beschikken echter niet over de uitgebreide querymogelijkheden van SQL en kunnen geen referentiële integriteit afdwingen: regels voor de structuur van data in tabellen en de relaties tussen tabellen.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Data Lake</a> opslag wordt gebruikt voor grote verzamelingen data in ruwe, ongestructureerde vorm. Data lakes worden vaak gebruikt bij big data, wanneer niet alle data op één machine passen en ze door een cluster van servers moeten worden opgeslagen en verwerkt. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> is een dataformaat dat vaak in combinatie met big data wordt gebruikt.</li> 
</ul>
</dd>
<dt>3) Dataverwerking</dt>
<dd>
Dit is het spannendste deel van het datatraject: de data worden vanuit hun oorspronkelijke vorm omgezet naar een vorm die kan worden gebruikt voor visualisatie/het trainen van modellen. Bij ongestructureerde data zoals tekst of afbeeldingen moeten we mogelijk AI-technieken gebruiken om <b>kenmerken</b> uit de data te halen en ze zo om te zetten naar een gestructureerde vorm.
</dd>
<dt>4) Visualisatie / Menselijke inzichten</dt>
<dd>
Om data te begrijpen, moeten we ze vaak visualiseren. Met veel verschillende visualisatietechnieken tot onze beschikking kunnen we de juiste weergave vinden om tot inzicht te komen. Een data scientist moet vaak met data "spelen", ze meerdere keren visualiseren en naar verbanden zoeken. We kunnen ook statistische technieken gebruiken om een hypothese te toetsen of een correlatie tussen verschillende gegevens aan te tonen.   
</dd>
<dt>5) Een voorspellend model trainen</dt>
<dd>
Omdat het uiteindelijke doel van data science is om beslissingen te kunnen nemen op basis van data, kunnen we de technieken van <a href="http://github.com/microsoft/ml-for-beginners">machine learning</a> gebruiken om een voorspellend model te bouwen. Dat model kunnen we vervolgens gebruiken om voorspellingen te doen met nieuwe datasets met vergelijkbare structuren.
</dd>
</dl>

Afhankelijk van de daadwerkelijke data kunnen sommige stappen natuurlijk ontbreken (bijvoorbeeld wanneer we de data al in de database hebben of wanneer we geen model hoeven te trainen), of kunnen sommige stappen meerdere keren worden herhaald (zoals dataverwerking).

## Digitalisering en digitale transformatie

In het afgelopen decennium begonnen veel bedrijven het belang van data bij het nemen van zakelijke beslissingen te begrijpen. Om de principes van data science op de bedrijfsvoering toe te passen, moet je eerst data verzamelen, oftewel bedrijfsprocessen omzetten naar digitale vorm. Dit heet **digitalisering**.  Het toepassen van data-sciencetechnieken op deze data om beslissingen te sturen, kan leiden tot aanzienlijke productiviteitsstijgingen (of zelfs een koerswijziging van het bedrijf), wat wordt aangeduid als **digitale transformatie**.

Laten we een voorbeeld bekijken. Stel dat we een cursus data science hebben (zoals deze) die we online aan studenten aanbieden, en dat we data science willen gebruiken om die te verbeteren. Hoe kunnen we dat doen?

We kunnen beginnen met de vraag: "Wat kan worden gedigitaliseerd?" De eenvoudigste manier is om te meten hoeveel tijd elke student nodig heeft om elke module af te ronden en de opgedane kennis te meten met een meerkeuzetoets aan het einde van elke module. Door de gemiddelde afrondingstijd over alle studenten te berekenen, kunnen we achterhalen welke modules de meeste problemen opleveren en eraan werken om die te vereenvoudigen.

> Je kunt aanvoeren dat deze aanpak niet ideaal is, omdat modules van lengte kunnen verschillen. Het is waarschijnlijk eerlijker om de tijd te delen door de lengte van de module (in aantal tekens), en die waarden met elkaar te vergelijken.

Wanneer we beginnen met het analyseren van de resultaten van meerkeuzetoetsen, kunnen we proberen te bepalen welke concepten studenten moeilijk begrijpen en die informatie gebruiken om de inhoud te verbeteren. Om dat te doen, moeten we toetsen zo ontwerpen dat elke vraag overeenkomt met een bepaald concept of kennisdeel.

Als we het nog ingewikkelder willen maken, kunnen we de tijd die voor elke module nodig is uitzetten tegen de leeftijdscategorie van de studenten. We kunnen ontdekken dat het voor sommige leeftijdscategorieën ongepast lang duurt om de module af te ronden, of dat studenten afhaken voordat ze deze hebben afgerond. Dit kan ons helpen leeftijdsaanbevelingen voor de module te geven en de ontevredenheid van mensen als gevolg van verkeerde verwachtingen te beperken.

## 🚀 Uitdaging

In deze uitdaging proberen we concepten te vinden die relevant zijn voor het vakgebied Data Science door teksten te bekijken. We nemen een Wikipedia-artikel over Data Science, downloaden en verwerken de tekst en maken vervolgens een woordwolk zoals deze:

![Woordwolk voor Data Science](../../../../translated_images/nl/ds_wordcloud.664a7c07dca57de0.webp)

Ga naar [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') om de code door te nemen. Je kunt de code ook uitvoeren en zien hoe alle gegevens in realtime worden getransformeerd. 

> Als je niet weet hoe je code uitvoert in een Jupyter Notebook, bekijk dan [dit artikel](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Quiz na het college](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Opdrachten

* **Taak 1**: Pas de bovenstaande code aan om verwante concepten te vinden voor de vakgebieden **Big Data** en **Machine Learning**
* **Taak 2**: [Denk na over Data Science-scenario's](assignment.md)

## Dankbetuigingen

Deze les is geschreven met ♥️ door [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->