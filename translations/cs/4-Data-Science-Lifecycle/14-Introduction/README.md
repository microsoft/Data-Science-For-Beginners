# Úvod do životního cyklu datové vědy

|![ Sketchnote od [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/cs/14-DataScience-Lifecycle.2c9f277e4d69fbaa.webp)|
|:---:|
| Úvod do životního cyklu datové vědy – _Sketchnote od [@nitya](https://twitter.com/nitya)_ |

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/26)

## Cíle učení a předpoklady

Navážete na lekce 1–8: rozlišíte rozhodnutí týkající se zachycení, zpracování a údržby;
budete klást měřitelné otázky zainteresovaným stranám a posoudíte, zda datová sada
umožňuje na tyto otázky odpovědět. Úkol využívá přiložený soubor CSV s údaji o taxi a základy pandas z lekce 7
(nebo prohlížeč tabulek). Cloudový účet nepotřebujete.

V této chvíli jste si pravděpodobně uvědomili, že datová věda je proces. Tento proces lze rozdělit do 5 fází:

- Zachycení
- Zpracování
- Analýza
- Komunikace
- Údržba


Tato lekce se zaměřuje na 3 části životního cyklu: zachycení, zpracování a údržbu.

![Schéma životního cyklu datové vědy](../../../../translated_images/cs/data-science-lifecycle.a1e362637503c4fb.webp)
> Fotografie od [Berkeley School of Information](https://ischoolonline.berkeley.edu/data-science/what-is-data-science/)

## Zachycení

Než začnete s úkolem, použijte prostředí Pythonu v rámci kurzu a otevřete
`notebook.ipynb` s tímto adresářem lekce jako pracovním adresářem. Účet Azure
není potřeba: ukázková data o taxi jsou už součástí repozitáře.

První fáze životního cyklu je velmi důležitá, protože na ní závisí další fáze. Prakticky jde o dvě fáze spojené do jedné: získání dat a stanovení účelu a problémů, které je třeba řešit. 
Stanovení cílů projektu vyžaduje hlubší porozumění problému nebo otázce. Nejprve musíme určit a získat osoby, jejichž problém je třeba vyřešit. Mohou to být zainteresované strany ve firmě nebo sponzoři projektu, kteří pomohou určit, kdo nebo co bude mít z projektu užitek, co potřebují a proč. Dobře stanovený cíl by měl být měřitelný a kvantifikovatelný, aby bylo možné určit přijatelný výsledek. 

Datový vědec si může klást tyto otázky:

-	Řešil se tento problém už dříve? Co se zjistilo?
-	Rozumějí účelu a cíli všichni zúčastnění?
-	Jsou v zadání nejasnosti a jak je lze omezit?
-	Jaká jsou omezení?
-	Jak by mohl vypadat konečný výsledek?
-	Jaké zdroje ((čas, lidé, výpočetní kapacita)) jsou k dispozici?

Dalším krokem je určit, shromáždit a nakonec prozkoumat data potřebná k dosažení stanovených cílů. V této fázi získávání dat musí datoví vědci také vyhodnotit jejich množství a kvalitu. To vyžaduje určité prozkoumání dat, které potvrdí, že získaná data umožní dosáhnout požadovaného výsledku.  

Datový vědec si může o datech klást tyto otázky:

-	Jaká data už mám k dispozici?
-	Kdo tato data vlastní?
-	Jaké jsou obavy týkající se ochrany soukromí? 
-	Mám dostatek dat k vyřešení tohoto problému?
-	Mají data pro tento problém přijatelnou kvalitu?
-	Pokud na základě těchto dat zjistím další informace, měli bychom zvážit změnu nebo nové vymezení cílů?

## Zpracování

Fáze zpracování v životním cyklu se zaměřuje na objevování vzorců v datech a také na modelování. Některé techniky používané ve fázi zpracování vyžadují statistické metody k odhalení vzorců. Pro člověka by to při práci s rozsáhlou datovou sadou obvykle byl zdlouhavý úkol, a proto se při urychlení procesu spoléhá na počítače. Právě v této fázi se datová věda setkává se strojovým učením. Jak jste se dozvěděli v první lekci, strojové učení je proces vytváření modelů pro pochopení dat. Modely znázorňují vztahy mezi proměnnými v datech a pomáhají předpovídat výsledky.

Běžné techniky používané v této fázi jsou popsány v učebním plánu ML for Beginners. Další informace najdete v odkazech:

- [Klasifikace](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification): Uspořádání dat do kategorií pro efektivnější využití.
- [Shlukování](https://github.com/microsoft/ML-For-Beginners/tree/main/5-Clustering): Seskupování podobných dat.
- [Regrese](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression): Určení vztahů mezi proměnnými za účelem předpovídání nebo odhadování hodnot.

## Údržba

Na schématu životního cyklu jste si možná všimli, že údržba probíhá mezi zachycením a zpracováním. Údržba je průběžný proces správy, ukládání a zabezpečení dat v průběhu projektu a je třeba s ní počítat po celou dobu jeho trvání. 

### Ukládání dat

Rozhodnutí o tom, jak a kde se data ukládají, mohou ovlivnit náklady na jejich ukládání i rychlost, s jakou k nim lze přistupovat. Taková rozhodnutí pravděpodobně nebude činit datový vědec sám, může však vybírat, jak s daty pracovat, podle toho, jak jsou uložena.

Tato hlediska moderních systémů ukládání dat mohou ovlivnit vaše rozhodnutí: 

**Lokální infrastruktura vs. externí infrastruktura vs. veřejný nebo soukromý cloud**

**Lokálně** znamená hostování a správu dat na infrastruktuře v prostorách vaší organizace; **externě** znamená hostování dat jinde. Poskytovatelé veřejného cloudu sdílejí základní infrastrukturu mezi zákazníky a zároveň logicky oddělují jejich prostředky. I tak je třeba zvolit vhodné oblasti, řízení přístupu, nastavení uchovávání a opatření na ochranu dat; používání cloudu vás těchto povinností nezbavuje. Soukromý cloud slouží jedné organizaci a může být hostován lokálně i externě. Tyto možnosti prozkoumáte v [lekcích o cloudu](../../5-Data-Science-In-Cloud/README.md).

**Málo používaná vs. často používaná data**

Při trénování modelů možná budete potřebovat více trénovacích dat. Pokud jste s modelem spokojeni, budou přicházet další data, která model využije ke svému účelu. V každém případě budou náklady na ukládání dat a přístup k nim růst s jejich přibývajícím množstvím. Oddělení zřídka používaných dat, označovaných jako málo používaná, od často přístupných dat může díky hardwarovým nebo softwarovým službám představovat levnější způsob ukládání. Pokud je třeba získat přístup k málo používaným datům, může jejich načtení trvat o něco déle než u často používaných dat.

### Správa dat

Při práci s daty můžete zjistit, že je třeba některá z nich vyčistit pomocí technik probíraných v lekci zaměřené na [přípravu dat](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/08-data-preparation) a vytvářet tak přesné modely. Po příchodu nových dat bude třeba použít některé stejné postupy, aby byla zachována konzistentní kvalita. V některých projektech se před přesunutím dat do konečného umístění použije automatizovaný nástroj k čištění, agregaci a kompresi. Příkladem takového nástroje je Azure Data Factory.

### Zabezpečení dat

Jedním z hlavních cílů zabezpečení dat je zajistit, aby lidé, kteří s nimi pracují, měli kontrolu nad tím, jaká data se shromažďují a v jakém kontextu se používají. Zabezpečení dat zahrnuje omezení přístupu pouze na ty, kteří jej potřebují, dodržování místních zákonů a předpisů i zachovávání etických zásad, o nichž pojednává [lekce o etice](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/02-ethics). 

Tým může v zájmu bezpečnosti podniknout například tato opatření:

- Ověřit, že jsou všechna data šifrována
- Informovat zákazníky o tom, jak se jejich data používají
- Odebrat přístup k datům těm, kteří na projektu přestali pracovat 
- Povolit úpravy dat pouze vybraným členům projektu


## 🚀 Výzva

Existuje mnoho verzí životního cyklu datové vědy. Jednotlivé kroky mohou mít různé názvy a počet fází, vždy však zahrnují stejné procesy, které jsou popsány v této lekci.

Prozkoumejte [životní cyklus procesu Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/lifecycle) a [mezioborový standardní proces dolování dat](https://www.datascience-pm.com/crisp-dm-2/). Uveďte 3 podobnosti a rozdíly mezi těmito dvěma procesy.

|Team Data Science Process (TDSP)|Mezioborový standardní proces dolování dat (CRISP-DM)|
|--|--|
|![Životní cyklus Team Data Science](../../../../translated_images/cs/tdsp-lifecycle2.e19029d598e2e73d.webp) | ![Obrázek organizace Data Science Process Alliance](../../../../translated_images/cs/CRISP-DM.8bad2b4c66e62aa7.webp) |
| Obrázek od [Microsoft](https://learn.microsoft.com/azure/architecture/data-science-process/lifecycle) | Obrázek od [Data Science Process Alliance](https://www.datascience-pm.com/crisp-dm-2/) |

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ds/quiz/27)

## Opakování a samostudium

Uplatnění životního cyklu datové vědy zahrnuje více rolí a úkolů; některé se mohou zaměřovat na konkrétní části jednotlivých fází. Team Data Science Process nabízí několik materiálů, které popisují typy rolí a úkolů, jež může člověk v projektu zastávat.

* [Role a úkoly v Team Data Science Process](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/roles-tasks)
* [Provádění úkolů datové vědy: průzkum, modelování a nasazení](https://docs.microsoft.com/en-us/azure/architecture/data-science-process/execute-data-science-tasks)

## Úkol

[Posouzení datové sady](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->