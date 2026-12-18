# Úvod do dátovej vedy v cloude

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sk/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Dátová veda v cloude: úvod – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |


V tejto lekcii sa naučíte základné princípy cloudu, potom sa dozviete, prečo by pre vás mohlo byť zaujímavé používať cloudové služby na spúšťanie projektov dátovej vedy, a pozrieme sa na niekoľko príkladov takýchto projektov spúšťaných v cloude. 


## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Čo je cloud?

Cloud alebo cloud computing je poskytovanie širokej škály výpočtových služieb formou priebežných platieb za používanie. Tieto služby sú hostované na infraštruktúre dostupnej cez internet. Patria medzi ne riešenia, ako sú úložiská, databázy, siete, softvér, analytika a inteligentné služby. 

Zvyčajne rozlišujeme verejný, súkromný a hybridný cloud takto: 

* Verejný cloud: vlastní a prevádzkuje ho poskytovateľ cloudových služieb tretej strany, ktorý poskytuje výpočtové zdroje verejnosti cez internet. 
* Súkromný cloud: označuje cloudové výpočtové zdroje, ktoré používa výhradne jedna firma alebo organizácia. Služby a infraštruktúra sa spravujú v súkromnej sieti. 
* Hybridný cloud: prepája súkromný cloud alebo lokálnu infraštruktúru so službami verejného cloudu a umožňuje organizáciám vybrať, kam umiestnia jednotlivé úlohy a údaje.

Väčšina cloudových výpočtových služieb patrí do troch kategórií: Infraštruktúra ako služba (IaaS), Platforma ako služba (PaaS) a Softvér ako služba (SaaS).

* Infraštruktúra ako služba (IaaS): používatelia si prenajímajú IT infraštruktúru, napríklad servery a virtuálne počítače (VM), úložiská, siete a operačné systémy 
* Platforma ako služba (PaaS): používatelia si prenajímajú prostredie na vývoj, testovanie, doručovanie a správu softvérových aplikácií. Nemusia sa starať o nastavenie ani správu základnej infraštruktúry serverov, úložísk, sietí a databáz potrebných na vývoj. 
* Softvér ako služba (SaaS): používatelia získavajú prístup k softvérovým aplikáciám cez internet, na požiadanie a zvyčajne formou predplatného. Nemusia sa starať o hosťovanie ani správu softvérovej aplikácie, základnej infraštruktúry ani údržbu, napríklad aktualizácie softvéru a bezpečnostné opravy. 

Medzi najväčších poskytovateľov cloudových služieb patria Amazon Web Services, Google Cloud Platform a Microsoft Azure.

Zodpovednosť je zdieľaná: aj keď poskytovateľ spravuje servery a aktualizácie softvéru
stále musíte správne nastaviť povolenia k údajom, riadenie prístupu,
konfiguráciu a uchovávanie údajov. Platba podľa spotreby nie je limit výdavkov.
Za úložisko a zriadený koncový bod na vykonávanie inferencie sa môžu účtovať poplatky, aj keď sa nespúšťa žiadna úloha
trénovania.

## Prečo si vybrať cloud pre dátovú vedu? 

Vývojári a IT odborníci si z mnohých dôvodov vyberajú prácu s cloudom. Patria medzi ne napríklad tieto:

* Inovácie: aplikácie môžete vylepšiť integráciou inovatívnych služieb vytvorených poskytovateľmi cloudu.
* Flexibilita: platíte len za služby, ktoré potrebujete, a môžete si vybrať zo širokej ponuky. Zvyčajne platíte podľa spotreby a prispôsobujete služby meniacim sa potrebám. 
* Rozpočet: nemusíte vopred investovať do nákupu hardvéru a softvéru ani do zriaďovania a prevádzky vlastných dátových centier; jednoducho platíte za to, čo používate. 
* Škálovateľnosť: zdroje môžete prispôsobovať potrebám projektu. Vaše aplikácie tak môžu podľa aktuálnych vonkajších okolností využívať viac alebo menej výpočtového výkonu, úložiska a šírky pásma. 
* Produktivita: môžete sa sústrediť na svoje podnikanie namiesto úloh, ktoré môže spravovať niekto iný, napríklad na správu dátových centier. 
* Spoľahlivosť: cloud computing ponúka viacero spôsobov priebežného zálohovania údajov a môžete si pripraviť plány obnovy po havárii, aby vaše podnikanie a služby fungovali aj v čase krízy.
* Bezpečnosť: môžete využívať zásady, technológie a opatrenia, ktoré zvyšujú bezpečnosť vášho projektu. 

 Toto sú niektoré z najčastejších dôvodov, prečo ľudia používajú cloudové služby. Teraz, keď už lepšie rozumieme tomu, čo je cloud a aké sú jeho hlavné výhody, pozrime sa konkrétnejšie na prácu dátových vedcov a vývojárov pracujúcich s údajmi a na to, ako im cloud môže pomôcť zvládať viaceré výzvy, ktorým môžu čeliť: 

* Ukladanie veľkého množstva údajov: namiesto nákupu, správy a ochrany veľkých serverov môžete údaje ukladať priamo v cloude pomocou riešení, ako sú Azure Cosmos DB, Azure SQL Database a Azure Data Lake Storage.
* Integrácia údajov: integrácia údajov je nevyhnutnou súčasťou dátovej vedy, ktorá umožňuje prejsť od zhromažďovania údajov k prijímaniu opatrení. Pomocou cloudových integračných služieb môžete zbierať, transformovať a spájať údaje z rôznych zdrojov do jedného dátového skladu, napríklad pomocou Data Factory. 
* Spracovanie údajov: spracovanie veľkého množstva údajov si vyžaduje značný výpočtový výkon a nie každý má prístup k dostatočne výkonným počítačom. Preto mnohí využívajú obrovský výpočtový výkon cloudu na spúšťanie a nasadzovanie svojich riešení. 
* Používanie analytických služieb: cloudové služby, ako sú Azure Synapse Analytics, Azure Stream Analytics a Azure Databricks, vám pomáhajú premeniť údaje na využiteľné poznatky. 
* Používanie služieb strojového učenia a dátovej inteligencie: namiesto vytvárania riešení od základov môžete použiť algoritmy strojového učenia, ktoré ponúka poskytovateľ cloudu, napríklad prostredníctvom služieb, ako je AzureML. Môžete využiť aj kognitívne služby, napríklad prevod reči na text, prevod textu na reč, počítačové videnie a ďalšie.

## Ciele vzdelávania a predpoklady

Vychádzajte zo životného cyklu údajov a vysvetlite, kedy je vzdialený výpočtový výkon/a úložisko užitočné,
porovnajte zodpovednosti a náklady pri cloudových službách a určte, kedy postačuje lokálna
analýza. Ide o lekciu zameranú na čítanie a/výskum: účet, nasadenie
ani platené zdroje nie sú potrebné. Nasledujúce dve lekcie sa venujú službe Azure Machine
Learning pre klasifikáciu tabulárnych údajov.

## Príklady dátovej vedy v cloude 

Pozrime sa na niekoľko scenárov, aby sme si to lepšie predstavili. 
 
### Analýza sentimentu na sociálnych médiách v reálnom čase

Ide o historickú ilustráciu architektúry, nie o cvičenie, ktoré možno spustiť. K dátumu
kontroly tohto kurzu (11. decembra 2026), živé údaje zo siete X/Twitter vyžadujú samostatný overený prístup k API, dodržiavanie podmienok, rozhodnutia týkajúce sa súkromia a
súhlasu a zohľadnenie cien. Streamovacie zdroje Azure/môžu tiež generovať náklady. V rámci výskumnej úlohy tejto lekcie ich nezriaďujte; na diskusiu o návrhu použite statickú vzorku s príslušnou licenciou.
V rámci výskumnej úlohy tejto lekcie ich nezriaďujte; na diskusiu o návrhu použite statickú vzorku s príslušnou licenciou
s príslušnou licenciou.

Začneme scenárom, ktorý často skúmajú ľudia začínajúci so strojovým učením: analýzou sentimentu na sociálnych médiách v reálnom čase. 

Predstavme si, že prevádzkujete spravodajský web a chcete využiť živé údaje, aby ste zistili, aký obsah by mohol vašich čitateľov zaujímať. Môžete vytvoriť program, ktorý v reálnom čase analyzuje sentiment príspevkov na Twitteri o témach relevantných pre vašich čitateľov. 

Medzi hlavné ukazovatele, ktoré budete sledovať, patrí počet tweetov o konkrétnych témach (hashtagoch) a sentiment, ktorý určia analytické nástroje analyzujúce sentiment v súvislosti so zadanými témami. 

Na vytvorenie tohto projektu treba vykonať tieto kroky: 

* Vytvorte centrum udalostí na streamovanie vstupných údajov, ktoré bude zbierať údaje z Twittera 
* Nakonfigurujte a spustite klientsku aplikáciu Twitter, ktorá bude volať rozhrania Twitter Streaming API 
* Vytvorte úlohu Stream Analytics 
* Zadajte vstup a dotaz úlohy 
* Vytvorte výstupný cieľ a zadajte výstup úlohy 
* Spustite úlohu 

Celý postup nájdete v [dokumentácii](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Analýza vedeckých článkov

Pozrime sa na ďalší príklad projektu, ktorý vytvoril [Dmitry Soshnikov](http://soshnikov.com), jeden z autorov týchto učebných materiálov. 

Dmitry vytvoril nástroj na analýzu článkov o ochorení COVID. Preskúmaním tohto projektu zistíte, ako vytvoriť nástroj, ktorý získava poznatky z vedeckých článkov, odhaľuje súvislosti a pomáha výskumníkom efektívne pracovať s rozsiahlymi zbierkami článkov.

Pozrime sa na jednotlivé kroky: 

* Extrahovanie a predspracovanie informácií pomocou [Text Analytics for Health](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Použitie [Azure ML](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) na paralelizáciu spracovania
* Ukladanie a vyhľadávanie informácií pomocou [Cosmos DB](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Vytvorte interaktívny informačný panel na skúmanie a vizualizáciu údajov pomocou Power BI

Celý postup nájdete na [Dmitryho blogu](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Ako vidíte, cloudové služby môžeme na dátovú vedu využívať mnohými spôsobmi. 

## Poznámka pod čiarou

Zdroje:

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Kvíz po lekcii

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Zadanie

[Prieskum trhu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->