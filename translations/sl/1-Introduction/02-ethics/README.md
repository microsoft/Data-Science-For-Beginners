# Uvod v etiko podatkov

|![ Sketchnote avtorja [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sl/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Etika podatkovne znanosti – _Sketchnote avtorja [@nitya](https://twitter.com/nitya)_ |

---

Vsi smo državljani podatkovnega sveta, v katerem se vse spreminja v podatke.

Podatkovne tržnice organizacijam omogočajo izmenjavo naborov podatkov. Kot **razvijalci aplikacij**, lahko v uporabniške izkušnje vključujemo vpoglede, ki temeljijo na podatkih, in avtomatizacijo na podlagi algoritmov, vendar sama razpoložljivost še ne pomeni, da imamo dovoljenje, da so podatki kakovostni ali primerni. Upoštevati moramo tudi morebitno škodo, ki jo algoritmi povzročijo pri obsežni uporabi.

Za **podatkovne znanstvenike**, velike zbirke osebnih in vedenjskih podatkov omogočajo podrobno profiliranje. Takšni profili lahko vplivajo na odločitve, ne da bi ljudje razumeli, kako. To odpira vprašanja zasebnosti, avtonomije, informiranega soglasja in tega, ali je zbiranje podatkov sploh potrebno. Tukajšnja načela niso odvisna od določene napovedi svetovne količine podatkov.

Etika podatkov je _nujna varovalka_ za podatkovno znanost in inženirstvo, ki nam pomaga zmanjšati morebitno škodo in nenamerne posledice. Naslednja ilustracija Gartnerja iz leta 2020 je zgodovinski primer zanimanja panoge za ta vprašanja in ne aktualna napoved.

![Gartnerjev cikel navdušenja nad umetno inteligenco – 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

V tej lekciji bomo raziskali zanimivo področje etike podatkov – od temeljnih konceptov in izzivov do študij primerov in uporabnih konceptov umetne inteligence, kot je upravljanje, ki ekipam in organizacijam, ki delajo s podatki in umetno inteligenco, pomagajo vzpostaviti etično kulturo.




## Učni cilji in predpogoji

Nadgradite proces podatkovne znanosti iz lekcije 01: prepoznajte prizadete ljudi, ločite etične pomisleke od pravnih ugotovitev in predlagajte praktične varovalke. Programiranje ali račun ni potreben. Zgodovinski primeri ponazarjajo načela in ne predstavljajo aktualnega pravnega nasveta.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Osnovne opredelitve

Začnimo z razumevanjem osnovnega izrazoslovja.

Beseda »etika« izvira iz [grške besede »ethikos«](https://en.wikipedia.org/wiki/Ethics) (in njenega korena »ethos«) s pomenom _značaj ali moralna narava_. 

**Etika** se ukvarja s skupnimi vrednotami in moralnimi načeli, ki usmerjajo naše vedenje v družbi. Etika ne temelji na zakonih, temveč na
splošno sprejetih normah o tem, kaj je »prav in kaj narobe«. Vendar lahko etični premisleki vplivajo na pobude za upravljanje podjetij in vladne predpise, ki spodbujajo skladnost.

**Etika podatkov** je [nova veja etike](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) ki »preučuje in vrednoti moralne probleme, povezane s _podatki, algoritmi in z njimi povezanimi praksami_". Pri tem se pojem **"podatki"** nanaša na dejanja, povezana z ustvarjanjem, beleženjem, urejanjem, obdelavo, razširjanjem, deljenjem in uporabo, pojem **"algoritmi"** na umetno inteligenco, agente, strojno učenje in robote, pojem **"prakse"** pa na teme, kot so odgovorne inovacije, programiranje, hekanje in etični kodeksi.«

**Uporabna etika** je [praktična uporaba moralnih premislekov](https://en.wikipedia.org/wiki/Applied_ethics). Gre za proces raziskovanja etičnih vprašanj pri _dejanjih, izdelkih in procesih v resničnem svetu_, ter nato sprejemanja korektivnih ukrepov, da ostanejo usklajeni z našimi etičnimi vrednotami.

**Etična kultura** se nanaša na [_uvajanje v prakso_ uporabne etike](https://hbr.org/2019/05/how-to-design-an-ethical-organization) in zagotavlja, da se naša etična načela in prakse dosledno ter v velikem obsegu uveljavljajo v celotni organizaciji. Uspešne etične kulture opredeljujejo etična načela za celotno organizacijo, zagotavljajo smiselne spodbude za skladnost ter krepijo etične norme s spodbujanjem in uveljavljanjem želenega vedenja na vseh ravneh organizacije.


## Etični koncepti

V tem razdelku bomo obravnavali koncepte, kot so **skupne vrednote** (načela) in **etični izzivi** (problemi) na področju etike podatkov ter raziskali **študije primerov** ki vam bodo pomagale razumeti te koncepte v resničnih okoliščinah.

### 1. Etična načela

Vsaka strategija etike podatkov se začne z opredelitvijo _etičnih načel_ – »skupnih vrednot«, ki opisujejo sprejemljivo vedenje in usmerjajo skladno ravnanje v naših projektih s podatki in umetno inteligenco. Opredelite jih lahko na ravni posameznika ali ekipe. Vendar jih večina velikih organizacij opredeli v _etični umetni inteligenci_ kot del izjave o poslanstvu ali okvira, določenega na ravni podjetja in dosledno uveljavljenega v vseh ekipah.

**Primer:** Microsoftova [odgovorna umetna inteligenca](https://www.microsoft.com/en-us/ai/responsible-ai) v izjavi o poslanstvu navaja: _"Zavezani smo napredku umetne inteligence, ki ga usmerjajo etična načela in ki postavlja ljudi na prvo mesto"_ – v spodnjem okviru je opredeljenih šest etičnih načel:

![Odgovorna umetna inteligenca pri Microsoftu](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Na kratko si oglejmo ta načela. _Transparentnost_ in _odgovornost_ sta temeljni vrednoti, na katerih temeljijo druga načela – zato začnimo z njima:

* [**Odgovornost**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) zagotavlja, da so izvajalci _odgovorni_ za svoje dejavnosti na področju podatkov in umetne inteligence ter za skladnost s temi etičnimi načeli.
* [**Transparentnost**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) zagotavlja, da so dejanja na področju podatkov in umetne inteligence _razumljiva_ (in razložljiva) uporabnikom ter pojasnjuje, kaj se skriva za odločitvami in zakaj so bile sprejete.
* [**Pravičnost**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) se osredotoča na zagotavljanje, da umetna inteligenca vse _ljudi_ obravnava pravično ter odpravlja sistemske ali implicitne sociotehnične pristranskosti v podatkih in sistemih.
* [**Zanesljivost in varnost**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) zagotavljata, da se umetna inteligenca vede _dosledno_ v skladu z opredeljenimi vrednotami ter zmanjšuje morebitno škodo in nenamerne posledice.
* [**Zasebnost in varnost**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) sta povezani z razumevanjem izvora podatkov in zagotavljanjem _zasebnosti podatkov ter s tem povezanih zaščitnih ukrepov_ za uporabnike.
* [**Vključevanje**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) pomeni premišljeno oblikovanje rešitev umetne inteligence in njihovo prilagajanje, da ustrezajo _širokemu razponu človeških potreb_ in zmožnosti.

> 🚨 Razmislite, kakšna bi lahko bila vaša izjava o poslanstvu glede etike podatkov. Raziščite okvire za etično umetno inteligenco drugih organizacij – tukaj je nekaj primerov: [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles)in [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Katere skupne vrednote imajo? Kako so ta načela povezana z izdelki umetne inteligence ali panogo, v kateri delujejo?

### 2. Etični izzivi

Ko opredelimo etična načela, je naslednji korak ocena naših dejanj na področju podatkov in umetne inteligence ter preverjanje, ali so skladna s temi skupnimi vrednotami. Razmislite o svojih dejanjih v dveh kategorijah: _zbiranje podatkov_ in _načrtovanje algoritmov_. 

Pri zbiranju podatkov gre verjetno za **osebne podatke** oziroma podatke, s katerimi je mogoče določiti posameznika (PII) o prepoznavnih živih posameznikih. Sem sodijo tudi [različni podatki, ki sami po sebi niso osebni](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) a _skupaj_ omogočajo prepoznavo posameznika. Etični izzivi so lahko povezani z _zasebnostjo podatkov_, _lastništvom podatkov_, in sorodnimi temami, kot sta _informirano soglasje_ in _pravice intelektualne lastnine_ uporabnikov.

Pri načrtovanju algoritmov gre za zbiranje in urejanje **naborov podatkov**, ter njihovo uporabo za učenje in uvedbo **podatkovnih modelov** ki napovedujejo izide ali avtomatizirajo odločitve v resničnih okoliščinah. Etični izzivi lahko izhajajo iz _pristranskosti v naborih podatkov_, _težav s kakovostjo podatkov_ in _nepravičnosti_ ter _napačnega prikazovanja_ v algoritmih – vključno z nekaterimi sistemskimi težavami.

V obeh primerih etični izzivi opozarjajo na področja, kjer so naša dejanja lahko v nasprotju s skupnimi vrednotami. Da bi te pomisleke odkrili, ublažili, zmanjšali ali odpravili, si moramo o svojih dejanjih zastaviti moralna vprašanja z odgovorom »da/ali ne« in po potrebi sprejeti korektivne ukrepe. Oglejmo si nekaj etičnih izzivov in moralna vprašanja, ki jih odpirajo:


#### 2.1 Lastništvo podatkov

Zbiranje podatkov pogosto vključuje osebne podatke, na podlagi katerih je mogoče prepoznati posameznike, na katere se podatki nanašajo. [Lastništvo podatkov](https://permission.io/blog/data-ownership) se nanaša na _nadzor_ in [_pravice uporabnikov_](https://permission.io/blog/data-ownership) v zvezi z ustvarjanjem, obdelavo in razširjanjem podatkov. 

Zastaviti si moramo naslednja moralna vprašanja: 

 * Kdo je lastnik podatkov? (uporabnik ali organizacija)
 * Katere pravice imajo posamezniki, na katere se podatki nanašajo? (npr. dostop, izbris, prenosljivost)
 * Katere pravice imajo organizacije? (npr. popravljanje zlonamernih uporabniških ocen)

#### 2.2 Informirano soglasje

[Informirano soglasje](https://legaldictionary.net/informed-consent/) pomeni, da se uporabniki strinjajo z nekim dejanjem, (kot je zbiranje podatkov,) pri čemer imajo _popolno razumevanje_ pomembnih dejstev, vključno z namenom, morebitnimi tveganji in alternativami. 

Razmislimo o naslednjih vprašanjih:

 * Ali je uporabnik, torej (posameznik, na katerega se podatki nanašajo,) dovolil zajemanje in uporabo podatkov?
 * Ali je uporabnik razumel namen, za katerega so bili podatki zajeti?
 * Ali je uporabnik razumel morebitna tveganja, povezana s svojo udeležbo?

#### 2.3 Intelektualna lastnina

[Intelektualna lastnina](https://en.wikipedia.org/wiki/Intellectual_property) se nanaša na nematerialne stvaritve, ki so plod človekovega ustvarjanja in imajo lahko _ekonomsko vrednost_ za posameznike ali podjetja. 

Razmislimo o naslednjih vprašanjih:

 * Ali so imeli zbrani podatki ekonomsko vrednost za uporabnika ali podjetje?
 * Ali ima **uporabnik** tukaj pravice intelektualne lastnine?
 * Ali ima **organizacija** tukaj pravice intelektualne lastnine?
 * Če te pravice obstajajo, kako jih varujemo?

#### 2.4 Zasebnost podatkov

[Zasebnost podatkov](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) oziroma informacijska zasebnost pomeni ohranjanje zasebnosti uporabnikov in zaščito njihove identitete v zvezi z osebnimi podatki, na podlagi katerih jih je mogoče določiti. 

Razmislimo o naslednjih vprašanjih:

 * Ali so uporabnikovi (osebni) podatki zaščiteni pred vdori in uhajanjem?
 * Ali imajo dostop do podatkov uporabnikov samo pooblaščene osebe in ali se ti uporabljajo samo v ustreznih okoliščinah?
 * Ali se ob deljenju ali razširjanju podatkov ohrani anonimnost uporabnikov?
 * Bi bilo mogoče posameznika znova prepoznati s povezovanjem tega nabora podatkov z drugimi informacijami?


#### 2.5 Pravica do pozabe

Pravica do [pozabe](https://en.wikipedia.org/wiki/Right_to_be_forgotten) oziroma [pravica do izbrisa](https://www.gdpreu.org/right-to-be-forgotten/) uporabnikom zagotavlja dodatno zaščito osebnih podatkov. Natančneje, uporabnikom daje pravico zahtevati izbris ali odstranitev osebnih podatkov iz rezultatov internetnega iskanja in drugih mest, _v določenih okoliščinah_ – s čimer jim omogoča nov začetek na spletu, ne da bi jim pretekla dejanja še naprej škodovala.

Razmislimo o naslednjih vprašanjih:

 * Ali sistem posameznikom, na katere se podatki nanašajo, omogoča, da zahtevajo izbris?
 * Ali bi moral preklic uporabnikovega soglasja sprožiti samodejni izbris?
 * Ali so bili podatki zbrani brez soglasja ali na nezakonit način?
 * Ali spoštujemo vladne predpise o zasebnosti podatkov?


#### 2.6 Pristranskost nabora podatkov

Pristranskost nabora podatkov oziroma [pristranskost pri zbiranju](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) se nanaša na izbiro _nereprezentativne_ podmnožice podatkov za razvoj algoritmov, kar lahko privede do nepravičnih rezultatov za različne skupine. Med vrste pristranskosti sodijo pristranskost pri izbiri ali vzorčenju, pristranskost prostovoljcev in pristranskost merilnih instrumentov. 

Razmislimo o naslednjih vprašanjih:

 * Ali smo vključili reprezentativen nabor posameznikov, na katere se podatki nanašajo?
 * Ali smo zbrani ali urejeni nabor podatkov preverili glede različnih pristranskosti?
 * Ali lahko odkrite pristranskosti ublažimo ali odstranimo?

#### 2.7 Kakovost podatkov

[Kakovost podatkov](https://lakefs.io/data-quality-testing/) se nanaša na veljavnost urejenega nabora podatkov, uporabljenega za razvoj algoritmov. Preverimo, ali značilke in zapisi izpolnjujejo zahteve glede točnosti in doslednosti, potrebne za naš namen uporabe umetne inteligence.

Razmislimo o naslednjih vprašanjih:

 * Ali smo zajeli veljavne _značilke_ za naš primer uporabe?
 * Ali so bili podatki zajeti _dosledno_ iz različnih virov podatkov?
 * Ali je nabor podatkov _popoln_ za različne razmere ali scenarije?
 * Ali zajete informacije _natančno_ odražajo resničnost?

#### 2.8 Pravičnost algoritmov

[Pravičnost algoritmov](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) preverja, ali zasnova algoritma sistematično diskriminira določene podskupine posameznikov, na katere se podatki nanašajo, kar lahko povzroči [morebitno škodo](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) pri _dodeljevanju_ (ko je tej skupini dostop do virov zavrnjen ali omejen,) ter pri _kakovosti storitve_ (ko je umetna inteligenca za nekatere podskupine manj natančna kot za druge.). 

Razmislimo o naslednjih vprašanjih:

 * Ali smo ocenili natančnost modela za različne podskupine in okoliščine?
 * Ali smo sistem podrobno preverili glede morebitne škode, (npr. stereotipiziranja?)?
 * Ali lahko spremenimo podatke ali znova učimo modele, da ublažimo ugotovljeno škodo?

Raziščite vire, kot so [kontrolni seznami za pravičnost umetne inteligence,](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) če želite izvedeti več.

#### 2.9 Napačno prikazovanje

[Napačno prikazovanje podatkov](https://www.sciencedirect.com/topics/computer-science/misrepresentation) pomeni vprašanje, ali vpoglede iz pošteno predstavljenih podatkov sporočamo zavajajoče, da bi podprli želeno pripoved. 

Razmislimo o naslednjih vprašanjih:

 * Ali predstavljamo nepopolne ali netočne podatke?
 * Ali podatke prikazujemo tako, da vodijo do zavajajočih zaključkov?
 * Ali uporabljamo izbrane statistične tehnike za prirejanje rezultatov?
 * Ali obstajajo alternativne razlage, ki bi lahko vodile do drugačnega zaključka?

#### 2.10 Svobodna izbira

Do [iluzije svobodne izbire](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) pride, ko »arhitekture izbire« sistema uporabljajo algoritme za sprejemanje odločitev, ki ljudi usmerjajo k želenemu izidu, medtem ko jim dajejo vtis, da imajo izbiro in nadzor. Ti [zavajajoči vzorci](https://www.darkpatterns.org/) lahko uporabnikom povzročijo družbeno in gospodarsko škodo. Ker uporabniške odločitve vplivajo na vedenjske profile, lahko ta dejanja usmerjajo prihodnje izbire ter tako okrepijo ali razširijo vpliv te škode.

Razmislimo o naslednjih vprašanjih:

 * Ali je uporabnik razumel posledice svoje izbire?
 * Ali se je uporabnik zavedal (alternativnih) izbir ter prednosti in slabosti vsake od njih?
 * Ali lahko uporabnik pozneje razveljavi samodejno sprejeto ali nanj vplivano izbiro?

### 3. Študije primerov

Za umestitev teh etičnih izzivov v resnične okoliščine si je koristno ogledati študije primerov, ki prikazujejo morebitno škodo in posledice za posameznike in družbo, kadar se takšne kršitve etičnih načel spregledajo. 

Tukaj je nekaj primerov:

| Etični izziv | Študija primera  | 
|--- |--- |
| **Informirana privolitev** | 1972 - [Študija sifilisa v Tuskegeeju](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) – Afroameriškim moškim, ki so sodelovali v študiji, so obljubili brezplačno zdravstveno oskrbo, _vendar so jih zavedli_ raziskovalci, ki udeležencev niso obvestili o njihovi diagnozi ali o razpoložljivem zdravljenju. Številni udeleženci so umrli, prizadeti pa so bili tudi njihovi partnerji ali otroci; študija je trajala 40 let. | 
| **Zasebnost podatkov** |  2007 – [nagrada za podatke Netflix](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) je raziskovalcem zagotovila _10 milijonov anonimiziranih ocen filmov 50.000 strank_ za izboljšanje algoritmov za priporočanje. Vendar so raziskovalci lahko anonimizirane podatke povezali s podatki, ki omogočajo osebno identifikacijo, v _zunanjih naborih podatkov_ (npr. komentarjih na IMDb) – s čimer so nekatere naročnike Netflixa dejansko »deanonimizirali«.|
| **Pristranskost pri zbiranju podatkov**  | 2013 – mesto Boston je [razvilo aplikacijo Street Bump](https://www.boston.gov/transportation/street-bump), ki je prebivalcem omogočala prijavo udarnih jam, mestu pa zagotovila boljše podatke o cestah za odkrivanje in odpravljanje težav. Vendar so imeli [ljudje z nižjimi dohodki manj dostopa do avtomobilov in telefonov](https://hbr.org/2013/04/the-hidden-biases-in-big-data), zato težave z njihovimi cestami v tej aplikaciji niso bile vidne. Razvijalci so sodelovali z akademiki pri obravnavi vprašanj _pravičnega dostopa in digitalnega razkoraka_ ter pravičnosti. |
| **Algoritemska pravičnost** | 2018 – študija [Gender Shades](http://gendershades.org/overview.html) je izmerila razlike v stopnji napak med ocenjenimi skupinami glede na odtenek kože in binarni spol v komercialnih klasifikatorjih. Ločene pritožbe glede kartice Apple Card iz leta 2019 so sprožile pomisleke glede pravičnosti; preiskava regulatorja zvezne države New York iz leta 2021 [je v preiskavi](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) ni **našla** dokazov o nezakoniti diskriminaciji, je pa ugotovila pomanjkljivosti glede preglednosti in storitev za stranke. Ločujte med očitkom, izmerjeno neenakostjo in pravno ugotovitvijo. |
| **Napačno prikazovanje podatkov** | 2020 – [ministrstvo za javno zdravje Georgie je objavilo grafe COVID-19](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) ki so bili videti zavajajoči glede trendov potrjenih primerov, saj so bile vrednosti na osi x razvrščene ne-časovno. To ponazarja napačno prikazovanje podatkov s triki pri vizualizaciji. |
| **Iluzija svobodne izbire** | 2020 – učna aplikacija [ABCmouse je plačal $10 milijonov dolarjev za poravnavo pritožbe FTC](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) zaradi katere so bili starši prisiljeni plačevati naročnine, ki jih niso mogli preklicati. To ponazarja temne vzorce v zasnovi možnosti izbire, ki uporabnike usmerjajo k morebitno škodljivim odločitvam. |
| **Zasebnost podatkov in pravice uporabnikov** | 2021 – poročanje o tem, da so bili [razkriti podatki več kot 530 milijonov uporabnikov Facebooka](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) je sprožilo vprašanja o obveščanju in preglednosti. To ni bil vzrok za ločeno poravnavo [2019 $v višini 5 milijard dolarjev s FTC zaradi zasebnosti](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Ločujte med dokumentiranimi dogodki, pravnimi ugotovitvami in lastno etično presojo. |

Želite raziskati še več študij primerov? Oglejte si te vire:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – etične dileme iz različnih panog. 
* [Tečaj etike podatkovne znanosti](https://www.coursera.org/learn/data-science-ethics#syllabus) – obravnava prelomnih študij primerov.
* [Primeri, ko je šlo kaj narobe](https://deon.drivendata.org/examples/) – kontrolni seznam deon s primeri

> 🚨 Pomislite na študije primerov, ki ste jih spoznali – ali ste v življenju doživeli podoben etični izziv ali so vas njegove posledice prizadele? Se lahko spomnite vsaj še ene študije primera, ki ponazarja katerega od etičnih izzivov, obravnavanih v tem razdelku?

## Uporabna etika

Govorili smo o etičnih konceptih, izzivih in študijah primerov v resničnih okoliščinah. Toda kako se lotimo _uporabe_ etičnih načel in praks pri naših projektih? In kako te prakse _vpeljemo v delovanje_ za boljše upravljanje? Oglejmo si nekaj rešitev iz resničnega sveta: 

### 1. Poklicni kodeksi

Poklicni kodeksi so ena od možnosti, s katerimi lahko organizacije člane »spodbudijo«, naj podpirajo njihova etična načela in poslanstvo. Kodeksi so _moralne smernice_ za poklicno ravnanje, ki zaposlenim ali članom pomagajo sprejemati odločitve v skladu z načeli njihove organizacije. Njihova učinkovitost je odvisna od prostovoljnega upoštevanja članov; številne organizacije pa ponujajo dodatne nagrade in kazni, da bi člane spodbudile k upoštevanju kodeksov.

Primeri vključujejo:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) etični kodeks
 * [Združenje podatkovne znanosti](http://datascienceassn.org/code-of-conduct.html) kodeks ravnanja (ustanovljeno leta 2013)
 * [Etični kodeks in kodeks poklicnega ravnanja ACM](https://www.acm.org/code-of-ethics) (velja od leta 1993)

> 🚨 Ali ste član strokovne organizacije za inženirstvo ali podatkovno znanost? Obiščite njeno spletno mesto in preverite, ali je opredelila poklicni etični kodeks. Kaj vam to pove o njenih etičnih načelih? Kako člane »spodbuja« k upoštevanju kodeksa?

### 2. Etični kontrolni seznami

Poklicni kodeksi določajo zahtevano _etično ravnanje_ strokovnjakov, vendar imajo [znane omejitve](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) pri uveljavljanju, zlasti pri obsežnih projektih. Zato številni strokovnjaki za podatkovno znanost [zagovarjajo kontrolne sezname](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), ki lahko **povežejo načela s praksami** na bolj determinističen in izvedljiv način. 

Kontrolni seznami vprašanja pretvorijo v naloge z odgovorom »da« ali/»ne«, ki jih je mogoče vključiti v operativne procese in spremljati kot del običajnih delovnih tokov za izdajo izdelkov. 

Primeri vključujejo:

 * [Deon](https://deon.drivendata.org/) – splošni kontrolni seznam za etiko podatkov, pripravljen na podlagi [priporočil panoge](https://deon.drivendata.org/#checklist-citations) in orodja ukazne vrstice za preprosto vključitev.
 * [Kontrolni seznam za revizijo zasebnosti](https://cyber.harvard.edu/ecommerce/privacyaudit.html) – ponuja splošne smernice za ravnanje z informacijami z vidika pravne in družbene izpostavljenosti.
 * [Kontrolni seznam za pravičnost umetne inteligence](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) – pripravili so ga strokovnjaki za umetno inteligenco, da bi podprli sprejemanje in vključevanje preverjanj pravičnosti v razvojne cikle umetne inteligence.
 * [22 vprašanj o etiki v podatkovni znanosti in umetni inteligenci](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) – bolj odprt okvir, zasnovan za začetno raziskovanje etičnih vprašanj pri načrtovanju, izvajanju in v organizacijskem kontekstu.

### 3. Etični predpisi

Etika pomeni opredeljevanje skupnih vrednot in ravnanje v skladu s tem, kar je prav, _prostovoljno_. **Skladnost** pa pomeni _upoštevanje zakonodaje_ tam in takrat, kjer je določena. **Upravljanje** na splošno zajema vse načine, na katere organizacije delujejo, da bi uveljavljale etična načela in spoštovale veljavne zakone.

Danes se upravljanje v organizacijah pojavlja v dveh oblikah. Prvič, gre za opredelitev načel **etične umetne inteligence** in vzpostavitev praks za njihovo udejanjanje v vseh projektih, povezanih z umetno inteligenco, v organizaciji. Drugič, gre za upoštevanje vseh zakonsko določenih **predpisov o varstvu podatkov** v regijah, kjer organizacija deluje.

Primeri predpisov o varstvu podatkov in zasebnosti:

 * `1974`, [Zakon ZDA o zasebnosti](https://www.justice.gov/opcl/privacy-act-1974) – ureja _zvezno vlado pri._ zbiranju, uporabi in razkrivanju osebnih podatkov.
 * `1996`, [Zakon ZDA o prenosljivosti in odgovornosti zdravstvenega zavarovanja (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) – varuje osebne zdravstvene podatke.
 * `1998`, [Zakon ZDA o varstvu zasebnosti otrok na spletu (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) – varuje zasebnost podatkov otrok, mlajših od 13 let.
 * `2018`, [Splošna uredba o varstvu podatkov (GDPR)](https://gdpr-info.eu/) – določa pravice uporabnikov ter varstvo podatkov in zasebnosti.
 * `2018`, [Kalifornijski zakon o zasebnosti potrošnikov (CCPA)](https://www.oag.ca.gov/privacy/ccpa) potrošnikom zagotavlja več _pravic_ glede njihovih (osebnih) podatkov.
 * `2021`, kitajski [Zakon o varstvu osebnih podatkov](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) je bil sprejet in je začel veljati 1. novembra 2021. To je pomemben zgodovinski mejnik, ne pa povzetek vseh trenutno veljavnih obveznosti. Preverite zakon in smernice regulatorja, ki veljajo za vašo jurisdikcijo in datum.

> 🚨 Evropska unija je opredelila GDPR, (Splošna uredba o varstvu podatkov,) ki je še danes eden najvplivnejših predpisov o zasebnosti podatkov. Ali ste vedeli, da določa tudi [8 pravic uporabnikov](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) za varstvo digitalne zasebnosti in osebnih podatkov državljanov? Spoznajte te pravice in ugotovite, zakaj so pomembne.


### 4. Etična kultura

Upoštevajte, da še vedno obstaja neoprijemljiva vrzel med _skladnostjo_ (– tem, da zadostimo »črki zakona« –) in obravnavanjem [sistemskih vprašanj](https://www.coursera.org/learn/data-science-ethics/home/week/4) (kot so zakoreninjenost, informacijska asimetrija in nepravična porazdelitev) ki lahko pospešijo zlorabo umetne inteligence kot orožja. 

Za slednje so potrebni [sodelovalni pristopi k oblikovanju etične kulture](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) ki vzpostavljajo čustvene vezi in dosledne skupne vrednote _v organizacijah_ in v panogi. Zato potrebujemo bolj [formalizirane kulture etike podatkov](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) v organizacijah, ki omogočajo, da _kdor koli_ lahko [potegne za vrvico Andon](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (in že zgodaj v procesu opozori na etične pomisleke) ter da so _etične presoje_ (na primer pri zaposlovanju) osrednje merilo pri oblikovanju ekip za projekte umetne inteligence.

---

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Ponovitev in samostojno učenje 

Tečaji in knjige pomagajo razumeti temeljne etične koncepte in izzive, študije primerov in orodja pa pomagajo pri uporabi etičnih praks v resničnih okoliščinah. Za začetek vam ponujamo nekaj virov.

* [Strojno učenje za začetnike](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) – lekcija o pravičnosti, ki jo je pripravila družba Microsoft.
* [Načela odgovorne umetne inteligence](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) – brezplačna učna pot na platformi Microsoft Learn.
* [Etika in podatkovna znanost](https://resources.oreilly.com/examples/0636920203964) – e-knjiga založbe O’Reilly (M. Loukides, H. Mason idr.)
* [Etika podatkovne znanosti](https://www.coursera.org/learn/data-science-ethics#syllabus) – spletni tečaj Univerze v Michiganu.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – študije primerov Univerze v Teksasu.

## Naloga

[Napišite študijo primera o etiki podatkov](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->