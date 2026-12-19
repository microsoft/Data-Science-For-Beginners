# Data science in de praktijk

| ![ Sketchnote door [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/20-DataScience-RealWorld.976976229ee11342.webp) |
| :--------------------------------------------------------------------------------------------------------------: |
|               Data Science in de praktijk - _Sketchnote door [@nitya](https://twitter.com/nitya)_               |

We zijn bijna aan het einde van deze leerreis!

We zijn begonnen met definities van data science en ethiek, hebben verschillende tools en technieken voor data-analyse en visualisatie verkend, de levenscyclus van data science besproken en gekeken naar het opschalen en automatiseren van data-scienceworkflows met clouddiensten. Je vraagt je dus waarschijnlijk af: _"Hoe vertaal ik al deze inzichten precies naar situaties uit de praktijk?"_

In deze les verkennen we toepassingen van data science in de praktijk, in verschillende sectoren, en gaan we in op specifieke voorbeelden uit onderzoek, digitale geesteswetenschappen en duurzaamheid. We bekijken mogelijkheden voor studentenprojecten en sluiten af met nuttige bronnen om je leerreis voort te zetten!

## Quiz voorafgaand aan de les

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ds/quiz/38)

## Data Science + industrie

Dankzij de democratisering van AI vinden ontwikkelaars het nu eenvoudiger om AI-gestuurde besluitvorming en inzichten op basis van data te ontwerpen en te integreren in gebruikerservaringen en ontwikkelworkflows. Hier zijn enkele voorbeelden van hoe data science wordt toegepast in toepassingen uit de praktijk in verschillende sectoren:

 * [Google Flu Trends](https://www.wired.com/2015/10/can-learn-epic-failure-google-flu-trends/) gebruikte data science om zoektermen te koppelen aan grieptrends. Hoewel de aanpak tekortkomingen had, vestigde die de aandacht op de mogelijkheden (en uitdagingen) van voorspellingen in de gezondheidszorg op basis van data.

 * [Voorspellingen van UPS-routes](https://www.technologyreview.com/2018/11/21/139000/how-ups-uses-ai-to-outsmart-bad-weather/) - legt uit hoe UPS data science en machine learning gebruikt om optimale bezorgroutes te voorspellen, rekening houdend met weersomstandigheden, verkeerspatronen, bezorgdeadlines en meer.

 * [Visualisatie van taxiroutes in NYC](http://chriswhong.github.io/nyctaxi/) - gegevens verzameld met behulp van [wetgeving inzake vrijheid van informatie](https://chriswhong.com/open-data/foil_nyc_taxi/) hielpen om een dag uit het leven van taxi's in NYC te visualiseren en inzicht te krijgen in hoe ze door de drukke stad navigeren, hoeveel ze verdienen en hoe lang ritten duren gedurende elke periode van 24 uur.

 * [Data Science Workbench van Uber](https://eng.uber.com/dsw/) - gebruikt gegevens (over ophaal- en afzetlocaties, ritduur, voorkeursroutes enzovoort,) verzameld uit miljoenen Uber-ritten *dagelijks* om een analysetool te bouwen die helpt bij beslissingen over prijzen, veiligheid, fraudedetectie en navigatie.

 * [Sportanalyse](https://towardsdatascience.com/scope-of-analytics-in-sports-world-37ed09c39860) - richt zich op _voorspellende analyses_ (van teams en spelers - denk aan [Moneyball](https://datasciencedegree.wisconsin.edu/blog/moneyball-proves-importance-big-data-big-ideas/) - en fanbeheer) en _datavisualisatie_ (dashboards voor teams en fans, wedstrijden enzovoort,) met toepassingen zoals talentenjacht, sportweddenschappen en voorraad-/en locatiebeheer.

 * [Data Science in de banksector](https://data-flair.training/blogs/data-science-in-banking/) - laat zien hoe waardevol data science is in de financiële sector, met toepassingen variërend van risicomodellering en fraudedetectie tot klantsegmentatie, realtimevoorspellingen en aanbevelingssystemen. Voorspellende analyses zijn ook bepalend voor belangrijke maatstaven zoals [kredietscores](https://dzone.com/articles/using-big-data-and-predictive-analytics-for-credit).

 * [Data Science in de gezondheidszorg](https://data-flair.training/blogs/data-science-in-healthcare/) - laat toepassingen zien zoals medische beeldvorming (bijv. MRI, röntgenfoto's, CT-scans), genomica (DNA-sequencing), geneesmiddelenontwikkeling (risicobeoordeling, voorspelling van succes), voorspellende analyses (patiëntenzorg en logistiek van benodigdheden), ziektebewaking en -preventie enzovoort.

![Toepassingen van Data Science in de praktijk](../../../../translated_images/nl/data-science-applications.4e5019cd8790ebac.webp) Afbeelding: [Data Flair: 6 geweldige toepassingen van Data Science ](https://data-flair.training/blogs/data-science-applications/)

De afbeelding toont andere domeinen en voorbeelden van het toepassen van data-sciencetechnieken. Wil je andere toepassingen verkennen? Bekijk dan de sectie [Herhaling en zelfstudie](?id=review-amp-self-study) hieronder.

## Data Science + onderzoek

| ![ Sketchnote door [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/20-DataScience-Research.da434814c51b4ef8.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Data Science en onderzoek - _Sketchnote door [@nitya](https://twitter.com/nitya)_              |

Hoewel toepassingen uit de praktijk vaak gericht zijn op grootschalig gebruik in de industrie, kunnen _onderzoeks_ toepassingen en projecten vanuit twee perspectieven nuttig zijn:

* _mogelijkheden voor innovatie_ - verken snel prototypen van geavanceerde concepten en test gebruikerservaringen voor toepassingen van de volgende generatie.
* _uitdagingen bij implementatie_ - onderzoek mogelijke schade of onbedoelde gevolgen van data-sciencetechnologieën in situaties uit de praktijk.

Voor studenten kunnen deze onderzoeksprojecten zowel leer- als samenwerkingsmogelijkheden bieden, waardoor je meer inzicht in het onderwerp krijgt en je bewustzijn van en betrokkenheid bij relevante mensen of teams die op interessante gebieden werken, worden vergroot. Hoe zien onderzoeksprojecten eruit en welke impact kunnen ze hebben?

Laten we één voorbeeld bekijken: de [MIT Gender Shades-studie](http://gendershades.org/overview.html) van Joy Buolamwini (MIT Media Labs) met een [invloedrijk onderzoeksartikel](http://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf) mede geschreven met Timnit Gebru (die toen bij Microsoft Research werkte) dat zich richtte op 

 * **Wat:** Het doel van het onderzoeksproject was om _vooroordelen in algoritmen en datasets voor geautomatiseerde gezichtsanalyses te evalueren_ op basis van gender en huidskleur. 
 * **Waarom:** Gezichtsanalyses worden gebruikt op gebieden zoals wetshandhaving, luchthavenbeveiliging en wervingssystemen - situaties waarin onjuiste classificaties (bijv. als gevolg van vooroordelen) mogelijk economische en sociale schade kunnen veroorzaken voor getroffen personen of groepen. Inzicht in (en het elimineren of verminderen van) vooroordelen is essentieel voor eerlijk gebruik.
 * **Hoe:** Onderzoekers constateerden dat bestaande benchmarks voornamelijk lichtere huidtinten omvatten en stelden een nieuwe dataset samen met (meer dan 1.000 afbeeldingen) die _evenwichtiger was_ wat betreft gender en huidskleur. De dataset werd gebruikt om de nauwkeurigheid van drie producten voor genderclassificatie te evalueren (van Microsoft, IBM en Face++). 

Uit de resultaten bleek dat de classificatie over het algemeen nauwkeurig was, maar dat de foutpercentages merkbaar verschilden tussen subgroepen: **verkeerde genderclassificaties** kwamen vaker voor bij vrouwen en mensen met een donkerdere huidskleur, wat op vooroordelen wees.

**Belangrijkste resultaten:** De aandacht werd gevestigd op het feit dat data science meer nodig heeft: _representatieve datasets_ (met evenwichtige subgroepen) en meer _inclusieve teams_ (met uiteenlopende achtergronden) om dergelijke vooroordelen eerder in AI-oplossingen te herkennen en te elimineren of te verminderen. Onderzoek zoals dit speelt ook een belangrijke rol bij het vaststellen van principes en werkwijzen voor _verantwoorde AI_ om de eerlijkheid van AI-producten en -processen te verbeteren.


**Wil je meer weten over relevant onderzoek bij Microsoft??** 

* Bekijk [onderzoeksprojecten van Microsoft Research](https://www.microsoft.com/research/research-area/artificial-intelligence/?facet%5Btax%5D%5Bmsr-research-area%5D%5B%5D=13556&facet%5Btax%5D%5Bmsr-content-type%5D%5B%5D=msr-project) op het gebied van kunstmatige intelligentie.
* Bekijk studentenprojecten van de [zomerschool Data Science van Microsoft Research](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/).
* Bekijk het project [Fairlearn](https://fairlearn.org/) en de initiatieven voor [verantwoorde AI](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) .



## Data Science + geesteswetenschappen

| ![ Sketchnote door [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/20-DataScience-Humanities.1d1a155f4d12a667.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Data Science en digitale geesteswetenschappen - _Sketchnote door [@nitya](https://twitter.com/nitya)_              |


Digitale geesteswetenschappen [zijn gedefinieerd](https://digitalhumanities.stanford.edu/about-dh-stanford) als een verzameling praktijken en benaderingen waarin computationele methoden worden gecombineerd met geesteswetenschappelijk onderzoek. [Projecten van Stanford](https://digitalhumanities.stanford.edu/projects) zoals _"geschiedenis herzien"_ en _"poëtisch denken"_ laten de verbanden zien tussen [digitale geesteswetenschappen en Data Science](https://digitalhumanities.stanford.edu/digital-humanities-and-data-science) - met nadruk op technieken zoals netwerkanalyse, informatievisualisatie en ruimtelijke en tekstanalyse. Die kunnen ons helpen historische en literaire datasets opnieuw te onderzoeken om nieuwe inzichten en perspectieven te verkrijgen.

*Wil je een project op dit gebied verkennen en verder uitwerken?*

Bekijk dan [Emily Dickinson en het metrum van stemming](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671), een historische verkenning door [Jen Looper](https://twitter.com/jenlooper). Je ontdekt hoe tekstanalyse ons kan helpen nieuwe vragen te stellen over bekende poëzie, zoals of sentimentscores verschillen tussen gedichten die met verschillende seizoenen worden geassocieerd. Een sentimentscore geeft weer hoe een model tekst interpreteert: de score stelt niet vast wat de mentale toestand van de auteur was en toont niet aan dat een seizoen een verandering in toon heeft veroorzaakt.

Gebruik de verkenning om deze levenscyclusfasen te bespreken, en beschouw de oudere configuratie van de dienst niet als actuele implementatie-instructies:

 * [`Data Acquisition`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#acquiring-the-dataset) - om een relevante dataset voor analyse te verzamelen. Mogelijkheden zijn onder andere een API gebruiken ( bijv. [Poetry DB API](https://poetrydb.org/index.html)) of webpagina's scrapen  (bijv. [Project Gutenberg](https://www.gutenberg.org/files/12242/12242-h/12242-h.htm)) met tools zoals [Scrapy](https://scrapy.org/).
 * [`Data Cleaning`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#clean-the-data) - legt uit hoe tekst kan worden opgemaakt, opgeschoond en vereenvoudigd met basistools zoals Visual Studio Code en Microsoft Excel.
 * [`Data Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#working-with-the-data-in-a-notebook) - legt uit hoe we de dataset vervolgens kunnen importeren in notebooks om die te analyseren met Python-pakketten (zoals pandas, numpy en matplotlib) om de gegevens te ordenen en te visualiseren.
 * [`Sentiment Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#sentiment-analysis-using-cognitive-services) - laat een historische integratie voor tekstanalyse zien. Vergelijk de uitvoer met menselijke interpretaties van de gedichten en denk na over de invloed van beeldspraak, historische context en selectiebias op de interpretatie.

Sentimentanalyse en opinieanalyse van Azure Language worden [op 31 maart 2029 buiten gebruik gesteld](https://learn.microsoft.com/azure/ai-services/language-service/sentiment-opinion-mining/overview). Volgens de richtlijnen voor de dienst kunnen nieuwe projecten terecht bij Microsoft Foundry. Zie voor een optionele introductie tot dat afzonderlijke onderwerp [Generatieve AI voor beginners](https://github.com/microsoft/generative-ai-for-beginners); in de cloudlessen van deze cursus wordt nog steeds Azure Machine Learning gebruikt.

Gebruik de lokale analyse- en visualisatietechnieken uit eerdere lessen om tekstpatronen te vergelijken, onzekerheden vast te leggen en een andere vraag voor te stellen. Voor deze bespreking is geen implementatie in de cloud nodig.

> Je kunt enkele tools uit de [toolkit voor digitale geesteswetenschappen](https://github.com/Digital-Humanities-Toolkit) gebruiken om deze onderzoekslijnen te verkennen


## Data Science + duurzaamheid

Gebruik voor deze opdracht de lessen over de levenscyclus en visualisatie om
een openbaar georuimtelijk voorbeeld te evalueren. Je legt een afgebakende zoekopdracht vast, interpreteert een
visualisatie en licht de beperkingen ervan toe. Je hebt alleen een browser nodig; de opdracht
biedt ook een offline alternatief voor kritische beoordeling als je de openbare dienst niet kunt gebruiken.

| ![ Sketchnote door [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/20-DataScience-Sustainability.d4097bc684431da6.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Data Science en duurzaamheid - _Sketchnote door [@nitya](https://twitter.com/nitya)_              |

De [Agenda 2030 voor duurzame ontwikkeling](https://sdgs.un.org/2030agenda) - aangenomen door alle leden van de Verenigde Naties in 2015 - omvat 17 doelen, waaronder doelen gericht op **de planeet beschermen** tegen aantasting en de gevolgen van klimaatverandering. Het initiatief [Microsoft Sustainability](https://www.microsoft.com/en-us/sustainability) ondersteunt deze doelen door te onderzoeken hoe technologische oplossingen kunnen bijdragen aan duurzamere toekomstscenario's, met [aandacht voor vier doelen](https://dev.to/azure/a-visual-guide-to-sustainable-software-engineering-53hh) - in 2030 koolstofnegatief en waterpositief zijn, geen afval produceren en de biodiversiteit bevorderen.

Om deze uitdagingen aan te pakken, zijn zorgvuldige keuzes nodig over schaal en bewijsmateriaal.
Begin met de openbare [Planetary Computer-catalogus](https://planetarycomputer.microsoft.com/catalog)
en [Explorer](https://planetarycomputer.microsoft.com/explore), niet met betaalde rekenkracht in een
omgeving. Met de [STAC API](https://planetarycomputer.microsoft.com/docs/reference/stac/)
kun je metadata zoeken op locatie en datum. STAC staat voor SpatioTemporal Asset
Catalog: een standaardmanier om te beschrijven waar en wanneer georuimtelijke waarnemingen beschikbaar zijn.

Bekijk als afgebakend voorbeeld
[Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2),
kies een klein gebied rond Seattle en een datumbereik in juli 2023, en geef één
scène weer. Noteer de collectie, de/item-ID, het gebied, de datums, de banden en de instellingen voor de weergave.
Bewolking, sensorresolutie, seizoen en de gekozen kleurschaal kunnen allemaal invloed hebben op
wat je kunt afleiden. Eén afbeelding bewijst geen klimaattrend.

De [opdracht](assignment.md) bevat een openbare metadataquery voor één item en een
lokaal alternatief ter illustratie. Voor geen van beide heb je een Azure-abonnement of een Hub-
account nodig. Lees de licentie en bronvermelding van elke collectie voordat je
materiaal kopieert; openbare toegang betekent niet dat voor elke dataset dezelfde hergebruikvoorwaarden gelden.
Grote rasterdownloads, verwerking en uitgaand dataverkeer kunnen nog steeds geld kosten.

Op 11 december 2026 gaf de openbare catalogus-API de metadata van het afgebakende voorbeeld terug, en
de bijbehorende `rendered_preview` PNG werd opgehaald en visueel gecontroleerd.
Dit bevestigt de openbare API-voorbeeldroute voor één scène, niet voor elke collectie of/de interactieve Explorer-interface. Catalogus-
Explorer-pagina's gaven de JavaScript/applicatieschil terug; dat alleen
bewijst niet dat de browserinteractie **werkt** . De
[Planetary Computer Hub is op 6 juni 2024 buiten gebruik gesteld](https://github.com/microsoft/PlanetaryComputer/discussions/347);
; in de aankondiging van de buitengebruikstelling wordt onderscheid gemaakt tussen die gehoste rekendienst en de openbare
gegevens en API's. Historische Hub-instructies zijn geen vereiste voor deze les.
  
Bedenk hoe je datavisualisatie kunt gebruiken om relevante inzichten op gebieden als klimaatverandering en ontbossing aan het licht te brengen of te versterken. Of bedenk hoe inzichten kunnen worden gebruikt om nieuwe gebruikerservaringen te creëren die gedragsverandering stimuleren voor een duurzamer leven. 

## Datawetenschap + studenten

We hebben het gehad over toepassingen in de praktijk binnen industrie en onderzoek, en voorbeelden van toepassingen van datawetenschap verkend in de digitale geesteswetenschappen en duurzaamheid. Hoe kun je als beginner in datawetenschap je vaardigheden ontwikkelen en je expertise delen?

Hier zijn enkele voorbeelden van studentenprojecten op het gebied van datawetenschap ter inspiratie.

 * [MSR-zomerschool voor datawetenschap](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/#!projects) met GitHub [projecten](https://github.com/msr-ds3) over onderwerpen zoals:
    - [Raciale vooringenomenheid bij het gebruik van geweld door de politie](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2019-replicating-an-empirical-analysis-of-racial-differences-in-police-use-of-force/) | [GitHub](https://github.com/msr-ds3/stop-question-frisk)
    - [Betrouwbaarheid van het metrosysteem van NYC](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2018-exploring-the-reliability-of-the-nyc-subway-system/) | [GitHub](https://github.com/msr-ds3/nyctransit)
 * [Digitalisering van materiële cultuur: onderzoek naar sociaaleconomische verdelingen in Sirkap](https://claremont.maps.arcgis.com/apps/Cascade/index.html?appid=bdf2aef0f45a4674ba41cd373fa23afc)- van [Ornella Altunyan](https://twitter.com/ornelladotcom) en het team van Claremont, met behulp van [ArcGIS StoryMaps](https://storymaps.arcgis.com/).

## 🚀 Uitdaging

Zoek naar artikelen met aanbevelingen voor datawetenschapsprojecten die geschikt zijn voor beginners, zoals [deze 50 themagebieden](https://www.upgrad.com/blog/data-science-project-ideas-topics-beginners/) of [deze 21 projectideeën](https://www.intellspot.com/data-science-project-ideas) of [deze 16 projecten met broncode](https://data-flair.training/blogs/data-science-project-ideas/) die je kunt ontleden en aanpassen. En vergeet niet te bloggen over je leertrajecten en je inzichten met ons allemaal te delen.

## Quiz na het college

## [Quiz na het college](https://ff-quizzes.netlify.app/en/ds/quiz/39)

## Terugblik en zelfstudie

Wil je meer toepassingen verkennen? Hier zijn enkele relevante artikelen:

 * [17 toepassingen en voorbeelden van datawetenschap](https://builtin.com/data-science/data-science-applications-examples) - juli 2021
 * [11 adembenemende toepassingen van datawetenschap in de praktijk](https://myblindbird.com/data-science-applications-real-world/) - mei 2021
 * [Datawetenschap in de praktijk](https://towardsdatascience.com/data-science-in-the-real-world/home) - artikelverzameling
 * [12 toepassingen van datawetenschap in de praktijk, met voorbeelden](https://www.scaler.com/blog/data-science-applications/) - mei 2024
 * Datawetenschap in: [Onderwijs](https://data-flair.training/blogs/data-science-in-education/), [Landbouw](https://data-flair.training/blogs/data-science-in-agriculture/), [Financiën](https://data-flair.training/blogs/data-science-in-finance/), [Films](https://data-flair.training/blogs/data-science-at-movies/), [Gezondheidszorg](https://onlinedegrees.sandiego.edu/data-science-health-care/) en meer.

## Opdracht

[Verken een dataset van de Planetary Computer](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->