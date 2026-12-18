# Úvod do etiky údajov

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Etika dátovej vedy – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

---

Všetci sme občanmi sveta, v ktorom sú dáta všadeprítomné.

Trhoviská s dátami umožňujú organizáciám vymieňať si súbory údajov. Ako **vývojári aplikácií**, môžeme do používateľských skúseností integrovať poznatky založené na dátach a automatizáciu riadenú algoritmami, no ich dostupnosť neznamená, že ich smieme používať, že sú kvalitné alebo vhodné. Musíme zvážiť aj možné škody, keď sa algoritmy používajú vo veľkom rozsahu.

Pre **dátových vedcov**, umožňujú rozsiahle zbierky osobných a behaviorálnych údajov podrobné profilovanie. Takéto profily môžu ovplyvňovať rozhodnutia bez toho, aby ľudia vedeli ako. Vynárajú sa tým otázky ochrany súkromia, autonómie, informovaného súhlasu a toho, či je vôbec potrebné údaje zhromažďovať. Tu uvedené zásady nezávisia od konkrétnej prognózy celosvetového objemu dát.

Etika údajov predstavuje _nevyhnutné ochranné zábrany_ pre dátovú vedu a inžinierstvo, ktoré nám pomáhajú minimalizovať možné škody a nezamýšľané dôsledky. Nasledujúca ilustrácia spoločnosti Gartner z roku 2020 je historickým príkladom záujmu odvetvia o tieto otázky, nie aktuálnou prognózou.

![Hype Cycle spoločnosti Gartner pre AI – 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

V tejto lekcii preskúmame fascinujúcu oblasť etiky údajov – od základných pojmov a výziev až po prípadové štúdie a aplikované koncepty AI, ako je správa a riadenie, ktoré pomáhajú vytvárať kultúru etiky v tímoch a organizáciách pracujúcich s dátami a AI.




## Ciele vzdelávania a predpoklady

Nadviažte na proces dátovej vedy z lekcie 01, identifikujte dotknuté osoby, odlíšte etické obavy od právnych záverov a navrhnite praktické ochranné opatrenia. Programovanie ani účet nie sú potrebné. Historické príklady ilustrujú princípy; nejde o aktuálne právne poradenstvo.

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Základné definície

Začnime tým, že si vysvetlíme základnú terminológiu.

Slovo „etika“ pochádza z [gréckeho slova „ethikos“](https://en.wikipedia.org/wiki/Ethics) (a jeho koreňa „ethos“) s významom _charakter alebo morálna povaha_. 

**Etika** sa zaoberá spoločnými hodnotami a morálnymi princípmi, ktoré usmerňujú naše správanie v spoločnosti. Etika nevychádza zo zákonov, ale z
všeobecne prijímaných noriem toho, čo je „správne a nesprávne“. Etické hľadiská však môžu ovplyvňovať iniciatívy v oblasti správy a riadenia spoločností a vládne regulácie, ktoré vytvárajú väčšiu motiváciu dodržiavať pravidlá.

**Etika údajov** je [novým odvetvím etiky](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) ktoré „skúma a hodnotí morálne problémy súvisiace s _údajmi, algoritmami a súvisiacimi postupmi_". Pojem **"údaje"** sa tu zameriava na činnosti súvisiace s vytváraním, zaznamenávaním, správou, spracovaním, šírením, zdieľaním a používaním údajov, **"algoritmy"** sa zameriavajú na AI, agentov, strojové učenie a roboty a **"postupy"** sa zameriavajú na témy, ako sú zodpovedné inovácie, programovanie, hackovanie a etické kódexy.

**Aplikovaná etika** je [praktickým uplatňovaním morálnych hľadísk](https://en.wikipedia.org/wiki/Applied_ethics). Ide o proces skúmania etických otázok v _reálnych činnostiach, produktoch a procesoch_, a následného prijímania nápravných opatrení, aby boli v súlade s našimi etickými hodnotami.

**Etická kultúra** sa týka [_zavádzania do praxe_ aplikovanej etiky](https://hbr.org/2019/05/how-to-design-an-ethical-organization) s cieľom zabezpečiť, aby sa naše etické princípy a postupy dôsledne a škálovateľne uplatňovali v celej organizácii. Úspešné etické kultúry definujú etické princípy platné v celej organizácii, poskytujú zmysluplné stimuly na ich dodržiavanie a posilňujú etické normy podporovaním a rozvíjaním žiaduceho správania na každej úrovni organizácie.


## Etické koncepty

V tejto časti sa budeme venovať konceptom, ako sú **spoločné hodnoty** (princípy) a **etické výzvy** (a problémy) v oblasti etiky údajov – a preskúmame **prípadové štúdie** ktoré vám pomôžu pochopiť tieto koncepty v reálnych situáciách.

### 1. Etické princípy

Každá stratégia etiky údajov sa začína definovaním _etických princípov_ – „spoločných hodnôt“, ktoré opisujú prijateľné správanie a usmerňujú konanie v súlade s pravidlami v našich projektoch zameraných na dáta a AI. Môžete ich definovať na individuálnej alebo tímovej úrovni. Väčšina veľkých organizácií ich však uvádza v _etickej AI_ poslaní alebo rámci, ktoré sú definované na úrovni spoločnosti a dôsledne presadzované vo všetkých tímoch.

**Príklad:** Poslanie spoločnosti Microsoft v oblasti [zodpovednej AI](https://www.microsoft.com/en-us/ai/responsible-ai) znie: _"Zaväzujeme sa rozvíjať AI na základe etických princípov, ktoré kladú ľudí na prvé miesto"_ – v nižšie uvedenom rámci je vymedzených 6 etických princípov:

![Zodpovedná AI v spoločnosti Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Stručne si tieto princípy predstavme. _Transparentnosť_ a _zodpovednosť_ sú základné hodnoty, na ktorých stavajú ostatné princípy – začnime teda nimi:

* [**Zodpovednosť**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) zaväzuje odborníkov _zodpovedať_ za svoje činnosti v oblasti dát a AI a za dodržiavanie týchto etických princípov.
* [**Transparentnosť**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) zabezpečuje, že činnosti súvisiace s dátami a AI sú _zrozumiteľné_ (a interpretovateľné) pre používateľov a objasňuje, čo a prečo sa za rozhodnutiami skrýva.
* [**Spravodlivosť**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) – zameriava sa na to, aby AI zaobchádzala so _všetkými ľuďmi_ spravodlivo a riešila systémové alebo skryté sociotechnické predsudky v dátach a systémoch.
* [**Spoľahlivosť a bezpečnosť**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – zabezpečuje, aby sa AI správala _konzistentne_ v súlade s definovanými hodnotami a minimalizovala možné škody či nezamýšľané dôsledky.
* [**Ochrana súkromia a bezpečnosť**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – týka sa porozumenia pôvodu údajov a poskytovania _ochrany súkromia údajov a súvisiacich záruk_ používateľom.
* [**Inkluzívnosť**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – ide o zámerný návrh riešení AI a ich prispôsobenie tak, aby vyhovovali _širokej škále ľudských potrieb_ a schopností.

> 🚨 Zamyslite sa nad tým, ako by mohlo znieť vaše poslanie v oblasti etiky údajov. Preskúmajte rámce etickej AI iných organizácií – tu sú príklady od spoločností [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles), ako aj [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Aké spoločné hodnoty zdieľajú? Ako tieto princípy súvisia s produktmi AI alebo odvetvím, v ktorom pôsobia?

### 2. Etické výzvy

Keď máme definované etické princípy, ďalším krokom je posúdiť naše činnosti súvisiace s dátami a AI a zistiť, či sú v súlade s týmito spoločnými hodnotami. Zamyslite sa nad svojimi činnosťami v dvoch kategóriách: _zhromažďovanie údajov_ a _návrh algoritmov_. 

Pri zhromažďovaní údajov budú činnosti pravdepodobne zahŕňať **osobné údaje** alebo osobne identifikovateľné informácie (PII) o identifikovateľných žijúcich osobách. Patria sem aj [rôzne typy neosobných údajov](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) ktoré _v súhrne_ umožňujú identifikovať jednotlivca. Etické výzvy môžu súvisieť s _ochranou súkromia údajov_, _vlastníctvom údajov_, a témami, ako sú _informovaný súhlas_ a _práva duševného vlastníctva_ používateľov.

Pri návrhu algoritmov bude zhromažďovanie a správa zahŕňať **súbory údajov**, ktoré sa následne použijú na trénovanie a nasadenie **dátových modelov** predpovedajúcich výsledky alebo automatizujúcich rozhodnutia v reálnom svete. Etické výzvy môžu vyplývať zo _skreslenia súborov údajov_, _problémov s kvalitou údajov_ , _nespravodlivosti_ a _skresleného zobrazovania reality_ v algoritmoch – vrátane niektorých systémových problémov.

V oboch prípadoch etické výzvy poukazujú na oblasti, v ktorých sa naše konanie môže dostať do konfliktu so spoločnými hodnotami. Aby sme tieto obavy odhalili, zmiernili, minimalizovali alebo odstránili, musíme si klásť morálne otázky typu „áno/alebo nie“ o svojom konaní a podľa potreby prijať nápravné opatrenia. Pozrime sa na niektoré etické výzvy a morálne otázky, ktoré vyvolávajú:


#### 2.1 Vlastníctvo údajov

Pri zhromažďovaní údajov sa často pracuje s osobnými údajmi, ktoré môžu identifikovať dotknuté osoby. [Vlastníctvo údajov](https://permission.io/blog/data-ownership) sa týka _kontroly_ a [_práv používateľov_](https://permission.io/blog/data-ownership) súvisiacich s vytváraním, spracovaním a šírením údajov. 

Musíme si položiť tieto morálne otázky: 

 * Kto vlastní údaje? (používateľ alebo organizácia)
 * Aké práva majú dotknuté osoby? (napr.: prístup, vymazanie, prenosnosť)
 * Aké práva majú organizácie? (napr.: oprava škodlivých používateľských recenzií)

#### 2.2 Informovaný súhlas

[Informovaný súhlas](https://legaldictionary.net/informed-consent/) označuje, že používateľ súhlasí s určitou činnosťou (napríklad so zhromažďovaním údajov) a pritom má _úplné informácie_ o súvisiacich skutočnostiach vrátane účelu, možných rizík a alternatív. 

Preskúmajme tieto otázky:

 * Udelil používateľ (dotknutá osoba) súhlas so zhromažďovaním a používaním údajov?
 * Rozumel používateľ účelu, na ktorý sa údaje zhromažďovali?
 * Rozumel používateľ možným rizikám vyplývajúcim z jeho účasti?

#### 2.3 Duševné vlastníctvo

[Duševné vlastníctvo](https://en.wikipedia.org/wiki/Intellectual_property) označuje nehmotné výtvory, ktoré vznikli ľudskou činnosťou a môžu _mať ekonomickú hodnotu_ pre jednotlivcov alebo podniky. 

Preskúmajme tieto otázky:

 * Mali zhromaždené údaje ekonomickú hodnotu pre používateľa alebo podnik?
 * Má **používateľ** v tomto prípade práva duševného vlastníctva?
 * Má **organizácia** v tomto prípade práva duševného vlastníctva?
 * Ak tieto práva existujú, ako ich chránime?

#### 2.4 Ochrana súkromia údajov

[Ochrana súkromia údajov](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) alebo informačné súkromie označuje zachovanie súkromia používateľov a ochranu ich totožnosti v súvislosti s osobne identifikovateľnými informáciami. 

Preskúmajme tieto otázky:

 * Sú (osobné) údaje používateľov zabezpečené pred napadnutím a únikom?
 * Majú k údajom používateľov prístup iba oprávnené osoby a v oprávnených situáciách?
 * Zachováva sa anonymita používateľov pri zdieľaní alebo šírení údajov?
 * Mohla by sa niečia totožnosť znovu zistiť prepojením tohto súboru údajov s inými informáciami?


#### 2.5 Právo na zabudnutie

Právo na [zabudnutie](https://en.wikipedia.org/wiki/Right_to_be_forgotten) alebo [právo na vymazanie](https://www.gdpreu.org/right-to-be-forgotten/) poskytuje používateľom dodatočnú ochranu osobných údajov. Konkrétne im dáva právo požiadať o vymazanie alebo odstránenie osobných údajov z výsledkov internetového vyhľadávania a iných miest, _za určitých okolností_ – a umožňuje im tak nový začiatok na internete bez toho, aby boli voči nim použité ich minulé činy.

Preskúmajme tieto otázky:

 * Umožňuje systém dotknutým osobám požiadať o vymazanie údajov?
 * Malo by odvolanie súhlasu používateľa automaticky spustiť vymazanie údajov?
 * Boli údaje zhromaždené bez súhlasu alebo nezákonným spôsobom?
 * Dodržiavame vládne predpisy o ochrane súkromia údajov?


#### 2.6 Skreslenie súboru údajov

Skreslenie súboru údajov alebo [skreslenie pri zhromažďovaní](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) sa týka výberu _nereprezentatívnej_ podmnožiny údajov na vývoj algoritmu, čo môže viesť k nespravodlivým výsledkom pre rôzne skupiny. Medzi typy skreslenia patrí skreslenie výberu alebo vzorkovania, skreslenie dobrovoľníkov a skreslenie spôsobené meracím nástrojom. 

Preskúmajme tieto otázky:

 * Získali sme reprezentatívnu skupinu dotknutých osôb?
 * Otestovali sme zhromaždený alebo spravovaný súbor údajov na prítomnosť rôznych skreslení?
 * Dokážeme odhalené skreslenia zmierniť alebo odstrániť?

#### 2.7 Kvalita údajov

[Kvalita údajov](https://lakefs.io/data-quality-testing/) posudzuje platnosť spravovaného súboru údajov používaného na vývoj našich algoritmov a overuje, či jeho príznaky a záznamy spĺňajú požiadavky na presnosť a konzistentnosť potrebné na zamýšľané použitie AI.

Preskúmajme tieto otázky:

 * Zachytili sme platné _príznaky_ pre náš prípad použitia?
 * Boli údaje zachytávané _konzistentne_ z rôznych zdrojov?
 * Je súbor údajov _úplný_ pre rôzne podmienky alebo scenáre?
 * Zachytávajú sa informácie _presne_ a zodpovedajú realite?

#### 2.8 Spravodlivosť algoritmov

[Spravodlivosť algoritmov](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) skúma, či návrh algoritmu systematicky nediskriminuje konkrétne podskupiny dotknutých osôb, čo môže viesť k [možným škodám](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) pri _prideľovaní zdrojov_ (keď sa tejto skupine zdroje odopierajú alebo neposkytujú) a pri _kvalite služieb_ (keď je AI pre niektoré podskupiny menej presná než pre iné). 

Preskúmajme tieto otázky:

 * Vyhodnotili sme presnosť modelu pre rôzne podskupiny a podmienky?
 * Preskúmali sme systém z hľadiska možných škôd (napr. stereotypizácie)?
 * Môžeme upraviť údaje alebo modely znova natrénovať, aby sme zmiernili zistené škody?

Ďalšie informácie nájdete v zdrojoch, ako sú [kontrolné zoznamy spravodlivosti AI](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) .

#### 2.9 Skreslené zobrazovanie

[Skreslené zobrazovanie údajov](https://www.sciencedirect.com/topics/computer-science/misrepresentation) sa týka otázky, či prezentujeme poznatky z poctivo vykazovaných údajov zavádzajúcim spôsobom, aby sme podporili želaný príbeh. 

Preskúmajme tieto otázky:

 * Uvádzame neúplné alebo nepresné údaje?
 * Znázorňujeme údaje spôsobom, ktorý vedie k zavádzajúcim záverom?
 * Používame selektívne štatistické metódy na manipuláciu s výsledkami?
 * Existujú alternatívne vysvetlenia, ktoré by mohli viesť k inému záveru?

#### 2.10 Slobodná voľba

K [ilúzii slobodnej voľby](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) dochádza vtedy, keď „architektúry voľby“ v systéme používajú algoritmy na rozhodovanie, aby ľudí nenápadne nasmerovali k uprednostňovanému výsledku, pričom sa tvária, že im ponúkajú možnosti a kontrolu. Tieto [manipulatívne vzory](https://www.darkpatterns.org/) môžu používateľom spôsobiť sociálne a ekonomické škody. Keďže rozhodnutia používateľov ovplyvňujú profily správania, tieto postupy môžu formovať budúce voľby a znásobiť alebo predĺžiť dosah týchto škôd.

Preskúmajme tieto otázky:

 * Rozumel používateľ dôsledkom svojej voľby?
 * Vedela používateľka o (alternatívnych) možnostiach a výhodách a nevýhodách každej z nich?
 * Môže používateľ neskôr zvrátiť automatizovanú alebo ovplyvnenú voľbu?

### 3. Prípadové štúdie

Aby sme tieto etické výzvy zasadili do reálneho kontextu, pomôže pozrieť sa na prípadové štúdie, ktoré poukazujú na možné škody a dôsledky pre jednotlivcov a spoločnosť, ak sa takéto porušenia etiky prehliadajú. 

Tu je niekoľko príkladov:

| Etická výzva | Prípadová štúdia  | 
|--- |--- |
| **Informovaný súhlas** | 1972 - [Tuskegeeho štúdia syfilisu](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) Afroamerickým mužom, ktorí sa štúdie zúčastnili, prisľúbili bezplatnú zdravotnú starostlivosť _no oklamali ich_ výskumníci, ktorí účastníkov neinformovali o ich diagnóze ani o dostupnosti liečby. Mnohí účastníci zomreli a boli postihnutí aj ich partneri či deti; štúdia trvala 40 rokov. | 
| **Ochrana súkromia údajov** |  2007 – [cena Netflixu za údaje](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) poskytla výskumníkom _10 miliónov anonymizovaných hodnotení filmov od 50-tisíc zákazníkov_ na zlepšenie odporúčacích algoritmov. Výskumníkom sa však podarilo prepojiť anonymizované údaje s údajmi umožňujúcimi osobnú identifikáciu v _externých súboroch údajov_ (napríklad v komentároch na IMDb) a tým účinne „deanonymizovať“ niektorých predplatiteľov Netflixu.|
| **Skreslenie pri zhromažďovaní údajov**  | 2013 – Mesto Boston [vyvinulo aplikáciu Street Bump](https://www.boston.gov/transportation/street-bump), ktorá umožňovala obyvateľom nahlasovať výtlky a mestu tak poskytovala lepšie údaje o cestách na odhaľovanie a opravu problémov. Ľudia z nízkopríjmových skupín však mali menší prístup k autám a telefónom [a ich problémy s cestami tak v aplikácii zostávali neviditeľné](https://hbr.org/2013/04/the-hidden-biases-in-big-data). Vývojári spolupracovali s akademikmi na riešení otázok _rovného prístupu a digitálnej priepasti_ v záujme spravodlivosti. |
| **Algoritmická spravodlivosť** | 2018 – štúdia [Gender Shades](http://gendershades.org/overview.html) merala rozdiely v miere chybovosti medzi skupinami podľa odtieňa pokožky a binárneho pohlavia v komerčných klasifikátoroch. Samostatné sťažnosti z roku 2019 týkajúce sa Apple Card vyvolali obavy o spravodlivosť; vyšetrovanie newyorského regulačného úradu z roku 2021 [newyorského regulačného úradu](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) však **nezistilo** dôkazy o nezákonnej diskriminácii, ale odhalilo nedostatky v transparentnosti a zákazníckom servise. Rozlišujte medzi obvinením, nameraným rozdielom a právnym záverom. |
| **Skresľujúce zobrazenie údajov** | 2020 – [Ministerstvo zdravotníctva štátu Georgia zverejnilo grafy o COVID-19](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) ktoré zrejme zavádzali verejnosť o vývoji potvrdených prípadov tým, že na osi x neboli údaje zoradené chronologicky. Ide o príklad skresľovania pomocou vizualizačných trikov. |
| **Ilúzia slobodnej voľby** | 2020 – vzdelávacia aplikácia [ABCmouse zaplatila $10 miliónov na urovnanie sťažnosti FTC](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) podľa ktorej boli rodičia prinútení platiť za predplatné, ktoré nemohli zrušiť. Ide o príklad temných vzorcov v architektúre rozhodovania, ktoré používateľov navádzajú k potenciálne škodlivým voľbám. |
| **Ochrana súkromia údajov a práva používateľov** | 2021 – správy o tom, že [údaje viac než 530 miliónov používateľov Facebooku boli odhalené](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) vyvolali otázky týkajúce sa oznamovania a transparentnosti. Nebolo to príčinou samostatného prípadu [2019 $pokuty FTC vo výške 5 miliárd](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook). Rozlišujte medzi zdokumentovanými udalosťami, právnymi závermi a vlastným etickým posúdením. |

Chcete preskúmať ďalšie prípadové štúdie? Pozrite si tieto zdroje:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – etické dilemy z rôznych odvetví. 
* [Kurz Etika dátovej vedy](https://www.coursera.org/learn/data-science-ethics#syllabus) – rozoberá významné prípadové štúdie.
* [Kde sa veci pokazili](https://deon.drivendata.org/examples/) – kontrolný zoznam deon s príkladmi

> 🚨 Zamyslite sa nad prípadovými štúdiami, s ktorými ste sa stretli – zažili ste alebo sa vás v živote dotkla podobná etická výzva? Napadá vám aspoň jedna ďalšia prípadová štúdia, ktorá ilustruje niektorú z etických výziev, o ktorých sme hovorili v tejto časti?

## Aplikovaná etika

Hovorili sme o etických konceptoch, výzvach a prípadových štúdiách v reálnom kontexte. Ako však začať _uplatňovať_ etické zásady a postupy v našich projektoch? A ako tieto postupy _pretaviť do praxe_ v záujme lepšieho riadenia? Pozrime sa na niekoľko riešení z praxe: 

### 1. Profesijné kódexy

Profesijné kódexy predstavujú jednu z možností, ako môžu organizácie „motivovať“ členov k podpore svojich etických zásad a poslania. Kódexy sú _morálnymi usmerneniami_ pre profesionálne správanie, ktoré pomáhajú zamestnancom alebo členom rozhodovať sa v súlade so zásadami organizácie. Ich účinnosť však závisí od dobrovoľného dodržiavania zo strany členov; mnohé organizácie preto ponúkajú ďalšie odmeny a uplatňujú sankcie, aby členov k dodržiavaniu motivovali.

Medzi príklady patria:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) Etický kódex
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) Kódex správania (vytvorený v roku 2013)
 * [Etický kódex a kódex profesionálneho správania ACM](https://www.acm.org/code-of-ethics) (platný od roku 1993)

> 🚨 Ste členom profesijnej organizácie v oblasti inžinierstva alebo dátovej vedy? Pozrite si jej webovú stránku a zistite, či definuje profesijný etický kódex. Čo vám to hovorí o jej etických zásadách? Ako „motivuje“ členov, aby kódex dodržiavali?

### 2. Etické kontrolné zoznamy

Profesijné kódexy síce definujú požadované _etické správanie_ od odborníkov, no [majú známe obmedzenia](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) pri presadzovaní, najmä pri rozsiahlych projektoch. Mnohí odborníci na dátovú vedu preto [odporúčajú kontrolné zoznamy](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), ktoré dokážu **prepojiť zásady s postupmi** konkrétnejším a praktickejším spôsobom. 

Kontrolné zoznamy premieňajú otázky na úlohy s odpoveďou „áno/alebo nie“, ktoré možno previesť do praxe a sledovať v rámci štandardných pracovných postupov pri vydávaní produktov. 

Medzi príklady patria:

 * [Deon](https://deon.drivendata.org/) – všeobecný kontrolný zoznam etiky v oblasti údajov vytvorený na základe [odporúčaní odvetvia](https://deon.drivendata.org/#checklist-citations) s nástrojom príkazového riadka na jednoduchú integráciu.
 * [Kontrolný zoznam auditu ochrany súkromia](https://cyber.harvard.edu/ecommerce/privacyaudit.html) – poskytuje všeobecné usmernenia pre postupy pri nakladaní s informáciami z hľadiska právnych a spoločenských rizík.
 * [Kontrolný zoznam spravodlivosti AI](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) – vytvorili ho odborníci z oblasti AI na podporu zavádzania a začleňovania kontrol spravodlivosti do vývojových cyklov AI.
 * [22 otázok o etike v oblasti údajov a AI](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) – otvorenejší rámec určený na prvotné preskúmanie etických otázok v oblasti návrhu, implementácie a organizačného kontextu.

### 3. Etické predpisy

Etika sa týka definovania spoločných hodnôt a konania v súlade s nimi _dobrovoľne_. **Dodržiavanie predpisov** znamená _dodržiavanie zákonov_ tam a vtedy, kde sú stanovené. **Riadenie** v širšom zmysle zahŕňa všetky spôsoby, akými organizácie fungujú, aby presadzovali etické zásady a dodržiavali platné zákony.

Riadenie má dnes v organizáciách dve podoby. Po prvé ide o definovanie zásad **etickej AI** a zavedenie postupov na ich uplatňovanie vo všetkých projektoch súvisiacich s AI v organizácii. Po druhé ide o dodržiavanie všetkých vládou stanovených predpisov na **ochranu údajov** v oblastiach, v ktorých organizácia pôsobí.

Príklady predpisov na ochranu údajov a súkromia:

 * `1974`, [Zákon USA o ochrane súkromia](https://www.justice.gov/opcl/privacy-act-1974) – upravuje _federálnu vládu USA a jej._ zhromažďovanie, používanie a zverejňovanie osobných údajov.
 * `1996`, [Zákon USA o prenosnosti a zodpovednosti v zdravotnom poistení (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) – chráni osobné zdravotné údaje.
 * `1998`, [Zákon USA o ochrane súkromia detí na internete (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) – chráni súkromie údajov detí mladších ako 13 rokov.
 * `2018`, [Všeobecné nariadenie o ochrane údajov (GDPR)](https://gdpr-info.eu/) – stanovuje práva používateľov a pravidlá ochrany údajov a súkromia.
 * `2018`, [Kalifornský zákon o ochrane súkromia spotrebiteľov (CCPA)](https://www.oag.ca.gov/privacy/ccpa) poskytuje spotrebiteľom viac _práv_ v súvislosti s ich (osobnými) údajmi.
 * `2021`, čínsky [zákon o ochrane osobných údajov](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) bol prijatý a nadobudol účinnosť 1. novembra 2021. Ide o historický míľnik, nie o prehľad všetkých súčasných povinností. Overte si znenie zákona a usmernenia regulačného orgánu platné pre vašu jurisdikciu a dátum.

> 🚨 Európska únia vymedzila GDPR (Všeobecné nariadenie o ochrane údajov) je aj dnes jedným z najvplyvnejších predpisov na ochranu súkromia údajov. Vedeli ste, že stanovuje aj [8 práv používateľov](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) na ochranu digitálneho súkromia a osobných údajov občanov? Zistite, aké sú to práva a prečo sú dôležité.


### 4. Etická kultúra

Uvedomte si, že medzi _dodržiavaním predpisov_ (a tým, že urobíme dosť na splnenie „znenia zákona“) a riešením [systémových problémov](https://www.coursera.org/learn/data-science-ethics/home/week/4) (ako sú zakonzervovanie systému, informačná asymetria a nerovnomerné rozdelenie,) ktoré môžu urýchliť zneužívanie AI, zostáva nehmotná priepasť. 

To si vyžaduje [spoluprácu pri vytváraní etickej kultúry](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) posilňujúcej emocionálne väzby a spoločné hodnoty, ktoré sa dôsledne zdieľajú _v rámci organizácií_ v danom odvetví. Preto treba viac [formalizovanej kultúry etiky údajov](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) v organizáciách, ktorá umožní _komukoľvek_ zatiahnuť [Andonov kábel](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (a včas upozorniť na etické obavy) a zaradiť _etické posúdenia_ (napríklad pri prijímaní zamestnancov) medzi základné kritériá zostavovania tímov projektov AI.

---

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Opakovanie a samoštúdium 

Kurzy a knihy pomáhajú porozumieť základným etickým konceptom a výzvam, zatiaľ čo prípadové štúdie a nástroje pomáhajú uplatňovať etické postupy v reálnych situáciách. Tu je niekoľko zdrojov, s ktorými môžete začať.

* [Strojové učenie pre začiatočníkov](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) – lekcia o spravodlivosti od spoločnosti Microsoft.
* [Zásady zodpovednej AI](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) – bezplatná vzdelávacia cesta od Microsoft Learn.
* [Etika a dátová veda](https://resources.oreilly.com/examples/0636920203964) – elektronická kniha od O’Reilly (M. Loukides, H. Mason a ďalší)
* [Etika dátovej vedy](https://www.coursera.org/learn/data-science-ethics#syllabus) – online kurz Michiganskej univerzity.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – prípadové štúdie z Texaskej univerzity.

## Zadanie

[Napíšte prípadovú štúdiu o etike údajov](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->