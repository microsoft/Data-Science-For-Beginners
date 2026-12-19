# Úvod do životného cyklu dátovej vedy

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Úvod do životného cyklu dátovej vedy – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Ciele vzdelávania a predpoklady

Nadviažte na lekcie 1 – 8: rozlišujte rozhodnutia týkajúce sa získavania, spracovania a údržby;
kladenie merateľných otázok zainteresovaným stranám a posúďte, či súbor údajov umožňuje
zodpovedať tieto otázky. Zadanie využíva pribalený súbor CSV s údajmi o taxíkoch a základy knižnice pandas z lekcie 7
(alebo tabuľkový procesor). Cloudové konto nepotrebujete.

Pravdepodobne ste už zistili, že dátová veda je proces. Tento proces možno rozdeliť do 5 fáz:

- Získavanie
- Spracovanie
- Analýza
- Komunikácia
- Údržba


Táto lekcia sa zameriava na 3 časti životného cyklu: získavanie, spracovanie a údržbu.

![Diagram životného cyklu dátovej vedy](../../../../translated_images/sk/data-science-lifecycle.a1e362637503c4fb.webp)
> Foto od [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Získavanie

Pred začatím zadania použite kurzové prostredie Pythonu a otvorte
`notebook.ipynb` s týmto adresárom lekcie nastaveným ako pracovným adresárom. Konto Azure
nie je potrebné: ukážkový súbor s údajmi o taxíkoch je už súčasťou repozitára.

Prvá fáza životného cyklu je veľmi dôležitá, pretože od nej závisia nasledujúce fázy. V podstate ide o spojenie dvoch fáz: získania údajov a určenia účelu a problémov, ktorým sa treba venovať. 
Určenie cieľov projektu si vyžaduje hlbšie pochopenie problému alebo otázky. Najprv musíme identifikovať ľudí, ktorí potrebujú vyriešiť svoj problém, a osloviť ich. Môžu to byť zainteresované strany v podniku alebo sponzori projektu, ktorí pomôžu určiť, kto alebo čo bude mať z projektu úžitok, ako aj to, čo potrebujú a prečo. Dobre definovaný cieľ by mal byť merateľný a vyčísliteľný, aby sa dal určiť prijateľný výsledok. 

Otázky, ktoré si môže klásť dátový vedec:

-	Riešil sa už tento problém? Čo sa zistilo?
-	Rozumejú účelu a cieľu všetci zúčastnení?
-	Je niečo nejednoznačné a ako túto nejednoznačnosť znížiť?
-	Aké sú obmedzenia?
-	Ako by mohol vyzerať konečný výsledok?
-	Koľko zdrojov ((čas, ľudia, výpočtové kapacity)) je k dispozícii?

Nasleduje identifikácia, zhromaždenie a napokon preskúmanie údajov potrebných na dosiahnutie stanovených cieľov. V tejto fáze získavania musia dátoví vedci vyhodnotiť aj množstvo a kvalitu údajov. Vyžaduje si to ich preskúmanie, aby sa potvrdilo, že získané údaje pomôžu dosiahnuť požadovaný výsledok.  

Otázky, ktoré si môže dátový vedec klásť o údajoch:

-	Aké údaje už mám k dispozícii?
-	Komu tieto údaje patria?
-	Aké sú obavy týkajúce sa ochrany súkromia? 
-	Mám dosť údajov na vyriešenie tohto problému?
-	Majú údaje pre tento problém prijateľnú kvalitu?
-	Ak v týchto údajoch objavím ďalšie informácie, mali by sme zvážiť zmenu alebo nové vymedzenie cieľov?

## Spracovanie

Fáza spracovania v životnom cykle sa zameriava na objavovanie vzorcov v údajoch a na modelovanie. Niektoré techniky používané v tejto fáze vyžadujú štatistické metódy na odhalenie vzorcov. Pre človeka by to pri veľkom súbore údajov bola zvyčajne zdĺhavá úloha, preto sa využívajú počítače, ktoré urýchľujú proces náročnými výpočtami. V tejto fáze sa stretáva dátová veda so strojovým učením. Ako ste sa dozvedeli v prvej lekcii, strojové učenie je proces vytvárania modelov na pochopenie údajov. Modely predstavujú vzťahy medzi premennými v údajoch a pomáhajú predpovedať výsledky.

Bežným technikám používaným v tejto fáze sa venuje učebný plán ML for Beginners. Ďalšie informácie získate kliknutím na odkazy:

- [Klasifikácia](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): Usporiadanie údajov do kategórií na efektívnejšie využitie.
- [Zhlukovanie](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): Zoskupovanie podobných údajov.
- [Regresia](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): Určovanie vzťahov medzi premennými na predpovedanie alebo prognózovanie hodnôt.

## Údržba

Na diagrame životného cyklu ste si možno všimli, že údržba sa nachádza medzi získavaním a spracovaním. Údržba je priebežný proces správy, ukladania a zabezpečovania údajov počas celého priebehu projektu a treba s ňou počítať počas celého projektu. 

### Ukladanie údajov

Rozhodnutia o tom, ako a kde sa údaje ukladajú, môžu ovplyvniť náklady na ich ukladanie aj rýchlosť, s akou k nim možno pristupovať. Takéto rozhodnutia pravdepodobne neurobí samotný dátový vedec, môže však voliť spôsob práce s údajmi na základe toho, ako sú uložené.

Tu je niekoľko aspektov moderných systémov na ukladanie údajov, ktoré môžu ovplyvniť tieto rozhodnutia: 

**Lokálne vs. externe vs. verejný alebo súkromný cloud**

**Lokálne** znamená hostiť a spravovať údaje na infraštruktúre v priestoroch vašej organizácie; **externe** znamená hostiť ich inde. Poskytovatelia verejného cloudu zdieľajú základnú infraštruktúru medzi zákazníkmi, pričom ich zdroje oddeľujú logicky. Stále si musíte vybrať vhodné oblasti, nastavenia riadenia prístupu a uchovávania údajov, ako aj opatrenia na ich ochranu; používanie cloudu vás týchto povinností nezbavuje. Súkromný cloud slúži jednej organizácii a môže byť hostovaný lokálne alebo externe. Tieto možnosti preskúmate v [lekciách o cloude](../../5-Data-Science-In-Cloud/README.md).

**Zriedkavo a často používané údaje**

Pri trénovaní modelov možno budete potrebovať viac tréningových údajov. Ak ste s modelom spokojní, budú pribúdať ďalšie údaje, ktoré mu umožnia plniť jeho účel. Náklady na ukladanie a prístup k údajom sa v každom prípade zvyšujú s ich pribúdaním. Oddelenie zriedkavo používaných údajov, známych ako „studené údaje“, od často používaných „horúcich údajov“ môže vďaka hardvérovým alebo softvérovým službám predstavovať lacnejšiu možnosť ukladania. Ak potrebujete pristupovať k studeným údajom, ich načítanie môže trvať o niečo dlhšie než pri horúcich údajoch.

### Správa údajov

Pri práci s údajmi môžete zistiť, že niektoré z nich treba vyčistiť pomocou techník, ktorým sa venuje lekcia zameraná na [prípravu údajov](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) potrebnú na vytváranie presných modelov. Keď prídu nové údaje, na zachovanie konzistentnej kvality bude potrebné použiť niektoré z tých istých postupov. Súčasťou niektorých projektov je použitie automatizovaného nástroja na čistenie, agregáciu a kompresiu údajov pred ich presunutím na konečné miesto. Príkladom takéhoto nástroja je Azure Data Factory.

### Zabezpečenie údajov

Jedným z hlavných cieľov zabezpečenia údajov je zaistiť, aby ľudia, ktorí s nimi pracujú, mali kontrolu nad tým, čo sa zhromažďuje a v akom kontexte sa to používa. Zabezpečenie údajov zahŕňa obmedzenie prístupu iba na tých, ktorí ho potrebujú, dodržiavanie miestnych zákonov a predpisov, ako aj etických zásad, ktorým sa venuje [lekcia o etike](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Tu je niekoľko opatrení, ktoré môže tím prijať v záujme bezpečnosti:

- Overte, či sú všetky údaje šifrované
- Poskytnite zákazníkom informácie o tom, ako sa používajú ich údaje
- Odoberte prístup k údajom ľuďom, ktorí už na projekte nepracujú 
- Umožnite upravovať údaje iba vybraným členom projektu


## 🚀 Výzva

Existuje mnoho verzií životného cyklu dátovej vedy. Jednotlivé kroky môžu mať rôzne názvy a počet fáz, no obsahujú rovnaké procesy, ktoré sa spomínajú v tejto lekcii.

Preskúmajte [životný cyklus Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) a [medziodvetvový štandardný postup pri dolovaní údajov](https://www.datascience-pm.com/crisp-dm-2/). Uveďte 3 podobnosti a rozdiely medzi nimi.

|Team Data Science Process (TDSP)|Medziodvetvový štandardný postup pri dolovaní údajov (CRISP-DM)|
|--|--|
|![Životný cyklus dátovej vedy od Team Data Science](../../../../translated_images/sk/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Obrázok od Data Science Process Alliance](../../../../translated_images/sk/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Obrázok od [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Obrázok od [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Zhrnutie a samoštúdium

Uplatňovanie životného cyklu dátovej vedy zahŕňa viacero rolí a úloh, pričom niektoré sa môžu zameriavať na konkrétne časti jednotlivých fáz. Team Data Science Process ponúka niekoľko zdrojov, ktoré vysvetľujú, aké roly a úlohy môže mať človek v projekte.

* [Roly a úlohy v Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Vykonávanie úloh dátovej vedy: prieskum, modelovanie a nasadenie](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Zadanie

[Posúdenie súboru údajov](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->