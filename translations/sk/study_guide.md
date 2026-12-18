# Študijná príručka: získajte istotu pri práci s údajmi

Vitajte! Pred začiatkom nemusíte rozumieť celému odboru dátovej vedy.
Začnite otázkou, ktorá vás zaujíma, prejdite si jeden malý príklad
a využite to, čo sa naučíte, na položenie lepšej otázky.

Táto príručka vám pomôže zorientovať sa v [kurikule s 20 lekciami](README.md#lessons).
Je doplnkom lekcií, nie náhradou ich vysvetlení,
súborov údajov, kvízov ani zadaní. Počas štúdia si robte vlastné poznámky.

## Úvod

Dátová veda využíva pozorovania na skúmanie otázok. Napríklad zoznam
denných teplôt vám môže pomôcť opísať týždeň, no nedokáže vysvetliť každý
dôvod zmeny počasia. Naučiť sa rozlišovať medzi tým, čo údaje ukazujú, a tým, čo
z nich nemožno vyvodiť, je rovnako dôležité ako naučiť sa písať kód.

Prejdete od otázok a zodpovedného používania údajov k ich príprave, tvorbe grafov
a komunikácii. Neskoršie lekcie predstavia cloudové služby a strojové
učenie, pri ktorom sa program učí vzory z príkladov. Najprv sa venujte miestnym
aktivitám; na začiatok nepotrebujete účet Azure.

## Ciele vzdelávania

Cieľom je vysvetliť svoje rozhodnutia, nielen zopakovať výstup. Užitočný
výsledok zahŕňa otázku, použité údaje, vykonané kroky a obmedzenia
vášho záveru.

Pomocou nasledujúcich cieľov si overte svoj pokrok. Ak vám niektorý stále nie je známy,
vráťte sa k príslušnej lekcii a pred pokračovaním skúste menší príklad.

- **Položte užitočnú otázku**: Určite, čo sa chcete dozvedieť a či vám
  dostupné pozorovania môžu pomôcť nájsť odpoveď.
- **Pracujte s údajmi zodpovedne**: Overte si povolenie, súkromie a možné skreslenie,
  teda systematické skreslenie údajov alebo spôsobu, akým ich interpretujete.
- **Pripravte a preskúmajte pozorovania**: Vyhľadajte chýbajúce hodnoty, porovnajte skupiny a
  vyberte výpočty, ktoré zodpovedajú otázke.
- **Jasne vysvetlite výsledok**: Vyberte vhodný graf, opíšte jeho jednotky
  a netvrďte, že vzťah dokazuje príčinu a následok.
- **Umožnite zopakovanie svojej práce**: Zaznamenajte dostatok informácií, aby iná osoba
  mohla zopakovať vaše kroky s rovnakými údajmi a softvérom.

## Základné predpoklady

Začnite podľa [inštalačnej príručky](INSTALLATION.md), potom spustite jeden z
[úvodných príkladov](examples/README.md). Tieto malé programy vám umožnia
overiť nastavenie ešte pred otvorením dlhšieho zápisníka.

Zápisník spája vysvetlenia so spustiteľnými bunkami kódu. Jeho *jadro* je
proces, ktorý spúšťa kód a uchováva hodnoty medzi bunkami. Reštartovanie
jadra a spúšťanie buniek v poradí pomáha odhaliť kroky, ktoré náhodou
závisia od skoršieho experimentu.

- **Základy Pythonu**: Precvičte si ukladanie hodnôt, prácu so zoznamom položiek a volanie
  funkcie, čo je pomenovaná operácia, ktorá môže prijímať vstupy a vracať
  výsledok. Lekcia 07 vychádza z týchto myšlienok, namiesto toho, aby učila celý Python.
- **Samostatné prostredie**: Použite zdokumentované prostredie Pythonu pre tento kurz,
  kolekciu balíkov oddelenú od ostatných projektov. Riaďte sa
  podporovanými verziami a bezpečnostnou poznámkou v inštalačnej príručke, namiesto
  inštalácie ľubovoľných dostupných verzií.
- **Priestor na vašu prácu**: Poznámky a kópie cvičení uchovávajte oddelene od
  referenčných riešení. Pri zdieľaní forku neodovzdávajte prihlasovacie údaje, súkromné záznamy ani vygenerované
  výstupy.

## Naplánujte si cestu

Kurz odporúča desať týždňov, každý týždeň dve lekcie. Berte to ako
pomôcku pri plánovaní, nie ako termín: štatistika alebo nový programovací nástroj si môžu
vyžadovať ďalšie študijné stretnutie.

Tabuľka uvádza malý výsledok, o ktorý sa môžete v každej fáze usilovať. Venujte sa aj
aktivitám v samotnej lekcii; tieto krátke kontrolné body nenahrádzajú jej
zadanie ani pokyny na hodnotenie.

| Týždeň | Lekcie | Užitočný kontrolný bod |
| --- | --- | --- |
| 1 | [01: Definovanie dátovej vedy](1-Introduction/01-defining-data-science/README.md) a [02: Etika](1-Introduction/02-ethics/README.md) | Sformulujte otázku a určte, koho by mohlo ovplyvniť použitie údajov. |
| 2 | [03: Definovanie údajov](1-Introduction/03-defining-data/README.md) a [04: Štatistika a pravdepodobnosť](1-Introduction/04-stats-and-probability/README.md) | Opíšte typy hodnôt v súbore údajov a vysvetlite jeden súhrnný ukazovateľ bez tvrdenia o príčinnej súvislosti. |
| 3 | [05: Relačné údaje](2-Working-With-Data/05-relational-databases/README.md) a [06: Nerelačné údaje](2-Working-With-Data/06-non-relational/README.md) | Vysvetlite, kedy sa k otázke hodia súvisiace tabuľky alebo záznamy v podobe dokumentov. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) a [08: Príprava](2-Working-With-Data/08-data-preparation/README.md) | Načítajte tabuľku, skontrolujte chýbajúce hodnoty a vysvetlite rozhodnutie o čistení údajov. |
| 5 | [09: Množstvá](3-Data-Visualization/09-visualization-quantities/README.md) a [10: Rozdelenia](3-Data-Visualization/10-visualization-distributions/README.md) | Porovnajte skupiny a znázornite rozloženie meraní. |
| 6 | [11: Podiely](3-Data-Visualization/11-visualization-proportions/README.md) a [12: Vzťahy](3-Data-Visualization/12-visualization-relationships/README.md) | Označte porovnanie časti a celku a vysvetlite, prečo korelácia nie je dôkazom príčinnej súvislosti. |
| 7 | [13: Zmysluplné vizualizácie](3-Data-Visualization/13-meaningful-visualizations/README.md) a [14: Životný cyklus dátovej vedy](4-Data-Science-Lifecycle/14-Introduction/README.md) | Vyberte graf vhodný pre publikum a zaznamenajte, odkiaľ údaje pochádzajú. |
| 8 | [15: Analýza](4-Data-Science-Lifecycle/15-analyzing/README.md) a [16: Komunikácia](4-Data-Science-Lifecycle/16-communication/README.md) | Predstavte jedno zistenie spolu s dôkazmi a obmedzeniami, ktoré ho podporujú. |
| 9 | [17: Cloudové koncepty](5-Data-Science-In-Cloud/17-Introduction/README.md) a [18: Strojové učenie bez programovania](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Vysvetlite, kedy sú cloudové zdroje užitočné, a určte potrebné oprávnenia, náklady a kroky na vyčistenie. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) a [20: Príklady z reálneho sveta](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Odlišujte učenie (vzorov) od odvodzovania (predpovedí pomocou natrénovaného modelu)a vyhodnoťte tvrdenie o skutočnom svete. |

Alternatívny jazyk na tvorbu grafov ponúka
[kurz vizualizácie v R](3-Data-Visualization/R/README.md) ktorý pokrýva lekcie 09–12.
Použite jeho vlastné pokyny na nastavenie; funkčné prostredie Pythonu nenainštaluje R.

## Vytvorte si rutinu pri štúdiu lekcií

Teraz už máte plán, ako kurzom prejsť. Opakovateľná rutina vám uľahčí
zistiť, či problém spôsobuje nový koncept, údaje alebo nastavenie.

Pri každej lekcii skúste zopakovať rovnaký postup. Kvízy vám pomáhajú zistiť,
k čomu sa treba vrátiť, nie sú dôvodom ponáhľať sa ani porovnávať svoje tempo
s tempom niekoho iného.

1. **Skúste kvíz pred lekciou** a poznačte si neznáme pojmy.
2. **Čítajte lekciu po menších častiach**, a každú novú myšlienku vysvetlite vlastnými
   slovami, až potom skopírujte jej kód.
3. **Spustite príklad v zdokumentovanom prostredí a pracovnom priečinku**.
   Pracovný priečinok je priečinok používaný na vyhľadávanie relatívnych ciest k súborom.
4. **Zmeňte jeden vstup a predpovedzte výsledok**. Porovnajte svoju predpoveď s tým,
   čo sa skutočne stane, a potom skúste vyriešiť zadanie pred otvorením jeho riešenia.
5. **Vyplňte kvíz po lekcii a zapíšte si krátke zamyslenie:**: čo sa podarilo,
   čo vás prekvapilo a k čomu sa chcete vrátiť.

Nedokončená bunka cvičenia môže byť zámerná. Použite pokyny k lekcii a
príručku na [overenie](VALIDATION.md) a rozlíšte úlohu TODO pre študenta
od referenčného príkladu, ktorý sa má spustiť bez úprav.

## Precvičte si malý výpočet

Pred prácou s väčším súborom údajov skúste výpočet, ktorý si môžete overiť ručne.
Nižšie uvedené tri hmotnosti vtákov sú **vymyslené cvičné hodnoty v gramoch,**, nie
pozorovania zo súboru údajov o vtákoch v kurze ani vzorka skutočnej populácie.

Každý príklad spustite v samostatnej bunke Pythonu. Každý blok obsahuje potrebné vstupy,
takže ho môžete spustiť aj samostatne. Najprv spočítame pozorovania,
potom vypočítame ich priemer a napokon výpočet umožníme opakovane použiť.

### Krok 1: spočítajte pozorovania

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Hranaté zátvorky vytvárajú *zoznam*, , usporiadanú kolekciu hodnôt.
`len` spočíta jeho položky a `print` zobrazí výsledok: `3`. Predstavte si to ako
kontrolu počtu meraní na záznamovom hárku pred ich zhrnutím.

### Krok 2: vypočítajte priemer

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Priemer *aritmetický priemer* je súčet meraní vydelený ich počtom.
V tomto prípade `20 + 35 + 45` je `100`a `100 / 3` je približne `33.3` gramov.
Môžete si tiež predstaviť, že sa celková hmotnosť rozdelí rovnomerne medzi tri pozorovania.

Program vypíše `Mean mass: 33.3 g`. Znak `f` pred úvodzovkami
umožňuje zobraziť v texte hodnotu v zložených zátvorkách; `:.1f` zobrazí jedno desatinné
miesto. Zaokrúhlenie pri zobrazení nemení uložený výpočet.

### Krok 3: opätovne použite výpočet

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` definuje funkciu a `masses` označuje zoznam zadaný pri jej
volaní. `return` vráti vypočítaný priemer volajúcemu. Výsledok je
stále `Mean mass: 33.3 g`, teraz však môžete tú istú operáciu opätovne použiť s iným
zoznamom číselných meraní v gramoch.

`if not masses` skontroluje, či je zoznam prázdny. V takom prípade
`raise ValueError(...)` zastaví vykonávanie s jasnou správou namiesto delenia nulou.
Prázdny zoznam neznamená, že priemer je nula; znamená, že z dodaných
pozorovaní nemožno vypočítať priemer.

## Všetko spolu

Tento malý príklad sa riadi rovnakým postupom ako rozsiahlejšia analýza: položte
otázku, preskúmajte pozorovania, vykonajte vhodný výpočet a vysvetlite,
čo výsledok znamená. Graf alebo natrénovaný model tento postup rozširuje o ďalšie nástroje;
neodstraňuje však potrebu úsudku.

Pomocou tohto cyklu prepojte časti kurzu. Povolenie, súkromie a možné
skreslenie sú dôležité počas celého procesu a neočakávaný výsledok vás môže vrátiť k
pôvodnej otázke.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Diagram používa Mermaid, textový formát diagramov podporovaný službou GitHub.
Ak sa v čítačke namiesto diagramu zobrazuje jeho zdrojový kód, postupujte podľa krokov:
otázka, údaje, príprava, analýza, komunikácia a potom ďalšia otázka.

## Riadené precvičovanie

Spočítali ste pozorovania a vypočítali priemer. Teraz zmeňte vstupy
a zistite, ktoré časti výsledku závisia od údajov a ktoré od ich
poradia.

Pred každou zmenou si vytvorte predpoveď a potom znova spustite tretí príklad.
Pôvodné hodnoty si ponechajte v poznámkach, aby ste mohli výsledky porovnať
namiesto toho, aby ste sa ich snažili zapamätať.

1. Pridajte `100` do cvičného zoznamu. Predpovedzte, či sa priemer zvýši alebo zníži.
2. Obnovte pôvodné hodnoty a zmeňte ich poradie na `[45, 20, 35]`. Predpovedzte,
   či zmena poradia ovplyvní priemer.
3. Skúste `mean_mass([])` po definovaní funkcie. Prečítajte si chybovú správu
   a vysvetlite, prečo by bolo zavádzajúce vrátiť nulu.
4. Napíšte dve vety: jednu opisujúcu vypočítaný priemer a druhú
   vysvetľujúcu, prečo tieto vymyslené pozorovania nemôžu opísať všetky vtáky.

Ako ďalší krok s reálnymi údajmi z kurzu skúste
[príklady načítania a analýzy](examples/README.md). Pred interpretáciou hodnoty si overte zdroj údajov,
opisy stĺpcov a jednotky.

## Prechod riešením

Po vyskúšaní cvičenia porovnajte svoje uvažovanie s týmito vysvetleniami.
Neočakávaný výsledok je užitočným dôkazom: skontrolujte vstupné hodnoty a
operáciu skôr, než usúdite, že potrebujete zložitejšiu metódu.

Tá istá funkcia spracuje prvé dve zmeny, pretože ako
vstup prijíma zoznam. Tretia zmena zámerne preveruje kontrolu prázdneho vstupu; táto
chyba sa očakáva a neznamená, že je inštalácia pokazená.

- **Pridanie väčšieho pozorovania**: Súčet bude `200` a počet
  bude `4`, takže priemer bude `50.0 g`. Väčšia hodnota môže priemer
  výrazne posunúť, čo je jeden z dôvodov, prečo je vhodné preskúmať aj rozdelenie.
- **Zmena poradia**: Súčet aj počet zostanú `100` a `3`, takže
  zobrazený priemer zostane `33.3 g`.
- **Odstránenie všetkých pozorovaní**: Funkcia vyvolá chybu `ValueError` s textom
  `Provide at least one mass in grams.` Pred výpočtom priemeru zhromaždite alebo zadajte platné pozorovania
  .
- **Vysvetlenie obmedzenia**: Môžete napísať: „Priemer týchto troch cvičných
  hodnôt je približne 33,3 g. Boli vymyslené pre toto cvičenie, takže ne
  určujú priemernú hmotnosť žiadnej populácie vtákov.“

## Overenie vedomostí

Zastavte sa a vysvetlite tieto myšlienky bez pozerania na kód. Schopnosť podať
vysvetlenie bežným jazykom je užitočným spôsobom, ako si overiť, či vám výpočet
dáva zmysel.

Ak vám odpoveď nie je jasná, vráťte sa k malému príkladu namiesto pridávania ďalších
nástrojov. Svoje uvažovanie môžete porovnať s navrhovanými odpoveďami nižšie.

1. Prečo by prázdny zoznam nemal viesť k priemeru nula?
2. Ak dve merania majú tendenciu narastať súčasne, dokazuje to, že jedno spôsobuje zmenu
   druhého?

<details>
<summary>Porovnajte svoje uvažovanie</summary>

Prázdny zoznam neobsahuje žiadne pozorovania. Nula je možná nameraná hodnota,
nie je náhradou za chýbajúce dôkazy.

Nie. Vzťah môže odrážať iné vplyvy, spôsob, akým boli pozorovania
vybrané, alebo náhodu. Preukázanie príčinnej súvislosti si vyžaduje ďalšie dôkazy a
vhodný dizajn štúdie.

</details>

## Oslávte svoj pokrok a vyberte si ďalší krok

Máte plán štúdia, pravidelný učebný režim a jednoduchý výpočet, ktorý
viete vysvetliť a prispôsobiť. Keď budú súbory údajov väčšie, zachovajte si tieto návyky:
skontrolujte vstupné údaje, overte postup a uveďte obmedzenia výsledku.

Skôr než pridáte ďalšiu platformu, pokračujte nasledujúcou lekciou kurikula.
Cloudové aktivity si vyžadujú vlastné povolenia a odstránenie vytvorených zdrojov a úspešná
lokálna alebo automatizovaná kontrola nepotvrdzuje, že každá hostovaná služba je
vo vašom účte dostupná.

- **Prehĺbte si znalosti klasického strojového učenia**: Pokračujte v kurze
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  ak si chcete viac precvičiť výber a hodnotenie modelov.
- **Preskúmajte širšie koncepty umelej inteligencie**: Použite kurz
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) na štúdium
  prístupov, ktoré presahujú rámec tohto kurzu dátovej vedy.
- **Samostatne preskúmajte generatívnu umelú inteligenciu**: Použite kurz
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  pre systémy, ktoré generujú obsah. Toto voliteľné rozšírenie nenahrádza
  klasickú študijnú vetvu Azure Machine Learning v kurze.

Ak niektorý krok nefunguje, pozrite si [riešenie problémov](TROUBLESHOOTING.md) a
[podporu](SUPPORT.md), alebo sa opýtajte vo
[vyhradenom kanáli Discordu](https://aka.ms/foundry/discord).
Keď žiadate o pomoc, uveďte lekciu, príkaz,
verzie softvéru a chybové hlásenie, ale odstráňte prihlasovacie údaje a osobné údaje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->