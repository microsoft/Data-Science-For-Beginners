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
Zásadní je zvážit, <b>jak data ukládat</b> tedy jak je uspořádat tak, aby se dala rychleji zpracovávat. Existují různé typy databází pro ukládání strukturovaných i nestrukturovaných dat, které <a href="../../2-Working-With-Data/README.md">probereme v tomto kurzu</a>.
</dd>
<dt>Velká data</dt>
<dd>
Často potřebujeme ukládat a zpracovávat velmi velké objemy dat s poměrně jednoduchou strukturou. K ukládání těchto dat distribuovaným způsobem v počítačovém clusteru a k jejich efektivnímu zpracování se používají speciální přístupy a nástroje.
</dd>
<dt>Strojové učení</dt>
<dd>
Jedním ze způsobů, jak porozumět datům, je <b>vytvořit model,</b> který dokáže předpovídat požadovaný výsledek. Tvorba modelů z dat se nazývá <b>strojové učení</b>. Můžete se podívat na náš studijní program <a href="https://aka.ms/ml-beginners">Strojové učení pro začátečníky</a> a dozvědět se o něm více.
</dd>
<dt>Umělá inteligence</dt>
<dd>
Umělá inteligence (AI) také využívá data a zahrnuje tvorbu velmi složitých modelů, které napodobují lidské myšlenkové procesy. Strojové učení je jednou z oblastí AI. Metody AI nám často umožňují převést nestrukturovaná data, (například přirozený jazyk,) na strukturované poznatky.
</dd>
<dt>Vizualizace</dt>
<dd>
Obrovskému množství dat člověk nedokáže porozumět, ale když z nich vytvoříme užitečné vizualizace, můžeme jim lépe porozumět a vyvodit závěry. Je proto důležité znát mnoho způsobů vizualizace informací – tomu se budeme věnovat v <a href="../../3-Data-Visualization/README.md">3. části</a> našeho kurzu. Mezi související oblasti patří také <b>infografika</b>a <b>interakce člověka s počítačem</b> obecně. 
</dd>
</dl>

## Typy dat

Jak už jsme zmínili, data jsou všude. Jen je musíme správně zachytit.!  Je užitečné rozlišovat mezi **strukturovanými** a **nestrukturovanými** daty. První zmíněná bývají obvykle uspořádána do přehledné podoby, často jako jedna či více tabulek, zatímco druhá představují jen soubor souborů. Někdy také můžeme mluvit o **polostrukturovaných** datech, která mají určitou strukturu, ta se však může značně lišit.

| Strukturovaná                                                                   | Polostrukturovaná                                                                                | Nestrukturovaná                            |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | --------------------------------------- |
| Seznam lidí s jejich telefonními čísly                                      | Stránky Wikipedie s odkazy                                                                     | Text z Encyclopædia Britannica        |
| Teploty ve všech místnostech budovy zaznamenávané každou minutu po dobu posledních 20 let | Soubor vědeckých článků ve formátu JSON s autory, datem vydání a abstraktem | Sdílené úložiště souborů s firemními dokumenty     |
| Údaje o věku a pohlaví všech lidí vstupujících do budovy                  | Internetové stránky                                                                                 | Nezpracovaný obrazový záznam z bezpečnostní kamery |

## Kde získávat data

Existuje mnoho možných zdrojů dat a nebylo by možné vyjmenovat je všechny.! Zmíníme však několik typických míst, kde lze data získat:

* **Strukturovaná**
  - **Internet věcí** (IoT), včetně údajů z různých senzorů, například teplotních nebo tlakových, poskytuje mnoho užitečných dat. Pokud je například kancelářská budova vybavena senzory IoT, můžeme automaticky řídit vytápění a osvětlení a minimalizovat tak náklady. 
  - **Průzkumy** které žádáme uživatele vyplnit po nákupu nebo návštěvě webu.
  - **Analýza chování** nám může například pomoci zjistit, jak hluboko uživatel prochází webem a jaký bývá obvyklý důvod jeho odchodu.
* **Nestrukturovaná**
  - **Texty** mohou být bohatým zdrojem poznatků, například celkového **skóre sentimentu**, nebo extrahovaných klíčových slov a sémantického významu.
  - **Obrázky** nebo **video**. Záznam z bezpečnostní kamery lze využít k odhadu hustoty provozu na silnici a k upozornění lidí na možnou dopravní zácpu.
  - Protokoly **webového serveru** nám mohou pomoci zjistit, které stránky našeho webu se navštěvují nejčastěji a jak dlouho na nich lidé zůstávají.
* Polostrukturovaná
  - **Grafy sociálních sítí** mohou být skvělým zdrojem informací o osobnostech uživatelů a o potenciální účinnosti šíření informací.
  - Když máme sadu fotografií z večírku, můžeme se pokusit získat údaje o **skupinové dynamice** vytvořením grafu lidí, kteří se navzájem fotografují.

Když budete znát různé možné zdroje dat, můžete si představit různé situace, v nichž lze pomocí metod datové vědy lépe porozumět danému prostředí a zlepšit obchodní procesy. 

## Co lze s daty dělat

V datové vědě se zaměřujeme na následující kroky práce s daty:

<dl>
<dt>1) Získávání dat</dt>
<dd>
Prvním krokem je sběr dat. V mnoha případech jde o jednoduchý proces, například když data z webové aplikace přicházejí do databáze. Někdy ale musíme použít speciální techniky. Například data ze senzorů IoT mohou přicházet v obrovském množství, proto je vhodné před dalším zpracováním shromažďovat všechna data pomocí vyrovnávacích koncových bodů, jako je IoT Hub.
</dd>
<dt>2) Ukládání dat</dt>
<dd>
Ukládání dat může být náročné, zejména pokud jde o velká data. Při rozhodování o způsobu ukládání je vhodné předvídat, jaká data budeme chtít v budoucnu vyhledávat. Data lze ukládat několika způsoby:
<ul>
<li>Relační databáze ukládá soubor tabulek a k jejich dotazování používá speciální jazyk SQL. Tabulky se obvykle uspořádávají do různých skupin zvaných schémata. V mnoha případech je třeba převést data z původní podoby tak, aby odpovídala schématu.</li>
<li><a href="https://en.wikipedia.org/wiki/NoSQL">Databáze NoSQL</a> jako například <a href="https://azure.microsoft.com/services/cosmos-db/?WT.mc_id=academic-77958-bethanycheum">CosmosDB</a>nevyžaduje dodržování schémat a umožňuje ukládat složitější data, například hierarchické dokumenty JSON nebo grafy. Databáze NoSQL však nemají tak rozsáhlé možnosti dotazování jako SQL a nedokážou vynucovat referenční integritu, tedy pravidla určující uspořádání dat v tabulkách a vztahy mezi nimi.</li>
<li><a href="https://en.wikipedia.org/wiki/Data_lake">Úložiště datových jezer</a> se používá pro rozsáhlé soubory dat v nezpracované, nestrukturované podobě. Datová jezera se často využívají pro velká data, která se nevejdou na jeden počítač a musí se ukládat a zpracovávat v clusteru serverů. <a href="https://en.wikipedia.org/wiki/Apache_Parquet">Parquet</a> je formát dat, který se často používá v souvislosti s velkými daty.</li> 
</ul>
</dd>
<dt>3) Zpracování dat</dt>
<dd>
Toto je nejzajímavější část práce s daty. Zahrnuje převod dat z původní podoby do podoby vhodné pro vizualizaci/nebo trénování modelu. Při práci s nestrukturovanými daty, jako jsou texty nebo obrázky, možná budeme muset použít některé techniky AI k extrakci <b>příznaků</b> z dat, čímž je převedeme do strukturované podoby.
</dd>
<dt>4) Vizualizace / Poznatky pro člověka</dt>
<dd>
Abychom datům porozuměli, často si je potřebujeme vizualizovat. Když máme k dispozici mnoho různých vizualizačních technik, můžeme najít vhodný způsob zobrazení a získat z něj poznatky. Datový vědec si často musí s daty „pohrát“: opakovaně je vizualizovat a hledat v nich souvislosti. K ověření hypotézy nebo prokázání korelace mezi různými soubory dat můžeme také použít statistické metody.   
</dd>
<dt>5) Trénování prediktivního modelu</dt>
<dd>
Protože konečným cílem datové vědy je umožnit rozhodování na základě dat, můžeme využít techniky <a href="http://github.com/microsoft/ml-for-beginners">strojového učení</a> k vytvoření prediktivního modelu. Poté jej můžeme použít k předpovídání na základě nových datových sad s podobnou strukturou.
</dd>
</dl>

Některé kroky samozřejmě mohou v závislosti na konkrétních datech chybět (například pokud už máme data v databázi nebo nepotřebujeme trénovat model)a některé kroky se mohou několikrát opakovat, (například zpracování dat).

## Digitalizace a digitální transformace

V posledním desetiletí si mnoho podniků začalo uvědomovat význam dat při obchodním rozhodování. Aby bylo možné uplatňovat principy datové vědy při řízení podniku, je nejprve třeba shromáždit určitá data, tedy převést obchodní procesy do digitální podoby. Tomu se říká **digitalizace**.  Uplatnění metod datové vědy při rozhodování na základě těchto dat může výrazně zvýšit produktivitu (nebo dokonce změnit zaměření podniku,)což se nazývá **digitální transformace**.

Uvažujme příklad. Představme si kurz datové vědy (jako je tento,) který poskytujeme studentům online a který chceme pomocí datové vědy vylepšit. Jak na to?

Můžeme začít otázkou: „Co lze digitalizovat?“ Nejjednodušší by bylo měřit dobu, kterou každý student potřebuje k dokončení jednotlivých modulů, a ověřovat získané znalosti testem s výběrem odpovědí na konci každého modulu. Zprůměrováním doby potřebné k dokončení modulů u všech studentů zjistíme, které moduly jim dělají největší potíže, a můžeme zapracovat na jejich zjednodušení.

> Můžete namítnout, že tento přístup není ideální, protože moduly mohou mít různou délku. Spravedlivější by nejspíš bylo vydělit dobu délkou modulu (vyjádřenou počtem znaků)a místo toho porovnat tyto hodnoty.

Když začneme analyzovat výsledky testů s výběrem z několika možností, můžeme se pokusit určit, kterým pojmům studenti obtížně rozumějí, a tyto informace využít ke zlepšení obsahu. Abychom toho dosáhli, musíme testy navrhnout tak, aby každá otázka odpovídala určitému pojmu nebo části znalostí.

Pokud chceme být ještě podrobnější, můžeme vykreslit dobu potřebnou k dokončení každého modulu v závislosti na věkové kategorii studentů. Můžeme zjistit, že dokončení modulu trvá některým věkovým kategoriím nepřiměřeně dlouho nebo že studenti před jeho dokončením odcházejí. To nám může pomoci určit doporučený věk pro modul a minimalizovat nespokojenost lidí způsobenou nesprávnými očekáváními.

## 🚀 Výzva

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