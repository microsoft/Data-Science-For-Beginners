# Introduktion till dataetik

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sv/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Dataetik inom datavetenskap – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

---

Vi är alla datamedborgare i en datifierad värld.

Datamarknadsplatser gör det möjligt för organisationer att utbyta datamängder. Som **apputvecklare**, kan vi integrera datadrivna insikter och algoritmstyrd automatisering i användarupplevelser, men tillgänglighet innebär inte att vi har tillstånd, att data håller god kvalitet eller att den är lämplig. Vi måste också beakta den potentiella skada som kan uppstå när algoritmer används i stor skala.

För **dataforskare**, gör stora samlingar av personuppgifter och beteendedata detaljerad profilering möjlig. Sådana profiler kan påverka beslut utan att människor förstår hur. Det väcker frågor om integritet, autonomi, informerat samtycke och om det över huvud taget är nödvändigt att samla in uppgifterna. Principerna här är inte beroende av någon särskild prognos för den globala datavolymen.

Dataetik är _nödvändiga skyddsräcken_ för datavetenskap och teknik, som hjälper oss att minimera potentiell skada och oavsiktliga konsekvenser. Illustrationen från Gartner från 2020 nedan är ett historiskt exempel på branschens intresse för dessa frågor, inte en aktuell prognos.

![Gartners hypecykel för AI – 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

I den här lektionen utforskar vi det fascinerande området dataetik – från grundläggande begrepp och utmaningar till fallstudier och tillämpade AI-begrepp som styrning – som bidrar till att skapa en etisk kultur i team och organisationer som arbetar med data och AI.




## Lärandemål och förkunskaper

Bygg vidare på datavetenskapsprocessen i lektion 01 för att identifiera berörda personer, skilja etiska frågor från juridiska bedömningar och föreslå praktiska skyddsåtgärder. Du behöver inte programmera eller skapa ett konto. Historiska exempel illustrerar principerna; de är inte aktuell juridisk rådgivning.

## [Förberedande quiz](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Grundläggande definitioner

Låt oss börja med att förstå den grundläggande terminologin.

Ordet ”etik” kommer från det [grekiska ordet ”ethikos”](https://en.wikipedia.org/wiki/Ethics) (och dess rot ”ethos”) som betyder _karaktär eller moralisk natur_. 

**Etik** handlar om de gemensamma värderingar och moraliska principer som styr vårt beteende i samhället. Etik bygger inte på lagar utan på
allmänt accepterade normer för vad som är ”rätt och fel”. Etiska överväganden kan dock påverka företagsstyrning och myndighetsföreskrifter som skapar starkare incitament att följa reglerna.

**Dataetik** är en [ny gren av etiken](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) som ”studerar och utvärderar moraliska problem relaterade till _data, algoritmer och tillhörande metoder_". Här **"fokuserar ”data”"** på åtgärder kopplade till generering, registrering, organisering, bearbetning, spridning, delning och användning, **"”algoritmer”"** fokuserar på AI, agenter, maskininlärning och robotar, och **"”metoder”"** fokuserar på ämnen som ansvarsfull innovation, programmering, hackning och etiska riktlinjer.

**Tillämpad etik** är [den praktiska tillämpningen av moraliska överväganden](https://en.wikipedia.org/wiki/Applied_ethics). Det är processen att undersöka etiska frågor i _handlingar, produkter och processer i verkligheten_, och sedan vidta korrigerande åtgärder för att hålla dem i linje med våra etiska värderingar.

**Etisk kultur** handlar om att [_omsätta_ tillämpad etik](https://hbr.org/2019/05/how-to-design-an-ethical-organization) för att säkerställa att våra etiska principer och metoder införs konsekvent och i stor skala i hela organisationen. Framgångsrika etiska kulturer definierar etiska principer som gäller för hela organisationen, erbjuder meningsfulla incitament för regelefterlevnad och stärker etiska normer genom att uppmuntra och förstärka önskade beteenden på alla nivåer i organisationen.


## Etiska begrepp

I det här avsnittet tar vi upp begrepp som **gemensamma värderingar** (principer) och **etiska utmaningar** (problem) inom dataetik – och utforskar **fallstudier** som hjälper dig att förstå de här begreppen i verkliga sammanhang.

### 1. Etiska principer

Varje strategi för dataetik börjar med att definiera _etiska principer_ – de ”gemensamma värderingar” som beskriver godtagbara beteenden och vägleder till efterlevnad i våra data- och AI-projekt. Dessa kan definieras på individ- eller teamnivå. De flesta stora organisationer beskriver dem dock i ett _uppdragsdokument eller ramverk för_ etisk AI, som fastställs på organisationsnivå och tillämpas konsekvent i alla team.

**Exempel:** Microsofts [uppdragsdokument för ansvarsfull AI](https://www.microsoft.com/en-us/ai/responsible-ai) lyder: _"Vi arbetar för att främja AI utifrån etiska principer som sätter människan främst"_ – och identifierar sex etiska principer i ramverket nedan:

![Ansvarsfull AI hos Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Låt oss kort utforska dessa principer. _Transparens_ och _ansvarsskyldighet_ är grundläggande värderingar som de andra principerna bygger på – så låt oss börja där:

* [**Ansvarsskyldighet**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) gör att de som arbetar med data och AI blir _ansvariga_ för sin verksamhet inom data och AI samt för att dessa etiska principer följs.
* [**Transparens**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) säkerställer att åtgärder inom data och AI är _begripliga_ (tolkningsbara) för användare, genom att förklara vad som ligger bakom beslut och varför de fattas.
* [**Rättvisa**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) – handlar om att säkerställa att AI behandlar _alla människor_ rättvist och hanterar systematiska eller underförstådda sociotekniska snedvridningar i data och system.
* [**Tillförlitlighet och säkerhet**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – säkerställer att AI beter sig _konsekvent_ i enlighet med fastställda värderingar och minimerar potentiell skada och oavsiktliga konsekvenser.
* [**Integritet och säkerhet**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – handlar om att förstå datas ursprung och tillhandahålla _dataskydd och tillhörande skyddsåtgärder_ för användarna.
* [**Inkludering**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – handlar om att utforma AI-lösningar med avsikt och anpassa dem så att de möter ett _brett spektrum av mänskliga behov_ och förmågor.

> 🚨 Fundera på hur ert uppdragsdokument för dataetik skulle kunna se ut. Utforska etiska AI-ramverk från andra organisationer – här är exempel från [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles), och [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Vilka gemensamma värderingar har de? Hur förhåller sig dessa principer till AI-produkten eller branschen de verkar inom?

### 2. Etiska utmaningar

När vi väl har definierat etiska principer är nästa steg att utvärdera våra åtgärder inom data och AI för att se om de stämmer överens med dessa gemensamma värderingar. Fundera på era åtgärder inom två kategorier: _datainsamling_ och _algoritmdesign_. 

Datainsamling omfattar ofta åtgärder som rör **personuppgifter** eller personligt identifierbar information ((PII)) om identifierbara, levande personer. Detta omfattar [olika typer av icke-personliga data](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) som _tillsammans_ kan identifiera en person. Etiska utmaningar kan gälla _dataskydd_, _äganderätt till data_, och relaterade ämnen som _informerat samtycke_ och _immateriella rättigheter_ för användare.

Algoritmdesign omfattar insamling och organisering av **datamängder**, som sedan används för att träna och driftsätta **datamodeller** som förutsäger utfall eller automatiserar beslut i verkliga sammanhang. Etiska utmaningar kan uppstå till följd av _snedvridningar i datamängder_, _datakvalitets_ problem, _orättvisa_ och _felaktig framställning_ i algoritmer – inklusive problem som är systematiska till sin natur.

I båda fallen visar etiska utmaningar på områden där våra handlingar kan stå i konflikt med våra gemensamma värderingar. För att upptäcka, begränsa, minimera eller undanröja dessa problem behöver vi ställa moraliska frågor av typen ”ja/eller nej” om våra handlingar och sedan vidta korrigerande åtgärder efter behov. Låt oss titta på några etiska utmaningar och de moraliska frågor de väcker:


#### 2.1 Äganderätt till data

Datainsamling omfattar ofta personuppgifter som kan identifiera de registrerade. [Äganderätt till data](https://permission.io/blog/data-ownership) handlar om _kontroll_ och [_användares rättigheter_](https://permission.io/blog/data-ownership) i samband med skapande, behandling och spridning av data. 

De moraliska frågor vi behöver ställa är: 

 * Vem äger uppgifterna? (användaren eller organisationen)
 * Vilka rättigheter har de registrerade? (t.ex. åtkomst, radering, dataportabilitet)
 * Vilka rättigheter har organisationer? (t.ex. rätta skadliga användarrecensioner)

#### 2.2 Informerat samtycke

[Informerat samtycke](https://legaldictionary.net/informed-consent/) innebär att användare samtycker till en åtgärd (som datainsamling) med _full förståelse_ för relevanta omständigheter, däribland syftet, möjliga risker och alternativ. 

Här kan vi undersöka följande frågor:

 * Har användaren, det vill säga den (registrerade,) gett tillstånd till insamling och användning av data?
 * Förstod användaren syftet med datainsamlingen?
 * Förstod användaren de potentiella riskerna med sitt deltagande?

#### 2.3 Immateriella rättigheter

[Immateriell egendom](https://en.wikipedia.org/wiki/Intellectual_property) avser immateriella skapelser som uppstår genom mänsklig verksamhet och som kan _ha ett ekonomiskt värde_ för enskilda personer eller företag. 

Här kan vi undersöka följande frågor:

 * Hade de insamlade uppgifterna ett ekonomiskt värde för en användare eller ett företag?
 * Har **användaren** immateriella rättigheter till detta?
 * Har **organisationen** immateriella rättigheter till detta?
 * Om dessa rättigheter finns, hur skyddar vi dem?

#### 2.4 Dataskydd

[Dataskydd](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) eller informationsintegritet handlar om att bevara användarnas integritet och skydda deras identitet i fråga om personligt identifierbar information. 

Här kan vi undersöka följande frågor:

 * Är användarnas (personuppgifter) skyddade mot intrång och dataläckor?
 * Är användarnas data endast tillgängliga för behöriga användare och i behöriga sammanhang?
 * Bevaras användarnas anonymitet när data delas eller sprids?
 * Skulle någon kunna identifieras på nytt genom att koppla den här datamängden till annan information?


#### 2.5 Rätten att bli bortglömd

Rätten [att bli bortglömd](https://en.wikipedia.org/wiki/Right_to_be_forgotten) eller [rätten till radering](https://www.gdpreu.org/right-to-be-forgotten/) ger användare ett förstärkt skydd för personuppgifter. Mer specifikt ger den användare rätt att begära att personuppgifter raderas eller tas bort från internetsökningar och andra platser, _under vissa omständigheter_ – vilket ger dem möjlighet att börja om på nätet utan att tidigare handlingar används mot dem.

Här kan vi undersöka följande frågor:

 * Kan registrerade begära att uppgifter raderas i systemet?
 * Bör återkallat användarsamtycke utlösa automatisk radering?
 * Samlades uppgifter in utan samtycke eller på olagligt sätt?
 * Följer vi myndighetsföreskrifter om dataskydd?


#### 2.6 Snedvridningar i datamängder

Snedvridningar i datamängder, eller [insamlingssnedvridning,](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) handlar om att välja ut en _icke-representativ_ delmängd av data för algoritmutveckling, vilket kan leda till orättvisa resultat för olika grupper. Olika typer av snedvridning omfattar urvals- eller samplingssnedvridning, frivillighetsbias och mätinstrumentbias. 

Här kan vi undersöka följande frågor:

 * Rekryterade vi ett representativt urval av registrerade?
 * Testade vi den insamlade eller organiserade datamängden för olika typer av snedvridning?
 * Kan vi begränsa eller ta bort eventuella upptäckta snedvridningar?

#### 2.7 Datakvalitet

[Datakvalitet](https://lakefs.io/data-quality-testing/) handlar om att undersöka giltigheten hos den organiserade datamängd som används för att utveckla våra algoritmer och kontrollera om egenskaper och poster uppfyller kraven på den noggrannhet och konsekvens som vårt AI-syfte kräver.

Här kan vi undersöka följande frågor:

 * Samlade vi in giltiga _egenskaper_ för vårt användningsfall?
 * Samlades data in _konsekvent_ från olika datakällor?
 * Är datamängden _fullständig_ för olika förhållanden eller scenarier?
 * Återger den insamlade informationen verkligheten _korrekt_ ?

#### 2.8 Algoritmisk rättvisa

[Algoritmisk rättvisa](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) undersöker om algoritmens utformning systematiskt diskriminerar vissa undergrupper av registrerade, vilket kan leda till [potentiell skada](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) i fråga om _fördelning_ (när en grupp nekas resurser eller inte får tillgång till dem) och _tjänsternas kvalitet_ (när AI är mindre träffsäker för vissa undergrupper än för andra.). 

Här kan vi undersöka följande frågor:

 * Utvärderade vi modellens träffsäkerhet för olika undergrupper och förhållanden?
 * Granskade vi systemet med avseende på potentiell skada (t.ex. stereotypisering)?
 * Kan vi ändra data eller träna om modeller för att begränsa identifierad skada?

Utforska resurser som [checklistor för rättvis AI](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) om du vill veta mer.

#### 2.9 Felaktig framställning

[Felaktig framställning av data](https://www.sciencedirect.com/topics/computer-science/misrepresentation) handlar om att fråga sig om vi på ett vilseledande sätt förmedlar insikter från data som rapporterats korrekt för att stödja en önskad berättelse. 

Här kan vi undersöka följande frågor:

 * Rapporterar vi ofullständiga eller felaktiga data?
 * Visualiserar vi data på ett sätt som leder till vilseledande slutsatser?
 * Använder vi selektiva statistiska metoder för att manipulera resultat?
 * Finns det alternativa förklaringar som kan leda till en annan slutsats?

#### 2.10 Fri valfrihet

Illusionen av [fri valfrihet](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) uppstår när systemens ”valarkitekturer” använder beslutsalgoritmer för att styra människor mot ett önskat utfall, samtidigt som det verkar som om de har valmöjligheter och kontroll. Dessa [manipulativa designmönster](https://www.darkpatterns.org/) kan orsaka social och ekonomisk skada för användare. Eftersom användarnas beslut påverkar beteendeprofiler kan dessa åtgärder också styra framtida val och förstärka eller utöka skadans omfattning.

Här kan vi undersöka följande frågor:

 * Förstod användaren vad valet innebar?
 * Kände användaren till (alternativa) val och fördelarna och nackdelarna med vart och ett?
 * Kan användaren senare ångra ett automatiserat eller påverkat val?

### 3. Fallstudier

För att sätta dessa etiska utmaningar i ett verkligt sammanhang är det bra att titta på fallstudier som belyser potentiell skada och konsekvenser för individer och samhället när sådana etiska överträdelser förbises. 

Här är några exempel:

| Etisk utmaning | Fallstudie  | 
|--- |--- |
| **Informerat samtycke** | 1972 - [Tuskegee-studien om syfilis](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) - Afroamerikanska män som deltog i studien utlovades kostnadsfri sjukvård _men blev vilseledda_ av forskare som inte informerade deltagarna om deras diagnos eller om tillgången till behandling. Många deltagare dog, och deras partner eller barn drabbades; studien pågick i 40 år. | 
| **Datasekretess** |  2007 – [Netflix Data Prize](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) gav forskare _10 miljoner anonymiserade filmrankningar från 50 000 kunder_ för att hjälpa till att förbättra rekommendationsalgoritmer. Forskarna kunde dock koppla anonymiserade data till personidentifierbara data i _externa datamängder_ (t.ex. IMDb-kommentarer) – vilket i praktiken gjorde vissa Netflix-prenumeranter ”oanonymiserade”.|
| **Insamlingsbias**  | 2013 – staden Boston [utvecklade Street Bump](https://www.boston.gov/transportation/street-bump), en app där invånare kunde rapportera potthål, vilket gav staden bättre vägdata för att hitta och åtgärda problemen. Men [personer i låginkomstgrupper hade sämre tillgång till bilar och telefoner](https://hbr.org/2013/04/the-hidden-biases-in-big-data), vilket gjorde att problemen på deras vägar inte syntes i appen. Utvecklarna samarbetade med forskare för att hantera frågor om _rättvis tillgång och digitala klyftor_ och därmed främja rättvisa. |
| **Algoritmisk rättvisa** | 2018 – [studien Gender Shades](http://gendershades.org/overview.html) mätte skillnader i felfrekvens mellan grupper med olika hudtoner och binärt kön i kommersiella klassificerare. Separata klagomål om Apple Card 2019 väckte farhågor kring rättvisa; [New York-regulatorns utredning 2021](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) gjorde **inte** några fynd om olaglig diskriminering, men identifierade brister i transparens och kundservice. Skilj mellan ett påstående, en uppmätt skillnad och ett rättsligt avgörande. |
| **Felaktig framställning av data** | 2020 – [Georgias folkhälsomyndighet publicerade diagram över covid-19](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) som verkade vilseleda invånarna om trender i bekräftade fall genom att visa x-axeln i icke-kronologisk ordning. Detta illustrerar hur visualiseringstrick kan ge en missvisande bild. |
| **Illusionen av fritt val** | 2020 – läroappen [ABCmouse betalade $10 miljoner dollar för att förlikas i ett klagomål från FTC](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) där föräldrar fångades i prenumerationer som de inte kunde säga upp. Detta illustrerar mörka mönster i valarkitekturer, där användare styrs mot potentiellt skadliga val. |
| **Datasekretess och användarrättigheter** | 2021 – rapporter om att [Facebook-data för över 530 miljoner användare hade exponerats](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) väckte frågor om underrättelser och transparens. Detta var inte orsaken till den separata [2019 $förlikningen med FTC på 5 miljarder dollar om integritet](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Skilj mellan dokumenterade händelser, rättsliga avgöranden och din etiska bedömning. |

Vill du utforska fler fallstudier? Ta en titt på dessa resurser:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – etiska dilemman inom olika branscher. 
* [Kursen Data Science Ethics](https://www.coursera.org/learn/data-science-ethics#syllabus) – utforskar banbrytande fallstudier.
* [När det har gått fel](https://deon.drivendata.org/examples/) – Deon-checklista med exempel

> 🚨 Tänk på fallstudierna du har sett – har du själv upplevt eller påverkats av en liknande etisk utmaning i ditt liv? Kan du komma på minst en annan fallstudie som illustrerar en av de etiska utmaningar vi har diskuterat i det här avsnittet?

## Tillämpad etik

Vi har pratat om etikbegrepp, utmaningar och fallstudier i verkliga sammanhang. Men hur kommer vi igång med att _tillämpa_ etiska principer och metoder i våra projekt? Och hur kan vi _omsätta_ dessa metoder i praktiken för bättre styrning? Låt oss utforska några lösningar från verkligheten: 

### 1. Yrkesetiska riktlinjer

Yrkesetiska riktlinjer är ett sätt för organisationer att ”uppmuntra” medlemmar att stödja deras etiska principer och uppdragsbeskrivning. Riktlinjerna är _moraliska riktlinjer_ för yrkesmässigt beteende och hjälper anställda eller medlemmar att fatta beslut som följer organisationens principer. De är bara så verkningsfulla som medlemmarnas frivilliga efterlevnad; många organisationer erbjuder dock ytterligare belöningar och sanktioner för att motivera medlemmarna att följa dem.

Exempel:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) etiska riktlinjer
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) uppförandekod (skapad 2013)
 * [ACM:s etiska riktlinjer och uppförandekod](https://www.acm.org/code-of-ethics) (sedan 1993)

> 🚨 Är du medlem i en yrkesorganisation för ingenjörer eller datavetare? Besök organisationens webbplats och se om den har en yrkesetisk kod. Vad säger den om organisationens etiska principer? Hur ”uppmuntrar” den medlemmarna att följa koden?

### 2. Etiska checklistor

Yrkesetiska riktlinjer anger vilket _etiskt beteende_ som förväntas av yrkesutövare, men de [har kända begränsningar](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) när det gäller efterlevnad, särskilt i storskaliga projekt. Många experter inom datavetenskap [förespråkar i stället checklistor](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), som kan **koppla principer till praktiska åtgärder** på ett mer entydigt och handlingsinriktat sätt. 

Checklistor omvandlar frågor till uppgifter med svaren ”ja”/eller ”nej” som kan omsättas i praktiken och följas upp som en del av vanliga arbetsflöden för produktlansering. 

Exempel:

 * [Deon](https://deon.drivendata.org/) – en allmän checklista för dataetik, framtagen utifrån [rekommendationer från branschen](https://deon.drivendata.org/#checklist-citations) med ett kommandoradsverktyg för enkel integrering.
 * [Checklista för integritetsgranskning](https://cyber.harvard.edu/ecommerce/privacyaudit.html) – ger allmän vägledning om hantering av information utifrån juridiska och sociala risker.
 * [Checklista för rättvisa inom AI](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) – har tagits fram av AI-utövare för att stödja införandet och integreringen av rättvisekontroller i AI-utvecklingscykler.
 * [22 frågor om etik inom data och AI](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) – ett mer öppet ramverk, strukturerat för inledande utforskning av etiska frågor kring design, implementering och organisatoriska sammanhang.

### 3. Etiska regleringar

Etik handlar om att definiera gemensamma värderingar och göra det rätta _frivilligt_. **Efterlevnad** handlar om att _följa lagen_ när och där det finns lagstiftning. **Styrning** omfattar i bred bemärkelse alla sätt som organisationer arbetar på för att upprätthålla etiska principer och följa gällande lagar.

I dag tar styrning sig två uttryck inom organisationer. För det första handlar det om att definiera principer för **etisk AI** och införa metoder för att omsätta dem i praktiken i alla AI-relaterade projekt i organisationen. För det andra handlar det om att följa alla myndighetskrävda **dataskyddsbestämmelser** i de regioner där organisationen bedriver verksamhet.

Exempel på dataskydds- och integritetsbestämmelser:

 * `1974`, [USA:s Privacy Act](https://www.justice.gov/opcl/privacy-act-1974) – reglerar _den federala regeringens._ insamling, användning och utlämnande av personuppgifter.
 * `1996`, [USA:s lag om överförbarhet och ansvarighet för sjukförsäkringar (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) – skyddar personliga hälsouppgifter.
 * `1998`, [USA:s lag om skydd av barns integritet på nätet (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) – skyddar barns personuppgifter för barn under 13 år.
 * `2018`, [Allmänna dataskyddsförordningen (GDPR)](https://gdpr-info.eu/) – ger användare rättigheter och skyddar data och integritet.
 * `2018`, [Kaliforniens lag om konsumenters integritet (CCPA)](https://www.oag.ca.gov/privacy/ccpa) ger konsumenter fler _rättigheter_ när det gäller deras (personliga) data.
 * `2021`, Kinas [lag om skydd av personuppgifter](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) antogs och trädde i kraft den 1 november 2021. Detta är en historisk milstolpe, inte en sammanfattning av alla gällande skyldigheter. Kontrollera vilken lagstiftning och vägledning från tillsynsmyndigheter som gäller i din jurisdiktion och vid den aktuella tidpunkten.

> 🚨 EU definierade GDPR (den allmänna dataskyddsförordningen) är fortfarande en av dagens mest inflytelserika dataskyddsregleringar. Visste du att den också definierar [åtta rättigheter för användare](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) för att skydda medborgarnas integritet och personuppgifter på nätet? Ta reda på vilka rättigheterna är och varför de är viktiga.


### 4. Etisk kultur

Observera att det fortfarande finns ett svårgripbart glapp mellan _efterlevnad_ (att göra tillräckligt för att uppfylla ”lagens bokstav”) och att ta itu med [systemiska problem](https://www.coursera.org/learn/data-science-ethics/home/week/4) (som förstelning, informationsasymmetri och orättvis resursfördelning) som kan påskynda användningen av AI som vapen. 

Det senare kräver [samarbetsinriktade metoder för att skapa etiska kulturer](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) som bygger känslomässiga band och gemensamma värderingar som omsätts konsekvent _i organisationer_ och i branschen. Det kräver fler [formaliserade dataetiska kulturer](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) i organisationer – där _vem som helst_ kan [dra i Andon-snöret](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (för att lyfta etiska frågor tidigt i processen) och där _etiska bedömningar_ (t.ex. vid rekrytering) blir ett grundläggande kriterium när team sätts samman för AI-projekt.

---

## [Kunskapsquiz efter föreläsningen](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Repetition och självstudier 

Kurser och böcker hjälper till att förstå grundläggande etikbegrepp och utmaningar, medan fallstudier och verktyg hjälper till att tillämpa etik i verkliga sammanhang. Här är några resurser att börja med.

* [Maskininlärning för nybörjare](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) – lektion om rättvisa från Microsoft.
* [Principer för ansvarsfull AI](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) – kostnadsfri lärväg från Microsoft Learn.
* [Etik och datavetenskap](https://resources.oreilly.com/examples/0636920203964) – e-bok från O’Reilly (M. Loukides, H. Mason m.fl.)
* [Data Science Ethics](https://www.coursera.org/learn/data-science-ethics#syllabus) – webbkurs från University of Michigan.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – fallstudier från University of Texas.

## Uppgift

[Skriv en fallstudie om dataetik](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->