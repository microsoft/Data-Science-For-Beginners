# Introduktion til dataetik

|![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Dataetik inden for datavidenskab – _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

---

Vi er alle databorgere, der lever i en dataficeret verden.

Datamarkedspladser gør det muligt for organisationer at udveksle datasæt. Som **appudviklere**, kan vi integrere datadrevet indsigt og algoritmestyret automatisering i brugeroplevelser, men tilgængelighed betyder ikke, at vi har tilladelse, eller at dataene er af tilstrækkelig kvalitet eller egnede. Vi skal også overveje mulige skadevirkninger, når algoritmer bruges i stor skala.

For **dataforskere**, gør store samlinger af personoplysninger og adfærdsdata detaljeret profilering mulig. Sådanne profiler kan påvirke beslutninger, uden at folk forstår hvordan. Det rejser spørgsmål om privatliv, autonomi, informeret samtykke og om det overhovedet er nødvendigt at indsamle dataene. Principperne her afhænger ikke af en bestemt prognose for den globale datamængde.

Dataetik er _nødvendige værn_ for datavidenskab og ingeniørarbejde, der hjælper os med at minimere mulige skadevirkninger og utilsigtede konsekvenser. Den følgende Gartner-illustration fra 2020 er et historisk eksempel på branchens interesse for disse spørgsmål, ikke en aktuel prognose.

![Gartners hypecyklus for AI – 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

I denne lektion udforsker vi det fascinerende område dataetik – fra grundlæggende begreber og udfordringer til casestudier og anvendte AI-begreber som styring – som hjælper med at skabe en etisk kultur i teams og organisationer, der arbejder med data og AI.




## Læringsmål og forudsætninger

Byg videre på datavidenskabsprocessen fra lektion 01 for at identificere berørte personer, skelne etiske hensyn fra juridiske vurderinger og foreslå praktiske sikkerhedsforanstaltninger. Programmering eller en konto er ikke påkrævet. Historiske eksempler illustrerer principper; de er ikke aktuel juridisk rådgivning.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Grundlæggende definitioner

Lad os begynde med at forstå den grundlæggende terminologi.

Ordet »etik« stammer fra det [græske ord »ethikos«](https://en.wikipedia.org/wiki/Ethics) (og dets rod »ethos«) som betyder _karakter eller moralsk natur_. 

**Etik** handler om de fælles værdier og moralske principper, der styrer vores adfærd i samfundet. Etik bygger ikke på love, men på
alment accepterede normer for, hvad der er »rigtigt og forkert«. Etiske overvejelser kan dog påvirke initiativer inden for virksomhedsledelse og offentlige regler, som skaber større incitament til at overholde reglerne.

**Dataetik** er en [ny gren af etikken](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) der »undersøger og vurderer moralske problemer knyttet til _data, algoritmer og tilhørende praksisser_". Her fokuserer **"data"** på handlinger knyttet til generering, registrering, kuratering, behandling, formidling, deling og brug, **"algoritmer"** på AI, agenter, maskinlæring og robotter, og **"praksisser"** på emner som ansvarlig innovation, programmering, hacking og etiske kodekser.

**Anvendt etik** er den [praktiske anvendelse af moralske overvejelser](https://en.wikipedia.org/wiki/Applied_ethics). Det er processen, hvor man undersøger etiske problemstillinger i _handlinger, produkter og processer i den virkelige verden_, og derefter træffer korrigerende foranstaltninger for at holde dem i overensstemmelse med vores etiske værdier.

**Etisk kultur** handler om at [_omsætte_ anvendt etik til praksis](https://hbr.org/2019/05/how-to-design-an-ethical-organization) for at sikre, at vores etiske principper og praksisser indføres konsekvent og i stor skala i hele organisationen. Velfungerende etiske kulturer fastlægger etiske principper for hele organisationen, giver meningsfulde incitamenter til at overholde dem og styrker etiske normer ved at fremme og understøtte ønsket adfærd på alle niveauer i organisationen.


## Etiske begreber

I dette afsnit ser vi på begreber som **fælles værdier** (principper) og **etiske udfordringer** (og problemer) inden for dataetik – og undersøger **casestudier** som hjælper dig med at forstå disse begreber i virkelige sammenhænge.

### 1. Etiske principper

Enhver dataetikstrategi begynder med at definere _etiske principper_ – de »fælles værdier«, der beskriver acceptabel adfærd og vejleder handlinger i overensstemmelse med reglerne i vores data- og AI-projekter. Man kan fastlægge dem på individ- eller teamniveau. De fleste store organisationer beskriver dem dog i en _etisk AI-_ missionserklæring eller ramme, der fastlægges på virksomhedsniveau og håndhæves konsekvent på tværs af alle teams.

**Eksempel:** Microsofts [Ansvarlig AI-](https://www.microsoft.com/en-us/ai/responsible-ai) missionserklæring lyder: _"Vi er forpligtet til at fremme AI med udgangspunkt i etiske principper, der sætter mennesker først"_ – og identificerer seks etiske principper i nedenstående ramme:

![Ansvarlig AI hos Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Lad os kort se nærmere på disse principper. _Gennemsigtighed_ og _ansvarlighed_ er grundlæggende værdier, som de øvrige principper bygger på – så lad os begynde dér:

* [**Ansvarlighed**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) gør fagfolk _ansvarlige_ for deres data- og AI-aktiviteter og for at overholde disse etiske principper.
* [**Gennemsigtighed**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) sikrer, at handlinger med data og AI er _forståelige_ (fortolkelige) for brugerne, og forklarer hvad der ligger bag beslutningerne, og hvorfor de træffes.
* [**Retfærdighed**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) – handler om at sikre, at AI behandler _alle mennesker_ retfærdigt og tager hånd om systemiske eller implicitte sociotekniske skævheder i data og systemer.
* [**Pålidelighed og sikkerhed**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – sikrer, at AI opfører sig _konsekvent_ i overensstemmelse med fastlagte værdier og minimerer mulige skadevirkninger eller utilsigtede konsekvenser.
* [**Privatliv og sikkerhed**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – handler om at forstå dataenes oprindelse og give brugerne _beskyttelse af personoplysninger og relaterede værn_ .
* [**Inklusion**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – handler om at udforme AI-løsninger med omtanke og tilpasse dem, så de imødekommer en _bred vifte af menneskelige behov_ og evner.

> 🚨 Overvej, hvordan din missionserklæring for dataetik kunne se ud. Undersøg andre organisationers rammer for etisk AI – her er eksempler fra [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles), og [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Hvilke fælles værdier har de? Hvordan hænger disse principper sammen med det AI-produkt eller den branche, de arbejder med?

### 2. Etiske udfordringer

Når vi har fastlagt etiske principper, er næste skridt at vurdere vores handlinger med data og AI for at se, om de stemmer overens med de fælles værdier. Overvej dine handlinger i to kategorier: _dataindsamling_ og _algoritmedesign_. 

Ved dataindsamling vil handlingerne sandsynligvis omfatte **personoplysninger** eller personhenførbare oplysninger (PII) om identificerbare, levende personer. Det omfatter [forskellige typer ikke-personhenførbare data](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) som _samlet set_ kan identificere en person. Etiske udfordringer kan handle om _databeskyttelse_, _dataejerskab_, og relaterede emner som _informeret samtykke_ og _immaterielle rettigheder_ for brugerne.

Ved algoritmedesign vil handlingerne omfatte indsamling og kuratering af **datasæt**, og derefter brug af dem til at træne og udrulle **datamodeller** der forudsiger resultater eller automatiserer beslutninger i virkelige sammenhænge. Etiske udfordringer kan opstå som følge af _skævheder i datasæt_, _datakvalitets-_ problemer, _uretfærdighed_ og _forkert fremstilling_ i algoritmer – herunder problemer, der er systemiske af natur.

I begge tilfælde peger etiske udfordringer på områder, hvor vores handlinger kan komme i konflikt med vores fælles værdier. For at opdage, afbøde, minimere eller fjerne disse problemer skal vi stille moralske »ja/eller nej«-spørgsmål om vores handlinger og derefter træffe korrigerende foranstaltninger efter behov. Lad os se på nogle etiske udfordringer og de moralske spørgsmål, de rejser:


#### 2.1 Dataejerskab

Dataindsamling omfatter ofte personoplysninger, der kan identificere de registrerede. [Dataejerskab](https://permission.io/blog/data-ownership) handler om _kontrol_ og [_brugerrettigheder_](https://permission.io/blog/data-ownership) i forbindelse med oprettelse, behandling og formidling af data. 

De moralske spørgsmål, vi skal stille, er: 

 * Hvem ejer dataene? (brugeren eller organisationen)
 * Hvilke rettigheder har de registrerede? (f.eks. adgang, sletning, dataportabilitet)
 * Hvilke rettigheder har organisationer? (f.eks. at rette ondsindede brugeranmeldelser)

#### 2.2 Informeret samtykke

[Informeret samtykke](https://legaldictionary.net/informed-consent/) betegner, at brugere accepterer en handling (som f.eks. dataindsamling) med en _fuld forståelse_ af relevante forhold, herunder formålet, mulige risici og alternativer. 

Her kan man undersøge følgende spørgsmål:

 * Har brugeren (den registrerede) givet tilladelse til indsamling og brug af data?
 * Forstod brugeren, hvad formålet var med at indsamle dataene?
 * Forstod brugeren de mulige risici ved sin deltagelse?

#### 2.3 Immateriel ejendom

[Immateriel ejendom](https://en.wikipedia.org/wiki/Intellectual_property) henviser til immaterielle frembringelser, der er resultatet af menneskelig indsats, og som kan _have økonomisk værdi_ for enkeltpersoner eller virksomheder. 

Her kan man undersøge følgende spørgsmål:

 * Havde de indsamlede data økonomisk værdi for en bruger eller virksomhed?
 * Har **brugeren** en immateriel rettighed her?
 * Har **organisationen** en immateriel rettighed her?
 * Hvis disse rettigheder findes, hvordan beskytter vi dem?

#### 2.4 Databeskyttelse

[Databeskyttelse](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) eller informationsbeskyttelse handler om at bevare brugernes privatliv og beskytte deres identitet i forbindelse med personhenførbare oplysninger. 

Her kan man undersøge følgende spørgsmål:

 * Er brugernes (person-) oplysninger beskyttet mod hacking og datalæk?
 * Er brugernes data kun tilgængelige for autoriserede brugere og i tilladte sammenhænge?
 * Bevares brugernes anonymitet, når data deles eller formidles?
 * Kan nogen genidentificeres ved at sammenkæde dette datasæt med andre oplysninger?


#### 2.5 Retten til at blive glemt

Retten [til at blive glemt](https://en.wikipedia.org/wiki/Right_to_be_forgotten) eller [retten til sletning](https://www.gdpreu.org/right-to-be-forgotten/) giver brugerne yderligere beskyttelse af personoplysninger. Konkret giver den brugerne ret til at anmode om sletning eller fjernelse af personoplysninger fra internetsøgninger og andre steder, _under visse omstændigheder_ – så de kan begynde på en frisk online uden at blive holdt ansvarlige for tidligere handlinger.

Her kan man undersøge følgende spørgsmål:

 * Giver systemet de registrerede mulighed for at anmode om sletning?
 * Bør tilbagetrækning af brugerens samtykke udløse automatisk sletning?
 * Blev data indsamlet uden samtykke eller på ulovlig vis?
 * Overholder vi myndighedernes regler om databeskyttelse?


#### 2.6 Skævheder i datasæt

Skævheder i datasæt eller [indsamlingsskævhed](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) handler om at vælge en _ikke-repræsentativ_ delmængde af data til algoritmeudvikling, hvilket kan skabe uretfærdige resultater for forskellige grupper. Typer af skævhed omfatter udvælgelses- eller stikprøveskævhed, frivilligskævhed og instrumentskævhed. 

Her kan man undersøge følgende spørgsmål:

 * Rekrutterede vi et repræsentativt udvalg af registrerede?
 * Testede vi vores indsamlede eller kuraterede datasæt for forskellige skævheder?
 * Kan vi afbøde eller fjerne eventuelle skævheder, vi har fundet?

#### 2.7 Datakvalitet

[Datakvalitet](https://lakefs.io/data-quality-testing/) handler om gyldigheden af det kuraterede datasæt, der bruges til at udvikle vores algoritmer, og om at kontrollere, hvorvidt funktioner og dataposter opfylder kravene til den nøjagtighed og konsistens, som vores AI-formål kræver.

Her kan man undersøge følgende spørgsmål:

 * Registrerede vi gyldige _funktioner_ til vores anvendelsestilfælde?
 * Blev data registreret _konsekvent_ på tværs af forskellige datakilder?
 * Er datasættet _komplet_ under forskellige forhold eller scenarier?
 * Gengiver de registrerede oplysninger _virkeligheden præcist_ ?

#### 2.8 Algoritmisk retfærdighed

[Algoritmisk retfærdighed](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) undersøger, om algoritmens udformning systematisk diskriminerer mod bestemte undergrupper af registrerede, hvilket kan føre til [mulige skadevirkninger](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) i forbindelse med _fordeling_ (hvor en gruppe nægtes eller fratages ressourcer) og _servicekvalitet_ (hvor AI er mindre nøjagtig for nogle undergrupper end for andre). 

Her kan man undersøge følgende spørgsmål:

 * Evaluerede vi modellens nøjagtighed for forskellige undergrupper og forhold?
 * Granskede vi systemet for mulige skadevirkninger (f.eks. stereotyper)?
 * Kan vi revidere data eller genoptræne modeller for at afbøde de identificerede skadevirkninger?

Undersøg ressourcer som [tjeklister for AI-retfærdighed](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) for at få mere at vide.

#### 2.9 Forkert fremstilling

[Forkert fremstilling af data](https://www.sciencedirect.com/topics/computer-science/misrepresentation) handler om at spørge, om vi på vildledende vis formidler indsigt fra data, der er rapporteret ærligt, for at understøtte en ønsket fortælling. 

Her kan man undersøge følgende spørgsmål:

 * Rapporterer vi ufuldstændige eller unøjagtige data?
 * Visualiserer vi data på en måde, der fører til vildledende konklusioner?
 * Bruger vi udvalgte statistiske metoder til at manipulere resultater?
 * Findes der alternative forklaringer, som kan føre til en anden konklusion?

#### 2.10 Frit valg

Illusionen om [frit valg](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) opstår, når systemers »valgsarkitekturer« bruger beslutningsalgoritmer til at påvirke folk til at vælge et foretrukket resultat, samtidig med at det ser ud, som om de har valgmuligheder og kontrol. Disse [mørke mønstre](https://www.darkpatterns.org/) kan påføre brugerne social og økonomisk skade. Da brugernes beslutninger påvirker adfærdsprofiler, kan disse handlinger potentielt forme fremtidige valg og forstærke eller forlænge skadevirkningerne.

Her kan man undersøge følgende spørgsmål:

 * Forstod brugeren konsekvenserne af at træffe det valg?
 * Var brugeren bekendt med (alternative) valgmuligheder og fordele og ulemper ved hver af dem?
 * Kan brugeren senere omgøre et automatiseret eller påvirket valg?

### 3. Casestudier

For at sætte disse etiske udfordringer ind i virkelige sammenhænge er det nyttigt at se på casestudier, der fremhæver de potentielle skader og konsekvenser for enkeltpersoner og samfundet, når sådanne etiske overtrædelser overses. 

Her er et par eksempler:

| Etisk udfordring | Casestudie  | 
|--- |--- |
| **Informeret samtykke** | 1972 - [Tuskegee-syfilisstudiet](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) - Afroamerikanske mænd, der deltog i studiet, blev lovet gratis lægehjælp _men blev vildledt_ af forskere, der undlod at informere deltagerne om deres diagnose eller om muligheden for behandling. Mange deltagere døde, og deres partnere eller børn blev berørt; studiet varede 40 år. | 
| **Databeskyttelse** |  2007 - [Netflix' datapris](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) stillede forskere til rådighed for _10 mio. anonymiserede filmvurderinger fra 50.000 kunder_ for at hjælpe med at forbedre anbefalingsalgoritmer. Forskerne kunne dog sammenholde anonymiserede data med personhenførbare data i _eksterne datasæt_ (f.eks. IMDb-kommentarer) - og dermed i praksis »af-anonymisere« nogle Netflix-abonnenter.|
| **Indsamlingsbias**  | 2013 - Bostons by [udviklede Street Bump](https://www.boston.gov/transportation/street-bump), en app, der lod borgere indberette huller i vejen, så byen fik bedre vejdata til at finde og udbedre problemer. Men [personer i lavindkomstgrupper havde mindre adgang til biler og telefoner](https://hbr.org/2013/04/the-hidden-biases-in-big-data), hvilket gjorde, at deres problemer med vejene ikke blev synlige i appen. Udviklerne samarbejdede med akademikere om _lige adgang og digitale skel_ som retfærdighedsspørgsmål. |
| **Algoritmisk retfærdighed** | 2018 - [Gender Shades-studiet](http://gendershades.org/overview.html) målte forskelle i fejlprocenter på tværs af de evaluerede grupper efter hudtone og binært køn i kommercielle klassifikatorer. Separate klager over Apple Card i 2019 rejste spørgsmål om retfærdighed; [New Yorks tilsynsmyndigheds undersøgelse i 2021](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) fandt **ikke** bevis for ulovlig diskrimination, men identificerede mangler i gennemsigtighed og kundeservice. Skeln mellem en påstand, en målt forskel og en juridisk konklusion. |
| **Vildledende datapræsentation** | 2020 - [Georgias sundhedsministerium offentliggjorde COVID-19-diagrammer](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) der så ud til at vildlede borgerne om udviklingen i bekræftede tilfælde ved at vise dem i ikke-kronologisk rækkefølge på x-aksen. Det illustrerer vildledning ved hjælp af visualiseringstricks. |
| **Illusionen om frit valg** | 2020 - Læringsappen [ABCmouse betalte $10 mio. for at indgå forlig om en klage fra FTC](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) hvor forældre blev fanget i abonnementer, de ikke kunne opsige. Det illustrerer mørke mønstre i valgarkitekturer, hvor brugere blev ledt mod potentielt skadelige valg. |
| **Databeskyttelse og brugerrettigheder** | 2021 - Rapportering om [Facebook-data, der var eksponeret for over 530 mio. brugere](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) rejste spørgsmål om underretning og gennemsigtighed. Dette var ikke årsagen til det særskilte [2019 $FTC-forlig på 5 mia. om databeskyttelse](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Skeln mellem dokumenterede hændelser, juridiske konklusioner og din etiske vurdering. |

Vil du udforske flere casestudier? Se disse ressourcer:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - etiske dilemmaer på tværs af forskellige brancher. 
* [Kursus i dataetik](https://www.coursera.org/learn/data-science-ethics#syllabus) - banebrydende casestudier undersøgt.
* [Hvor det er gået galt](https://deon.drivendata.org/examples/) - Deon-tjekliste med eksempler

> 🚨 Tænk på de casestudier, du har set - har du oplevet eller været berørt af en lignende etisk udfordring i dit liv? Kan du komme i tanke om mindst ét andet casestudie, der illustrerer en af de etiske udfordringer, vi har drøftet i dette afsnit?

## Anvendt etik

Vi har talt om etikbegreber, udfordringer og casestudier i virkelige sammenhænge. Men hvordan kommer vi i gang med at _anvende_ etiske principper og praksisser i vores projekter? Og hvordan kan vi _operationalisere_ disse praksisser for at opnå bedre styring? Lad os undersøge nogle løsninger fra den virkelige verden: 

### 1. Faglige kodekser

Faglige kodekser er en mulighed for organisationer for at »tilskynde« medlemmer til at støtte deres etiske principper og mission. Kodekser er _moralske retningslinjer_ for professionel adfærd, der hjælper medarbejdere eller medlemmer med at træffe beslutninger, som stemmer overens med organisationens principper. De er kun så gode som medlemmernes frivillige efterlevelse; mange organisationer tilbyder dog yderligere belønninger og sanktioner for at motivere medlemmerne til at følge dem.

Eksempler omfatter:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Etisk kodeks
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) Adfærdskodeks (oprettet i 2013)
 * [ACM's etiske kodeks og kodeks for professionel adfærd](https://www.acm.org/code-of-ethics) (siden 1993)

> 🚨 Er du medlem af en faglig organisation inden for ingeniørvidenskab eller datavidenskab? Besøg dens hjemmeside for at se, om den har fastlagt et fagligt etisk kodeks. Hvad siger det om dens etiske principper? Hvordan »tilskynder« den medlemmerne til at følge kodekset?

### 2. Etiske tjeklister

Mens faglige kodekser fastlægger den _etiske adfærd_ som forventes af fagfolk, har de [kendte begrænsninger](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) med hensyn til håndhævelse, især i store projekter. I stedet [anbefaler mange eksperter i datavidenskab tjeklister](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), som kan **forbinde principper med praksis** på mere deterministiske og handlingsorienterede måder. 

Tjeklister omdanner spørgsmål til opgaver, der kan besvares med »ja/nej«, og som kan operationaliseres, så de kan følges som en del af standardiserede arbejdsgange for produktudgivelser. 

Eksempler omfatter:

 * [Deon](https://deon.drivendata.org/) - en generel tjekliste for dataetik baseret på [brancheanbefalinger](https://deon.drivendata.org/#checklist-citations) med et kommandolinjeværktøj, der gør det nemt at integrere den.
 * [Tjekliste til privatlivsrevision](https://cyber.harvard.edu/ecommerce/privacyaudit.html) - giver generel vejledning i håndtering af oplysninger ud fra juridiske og sociale eksponeringsperspektiver.
 * [Tjekliste for AI-retfærdighed](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) - udarbejdet af AI-fagfolk for at understøtte indførelsen og integrationen af retfærdighedstjek i AI-udviklingscyklusser.
 * [22 spørgsmål om etik inden for data og AI](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) - en mere åben ramme, struktureret til indledende udforskning af etiske spørgsmål inden for design, implementering og organisatoriske forhold.

### 3. Etiske regler

Etik handler om at definere fælles værdier og gøre det rigtige _frivilligt_. **Efterlevelse** handler om at _følge loven_ hvis og hvor dette er fastlagt. **Styring** omfatter bredt alle de måder, organisationer arbejder på for at håndhæve etiske principper og overholde gældende love.

I dag tager styring to former i organisationer. For det første handler det om at definere principper for **etisk AI** og etablere praksisser, der operationaliserer anvendelsen på tværs af alle AI-relaterede projekter i organisationen. For det andet handler det om at overholde alle lovpligtige **regler for databeskyttelse** i de regioner, hvor organisationen opererer.

Eksempler på regler for databeskyttelse og privatliv:

 * `1974`, [US Privacy Act](https://www.justice.gov/opcl/privacy-act-1974) - regulerer _den amerikanske forbundsregerings._ indsamling, brug og videregivelse af personoplysninger.
 * `1996`, [US Health Insurance Portability & Accountability Act (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) - beskytter personlige sundhedsoplysninger.
 * `1998`, [US Children's Online Privacy Protection Act (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) - beskytter privatlivsoplysninger om børn under 13 år.
 * `2018`, [General Data Protection Regulation (GDPR)](https://gdpr-info.eu/) - fastlægger brugerrettigheder samt databeskyttelse og privatliv.
 * `2018`, [California Consumer Privacy Act (CCPA)](https://www.oag.ca.gov/privacy/ccpa) giver forbrugerne flere _rettigheder_ over deres (personlige) data.
 * `2021`, Kinas [Personal Information Protection Law](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) blev vedtaget og trådte i kraft den 1. november 2021. Dette er en historisk milepæl, ikke en opsummering af alle gældende forpligtelser. Tjek den lovgivning og vejledning fra tilsynsmyndigheder, der gælder for din jurisdiktion og på det relevante tidspunkt.

> 🚨 Den Europæiske Union fastlagde GDPR (General Data Protection Regulation) er stadig en af de mest indflydelsesrige regler om databeskyttelse i dag. Vidste du, at den også fastlægger [8 brugerrettigheder](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) for at beskytte borgernes digitale privatliv og personoplysninger? Lær, hvad de indebærer, og hvorfor de er vigtige.


### 4. Etisk kultur

Bemærk, at der stadig er et uhåndgribeligt gab mellem _overholdelse_ (at gøre nok til at overholde »lovens bogstav«) og at håndtere [systemiske problemer](https://www.coursera.org/learn/data-science-ethics/home/week/4) (som fastlåsning, informationsasymmetri og uretfærdig fordeling) der kan fremskynde våbengørelsen af AI. 

Sidstnævnte kræver [samarbejdsbaserede tilgange til at definere etiske kulturer](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) der skaber følelsesmæssige forbindelser og fælles værdier, som efterleves konsekvent _på tværs af organisationer_ i branchen. Det kræver mere [formaliserede dataetiske kulturer](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) i organisationer - så _alle_ kan [trække i Andon-snoren](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (for at rejse etiske bekymringer tidligt i processen) og gøre _etiske vurderinger_ (f.eks. ved ansættelser) til et centralt kriterium ved teamsammensætning i AI-projekter.

---

## [Quiz efter forelæsningen](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Gennemgang og selvstudium 

Kurser og bøger hjælper med at forstå centrale etikbegreber og udfordringer, mens casestudier og værktøjer hjælper med at anvende etiske praksisser i virkelige sammenhænge. Her er nogle ressourcer, du kan begynde med.

* [Machine Learning For Beginners](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) - lektion om retfærdighed fra Microsoft.
* [Principper for ansvarlig AI](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) - gratis læringsforløb fra Microsoft Learn.
* [Etik og datavidenskab](https://resources.oreilly.com/examples/0636920203964) - O'Reilly-e-bog (M. Loukides, H. Mason m.fl.)
* [Dataetik](https://www.coursera.org/learn/data-science-ethics#syllabus) - onlinekursus fra University of Michigan.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) - casestudier fra University of Texas.

## Opgave

[Skriv et casestudie om dataetik](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->