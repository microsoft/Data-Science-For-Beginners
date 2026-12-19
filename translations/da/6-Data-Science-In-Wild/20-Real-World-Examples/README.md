# Datavidenskab i den virkelige verden

| ![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/20-DataScience-RealWorld.976976229ee11342.webp) |
| :--------------------------------------------------------------------------------------------------------------: |
|               Datavidenskab i den virkelige verden – _Sketchnote af [@nitya](https://twitter.com/nitya)_               |

Vi er næsten ved slutningen af denne læringsrejse!

Vi begyndte med definitioner af datavidenskab og etik, udforskede forskellige værktøjer og teknikker til dataanalyse og visualisering, gennemgik datavidenskabens livscyklus og så på, hvordan man skalerer og automatiserer arbejdsgange inden for datavidenskab ved hjælp af cloudtjenester. Så du tænker sikkert: _"Hvordan omsætter jeg helt præcist alt det, jeg har lært, til virkelige sammenhænge?"_

I denne lektion udforsker vi anvendelser af datavidenskab i den virkelige verden på tværs af brancher og ser nærmere på konkrete eksempler inden for forskning, digital humaniora og bæredygtighed. Vi ser på muligheder for studenterprojekter og afslutter med nyttige ressourcer, der kan hjælpe dig videre på din læringsrejse!

## Quiz før lektionen

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/38)

## Datavidenskab + erhvervslivet

Takket være demokratiseringen af AI har udviklere nu lettere ved at designe og integrere AI-drevet beslutningstagning og datadrevet indsigt i brugeroplevelser og udviklingsarbejdsgange. Her er nogle eksempler på, hvordan datavidenskab anvendes i praksis på tværs af brancher:

 * [Google Flu Trends](https://www.wired.com/2015/10/can-learn-epic-failure-google-flu-trends/) brugte datavidenskab til at sammenholde søgetermer med influenzatendenser. Selvom metoden havde mangler, øgede den bevidstheden om mulighederne (og udfordringerne) ved datadrevne forudsigelser inden for sundhedsvæsenet.

 * [UPS-ruteforudsigelser](https://www.technologyreview.com/2018/11/21/139000/how-ups-uses-ai-to-outsmart-bad-weather/) – forklarer, hvordan UPS bruger datavidenskab og maskinlæring til at forudsige optimale leveringsruter under hensyntagen til vejrforhold, trafikmønstre, leveringsfrister og meget mere.

 * [Visualisering af taxaruter i NYC](http://chriswhong.github.io/nyctaxi/) – data indsamlet ved hjælp af [love om aktindsigt](https://chriswhong.com/open-data/foil_nyc_taxi/) gjorde det muligt at visualisere en dag i NYC-taxiernes liv og hjalp os med at forstå, hvordan de navigerer rundt i den travle by, hvor mange penge de tjener, og hvor længe turene varer i løbet af hvert døgn.

 * [Ubers arbejdsbænk til datavidenskab](https://eng.uber.com/dsw/) – bruger data (om afhentnings- og afleveringssteder, turenes varighed, foretrukne ruter osv.) indsamlet fra millioner af Uber-ture *dagligt* til at udvikle et dataanalyseværktøj, der kan hjælpe med prisfastsættelse, sikkerhed, afsløring af svindel og navigationsbeslutninger.

 * [Sportsanalyse](https://towardsdatascience.com/scope-of-analytics-in-sports-world-37ed09c39860) – fokuserer på _prædiktiv analyse_ (analyse af hold og spillere – tænk på [Moneyball](https://datasciencedegree.wisconsin.edu/blog/moneyball-proves-importance-big-data-big-ideas/) – og administration af fans) samt _datavisualisering_ (dashboards for hold og fans, kampe osv.) med anvendelser som talentspejderarbejde, sportsvæddemål og lagerstyring/af arenaer.

 * [Datavidenskab i banksektoren](https://data-flair.training/blogs/data-science-in-banking/) – fremhæver værdien af datavidenskab i finansbranchen med anvendelser lige fra risikomodellering og afsløring af svindel til kundesegmentering, forudsigelser i realtid og anbefalingssystemer. Prædiktiv analyse ligger også til grund for vigtige mål som [kreditvurderinger](https://dzone.com/articles/using-big-data-and-predictive-analytics-for-credit).

 * [Datavidenskab i sundhedsvæsenet](https://data-flair.training/blogs/data-science-in-healthcare/) – fremhæver anvendelser som medicinsk billedbehandling (f.eks. MR, røntgen, CT-scanning), genomik (DNA-sekventering), lægemiddeludvikling (risikovurdering, forudsigelse af succes), prædiktiv analyse (patientpleje og forsyningslogistik), sygdomsovervågning og -forebyggelse osv.

![Anvendelser af datavidenskab i den virkelige verden](../../../../translated_images/da/data-science-applications.4e5019cd8790ebac.webp) Billedkilde: [Data Flair: 6 Amazing Data Science Applications ](https://data-flair.training/blogs/data-science-applications/)

Figuren viser andre områder og eksempler på anvendelse af datavidenskabelige teknikker. Vil du udforske flere anvendelser? Se afsnittet [Gennemgang og selvstudium](?id=review-amp-self-study) nedenfor.

## Datavidenskab + forskning

| ![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/20-DataScience-Research.da434814c51b4ef8.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Datavidenskab og forskning – _Sketchnote af [@nitya](https://twitter.com/nitya)_              |

Anvendelser i den virkelige verden fokuserer ofte på brug i stor skala i erhvervslivet, mens _forsknings_ anvendelser og projekter kan være nyttige fra to perspektiver:

* _innovationsmuligheder_ – udforsk hurtig prototyping af avancerede koncepter og afprøvning af brugeroplevelser til næste generations anvendelser.
* _udfordringer ved implementering_ – undersøg potentielle skader eller utilsigtede konsekvenser af datavidenskabelige teknologier i virkelige sammenhænge.

For studerende kan disse forskningsprojekter både give lærings- og samarbejdsmuligheder, som kan øge din forståelse af emnet og udvide dit kendskab til og engagement med relevante personer eller teams, der arbejder inden for områder, du interesserer dig for. Hvordan ser forskningsprojekter så ud, og hvordan kan de gøre en forskel?

Lad os se på et eksempel – [MIT Gender Shades Study](http://gendershades.org/overview.html) af Joy Buolamwini (MIT Media Labs) med en [banebrydende forskningsartikel](http://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf) skrevet sammen med Timnit Gebru (dengang hos Microsoft Research) der fokuserede på 

 * **Hvad:** Forskningsprojektets mål var at _evaluere skævheder i automatiserede ansigtsanalysealgoritmer og datasæt_ baseret på køn og hudtype. 
 * **Hvorfor:** Ansigtsanalyse bruges inden for områder som retshåndhævelse, lufthavnssikkerhed, rekrutteringssystemer og meget mere – sammenhænge, hvor unøjagtige klassifikationer (f.eks. på grund af skævheder) kan medføre potentiel økonomisk og social skade for berørte personer eller grupper. At forstå (og fjerne eller mindske) skævheder er afgørende for retfærdig anvendelse.
 * **Hvordan:** Forskerne indså, at eksisterende benchmarks hovedsageligt brugte personer med lysere hud, og sammensatte et nyt datasæt med (over 1.000 billeder) som var _mere afbalanceret_ med hensyn til køn og hudtype. Datasættet blev brugt til at evaluere nøjagtigheden af tre produkter til kønsklassifikation (fra Microsoft, IBM og Face++). 

Resultaterne viste, at selvom den samlede klassifikationsnøjagtighed var god, var der en tydelig forskel i fejlprocenter mellem forskellige undergrupper – med **forkert kønsklassifikation** der forekom oftere for kvinder eller personer med mørkere hud, hvilket tydede på skævheder.

**Vigtige resultater:** Øget bevidsthed om, at datavidenskab har brug for mere _repræsentative datasæt_ (afbalancerede undergrupper) og flere _inkluderende teams_ (med forskellige baggrunde) for at opdage og fjerne eller mindske sådanne skævheder tidligere i AI-løsninger. Forskningsindsatser som denne er også afgørende for, at mange organisationer kan fastlægge principper og praksisser for _ansvarlig AI_ med henblik på at forbedre retfærdigheden i deres AI-produkter og -processer.


**Vil du lære om relevant forskning hos Microsoft?** 

* Se [Microsoft Research Projects](https://www.microsoft.com/research/research-area/artificial-intelligence/?facet%5Btax%5D%5Bmsr-research-area%5D%5B%5D=13556&facet%5Btax%5D%5Bmsr-content-type%5D%5B%5D=msr-project) om kunstig intelligens.
* Udforsk studenterprojekter fra [Microsoft Research Data Science Summer School](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/).
* Se [Fairlearn](https://fairlearn.org/) -projektet og [Responsible AI](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) -initiativerne.



## Datavidenskab + humaniora

| ![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/20-DataScience-Humanities.1d1a155f4d12a667.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Datavidenskab og digital humaniora – _Sketchnote af [@nitya](https://twitter.com/nitya)_              |


Digital humaniora [er blevet defineret](https://digitalhumanities.stanford.edu/about-dh-stanford) som "en samling praksisser og tilgange, der kombinerer beregningsmetoder med humanistisk forskning". [Projekter fra Stanford](https://digitalhumanities.stanford.edu/projects) som _"at genstarte historien"_ og _"poetisk tænkning"_ illustrerer forbindelsen mellem [digital humaniora og datavidenskab](https://digitalhumanities.stanford.edu/digital-humanities-and-data-science) – med vægt på teknikker som netværksanalyse, informationsvisualisering samt rumlig analyse og tekstanalyse, der kan hjælpe os med at genbesøge historiske og litterære datasæt for at udlede ny indsigt og nye perspektiver.

*Vil du udforske og videreudvikle et projekt inden for dette område?*

Se ["Emily Dickinson and the Meter of Mood"](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671), en historisk gennemgang af [Jen Looper](https://twitter.com/jenlooper). Den undersøger, hvordan tekstanalyse kan hjælpe os med at stille nye spørgsmål om velkendte digte, for eksempel om sentimentværdier varierer mellem digte, der forbindes med forskellige årstider. En sentimentværdi beskriver en models fortolkning af tekst: Den fastslår ikke forfatterens mentale tilstand og viser ikke, at en årstid har forårsaget en ændring i tonen.

Brug gennemgangen til at drøfte disse faser i livscyklussen i stedet for at betragte den ældre tjenesteopsætning som aktuelle instruktioner til implementering:

 * [`Data Acquisition`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#acquiring-the-dataset) – til at indsamle et relevant datasæt til analyse. Mulighederne omfatter brug af en API ( f.eks. [Poetry DB API](https://poetrydb.org/index.html)) eller scraping af websider  (f.eks. [Project Gutenberg](https://www.gutenberg.org/files/12242/12242-h/12242-h.htm)) med værktøjer som [Scrapy](https://scrapy.org/).
 * [`Data Cleaning`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#clean-the-data) – forklarer, hvordan tekst kan formateres, renses og forenkles ved hjælp af grundlæggende værktøjer som Visual Studio Code og Microsoft Excel.
 * [`Data Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#working-with-the-data-in-a-notebook) – forklarer, hvordan vi nu kan importere datasættet til "Notebooks" til analyse ved hjælp af Python-pakker (som pandas, numpy og matplotlib) for at organisere og visualisere dataene.
 * [`Sentiment Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#sentiment-analysis-using-cognitive-services) – viser en historisk integration af tekstanalyse. Sammenlign dens resultater med menneskers læsning af digtene, og overvej, hvordan billedsprog, historisk kontekst og udvælgelsesskævhed påvirker fortolkningen.

Sentimentanalyse og meningsudvinding i Azure Language [udgår den 31. marts 2029](https://learn.microsoft.com/azure/ai-services/language-service/sentiment-opinion-mining/overview). Vejledningen til tjenesten henviser nye projekter til Microsoft Foundry. Se [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)for en valgfri introduktion til dette særskilte emne; kursets cloudlektioner bruger fortsat klassisk Azure Machine Learning.

Brug teknikkerne til lokal analyse og visualisering fra tidligere lektioner til at sammenligne tekstmønstre, dokumentere usikkerhed og foreslå et andet spørgsmål. Det er ikke nødvendigt at implementere noget i skyen i forbindelse med denne drøftelse.

> Du kan bruge nogle af værktøjerne i [værktøjskassen til digital humaniora](https://github.com/Digital-Humanities-Toolkit) til at udforske disse undersøgelsesmuligheder


## Datavidenskab + bæredygtighed

Brug i denne aktivitet det, du har lært om livscyklussen og visualisering, til at evaluere
et offentligt geospatialt eksempel. Du skal registrere en afgrænset forespørgsel, fortolke en
visualisering og forklare dens begrænsninger. En browser er nok; opgaven
tilbyder også en offlinebaseret kritisk gennemgang, hvis den offentlige tjeneste ikke kan bruges.

| ![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/20-DataScience-Sustainability.d4097bc684431da6.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Datavidenskab og bæredygtighed – _Sketchnote af [@nitya](https://twitter.com/nitya)_              |

Den [2030-dagsorden for bæredygtig udvikling](https://sdgs.un.org/2030agenda) – vedtaget af alle FN's medlemslande i 2015 – fastlægger 17 mål, herunder mål med fokus på **beskyttelse af planeten** mod forringelse og virkningerne af klimaændringer. Microsofts [bæredygtighedsinitiativ](https://www.microsoft.com/en-us/sustainability) understøtter disse mål ved at undersøge, hvordan teknologiske løsninger kan bidrage til en mere bæredygtig fremtid med [fokus på 4 mål](https://dev.to/azure/a-visual-guide-to-sustainable-software-engineering-53hh) – at være CO₂-negativ, vandpositiv, affaldsfri og biodivers inden 2030.

Det kræver omhyggelige valg af skala og dokumentation at løse disse udfordringer.
Begynd med den offentlige [Planetary Computer Catalog](https://planetarycomputer.microsoft.com/catalog)
og [Explorer](https://planetarycomputer.microsoft.com/explore), ikke en betalt beregnings
platform. STAC API'et [STAC API](https://planetarycomputer.microsoft.com/docs/reference/stac/)
lader dig søge i metadata efter sted og dato. STAC står for SpatioTemporal Asset
Catalog: en standardiseret måde at beskrive, hvor og hvornår geospatiale observationer findes.

Undersøg som et afgrænset eksempel
[Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2),
vælg et lille område omkring Seattle og et datointerval i juli 2023, og gengiv én
scene. Notér samlingens/element-id, område, datoer, bånd og valgte gengivelsesindstillinger.
Skydække, sensoropløsning, årstid og den valgte farveskala kan alle påvirke
hvad du kan udlede. Et enkelt billede dokumenterer ikke en klimatendens.

Opgaven [opgaven](assignment.md) indeholder en offentlig metadataforespørgsel med ét element og en
lokal illustrationsløsning. Ingen af delene kræver et Azure-abonnement eller en Hub-konto.
Læs licensen for hver samling og krediter udbyderen, før du kopierer
materialer; offentlig adgang betyder ikke, at alle datasæt har de samme vilkår for genbrug.
Store rasterdownloads, behandling og dataoverførsel kan stadig koste penge.

Den 11. december 2026 returnerede den offentlige katalog-API metadataene for det afgrænsede eksempel,
og dets `rendered_preview` PNG-fil blev hentet og inspiceret visuelt.
Det bekræfter forhåndsvisning via den offentlige API for denne ene scene/– ikke for alle samlinger eller
den interaktive Explorer-brugerflade. Catalog/Explorer-siderne returnerede deres JavaScript
applikationsskal; det alene **validerer ikke** browserinteraktion. Planetary Computer Hub
[lukkede den 6. juni 2024](https://github.com/microsoft/PlanetaryComputer/discussions/347);
; meddelelsen om lukningen skelner mellem den hostede beregningstjeneste og de offentlige
data og API'er. Historiske instruktioner til Hub er ikke en forudsætning for denne lektion.
  
Overvej, hvordan du kan bruge datavisualisering til at synliggøre eller fremhæve relevante indsigter inden for områder som klimaforandringer og skovrydning. Eller overvej, hvordan indsigter kan bruges til at skabe nye brugeroplevelser, der motiverer adfærdsændringer med henblik på en mere bæredygtig livsstil. 

## Datavidenskab + studerende

Vi har talt om anvendelser i den virkelige verden inden for erhvervslivet og forskning og set på eksempler på anvendelse af datavidenskab inden for digital humaniora og bæredygtighed. Så hvordan kan du udvikle dine færdigheder og dele din ekspertise som nybegynder inden for datavidenskab?

Her er nogle eksempler på studenterprojekter inden for datavidenskab, som kan inspirere dig.

 * [MSR Data Science Summer School](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/#!projects) med GitHub [projekter](https://github.com/msr-ds3) om emner som:
    - [Racemæssig bias i politiets magtanvendelse](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2019-replicating-an-empirical-analysis-of-racial-differences-in-police-use-of-force/) | [GitHub](https://github.com/msr-ds3/stop-question-frisk)
    - [New Yorks metrosystems pålidelighed](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2018-exploring-the-reliability-of-the-nyc-subway-system/) | [GitHub](https://github.com/msr-ds3/nyctransit)
 * [Digitalisering af materiel kultur: Undersøgelse af socioøkonomiske fordelinger i Sirkap](https://claremont.maps.arcgis.com/apps/Cascade/index.html?appid=bdf2aef0f45a4674ba41cd373fa23afc)– af [Ornella Altunyan](https://twitter.com/ornelladotcom) og teamet på Claremont, med brug af [ArcGIS StoryMaps](https://storymaps.arcgis.com/).

## 🚀 Udfordring

Søg efter artikler, der anbefaler datavidenskabsprojekter, som er velegnede til begyndere – såsom [disse 50 emneområder](https://www.upgrad.com/blog/data-science-project-ideas-topics-beginners/) eller [disse 21 projektidéer](https://www.intellspot.com/data-science-project-ideas) eller [disse 16 projekter med kildekode](https://data-flair.training/blogs/data-science-project-ideas/) som du kan analysere og bygge videre på. Og glem ikke at blogge om dine læringsforløb og dele dine indsigter med os alle.

## Quiz efter forelæsningen

## [Quiz efter forelæsningen](https://ff-quizzes.netlify.app/en/ds/quiz/39)

## Gennemgang og selvstudium

Vil du udforske flere anvendelsesområder? Her er nogle relevante artikler:

 * [17 anvendelser og eksempler på datavidenskab](https://builtin.com/data-science/data-science-applications-examples) – juli 2021
 * [11 imponerende anvendelser af datavidenskab i den virkelige verden](https://myblindbird.com/data-science-applications-real-world/) – maj 2021
 * [Datavidenskab i den virkelige verden](https://towardsdatascience.com/data-science-in-the-real-world/home) – artikelsamling
 * [12 anvendelser af datavidenskab i den virkelige verden med eksempler](https://www.scaler.com/blog/data-science-applications/) – maj 2024
 * Datavidenskab inden for: [Uddannelse](https://data-flair.training/blogs/data-science-in-education/), [Landbrug](https://data-flair.training/blogs/data-science-in-agriculture/), [Finans](https://data-flair.training/blogs/data-science-in-finance/), [Film](https://data-flair.training/blogs/data-science-at-movies/), [Sundhedspleje](https://onlinedegrees.sandiego.edu/data-science-health-care/) og meget mere.

## Opgave

[Udforsk et Planetary Computer-datasæt](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->