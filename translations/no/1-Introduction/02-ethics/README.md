# Introduksjon til dataetikk

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/no/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Data Science Ethics – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

---

Vi er alle databorgere som lever i en databasert verden.

Datamarkedsplasser lar organisasjoner utveksle datasett. Som **apputviklere**, kan vi integrere datadrevet innsikt og algoritmestyrt automatisering i brukeropplevelser, men tilgjengelighet innebærer ikke at noe er tillatt, av god kvalitet eller egnet. Vi må også ta hensyn til mulig skade når algoritmer brukes i stor skala.

For **dataforskere**, gjør store samlinger av personopplysninger og atferdsdata detaljert profilering mulig. Slike profiler kan påvirke beslutninger uten at folk forstår hvordan. Dette reiser spørsmål om personvern, autonomi, informert samtykke og om det i det hele tatt er nødvendig å samle inn dataene. Prinsippene her avhenger ikke av noen bestemt prognose for den globale datamengden.

Dataetikk er _nødvendige sikkerhetsrammer_ for datavitenskap og ingeniørfag, og hjelper oss med å minimere mulig skade og utilsiktede konsekvenser. Illustrasjonen fra Gartner fra 2020 nedenfor er et historisk eksempel på bransjens interesse for disse spørsmålene, ikke en aktuell prognose.

![Gartners hypekurve for AI – 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

I denne leksjonen utforsker vi det fascinerende fagområdet dataetikk – fra grunnleggende begreper og utfordringer til casestudier og anvendte AI-begreper som styring – som bidrar til å etablere en etikkultur i team og organisasjoner som arbeider med data og AI.




## Læringsmål og forkunnskaper

Bygg videre på datavitenskapsprosessen fra leksjon 01 for å identifisere berørte personer, skille etiske hensyn fra juridiske konklusjoner og foreslå praktiske sikkerhetstiltak. Programmering eller konto er ikke nødvendig. Historiske eksempler illustrerer prinsipper; de er ikke gjeldende juridisk rådgivning.

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Grunnleggende definisjoner

La oss begynne med å forstå den grunnleggende terminologien.

Ordet «etikk» kommer fra det [greske ordet «ethikos»](https://en.wikipedia.org/wiki/Ethics) (og roten «ethos») som betyr _karakter eller moralsk natur_. 

**Etikk** handler om de felles verdiene og moralske prinsippene som styrer atferden vår i samfunnet. Etikk bygger ikke på lover, men på
bredt aksepterte normer for hva som er «rett og galt». Etiske hensyn kan imidlertid påvirke initiativer for virksomhetsstyring og offentlige reguleringer som gir større insentiver til etterlevelse.

**Dataetikk** er en [ny gren av etikken](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) som «studerer og vurderer moralske problemer knyttet til _data, algoritmer og tilhørende praksiser_". Her handler **"data"** om handlinger knyttet til generering, registrering, kuratering, behandling, formidling, deling og bruk, **"algoritmer"** om AI, agenter, maskinlæring og roboter, og **"praksiser"** om temaer som ansvarlig innovasjon, programmering, hacking og etiske retningslinjer.

**Anvendt etikk** er den [praktiske anvendelsen av moralske hensyn](https://en.wikipedia.org/wiki/Applied_ethics). Det er prosessen med å undersøke etiske spørsmål i _handlinger, produkter og prosesser i den virkelige verden_, og deretter iverksette korrigerende tiltak for å sikre at de samsvarer med våre etiske verdier.

**Etikkultur** handler om å [_sette ut i praksis_ anvendt etikk](https://hbr.org/2019/05/how-to-design-an-ethical-organization) for å sikre at de etiske prinsippene og praksisene våre tas i bruk på en konsekvent og skalerbar måte i hele organisasjonen. Vellykkede etikkulturer definerer etiske prinsipper som gjelder for hele organisasjonen, gir meningsfulle insentiver til etterlevelse og styrker etiske normer ved å oppmuntre til og fremme ønsket atferd på alle nivåer i organisasjonen.


## Etiske begreper

I denne delen skal vi diskutere begreper som **felles verdier** (prinsipper) og **etiske utfordringer** (problemer) innen dataetikk, og utforske **casestudier** som hjelper deg med å forstå disse begrepene i virkelige sammenhenger.

### 1. Etiske prinsipper

Alle strategier for dataetikk begynner med å definere _etiske prinsipper_ – de «felles verdiene» som beskriver akseptabel atferd og veileder etterlevende handlinger i data- og AI-prosjektene våre. Disse kan defineres på individ- eller teamnivå. De fleste store organisasjoner beskriver dem imidlertid i en _etisk AI-_ visjonserklæring eller et rammeverk som fastsettes på virksomhetsnivå og håndheves konsekvent i alle team.

**Eksempel:** Microsofts [Ansvarlig AI-](https://www.microsoft.com/en-us/ai/responsible-ai) visjonserklæring lyder: _"Vi er opptatt av å fremme AI som bygger på etiske prinsipper og setter mennesker først"_ – og identifiserer seks etiske prinsipper i rammeverket nedenfor:

![Ansvarlig AI hos Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

La oss utforske disse prinsippene kort. _Åpenhet_ og _ansvarlighet_ er grunnleggende verdier som de andre prinsippene bygger på – så la oss begynne der:

* [**Ansvarlighet**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) gjør fagpersoner _ansvarlige_ for data- og AI-virksomheten sin og for å etterleve disse etiske prinsippene.
* [**Åpenhet**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) sikrer at handlinger knyttet til data og AI er _forståelige_ (tolkbare) for brukerne, ved å forklare hva beslutningene innebærer og hvorfor de tas.
* [**Rettferdighet**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) – handler om å sikre at AI behandler _alle mennesker_ rettferdig, og tar tak i eventuelle systemiske eller implisitte sosiotekniske skjevheter i data og systemer.
* [**Pålitelighet og sikkerhet**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – sikrer at AI oppfører seg _konsekvent_ i samsvar med definerte verdier, samtidig som mulig skade eller utilsiktede konsekvenser minimeres.
* [**Personvern og sikkerhet**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – handler om å forstå dataenes opphav og gi brukerne _personvern og tilhørende beskyttelse av data_ .
* [**Inkludering**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – handler om å utforme AI-løsninger med omtanke og tilpasse dem til et _bredt spekter av menneskelige behov_ og evner.

> 🚨 Tenk over hva visjonserklæringen deres for dataetikk kunne være. Utforsk rammeverk for etisk AI fra andre organisasjoner – her er eksempler fra [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles), og [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Hvilke felles verdier har de? Hvordan henger disse prinsippene sammen med AI-produktet eller bransjen de opererer i?

### 2. Etiske utfordringer

Når de etiske prinsippene er definert, er neste trinn å evaluere handlingene våre knyttet til data og AI for å se om de samsvarer med de felles verdiene. Tenk på handlingene deres i to kategorier: _datainnsamling_ og _algoritmedesign_. 

Datainnsamling vil sannsynligvis omfatte **personopplysninger** eller personlig identifiserbar informasjon (PII) om identifiserbare, levende personer. Dette omfatter [ulike typer ikke-personlige data](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) som _samlet sett_ identifiserer en person. Etiske utfordringer kan dreie seg om _personvern for data_, _eierskap til data_, og relaterte temaer som _informert samtykke_ og _immaterielle rettigheter_ for brukere.

Algoritmedesign innebærer innsamling og kuratering av **datasett**, som deretter brukes til å trene og ta i bruk **datamodeller** som forutsier utfall eller automatiserer beslutninger i virkelige sammenhenger. Etiske utfordringer kan oppstå på grunn av _skjevheter i datasett_, _datakvalitets-_ problemer, _urettferdighet_ , og _feilrepresentasjon_ i algoritmer – inkludert problemer som har en systemisk karakter.

I begge tilfeller viser etiske utfordringer til områder der handlingene våre kan komme i konflikt med de felles verdiene våre. For å avdekke, redusere, begrense eller eliminere disse problemene må vi stille moralske spørsmål med «ja/eller nei» om handlingene våre, og deretter iverksette korrigerende tiltak etter behov. La oss se på noen etiske utfordringer og de moralske spørsmålene de reiser:


#### 2.1 Dataeierskap

Datainnsamling omfatter ofte personopplysninger som kan identifisere de registrerte. [Dataeierskap](https://permission.io/blog/data-ownership) handler om _kontroll_ og [_brukerrettigheter_](https://permission.io/blog/data-ownership) knyttet til opprettelse, behandling og formidling av data. 

De moralske spørsmålene vi må stille, er: 

 * Hvem eier dataene? (brukeren eller organisasjonen)
 * Hvilke rettigheter har de registrerte? (f.eks. innsyn, sletting, dataportabilitet)
 * Hvilke rettigheter har organisasjoner? (f.eks. korrigere ondsinnede brukeranmeldelser)

#### 2.2 Informert samtykke

[Informert samtykke](https://legaldictionary.net/informed-consent/) definerer det at brukere godtar en handling, (for eksempel datainnsamling,) med _full forståelse_ av relevante fakta, blant annet formålet, mulige risikoer og alternativer. 

Spørsmål som kan undersøkes her, er:

 * Ga (den registrerte) tillatelse til å samle inn og bruke data?
 * Forsto brukeren formålet med innsamlingen av dataene?
 * Forsto brukeren de mulige risikoene ved å delta?

#### 2.3 Immaterielle rettigheter

[Immaterielle rettigheter](https://en.wikipedia.org/wiki/Intellectual_property) viser til immaterielle skapelser som oppstår gjennom menneskelig innsats, og som kan _ha økonomisk verdi_ for enkeltpersoner eller bedrifter. 

Spørsmål som kan undersøkes her, er:

 * Hadde de innsamlede dataene økonomisk verdi for en bruker eller bedrift?
 * Har **brukeren** immaterielle rettigheter her?
 * Har **organisasjonen** immaterielle rettigheter her?
 * Hvis slike rettigheter finnes, hvordan beskytter vi dem?

#### 2.4 Personvern for data

[Personvern for data](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) eller informasjonsvern viser til å ivareta brukernes personvern og beskytte identiteten deres med hensyn til personlig identifiserbar informasjon. 

Spørsmål som kan undersøkes her, er:

 * Er brukernes (person-) opplysninger sikret mot hacking og datalekkasjer?
 * Er brukernes data bare tilgjengelige for autoriserte brukere og i autoriserte sammenhenger?
 * Bevares brukernes anonymitet når data deles eller formidles?
 * Kan noen identifiseres på nytt ved å koble dette datasettet sammen med annen informasjon?


#### 2.5 Retten til å bli glemt

Retten [til å bli glemt](https://en.wikipedia.org/wiki/Right_to_be_forgotten) eller [retten til sletting](https://www.gdpreu.org/right-to-be-forgotten/) gir brukerne ytterligere beskyttelse av personopplysninger. Konkret gir den brukerne rett til å be om at personopplysninger slettes eller fjernes fra internettsøk og andre steder, _under bestemte omstendigheter_ – slik at de kan få en ny start på nettet uten at tidligere handlinger brukes mot dem.

Spørsmål som kan undersøkes her, er:

 * Lar systemet de registrerte be om sletting?
 * Bør tilbaketrekking av brukerens samtykke utløse automatisk sletting?
 * Ble data samlet inn uten samtykke eller på ulovlig vis?
 * Overholder vi myndighetenes personvernregler for data?


#### 2.6 Skjevheter i datasett

Datasett- eller [utvalgsskjevhet](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) handler om å velge et _ikke-representativt_ utvalg av data for algoritmeutvikling, noe som kan føre til urettferdige resultater for ulike grupper. Typer skjevhet omfatter utvalgs- eller samplingsskjevhet, frivillighetsskjevhet og instrumenteringsskjevhet. 

Spørsmål som kan undersøkes her, er:

 * Rekrutterte vi et representativt utvalg av registrerte?
 * Testet vi det innsamlede eller kuraterte datasettet for ulike skjevheter?
 * Kan vi redusere eller fjerne skjevheter vi har avdekket?

#### 2.7 Datakvalitet

[Datakvalitet](https://lakefs.io/data-quality-testing/) ser på gyldigheten til det kuraterte datasettet som brukes til å utvikle algoritmene våre, og undersøker om egenskaper og dataposter oppfyller kravene til nøyaktighet og konsistens som formålet med AI-systemet vårt krever.

Spørsmål som kan undersøkes her, er:

 * Samlet vi inn gyldige _egenskaper_ for bruksområdet vårt?
 * Ble data samlet inn _konsekvent_ fra ulike datakilder?
 * Er datasettet _komplett_ for ulike forhold eller scenarioer?
 * Gjenspeiler den innsamlede informasjonen virkeligheten _nøyaktig_ ?

#### 2.8 Algoritmisk rettferdighet

[Algoritmisk rettferdighet](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) undersøker om algoritmedesignet systematisk diskriminerer bestemte undergrupper av registrerte, noe som fører til [mulig skade](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) ved _fordeling_ (der gruppen nektes eller fratas ressurser,) og _tjenestekvalitet_ (der AI er mindre nøyaktig for noen undergrupper enn for andre). 

Spørsmål som kan undersøkes her, er:

 * Evaluerte vi modellens nøyaktighet for ulike undergrupper og forhold?
 * Undersøkte vi systemet grundig med tanke på mulig skade, (f.eks. stereotypisering)?
 * Kan vi endre dataene eller trene modellene på nytt for å redusere identifisert skade?

Utforsk ressurser som [sjekklister for AI-rettferdighet](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) for å lære mer.

#### 2.9 Feilrepresentasjon

[Feilrepresentasjon av data](https://www.sciencedirect.com/topics/computer-science/misrepresentation) handler om å spørre om vi formidler innsikt fra ærlig rapporterte data på en villedende måte for å støtte en ønsket fortelling. 

Spørsmål som kan undersøkes her, er:

 * Rapporterer vi ufullstendige eller unøyaktige data?
 * Visualiserer vi data på en måte som fører til villedende konklusjoner?
 * Bruker vi utvalgte statistiske metoder for å manipulere resultater?
 * Finnes det alternative forklaringer som kan gi en annen konklusjon?

#### 2.10 Valgfrihet

Illusjonen [om valgfrihet](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) oppstår når systemenes «valgsystemer» bruker algoritmer for beslutningstaking til å påvirke folk i retning av et foretrukket resultat, samtidig som det ser ut som om de har valgmuligheter og kontroll. Disse [manipulerende designmønstrene](https://www.darkpatterns.org/) kan føre til sosial og økonomisk skade for brukerne. Siden brukernes beslutninger påvirker atferdsprofiler, kan slike handlinger påvirke framtidige valg og forsterke eller utvide virkningen av denne skaden.

Spørsmål som kan undersøkes her, er:

 * Forsto brukeren konsekvensene av å ta dette valget?
 * Var brukeren klar over (alternative) valg og fordeler og ulemper ved hvert av dem?
 * Kan brukeren senere omgjøre et automatisert eller påvirket valg?

### 3. Casestudier

For å sette disse etiske utfordringene inn i virkelige sammenhenger er det nyttig å se på casestudier som belyser mulig skade og konsekvenser for enkeltpersoner og samfunnet når slike etiske brudd blir oversett. 

Her er noen eksempler:

| Etisk utfordring | Casestudie  | 
|--- |--- |
| **Informert samtykke** | 1972 - [Tuskegee-studien om syfilis](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) – afroamerikanske menn som deltok i studien, ble lovet gratis helsehjelp _men ble lurt_ av forskere som ikke informerte deltakerne om diagnosen eller om tilgjengelig behandling. Mange deltakere døde, og partnerne eller barna deres ble berørt; studien varte i 40 år. | 
| **Datapersonvern** |  2007 – [Netflix' datapris](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) ga forskere _10 millioner anonymiserte filmvurderinger fra 50 000 kunder_ for å bidra til å forbedre anbefalingsalgoritmer. Forskerne klarte imidlertid å koble anonymiserte data til data som kunne identifisere enkeltpersoner, i _eksterne datasett_ (f.eks. IMDb-kommentarer) – og dermed i praksis «av-anonymisere» noen Netflix-abonnenter.|
| **Skjevheter i datainnsamling**  | 2013 – Bystyret i Boston [utviklet Street Bump](https://www.boston.gov/transportation/street-bump), en app som lot innbyggere rapportere hull i veiene, slik at byen fikk bedre veidata for å finne og utbedre problemer. Men [personer med lavere inntekt hadde mindre tilgang til biler og telefoner](https://hbr.org/2013/04/the-hidden-biases-in-big-data), noe som gjorde at problemene på veiene deres ikke ble synlige i appen. Utviklerne samarbeidet med akademikere for å håndtere _rettferdig tilgang og digitale skiller_ av hensyn til rettferdighet. |
| **Algoritmisk rettferdighet** | 2018 – [Gender Shades-studien](http://gendershades.org/overview.html) målte forskjeller i feilrate på tvers av grupper definert av hudtone og binært kjønn i kommersielle klassifikatorer. Separate klager på Apple Card i 2019 reiste spørsmål om rettferdighet; [New York-regulatorens undersøkelse i 2021](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) fant **ikke** bevis på ulovlig diskriminering, men avdekket mangler ved åpenhet og kundeservice. Skill mellom en påstand, en målt forskjell og en juridisk konklusjon. |
| **Feilaktig fremstilling av data** | 2020 – [Georgia Department of Public Health publiserte COVID-19-diagrammer](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) som så ut til å villede innbyggerne om utviklingen i bekreftede tilfeller, ved at x-aksen ikke viste dataene i kronologisk rekkefølge. Dette illustrerer hvordan visualiseringstriks kan gi en feilaktig fremstilling. |
| **Illusjonen om fritt valg** | 2020 – Læringsappen [ABCmouse betalte $10 millioner dollar for å inngå forlik etter en klage fra FTC](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) der foreldre ble fanget i abonnementer de ikke kunne si opp. Dette illustrerer mørke mønstre i valgsituasjoner, der brukere ble styrt mot valg som potensielt kunne skade dem. |
| **Datapersonvern og brukerrettigheter** | 2021 – Rapportering om at [Facebook-data var eksponert for over 530 millioner brukere](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) reiste spørsmål om varsling og åpenhet. Dette var ikke årsaken til det separate [2019 $FTC-forliket på 5 milliarder dollar om personvern](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Skill mellom dokumenterte hendelser, juridiske konklusjoner og din egen etiske vurdering. |

Vil du utforske flere casestudier? Ta en titt på disse ressursene:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – etiske dilemmaer på tvers av ulike bransjer. 
* [Kurs i data science-etikk](https://www.coursera.org/learn/data-science-ethics#syllabus) – sentrale casestudier utforsket.
* [Når ting har gått galt](https://deon.drivendata.org/examples/) – Deon-sjekkliste med eksempler

> 🚨 Tenk på casestudiene du har sett – har du selv opplevd eller blitt berørt av en lignende etisk utfordring? Kan du komme på minst én annen casestudie som illustrerer en av de etiske utfordringene vi har diskutert i denne delen?

## Anvendt etikk

Vi har snakket om etiske begreper, utfordringer og casestudier i virkelige sammenhenger. Men hvordan kommer vi i gang med å _anvende_ etiske prinsipper og praksiser i prosjektene våre? Og hvordan kan vi _operasjonalisere_ disse praksisene for å oppnå bedre styring? La oss se på noen løsninger fra virkeligheten: 

### 1. Profesjonsetiske retningslinjer

Profesjonsetiske retningslinjer er én mulighet for organisasjoner til å «stimulere» medlemmene til å støtte de etiske prinsippene og formålserklæringen deres. Retningslinjene er _moralske retningslinjer_ for profesjonell atferd, som hjelper ansatte eller medlemmer med å ta beslutninger i tråd med organisasjonens prinsipper. De er bare så gode som medlemmenes frivillige etterlevelse; mange organisasjoner tilbyr imidlertid ekstra belønninger og sanksjoner for å motivere medlemmene til å følge dem.

Eksempler omfatter:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) etiske retningslinjer
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) atferdsregler (opprettet i 2013)
 * [ACMs etiske retningslinjer og regler for profesjonell atferd](https://www.acm.org/code-of-ethics) (siden 1993)

> 🚨 Er du medlem av en organisasjon for profesjonelle innen ingeniørfag eller data science? Utforsk nettstedet deres for å se om de har definert etiske retningslinjer for yrkesutøvere. Hva sier dette om de etiske prinsippene deres? Hvordan «stimulerer» de medlemmene til å følge retningslinjene?

### 2. Etiske sjekklister

Mens profesjonsetiske retningslinjer definerer hvilken _etisk atferd_ som kreves av yrkesutøvere, har de [kjente begrensninger](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) når det gjelder håndheving, særlig i store prosjekter. I stedet [anbefaler mange eksperter på data science sjekklister](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), som kan **knytte prinsipper til praksis** på mer forutsigbare og handlingsrettede måter. 

Sjekklister gjør spørsmål om til «ja/nei»-oppgaver som kan operasjonaliseres, slik at de kan spores som en del av standard arbeidsflyt for produktlansering. 

Eksempler omfatter:

 * [Deon](https://deon.drivendata.org/) – en generell sjekkliste for dataetikk basert på [anbefalinger fra bransjen](https://deon.drivendata.org/#checklist-citations) med et kommandolinjeverktøy for enkel integrering.
 * [Sjekkliste for personvernrevisjon](https://cyber.harvard.edu/ecommerce/privacyaudit.html) – gir generell veiledning om praksis for håndtering av informasjon, sett fra et juridisk og samfunnsmessig eksponeringsperspektiv.
 * [Sjekkliste for rettferdighet i KI](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) – utviklet av KI-utøvere for å støtte innføring og integrering av rettferdighetskontroller i KI-utviklingssykluser.
 * [22 spørsmål om etikk innen data og KI](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) – et mer åpent rammeverk, strukturert for innledende utforsking av etiske problemstillinger innen design, implementering og organisering.

### 3. Etiske regelverk

Etikk handler om å definere felles verdier og gjøre det rette _frivillig_. **Etterlevelse** handler om å _følge loven_ der og når den er definert. **Styring** omfatter i vid forstand alle måtene organisasjoner arbeider på for å håndheve etiske prinsipper og overholde gjeldende lover.

I dag har styring to former i organisasjoner. For det første handler det om å definere prinsipper for **etisk KI** og etablere praksiser for å operasjonalisere innføringen på tvers av alle KI-relaterte prosjekter i organisasjonen. For det andre handler det om å overholde alle myndighetspålagte **regelverk for databeskyttelse** i regionene der organisasjonen opererer.

Eksempler på regelverk for databeskyttelse og personvern:

 * `1974`, [US Privacy Act](https://www.justice.gov/opcl/privacy-act-1974) – regulerer _føderale myndigheters._ innsamling, bruk og utlevering av personopplysninger.
 * `1996`, [US Health Insurance Portability & Accountability Act (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) – beskytter personlige helseopplysninger.
 * `1998`, [US Children's Online Privacy Protection Act (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) – beskytter personvernet til barn under 13 år.
 * `2018`, [General Data Protection Regulation (GDPR)](https://gdpr-info.eu/) – gir brukerne rettigheter og beskytter data og personvern.
 * `2018`, [California Consumer Privacy Act (CCPA)](https://www.oag.ca.gov/privacy/ccpa) gir forbrukere flere _rettigheter_ til (personopplysningene) sine.
 * `2021`, Kinas [Personal Information Protection Law](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) ble vedtatt og trådte i kraft 1. november 2021. Dette er en historisk milepæl, ikke en oppsummering av alle gjeldende forpliktelser. Sjekk loven og veiledningen fra tilsynsmyndigheten som gjelder for din jurisdiksjon og dato.

> 🚨 EU definerte GDPR, (General Data Protection Regulation,) som fortsatt er et av de mest innflytelsesrike regelverkene for personvern i dag. Visste du at den også definerer [åtte brukerrettigheter](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) for å beskytte innbyggernes digitale personvern og personopplysninger? Finn ut hva disse er, og hvorfor de er viktige.


### 4. Etikkultur

Merk at det fortsatt finnes et uhåndgripelig gap mellom _etterlevelse_ (– det å gjøre nok til å oppfylle «lovens bokstav» –) og det å håndtere [systemiske problemer](https://www.coursera.org/learn/data-science-ethics/home/week/4) (som stivnet praksis, informasjonsskjevhet og urettferdig fordeling,) som kan fremskynde våpengjøringen av KI. 

Det sistnevnte krever [samarbeidsbaserte tilnærminger til å skape etiske kulturer](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) som bygger følelsesmessige bånd og stabile, felles verdier _på tvers av organisasjoner_ i bransjen. Dette krever mer [formaliserte dataetiske kulturer](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) i organisasjoner – slik at _alle_ kan [trekke i Andon-snoren](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (for å ta opp etiske bekymringer tidlig i prosessen) og gjøre _etiske vurderinger_ (for eksempel ved ansettelser) til et sentralt kriterium for teamsammensetning i KI-prosjekter.

---

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Repetisjon og selvstudium 

Kurs og bøker bidrar til forståelsen av sentrale etiske begreper og utfordringer, mens casestudier og verktøy hjelper med å anvende etisk praksis i virkelige sammenhenger. Her er noen ressurser du kan begynne med.

* [Maskinlæring for nybegynnere](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) – leksjon om rettferdighet fra Microsoft.
* [Prinsipper for ansvarlig KI](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) – gratis læringsløp fra Microsoft Learn.
* [Etikk og data science](https://resources.oreilly.com/examples/0636920203964) – e-bok fra O'Reilly (M. Loukides, H. Mason mfl.)
* [Data Science Ethics](https://www.coursera.org/learn/data-science-ethics#syllabus) – nettkurs fra University of Michigan.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – casestudier fra University of Texas.

## Oppgave

[Skriv en casestudie om dataetikk](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->