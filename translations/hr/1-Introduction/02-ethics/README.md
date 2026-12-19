# Uvod u etiku podataka

|![ Sketchnote autorice [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/hr/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Etika podatkovne znanosti – _Sketchnote autorice [@nitya](https://twitter.com/nitya)_ |

---

Svi smo građani podataka koji žive u svijetu prožetom podacima.

Tržišta podataka omogućuju organizacijama razmjenu skupova podataka. Kao **razvojni programeri aplikacija**, možemo integrirati uvide utemeljene na podacima i automatizaciju utemeljenu na algoritmima u korisnička iskustva, no dostupnost ne znači da za to postoji dopuštenje, da su podaci kvalitetni ili prikladni. Moramo uzeti u obzir i moguću štetu kada se algoritmi upotrebljavaju u velikom opsegu.

Za **znanstvenike koji se bave podacima**, velike zbirke osobnih i bihevioralnih podataka omogućuju detaljno profiliranje. Takvi profili mogu utjecati na odluke, a da ljudi ne razumiju kako. To otvara pitanja privatnosti, autonomije, informiranog pristanka i nužnosti samog prikupljanja podataka. Ovdje navedena načela ne ovise o određenoj prognozi svjetske količine podataka.

Etika podataka _nužne zaštitne mjere_ za podatkovnu znanost i inženjerstvo, koje nam pomažu svesti na najmanju moguću mjeru potencijalnu štetu i neželjene posljedice. Ilustracija Gartnerova ciklusa popularnosti iz 2020. u nastavku povijesni je primjer zanimanja industrije za ta pitanja, a ne aktualna prognoza.

![Gartnerov ciklus popularnosti za umjetnu inteligenciju – 2020.](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

U ovoj ćemo lekciji istražiti zanimljivo područje etike podataka – od temeljnih pojmova i izazova do studija slučaja i primijenjenih koncepata umjetne inteligencije, kao što je upravljanje – koji pomažu uspostaviti etičku kulturu u timovima i organizacijama koje rade s podacima i umjetnom inteligencijom.




## Ciljevi učenja i preduvjeti

Nadovežite se na proces podatkovne znanosti iz lekcije 01 kako biste prepoznali pogođene osobe, razlikovali etička pitanja od pravnih zaključaka i predložili praktične zaštitne mjere. Nisu potrebni programiranje ni korisnički račun. Povijesni primjeri prikazuju načela; ne predstavljaju aktualni pravni savjet.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Osnovne definicije

Započnimo razumijevanjem osnovne terminologije.

Riječ „etika” dolazi od [grčke riječi „ethikos”](https://en.wikipedia.org/wiki/Ethics) (i njezina korijena „ethos”) što znači _karakter ili moralna narav_. 

**Etika** bavi se zajedničkim vrijednostima i moralnim načelima koja upravljaju našim ponašanjem u društvu. Etika se ne temelji na zakonima, već na
općeprihvaćenim normama o tome što je „ispravno, a što pogrešno”. Međutim, etička razmatranja mogu utjecati na inicijative korporativnog upravljanja i državne propise koji stvaraju veće poticaje za usklađenost.

**Etika podataka** nova je [grana etike](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) koja „proučava i procjenjuje moralne probleme povezane s _podacima, algoritmima i pripadajućim praksama_". Ovdje se **"podaci"** odnose na aktivnosti povezane sa stvaranjem, bilježenjem, kuriranjem, obradom, širenjem, dijeljenjem i upotrebom, **"algoritmi"** odnose se na umjetnu inteligenciju, agente, strojno učenje i robote, a **"prakse"** odnose se na teme poput odgovorne inovacije, programiranja, hakiranja i etičkih kodeksa.

**Primijenjena etika** jest [praktična primjena moralnih razmatranja](https://en.wikipedia.org/wiki/Applied_ethics). To je postupak istraživanja etičkih pitanja u _stvarnim radnjama, proizvodima i procesima_, te poduzimanja korektivnih mjera kako bi ostali usklađeni s našim etičkim vrijednostima.

**Etička kultura** odnosi se na [_operacionalizaciju_ primijenjene etike](https://hbr.org/2019/05/how-to-design-an-ethical-organization) kako bismo osigurali dosljedno i skalabilno usvajanje etičkih načela i praksi u cijeloj organizaciji. Uspješne etičke kulture definiraju etička načela na razini cijele organizacije, pružaju smislene poticaje za usklađenost i jačaju etičke norme poticanjem i promicanjem poželjnih ponašanja na svim razinama organizacije.


## Etički koncepti

U ovom ćemo odjeljku raspraviti koncepte poput **zajedničkih vrijednosti** (načela) i **etičkih izazova** (problema) u etici podataka – te istražiti **studije slučaja** koje će vam pomoći razumjeti te koncepte u stvarnim kontekstima.

### 1. Etička načela

Svaka strategija etike podataka počinje definiranjem _etičkih načela_ – „zajedničkih vrijednosti” koje opisuju prihvatljiva ponašanja i usmjeravaju usklađeno djelovanje u našim projektima koji se bave podacima i umjetnom inteligencijom. Možete ih definirati na individualnoj ili timskoj razini. Međutim, većina velikih organizacija navodi ih u _etičkoj umjetnoj inteligenciji_ u obliku misije ili okvira koji se definira na korporativnoj razini i dosljedno provodi u svim timovima.

**Primjer:** Misija tvrtke Microsoft za [odgovornu umjetnu inteligenciju](https://www.microsoft.com/en-us/ai/responsible-ai) glasi: _"Predani smo razvoju umjetne inteligencije utemeljene na etičkim načelima kojima su ljudi na prvome mjestu"_ – u okviru je navedeno 6 etičkih načela:

![Odgovorna umjetna inteligencija u Microsoftu](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Ukratko ćemo istražiti ta načela. _Transparentnost_ i _odgovornost_ temeljne su vrijednosti na kojima počivaju druga načela – zato ćemo započeti njima:

* [**Odgovornost**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) čini stručnjake _odgovornima_ za njihov rad s podacima i umjetnom inteligencijom te za usklađenost s tim etičkim načelima.
* [**Transparentnost**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) osigurava da su aktivnosti povezane s podacima i umjetnom inteligencijom _razumljive_ (protumačive) korisnicima te objašnjava što stoji iza odluka i zašto su donesene.
* [**Pravednost**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) – usmjerena je na to da se umjetna inteligencija prema _svim ljudima_ odnosi pravedno, uz rješavanje sustavnih ili implicitnih sociotehničkih pristranosti u podacima i sustavima.
* [**Pouzdanost i sigurnost**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – osiguravaju da se umjetna inteligencija ponaša _dosljedno_ u skladu s definiranim vrijednostima te da se potencijalna šteta i neželjene posljedice svedu na najmanju moguću mjeru.
* [**Privatnost i sigurnost**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – odnose se na razumijevanje podrijetla podataka i pružanje _zaštite privatnosti podataka i povezanih zaštita_ korisnicima.
* [**Inkluzivnost**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – odnosi se na namjerno osmišljavanje rješenja umjetne inteligencije i njihovu prilagodbu kako bi zadovoljila _širok raspon ljudskih potreba_ i sposobnosti.

> 🚨 Razmislite o tome kako bi mogla izgledati vaša misija etike podataka. Istražite okvire za etičku umjetnu inteligenciju drugih organizacija – evo primjera: [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles), i [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Koje su im zajedničke vrijednosti? Kako su ta načela povezana s proizvodom umjetne inteligencije ili industrijom u kojoj djeluju?

### 2. Etički izazovi

Nakon što definiramo etička načela, sljedeći je korak procijeniti jesu li naše aktivnosti povezane s podacima i umjetnom inteligencijom usklađene s tim zajedničkim vrijednostima. Razmotrite svoje aktivnosti u dvjema kategorijama: _prikupljanje podataka_ i _dizajn algoritama_. 

Aktivnosti povezane s prikupljanjem podataka vjerojatno će uključivati **osobne podatke** ili osobne podatke na temelju kojih se može utvrditi identitet (PII) prepoznatljivih živih osoba. To uključuje [različite vrste neosobnih podataka](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) koje _zajedno_ omogućuju utvrđivanje identiteta pojedinca. Etički izazovi mogu se odnositi na _privatnost podataka_, _vlasništvo nad podacima_, i srodne teme poput _informiranog pristanka_ i _prava intelektualnog vlasništva_ korisnika.

Aktivnosti povezane s dizajnom algoritama uključivat će prikupljanje i kuriranje **skupova podataka**, koji se zatim upotrebljavaju za treniranje i implementaciju **podatkovnih modela** koji predviđaju ishode ili automatiziraju odluke u stvarnim kontekstima. Etički izazovi mogu proizaći iz _pristranosti skupa podataka_, _kvalitete podataka_ i srodnih pitanja, _nepravednosti_ , i _pogrešnog prikazivanja_ u algoritmima – uključujući neke probleme koji su sustavne naravi.

U oba slučaja, etički izazovi ukazuju na područja u kojima naše aktivnosti mogu biti u sukobu sa zajedničkim vrijednostima. Kako bismo otkrili, ublažili, smanjili ili uklonili te probleme, moramo postavljati moralna pitanja o tome je li nešto „da/ili ne” u vezi s našim aktivnostima, a zatim prema potrebi poduzeti korektivne mjere. Pogledajmo neke etičke izazove i moralna pitanja koja otvaraju:


#### 2.1 Vlasništvo nad podacima

Prikupljanje podataka često uključuje osobne podatke na temelju kojih se mogu utvrditi identiteti ispitanika. [Vlasništvo nad podacima](https://permission.io/blog/data-ownership) odnosi se na _kontrolu_ i [_prava korisnika_](https://permission.io/blog/data-ownership) povezana sa stvaranjem, obradom i širenjem podataka. 

Moralna pitanja koja trebamo postaviti jesu: 

 * Tko je vlasnik podataka? (korisnik ili organizacija)
 * Koja prava imaju ispitanici? (npr. pristup, brisanje, prenosivost)
 * Koja prava imaju organizacije? (npr. ispravak zlonamjernih korisničkih recenzija)

#### 2.2 Informirani pristanak

[Informirani pristanak](https://legaldictionary.net/informed-consent/) označava čin kojim korisnici pristaju na neku aktivnost, (poput prikupljanja podataka,) uz _potpuno razumijevanje_ relevantnih činjenica, uključujući svrhu, moguće rizike i alternative. 

Pitanja koja ovdje treba razmotriti jesu:

 * Je li korisnik, odnosno (ispitanik,) dao dopuštenje za prikupljanje i upotrebu podataka?
 * Je li korisnik razumio svrhu prikupljanja tih podataka?
 * Je li korisnik razumio moguće rizike svojeg sudjelovanja?

#### 2.3 Intelektualno vlasništvo

[Intelektualno vlasništvo](https://en.wikipedia.org/wiki/Intellectual_property) odnosi se na nematerijalne tvorevine nastale ljudskim djelovanjem koje mogu _imati ekonomsku vrijednost_ za pojedince ili poduzeća. 

Pitanja koja ovdje treba razmotriti jesu:

 * Jesu li prikupljeni podaci imali ekonomsku vrijednost za korisnika ili poduzeće?
 * Ima li **korisnik** ovdje intelektualno vlasništvo?
 * Ima li **organizacija** ovdje intelektualno vlasništvo?
 * Ako ta prava postoje, kako ih štitimo?

#### 2.4 Privatnost podataka

[Privatnost podataka](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) ili informacijska privatnost odnosi se na očuvanje privatnosti korisnika i zaštitu njihova identiteta u vezi s osobnim podacima na temelju kojih se može utvrditi identitet. 

Pitanja koja ovdje treba razmotriti jesu:

 * Jesu li (osobni) podaci korisnika zaštićeni od hakiranja i curenja?
 * Mogu li podacima korisnika pristupiti samo ovlašteni korisnici i to samo u odgovarajućim okolnostima?
 * Čuva li se anonimnost korisnika prilikom dijeljenja ili širenja podataka?
 * Može li se nekome ponovno utvrditi identitet povezivanjem ovog skupa podataka s drugim informacijama?


#### 2.5 Pravo na zaborav

Pravo [na zaborav](https://en.wikipedia.org/wiki/Right_to_be_forgotten) ili [pravo na brisanje](https://www.gdpreu.org/right-to-be-forgotten/) pruža korisnicima dodatnu zaštitu osobnih podataka. Točnije, daje im pravo zatražiti brisanje ili uklanjanje osobnih podataka iz internetskih pretraživanja i s drugih mjesta, _u određenim okolnostima_ – što im omogućuje novi početak na internetu, bez posljedica zbog prošlih postupaka.

Pitanja koja ovdje treba razmotriti jesu:

 * Omogućuje li sustav ispitanicima da zatraže brisanje podataka?
 * Treba li povlačenje korisnikova pristanka pokrenuti automatsko brisanje podataka?
 * Jesu li podaci prikupljeni bez pristanka ili nezakonitim putem?
 * Jesmo li usklađeni s državnim propisima o privatnosti podataka?


#### 2.6 Pristranost skupa podataka

Pristranost skupa podataka ili [pristranost pri prikupljanju](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) odnosi se na odabir _nereprezentativnog_ podskupa podataka za razvoj algoritama, što može dovesti do nepravednih ishoda za različite skupine. Vrste pristranosti uključuju pristranost odabira ili uzorkovanja, pristranost dobrovoljaca i pristranost instrumenta. 

Pitanja koja ovdje treba razmotriti jesu:

 * Jesmo li odabrali reprezentativan skup ispitanika?
 * Jesmo li testirali prikupljeni ili kurirani skup podataka na različite pristranosti?
 * Možemo li ublažiti ili ukloniti otkrivene pristranosti?

#### 2.7 Kvaliteta podataka

[Kvaliteta podataka](https://lakefs.io/data-quality-testing/) odnosi se na valjanost kuriranog skupa podataka koji se upotrebljava za razvoj algoritama te provjerava zadovoljavaju li značajke i zapisi zahtjeve za razinom točnosti i dosljednosti potrebnom za našu svrhu primjene umjetne inteligencije.

Pitanja koja ovdje treba razmotriti jesu:

 * Jesmo li zabilježili valjane _značajke_ za naš slučaj upotrebe?
 * Jesu li podaci zabilježeni _dosljedno_ u različitim izvorima podataka?
 * Je li skup podataka _potpun_ za različite uvjete ili scenarije?
 * Jesu li informacije zabilježene _točno_ tako da odražavaju stvarnost?

#### 2.8 Pravednost algoritama

[Pravednost algoritama](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) provjerava diskriminira li dizajn algoritma sustavno određene podskupine ispitanika, što dovodi do [moguće štete](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) pri _raspodjeli_ (kada se toj skupini uskraćuju resursi) i _kvaliteti usluge_ (kada je umjetna inteligencija manje točna za neke podskupine nego za druge). 

Pitanja koja ovdje treba razmotriti jesu:

 * Jesmo li procijenili točnost modela za različite podskupine i uvjete?
 * Jesmo li ispitali moguću štetu koju sustav može prouzročiti, (npr. stereotipiziranje?)?
 * Možemo li izmijeniti podatke ili ponovno trenirati modele kako bismo ublažili utvrđenu štetu?

Istražite resurse poput [kontrolnih popisa za pravednost umjetne inteligencije](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) da biste saznali više.

#### 2.9 Pogrešno prikazivanje

[Pogrešno prikazivanje podataka](https://www.sciencedirect.com/topics/computer-science/misrepresentation) odnosi se na pitanje prikazujemo li uvide iz iskreno prikupljenih podataka na obmanjujući način kako bismo poduprli željeni narativ. 

Pitanja koja ovdje treba razmotriti jesu:

 * Prikazujemo li nepotpune ili netočne podatke?
 * Vizualiziramo li podatke na način koji dovodi do pogrešnih zaključaka?
 * Upotrebljavamo li selektivne statističke metode za manipulaciju ishodima?
 * Postoje li alternativna objašnjenja koja bi mogla dovesti do drukčijeg zaključka?

#### 2.10 Slobodan izbor

Iluzija [slobodnog izbora](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) nastaje kada „arhitekture izbora” u sustavima upotrebljavaju algoritme za donošenje odluka kako bi usmjerile ljude prema željenom ishodu, a pritom im se čini da imaju mogućnost izbora i kontrolu. Ti [obrasci obmane](https://www.darkpatterns.org/) mogu nanijeti društvenu i ekonomsku štetu korisnicima. Budući da odluke korisnika utječu na profile ponašanja, takve aktivnosti mogu usmjeravati buduće odluke i time pojačati ili produljiti učinak te štete.

Pitanja koja ovdje treba razmotriti jesu:

 * Je li korisnik razumio posljedice svojeg izbora?
 * Je li korisnik bio svjestan (alternativnih) mogućnosti izbora te prednosti i nedostataka svake od njih?
 * Može li korisnik naknadno poništiti automatizirani izbor ili izbor na koji je netko utjecao?

### 3. Studije slučaja

Kako bismo ove etičke izazove smjestili u kontekst stvarnog svijeta, korisno je pogledati studije slučaja koje ističu moguću štetu i posljedice za pojedince i društvo kada se takva kršenja etičkih načela zanemaruju. 

Evo nekoliko primjera:

| Etički izazov | Studija slučaja  | 
|--- |--- |
| **Informirani pristanak** | 1972 - [Studija o sifilisu u Tuskegeeju](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) – Afroameričkim muškarcima koji su sudjelovali u studiji obećana je besplatna medicinska skrb _ali su bili obmanuti_ jer ih istraživači nisu obavijestili o dijagnozi ni o dostupnosti liječenja. Mnogi su ispitanici umrli, a njihove su partnerice ili djeca bile pogođene; studija je trajala 40 godina. | 
| **Privatnost podataka** |  2007. – [Netflixova nagrada za podatke](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) istraživačima je pružila _10 milijuna anonimiziranih ocjena filmova od 50 tisuća korisnika_ kako bi pomogla poboljšati algoritme za preporuke. Međutim, istraživači su uspjeli povezati anonimizirane podatke s osobnim podacima u _vanjskim skupovima podataka_ (npr. komentarima na IMDb-u) – čime su zapravo „deanonimizirali” neke pretplatnike Netflixa.|
| **Pristranost pri prikupljanju podataka**  | 2013. – Grad Boston [razvio je Street Bump](https://www.boston.gov/transportation/street-bump), aplikaciju koja je građanima omogućila prijavljivanje rupa na cestama, čime je grad dobio bolje podatke o cestama za pronalaženje i saniranje problema. Međutim, [ljudi s nižim primanjima imali su slabiji pristup automobilima i telefonima](https://hbr.org/2013/04/the-hidden-biases-in-big-data), zbog čega problemi s njihovim cestama nisu bili vidljivi u toj aplikaciji. Programeri su surađivali s akademicima kako bi riješili pitanja _pravednog pristupa i digitalnog jaza_ radi pravičnosti. |
| **Algoritamska pravednost** | 2018. – Studija [Gender Shades](http://gendershades.org/overview.html) mjerila je razlike u stopi pogrešaka među skupinama različitih tonova kože i binarnih rodnih skupina u komercijalnim klasifikatorima. Zasebne pritužbe iz 2019. na Apple Card potaknule su zabrinutost za pravednost; istraga [njujorškog regulatora iz 2021.](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) nije **utvrdila** dokaze o nezakonitoj diskriminaciji, ali je ukazala na nedostatke u transparentnosti i korisničkoj službi. Razlikujte tvrdnju, izmjerenu razliku i pravni zaključak. |
| **Pogrešno prikazivanje podataka** | 2020. – [Ministarstvo javnog zdravstva Georgije objavilo je grafikone o bolesti COVID-19](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) koji su naizgled dovodili građane u zabludu o trendovima potvrđenih slučajeva jer na osi x podaci nisu bili poredani kronološki. To je primjer pogrešnog prikazivanja podataka vizualnim trikovima. |
| **Iluzija slobodnog izbora** | 2020. – Aplikacija za učenje [ABCmouse platila je $10 milijuna dolara kako bi nagodila pritužbu FTC-a](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) u kojoj su roditelji bili primorani plaćati pretplate koje nisu mogli otkazati. To je primjer manipulativnih obrazaca u oblikovanju izbora, kojima se korisnike navodilo na potencijalno štetne odluke. |
| **Privatnost podataka i prava korisnika** | 2021. – Izvještaji o tome da su [podaci Facebooka bili izloženi za više od 530 milijuna korisnika](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) potaknuli su pitanja o obavješćivanju i transparentnosti. To nije bio uzrok zasebne nagodbe s FTC-om o privatnosti u iznosu od [2019 $5 milijardi dolara](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Razlikujte dokumentirane događaje, pravne zaključke i vlastitu etičku procjenu. |

Želite istražiti još studija slučaja? Pogledajte ove izvore:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – etičke dileme u različitim industrijama. 
* [Tečaj o etici podatkovne znanosti](https://www.coursera.org/learn/data-science-ethics#syllabus) – obrađene su važne studije slučaja.
* [Gdje je došlo do problema](https://deon.drivendata.org/examples/) – kontrolni popis deon s primjerima

> 🚨 Razmislite o studijama slučaja s kojima ste se upoznali – jeste li u životu iskusili sličan etički izazov ili je on utjecao na vas? Možete li navesti barem još jednu studiju slučaja koja prikazuje jedan od etičkih izazova o kojima smo govorili u ovom odjeljku?

## Primijenjena etika

Razgovarali smo o etičkim pojmovima, izazovima i studijama slučaja u kontekstu stvarnog svijeta. No kako početi _primjenjivati_ etička načela i prakse u našim projektima? I kako možemo _operacionalizirati_ te prakse radi boljeg upravljanja? Istražimo neka rješenja iz stvarnog svijeta: 

### 1. Profesionalni kodeksi

Profesionalni kodeksi jedna su od mogućnosti kojima organizacije mogu „potaknuti” članove da podrže svoja etička načela i izjavu o misiji. Kodeksi su _moralne smjernice_ za profesionalno ponašanje koje zaposlenicima ili članovima pomažu donositi odluke usklađene s načelima njihove organizacije. Njihova je učinkovitost ograničena na dobrovoljno pridržavanje članova; međutim, mnoge organizacije nude dodatne nagrade i kazne kako bi članove potaknule na pridržavanje.

Primjeri uključuju:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Etički kodeks
 * [Udruga podatkovne znanosti](http://datascienceassn.org/code-of-conduct.html) Kodeks ponašanja (izrađen 2013.)
 * [Etički kodeks i kodeks profesionalnog ponašanja ACM-a](https://www.acm.org/code-of-ethics) (na snazi od 1993.)

> 🚨 Jeste li član profesionalne inženjerske organizacije ili organizacije za podatkovnu znanost? Posjetite njezinu mrežnu stranicu i provjerite definira li profesionalni etički kodeks. Što vam to govori o njezinim etičkim načelima? Kako „potiče” članove da se pridržavaju kodeksa?

### 2. Etički kontrolni popisi

Dok profesionalni kodeksi definiraju obvezno _etičko ponašanje_ stručnjaka, njihovo [provođenje ima poznata ograničenja](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) osobito u velikim projektima. Umjesto toga, mnogi stručnjaci za podatkovnu znanost [zagovaraju kontrolne popise](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), koji mogu **povezati načela s praksom** na određeniji i provediviji način. 

Kontrolni popisi pretvaraju pitanja u zadatke „da/ili ne” koje je moguće operacionalizirati i pratiti u sklopu standardnih tijekova rada za izdavanje proizvoda. 

Primjeri uključuju:

 * [Deon](https://deon.drivendata.org/) – opći kontrolni popis za etiku podataka izrađen na temelju [preporuka iz industrije](https://deon.drivendata.org/#checklist-citations) s alatom naredbenog retka za jednostavnu integraciju.
 * [Kontrolni popis za reviziju privatnosti](https://cyber.harvard.edu/ecommerce/privacyaudit.html) – pruža opće smjernice za postupanje s informacijama s pravnog i društvenog stajališta.
 * [Kontrolni popis za pravednost umjetne inteligencije](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) – izradili su ga stručnjaci za umjetnu inteligenciju kako bi poduprli uvođenje i integraciju provjera pravednosti u cikluse razvoja umjetne inteligencije.
 * [22 pitanja o etici u području podataka i umjetne inteligencije](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) – otvoreniji okvir strukturiran za početno istraživanje etičkih pitanja u dizajnu, provedbi i organizacijskom kontekstu.

### 3. Etički propisi

Etika se bavi definiranjem zajedničkih vrijednosti i činjenjem onoga što je ispravno _dobrovoljno_. **Usklađenost** znači _poštivanje zakona_ ako su i gdje su definirani. **Upravljanje** u širem smislu obuhvaća sve načine na koje organizacije djeluju kako bi provodile etička načela i poštivale utvrđene zakone.

Danas upravljanje u organizacijama ima dva oblika. Prvo, riječ je o definiranju načela za **etičku umjetnu inteligenciju** i uspostavljanju praksi kojima se njihovo usvajanje operacionalizira u svim projektima organizacije povezanima s umjetnom inteligencijom. Drugo, riječ je o usklađivanju sa svim zakonski propisanim državnim **propisima o zaštiti podataka** u područjima u kojima organizacija djeluje.

Primjeri propisa o zaštiti podataka i privatnosti:

 * `1974`, [Zakon o privatnosti SAD-a](https://www.justice.gov/opcl/privacy-act-1974) – uređuje _prikupljanje, upotrebu i otkrivanje podataka od strane savezne vlade._ o osobnim podacima.
 * `1996`, [Zakon SAD-a o prenosivosti i odgovornosti zdravstvenog osiguranja (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) – štiti osobne zdravstvene podatke.
 * `1998`, [Zakon SAD-a o zaštiti privatnosti djece na internetu (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) – štiti privatnost podataka djece mlađe od 13 godina.
 * `2018`, [Opća uredba o zaštiti podataka (GDPR)](https://gdpr-info.eu/) – propisuje prava korisnika te zaštitu podataka i privatnosti.
 * `2018`, [Kalifornijski zakon o privatnosti potrošača (CCPA)](https://www.oag.ca.gov/privacy/ccpa) potrošačima daje veća _prava_ nad njihovim (osobnim) podacima.
 * `2021`, kineski [Zakon o zaštiti osobnih podataka](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) donesen je i stupio je na snagu 1. studenoga 2021. To je važna povijesna prekretnica, a ne sažetak svih trenutačnih obveza. Provjerite zakon i smjernice regulatora koji se primjenjuju na vašu jurisdikciju i datum.

> 🚨 Europska unija definirala je GDPR, odnosno (Opću uredbu o zaštiti podataka, koja) i danas ostaje jedan od najutjecajnijih propisa o privatnosti podataka. Jeste li znali da definira i [8 prava korisnika](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) za zaštitu digitalne privatnosti i osobnih podataka građana? Saznajte koja su to prava i zašto su važna.


### 4. Etička kultura

Imajte na umu da i dalje postoji nematerijalni jaz između _usklađenosti_ (odnosno činjenja dovoljno da se zadovolji „slovo zakona”) i rješavanja [sistemskih problema](https://www.coursera.org/learn/data-science-ethics/home/week/4) (poput okoštavanja, informacijske asimetrije i nepravedne raspodjele) koji mogu ubrzati pretvaranje umjetne inteligencije u oružje. 

Za potonje su potrebni [suradnički pristupi oblikovanju etičkih kultura](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) koje grade emocionalne veze i dosljedne zajedničke vrijednosti _u svim organizacijama_ u toj industriji. To zahtijeva više [formaliziranih kultura etike podataka](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) u organizacijama – kako bi se omogućilo _svakome_ da [povuče Andonovu uzicu](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (i rano u procesu izrazi etičku zabrinutost) te da se _etičke procjene_ (npr. pri zapošljavanju) postave kao temeljni kriterij za sastavljanje timova na projektima umjetne inteligencije.

---

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Ponavljanje i samostalno učenje 

Tečajevi i knjige pomažu u razumijevanju temeljnih etičkih pojmova i izazova, dok studije slučaja i alati pomažu u primjeni etičkih praksi u stvarnom svijetu. Evo nekoliko izvora za početak.

* [Strojno učenje za početnike](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) – lekcija o pravednosti, Microsoft.
* [Načela odgovorne umjetne inteligencije](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) – besplatna obrazovna putanja na Microsoft Learnu.
* [Etika i podatkovna znanost](https://resources.oreilly.com/examples/0636920203964) – e-knjiga O’Reillyja (M. Loukides, H. Mason i drugi)
* [Etika podatkovne znanosti](https://www.coursera.org/learn/data-science-ethics#syllabus) – internetski tečaj Sveučilišta Michigan.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – studije slučaja sa Sveučilišta Teksas.

## Zadatak

[Napišite studiju slučaja o etici podataka](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->