# Úvod do etiky dat

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/cs/02-Ethics.728d166895302ab0.webp)|
|:---:|
| Etika datové vědy – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

---

Všichni jsme občany datového světa, v němž jsou data všudypřítomná.

Datová tržiště umožňují organizacím vyměňovat si datové soubory. Jako **vývojáři aplikací**, můžeme do uživatelských prostředí integrovat poznatky založené na datech a automatizaci řízenou algoritmy, ale samotná dostupnost nezaručuje oprávnění k použití, kvalitu ani vhodnost. Musíme také zvážit možné škody, když se algoritmy používají ve velkém měřítku.

Pro **datové vědce**, umožňují rozsáhlé soubory osobních a behaviorálních údajů podrobné profilování. Takové profily mohou ovlivňovat rozhodnutí, aniž by lidé chápali jakým způsobem. To vyvolává otázky týkající se soukromí, autonomie, informovaného souhlasu a toho, zda je vůbec nutné údaje shromažďovat. Zde uvedené principy nezávisí na konkrétní předpovědi celosvětového objemu dat.

Etika dat je _nezbytnou pojistkou_ pro datovou vědu a inženýrství, která nám pomáhá minimalizovat možné škody a nezamýšlené důsledky. Následující ilustrace společnosti Gartner z roku 2020 je historickým příkladem zájmu odvětví o tyto otázky, nikoli aktuální předpovědí.

![Hype Cycle společnosti Gartner pro AI – 2020](https://images-cdn.newscred.com/Zz1mOWJhNzlkNDA2ZTMxMWViYjRiOGFiM2IyMjQ1YmMwZQ==)

V této lekci prozkoumáme fascinující oblast etiky dat – od základních pojmů a výzev až po případové studie a praktické koncepty AI, jako je řízení – které pomáhají zavádět etickou kulturu v týmech a organizacích pracujících s daty a AI.




## Cíle výuky a předpoklady

Navážeme na proces datové vědy z lekce 01, abychom určili, koho se mohou rozhodnutí dotknout, rozlišili etické obavy od právních závěrů a navrhli praktická ochranná opatření. Není potřeba programovat ani mít účet. Historické příklady ilustrují principy; nejde o aktuální právní poradenství.

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/2) 🎯

## Základní definice

Začněme tím, že si vysvětlíme základní terminologii.

Slovo „etika“ pochází z [řeckého slova „ethikos“](https://en.wikipedia.org/wiki/Ethics) (a jeho kořene „ethos“) ve významu _charakter či mravní povaha_. 

**Etika** se zabývá sdílenými hodnotami a morálními principy, které řídí naše chování ve společnosti. Etika se nezakládá na zákonech, ale na
široce přijímaných normách toho, co je „správné a špatné“. Etické aspekty však mohou ovlivňovat iniciativy v oblasti správy a řízení společností i vládní regulace, které vytvářejí větší motivaci k dodržování pravidel.

**Etika dat** je [novým odvětvím etiky](https://royalsocietypublishing.org/doi/full/10.1098/rsta.2016.0360#sec-1) které „zkoumá a hodnotí morální problémy související s _daty, algoritmy a souvisejícími postupy_". Zde se pojem **"data"** vztahuje k činnostem spojeným s vytvářením, zaznamenáváním, správou, zpracováním, šířením, sdílením a používáním dat, **"algoritmy"** se týkají AI, agentů, strojového učení a robotů a **"postupy"** se týkají témat, jako jsou odpovědné inovace, programování, hacking a etické kodexy.

**Aplikovaná etika** je [praktickým uplatněním morálních hledisek](https://en.wikipedia.org/wiki/Applied_ethics). Jde o proces zkoumání etických problémů v _reálných činnostech, produktech a procesech_, a následného přijímání nápravných opatření, která je udržují v souladu s našimi etickými hodnotami.

**Etická kultura** se zabývá [_uvedením do praxe_ aplikované etiky](https://hbr.org/2019/05/how-to-design-an-ethical-organization) a zajišťuje, aby se naše etické principy a postupy důsledně a v rozšiřitelném měřítku uplatňovaly v celé organizaci. Úspěšné etické kultury definují etické principy platné pro celou organizaci, poskytují smysluplné pobídky k jejich dodržování a posilují etické normy tím, že podporují a rozvíjejí žádoucí chování na všech úrovních organizace.


## Etické koncepty

V této části probereme koncepty, jako jsou **sdílené hodnoty** (principy) a **etické výzvy** (problémy) v oblasti etiky dat – a prozkoumáme **případové studie** které vám pomohou pochopit tyto koncepty v reálných souvislostech.

### 1. Etické principy

Každá strategie etiky dat začíná definováním _etických principů_ – „sdílených hodnot“, které popisují přijatelné chování a určují, jak mají naše projekty s daty a AI postupovat v souladu s pravidly. Lze je definovat na úrovni jednotlivce nebo týmu. Většina velkých organizací je však uvádí v _etické AI_ a formuluje je v poslání či rámci stanoveném na podnikové úrovni a důsledně uplatňovaném ve všech týmech.

**Příklad:** Poslání společnosti Microsoft v oblasti [odpovědné AI](https://www.microsoft.com/en-us/ai/responsible-ai) zní: _"Zavázali jsme se k rozvoji AI řízené etickými principy, které staví člověka na první místo"_ – níže uvedený rámec určuje 6 etických principů:

![Odpovědná AI ve společnosti Microsoft](https://docs.microsoft.com/en-gb/azure/cognitive-services/personalizer/media/ethics-and-responsible-use/ai-values-future-computed.png)

Pojďme si tyto principy krátce představit. _Transparentnost_ a _odpovědnost_ jsou základní hodnoty, na kterých stojí ostatní principy – začněme tedy jimi:

* [**Odpovědnost**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) činí odborníky _odpovědnými_ za jejich činnost v oblasti dat a AI a za dodržování těchto etických principů.
* [**Transparentnost**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) zajišťuje, že činnosti týkající se dat a AI jsou pro uživatele _srozumitelné_ (interpretovatelné) a že vysvětlují, co se děje a proč se přijímají daná rozhodnutí.
* [**Spravedlnost**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) – jejím cílem je zajistit, aby AI přistupovala ke _všem lidem_ spravedlivě a aby se řešila případná systémová či implicitní sociotechnická zkreslení v datech a systémech.
* [**Spolehlivost a bezpečnost**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – zajišťují, že se AI chová _konzistentně_ v souladu s definovanými hodnotami a minimalizuje možné škody či nezamýšlené důsledky.
* [**Soukromí a zabezpečení**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – jejich součástí je porozumění původu a historii dat a poskytování _ochrany soukromí uživatelů a souvisejících záruk_ uživatelům.
* [**Inkluzivita**](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1:primaryr6) – jejím cílem je záměrně navrhovat řešení AI a přizpůsobovat je tak, aby vyhovovala _široké škále lidských potřeb_ a schopností.

> 🚨 Zamyslete se nad tím, jak by mohlo znít vaše poslání v oblasti etiky dat. Prozkoumejte rámce etické AI dalších organizací – příklady najdete u společností [IBM](https://www.ibm.com/cloud/learn/ai-ethics), [Google](https://ai.google/principles)a [Facebook](https://ai.facebook.com/blog/facebooks-five-pillars-of-responsible-ai/). Jaké sdílené hodnoty mají společné? Jak tyto principy souvisejí s produkty AI nebo odvětvím, v němž působí?

### 2. Etické výzvy

Jakmile definujeme etické principy, dalším krokem je vyhodnotit naše činnosti související s daty a AI a zjistit, zda jsou v souladu s těmito sdílenými hodnotami. Zamyslete se nad svými činnostmi ve dvou kategoriích: _shromažďování dat_ a _návrh algoritmů_. 

Při shromažďování dat se činnosti pravděpodobně budou týkat **osobních údajů** nebo osobně identifikovatelných údajů (PII) o identifikovatelných žijících osobách. Patří sem [různé položky neosobních údajů](https://ec.europa.eu/info/law/law-topic/data-protection/reform/what-personal-data_en) které _v souhrnu_ umožňují určit totožnost jednotlivce. Etické výzvy mohou souviset s _ochranou soukromí při práci s daty_, _vlastnictvím dat_, a souvisejícími tématy, jako jsou _informovaný souhlas_ a _práva duševního vlastnictví_ uživatelů.

Při návrhu algoritmů se budou činnosti týkat shromažďování a správy **datových souborů**, a jejich následného použití k trénování a nasazení **datových modelů** které předpovídají výsledky nebo automatizují rozhodnutí v reálných situacích. Etické výzvy mohou vznikat v souvislosti se _zkreslením datových souborů_, _kvalitou dat_ problémy, _nespravedlností_ a _zkresleným zobrazováním skutečnosti_ v algoritmech – včetně problémů, které mají systémovou povahu.

V obou případech etické výzvy upozorňují na oblasti, v nichž se naše činy mohou dostat do konfliktu se sdílenými hodnotami. Abychom tyto problémy odhalili, zmírnili, minimalizovali nebo odstranili, musíme si klást morální otázky typu „ano/ne“ týkající se našich činností a podle potřeby přijmout nápravná opatření. Podívejme se na některé etické výzvy a morální otázky, které vyvolávají:


#### 2.1 Vlastnictví dat

Shromažďování dat často zahrnuje osobní údaje, které mohou identifikovat subjekty údajů. [Vlastnictví dat](https://permission.io/blog/data-ownership) se týká _kontroly_ a [_práv uživatelů_](https://permission.io/blog/data-ownership) souvisejících s vytvářením, zpracováním a šířením dat. 

Musíme si položit tyto morální otázky: 

 * Kdo vlastní data? (uživatel, nebo organizace)
 * Jaká práva mají subjekty údajů? (např. přístup, výmaz, přenositelnost)
 * Jaká práva mají organizace? (např. oprava škodlivých uživatelských recenzí)

#### 2.2 Informovaný souhlas

[Informovaný souhlas](https://legaldictionary.net/informed-consent/) označuje situaci, kdy uživatelé souhlasí s určitou činností (například se shromažďováním dat) a přitom mají _úplné informace_ o relevantních skutečnostech, včetně účelu, možných rizik a alternativ. 

Zde se můžeme zabývat těmito otázkami:

 * Udělit uživatel (subjekt údajů) souhlas se shromažďováním a používáním dat?
 * Rozuměl uživatel účelu, pro který byla data shromážděna?
 * Rozuměl uživatel možným rizikům spojeným se svou účastí?

#### 2.3 Duševní vlastnictví

[Duševní vlastnictví](https://en.wikipedia.org/wiki/Intellectual_property) označuje nehmotné výtvory vzniklé lidskou činností, které mohou mít _ekonomickou hodnotu_ pro jednotlivce či podniky. 

Zde se můžeme zabývat těmito otázkami:

 * Měla shromážděná data ekonomickou hodnotu pro uživatele nebo podnik?
 * Má **uživatel** v tomto případě práva duševního vlastnictví?
 * Má **organizace** v tomto případě práva duševního vlastnictví?
 * Pokud tato práva existují, jak je chráníme?

#### 2.4 Ochrana soukromí při práci s daty

[Ochrana soukromí při práci s daty](https://www.northeastern.edu/graduate/blog/what-is-data-privacy/) neboli informační soukromí označuje zachování soukromí uživatelů a ochranu jejich totožnosti při nakládání s osobně identifikovatelnými údaji. 

Zde se můžeme zabývat těmito otázkami:

 * Jsou (osobní) údaje uživatelů zabezpečené proti hackerským útokům a únikům?
 * Mají k údajům uživatelů přístup pouze oprávnění uživatelé a pouze v povolených situacích?
 * Zachovává se anonymita uživatelů při sdílení nebo šíření dat?
 * Může někdo znovu určit totožnost osoby propojením tohoto datového souboru s dalšími informacemi?


#### 2.5 Právo být zapomenut

Právo [být zapomenut](https://en.wikipedia.org/wiki/Right_to_be_forgotten) neboli [právo na výmaz](https://www.gdpreu.org/right-to-be-forgotten/) poskytuje uživatelům další ochranu osobních údajů. Konkrétně jim dává právo požádat o vymazání nebo odstranění osobních údajů z internetových vyhledávání a dalších míst, _za určitých okolností_ – a umožňuje jim tak začít na internetu znovu, aniž by jim byly připomínány jejich minulé činy.

Zde se můžeme zabývat těmito otázkami:

 * Umožňuje systém subjektům údajů požádat o výmaz?
 * Mělo by odvolání souhlasu uživatele automaticky spustit výmaz dat?
 * Byla data shromážděna bez souhlasu nebo nezákonným způsobem?
 * Dodržujeme vládní předpisy na ochranu soukromí při práci s daty?


#### 2.6 Zkreslení datových souborů

Zkreslení datového souboru neboli [zkreslení výběru](http://researcharticles.com/index.php/bias-in-data-collection-in-research/) se týká výběru _nereprezentativní_ podmnožiny dat pro vývoj algoritmu, což může vést k nespravedlivým výsledkům pro různé skupiny. Mezi typy zkreslení patří zkreslení výběrem či vzorkováním, zkreslení dobrovolníků a zkreslení měřicích nástrojů. 

Zde se můžeme zabývat těmito otázkami:

 * Získali jsme reprezentativní skupinu subjektů údajů?
 * Testovali jsme shromážděný nebo sestavený datový soubor na různá zkreslení?
 * Můžeme zjištěná zkreslení zmírnit nebo odstranit?

#### 2.7 Kvalita dat

[Kvalita dat](https://lakefs.io/data-quality-testing/) se zabývá platností upraveného datového souboru používaného k vývoji našich algoritmů a ověřuje, zda jeho vlastnosti a záznamy splňují požadovanou úroveň přesnosti a konzistence pro zamýšlený účel AI.

Zde se můžeme zabývat těmito otázkami:

 * Zaznamenali jsme platné _vlastnosti_ pro náš případ použití?
 * Byla data zaznamenávána _konzistentně_ z různých zdrojů dat?
 * Je datový soubor _úplný_ pro různé podmínky či scénáře?
 * Jsou zaznamenané informace _přesné_ a odpovídají skutečnosti?

#### 2.8 Spravedlnost algoritmů

[Spravedlnost algoritmů](https://towardsdatascience.com/what-is-algorithm-fairness-3182e161cf9f) ověřuje, zda návrh algoritmu systematicky nediskriminuje určité podskupiny subjektů údajů, což může vést k [možným škodám](https://docs.microsoft.com/en-us/azure/machine-learning/concept-fairness-ml) při _přidělování_ (zdrojů, které jsou této skupině odepřeny nebo zadržovány,) a _kvalitě služeb_ (kdy je AI pro některé podskupiny méně přesná než pro jiné). 

Zde se můžeme zabývat těmito otázkami:

 * Vyhodnotili jsme přesnost modelu pro různé podskupiny a podmínky?
 * Prověřili jsme systém z hlediska možných škod (např. stereotypizace)?
 * Můžeme upravit data nebo modely znovu natrénovat, abychom zmírnili zjištěné škody?

Další informace najdete například v materiálech [kontrolní seznamy spravedlnosti AI](https://query.prod.cms.rt.microsoft.com/cms/api/am/binary/RE4t6dA) .

#### 2.9 Zkreslené zobrazování skutečnosti

[Zkreslené zobrazování dat](https://www.sciencedirect.com/topics/computer-science/misrepresentation) se zabývá otázkou, zda sdělujeme poznatky z poctivě vykázaných dat klamavým způsobem, abychom podpořili žádoucí výklad. 

Zde se můžeme zabývat těmito otázkami:

 * Uvádíme neúplná nebo nepřesná data?
 * Vizualizujeme data způsobem, který vede k zavádějícím závěrům?
 * Používáme selektivní statistické metody k manipulaci s výsledky?
 * Existují alternativní vysvětlení, která by mohla vést k jinému závěru?

#### 2.10 Svobodná volba

K [iluzi svobodné volby](https://www.datasciencecentral.com/profiles/blogs/the-illusion-of-choice) dochází, když „architektura voleb“ systému využívá algoritmy pro rozhodování k tomu, aby lidi nenápadně směrovala k preferovanému výsledku, a přitom budila dojem, že jim nabízí možnosti a kontrolu. Tyto [temné vzorce](https://www.darkpatterns.org/) mohou uživatelům způsobit sociální a ekonomickou újmu. Protože rozhodnutí uživatelů ovlivňují profily jejich chování, mohou tyto postupy určovat budoucí volby a zesilovat nebo rozšiřovat dopad takových škod.

Zde se můžeme zabývat těmito otázkami:

 * Rozuměl uživatel důsledkům svého rozhodnutí?
 * Věděl uživatel o (alternativních) možnostech a výhodách i nevýhodách každé z nich?
 * Může uživatel později zvrátit automatizovanou nebo ovlivněnou volbu?

### 3. Případové studie

Abychom tyto etické výzvy zasadili do skutečného kontextu, je užitečné podívat se na případové studie, které poukazují na možné škody a důsledky pro jednotlivce i společnost, pokud se takové etické prohřešky přehlížejí. 

Zde je několik příkladů:

| Etická výzva | Případová studie  | 
|--- |--- |
| **Informovaný souhlas** | 1972 - [Tuskegee study syfilis](https://en.wikipedia.org/wiki/Tuskegee_Syphilis_Study) Afroamerickým mužům, kteří se studie účastnili, byla slíbena bezplatná lékařská péče, _ale byli oklamáni_ výzkumníky, kteří je neinformovali o jejich diagnóze ani o dostupnosti léčby. Mnoho účastníků zemřelo a jejich partneři či děti byli také zasaženi; studie trvala 40 let. | 
| **Ochrana soukromí dat** |  2007 – [datová soutěž Netflixu](https://www.wired.com/2007/12/why-anonymous-data-sometimes-isnt/) poskytla výzkumníkům _10 milionů anonymizovaných hodnocení filmů od 50 tisíc zákazníků_ za účelem zlepšení algoritmů doporučování. Výzkumníci však dokázali propojit anonymizovaná data s osobními údaji v _externích souborech dat_ (například v komentářích na IMDb) a tak některé předplatitele Netflixu fakticky „deanonymizovat“.|
| **Zkreslení při sběru dat**  | 2013 – město Boston [vyvinulo aplikaci Street Bump](https://www.boston.gov/transportation/street-bump), která občanům umožňovala hlásit výmoly, díky čemuž město získávalo lepší údaje o silnicích a mohlo problémy najít a opravit. Jenže [lidé s nižšími příjmy měli horší přístup k autům a telefonům](https://hbr.org/2013/04/the-hidden-biases-in-big-data), takže problémy s jejich silnicemi zůstávaly v této aplikaci neviditelné. Vývojáři spolupracovali s akademiky na _řešení nerovného přístupu a digitální propasti_ v zájmu spravedlnosti. |
| **Algoritmická spravedlnost** | 2018 – studie [Gender Shades](http://gendershades.org/overview.html) měřila rozdíly v chybovosti mezi hodnocenými skupinami podle odstínu pleti a binárního pohlaví v komerčních klasifikátorech. Samostatné stížnosti z roku 2019 týkající se karty Apple Card vznesly obavy ohledně spravedlnosti; [vyšetřování newyorského regulačního úřadu z roku 2021](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr202103231) však **nenašlo** důkazy o nezákonné diskriminaci, odhalilo ale nedostatky v transparentnosti a zákaznickém servisu. Rozlišujte mezi obviněním, naměřeným rozdílem a právním závěrem. |
| **Zkreslování dat** | 2020 – [Ministerstvo zdravotnictví státu Georgia zveřejnilo grafy o covidu-19](https://www.vox.com/covid-19-coronavirus-us-response-trump/2020/5/18/21262265/georgia-covid-19-cases-declining-reopening) které zřejmě uváděly občany v omyl ohledně trendů potvrzených případů tím, že na ose x nebyly údaje seřazeny chronologicky. Jde o příklad zkreslování pomocí grafických triků. |
| **Iluze svobodné volby** | 2020 – výuková aplikace [ABCmouse zaplatila $10 milionů dolarů za vyřešení stížnosti FTC](https://www.washingtonpost.com/business/2020/09/04/abcmouse-10-million-ftc-settlement/) v níž byli rodiče nuceni platit za předplatné, které nemohli zrušit. Jde o temné vzorce v architektuře volby, které uživatele směrovaly k potenciálně škodlivým rozhodnutím. |
| **Ochrana soukromí dat a práva uživatelů** | 2021 – zprávy o tom, že [došlo k úniku dat Facebooku týkajících se více než 530 milionů uživatelů](https://www.npr.org/2021/04/09/986005820/after-data-breach-exposes-530-million-facebook-says-it-will-not-notify-users) vyvolaly otázky ohledně informování a transparentnosti. Příčinou samostatné dohody o [2019 $pokutě FTC ve výši 5 miliard dolarů za porušení ochrany soukromí](https://www.ftc.gov/news-events/news/press-releases/2019/07/ftc-imposes-5-billion-penalty-sweeping-new-privacy-restrictions-facebook)však nebyly. Rozlišujte mezi doloženými událostmi, právními závěry a vlastním etickým hodnocením. |

Chcete prozkoumat další případové studie? Podívejte se na tyto zdroje:

* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – etická dilemata z různých odvětví. 
* [Kurz Etika datové vědy](https://www.coursera.org/learn/data-science-ethics#syllabus) – rozbor významných případových studií.
* [Kde se věci pokazily](https://deon.drivendata.org/examples/) – kontrolní seznam deon s příklady

> 🚨 Zamyslete se nad případovými studiemi, se kterými jste se setkali – zažili jste podobnou etickou výzvu ve svém životě nebo se vás nějak dotkla? Napadá vás alespoň jedna další případová studie, která ilustruje některou z etických výzev probíraných v této části?

## Aplikovaná etika

Mluvili jsme o etických konceptech, výzvách a případových studiích ze skutečného světa. Jak ale začít _uplatňovat_ etické zásady a postupy v našich projektech? A jak tyto postupy _uvést do praxe_ pro lepší správu a řízení? Podívejme se na řešení z praxe: 

### 1. Profesní kodexy

Profesní kodexy představují jednu z možností, jak mohou organizace „motivovat“ členy k dodržování etických zásad a poslání organizace. Kodexy jsou _morálními pokyny_ pro profesní chování, které zaměstnancům či členům pomáhají rozhodovat se v souladu se zásadami jejich organizace. Jejich účinnost závisí na dobrovolném dodržování ze strany členů; mnoho organizací však nabízí další odměny a sankce, aby členy k dodržování motivovaly.

Příklady:

 * [Oxford Munich](http://www.code-of-ethics.org/code-of-conduct/) etický kodex
 * [Data Science Association](http://datascienceassn.org/code-of-conduct.html) kodex chování (vytvořen v roce 2013)
 * [Etický kodex a kodex profesního chování ACM](https://www.acm.org/code-of-ethics) (platí od roku 1993)

> 🚨 Jste členem profesní organizace zaměřené na technické obory nebo datovou vědu? Navštivte její web a zjistěte, zda má profesní etický kodex. Co to vypovídá o jejích etických zásadách? Jak členy „motivuje“ k dodržování kodexu?

### 2. Etické kontrolní seznamy

Profesní kodexy sice definují požadované _etické chování_ od odborníků, mají však [známé nedostatky](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md) při prosazování, zejména u rozsáhlých projektů. Mnozí odborníci na datovou vědu proto [doporučují používat kontrolní seznamy](https://resources.oreilly.com/examples/0636920203964/blob/master/of_oaths_and_checklists.md), které mohou **propojit zásady s praxí** konkrétnějším a lépe proveditelným způsobem. 

Kontrolní seznamy převádějí otázky na úkoly typu „ano/ne“, které lze uvést do praxe a sledovat jako součást standardního procesu vydávání produktu. 

Příklady:

 * [Deon](https://deon.drivendata.org/) – univerzální kontrolní seznam etiky dat vytvořený na základě [doporučení z oboru](https://deon.drivendata.org/#checklist-citations) s nástrojem příkazového řádku pro snadné začlenění.
 * [Kontrolní seznam pro audit ochrany soukromí](https://cyber.harvard.edu/ecommerce/privacyaudit.html) – nabízí obecné pokyny pro nakládání s informacemi z hlediska právních a společenských rizik.
 * [Kontrolní seznam pro spravedlnost AI](https://www.microsoft.com/en-us/research/project/ai-fairness-checklist/) – vytvořili jej odborníci na AI, aby podpořili zavádění a začleňování kontrol spravedlnosti do vývojových cyklů AI.
 * [22 otázek k etice v datech a AI](https://medium.com/the-organization/22-questions-for-ethics-in-data-and-ai-efb68fd19429) – otevřenější rámec určený k prvotnímu prozkoumání etických problémů při návrhu, implementaci a v organizačním kontextu.

### 3. Etické předpisy

Etika se zabývá vymezováním sdílených hodnot a konáním správných věcí _dobrovolně_. **Dodržování předpisů** znamená _jednat v souladu se zákonem_ tam, kde je to stanoveno. **Správa a řízení** v širším smyslu zahrnují všechny způsoby, jimiž organizace prosazují etické zásady a dodržují platné zákony.

Správa a řízení mají dnes v organizacích dvě podoby. Zaprvé jde o vymezení zásad **etické AI** a zavedení postupů, které umožní jejich uplatňování ve všech projektech souvisejících s AI v organizaci. Zadruhé jde o dodržování všech vládou stanovených předpisů na ochranu **dat** v regionech, kde organizace působí.

Příklady předpisů na ochranu dat a soukromí:

 * `1974`, [Americký zákon o ochraně soukromí](https://www.justice.gov/opcl/privacy-act-1974) – upravuje _shromažďování, používání a zpřístupňování osobních údajů._ federální vládou.
 * `1996`, [Americký zákon o přenositelnosti a odpovědnosti zdravotního pojištění (HIPAA)](https://www.cdc.gov/phlp/publications/topic/hipaa.html) – chrání osobní zdravotní údaje.
 * `1998`, [Americký zákon o ochraně soukromí dětí na internetu (COPPA)](https://www.ftc.gov/enforcement/rules/rulemaking-regulatory-reform-proceedings/childrens-online-privacy-protection-rule) – chrání soukromí údajů dětí mladších 13 let.
 * `2018`, [Obecné nařízení o ochraně osobních údajů (GDPR)](https://gdpr-info.eu/) – zajišťuje práva uživatelů a ochranu dat i soukromí.
 * `2018`, [Kalifornský zákon o ochraně soukromí spotřebitelů (CCPA)](https://www.oag.ca.gov/privacy/ccpa) poskytuje spotřebitelům více _práv_ k jejich (osobním) údajům.
 * `2021`, čínský [zákon o ochraně osobních údajů](https://www.reuters.com/world/china/china-passes-new-personal-data-privacy-law-take-effect-nov-1-2021-08-20/) byl přijat a vstoupil v platnost 1. listopadu 2021. Jde o historický milník, nikoli o souhrn všech aktuálních povinností. Ověřte si, jaké znění zákona a pokyny regulačních orgánů platí pro vaši jurisdikci a k danému datu.

> 🚨 Evropská unie přijala GDPR, (obecné nařízení o ochraně osobních údajů,) které dnes patří k nejvlivnějším předpisům na ochranu soukromí dat. Věděli jste, že také vymezuje [8 práv uživatelů](https://www.freeprivacypolicy.com/blog/8-user-rights-gdpr) na ochranu digitálního soukromí a osobních údajů občanů? Zjistěte, o jaká práva jde a proč jsou důležitá.


### 4. Etická kultura

Všimněte si, že mezi _dodržováním předpisů_ (– tedy tím, že se „splní požadavky zákona“ –) a řešením [systémových problémů](https://www.coursera.org/learn/data-science-ethics/home/week/4) (jako jsou zkostnatělost, informační asymetrie a nerovné rozdělování) zůstává nehmotná propast, která může urychlit zneužívání AI. 

To druhé vyžaduje [společné přístupy k vytváření etické kultury](https://towardsdatascience.com/why-ai-ethics-requires-a-culture-driven-approach-26f451afa29f) budující emocionální vazby a trvalé sdílené hodnoty _napříč organizacemi_ v daném odvětví. K tomu je zapotřebí více [formalizovaných kultur etiky dat](https://www.codeforamerica.org/news/formalizing-an-ethical-data-culture/) v organizacích, které umožňují _komukoli_ zatáhnout za [Andonovu šňůru](https://en.wikipedia.org/wiki/Andon_(manufacturing)) (a včas upozornit na etické obavy) během procesu, a také začlenit _etická hodnocení_ (například při náboru) jako jedno z hlavních kritérií sestavování týmů pro projekty AI.

---

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ds/quiz/3) 🎯

## Opakování a samostudium 

Kurzy a knihy pomáhají porozumět základním etickým konceptům a výzvám, zatímco případové studie a nástroje pomáhají uplatňovat etické postupy v reálném světě. Zde je několik zdrojů, kterými můžete začít.

* [Strojové učení pro začátečníky](https://github.com/microsoft/ML-For-Beginners/blob/main/1-Introduction/3-fairness/README.md) – lekce o spravedlnosti od Microsoftu.
* [Zásady odpovědné AI](https://docs.microsoft.com/en-us/learn/modules/responsible-ai-principles/) – bezplatná vzdělávací cesta od Microsoft Learn.
* [Etika a datová věda](https://resources.oreilly.com/examples/0636920203964) – elektronická kniha od O’Reilly (M. Loukides, H. Mason a další)
* [Etika datové vědy](https://www.coursera.org/learn/data-science-ethics#syllabus) – online kurz Michiganské univerzity.
* [Ethics Unwrapped](https://ethicsunwrapped.utexas.edu/case-studies) – případové studie Texaské univerzity.

## Zadání

[Napište případovou studii z etiky dat](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->