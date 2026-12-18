# Definice datové vědy

| ![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/cs/01-Definitions.1b14ddc9525dc0d9.webp) |
| :----------------------------------------------------------------------------------------------------: |
|              Definice datové vědy – _Sketchnote od [@nitya](https://twitter.com/nitya)_               |

---

[![Video o definici datové vědy](../../../../translated_images/cs/video-def-ds.6623ee2392ef1abf.webp)](https://youtu.be/beZ7Mb_oz9I)

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/0)

## Co jsou data?

V každodenním životě jsme neustále obklopeni daty. Text, který právě čtete, je datem. Data představuje také seznam telefonních čísel vašich přátel ve smartphonu i aktuální čas zobrazený na hodinkách. Jako lidé s daty přirozeně pracujeme, když počítáme peníze, které máme, nebo píšeme dopisy přátelům.

S příchodem počítačů však data nabyla mnohem většího významu. Hlavním úkolem počítačů je provádět výpočty, ale k tomu potřebují data. Musíme tedy porozumět tomu, jak počítače data ukládají a zpracovávají.

S nástupem internetu vzrostla role počítačů jako zařízení pro práci s daty. Když se nad tím zamyslíte, dnes počítače stále častěji používáme ke zpracování dat a komunikaci, nikoli k samotným výpočtům. Když příteli napíšeme e-mail nebo na internetu hledáme nějaké informace, v podstatě data vytváříme, ukládáme, přenášíme a upravujeme.
> Vzpomínáte si, kdy jste naposledy použili počítač k tomu, abyste skutečně něco vypočítali? 

## Co je datová věda?

Na [Wikipedii](https://en.wikipedia.org/wiki/Data_science), **je datová věda** definována jako *vědní obor, který pomocí vědeckých metod získává poznatky a vhledy ze strukturovaných i nestrukturovaných dat a uplatňuje je, spolu s využitelnými poznatky získanými z dat, v široké škále oblastí použití*. 

Tato definice zdůrazňuje následující důležité aspekty datové vědy:

* Hlavním cílem datové vědy je **získávat poznatky** z dat, jinými slovy **porozumět** datům, nalézat skryté souvislosti a vytvářet **model**.
* Datová věda využívá **vědecké metody**, jako například pravděpodobnost a statistiku. Když se totiž poprvé začal používat pojem *datová věda* někteří lidé tvrdili, že jde jen o nové módní označení pro statistiku. Dnes je zřejmé, že tento obor je mnohem širší.    
* Získané poznatky by se měly využívat k vytváření **prakticky využitelných poznatků**, tedy poznatků, které lze uplatnit v reálných obchodních situacích.
* Měli bychom umět pracovat se strukturovanými i **strukturovanými** i **nestrukturovanými** daty. K různým typům dat se v průběhu kurzu ještě vrátíme.
* **Oblast použití** je důležitý pojem a datoví vědci často potřebují alespoň určitou míru odbornosti v dané problémové oblasti, například ve financích, medicíně nebo marketingu.

> Dalším důležitým aspektem datové vědy je studium toho, jak lze pomocí počítačů data shromažďovat, ukládat a zpracovávat. Statistika nám poskytuje matematické základy, zatímco datová věda uplatňuje matematické koncepty k získávání poznatků z dat.

Jedním ze způsobů (připisovaných [Jimu Grayovi](https://en.wikipedia.org/wiki/Jim_Gray_(computer_scientist))) jak nahlížet na datovou vědu, je považovat ji za samostatné vědecké paradigma:

* **Empirické**, při němž se opíráme především o pozorování a výsledky experimentů
* **Teoretické**, při němž nové koncepty vycházejí ze stávajících vědeckých poznatků
* **Výpočetní**, při němž objevujeme nové principy na základě výpočetních experimentů
* **Založené na datech**, založené na odhalování souvislostí a vzorců v datech  

## Další související obory

Protože jsou data všudypřítomná, je i datová věda širokým oborem, který zasahuje do mnoha dalších disciplín.

<dl>
<dt>Databáze</dt>
<dd>
Zásadní otázkou je <b>jak ukládat</b> data, tedy jak je strukturovat způsobem, který umožňuje rychlejší zpracování. Existují různé typy databází, které ukládají strukturovaná i nestrukturovaná data a které <a href="../../2-Working-With-Data/README.md">probereme v našem kurzu</a>.
</dd>
<dt>Velká data</dt>
<dd>
Často potřebujeme ukládat a zpracovávat velmi velké objemy dat s poměrně jednoduchou strukturou. Existují speciální přístupy a nástroje, které umožňují tato data ukládat distribuovaně v počítačovém clusteru a efektivně je zpracovávat.
</dd>
<dt>Strojové učení</dt>
<dd>
Jedním ze způsobů, jak porozumět datům, je <b>vytvořit model</b> který dokáže předpovídat požadovaný výsledek. Tvorba modelů z dat se nazývá <b>strojové učení</b>. Možná se budete chtít podívat na naše <a href="https://aka.ms/ml-beginners">Strojové učení pro začátečníky</a> osnovy, kde se o něm dozvíte více.
</dd>
<dt>Umělá inteligence</dt>
<dd>
Umělá inteligence (AI) vyvíjí systémy, které plní úkoly, jako je uvažování, vnímání a zpracování jazyka. Některé přístupy využívají naučené modely, jiné explicitní pravidla. Strojové učení je jednou z oblastí AI. Tyto systémy mohou pomáhat získávat strukturované informace z textu nebo obrázků, jejich předpovědi však nedokládají porozumění podobné lidskému.
</dd>
<dt>Vizualizace</dt>
<dd>
Obrovské množství dat je pro člověka nesrozumitelné, ale když na jejich základě vytvoříme užitečné vizualizace, můžeme jim lépe porozumět a vyvozovat z nich závěry. Proto je důležité znát mnoho způsobů vizualizace informací – tomu se budeme věnovat v <a href="../../3-Data-Visualization/README.md">části 3</a> našeho kurzu. Mezi související oblasti patří také <b>infografika</b>, a <b>interakce člověka s počítačem</b> obecně. 
</dd>
</dl>

## Typy dat

Jak jsme již zmínili, data jsou všude. Je užitečné rozlišovat mezi **strukturovanými** a **nestrukturovanými** reprezentacemi. Strukturovaná data se řídí definovaným schématem, často podobou tabulky nebo souboru tabulek. Nestrukturovaný obsah, například próza nebo obrázek, se přímo neřídí tabulárním schématem. **Polostrukturovaná** data využívají prvky, jako jsou pojmenovaná pole nebo značky, aniž by nutně měla jednotné pevné rozvržení tabulky. Soubor může obsahovat kteroukoli z těchto reprezentací.

| Strukturovaná                                                                   | Částečně strukturovaná                                                                                | Nestrukturovaná                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Seznam lidí s jejich telefonními čísly                                      | Stránky Wikipedie s odkazy                                                                     | Text Encyclopedie Britannica        |
| Teplota ve všech místnostech budovy každou minutu za posledních 20 let | Sbírka vědeckých článků ve formátu JSON s autory, datem vydání a abstraktem | Sdílené úložiště s firemními dokumenty     |
| Počty návštěvníků vstupujících do budovy za hodinu                              | Internetové stránky                                                                                 | Obrázky použité se svolením             |

## Kde získávat data

Existuje mnoho možných zdrojů dat a nebylo by možné vyjmenovat je všechny.! Zmíníme však několik typických míst, kde lze data získat:

* **Strukturovaná data**
  - **Internet věcí** (IoT), včetně údajů z různých senzorů, například teplotních nebo tlakových senzorů, poskytuje mnoho užitečných údajů. Například pokud je kancelářská budova vybavena senzory IoT, můžeme automaticky ovládat vytápění a osvětlení, abychom minimalizovali náklady. 
  - **Dotazníky** které žádáme uživatele, aby vyplnili po nákupu nebo po návštěvě webu.
  - **Analýza chování** může například pomoci pochopit, jak hluboko uživatel prochází webem a jaký je obvyklý důvod, proč web opouští.
* **Nestrukturovaná data**
  - **Texty** mohou být bohatým zdrojem poznatků, jako je **celkové skóre sentimentu**, nebo extrakce klíčových slov a sémantického významu.
  - **Obrázky** nebo **videa**. Video z monitorovací kamery lze použít k odhadu hustoty provozu na silnici a informovat lidi o možných dopravních zácpách.
* **Polostrukturovaná data**
  - Webserverové **protokoly**, například záznamy JSON, mohou pomoci spočítat požadavky na různé stránky. Samotné časové razítko požadavku nám neříká, jak dlouho někdo četl stránku.
  - **Záznamy ze sociálních sítí** mohou popisovat spojení a interakce. Neprokazují něčí osobnost ani záměry. Osobní údaje shromažďujte a analyzujte pouze pro náležitý účel a se souhlasem.

Když budete znát různé možné zdroje dat, můžete si představit různé situace, v nichž lze pomocí metod datové vědy lépe porozumět danému prostředí a zlepšit obchodní procesy. 

## Co lze s daty dělat

V datové vědě se zaměřujeme na následující kroky práce s daty:

<dl>
<dt>1) Získávání dat</dt>
<dd>
Prvním krokem je shromáždit data. V mnoha případech to může být přímočarý proces, například když data přicházejí do databáze z webové aplikace, někdy však potřebujeme použít speciální techniky. Data z IoT senzorů mohou být například zahlcující, a proto je vhodné je před dalším zpracováním shromažďovat pomocí vyrovnávacích koncových bodů, jako je IoT Hub.
</dd>
<dt>2) Ukládání dat</dt>
<dd>
Ukládání dat může být náročné, zejména pokud mluvíme o velkých datech. Při rozhodování, jak data ukládat, má smysl předem zvážit, jakým způsobem je budete chtít v budoucnu dotazovat. Data lze ukládat několika způsoby:
<ul>
<li>Relační databáze ukládá kolekci tabulek a k jejich dotazování používá speciální jazyk zvaný SQL. Tabulky jsou obvykle uspořádány do různých skupin zvaných schémata. V mnoha případech je třeba převést data z původní podoby tak, aby odpovídala schématu.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">NoSQL</a> systémy mohou ukládat dokumenty, páry klíč–hodnota, grafy nebo jiné modely. Například Azure Cosmos DB for NoSQL ukládá dokumenty JSON a podporuje dotazy podobné SQL. Ověřování schématu, spojování tabulek a omezení vztahů se liší podle produktu; flexibilní schéma neznamená, že není nutné data ověřovat.</li>
<li>Datové <a href="https://en.wikipedia.org/wiki/Data_lake">jezero</a> může obsahovat strukturovaná, částečně strukturovaná i nestrukturovaná data v původní nebo zpracované podobě. Velké kolekce mohou vyžadovat distribuované zpracování. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a>, například, je sloupcově orientovaný formát pro strukturovaná tabulková data, která se často ukládají do datového jezera.</li>
</ul>
</dd>
<dt>3) Zpracování dat</dt>
<dd>
Tohle je nejzajímavější část cesty dat, která zahrnuje převod dat z jejich původní podoby do podoby, kterou lze použít k vizualizaci/trénování modelu. Při práci s nestrukturovanými daty, jako jsou texty nebo obrázky, možná budeme muset použít některé techniky umělé inteligence k extrakci <b>příznaků</b> z dat, čímž je převedeme do strukturované podoby.
</dd>
<dt>4) Vizualizace / Lidské poznatky</dt>
<dd>
Často potřebujeme data vizualizovat, abychom jim porozuměli. Různé vizualizace mohou odhalit vzorce, mezery nebo překvapivé hodnoty. Statistické metody pomáhají posuzovat hypotézy a kvantifikovat souvislosti, ale pozorovaná korelace neprokazuje příčinnou souvislost.
</dd>
<dt>5) Trénování prediktivního modelu</dt>
<dd>
Protože konečným cílem datové vědy je umožnit rozhodování na základě dat, můžeme chtít využít techniky <a href="http://github.com/microsoft/ml-for-beginners">strojového učení</a> k vytvoření prediktivního modelu. Ten pak můžeme použít k předpovědím na základě nových datových sad s podobnou strukturou.
</dd>
</dl>

Některé kroky samozřejmě mohou v závislosti na konkrétních datech chybět (například pokud už máme data v databázi nebo nepotřebujeme trénovat model)a některé kroky se mohou několikrát opakovat, (například zpracování dat).

## Digitalizace a digitální transformace

V posledním desetiletí si mnoho podniků začalo uvědomovat význam dat při obchodním rozhodování. Aby bylo možné uplatňovat principy datové vědy při řízení podniku, je nejprve třeba shromáždit určitá data, tedy převést obchodní procesy do digitální podoby. Tomu se říká **digitalizace**.  Uplatnění metod datové vědy při rozhodování na základě těchto dat může výrazně zvýšit produktivitu (nebo dokonce změnit zaměření podniku,)což se nazývá **digitální transformace**.

Uvažujme příklad. Představme si kurz datové vědy (jako je tento,) který poskytujeme studentům online a který chceme pomocí datové vědy vylepšit. Jak na to?

Můžeme začít otázkou: „Co lze digitalizovat?“ Nejjednodušší by bylo měřit dobu, kterou každý student potřebuje k dokončení jednotlivých modulů, a ověřovat získané znalosti testem s výběrem odpovědí na konci každého modulu. Zprůměrováním doby potřebné k dokončení modulů u všech studentů zjistíme, které moduly jim dělají největší potíže, a můžeme zapracovat na jejich zjednodušení.

> Můžete namítnout, že tento přístup není ideální, protože moduly mohou mít různou délku. Spravedlivější by nejspíš bylo vydělit dobu délkou modulu (vyjádřenou počtem znaků)a místo toho porovnat tyto hodnoty.

Když začneme analyzovat výsledky testů s výběrem z několika možností, můžeme se pokusit určit, kterým pojmům studenti obtížně rozumějí, a tyto informace využít ke zlepšení obsahu. Abychom toho dosáhli, musíme testy navrhnout tak, aby každá otázka odpovídala určitému pojmu nebo části znalostí.

Můžeme také porovnat vzorce dokončování v různých podmínkách učení, například podle typu zařízení nebo možnosti využívat klidné místo ke studiu, pokud lze tyto informace vhodným způsobem získat. Samotná doba dokončení nevypovídá o schopnostech: může ji ovlivnit předchozí zkušenost, přístupnost, vyrušování i připojení. Než kurz změníte, vyhodnoťte naměřené údaje společně s dobrovolnou zpětnou vazbou od studujících; nevylučujte je na základě věku ani jiné demografické kategorie.

## Cíle učení a předpoklady

Popíšete proces datové vědy, rozlišíte pozorování od odůvodněného závěru a budete sledovat textový příklad od získání po vizualizaci. Předchozí znalost statistiky není vyžadována; základní znalost Pythonu pomůže s volitelným notebookem. Použijte hlavní [instalační příručku](../../INSTALLATION.md).

Před shromažďováním dat určete účel, oprávnění a dobu uchovávání. Užitečná analýza může skončit jasnou vizualizací nebo rozhodnutím; trénování prediktivního modelu není vždy nutné.

## 🚀 Výzva

### Nastavení a očekávaný výsledek

Postupujte podle [instalační příručky v kořenovém adresáři](../../INSTALLATION.md) a nainstalujte jeho závislosti před výběrem jádra notebooku. Každý notebook spouštějte z jeho vlastního adresáře. Ve výchozím nastavení je vyžadován přístup k Wikipedii v reálném čase; notebook vysvětluje, jak zadat uložený článek ve formátu HTML pomocí `WIKIPEDIA_HTML` v režimu offline. Nedostupný článek představuje zablokovaný krok získávání, nikoli prázdnou úspěšnou analýzu.

Notebook vytváří neprázdný text článku, skóre klíčových slov, sloupcový graf a slovní mrak v `outputs` (nebo `COURSE_OUTPUT_DIR`). Nikdy nepřepisuje sledovanou ilustraci. Tento [referenční notebook](solution/notebook.ipynb) analyzuje strojové učení; pořadí závisí na načteném článku. Porovnejte alespoň tři fráze a vysvětlete, proč skóre klíčových slov není vědeckým závěrem.

V této výzvě se pokusíme v textech najít pojmy související s oborem datové vědy. Stáhneme článek z Wikipedie o datové vědě, zpracujeme jeho text a pak vytvoříme slovní mrak, jako je tento:

![Slovní mrak pro datovou vědu](../../../../translated_images/cs/ds_wordcloud.664a7c07dca57de0.webp)

Navštivte [`notebook.ipynb`](../../../../1-Introduction/01-defining-data-science/notebook.ipynb ':ignore') a projděte si kód. Můžete ho také spustit a sledovat, jak v reálném čase provádí všechny transformace dat. 

> Pokud nevíte, jak spouštět kód v Jupyter Notebooku, podívejte se na [tento článek](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).



## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ds/quiz/1)

## Zadání

* **Úkol 1**: Upravte výše uvedený kód a zjistěte související pojmy v oborech **Big Data** a **strojové učení**
* **Úkol 2**: [Zamyslete se nad scénáři datové vědy](assignment.md)

## Poděkování

Tuto lekci vytvořil s ♥️ [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->