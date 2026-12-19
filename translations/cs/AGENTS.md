# AGENTS.md

## Přehled projektu

Data Science for Beginners je komplexní učební plán na 10 týdnů a 20 lekcí, který vytvořili Microsoft Azure Cloud Advocates. Repozitář je vzdělávacím zdrojem, který prostřednictvím projektových lekcí učí základní koncepty datové vědy, včetně notebooků Jupyter, interaktivních kvízů a praktických úkolů.

Použijte [study_guide.md](study_guide.md) pro vzdělávací cestu studujících,
[INSTALLATION.md](INSTALLATION.md) pro podporovaná prostředí,
[VALIDATION.md](VALIDATION.md) pro akceptační kontroly a
[CHANGELOG.md](CHANGELOG.md) pro historii aktualizací anglické verze.

**Klíčové technologie:**

- **Notebooky Jupyter**: Hlavní výukové médium využívající Python 3
- **Knihovny Pythonu**: pandas, numpy, matplotlib pro analýzu a vizualizaci dat
- **Vue.js 3 a Vite**: Kvízová aplikace (složka quiz-app)
- **Docsify**: Místní hostování dokumentace; prostředky CDN stále vyžadují přístup k síti
- **Node.js/npm**: Správa balíčků pro komponenty JavaScriptu
- **Markdown**: Veškerý obsah lekcí a dokumentace
- **R a SQL**: Samostatné příklady v R a cvičení s relačními daty v místním prostředí
- **Azure Machine Learning SDK v2**: Klasické strojové učení s tabulkovými daty; je vyžadováno samostatné prostředí Pythonu a ověření v živé službě

**Architektura:**

- Vzdělávací repozitář s více jazyky a rozsáhlými překlady
- Strukturováno do modulů lekcí (od 1-Introduction po 6-Data-Science-In-Wild)
- Každá lekce obsahuje soubor README, notebooky, úkoly a kvízy
- Samostatná kvízová aplikace Vue.js pro testy/před lekcí a po ní
- GitHub Codespaces lze použít po provedení zdokumentovaného nastavení; konfigurace Dev Container není součástí repozitáře

## Rozsah a bezpečnost

Při práci na anglických učebních materiálech upravujte zdrojové soubory, nikoli vygenerované
překlady. `scripts/english-manifest.json` definuje inventář zdrojových souborů.
Zahrnuje `quiz-app/src/assets/translations/en` jako výslovnou výjimku z
vyloučení překladových adresářů.

- Zachovávejte všechny ostatní překladové stromy, lokalizované notebooky a vygenerované
  bloky CO-OP TRANSLATOR v dokumentech v kořenovém adresáři.
- Zachovejte pořadí 20 lekcí, identifikátory kvízů a záměrné TODO pro studující.
  Neměňte cvičení na hotové řešení jen proto, aby test prošel.
- V lekcích 18–19 zachovejte klasické Azure Machine Learning. Související osnovy Foundry nebo
  generativní AI jsou volitelným rozšířením, nikoli náhradní platformou.
- Do commitů nezařazujte přihlašovací údaje, nastavení vázané na konkrétní účet, datové sady vytvořené testem,
  stažené modely ani výstupy spuštěných notebooků.
- Používejte pouze výslovně schválené prostředky Azure. Před živým testem zvolte účet,
  předplatné, oblast a vlastníka prostředku; kvůli úspěšnému průchodu neoslabujte
  ověřování, zásady ani nastavení sdílených prostředků.

## Příkazy pro nastavení

### Nastavení repozitáře

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Nastavení prostředí Pythonu

Místní výukový profil podporuje Python 3.12 a 3.13. CI navíc kontroluje
přesnou základní verzi CPython 3.13.5; jde o starší cíl pro reprodukovatelnost, nikoli
o doporučení vyhýbat se novějším bezpečnostním opravám. Nemíchejte místní profil a profil závislostí
ML v Azure.

V PowerShellu lze prostředí používat bez změny zásad aktivace:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

V jiných shellech postupujte podle pokynů k aktivaci v `INSTALLATION.md`.
Následující příkazy předpokládají, že je zamýšlené prostředí aktivní; jinak použijte úplnou cestu k jeho
interpretru. Považujte `requirements.in` za specifikaci přímých závislostí a
za `requirements.txt` vyřešený profil. Změny závislostí testujte, místo abyste připnuté verze nahrazovali neomezenými
instalacemi balíčků. `latest` instalacemi.

### Nastavení kvízové aplikace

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

Použijte verzi Node.js, která splňuje pole `engines` . Vývojová
adresa URL Vite je obvykle `http://localhost:5173`; pokud je port obsazený, použijte adresu vypsanou
serverem.

### Server dokumentace Docsify

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Nastavení vizualizačních projektů

U vizualizačních projektů, jako je meaningful-visualizations (lekce 13):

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

Lekce 13 záměrně používá pro stávající grafovou komponentu režim kompatibility Vue. Zachovávejte
a `vue` odpovídající verze a po změnách závislostí nebo komponent spusťte testy `@vue/compat` chování grafu.
testy.

## Vývojový postup

### Práce s notebooky Jupyter

1. Spusťte Jupyter v kořenovém adresáři repozitáře: `jupyter notebook`
2. Přejděte do požadované složky lekce
3. Otevřete `.ipynb` soubory a pracujte na cvičeních
4. Dodržujte deklarovaný pracovní adresář notebooku a cesty k podpůrným datům
5. Většina notebooků používá pandas, numpy a matplotlib – ověřte, že jsou nainstalované

### Struktura lekcí

Každá lekce obvykle obsahuje:

- `README.md` - Hlavní obsah lekce s teorií a příklady
- `notebook.ipynb` - Praktická cvičení v notebooku Jupyter
- `assignment.ipynb` nebo `assignment.md` - Praktické úkoly
- `solution/` složka – notebooky a kód s řešeními
- `images/` složka – podpůrné vizuální materiály

### Vývoj kvízové aplikace

- Aplikace Vue.js 3 s funkcí hot-reload nástroje Vite během vývoje
- Kvízy uložené v `quiz-app/src/assets/translations/`
- Každý jazyk má vlastní překladovou složku (en, fr, es atd.)
- Číslování kvízů začíná od 0 a pokračuje do 39 (celkem 40 kvízů)

### Přidávání překladů

- Překlady patří do složky `translations/` v kořenovém adresáři repozitáře
- Struktura každého jazyka kompletně zrcadlí strukturu anglických lekcí
- Konfigurace Co-op Translator uložená v repozitáři se nachází v
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, nejde o aktivní pracovní postup.
  Než začnete znovu generovat obsah, ověřte si postup překladů u správců projektu.
- Změny překladů jsou samostatným úkolem: přečtěte si soubor daného jazyka `AGENTS.md`
  a zachovejte vygenerovanou strukturu. Nezařazujte je do aktualizace určené pouze pro angličtinu
  .

## Pokyny k testování

### Testování kvízové aplikace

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

### Testování notebooků

- Spusťte `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` z kořenového adresáře repozitáře; výstupní adresář musí být mimo pracovní kopii
- Udržujte aktuální inventář anglických prostředků v souboru `scripts/python-assets.json` aktuální
- Zachovejte záměrná TODO pro studující a úzce vymezené výukové výjimky
- Ověřte, že jsou datové soubory dostupné a výstupy se generují správně
- Zkontrolujte, zda se vizualizace vykreslují správně
- Spusťte `python -m unittest discover -s scripts -p "test_*.py"` pro úvodní příklady a kontroly ochranných mechanismů spouštěče
- Cesty pro R, tabulky, prohlížeč a živé prostředí Azure ověřujte samostatně; viz `VALIDATION.md`
- Spouštěč místních notebooků označuje prostředky samostatných profilů jako blokované,
  místo aby spouštěl placené služby. Úspěch v běžném místním rozsahu neznamená
  úspěšné dokončení celého kurzu. Použijte `--require-all` pouze tehdy, když jsou k dispozici všechny požadované profily
  .

### Testování tabulek a databází

Spusťte regresní testy místních pomocných nástrojů pro databáze a tabulky z
kořenového adresáře repozitáře:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Druhý příkaz vyžaduje LibreOffice Calc a Poppler. Přepočítá
dočasné kopie sešitů a vykreslí grafy; chybějící nástroje jsou označeny jako blokované,
nikoli jako úspěšné. Anglický pracovní postup spouští tuto kontrolní fázi v jediném profilu Linuxu a
uchovává její důkazy. Prohlídka v uživatelském rozhraní Excelu je samostatnou kontrolou.

Ověřování Cosmos je volitelné a oddělené od místního profilu Pythonu. Pomocný nástroj
nevytváří účet Azure. Nejprve ověřte vybranou identitu a
vyhrazený testovací cíl, používejte přístup s minimálními oprávněními a výslovně určete
odpovědnost za úklid. Nespouštějte placené cloudové testy ani přihlašovací postupy portálu
v běžných úlohách pro žádosti o začlenění změn.

Offline úloha SDK nainstaluje a zkontroluje profily ML i Cosmos a poté
spustí jejich testy kontraktů a izolace bez ověřování. Živé poskytování ML
používá skórovací adaptér dané lekce ve vzdáleném prostředí s kontrolovanou verzí;
místní profil SDK není totožným prostředím pro poskytování. Před úklidem zaznamenejte skutečné platné a
chybně formátované odpovědi HTTP, nikoli pouze výjimky na straně klienta.

### Testování dokumentace

Z kořenového adresáře repozitáře:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Tyto kontroly používají anglický inventář, zachovávají vygenerované překladové bloky
a kontrolují místní cíle i kotvy. Kontroly Markdownu rovněž zahrnují kořenový soubor
`AGENTS.md`. Nedokazují dostupnost všech externích URL ani hostovaných služeb
. Po podstatných změnách rozvržení nebo obsahu zkontrolujte vykreslený dokument
určený studujícím.

Použijte `npm run test:browser` pro skutečný web/a průchod kvízem, nikoli jen prázdnou stránku
v prohlížeči. Lekce 13 má samostatné testy grafu v prohlížeči. V případě potřeby použijte
nebo `PUPPETEER_EXECUTABLE_PATH` k výběru nainstalovaného podporovaného prohlížeče.
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` pro výběr nainstalovaného podporovaného prohlížeče.
Ponechte sandbox zapnutý a zastavujte pouze procesy vytvořené testem.

### Automatizace žádostí o začlenění změn

`.github/workflows/english-curriculum-validation.yml` je hlavním pracovním postupem
akceptačních testů napříč běhovými prostředími. `.github/workflows/curriculum-build-validation.yml`
a `.github/workflows/codeql.yml` zajišťují doplňkové kontroly sestavení a/zabezpečení.
Kde je to praktické, rozšiřujte stávající úlohy místo duplikování nákladných kontrol.

- Běžné kontroly žádostí o začlenění změn musí být reprodukovatelné, neprivilegované a bez
  přihlašovacích údajů Azure či placeného zřizování prostředků.
- Připínejte akce třetích stran podle stávajících postupů repozitáře.
  Nespouštějte kód z žádosti o začlenění změn s privilegovaným `pull_request_target`
  tokenem.
- Nahrávejte užitečné diagnostické informace o selháních, ale bez přihlašovacích údajů a podrobností
  soukromého nastavení. Přeskočené nebo blokované běhové prostředí není úspěšným během.
- Při opravě chování přidejte přímo související regresní testy. Uveďte
  skutečně testovanou revizi, prostředí a výsledek příkazu.

### Kontroly kvality kódu

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Pokyny ke stylu kódu

### Python (Notebooky Jupyter)

- Dodržujte stylistická pravidla PEP 8 pro kód Pythonu
- Používejte jasné názvy proměnných, které vysvětlují analyzovaná data
- Před buňky s kódem vkládejte buňky Markdown s vysvětlením
- Zaměřte každou buňku s kódem na jediný koncept nebo operaci
- Pro manipulaci s daty používejte pandas a pro vizualizaci matplotlib
- Běžný vzor importů:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Dodržujte zavedené postupy a osvědčené zásady pro komponenty Vue.js 3
- Konfigurace ESLint v `quiz-app/eslint.config.js`
- Používejte jednosouborové komponenty Vue (soubory .vue)
- Zachovávejte architekturu založenou na komponentách
- Před odevzdáním změn spusťte `npm run lint` před odevzdáním změn

### Dokumentace v Markdownu

- Používejte přehlednou hierarchii nadpisů (# ## ### atd.)
- U kódových bloků uvádějte specifikaci jazyka
- Doplňujte obrázky alternativním textem
- Odkazujte na související lekce a zdroje
- Udržujte délku řádků přiměřenou kvůli čitelnosti
- Definujte nové technické pojmy, vysvětlete význam příkladu a propojte jej
  s předchozím konceptem. Dávejte přednost srozumitelnému a povzbuzujícímu jazyku před sliby
  zaručené přesnosti nebo výsledků.
- V nových výukových průvodcích uveďte sekce ještě před seznamy či kódem. Rozvíjejte kódové
  příklady od jednoduchého základu přes jednu novou myšlenku až po opakovaně použitelnou
  operaci; vysvětlete výstup a pravděpodobné chyby.
- Zachovávejte užitečné kotvy nadpisů. Pseudokód a historický materiál jasně
  označujte a zarovnávejte řádky tabulek podle definic jejich sloupců.
- Aktualizujte `study_guide.md` a `CHANGELOG.md` v případě, že změna ovlivní cestu studujícího
  nebo podporovaný způsob výuky.

### Uspořádání souborů

- Obsah lekcí v očíslovaných složkách (jako 01-defining-data-science atd.)
- Řešení v samostatných `solution/` podsložkách
- Překlady zrcadlí anglickou strukturu ve složce `translations/` složka
- Datové soubory uchovávejte v `data/` nebo ve složkách konkrétních lekcí

## Sestavení a nasazení

### Nasazení kvízové aplikace

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Nasazení Azure Static Web Apps

Aplikaci quiz-app lze nasadit do Azure Static Web Apps:

1. Vytvořte prostředek Azure Static Web App
2. Připojte repozitář GitHub
3. Nakonfigurujte nastavení sestavení:
   - Umístění aplikace: `quiz-app`
   - Umístění výstupu: `dist`
4. Samostatně nakonfigurujte pracovní postup hostování a ověřte nasazený přímý odkaz

Ověřovací pracovní postupy samy o sobě nenastavují produkční hostování.
Použijte `public/staticwebapp.config.json`; zastaralé `routes.json` není
podporovanou konfigurací. Stávající soubor sledovaný v repozitáři `quiz-app/dist` je záměrnou
výjimkou z pravidla pro generované výstupy: znovu jej sestavte z konečných změn zdroje,
nikdy nekopírujte soubor s hashovaným názvem z jiné větve.

### Web dokumentace

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Tento repozitář neobsahuje konfiguraci dev containeru
- Řiďte se pokyny v `INSTALLATION.md` v dostupném prostředí Codespaces
- Otevřete repozitář v Codespace prostřednictvím uživatelského rozhraní GitHubu
- Výslovně nainstalujte připnuté závislosti Pythonu a JavaScriptu

## Pokyny k žádostem o začlenění změn

### Před odesláním

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Formát názvu žádosti o začlenění změn

- Používejte jasné a výstižné názvy
- Formát: `[Component] Brief description`
- Příklady:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Požadované kontroly

- Ověřte, že veškerý kód běží bez chyb
- Ověřte, že referenční notebooky a deklarované buňky pro nastavení cvičení lze spustit;
  zachovejte záměrná cvičení a úzce vymezené výukové výjimky
- Potvrďte, že se aplikace Vue.js úspěšně sestaví
- Zkontrolujte funkčnost odkazů v dokumentaci
- Pokud jste upravili kvízovou aplikaci, otestujte ji
- Ověřte, že nesouvisející/vygenerované překlady zůstaly beze změny
- Samostatně zkontrolujte příslušné brány pro R, databáze, tabulky, prohlížeč a cloud;
  nedostupné kontroly zdokumentujte a netvrďte, že úspěšný místní běh
  dokazuje funkčnost celého kurzu

### Pokyny pro přispěvatele

- Dodržujte zavedený styl kódu a používané vzory
- U složité logiky doplňujte vysvětlující komentáře
- Aktualizujte příslušnou dokumentaci
- Je-li to vhodné, otestujte změny napříč různými moduly lekcí
- Projděte si soubor CONTRIBUTING.md

## Další poznámky

### Běžně používané knihovny

- **pandas**: Manipulace s daty a jejich analýza
- **numpy**: Numerické výpočty
- **matplotlib**: Vizualizace a vykreslování dat
- **seaborn**: Statistická vizualizace dat (některých lekcí)
- **scikit-learn**: Strojové učení (pokročilých lekcí)

### Práce s datovými soubory

- Datové soubory umístěné ve složce `data/` nebo v adresářích konkrétních lekcí
- Většina notebooků očekává datové soubory v relativních cestách
- Primárním formátem dat jsou soubory CSV
- Některé lekce používají JSON v příkladech nerelačních dat

### Vícejazyčná podpora

- Překlady do více než 40 jazyků s pokyny pro Co-op Translator v repozitáři
- Soubor YAML nástroje Co-op Translator je šablona/odkaz v
  `.github/PULL_REQUEST_TEMPLATE/`; z tohoto adresáře se nespouští
- Překlady ve složce `translations/` s jazykovými kódy
- Překlady kvízů ve složce `quiz-app/src/assets/translations/`

### Možnosti vývojového prostředí

1. **Lokální vývoj**: Nainstalujte si místně Python, Jupyter a Node.js
2. **GitHub Codespaces**: Vývoj v prohlížeči s výslovně určeným nastavením kurzu
3. **Vlastní kontejnery**: Prostředí spravovaná přispěvateli; konfigurace Dev Container není k dispozici
4. **Jiná prostředí pro notebooky**: Volitelná prostředí, která vyžadují vlastní kontroly závislostí a spouštění

### Pokyny k obsahu lekcí

- Každá lekce je samostatná, ale navazuje na předchozí koncepty
- Kvízy před lekcí ověřují předchozí znalosti
- Kvízy po lekci upevňují naučené poznatky
- Úkoly nabízejí praktické procvičení
- Vizuální poznámky poskytují přehledné shrnutí

### Řešení běžných problémů

**Problémy s jádrem Jupyter:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Chyby při instalaci npm:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Chyby při importu v noteboocích:**

- Ověřte, že jsou nainstalovány všechny požadované knihovny
- Pro místní profil kurzu použijte Python 3.12 nebo 3.13; Azure ML má samostatný profil závislostí
- Zkontrolujte, zda je aktivováno virtuální prostředí

**Docsify se nenačítá:**

- Ověřte, že server spouštíte z kořenového adresáře repozitáře
- Zkontrolujte, zda `index.html` existuje
- Zajistěte správný přístup k síti (port 3000)

### Důležité informace o výkonu

- Načítání velkých datových sad v noteboocích může nějakou dobu trvat
- Vykreslování složitých grafů může být pomalé
- Vývojový server Vue.js umožňuje rychlou iteraci díky automatickému opětovnému načítání
- Produkční sestavení jsou optimalizovaná a minifikovaná

### Bezpečnostní poznámky

- Do repozitáře se nesmějí ukládat citlivá data ani přihlašovací údaje
- Upřednostňujte zdokumentovaný způsob ověřování Azure bez klíčů. Neuvádějte
  identity účtů, přihlašovací údaje, soukromé zdroje balíčků ani připojovací
  řetězce v příkladech, snímcích obrazovky, výstupech notebooků ani veřejných zprávách.
- Lekce související s Azure mohou vyžadovat přihlašovací údaje k účtu Azure
- Kvůli bezpečnostním opravám udržujte závislosti aktuální

## Přispívání k překladům

- Řiďte se procesem překladu stanoveným správci; při aktualizaci pouze anglického obsahu
  nespouštějte ani neměňte automatizaci překladů
- Ruční opravy za účelem zpřesnění překladu jsou vítány
- Dodržujte stávající strukturu složek překladů
- Upravte odkazy na kvízy tak, aby obsahovaly parametr jazyka: `?loc=fr`
- Otestujte správné zobrazení přeložených lekcí

## Související zdroje

- Hlavní učební plán: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Studentské centrum: https://learn.microsoft.com/training/student-hub/
- Vyhrazený kanál na Discordu: https://aka.ms/foundry/discord
- Další vzdělávací programy Microsoftu: ML pro začátečníky, AI pro začátečníky, Webový vývoj pro začátečníky

## Údržba projektu

- Pravidelné aktualizace zajišťují aktuálnost obsahu
- Příspěvky komunity jsou vítány
- Problémy se evidují na GitHubu
- Žádosti o začlenění změn kontrolují správci učebního plánu
- Měsíční kontroly a aktualizace obsahu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->