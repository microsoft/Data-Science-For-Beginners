# Úvod do datové vědy v cloudu

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/cs/17-DataScience-Cloud.0df76ac874805c14.webp)|
|:---:|
| Datová věda v cloudu: úvod – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |


V této lekci se seznámíte se základními principy cloudu, zjistíte, proč pro vás může být zajímavé využívat cloudové služby ke spouštění projektů datové vědy, a podíváme se na příklady projektů datové vědy realizovaných v cloudu. 


## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/32)


## Co je cloud?

Cloud neboli cloud computing představuje širokou škálu výpočetních služeb hostovaných na infrastruktuře dostupné přes internet, které se účtují podle skutečného využití. Mezi tyto služby patří například úložiště, databáze, sítě, software, analytika a inteligentní služby. 

Veřejný, privátní a hybridní cloud obvykle rozlišujeme takto: 

* Veřejný cloud: veřejný cloud vlastní a provozuje externí poskytovatel cloudových služeb, který veřejnosti přes internet zpřístupňuje své výpočetní prostředky. 
* Privátní cloud: označuje cloudové výpočetní prostředky využívané výhradně jednou firmou nebo organizací, přičemž služby a infrastruktura jsou spravovány v privátní síti. 
* Hybridní cloud: propojuje infrastrukturu privátního cloudu nebo místní infrastrukturu se službami veřejného cloudu a organizacím tak umožňuje rozhodnout, kam umístí jednotlivé úlohy a data.

Většina cloudových výpočetních služeb spadá do tří kategorií: infrastruktura jako služba (IaaS), platforma jako služba (PaaS) a software jako služba (SaaS).

* Infrastruktura jako služba (IaaS): uživatelé si pronajímají IT infrastrukturu, například servery a virtuální počítače (VM), úložiště, sítě a operační systémy 
* Platforma jako služba (PaaS): uživatelé si pronajímají prostředí pro vývoj, testování, poskytování a správu softwarových aplikací. Nemusí se starat o zřizování ani správu základní infrastruktury serverů, úložišť, sítí a databází potřebné pro vývoj. 
* Software jako služba (SaaS): uživatelé získávají přístup k softwarovým aplikacím přes internet, na vyžádání a obvykle na základě předplatného. Nemusí se starat o hostování a správu softwarové aplikace, základní infrastrukturu ani údržbu, například aktualizace softwaru a instalaci bezpečnostních záplat. 

Mezi největší poskytovatele cloudu patří Amazon Web Services, Google Cloud Platform a Microsoft Azure.

Odpovědnost je sdílená: i když poskytovatel spravuje servery a aktualizace softwaru
, stále musíte správně nastavit oprávnění k datům, řízení přístupu,
konfiguraci a pravidla uchovávání. Platba podle skutečného využití není limitem výdajů.
Za úložiště a zřízený koncový bod pro inferenci se mohou účtovat poplatky, i když neběží žádná úloha
trénování.

## Proč si pro datovou vědu vybrat cloud? 

Vývojáři a IT specialisté se rozhodují pracovat s cloudem z mnoha důvodů, například z těchto:

* Inovace: své aplikace můžete obohatit o inovativní služby, které vytvořili poskytovatelé cloudu, a přímo je do nich integrovat.
* Flexibilita: platíte pouze za služby, které potřebujete, a můžete si vybírat z široké nabídky. Obvykle platíte podle skutečného využití a služby přizpůsobujete svým měnícím se potřebám. 
* Rozpočet: nemusíte předem investovat do nákupu hardwaru a softwaru ani do zřízení a provozu vlastních datových center; jednoduše platíte za to, co využíváte. 
* Škálovatelnost: prostředky můžete přizpůsobovat potřebám projektu. Vaše aplikace tak mohou kdykoli využívat více či méně výpočetního výkonu, úložiště a šířky pásma podle aktuálních podmínek. 
* Produktivita: můžete se soustředit na své podnikání, místo abyste trávili čas úkoly, které může spravovat někdo jiný, například správou datových center. 
* Spolehlivost: cloud computing nabízí několik způsobů průběžného zálohování dat a umožňuje připravit plány obnovy po havárii, aby vaše podnikání a služby fungovaly i v krizových situacích.
* Zabezpečení: můžete využívat zásady, technologie a mechanismy řízení, které posilují zabezpečení vašeho projektu. 

 To jsou některé z nejčastějších důvodů, proč lidé využívají cloudové služby. Teď, když lépe rozumíme tomu, co je cloud a jaké jsou jeho hlavní přínosy, podívejme se konkrétněji na práci datových vědců a vývojářů pracujících s daty a na to, jak jim cloud může pomoci řešit některé výzvy, se kterými se mohou setkat: 

* Ukládání velkého množství dat: místo nákupu, správy a zabezpečování velkých serverů můžete ukládat data přímo v cloudu pomocí řešení, jako jsou Azure Cosmos DB, Azure SQL Database a Azure Data Lake Storage.
* Integrace dat: jde o zásadní součást datové vědy, která umožňuje přejít od shromažďování dat k přijímání opatření. Díky cloudovým službám pro integraci dat můžete pomocí Data Factory shromažďovat, transformovat a integrovat data z různých zdrojů do jednoho datového skladu. 
* Zpracování dat: zpracování obrovského množství dat vyžaduje značný výpočetní výkon a ne každý má přístup k dostatečně výkonným počítačům. Proto se mnozí rozhodnou využít obrovský výpočetní výkon cloudu a svá řešení v něm spouštět a nasazovat. 
* Využívání analytických služeb: cloudové služby jako Azure Synapse Analytics, Azure Stream Analytics a Azure Databricks vám pomohou proměnit data v užitečné poznatky, na jejichž základě lze jednat. 
* Využívání strojového učení a služeb datové inteligence: místo vývoje od nuly můžete použít algoritmy strojového učení, které nabízí poskytovatel cloudu, například prostřednictvím služby AzureML. Využít můžete také kognitivní služby, jako je převod řeči na text, převod textu na řeč, počítačové vidění a další.

## Cíle výuky a předpoklady

Navázat na životní cyklus dat a vysvětlit, kdy je vzdálený výpočetní výkon/a úložiště užitečné,
porovnat odpovědnosti a náklady u cloudových služeb a určit, kdy postačuje místní
analýza. Jde o lekci založenou na četbě a/rešerši: není potřeba účet, nasazení
ani placené prostředky. Následující dvě lekce se věnují klasickému strojovému učení s tabulkovými daty v Azure Machine
Learning.

## Příklady datové vědy v cloudu 

Pojďme si to lépe představit na několika scénářích. 
 
### Analýza sentimentu na sociálních sítích v reálném čase

Jde o historickou ilustraci architektury, nikoli o cvičení, které lze spustit. Podle
revize tohoto kurzu z (11. prosince 2026), živá data ze služby X (Twitter)/vyžadují samostatně
ověřený přístup k API, zohlednění podmínek používání, soukromí a/souhlasu i ceny. Za streamovací prostředky Azure mohou být také účtovány poplatky. Nezřizujte je pro výzkumné
zadání této lekce; návrh popisujte pomocí statického vzorku s odpovídající licencí.
Budeme vycházet ze scénáře, který často studují lidé začínající se strojovým učením: analýza sentimentu na sociálních sítích v reálném čase.

Představme si, že provozujete zpravodajský web a chcete využívat aktuální data, abyste zjistili, jaký obsah by mohl vaše čtenáře zajímat. Můžete vytvořit program, který v reálném čase analyzuje sentiment příspěvků na Twitteru týkajících se témat důležitých pro vaše čtenáře. 

Mezi hlavní ukazatele, které budete sledovat, patří počet tweetů k určitým tématům 

a hashtagům (a sentiment, který se určuje pomocí analytických nástrojů provádějících analýzu sentimentu u zadaných témat.) K vytvoření tohoto projektu je potřeba provést následující kroky: 

Vytvořte centrum událostí pro vstupní stream, které bude shromažďovat data z Twitteru 

* Nakonfigurujte a spusťte klientskou aplikaci Twitteru, která bude volat rozhraní Twitter Streaming API 
* Vytvořte úlohu Stream Analytics 
* Určete vstup a dotaz úlohy 
* Vytvořte výstupní jímku a určete výstup úlohy 
* Spusťte úlohu 
* Celý postup najdete v 

dokumentaci [Analýza vědeckých článků](https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?WT.mc_id=academic-77958-bethanycheum&ocid=AID30411099).

### Uveďme další příklad projektu, který vytvořil

Dmitry Soshnikov [, jeden z autorů těchto výukových materiálů.](http://soshnikov.com)Dmitry vytvořil nástroj pro analýzu článků o COVIDu. Prostudováním tohoto projektu zjistíte, jak vytvořit nástroj, který získává poznatky z vědeckých článků, odhaluje souvislosti a pomáhá výzkumníkům efektivně procházet rozsáhlé sbírky článků. 

Podívejme se na jednotlivé použité kroky:

Extrahování a předzpracování informací pomocí služby 

* Text Analytics for Health [Použití](https://docs.microsoft.com/azure/cognitive-services/text-analytics/how-tos/text-analytics-for-health?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Azure ML [k paralelizaci zpracování](https://azure.microsoft.com/services/machine-learning?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109) Ukládání a dotazování na informace pomocí
* Cosmos DB [Vytvoření interaktivního řídicího panelu pro průzkum a vizualizaci dat pomocí Power BI](https://azure.microsoft.com/services/cosmos-db?WT.mc_id=academic-77958-bethanycheum&ocid=AID3041109)
* Celý postup najdete na

Dmitryho blogu [Jak vidíte, cloudové služby lze při práci s datovou vědou využívat mnoha způsoby.](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). 
 
Poznámka pod čarou 

## Zdroje:

Kvíz po lekci

* https://azure.microsoft.com/overview/what-is-cloud-computing?ocid=AID3041109  
* https://docs.microsoft.com/azure/stream-analytics/stream-analytics-twitter-sentiment-analysis-trends?ocid=AID3041109  
* https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/  

## Kvíz po lekci

## [Zadání](https://ff-quizzes.netlify.app/en/ds/quiz/33)

## Průzkum trhu

[Průzkum trhu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->