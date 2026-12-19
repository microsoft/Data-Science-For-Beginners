# Inleiding tot data-ethiek

|![ Sketchnote van [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Ethiek in datawetenschap - _Sketchnote van [@nitya](https://twitter.com/nitya)_ |

---

We zijn allemaal dat burgers die in een gedataficeerde wereld leven.

Datamarktplaatsen stellen organisaties in staat datasets uit te wisselen. Als **appontwikkelaars**, kunnen we datagestuurde inzichten en algoritmegestuurde automatisering integreren in gebruikerservaringen, maar beschikbaarheid betekent niet dat er toestemming is, of dat de gegevens van goede kwaliteit of geschikt zijn. We moeten ook rekening houden met mogelijke schade wanneer algoritmen op grote schaal worden gebruikt.

Voor **datawetenschappers**, maken grote verzamelingen persoonlijke en gedragsgegevens gedetailleerde profilering mogelijk. Zulke profielen kunnen beslissingen beïnvloeden zonder dat mensen begrijpen hoe. Dit roept vragen op over privacy, autonomie, geïnformeerde toestemming en of het überhaupt nodig is de gegevens te verzamelen. De principes hier zijn niet afhankelijk van een specifieke prognose van de wereldwijde hoeveelheid data.

Data-ethiek is een _noodzakelijke waarborg_ voor datawetenschap en engineering, die ons helpt mogelijke schade en onbedoelde gevolgen te beperken. De volgende illustratie van Gartner uit 2020 is een historisch voorbeeld van de belangstelling in de sector voor deze kwesties, geen actuele prognose.

![Gartners hypecyclus voor AI - 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

In deze les verkennen we het boeiende vakgebied data-ethiek: van kernbegrippen en uitdagingen tot casestudy's en toegepaste AI-concepten zoals governance. Deze helpen een ethische cultuur tot stand te brengen in teams en organisaties die met data en AI werken.




## Leerdoelen en vereiste voorkennis

Bouw voort op het datawetenschapsproces uit les 01 om betrokkenen te identificeren, ethische kwesties te onderscheiden van juridische bevindingen en praktische waarborgen voor te stellen. Programmeren of een account is niet nodig. Historische voorbeelden illustreren principes; het is geen actueel juridisch advies.

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Basisdefinities

Laten we beginnen met de basisbegrippen.

Het woord 'ethiek' komt van het [Griekse woord 'ethikos'](https://en.wikipedia.org/wiki/Ethics) (en de stam 'ethos') dat betekent _karakter of morele aard_. 

**Ethiek** gaat over de gedeelde waarden en morele principes die ons gedrag in de samenleving bepalen. Ethiek is niet gebaseerd op wetten, maar op
algemeen aanvaarde normen van wat 'goed en fout' is. Ethische overwegingen kunnen echter wel invloed hebben op initiatieven voor corporate governance en overheidsregelgeving die naleving aantrekkelijker maken.

**Data-ethiek** is een [nieuwe tak van de ethiek](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) die 'morele vraagstukken met betrekking tot _data, algoritmen en bijbehorende praktijken_". Hierbij ligt de nadruk van **"data"** op handelingen rond het genereren, vastleggen, beheren, verwerken, verspreiden, delen en gebruiken van data; die van **"algoritmen"** op AI, agents, machine learning en robots; en die van **"praktijken"** op onderwerpen zoals verantwoorde innovatie, programmeren, hacken en ethische gedragscodes.'

**Toegepaste ethiek** is de [praktische toepassing van morele overwegingen](https://en.wikipedia.org/wiki/Applied_ethics). Het is het proces waarbij ethische kwesties in _handelingen, producten en processen in de echte wereld_, worden onderzocht en vervolgens corrigerende maatregelen worden genomen om deze in overeenstemming te houden met onze ethische waarden.

**Een ethische cultuur** draait om het [_in de praktijk brengen van_ toegepaste ethiek](https://hbr.org/2019/05/how-to-design-an-ethical-organization) om ervoor te zorgen dat onze ethische principes en praktijken consistent en op schaal in de hele organisatie worden toegepast. In een succesvolle ethische cultuur worden organisatiebrede ethische principes vastgelegd, zinvolle stimulansen voor naleving geboden en ethische normen versterkt door gewenst gedrag op elk niveau van de organisatie aan te moedigen en te bevorderen.


## Ethische concepten

In dit onderdeel bespreken we concepten zoals **gedeelde waarden** (principes) en **ethische uitdagingen** (vraagstukken) op het gebied van data-ethiek, en bekijken we **casestudy's** die je helpen deze concepten in praktijksituaties te begrijpen.

### 1. Ethische principes

Elke strategie voor data-ethiek begint met het vaststellen van _ethische principes_ — de 'gedeelde waarden' die aanvaardbaar gedrag beschrijven en richting geven aan naleving binnen onze data- en AI-projecten. Je kunt deze op individueel of teamniveau vaststellen. De meeste grote organisaties beschrijven ze echter in een _ethisch AI-_ missieverklaring of raamwerk dat op bedrijfsniveau is vastgesteld en consequent door alle teams wordt nageleefd.

**Voorbeeld:** De missieverklaring van [Verantwoorde AI](https://www.microsoft.com/en-us/ai/responsible-ai) van Microsoft luidt: _"Wij zetten ons in voor de ontwikkeling van AI op basis van ethische principes waarbij mensen vooropstaan"_ — daarin worden de volgende 6 ethische principes genoemd:

![Verantwoorde AI bij Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Laten we deze principes kort bekijken. _Transparantie_ en _verantwoordingsplicht_ zijn fundamentele waarden waarop andere principes voortbouwen. Laten we daarmee beginnen:

* [**Verantwoordingsplicht**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) maakt professionals _verantwoordelijk_ voor hun data- en AI-activiteiten en voor de naleving van deze ethische principes.
* [**Transparantie**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) zorgt ervoor dat data- en AI-handelingen _begrijpelijk_ (interpreteerbaar) zijn voor gebruikers, door uit te leggen wat er achter beslissingen zit en waarom.
* [**Eerlijkheid**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) — richt zich erop dat AI _alle mensen_ eerlijk behandelt en eventuele systemische of impliciete sociaal-technische vooroordelen in data en systemen aanpakt.
* [**Betrouwbaarheid en veiligheid**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) — zorgen ervoor dat AI zich _consistent_ gedraagt volgens vastgestelde waarden, en mogelijke schade of onbedoelde gevolgen beperkt.
* [**Privacy en beveiliging**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) — draait om inzicht in de herkomst van data en het bieden van _gegevensprivacy en bijbehorende bescherming_ aan gebruikers.
* [**Inclusiviteit**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) — draait om het bewust ontwerpen van AI-oplossingen en het aanpassen ervan aan een _breed scala aan menselijke behoeften_ en mogelijkheden.

> 🚨 Bedenk hoe jouw missieverklaring voor data-ethiek eruit zou kunnen zien. Bekijk de ethische AI-raamwerken van andere organisaties. Hier zijn voorbeelden van [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles), en [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Welke gedeelde waarden hebben ze gemeen? Hoe hangen deze principes samen met het AI-product of de sector waarin ze actief zijn?

### 2. Ethische uitdagingen

Zodra we ethische principes hebben vastgesteld, is de volgende stap om onze data- en AI-handelingen te evalueren en te kijken of ze overeenkomen met die gedeelde waarden. Denk aan je handelingen binnen twee categorieën: _gegevensverzameling_ en _algoritmeontwerp_. 

Bij gegevensverzameling hebben handelingen waarschijnlijk betrekking op **persoonsgegevens** of persoonlijk identificeerbare informatie (PII) over identificeerbare levende personen. Dit omvat [diverse soorten niet-persoonlijke gegevens](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) die _gezamenlijk_ een persoon identificeren. Ethische uitdagingen kunnen te maken hebben met _gegevensprivacy_, _eigenaarschap van gegevens_, en aanverwante onderwerpen zoals _geïnformeerde toestemming_ en _intellectuele-eigendomsrechten_ van gebruikers.

Bij algoritmeontwerp gaat het om het verzamelen en beheren van **datasets**, en deze vervolgens te gebruiken om **datamodellen** te trainen en in te zetten die uitkomsten voorspellen of beslissingen automatiseren in praktijksituaties. Ethische uitdagingen kunnen voortkomen uit _vertekening in datasets_, _problemen met_ de datakwaliteit _oneerlijkheid_ en _onjuiste voorstelling_ in algoritmen, waaronder problemen die systemisch van aard zijn.

In beide gevallen wijzen ethische uitdagingen op situaties waarin onze handelingen in conflict kunnen komen met onze gedeelde waarden. Om deze kwesties op te sporen, te beperken, te minimaliseren of weg te nemen, moeten we morele ja-/of-neevragen stellen over onze handelingen en zo nodig corrigerende maatregelen nemen. Laten we enkele ethische uitdagingen en de morele vragen die ze oproepen bekijken:


#### 2.1 Eigenaarschap van gegevens

Bij gegevensverzameling gaat het vaak om persoonsgegevens waarmee de betrokkenen kunnen worden geïdentificeerd. [Eigenaarschap van gegevens](https://permission.io/blog/data-ownership) draait om _zeggenschap_ en [_gebruikersrechten_](https://permission.io/blog/data-ownership) met betrekking tot het creëren, verwerken en verspreiden van gegevens. 

De morele vragen die we moeten stellen zijn: 

 * Wie is eigenaar van de gegevens? (de gebruiker of de organisatie)
 * Welke rechten hebben betrokkenen? (bijv.: inzage, verwijdering, overdraagbaarheid)
 * Welke rechten hebben organisaties? (bijv.: kwaadwillige gebruikersbeoordelingen corrigeren)

#### 2.2 Geïnformeerde toestemming

[Geïnformeerde toestemming](https://legaldictionary.net/informed-consent/) houdt in dat gebruikers instemmen met een handeling, (zoals gegevensverzameling,) met _volledig begrip_ van relevante feiten, waaronder het doel, mogelijke risico's en alternatieven. 

Vragen om hierbij te onderzoeken:

 * Heeft de gebruiker ((de betrokkene)) toestemming gegeven voor het vastleggen en gebruiken van gegevens?
 * Begreep de gebruiker voor welk doel die gegevens werden vastgelegd?
 * Begreep de gebruiker de mogelijke risico's van diens deelname?

#### 2.3 Intellectueel eigendom

[Intellectueel eigendom](https://en.wikipedia.org/wiki/Intellectual_property) verwijst naar immateriële creaties die voortkomen uit menselijk initiatief en die _economische waarde kunnen hebben_ voor personen of bedrijven. 

Vragen om hierbij te onderzoeken:

 * Hadden de verzamelde gegevens economische waarde voor een gebruiker of bedrijf?
 * Heeft de **gebruiker** hier intellectueel eigendom?
 * Heeft de **organisatie** hier intellectueel eigendom?
 * Als deze rechten bestaan, hoe beschermen we ze dan?

#### 2.4 Gegevensprivacy

[Gegevensprivacy](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) of informatieprivacy verwijst naar het beschermen van de privacy van gebruikers en hun identiteit met betrekking tot persoonlijk identificeerbare informatie. 

Vragen om hierbij te onderzoeken:

 * Zijn de (persoonsgegevens) van gebruikers beveiligd tegen hacks en lekken?
 * Zijn gegevens van gebruikers alleen toegankelijk voor bevoegde gebruikers en in bevoegde situaties?
 * Blijft de anonimiteit van gebruikers behouden wanneer gegevens worden gedeeld of verspreid?
 * Kan iemand opnieuw worden geïdentificeerd door deze dataset aan andere informatie te koppelen?


#### 2.5 Recht om vergeten te worden

Het [recht om vergeten te worden](https://en.wikipedia.org/wiki/Right_to_be_forgotten) of [recht op gegevenswissing](https://www.gdpreu.org/right-to-be-forgotten/) biedt gebruikers aanvullende bescherming van persoonsgegevens. Het geeft gebruikers met name het recht om onder bepaalde omstandigheden te verzoeken dat persoonsgegevens uit zoekresultaten op internet en andere locaties worden verwijderd, _in specifieke omstandigheden_ — zodat ze online met een schone lei kunnen beginnen en niet op eerdere handelingen worden afgerekend.

Vragen om hierbij te onderzoeken:

 * Kan een betrokkene via het systeem om verwijdering van gegevens verzoeken?
 * Moet het intrekken van toestemming door een gebruiker automatisch tot verwijdering leiden?
 * Zijn gegevens zonder toestemming of op onrechtmatige wijze verzameld?
 * Voldoen we aan de overheidsvoorschriften voor gegevensprivacy?


#### 2.6 Vertekening in datasets

Vertekening in datasets of [selectiebias](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) betreft het selecteren van een _niet-representatieve_ subset van gegevens voor algoritmeontwikkeling, waardoor uitkomsten mogelijk oneerlijk zijn voor diverse groepen. Soorten vertekening zijn onder meer selectie- of steekproefbias, vrijwilligersbias en instrumentbias. 

Vragen om hierbij te onderzoeken:

 * Hebben we een representatieve groep betrokkenen geworven?
 * Hebben we onze verzamelde of samengestelde dataset op verschillende vormen van vertekening getest?
 * Kunnen we gevonden vertekeningen beperken of verwijderen?

#### 2.7 Datakwaliteit

[Datakwaliteit](https://lakefs.io/data-quality-testing/) betreft de validiteit van de samengestelde dataset die wordt gebruikt om onze algoritmen te ontwikkelen. We controleren of kenmerken en records voldoen aan de eisen voor de nauwkeurigheid en consistentie die voor ons AI-doel nodig zijn.

Vragen om hierbij te onderzoeken:

 * Hebben we geldige _kenmerken_ vastgelegd voor onze gebruikssituatie?
 * Zijn gegevens _consistent_ vastgelegd uit diverse gegevensbronnen?
 * Is de dataset _volledig_ voor diverse omstandigheden of scenario's?
 * Is informatie _nauwkeurig_ vastgelegd en geeft deze de werkelijkheid weer?

#### 2.8 Eerlijkheid van algoritmen

[Eerlijkheid van algoritmen](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) beoordeelt of het algoritmeontwerp systematisch discrimineert tegen specifieke subgroepen van betrokkenen, wat kan leiden tot [mogelijke schade](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) bij de _toewijzing_ (waarbij middelen aan die groep worden onthouden) en de _kwaliteit van de dienstverlening_ (waarbij AI voor sommige subgroepen minder nauwkeurig is dan voor andere). 

Vragen om hierbij te onderzoeken:

 * Hebben we de nauwkeurigheid van het model voor diverse subgroepen en omstandigheden geëvalueerd?
 * Hebben we het systeem onderzocht op mogelijke schade, (bijv. stereotypering)?
 * Kunnen we gegevens aanpassen of modellen opnieuw trainen om vastgestelde schade te beperken?

Bekijk bronnen zoals [checklists voor AI-eerlijkheid](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) om meer te weten te komen.

#### 2.9 Onjuiste voorstelling

[Een onjuiste voorstelling van gegevens](https://www.sciencedirect.com/topics/computer-science/misrepresentation) houdt in dat we nagaan of we inzichten uit eerlijk gerapporteerde gegevens op misleidende wijze presenteren om een gewenst verhaal te ondersteunen. 

Vragen om hierbij te onderzoeken:

 * Rapporteren we onvolledige of onjuiste gegevens?
 * Visualiseren we gegevens op een manier die tot misleidende conclusies leidt?
 * Gebruiken we selectieve statistische technieken om uitkomsten te manipuleren?
 * Zijn er alternatieve verklaringen die tot een andere conclusie kunnen leiden?

#### 2.10 Vrije keuze

De [illusie van vrije keuze](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) doet zich voor wanneer 'keuzearchitecturen' in systemen beslisalgoritmen gebruiken om mensen richting een voorkeursuitkomst te sturen, terwijl het lijkt alsof ze opties en zeggenschap hebben. Deze [dark patterns](https://www.darkpatterns.org/) kunnen gebruikers sociale en economische schade berokkenen. Omdat beslissingen van gebruikers gedragsprofielen beïnvloeden, kunnen deze handelingen toekomstige keuzes sturen en de impact van deze schade vergroten of verlengen.

Vragen om hierbij te onderzoeken:

 * Begreep de gebruiker wat de gevolgen waren van die keuze?
 * Was de gebruiker op de hoogte van (alternatieve) keuzes en de voor- en nadelen van elke keuze?
 * Kan de gebruiker een geautomatiseerde of beïnvloede keuze later ongedaan maken?

### 3. Casestudy's

Om deze ethische uitdagingen in een realistische context te plaatsen, is het nuttig om casestudy's te bekijken die de mogelijke schade en gevolgen voor individuen en de samenleving belichten wanneer dergelijke ethische schendingen over het hoofd worden gezien. 

Hier zijn enkele voorbeelden:

| Ethische uitdaging | Casestudy  | 
|--- |--- |
| **Geïnformeerde toestemming** | 1972 - [Tuskegee Syphilis Study](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) - Afro-Amerikaanse mannen die aan het onderzoek deelnamen, kregen gratis medische zorg beloofd _maar werden misleid_ door onderzoekers die de deelnemers niet informeerden over hun diagnose of over de beschikbaarheid van een behandeling. Veel deelnemers overleden en hun partners of kinderen werden getroffen; het onderzoek duurde 40 jaar. | 
| **Gegevensprivacy** |  2007 - De [Netflix data prize](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) stelde onderzoekers _10 miljoen geanonimiseerde filmbeoordelingen van 50.000 klanten ter beschikking_ om aanbevelingsalgoritmen te helpen verbeteren. Onderzoekers konden de geanonimiseerde gegevens echter koppelen aan persoonsgegevens in _externe datasets_ (bijvoorbeeld IMDb-reacties) - waardoor sommige Netflix-abonnees effectief opnieuw konden worden geïdentificeerd.|
| **Verzamelingsbias**  | 2013 - De stad Boston [ontwikkelde Street Bump](https://www.boston.gov/transportation/street-bump), een app waarmee inwoners kuilen konden melden, zodat de stad betere gegevens over wegen kreeg om problemen op te sporen en te verhelpen. Mensen met lagere inkomens hadden echter [minder toegang tot auto's en telefoons](https://hbr.org/2013/04/the-hidden-biases-in-big-data), waardoor problemen met hun wegen in deze app onzichtbaar bleven. Ontwikkelaars werkten samen met academici aan _gelijke toegang en digitale kloven_ als kwesties van eerlijkheid. |
| **Algoritmische eerlijkheid** | 2018 - De [Gender Shades-studie](http://gendershades.org/overview.html) mat verschillen in foutpercentages tussen de onderzochte groepen op basis van huidskleur en binair gender bij commerciële classificatiesystemen. Afzonderlijke klachten over de Apple Card in 2019 leidden tot zorgen over eerlijkheid; het [onderzoek van de toezichthouder in New York in 2021](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) vond **geen** bewijs van onwettige discriminatie, maar stelde tekortkomingen vast op het gebied van transparantie en klantenservice. Maak onderscheid tussen een beschuldiging, een gemeten verschil en een juridische vaststelling. |
| **Onjuiste weergave van gegevens** | 2020 - Het [ministerie van Volksgezondheid van Georgia publiceerde COVID-19-grafieken](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) die burgers leken te misleiden over trends in bevestigde gevallen doordat de x-as niet chronologisch was geordend. Dit is een voorbeeld van misleiding met behulp van visualisatietrucs. |
| **Illusie van vrije keuze** | 2020 - De leerapp [ABCmouse betaalde $10 miljoen dollar om een FTC-klacht te schikken](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) waarin werd gesteld dat ouders vastzaten aan abonnementen die ze niet konden opzeggen. Dit is een voorbeeld van duistere patronen in keuzeomgevingen, waarbij gebruikers richting mogelijk schadelijke keuzes werden gestuurd. |
| **Gegevensprivacy en gebruikersrechten** | 2021 - Berichtgeving over [gegevens van meer dan 530 miljoen Facebook-gebruikers die openbaar waren gemaakt](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) riep vragen op over meldingen en transparantie. Dit was niet de oorzaak van de afzonderlijke [2019 $schikking van 5 miljard dollar met de FTC over privacy](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Maak onderscheid tussen gedocumenteerde gebeurtenissen, juridische vaststellingen en je eigen ethische beoordeling. |

Wil je meer casestudy's bekijken? Bekijk dan deze bronnen:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - ethische dilemma's in uiteenlopende sectoren. 
* [cursus Data Science Ethics](https://www.coursera.org/learn/data-science-ethics#syllabus) - belangrijke casestudy's worden besproken.
* [Waar het mis is gegaan](https://deon.drivendata.org/examples/) - de deon-checklist met voorbeelden

> 🚨 Denk na over de casestudy's die je hebt gezien: heb je in je leven een vergelijkbare ethische uitdaging meegemaakt of ben je erdoor getroffen? Kun je minstens één andere casestudy bedenken die een van de ethische uitdagingen illustreert die we in dit onderdeel hebben besproken?

## Toegepaste ethiek

We hebben het gehad over ethische concepten, uitdagingen en casestudy's in realistische contexten. Maar hoe beginnen we met _het toepassen van_ ethische principes en praktijken in onze projecten? En hoe _maken we deze praktijken operationeel_ voor beter bestuur? Laten we enkele praktische oplossingen verkennen: 

### 1. Professionele gedragscodes

Professionele gedragscodes bieden organisaties een mogelijkheid om leden te 'stimuleren' hun ethische principes en missie te ondersteunen. Codes zijn _morele richtlijnen_ voor professioneel gedrag, die werknemers of leden helpen beslissingen te nemen die aansluiten bij de principes van hun organisatie. Ze zijn slechts zo effectief als de vrijwillige naleving door leden; veel organisaties bieden echter extra beloningen en sancties om naleving te stimuleren.

Voorbeelden zijn:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Ethische code
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) Gedragscode (opgericht in 2013)
 * [ACM-ethische code en gedragscode voor beroepsbeoefenaars](https://www.acm.org/code-of-ethics) (sinds 1993)

> 🚨 Ben je lid van een beroepsorganisatie voor engineering of data science? Bekijk de website om te zien of de organisatie een professionele ethische code heeft vastgelegd. Wat zegt die over haar ethische principes? Hoe 'stimuleert' de organisatie haar leden om de code te volgen?

### 2. Ethische checklists

Terwijl professionele codes het vereiste _ethische gedrag_ van beroepsbeoefenaars vastleggen, [hebben ze bekende beperkingen](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) op het gebied van handhaving, vooral bij grootschalige projecten. Daarom [pleiten veel experts op het gebied van data science voor checklists](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), die **principes aan praktijken kunnen koppelen** op een meer eenduidige en uitvoerbare manier. 

Checklists zetten vragen om in taken met de antwoorden 'ja' of/'nee' die operationeel kunnen worden gemaakt, zodat ze kunnen worden bijgehouden als onderdeel van standaardwerkprocessen voor productreleases. 

Voorbeelden zijn:

 * [Deon](https://deon.drivendata.org/) - een algemene checklist voor data-ethiek, opgesteld op basis van [aanbevelingen uit de sector](https://deon.drivendata.org/#checklist-citations) met een opdrachtregelprogramma voor eenvoudige integratie.
 * [Checklist voor privacy-audits](https://cyber.harvard.edu/ecommerce/privacyaudit.html) - biedt algemene richtlijnen voor de omgang met informatie, vanuit het perspectief van juridische en maatschappelijke risico's.
 * [Checklist voor AI-eerlijkheid](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) - opgesteld door AI-professionals om de invoering en integratie van eerlijkheidscontroles in AI-ontwikkelcycli te ondersteunen.
 * [22 vragen over ethiek in data en AI](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) - een opener raamwerk, bedoeld als eerste verkenning van ethische kwesties bij ontwerp, implementatie en organisatie.

### 3. Ethische regelgeving

Ethiek gaat over het vaststellen van gedeelde waarden en vrijwillig het juiste doen _op vrijwillige basis_. **Naleving** gaat over _het volgen van de wet_ waar en voor zover die is vastgelegd. **Bestuur** omvat in brede zin alle manieren waarop organisaties te werk gaan om ethische principes af te dwingen en de geldende wetten na te leven.

Tegenwoordig kent bestuur binnen organisaties twee vormen. Ten eerste gaat het om het vaststellen van **principes voor ethische AI** en het invoeren van praktijken om de toepassing ervan in alle AI-gerelateerde projecten binnen de organisatie te operationaliseren. Ten tweede gaat het om naleving van alle door overheden opgelegde **regelgeving inzake gegevensbescherming** in de regio's waar de organisatie actief is.

Voorbeelden van regelgeving inzake gegevensbescherming en privacy:

 * `1974`, [Amerikaanse Privacywet](https://www.justice.gov/opcl/privacy-act-1974) - regelt de _federale overheid._ verzameling, het gebruik en de verstrekking van persoonsgegevens.
 * `1996`, [Amerikaanse wet op de overdraagbaarheid en verantwoording van zorgverzekeringen (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) - beschermt persoonsgegevens over gezondheid.
 * `1998`, [Amerikaanse wet op de online privacybescherming van kinderen (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) - beschermt de gegevensprivacy van kinderen jonger dan 13 jaar.
 * `2018`, [Algemene verordening gegevensbescherming (AVG)](https://gdpr-info.eu/) - voorziet in gebruikersrechten, gegevensbescherming en privacy.
 * `2018`, [California Consumer Privacy Act (CCPA)](https://www.oag.ca.gov/privacy/ccpa) geeft consumenten meer _rechten_ op hun (persoonlijke) gegevens.
 * `2021`, de Chinese [Wet bescherming persoonsgegevens](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) werd aangenomen en trad op 1 november 2021 in werking. Dit is een historische mijlpaal, geen overzicht van alle huidige verplichtingen. Raadpleeg de wet en de richtlijnen van de toezichthouder die van toepassing zijn op jouw rechtsgebied en de betreffende datum.

> 🚨 De Europese Unie heeft de AVG vastgesteld (Algemene verordening gegevensbescherming) blijft tegenwoordig een van de invloedrijkste privacyregels. Wist je dat deze ook [acht gebruikersrechten](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) vastlegt om de digitale privacy en persoonsgegevens van burgers te beschermen? Lees welke rechten dit zijn en waarom ze belangrijk zijn.


### 4. Ethische cultuur

Merk op dat er nog altijd een ongrijpbare kloof bestaat tussen _naleving_ (genoeg doen om 'de letter van de wet' te volgen) en het aanpakken van [systemische problemen](https://www.coursera.org/learn/data-science-ethics/home/week/4) (zoals verstarring, informatieasymmetrie en ongelijke verdeling) die kunnen bijdragen aan de inzet van AI als wapen. 

Voor het laatste is nodig: [samenwerken aan het vormgeven van ethische culturen](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) die emotionele banden en consistente, gedeelde waarden opbouwen _binnen organisaties_ en in de sector. Dit vraagt om meer [geformaliseerde data-ethiekculturen](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) binnen organisaties, zodat _iedereen_ de [Andon-koord kan trekken](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (om al vroeg in het proces ethische zorgen aan te kaarten) en zodat _ethische beoordelingen_ (bijvoorbeeld bij aanwerving) een kerncriterium vormen bij de samenstelling van teams voor AI-projecten.

---

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Herhaling en zelfstudie 

Cursussen en boeken helpen bij het begrijpen van belangrijke ethische concepten en uitdagingen, terwijl casestudy's en hulpmiddelen helpen bij het toepassen van ethische praktijken in de praktijk. Hier zijn enkele bronnen om mee te beginnen.

* [Machine Learning For Beginners](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) - les over eerlijkheid, van Microsoft.
* [Principes van verantwoordelijke AI](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) - gratis leertraject van Microsoft Learn.
* [Ethics and Data Science](https://resources.oreilly.com/examples/0636920203964) - e-book van O'Reilly (M. Loukides, H. Mason e.a.)
* [Data Science Ethics](https://www.coursera.org/learn/data-science-ethics#syllabus) - online cursus van de University of Michigan.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - casestudy's van de University of Texas.

## Opdracht

[Schrijf een casestudy over data-ethiek](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->