# Dátová veda v skutočnom svete

| ![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/20-DataScience-RealWorld.976976229ee11342.webp) |
| :--------------------------------------------------------------------------------------------------------------: |
|               Dátová veda v skutočnom svete – _Sketchnote od [@nitya](https://twitter.com/nitya)_               |

Už sme takmer na konci tejto vzdelávacej cesty!

Začali sme definíciami dátovej vedy a etiky, preskúmali sme rôzne nástroje a techniky analýzy a vizualizácie údajov, prešli sme si životný cyklus dátovej vedy a pozreli sme sa na škálovanie a automatizáciu pracovných postupov dátovej vedy pomocou cloudových výpočtových služieb. Pravdepodobne sa teda pýtate: _"Ako presne môžem všetky tieto poznatky uplatniť v reálnom svete?"_

V tejto lekcii preskúmame praktické využitie dátovej vedy v rôznych odvetviach a pozrieme sa na konkrétne príklady z výskumu, digitálnych humanitných vied a oblasti udržateľnosti. Predstavíme príležitosti na študentské projekty a na záver uvedieme užitočné zdroje, ktoré vám pomôžu pokračovať v tejto vzdelávacej ceste!

## Kvíz pred lekciou

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ds/quiz/38)

## Dátová veda a priemysel

Vďaka sprístupneniu umelej inteligencie dnes vývojári jednoduchšie navrhujú a integrujú rozhodovanie založené na umelej inteligencii a poznatky založené na údajoch do používateľských prostredí a pracovných postupov vývoja. Tu je niekoľko príkladov využitia dátovej vedy v praxi v rôznych odvetviach:

 * [Google Flu Trends](https://www.wired.com/2015/10/can-learn-epic-failure-google-flu-trends/) využíval dátovú vedu na porovnávanie vyhľadávaných výrazov s výskytom chrípky. Hoci tento prístup mal svoje nedostatky, zvýšil povedomie o možnostiach (a výzvach) predpovedí zdravotného stavu založených na údajoch.

 * [Predpovedanie trás spoločnosťou UPS](https://www.technologyreview.com/2018/11/21/139000/how-ups-uses-ai-to-outsmart-bad-weather/) – vysvetľuje, ako spoločnosť UPS využíva dátovú vedu a strojové učenie na predpovedanie optimálnych doručovacích trás s prihliadnutím na počasie, dopravnú situáciu, termíny doručenia a ďalšie faktory.

 * [Vizualizácia trás taxíkov v New Yorku](http://chriswhong.github.io/nyctaxi/) – údaje získané na základe [zákonov o slobodnom prístupe k informáciám](https://chriswhong.com/open-data/foil_nyc_taxi/) pomohli vizualizovať jeden deň v živote newyorských taxíkov a lepšie pochopiť, ako sa pohybujú v rušnom meste, koľko zarábajú a ako dlho trvajú jazdy počas každého 24-hodinového obdobia.

 * [Pracovné prostredie dátovej vedy spoločnosti Uber](https://eng.uber.com/dsw/) – využíva údaje (o miestach nástupu a výstupu, trvaní jázd, obľúbených trasách atď.) získané z miliónov jázd Uberu *denne* na vytvorenie nástroja na analýzu údajov, ktorý pomáha pri rozhodovaní o cenách, bezpečnosti, odhaľovaní podvodov a navigácii.

 * [Športová analytika](https://towardsdatascience.com/scope-of-analytics-in-sports-world-37ed09c39860) – zameriava sa na _prediktívnu analytiku_ (analýzu tímov a hráčov – predstavte si [Moneyball](https://datasciencedegree.wisconsin.edu/blog/moneyball-proves-importance-big-data-big-ideas/) – a správu fanúšikov) a _vizualizáciu údajov_ (prehľady tímov a fanúšikov, zápasy atď.) s využitím napríklad pri vyhľadávaní talentov, športovom stávkovaní a/správe športovísk.

 * [Dátová veda v bankovníctve](https://data-flair.training/blogs/data-science-in-banking/) – poukazuje na hodnotu dátovej vedy vo finančnom odvetví a jej využitie od modelovania rizík a odhaľovania podvodov až po segmentáciu zákazníkov, predpovede v reálnom čase a odporúčacie systémy. Prediktívna analytika tiež pomáha pri kľúčových opatreniach, ako sú [kreditné skóre](https://dzone.com/articles/using-big-data-and-predictive-analytics-for-credit).

 * [Dátová veda v zdravotníctve](https://data-flair.training/blogs/data-science-in-healthcare/) – poukazuje na využitie, napríklad pri medicínskom zobrazovaní (napr. MRI, röntgen, CT), genomike (sekvenovaní DNA), vývoji liekov (hodnotení rizika a predpovedaní úspešnosti), prediktívnej analytike (starostlivosti o pacientov a logistike zásobovania), sledovaní a prevencii chorôb atď.

![Využitie dátovej vedy v skutočnom svete](../../../../translated_images/sk/data-science-applications.4e5019cd8790ebac.webp) Autor obrázka: [Data Flair: 6 úžasných využití dátovej vedy ](https://data-flair.training/blogs/data-science-applications/)

Obrázok znázorňuje ďalšie oblasti a príklady využitia techník dátovej vedy. Chcete preskúmať ďalšie možnosti využitia? Pozrite si nižšie uvedenú časť [Opakovanie a samoštúdium](?id=review-amp-self-study) .

## Dátová veda a výskum

| ![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/20-DataScience-Research.da434814c51b4ef8.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Dátová veda a výskum – _Sketchnote od [@nitya](https://twitter.com/nitya)_              |

Zatiaľ čo praktické aplikácie sa často zameriavajú na rozsiahle využitie v priemysle, _výskumné_ aplikácie a projekty môžu byť užitočné z dvoch hľadísk:

* _príležitosti na inovácie_ – skúmajte rýchle prototypovanie pokročilých konceptov a testovanie používateľských skúseností pre aplikácie novej generácie.
* _výzvy pri nasadzovaní_ – skúmajte možné škodlivé účinky alebo nezamýšľané dôsledky technológií dátovej vedy v reálnom svete.

Pre študentov môžu tieto výskumné projekty priniesť príležitosti na učenie aj spoluprácu, ktoré im pomôžu lepšie porozumieť téme a rozšíriť povedomie i zapojenie do práce s ľuďmi alebo tímami pôsobiacimi v oblastiach, ktoré ich zaujímajú. Ako teda vyzerajú výskumné projekty a aký môžu mať dosah?

Pozrime sa na jeden príklad – štúdiu [MIT Gender Shades](http://gendershades.org/overview.html) od Joy Buolamwini (laboratórií MIT Media Labs) a jej [významný výskumný článok](http://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf) na ktorom sa ako spoluautorka podieľala Timnit Gebru (v tom čase pôsobiaca v Microsoft Research) ktorý sa zameral na 

 * **Čo:** Cieľom výskumného projektu bolo _vyhodnotiť skreslenie v algoritmoch a súboroch údajov na automatickú analýzu tváre_ na základe pohlavia a odtieňa pokožky. 
 * **Prečo:** Analýza tváre sa využíva v oblastiach, ako sú presadzovanie práva, bezpečnosť letísk, náborové systémy a ďalšie – teda v situáciách, kde môžu nesprávne klasifikácie (napr. v dôsledku skreslenia) spôsobiť dotknutým jednotlivcom alebo skupinám potenciálne ekonomické a sociálne škody. Pochopenie (skreslení a ich odstránenie alebo zmiernenie) je kľúčové pre spravodlivé používanie.
 * **Ako:** Výskumníci si uvedomili, že existujúce referenčné súbory obsahovali prevažne osoby so svetlejšou pokožkou, a preto vytvorili nový súbor údajov (s viac ako 1 000 obrázkami) ktorý bol _vyváženejší_ z hľadiska pohlavia a odtieňa pokožky. Súbor údajov použili na vyhodnotenie presnosti troch produktov na klasifikáciu pohlavia (od spoločností Microsoft, IBM a Face++). 

Výsledky ukázali, že hoci bola celková presnosť klasifikácie dobrá, chybovosť sa medzi rôznymi podskupinami výrazne líšila – pričom **nesprávne určenie pohlavia** sa častejšie vyskytovalo pri ženách a osobách s tmavším odtieňom pokožky, čo poukazuje na skreslenie.

**Kľúčové výsledky:** Zvýšilo sa povedomie o tom, že dátová veda potrebuje viac _reprezentatívnych súborov údajov_ (s vyváženým zastúpením podskupín) a viac _inkluzívnych tímov_ (s rozmanitým zázemím) aby sa podobné skreslenia odhalili a odstránili alebo zmiernili už v skorších fázach vývoja riešení umelej inteligencie. Takéto výskumné úsilie pomáha mnohým organizáciám definovať zásady a postupy pre _zodpovednú umelú inteligenciu_ s cieľom zvýšiť spravodlivosť v produktoch a procesoch umelej inteligencie.


**Chcete sa dozvedieť o relevantných výskumných projektoch v spoločnosti Microsoft?** 

* Pozrite si [výskumné projekty spoločnosti Microsoft](https://www.microsoft.com/research/research-area/artificial-intelligence/?facet%5Btax%5D%5Bmsr-research-area%5D%5B%5D=13556&facet%5Btax%5D%5Bmsr-content-type%5D%5B%5D=msr-project) v oblasti umelej inteligencie.
* Preskúmajte študentské projekty z programu [Letná škola dátovej vedy Microsoft Research](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/).
* Pozrite si projekt [Fairlearn](https://fairlearn.org/) a iniciatívy [Zodpovedná umelá inteligencia](https://www.microsoft.com/en-us/ai/responsible-ai?activetab=pivot1%3aprimaryr6) .



## Dátová veda a humanitné vedy

| ![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/20-DataScience-Humanities.1d1a155f4d12a667.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Dátová veda a digitálne humanitné vedy – _Sketchnote od [@nitya](https://twitter.com/nitya)_              |


Digitálne humanitné vedy [boli definované](https://digitalhumanities.stanford.edu/about-dh-stanford) ako „súbor postupov a prístupov, ktoré spájajú výpočtové metódy s humanitným výskumom“. [Projekty zo Stanfordu](https://digitalhumanities.stanford.edu/projects) ako _"oživovanie histórie"_ a _"poetické myslenie"_ ukazujú prepojenie medzi [digitálnymi humanitnými vedami a dátovou vedou](https://digitalhumanities.stanford.edu/digital-humanities-and-data-science) – zdôrazňujú techniky ako analýza sietí, vizualizácia informácií, priestorová analýza a analýza textu, ktoré nám môžu pomôcť znovu preskúmať historické a literárne súbory údajov a získať nové poznatky a pohľady.

*Chcete preskúmať projekt z tejto oblasti a ďalej ho rozvíjať?*

Pozrite si [„Emily Dickinsonová a meter nálady“](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671), historickú prehliadku od [Jen Looper](https://twitter.com/jenlooper). Ukazuje, ako nám analýza textu môže pomôcť klásť nové otázky o známej poézii, napríklad či sa skóre sentimentu líši medzi básňami spojenými s rôznymi ročnými obdobiami. Skóre sentimentu opisuje interpretáciu textu modelom: neurčuje duševný stav autora ani nedokazuje, že ročné obdobie spôsobilo zmenu tónu.

Pomocou tejto prehliadky diskutujte o jednotlivých fázach životného cyklu a nepovažujte staršie nastavenie služieb za aktuálny návod na nasadenie:

 * [`Data Acquisition`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#acquiring-the-dataset) – na zhromaždenie relevantného súboru údajov na analýzu. Možnosti zahŕňajú použitie rozhrania API ( napr. [Poetry DB API](https://poetrydb.org/index.html)) alebo získavanie údajov z webových stránok  (napr. [Project Gutenberg](https://www.gutenberg.org/files/12242/12242-h/12242-h.htm)) pomocou nástrojov, ako je [Scrapy](https://scrapy.org/).
 * [`Data Cleaning`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#clean-the-data) – vysvetľuje, ako možno text formátovať, čistiť a zjednodušovať pomocou základných nástrojov, ako sú Visual Studio Code a Microsoft Excel.
 * [`Data Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#working-with-the-data-in-a-notebook) – vysvetľuje, ako možno teraz importovať súbor údajov do „poznámkových blokov“ na analýzu pomocou balíkov Pythonu (ako pandas, numpy a matplotlib) na usporiadanie a vizualizáciu údajov.
 * [`Sentiment Analysis`](https://gist.github.com/jlooper/ce4d102efd057137bc000db796bfd671#sentiment-analysis-using-cognitive-services) – znázorňuje historickú integráciu služby Text Analytics. Porovnajte jej výstupy s vlastným čítaním básní a zvážte, ako obrazný jazyk, historický kontext a skreslenie pri výbere ovplyvňujú interpretáciu.

Analýza sentimentu a ťažba názorov v Azure Language majú [ukončiť prevádzku 31. marca 2029](https://learn.microsoft.com/azure/ai-services/language-service/sentiment-opinion-mining/overview). Pokyny k službe odkazujú nové projekty na Microsoft Foundry. Voliteľný úvod do tejto samostatnej témy nájdete v kurze [Generatívna umelá inteligencia pre začiatočníkov](https://github.com/microsoft/generative-ai-for-beginners); cloudové lekcie v tomto kurze naďalej používajú klasickú službu Azure Machine Learning.

Pomocou techník lokálnej analýzy a vizualizácie z predchádzajúcich lekcií porovnajte vzory v texte, zdokumentujte neistotu a navrhnite ďalšiu otázku. Nasadenie v cloude sa v rámci tejto diskusie nevyžaduje.

> Na skúmanie týchto otázok môžete použiť niektoré nástroje zo sady [nástrojov digitálnych humanitných vied](https://github.com/Digital-Humanities-Toolkit) a venovať sa týmto smerom skúmania


## Dátová veda a udržateľnosť

Pri tejto aktivite využite poznatky o životnom cykle a vizualizácii na vyhodnotenie
verejne dostupného geopriestorového príkladu. Zaznamenáte ohraničený dopyt, interpretujete
vizualizáciu a vysvetlíte jej obmedzenia. Stačí vám prehliadač; zadanie
ponúka aj možnosť kritického posúdenia v režime offline, ak verejnú službu nemožno použiť.

| ![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/20-DataScience-Sustainability.d4097bc684431da6.webp) |
| :---------------------------------------------------------------------------------------------------------------: |
|              Dátová veda a udržateľnosť – _Sketchnote od [@nitya](https://twitter.com/nitya)_              |

Program [Agenda 2030 pre udržateľný rozvoj](https://sdgs.un.org/2030agenda) – ktorý v roku 2015 prijali všetky členské štáty Organizácie Spojených národov – stanovuje 17 cieľov vrátane cieľov zameraných na **ochranu planéty** pred zhoršovaním stavu životného prostredia a vplyvmi klimatických zmien. Iniciatíva [Microsoft Sustainability](https://www.microsoft.com/en-us/sustainability) podporuje tieto ciele skúmaním spôsobov, akými môžu technologické riešenia prispieť k udržateľnejšej budúcnosti so [zameraním na 4 ciele](https://dev.to/azure/a-visual-guide-to-sustainable-software-engineering-53hh) – do roku 2030 dosiahnuť zápornú uhlíkovú stopu, pozitívnu vodnú bilanciu, nulový odpad a podporiť biodiverzitu.

Riešenie týchto výziev si vyžaduje dôkladné rozhodovanie o rozsahu a dôkazoch.
Začnite vo verejnom [katalógu Planetary Computer](https://planetarycomputer.microsoft.com/catalog)
a v nástroji [Explorer](https://planetarycomputer.microsoft.com/explore), nie v platenom výpočtovom
prostredí. Rozhranie [STAC API](https://planetarycomputer.microsoft.com/docs/reference/stac/)
umožňuje vyhľadávať metadáta podľa polohy a dátumu. STAC znamená SpatioTemporal Asset
Catalog: štandardný spôsob opisu toho, kde a kedy sú dostupné geopriestorové pozorovania.

Ako ohraničený príklad si prezrite kolekciu
[Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2),
vyberte malú oblasť v okolí Seattlu a rozsah dátumov v júli 2023 a vykreslite jednu
scénu. Zaznamenajte kolekciu,/ID položky, oblasť, dátumy, pásma a nastavenia vykresľovania.
Oblačnosť, rozlíšenie snímača, ročné obdobie a zvolená farebná škála môžu ovplyvniť
to, čo možno z údajov vyvodiť. Jeden obrázok nedokazuje klimatický trend.

Zadanie [obsahuje](assignment.md) verejný dopyt po metadátach jednej položky a
lokálnu náhradnú ilustráciu. Na použitie ani jednej z možností nepotrebujete predplatné Azure ani účet
Hub. Pred kopírovaním materiálov si prečítajte licenciu každej kolekcie a informácie o uvedení zdroja; verejný prístup neznamená, že všetky súbory údajov majú rovnaké podmienky opätovného použitia.
Veľké rastrové súbory, ich spracovanie a prenos dát môžu byť naďalej spoplatnené.
Dňa 11. decembra 2026 vrátilo verejné rozhranie API katalógu metadáta ohraničeného príkladu

a jeho
PNG sa stiahlo a vizuálne skontrolovalo. `rendered_preview` To potvrdzuje cestu k náhľadu jednej scény cez verejné rozhranie API,
nie však všetky kolekcie ani/interaktívne používateľské rozhranie nástroja Explorer. Stránky katalógu
Explorer vrátili iba základnú štruktúru JavaScriptovej/aplikácie; to samo osebe
nepotvrdzuje **jej** funkčnosť v prehliadači. Služba
[Planetary Computer Hub bola vyradená 6. júna 2024](https://github.com/microsoft/PlanetaryComputer/discussions/347);
; oznámenie o vyradení rozlišuje túto hostovanú výpočtovú službu od verejných
údajov a rozhraní API. Historické pokyny pre Hub nie sú podmienkou absolvovania tejto lekcie.
  
Zamyslite sa nad tým, ako môžete pomocou vizualizácie dát odhaliť alebo zvýrazniť dôležité poznatky v oblastiach, ako sú klimatická zmena a odlesňovanie. Alebo pouvažujte nad tým, ako možno poznatky využiť na vytváranie nových používateľských skúseností, ktoré motivujú k zmene správania a udržateľnejšiemu životu. 

## Dátová veda + študenti

Hovorili sme o praktických aplikáciách v priemysle a výskume a preskúmali sme príklady využitia dátovej vedy v digitálnych humanitných vedách a oblasti udržateľnosti. Ako teda môžete ako začiatočníci v dátovej vede rozvíjať svoje zručnosti a zdieľať svoje odborné znalosti?

Tu je niekoľko príkladov študentských projektov z oblasti dátovej vedy, ktoré vás môžu inšpirovať.

 * [Letná škola dátovej vedy MSR](https://www.microsoft.com/en-us/research/academic-program/data-science-summer-school/#!projects) s GitHubom [projekty](https://github.com/msr-ds3) zaoberajúce sa témami, ako sú:
    - [Rasová zaujatosť pri používaní sily políciou](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2019-replicating-an-empirical-analysis-of-racial-differences-in-police-use-of-force/) | [GitHub](https://github.com/msr-ds3/stop-question-frisk)
    - [Spoľahlivosť newyorského metra](https://www.microsoft.com/en-us/research/video/data-science-summer-school-2018-exploring-the-reliability-of-the-nyc-subway-system/) | [GitHub](https://github.com/msr-ds3/nyctransit)
 * [Digitalizácia hmotnej kultúry: skúmanie sociálno-ekonomického rozdelenia v Sirkape](https://claremont.maps.arcgis.com/apps/Cascade/index.html?appid=bdf2aef0f45a4674ba41cd373fa23afc)– od [Ornella Altunyan](https://twitter.com/ornelladotcom) a tímu z Claremontu, ktorí použili [ArcGIS StoryMaps](https://storymaps.arcgis.com/).

## 🚀 Výzva

Vyhľadajte články, ktoré odporúčajú projekty z oblasti dátovej vedy vhodné pre začiatočníkov, napríklad [týchto 50 tematických oblastí](https://www.upgrad.com/blog/data-science-project-ideas-topics-beginners/) alebo [týchto 21 nápadov na projekty](https://www.intellspot.com/data-science-project-ideas) alebo [týchto 16 projektov so zdrojovým kódom](https://data-flair.training/blogs/data-science-project-ideas/) ktoré môžete rozobrať a pretvoriť podľa seba. A nezabudnite písať blog o svojich vzdelávacích cestách a zdieľať svoje poznatky s nami všetkými.

## Kvíz po prednáške

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ds/quiz/39)

## Opakovanie a samostatné štúdium

Chcete preskúmať ďalšie možnosti využitia? Tu je niekoľko súvisiacich článkov:

 * [17 aplikácií a príkladov využitia dátovej vedy](https://builtin.com/data-science/data-science-applications-examples) – júl 2021
 * [11 ohromujúcich praktických aplikácií dátovej vedy](https://myblindbird.com/data-science-applications-real-world/) – máj 2021
 * [Dátová veda v praxi](https://towardsdatascience.com/data-science-in-the-real-world/home) – zbierka článkov
 * [12 praktických aplikácií dátovej vedy s príkladmi](https://www.scaler.com/blog/data-science-applications/) – máj 2024
 * Dátová veda v oblasti: [Vzdelávanie](https://data-flair.training/blogs/data-science-in-education/), [Poľnohospodárstvo](https://data-flair.training/blogs/data-science-in-agriculture/), [Financie](https://data-flair.training/blogs/data-science-in-finance/), [Filmy](https://data-flair.training/blogs/data-science-at-movies/), [Zdravotníctvo](https://onlinedegrees.sandiego.edu/data-science-health-care/) a ďalšie.

## Zadanie

[Preskúmajte súbor údajov z Planetary Computer](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->