# Přehled změn

Tento přehled změn zaznamenává změny anglických výukových materiálů určené studentům a
kontroly používané k jejich údržbě. Pokud se ke kurzu vracíte, začněte
nejnovějším záznamem.

Průvodce lekcemi najdete v [studijní příručce](study_guide.md).
Opakovatelné příkazy a omezení jednotlivých kontrol najdete v souboru
[VALIDATION.md](VALIDATION.md). Záznam o dosud nevydaných změnách netvrdí, že tyto
změny už byly sloučeny nebo nasazeny.

## Nevydáno

Dotazy ke kurzu a nastavení se nyní řeší na
[vyhrazeném kanálu Discordu](https://aka.ms/foundry/discord).
Chyby, které lze reprodukovat, a požadavky na nové funkce nadále patří do GitHub Issues; bezpečnostní
hlášení zůstávají soukromá, jak je popsáno v `SECURITY.md`.

Tyto následné opravy ve Studiu a poznámky k validaci nebyly zahrnuty do
níže uvedené sloučené aktualizace.

### Následné úpravy ve Studiu

- **Rozvržení PDF**: Přidány okraje po stranách a nadpisy jsou ponechány spolu s následujícím
  obsahem, aby byl exportovaný kurz čitelnější.
- **Pokyny k přihlášení do Studia**: Doplněny pokyny a kontroly pro přihlášení v plném okně prohlížeče
  ověřující, že Studio používá schválený účet, místo aby se předpokládalo, že sdílí
  identitu s CLI.
- **Ověření podkladů pro obsluhu modelu**: Opravené následné ověření v živém prostředí potvrdilo platné
  i chybně utvořené požadavky prostřednictvím SDK i ověřeného HTTPS a potvrdilo také vymezený úklid prostředků. Ověření v uživatelském rozhraní Studia zůstává oddělené od těchto
  kontrol obsluhy v živém prostředí a regresních testů offline zpracování chyb.
  Kontroly obsluhy v živém prostředí a regresní testy offline zpracování chyb zůstávají oddělené.
- **Nahrávání dat do Studia**: Opraveny pokyny, které nyní správně uvádějí, že se má nahrát pouze CSV, pro aktuálního průvodce
  Table (mltable) . Nahrajte pouze připravenou trénovací složku obsahující
  soubor CSV a jeho `MLTable` pokyny ke čtení; validační data ponechte lokálně.
- **Schéma cílového atributu pro klasifikaci**: Pomocná funkce pro přípravu dat nyní výslovně
  převádí `DEATH_EVENT` na celé číslo v pokynech MLTable. Studio
  odmítlo automaticky odvozené desetinné štítky, přestože jejich hodnoty byly 0 a 1.
  Oprava zachovává bajty CSV i oddělenou validační část; pro existující prostředky
  je třeba vytvořit novou verzi, nikoli přepsat podkladové soubory. Studio potvrdilo
  opravený cílový typ Integer. Návod také znovu vybírá aktualizované prostředky
  a po změně výběru dat znovu kontroluje validační rozdělení.
- **Limity úloh ve Studiu**: Zdokumentován minimální časový limit zkušební úlohy v rozhraní, tedy 15 minut,
  a samostatný ovládací prvek skládání modelů. Pětiminutové zkušební úlohy v SDK a
  výslovné vypnutí obou metod ansámblování představují jiný profil;
  ani časové limity vyhledávání, ani cluster bez minimální velikosti nezaručují limit útraty.
- **Kontrola výsledků ve Studiu**: Důkazy omezené na navigaci byly nahrazeny
  dokončeným experimentem odeslaným přes prohlížeč, interpretací matice záměn,
  kontrolou běhu v MLflow a registrací modelu. Pokyny pro pokročilé nasazení
  nyní rozlišují podporu vlastního skórování v Entra/od dostupnosti
  přesné verze připraveného prostředí; neuvedená verze vyžaduje
  výslovný náhradní postup v SDK, nikoli neprověřenou novější verzi běhového prostředí.
- **Ověření obsluhy modelu ve Studiu**: Model natrénovaný ve Studiu byl ověřen prostřednictvím SDK
  a ověřeného HTTPS s platnými i chybně utvořenými požadavky. V prohlížeči se v
  panelu Test místo toho zobrazila chyba sítě; návod zaznamenává tuto
  nevyřešenou cestu v uživatelském rozhraní, aniž by tvrdil, že kontroly služby dokazují inferenci v prohlížeči
  nebo doporučoval slabší ověřování.

## 2026-12-11

Anglická aktualizace byla sloučena v
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Zachovává stávající strukturu 20 lekcí a klasickou výukovou cestu Azure Machine Learning
a současně aktualizuje příklady, vysvětlení a ověřování.

Překlady a automaticky generované překladové části do této aktualizace nespadají.
Stávající cvičení pro studenty zůstávají cvičeními: záměrně ponechané TODO se nedoplňují
jen proto, aby prošly automatické kontroly.

### Přidáno

- **Studijní příručka pro začátečníky**: Desetitýdenní studijní plán, kontrolní body lekcí, postupně náročnější
  příklady v Pythonu, vysvětlení procvičování a volitelné navazující kurzy pro začátečníky od Microsoftu.
  Přidány volitelné navazující kurzy pro začátečníky od Microsoftu.
- **Výslovné pokrytí validací**: Inventáře rozlišují spustitelné
  reference, nastavení cvičení, prázdné výchozí soubory a samostatné cesty/pro R Cloud.
  Notebooky se spouštějí v nových jádrech a výsledky se zapisují mimo
  pracovní kopii repozitáře.
- **Regresní kontroly**: Testy pokrývají úvodní skripty, lokální SQL fixture,
  statistiku, přípravu dat v pandas, výpočty v R, grafy, kvízy, trasy prohlížeče,
  chování grafů, doručování PDF a offline kontrakty Azure SDK.
- **Kontroly kvality Markdownu a pracovních postupů**: Kontroly pouze v angličtině ověřují strukturu dokumentů
  a místní odkazy. Kontroly PR ověřují také kontrakty pracovních postupů,
  jejich syntaxi a úklid prostředků prohlížeče v případě selhání.
- **Kontroly ve skutečném tabulkovém procesoru**: Dočasné kopie sešitů se
  přepočítají a jejich grafy vykreslí v profilu Linux CI; případy se změněnými vstupy
  odhalují zastaralé výsledky vzorců a datové řady grafů.
- **Validace NoSQL na vyžádání**: Samostatný profil Cosmos SDK a spouštěcí nástroj kontrolují
  importy, dotazy a případy odmítnutí v lekci. PR spouští pouze kontroly
  izolace/offline fixture; testování v živém prostředí vyžaduje autorizovaný vyhrazený
  cíl a výslovně určenou odpovědnost za úklid prostředků.
- **Reprodukovatelné profily**: Kontroly v Linuxu a Windows pokrývají Python 3.12, 3.13
  a přesnou výukovou základní verzi 3.13.5; samostatně se kontroluje kompatibilita s pandas 3.
  Starší přesná základní verze není doporučením, abyste se vyhýbali
  aktuálním bezpečnostním opravám.

### Změněno

- **Lekce o klasickém Azure ML**: Zastaralý postup pro SDK v1 byl nahrazen
  klienty SDK v2, verzovanými datovými vstupy, úlohami AutoML s omezeným rozsahem a ověřenými
  kontrakty koncových bodů. Oprávnění cloudu, kvóty, limity běhu i
  úklid prostředků zůstaly výslovně uvedeny.
- **Výukové pokyny**: Aktualizovány pokyny k nastavení, řešení problémů a pro učitele,
  včetně informace, že v repozitáři není uložen Dev Container,
  aktuálního chování při tvorbě kvízů a síťových požadavků Docsify.
- **Kontext nástrojů a služeb**: Rozlišeny historické zdroje a
  vyřazené služby od podporovaných výukových cest. Související materiály o generativní AI
  jsou volitelným pokračováním, nikoli náhradou klasického strojového učení.
- **Pokyny pro správce**: Aktualizován `AGENTS.md` tak, aby popisoval skutečná
  prostředí, omezení na angličtinu, inventáře zdrojů a odpovědnost za validaci.
  prostředí, omezení na angličtinu, inventáře zdrojů a odpovědnost za validaci.

### Opraveno

- **Analýza a příprava**: Opravena statistická vysvětlení, příklady SQL,
  agregace v pandas, chování/imputace, práce s kalendářem a
  cesty závislé na počátečním adresáři terminálu. Imputace průměrem
  nyní správně vysvětluje průměry počítané pro jednotlivé sloupce i zcela chybějící sloupce.
- **Interpretace dat**: Rozlišeno počítání druhů od hustoty
  populace, kategorie téměř ohrožených od ohrožených kategorií, souvislost od
  příčinnosti a analýza sentimentu textu od důkazů o duševním stavu člověka.
- **Vizualizace a kvízy**: Opraveny vazby referenčního grafu,
  interpretace grafů a nejednoznačné či nesprávné anglické klíče odpovědí, přičemž
  identifikátory kvízů i záměrně ponechaný výchozí stav zůstaly zachovány.
- **Doručování**: Zastaralá konfigurace směrování Static Web Apps byla nahrazena,
  výstup kvízů uložený v repozitáři byl znovu sestaven a kontroly odkazů v PDF/byly zpřísněny.
- **Inventář zdrojů**: Vygenerované `artifacts` adresáře byly vyloučeny, aby místní
  výstup validace nebyl mylně považován za zdroj výukových materiálů.
- **Kontrakty obsluhy modelu**: Přidán adaptér pro skórování zohledňující signaturu modelu,
  strukturované odpovědi na neplatné požadavky, ověřená metadata artefaktů modelu
  a omezené čekání na operace Azure. Důkazy z živého prostředí zůstávají oddělené od
  regresních testů offline zpracování chyb.

### Bezpečnostní základ a sloučení změn

- **Bezpečnostní předpoklad**: Tato práce zahrnuje dřívější bezpečnostní aktualizaci
  v [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  včetně `css-what` přepsání nastavení. Tato aktualizace je předpokladem, nikoli novou
  bezpečnostní opravou zavedenou tímto přehledem změn.
- **Bezpečnost závislostí Markdownu**: Rozsah závislosti na matematické knihovně validátoru byl omezen na
  opravenou verzi KaTeX 0.18.2 a byly přidány regresní kontroly zděděného nastavení trust,
  aniž se změnil stávající profil kompatibility frontendu.
- **Jedno PR s aktualizací**: Byla vybrána vzájemně se doplňující vylepšení z
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  a začleněna do #. Duplikát byl uzavřen, jeho větev a
  historie přitom zůstaly zachovány.
- **Zachované opravy přispěvatelů**: Užitečný záměr
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  od @kmsudhir a
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  od @aman7052 pokrývá sloučená aktualizace, včetně vysvětlení průměru
  počítaného pro jednotlivé sloupce. Tato PR byla po
  kontrole a potvrzení uzavřena jako nahrazená; jejich větve zůstaly zachovány.

### Hranice validace

- **Místní kontroly a živé služby nejsou totéž**: Úspěšné sestavení ani
  offline test SDK nepotvrzují oprávnění Azure, registraci modelu,
  nasazenou inferenci ani aktuální podobu rozhraní Studia.
- **Chování tabulek a prohlížeče je třeba ověřit spuštěním**: Struktura sešitu
  nedokazuje, že proběhl přepočet, a úspěšné zobrazení prázdné stránky prohlížeče nedokazuje,
  že trasy kurzu a interakce fungují.
- **Důkazy se vztahují ke konkrétní revizi**: U testovaného commitu zaznamenejte přesné příkazy, verze
  softwaru, výsledky a nevyřešené kontroly. Vycházejte z aktuálních důkazů v
  PR, nepovažujte starší úspěšné spuštění za důkaz správnosti pozdějších úprav.
  PR, nepovažujte starší úspěšné spuštění za důkaz správnosti pozdějších úprav.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->