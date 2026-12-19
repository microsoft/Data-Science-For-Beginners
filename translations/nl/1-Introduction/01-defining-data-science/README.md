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
Een cruciale overweging is <b>hoe je</b> de gegevens opslaat, d.w.z. hoe je ze zo structureert dat ze sneller kunnen worden verwerkt. Er zijn verschillende soorten databases die gestructureerde en ongestructureerde gegevens opslaan, die <a href="../../2-Working-With-Data/README.md">we in onze cursus zullen behandelen</a>.
</dd>
<dt>Big data</dt>
<dd>
Vaak moeten we zeer grote hoeveelheden gegevens met een relatief eenvoudige structuur opslaan en verwerken. Er zijn speciale benaderingen en hulpmiddelen om die gegevens op een computercluster op een gedistribueerde manier op te slaan en efficiënt te verwerken.
</dd>
<dt>Machine learning</dt>
<dd>
Een manier om gegevens te begrijpen is <b>een model te bouwen</b> dat een gewenste uitkomst kan voorspellen. Het ontwikkelen van modellen op basis van gegevens heet <b>machine learning</b>. Misschien wilt u eens kijken naar ons lesprogramma <a href="https://aka.ms/ml-beginners">Machine learning voor beginners</a> om er meer over te leren.
</dd>
<dt>Kunstmatige intelligentie</dt>
<dd>
Kunstmatige intelligentie (KI) ontwikkelt systemen die taken uitvoeren zoals redeneren, waarnemen en taal verwerken. Sommige benaderingen maken gebruik van geleerde modellen; andere van expliciete regels. Machine learning is een onderdeel van AI. Deze systemen kunnen helpen om gestructureerde informatie uit tekst of afbeeldingen te halen, maar hun voorspellingen tonen geen begrip zoals dat van mensen aan.
</dd>
<dt>Visualisatie</dt>
<dd>
Enorme hoeveelheden gegevens zijn voor mensen onbegrijpelijk, maar zodra we met die gegevens nuttige visualisaties maken, kunnen we ze beter begrijpen en conclusies trekken. Daarom is het belangrijk om veel manieren te kennen om informatie te visualiseren — iets wat we zullen behandelen in <a href="../../3-Data-Visualization/README.md">Sectie 3</a> van onze cursus. Aanverwante vakgebieden zijn ook <b>infographics</b>, en <b>mens-computerinteractie</b> in het algemeen. 
</dd>
</dl>

## Soorten data

Zoals we al hebben vermeld, is data overal. Het is nuttig onderscheid te maken tussen **gestructureerde** en **ongestructureerde** representaties. Gestructureerde data volgt een gedefinieerd schema, vaak in de vorm van een tabel of een verzameling tabellen. Ongestructureerde inhoud, zoals proza of een afbeelding, volgt niet rechtstreeks een tabellair schema. **Semigestructureerde** data maakt gebruik van kenmerken zoals benoemde velden of tags zonder noodzakelijkerwijs één vaste tabelindeling te delen. Een bestand kan elk van deze representaties bevatten.

| Gestructureerd                                                                   | Semigestructureerd                                                                                | Ongestructureerd                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Lijst met personen en hun telefoonnummers                                      | Wikipedia-pagina's met links                                                                     | Tekst van Encyclopaedia Britannica        |
| Temperatuur in alle kamers van een gebouw, elke minuut gedurende de afgelopen 20 jaar | Collectie wetenschappelijke artikelen in JSON-indeling, met auteurs, publicatiedatum en samenvatting | Bestandsdeling met bedrijfsdocumenten     |
| Aantal bezoekers dat per uur een gebouw binnenkomt                              | Internetpagina's                                                                                 | Afbeeldingen die met toestemming zijn gebruikt             |

## Waar vind je data?

Er zijn veel mogelijke databronnen en het is onmogelijk om ze allemaal op te sommen! Laten we echter enkele gebruikelijke bronnen noemen waar je data kunt vinden:

* **Gestructureerd**
  - **Internet of Things** (IoT), inclusief gegevens van verschillende sensoren, zoals temperatuur- of druksensoren, veel bruikbare gegevens oplevert. Bijvoorbeeld: als een kantoorgebouw is uitgerust met IoT-sensoren, kunnen we de verwarming en verlichting automatisch regelen om de kosten te minimaliseren. 
  - **Enquêtes** die we gebruikers vragen in te vullen na een aankoop of na een bezoek aan een website.
  - **Gedragsanalyse** kan bijvoorbeeld helpen begrijpen hoe diep een gebruiker een website verkent en wat de gebruikelijke reden is om de website te verlaten.
* **Ongestructureerd**
  - **Teksten** kunnen een rijke bron van inzichten zijn, zoals een algemene **sentimentscore**, of het extraheren van trefwoorden en semantische betekenis.
  - **Afbeeldingen** of **video**. Een video van een bewakingscamera kan worden gebruikt om het verkeer op de weg in te schatten en mensen te waarschuwen voor mogelijke files.
* **Semi-gestructureerd**
  - Webserver **logboeken**, zoals JSON-records, kunnen helpen het aantal verzoeken aan verschillende pagina's te tellen. Alleen aan de hand van het tijdstip van een verzoek weten we niet hoelang iemand een pagina heeft gelezen.
  - **Gegevens van sociale netwerken** kunnen verbindingen en interacties beschrijven. Ze geven geen uitsluitsel over iemands persoonlijkheid of bedoelingen. Verzamel en analyseer persoonsgegevens alleen voor een passend doel en met toestemming.

Door verschillende mogelijke databronnen te kennen, kun je nadenken over scenario's waarin data-sciencetechnieken kunnen worden toegepast om de situatie beter te begrijpen en bedrijfsprocessen te verbeteren. 

## Wat je met data kunt doen

In data science richten we ons op de volgende stappen van het datatraject:

<dl>
<dt>1) Gegevensverzameling</dt>
<dd>
De eerste stap is het verzamelen van de gegevens. In veel gevallen is dit een eenvoudig proces, zoals gegevens die vanuit een webtoepassing naar een database worden gestuurd. Soms moeten we echter speciale technieken gebruiken. Gegevens van IoT-sensoren kunnen bijvoorbeeld overweldigend zijn. Het is daarom verstandig om bufferende eindpunten, zoals IoT Hub, te gebruiken om alle gegevens te verzamelen voordat ze verder worden verwerkt.
</dd>
<dt>2) Gegevensopslag</dt>
<dd>
Gegevens opslaan kan een uitdaging zijn, vooral als we het over big data hebben. Bij het bepalen hoe je gegevens opslaat, is het verstandig om vooruit te denken over hoe je ze in de toekomst wilt opvragen. Gegevens kunnen op verschillende manieren worden opgeslagen:
<ul>
<li>Een relationele database slaat een verzameling tabellen op en gebruikt een speciale taal, SQL genaamd, om deze te bevragen. Tabellen worden doorgaans ingedeeld in verschillende groepen die schema's worden genoemd. Vaak moeten we de gegevens van hun oorspronkelijke vorm omzetten zodat ze in het schema passen.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> systemen kunnen documenten, sleutel-waardeparen, grafieken of andere modellen opslaan. Azure Cosmos DB for NoSQL slaat bijvoorbeeld JSON-documenten op en ondersteunt SQL-achtige query's. De validatie van schema's, joins en beperkingen voor relaties verschillen per product; een flexibel schema neemt de noodzaak om gegevens te valideren niet weg.</li>
<li>Een <a href="https://en.wikipedia.org/wiki/Data_lake">datalake</a> kan gestructureerde, semi-gestructureerde en ongestructureerde gegevens in hun oorspronkelijke of verwerkte vorm bevatten. Voor grote verzamelingen kan gedistribueerde verwerking nodig zijn. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, bijvoorbeeld, is een kolomgericht formaat voor gestructureerde tabelgegevens dat vaak in een datalake wordt opgeslagen.</li>
</ul>
</dd>
<dt>3) Gegevensverwerking</dt>
<dd>
Dit is het spannendste deel van de gegevensreis: hierbij worden gegevens omgezet van hun oorspronkelijke vorm naar een vorm die kan worden gebruikt voor visualisatie/modeltraining. Bij ongestructureerde gegevens, zoals tekst of afbeeldingen, moeten we mogelijk AI-technieken gebruiken om <b>kenmerken</b> uit de gegevens te halen en deze zo om te zetten naar een gestructureerde vorm.
</dd>
<dt>4) Visualisatie / Menselijke inzichten</dt>
<dd>
Om gegevens te begrijpen, moeten we ze vaak visualiseren. Verschillende visualisaties kunnen patronen, hiaten of verrassende waarden aan het licht brengen. Statistische technieken helpen hypotheses te toetsen en verbanden te kwantificeren, maar een waargenomen correlatie bewijst geen oorzakelijk verband.
</dd>
<dt>5) Een voorspellend model trainen</dt>
<dd>
Omdat het uiteindelijke doel van datawetenschap is om beslissingen te kunnen nemen op basis van gegevens, willen we misschien de technieken van <a href="http://github.com/microsoft/ml-for-beginners">Machine Learning</a> gebruiken om een voorspellend model te bouwen. Vervolgens kunnen we dit model gebruiken om voorspellingen te doen met nieuwe gegevenssets met een vergelijkbare structuur.
</dd>
</dl>

Afhankelijk van de daadwerkelijke data kunnen sommige stappen natuurlijk ontbreken (bijvoorbeeld wanneer we de data al in de database hebben of wanneer we geen model hoeven te trainen), of kunnen sommige stappen meerdere keren worden herhaald (zoals dataverwerking).

## Digitalisering en digitale transformatie

In het afgelopen decennium begonnen veel bedrijven het belang van data bij het nemen van zakelijke beslissingen te begrijpen. Om de principes van data science op de bedrijfsvoering toe te passen, moet je eerst data verzamelen, oftewel bedrijfsprocessen omzetten naar digitale vorm. Dit heet **digitalisering**.  Het toepassen van data-sciencetechnieken op deze data om beslissingen te sturen, kan leiden tot aanzienlijke productiviteitsstijgingen (of zelfs een koerswijziging van het bedrijf), wat wordt aangeduid als **digitale transformatie**.

Laten we een voorbeeld bekijken. Stel dat we een cursus data science hebben (zoals deze) die we online aan studenten aanbieden, en dat we data science willen gebruiken om die te verbeteren. Hoe kunnen we dat doen?

We kunnen beginnen met de vraag: "Wat kan worden gedigitaliseerd?" De eenvoudigste manier is om te meten hoeveel tijd elke student nodig heeft om elke module af te ronden en de opgedane kennis te meten met een meerkeuzetoets aan het einde van elke module. Door de gemiddelde afrondingstijd over alle studenten te berekenen, kunnen we achterhalen welke modules de meeste problemen opleveren en eraan werken om die te vereenvoudigen.

> Je kunt aanvoeren dat deze aanpak niet ideaal is, omdat modules van lengte kunnen verschillen. Het is waarschijnlijk eerlijker om de tijd te delen door de lengte van de module (in aantal tekens), en die waarden met elkaar te vergelijken.

Wanneer we beginnen met het analyseren van de resultaten van meerkeuzetoetsen, kunnen we proberen te bepalen welke concepten studenten moeilijk begrijpen en die informatie gebruiken om de inhoud te verbeteren. Om dat te doen, moeten we toetsen zo ontwerpen dat elke vraag overeenkomt met een bepaald concept of kennisdeel.

We kunnen voltooiingspatronen ook vergelijken tussen verschillende leeromstandigheden, zoals het type apparaat of de toegang tot een rustige studieplek, wanneer die informatie op passende wijze kan worden verzameld. De voltooiingstijd alleen meet geen vaardigheid: eerdere ervaring, toegankelijkheid, onderbrekingen en connectiviteit kunnen hier allemaal invloed op hebben. Combineer de metingen met vrijwillige feedback van cursisten voordat je de cursus aanpast, in plaats van cursisten uit te sluiten op basis van leeftijd of een andere demografische categorie.

## Leerdoelen en vereiste voorkennis

Je beschrijft het datawetenschapsproces, maakt onderscheid tussen een waarneming en een onderbouwde conclusie, en volgt een tekstvoorbeeld van gegevensverzameling tot visualisatie. Er is geen voorkennis van statistiek vereist; basiskennis van Python is handig voor het optionele notebook. Gebruik de centrale [installatiehandleiding](../../INSTALLATION.md).

Bepaal vóór het verzamelen van gegevens het doel, de benodigde toestemmingen en de bewaartermijn. Een nuttige analyse kan eindigen met een duidelijke visualisatie of een beslissing; het trainen van een voorspellend model is niet altijd nodig.

## 🚀 Uitdaging

### Installatie en verwacht resultaat

Volg de installatiehandleiding voor de hoofdmap [installatiehandleiding](../../INSTALLATION.md) en installeer de vereiste pakketten voordat je de kernel voor je notebook selecteert. Voer elk notebook uit vanuit de eigen map. Standaard is live toegang tot Wikipedia vereist; in het notebook wordt uitgelegd hoe je offline een opgeslagen HTML-artikel kunt opgeven met `WIKIPEDIA_HTML` als je offline bent. Een niet-beschikbaar artikel is een geblokkeerde ophaalstap, geen lege, succesvol uitgevoerde analyse.

Het notebook genereert niet-lege artikeltekst, keywordscores, een staafdiagram en een woordwolk onder `outputs` (of `COURSE_OUTPUT_DIR`). Het overschrijft nooit de bijgehouden illustratie. De [referentienotebook](solution/notebook.ipynb) analyseert Machine Learning; de rangschikking is afhankelijk van het opgehaalde artikel. Vergelijk ten minste drie woordgroepen en leg uit waarom een keywordscore geen wetenschappelijke conclusie is.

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