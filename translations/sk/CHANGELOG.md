# Záznam zmien

Tento záznam zmien zachytáva zmeny v anglických učebných materiáloch
a kontrolách používaných na ich údržbu. Ak sa vraciate ku kurzu, začnite
najnovším záznamom.

Ak chcete nájsť cestu medzi lekciami, použite [sprievodcu štúdiom](study_guide.md).
Príkazy, ktoré možno reprodukovať, a obmedzenia jednotlivých kontrol nájdete v súbore
[VALIDATION.md](VALIDATION.md). Nezverejnený záznam neznamená, že
zmeny už boli zlúčené alebo nasadené.

## Nezverejnené

Otázky týkajúce sa kurzu a nastavenia teraz smerujte do
[vyhradeného kanála Discord](https://aka.ms/foundry/discord).
Chyby, ktoré možno reprodukovať, a požiadavky na funkcie naďalej patria do GitHub Issues a bezpečnostné
hlásenia zostávajú súkromné, ako je opísané v `SECURITY.md`.

Tieto následné opravy Studio a poznámky k validácii neboli zahrnuté do
nižšie uvedenej zlúčenej aktualizácie.

### Následné úpravy Studio

- **Rozloženie PDF**: Pridané bočné okraje a nadpisy zostávajú spolu s nasledujúcim
  obsahom, aby sa zvýšila čitateľnosť exportovaného kurzu.
- **Pokyny na prihlásenie do Studio**: Pridané pokyny na prihlásenie v celom prehliadači a kontroly
  potvrdzujúce, že Studio používa schválené konto, namiesto predpokladu, že zdieľa identitu
  CLI.
- **Dôkazy o validácii obsluhy požiadaviek**: Opravená následná kontrola v živom prostredí potvrdila platné
  aj nesprávne formované požiadavky cez SDK aj overené HTTPS a zároveň overila čistenie v určenom rozsahu. Dôkazy z používateľského rozhrania Studio zostávajú oddelené od týchto
  kontrol obsluhy požiadaviek v živom prostredí a regresných testov offline spracovania chýb.
  Kontroly obsluhy požiadaviek v živom prostredí a regresné testy offline spracovania chýb.
- **Nahrávanie údajov do Studio**: Opravené pokyny obmedzené na CSV pre aktuálneho
  Table (mltable) sprievodcu. Nahrajte iba pripravený tréningový priečinok obsahujúci
  súbor CSV a jeho `MLTable` pokyny na čítanie; validačné dáta ponechajte lokálne.
- **Schéma cieľovej premennej klasifikácie**: Pomocný skript na prípravu teraz výslovne
  prevádza `DEATH_EVENT` na celé číslo v pokynoch MLTable. Studio
  odmietlo štítky s odvodeným desatinným typom, hoci ich hodnoty boli 0 a 1.
  Oprava zachováva bajty CSV aj vyčlenenú testovaciu množinu; existujúce položky
  vyžadujú novú verziu, namiesto prepísania podkladových súborov. Studio potvrdilo
  opravený cieľový typ Integer. Návod tiež znova vyberá aktualizované položky
  a po zmene výberu údajov opätovne kontroluje validačné záhyby.
- **Limity úloh v Studio**: Zdokumentovaný minimálny časový limit skúšobnej prevádzky rozhrania 15 minút
  a samostatné ovládanie stohovania. Päťminútové skúšobné behy v SDK a
  výslovné vypnutie oboch metód ansámblu predstavujú odlišný profil;
  ani časové limity vyhľadávania, ani klaster s nulovým minimom nezaručujú limit výdavkov.
- **Kontrola výsledkov v Studio**: Dôkazy obmedzené na navigáciu nahradil
  dokončený experiment odoslaný cez prehliadač, interpretácia matice zámen,
  kontrola prostredia behu MLflow a registrácia modelu. Pokyny na pokročilé nasadenie
  teraz rozlišujú podporu vlastného bodovania v Entra/od dostupnosti
  presnej verzie spravovaného prostredia; verzia, ktorá nie je v zozname, vyžaduje
  výslovný záložný postup cez SDK, nie nepreverené novšie prostredie.
- **Dôkazy obsluhy požiadaviek v Studio**: Overený model natrénovaný v Studio cez SDK
  a overené HTTPS, a to pomocou platných aj nesprávne formovaných požiadaviek. Panel
  Test v prehliadači namiesto toho zobrazil chybu siete; návod zaznamenáva túto
  nevyriešenú cestu v používateľskom rozhraní bez tvrdenia, že kontroly služby dokazujú inferenciu v prehliadači
  alebo odporúčajú slabšie overovanie.

## 2026-12-11

Anglická aktualizácia bola zlúčená do
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Zachováva existujúcu štruktúru 20 lekcií a klasickú výučbovú líniu Azure Machine Learning
a zároveň aktualizuje príklady, vysvetlenia a validáciu.

Preklady a automaticky generované prekladové sekcie nie sú súčasťou tejto aktualizácie.
Existujúce cvičenia pre študentov zostávajú cvičeniami: zámerné TODO sa nevypĺňajú
len preto, aby prešli automatizované kontroly.

### Pridané

- **Sprievodca štúdiom pre začiatočníkov**: Desaťtýždňová cesta, kontrolné body lekcií, postupné
  príklady v Pythone, vysvetlenia cvičení a voliteľné nadväzujúce kurzy Microsoftu pre
  začiatočníkov.
- **Výslovné pokrytie validáciou**: Inventáre rozlišujú spustiteľné
  referencie, nastavenia cvičení, prázdne úvodné projekty a samostatné cesty pre/R a cloud.
  Notebooky sa spúšťajú v čistých jadrách a výsledky sa zapisujú mimo
  pracovnej kópie úložiska.
- **Regresné kontroly**: Testy pokrývajú úvodné skripty, lokálne SQL prípravné dáta,
  štatistiku, prípravu v pandas, výpočty v R, grafy, kvízy, trasy v prehliadači,
  správanie grafov, doručovanie PDF a offline kontrakty Azure SDK.
- **Kontrolné brány kvality Markdownu a pracovných postupov**: Kontroly zamerané iba na angličtinu overujú štruktúru
  dokumentov a miestne odkazy. Kontroly PR navyše overujú kontrakty pracovných postupov,
  syntaktickú správnosť pracovných postupov a čistenie prehliadača pri zlyhaní.
- **Kontroly v skutočnom tabuľkovom procesore**: Dočasné kópie zošitov sa
  prepočítavajú a ich grafy sa vykresľujú v profile Linux CI; prípady so zmenenými vstupmi
  odhalia zastarané výsledky vzorcov a dátové rady grafov.
- **Voliteľná validácia NoSQL**: Samostatný profil a spúšťač Cosmos SDK kontrolujú
  importy, dotazy a prípady odmietnutia v lekcii. PR spúšťajú iba offline kontroly
  izolácie prípravných dát; živé testovanie vyžaduje autorizovaný vyhradený/cieľ
  a výslovne určenú zodpovednosť za čistenie.
- **Profily umožňujúce reprodukciu**: Kontroly v Linuxe a Windows pokrývajú Python 3.12, 3.13
  a presnú výučbovú základnú verziu 3.13.5, ako aj samostatnú kontrolu kompatibility
  s pandas 3. Staršia presná základná verzia neznamená odporúčanie
  vyhýbať sa aktuálnym bezpečnostným opravám.

### Zmenené

- **Lekcie o klasickom Azure ML**: Zastaraný pracovný postup SDK v1 nahradili
  klienti SDK v2, verzované vstupy údajov, úlohy AutoML s obmedzeniami a overené
  kontrakty koncových bodov. Oprávnenia cloudu, kvóty, limity prostredia behu a
  čistenie zostali výslovne uvedené.
- **Pokyny k učeniu**: Aktualizované pokyny k nastaveniu, riešeniu problémov a pre učiteľov,
  vrátane informácie, že v úložisku nie je zahrnutý Dev Container,
  aktuálneho správania pri vývoji kvízov a sieťových požiadaviek Docsify.
- **Kontext nástrojov a služieb**: Historické zdroje a
  vyradené služby sú odlíšené od podporovaných učebných ciest. Súvisiaci materiál o generatívnej AI
  je voliteľným pokračovaním, nie náhradou klasického strojového učenia.
- **Pokyny pre správcov**: Aktualizované `AGENTS.md` tak, aby opisovali skutočné
  prostredia, obmedzenia obsahu iba v angličtine, inventáre zdrojov a povinnosti týkajúce sa validácie.
  a povinnosti týkajúce sa validácie.

### Opravené

- **Analýza a príprava**: Opravené štatistické vysvetlenia, SQL
  príklady, agregácia v pandas,/správanie imputácie, práca s kalendárom a
  cesty závislé od počiatočného adresára terminálu. Imputácia priemerom teraz správne vysvetľuje priemery pre jednotlivé stĺpce a úplne chýbajúce stĺpce.
  teraz správne vysvetľuje priemery pre jednotlivé stĺpce a úplne chýbajúce stĺpce.
- **Interpretácia údajov**: Rozlíšené počty druhov od hustoty
  populácie, kategórie takmer ohrozených druhov od kategórií ohrozených druhov, súvislosť od
  príčinnej súvislosti a sentiment textu od dôkazov o duševnom stave človeka.
- **Vizualizácie a kvízy**: Opravené prepojenia v referenčných grafoch,
  interpretácia grafov a nejednoznačné alebo nesprávne anglické kľúče odpovedí pri zachovaní
  identifikátorov kvízov a zámerného úvodného stavu.
- **Doručovanie**: Zastaraná konfigurácia smerovania Static Web Apps bola nahradená,
  sledovaný výstup kvízov bol znova zostavený a kontroly odkazov v PDF/boli posilnené.
- **Inventár zdrojov**: Vygenerované adresáre boli vylúčené `artifacts` tak, aby sa miestne
  výstupy validácie nepovažovali za zdroj učebných materiálov.
- **Kontrakty obsluhy požiadaviek**: Pridaný adaptér bodovania zohľadňujúci signatúru modelu,
  štruktúrované odpovede na neplatné požiadavky, overené metadáta artefaktov modelu
  a časovo ohraničené čakanie na operácie Azure. Dôkazy zo živého prostredia zostávajú oddelené od
  regresných testov offline spracovania chýb.

### Bezpečnostná základná verzia a konsolidácia

- **Bezpečnostný predpoklad**: Táto práca zahŕňa predchádzajúcu bezpečnostnú aktualizáciu
  v [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  vrátane `css-what` prepísania. Táto aktualizácia je predpokladom, nie novou
  bezpečnostnou opravou zavedenou týmto záznamom zmien.
- **Bezpečnosť závislostí Markdownu**: Závislosť validátora na matematickej knižnici bola obmedzená na
  opravenú verziu KaTeX 0.18.2 a boli pridané regresné kontroly zdedených nastavení dôveryhodnosti,
  bez zmeny existujúceho profilu kompatibility frontendu.
- **Jedno PR aktualizácie**: Boli vybrané vzájomne sa dopĺňajúce vylepšenia z
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  a začlenené do #877. Duplicitná požiadavka bola uzavretá, pričom jej vetva a
  história zostali zachované.
- **Zachované opravy prispievateľov**: Užitočný zámer
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  od @kmsudhir a
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  od @aman7052 pokrýva konsolidovaná aktualizácia vrátane vysvetlenia priemeru po stĺpcoch. Tieto PR boli po
  posúdení a potvrdení uzavreté ako nahradené, pričom ich vetvy zostali zachované.
  pričom ich vetvy zostali zachované.

### Hranice validácie

- **Miestne kontroly a živé služby sú odlišné**: Úspešné zostavenie alebo
  offline test SDK nepotvrdzuje oprávnenia Azure, registráciu modelu,
  nasadenú inferenciu ani aktuálne rozhranie Studio.
- **Správanie tabuliek a prehliadača treba overiť spustením**: Štruktúra zošita
  nedokazuje prepočítanie a úspešne načítaná prázdna stránka v prehliadači nedokazuje,
  že trasy a interakcie kurzu fungujú.
- **Dôkazy sa vzťahujú na konkrétnu revíziu**: Pre testovaný commit zaznamenajte presné príkazy, verzie softvéru,
  výsledky a nevyriešené kontroly. Používajte aktuálne dôkazy PR, namiesto toho, aby ste staršie úspešné spustenie považovali za dôkaz
  pre neskoršie úpravy.
  pre neskoršie úpravy.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->