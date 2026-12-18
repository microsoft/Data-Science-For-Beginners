# AGENTS.md

## Prehľad projektu

Data Science for Beginners je komplexný 10-týždňový učebný plán s 20 lekciami, ktorý vytvorili odborníci na Azure Cloud Advocates zo spoločnosti Microsoft. Tento repozitár je vzdelávacím zdrojom, ktorý prostredníctvom projektovo orientovaných lekcií učí základné koncepty dátovej vedy vrátane poznámkových blokov Jupyter, interaktívnych kvízov a praktických úloh.

Použite [study_guide.md](study_guide.md) na oboznámenie študentov s učebnou cestou,
[INSTALLATION.md](INSTALLATION.md) pre podporované prostredia,
[VALIDATION.md](VALIDATION.md) pre akceptačné kontroly a
[CHANGELOG.md](CHANGELOG.md) pre históriu aktualizácií anglickej verzie.

**Kľúčové technológie:**

- **Poznámkové bloky Jupyter**: Hlavné vzdelávacie médium využívajúce Python 3
- **Knižnice Pythonu**: pandas, numpy, matplotlib na analýzu a vizualizáciu dát
- **Vue.js 3 a Vite**: Kvízová aplikácia (priečinok quiz-app)
- **Docsify**: Lokálne hosťovanie dokumentácie; prostriedky CDN stále vyžadujú prístup k sieti
- **Node.js/npm**: Správa balíkov pre komponenty JavaScriptu
- **Markdown**: Všetok obsah lekcií a dokumentácia
- **R a SQL**: Samostatné príklady v jazyku R a cvičenia s relačnými dátami
- **Azure Machine Learning SDK v2**: Klasické strojové učenie s tabuľkovými dátami; vyžaduje sa samostatné prostredie Pythonu a overenie v živej službe

**Architektúra:**

- Viacjazyčný vzdelávací repozitár s rozsiahlymi prekladmi
- Usporiadané do modulov lekcií (od 1-Introduction po 6-Data-Science-In-Wild)
- Každá lekcia obsahuje súbor README, poznámkové bloky, úlohy a kvízy
- Samostatná kvízová aplikácia Vue.js na hodnotenie pred/lekciou a po nej
- Po vykonaní zdokumentovaného nastavenia možno použiť GitHub Codespaces; konfigurácia Dev Container nie je v repozitári

## Rozsah a bezpečnosť

Pri práci na anglickom učebnom pláne upravujte vytvorené zdrojové súbory, nie vygenerované
preklady. `scripts/english-manifest.json` definuje inventár zdrojov.
Obsahuje `quiz-app/src/assets/translations/en` ako výslovnú výnimku z
vylúčenia adresára s prekladmi.

- Zachovajte všetky ostatné stromy prekladov, lokalizované poznámkové bloky a vygenerované
  bloky CO-OP TRANSLATOR v koreňových dokumentoch.
- Zachovajte poradie 20 lekcií, identifikátory kvízov a zámerné TODO pre študentov.
  Nemeňte cvičenie na hotové riešenie len preto, aby test prešiel.
- Zachovajte Azure Machine Learning pre klasické strojové učenie v lekciách 18–19. Súvisiace platformy Foundry alebo
  kurzy generatívnej AI sú voliteľným rozšírením, nie náhradou platforiem.
- Do commitov nezahŕňajte prihlasovacie údaje, nastavenia viazané na konkrétny účet, testom vytvorené množiny dát,
  stiahnuté modely ani výstupy spustených poznámkových blokov.
- Používajte iba výslovne autorizované prostriedky Azure. Pred živým testom vyberte účet,
  predplatné, oblasť a vlastníka prostriedku; neuvoľňujte požiadavky na overovanie, zásady ani nastavenia zdieľaných prostriedkov len preto,
  aby test prešiel.

## Príkazy na nastavenie

### Nastavenie repozitára

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Nastavenie prostredia Pythonu

Lokálny profil na výučbu podporuje Python 3.12 a 3.13. CI kontroluje aj
presnú základnú verziu CPython 3.13.5; ide o staršiu verziu na zaistenie reprodukovateľnosti, nie o
odporúčanie vyhýbať sa novším bezpečnostným opravám. Nemiešajte lokálne a Azure
profily závislostí ML.

V prostredí PowerShell možno používať prostredie bez zmeny zásad aktivácie:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Pri ostatných shelloch postupujte podľa pokynov na aktiváciu v `INSTALLATION.md`.
Nasledujúce príkazy predpokladajú, že je aktivované zamýšľané prostredie; inak použite jeho
úplnú cestu k interpretu. Považujte `requirements.in` za špecifikáciu priamych závislostí a
za vyriešený profil. Zmeny závislostí `requirements.txt` testujte namiesto nahradenia pripnutých verzií neobmedzenými
inštaláciami. `latest` inštaláciami.

### Nastavenie kvízovej aplikácie

```bash
# Navigate to quiz app
cd quiz-app

# Restore the checked-in dependency versions
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Run automated quiz checks
npm test

# Run lint checks
npm run lint
```

Použite vydanie Node.js, ktoré spĺňa pole `engines` . Vývojová
adresa URL Vite je zvyčajne `http://localhost:5173`; ak je port obsadený, použite adresu
vypísanú serverom.

### Server dokumentácie Docsify

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Nastavenie projektov vizualizácie

Pri projektoch vizualizácie, ako je meaningful-visualizations (lekcia 13):

```powershell
# Navigate to starter or solution folder
cd 3-Data-Visualization\13-meaningful-visualizations\starter

# Restore dependencies
npm ci

# Start development server
npm run serve

# Build for production
npm run build

# Lint files
npm run lint
```

Lekcia 13 zámerne používa zostavenie Vue na zaistenie kompatibility pre existujúci komponent grafu. Zachovajte zhodné verzie
a `vue` a po zmenách závislostí alebo komponentov spustite testy správania `@vue/compat` grafu.
grafu.

## Pracovný postup vývoja

### Práca s poznámkovými blokmi Jupyter

1. Spustite Jupyter v koreňovom adresári repozitára: `jupyter notebook`
2. Prejdite do požadovaného priečinka lekcie
3. Otvorte súbory `.ipynb` a pracujte na cvičeniach
4. Postupujte podľa deklarovaného pracovného adresára poznámkového bloku a ciest k podporným dátam
5. Väčšina poznámkových blokov používa pandas, numpy a matplotlib – uistite sa, že sú nainštalované

### Štruktúra lekcie

Každá lekcia zvyčajne obsahuje:

- `README.md` - Hlavný obsah lekcie s teóriou a príkladmi
- `notebook.ipynb` - Praktické cvičenia v poznámkovom bloku Jupyter
- `assignment.ipynb` alebo `assignment.md` - Praktické úlohy
- `solution/` priečinok – poznámkové bloky s riešeniami a kód
- `images/` priečinok – podporné vizuálne materiály

### Vývoj kvízovej aplikácie

- Aplikácia Vue.js 3 s opätovným načítaním počas vývoja cez Vite
- Kvízy uložené v `quiz-app/src/assets/translations/`
- Každý jazyk má svoj vlastný priečinok s prekladmi (en, fr, es atď.)
- Číslovanie kvízov sa začína od 0 a pokračuje po 39 (celkovo 40 kvízov)

### Pridávanie prekladov

- Preklady patria do priečinka `translations/` v koreňovom adresári repozitára
- Štruktúra jednotlivých lekcií v každom jazyku kopíruje úplnú anglickú štruktúru
- Konfigurácia Co-op Translator uložená v repozitári sa nachádza v
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, nejde o aktívny pracovný postup.
  Pred opätovným generovaním obsahu si overte postup prekladania u správcov.
- Zmeny prekladov sú samostatnou úlohou: prečítajte si súbor `AGENTS.md`
  pre daný jazyk a zachovajte vygenerovanú štruktúru. Nezahŕňajte ich do aktualizácie
  iba anglickej verzie.

## Pokyny na testovanie

### Testovanie kvízovej aplikácie

```bash
cd quiz-app

# Run lint checks
npm run lint

# Check quiz catalog, scoring and routing behavior
npm test

# Test build process
npm run build

# Manual testing: Start dev server and verify quiz functionality
npm run serve
```

### Testovanie poznámkových blokov

- Spustite `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` z koreňového adresára repozitára; výstupný adresár musí byť mimo checkoutu
- Zachovajte inventár anglických prostriedkov v súbore `scripts/python-assets.json` aktuálny
- Zachovajte zámerné TODO pre študentov a úzko vymedzené výnimky na výučbové účely
- Overte dostupnosť dátových súborov a správne generovanie výstupov
- Skontrolujte správne vykresľovanie vizualizácií
- Spustite `python -m unittest discover -s scripts -p "test_*.py"` pre úvodné príklady a ochranné kontroly spúšťača
- Cesty pre R, tabuľky, prehliadač a živé Azure overujte samostatne; pozrite si `VALIDATION.md`
- Lokálny spúšťač poznámkových blokov označuje prostriedky samostatných profilov ako blokované, namiesto
  toho, aby spúšťal platené služby. Úspech v bežnom lokálnom rozsahu neznamená, že prešli
  všetky lekcie. Použite `--require-all` iba vtedy, keď sú k dispozícii všetky požadované profily
  .

### Testovanie tabuliek a databáz

Spustite regresné testy lokálnej databázy a pomocných nástrojov pre tabuľky z koreňového adresára
repozitára:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Druhý príkaz vyžaduje LibreOffice Calc a Poppler. Prepočíta
dočasné kópie zošitov a vykreslí grafy; chýbajúce nástroje sa označia ako blokované,
nie ako úspešne otestované. Anglický pracovný postup spúšťa túto kontrolu v jednom profile Linuxu a
uchováva jej dôkazy. Kontrola cez používateľské rozhranie Excelu je samostatná.

Overovanie Cosmos je voliteľné a oddelené od lokálneho profilu Pythonu. Pomocný
nástroj nevytvára účet Azure. Najskôr overte vybranú identitu a
vyhradený testovací cieľ, použite minimálne potrebné oprávnenia a výslovne určte
zodpovednosť za vyčistenie. Nespúšťajte platené cloudové testy ani prihlasovanie na portáli
v bežných úlohách pull requestov.

Úloha offline SDK nainštaluje a skontroluje profily ML aj Cosmos a potom
spustí ich testy kontraktov a izolácie bez overovania. Živé obsluhovanie ML
používa adaptér na hodnotenie z lekcie v skontrolovanom, verzovanom vzdialenom prostredí;
lokálny profil SDK nie je prostredím na obsluhovanie. Pred vyčistením zaznamenajte skutočné platné a
nesprávne formátované odpovede HTTP, nielen výnimky na strane klienta.

### Testovanie dokumentácie

Z koreňového adresára repozitára:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Tieto kontroly používajú anglický inventár, zachovávajú vygenerované bloky prekladov
a kontrolujú lokálne ciele a kotvy. Kontroly Markdownu zahŕňajú aj koreňový
`AGENTS.md`. Nedokazujú dostupnosť každej externej adresy URL ani hosťovanej služby.
Po väčších zmenách rozloženia alebo obsahu skontrolujte vykreslený dokument určený
študentom.

Použite `npm run test:browser` na skutočnú webovú stránku/kvíz, nielen prázdnu stránku
prehliadača. Lekcia 13 má samostatné testy grafu v prehliadači. V prípade potreby
použite `PUPPETEER_EXECUTABLE_PATH` alebo
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` na výber nainštalovaného podporovaného prehliadača.
Nechajte jeho sandbox zapnutý a zastavujte iba procesy vytvorené testom.

### Automatizácia pull requestov

`.github/workflows/english-curriculum-validation.yml` je hlavný pracovný postup
akceptačného testovania naprieč prostrediami. `.github/workflows/curriculum-build-validation.yml`
a `.github/workflows/codeql.yml` poskytujú doplnkové kontroly zostavenia a/zabezpečenia.
Ak je to možné, rozširujte existujúce úlohy namiesto duplikovania nákladných kontrol.

- Bežné kontroly pull requestov musia byť reprodukovateľné, neprivilegované a bez
  poverení Azure či plateného vytvárania prostriedkov.
- Pripínajte akcie tretích strán podľa zavedenej praxe v repozitári.
  Nespúšťajte kód pull requestu s privilegovaným `pull_request_target`
  tokenom.
- Nahrávajte užitočné diagnostické údaje o zlyhaní bez poverení či podrobností o súkromnom nastavení
  . Preskočené alebo blokované prostredie nie je úspešne otestované prostredie.
- Pri oprave správania pridajte priamo súvisiace regresné testy. Uveďte
  skutočne testovanú revíziu, prostredie a výsledok príkazu.

### Kontroly kvality kódu

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Pokyny pre štýl kódu

### Python (Poznámkové bloky Jupyter)

- Pri kóde Pythonu dodržiavajte pokyny pre štýl PEP 8
- Používajte zrozumiteľné názvy premenných, ktoré vysvetľujú analyzované dáta
- Pred bunky s kódom zaraďte bunky Markdownu s vysvetlením
- Zamerajte každú bunku s kódom na jediný koncept alebo operáciu
- Na manipuláciu s dátami používajte pandas a na vizualizáciu matplotlib
- Bežná šablóna importov:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Dodržiavajte existujúce vzory komponentov Vue.js 3 a osvedčené postupy
- Konfigurácia ESLint v `quiz-app/eslint.config.js`
- Používajte jednosúborové komponenty Vue (súbory .vue)
- Zachovajte architektúru založenú na komponentoch
- Pred odovzdaním zmien spustite `npm run lint` .

### Dokumentácia v Markdown

- Používajte jasnú hierarchiu nadpisov (# ## ### atď.)
- Bloky kódu označujte identifikátormi jazykov
- Obrázkom pridávajte alternatívny text
- Odkazujte na súvisiace lekcie a zdroje
- Zachovávajte primeranú dĺžku riadkov, aby sa text dobre čítal
- Definujte nové technické pojmy, vysvetlite význam príkladu a prepojte ho
  s predchádzajúcim konceptom. Uprednostňujte jasný a povzbudivý jazyk pred sľubmi
  zaručenej presnosti alebo výsledkov.
- V nových učebných príručkách uveďte sekcie pred zoznamami alebo kódom. Príklady kódu postupne rozvíjajte
  od jednoduchého základu cez pridanie jednej myšlienky až po opakovane použiteľnú
  operáciu; vysvetlite výstup aj pravdepodobné chyby.
- Zachovajte užitočné kotvy nadpisov. Jasne označte pseudokód a historický materiál
  a zarovnajte riadky tabuliek podľa definícií stĺpcov.
- Aktualizujte `study_guide.md` a `CHANGELOG.md` ak zmena ovplyvní študentskú
  cestu alebo podporované vzdelávacie prostredie.

### Usporiadanie súborov

- Obsah lekcií v očíslovaných priečinkoch (01-defining-data-science atď.)
- Riešenia v určených `solution/` podpriečinkoch
- Preklady kopírujú anglickú štruktúru v `translations/` priečinku
- Dátové súbory uchovávajte v `data/` alebo v priečinkoch konkrétnych lekcií

## Zostavovanie a nasadenie

### Nasadenie kvízovej aplikácie

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Nasadenie Azure Static Web Apps

Aplikáciu quiz-app možno nasadiť do Azure Static Web Apps:

1. Vytvorte prostriedok Azure Static Web App
2. Pripojte ho k repozitáru GitHub
3. Nakonfigurujte nastavenia zostavenia:
   - umiestnenie aplikácie: `quiz-app`
   - umiestnenie výstupu: `dist`
4. Samostatne nakonfigurujte pracovný postup hosťovania a overte nasadený hlboký odkaz

Pracovné postupy overovania samy osebe nekonfigurujú produkčné hosťovanie.
Použite `public/staticwebapp.config.json`; zastarané `routes.json` nie je podporovanou
konfiguráciou. Existujúci sledovaný súbor `quiz-app/dist` je zámernou
výnimkou z pravidla pre generovaný výstup: vytvorte ho znova z konečných zdrojových zmien,
nikdy nekopírujte zostavený súbor s hashom z inej vetvy.

### Webová stránka dokumentácie

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Tento repozitár neobsahuje konfiguráciu vývojového kontajnera
- Postupujte podľa pokynov `INSTALLATION.md` v dostupnom prostredí Codespaces
- Otvorte repozitár v Codespace cez používateľské rozhranie GitHubu
- Výslovne nainštalujte pripnuté závislosti Pythonu a JavaScriptu

## Pokyny pre pull requesty

### Pred odoslaním

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Formát názvu PR

- Používajte jasné a výstižné názvy
- Formát: `[Component] Brief description`
- Príklady:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Povinné kontroly

- Uistite sa, že všetok kód beží bez chýb
- Overte spustenie referenčných poznámkových blokov a deklarovaných buniek na nastavenie cvičení;
  zachovajte zámerné cvičenia a úzko vymedzené výnimky na výučbové účely
- Potvrďte úspešné zostavenie aplikácií Vue.js
- Skontrolujte funkčnosť odkazov v dokumentácii
- Ak ste upravili kvízovú aplikáciu, otestujte ju
- Overte, že nesúvisiace/vygenerované preklady zostali nezmenené
- Samostatne skontrolujte príslušné kontroly pre R, databázy, tabuľky, prehliadač a cloud;
  zdokumentujte nedostupné kontroly namiesto tvrdenia, že úspešné lokálne spustenie
  dokazuje funkčnosť celého kurzu

### Pokyny na prispievanie

- Dodržiavajte existujúci štýl a vzory kódu
- Pri zložitej logike pridávajte vysvetľujúce komentáre
- Aktualizujte príslušnú dokumentáciu
- Ak je to vhodné, otestujte zmeny naprieč rôznymi modulmi lekcií
- Prečítajte si súbor CONTRIBUTING.md

## Ďalšie poznámky

### Bežne používané knižnice

- **pandas**: Manipulácia s dátami a ich analýza
- **numpy**: Numerické výpočty
- **matplotlib**: Vizualizácia a vykresľovanie údajov
- **seaborn**: Štatistická vizualizácia údajov (niektorých lekciách)
- **scikit-learn**: Strojové učenie (pokročilých lekciách)

### Práca so súbormi údajov

- Súbory údajov sa nachádzajú v priečinku `data/` alebo v adresároch konkrétnych lekcií
- Väčšina notebookov očakáva súbory údajov v relatívnych cestách
- Primárnym formátom údajov sú súbory CSV
- Niektoré lekcie používajú JSON v príkladoch s nerelačnými údajmi

### Podpora viacerých jazykov

- Preklady do viac ako 40 jazykov s pokynmi pre Co-op Translator v repozitári
- Súbor YAML nástroja Co-op Translator je šablóna/referenčný súbor v
  `.github/PULL_REQUEST_TEMPLATE/`; z tohto adresára sa nespúšťa
- Preklady sa nachádzajú v priečinku `translations/` s kódmi jazykov
- Preklady kvízov sa nachádzajú v priečinku `quiz-app/src/assets/translations/`

### Možnosti vývojového prostredia

1. **Lokálny vývoj**: Nainštalujte si lokálne Python, Jupyter a Node.js
2. **GitHub Codespaces**: Vývoj v prehliadači s výslovne uvedeným nastavením kurzu
3. **Vlastné kontajnery**: Prostredia spravované prispievateľmi; konfigurácia Dev Container sa neposkytuje
4. **Iné hostiteľské platformy pre notebooky**: Voliteľné prostredia, ktoré si vyžadujú vlastné kontroly závislostí a spúšťania

### Pokyny k obsahu lekcií

- Každá lekcia je samostatná, no nadväzuje na predchádzajúce koncepty
- Kvízy pred lekciou preverujú predchádzajúce znalosti
- Kvízy po lekcii upevňujú poznatky
- Zadania poskytujú praktické precvičenie
- Sketchnotes poskytujú vizuálne súhrny

### Riešenie bežných problémov

**Problémy s jadrom Jupyter:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Zlyhania inštalácie npm:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Chyby importu v notebookoch:**

- Overte, či sú nainštalované všetky požadované knižnice
- V lokálnom profile kurzu používajte Python 3.12 alebo 3.13; Azure ML má samostatný profil závislostí
- Skontrolujte, či je aktivované virtuálne prostredie

**Docsify sa nenačítava:**

- Skontrolujte, či server spúšťate z koreňového adresára repozitára
- Skontrolujte, či `index.html` existuje
- Skontrolujte, či máte správny prístup k sieti (port 3000)

### Aspekty výkonu

- Načítanie veľkých súborov údajov v notebookoch môže chvíľu trvať
- Vykresľovanie vizualizácií môže byť pri zložitých grafoch pomalé
- Vývojový server Vue.js umožňuje rýchle úpravy vďaka automatickému opätovnému načítaniu
- Produkčné zostavy sú optimalizované a minimalizované

### Bezpečnostné poznámky

- Do repozitára sa nesmú ukladať citlivé údaje ani prihlasovacie údaje
- Uprednostňujte zdokumentovaný spôsob overovania Azure bez kľúča. Nevkladajte
  identity účtov, prihlasovacie údaje, súkromné zdroje balíkov ani pripojovacie
  reťazce do príkladov, snímok obrazovky, výstupov notebookov ani verejných správ.
- Lekcie súvisiace s Azure môžu vyžadovať prihlasovacie údaje k účtu Azure
- Udržiavajte závislosti aktualizované, aby ste získali bezpečnostné opravy

## Prispievanie k prekladom

- Dodržiavajte proces prekladu určený správcami; pri aktualizácii iba anglického obsahu neaktivujte ani nemeňte
  automatizáciu prekladov
- Ručné opravy na zvýšenie presnosti prekladov sú vítané
- Dodržiavajte existujúcu štruktúru priečinkov prekladov
- Aktualizujte odkazy na kvízy tak, aby obsahovali parameter jazyka: `?loc=fr`
- Otestujte správne vykresľovanie preložených lekcií

## Súvisiace zdroje

- Hlavné učebné osnovy: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Študentské centrum: https://learn.microsoft.com/training/student-hub/
- Samostatný kanál na Discorde: https://aka.ms/foundry/discord
- Ďalšie učebné osnovy Microsoftu: ML pre začiatočníkov, AI pre začiatočníkov, Tvorba webu pre začiatočníkov

## Údržba projektu

- Pravidelné aktualizácie na zachovanie aktuálnosti obsahu
- Príspevky komunity sú vítané
- Problémy sa evidujú na GitHube
- Požiadavky na stiahnutie zmien kontrolujú správcovia učebných osnov
- Mesačné kontroly a aktualizácie obsahu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->