# AGENTS.md

## Projekto apžvalga

„Data Science for Beginners“ – išsami 10 savaičių, 20 pamokų mokymo programa, kurią parengė „Microsoft Azure Cloud Advocates“. Ši saugykla yra mokymosi išteklius, kuriame projektinėse pamokose dėstomos pagrindinės duomenų mokslo sąvokos, pateikiami „Jupyter“ bloknotai, interaktyvios viktorinos ir praktinės užduotys.

Naudokite [study_guide.md](study_guide.md) besimokančiojo mokymosi keliui,
[INSTALLATION.md](INSTALLATION.md) palaikomoms aplinkoms,
[VALIDATION.md](VALIDATION.md) priėmimo patikroms, o
[CHANGELOG.md](CHANGELOG.md) angliškos versijos atnaujinimų istorijai.

**Pagrindinės technologijos:**

- **„Jupyter“ bloknotai**: Pagrindinė mokymosi priemonė, naudojanti Python 3
- **Python bibliotekos**: pandas, numpy, matplotlib duomenų analizei ir vizualizavimui
- **Vue.js 3 ir Vite**: Viktorinų programa (quiz-app aplankas)
- **Docsify**: Dokumentacijos vietinė priegloba; CDN ištekliams vis tiek reikia tinklo prieigos
- **Node.js/npm**: „JavaScript“ komponentų paketų valdymas
- **Markdown**: Visas pamokų turinys ir dokumentacija
- **R ir SQL**: Atskiri R pavyzdžiai ir vietinės reliacinių duomenų užduotys
- **Azure Machine Learning SDK v2**: Klasikinis mašininis mokymasis su lenteliniais duomenimis; reikalinga atskira Python aplinka ir tiesioginės paslaugos patikra

**Architektūra:**

- Daugiakalbė mokomoji saugykla su išsamiais vertimais
- Suskirstyta į pamokų modulius (nuo 1-Introduction iki 6-Data-Science-In-Wild)
- Kiekvienoje pamokoje yra README, bloknotai, užduotys ir viktorinos
- Atskira Vue.js viktorinų programa, skirta įvertinti prieš pamoką/ir po pamokos
- „GitHub Codespaces“ galima naudoti atlikus dokumentuotą sąranką; saugykloje nėra Dev Container konfigūracijos

## Taikymo sritis ir sauga

Dirbdami su angliška mokymo programa, keiskite autorinius šaltinius, o ne sugeneruotus
vertimus. `scripts/english-manifest.json` apibrėžia šaltinių sąrašą.
Jame įtraukta `quiz-app/src/assets/translations/en` kaip aiški išimtis iš
vertimų katalogų išimties.

- Išsaugokite visus kitus vertimų katalogus, lokalizuotus bloknotus ir sugeneruotus
  CO-OP TRANSLATOR blokus šakniniuose dokumentuose.
- Išlaikykite 20 pamokų tvarką, viktorinų identifikatorius ir tyčia paliktas besimokančiųjų TODO užduotis.
  Neužbaikite pratimo sprendimo vien tam, kad testas būtų sėkmingas.
- Klasikinį Azure Machine Learning palikite 18–19 pamokose. Susijusios Foundry ar
  generatyvinio DI mokymo programos yra pasirenkami papildymai, o ne pakaitinės platformos.
- Į pateikimus neįtraukite kredencialų, nuo paskyros priklausančių sąrankos duomenų, testo sugeneruotų duomenų rinkinių,
  modelių atsisiuntimų ir įvykdytų bloknotų išvesties.
- Naudokite tik aiškiai leidžiamus Azure išteklius. Prieš tiesioginį testą pasirinkite paskyrą,
  prenumeratą, regioną ir išteklių savininką; nešvelninkite autentifikavimo, strategijų ar bendrinamų išteklių parametrų, kad testas pavyktų.
  nešvelninkite autentifikavimo, strategijų ar bendrinamų išteklių parametrų, kad testas pavyktų.

## Sąrankos komandos

### Saugyklos sąranka

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Python aplinkos sąranka

Vietinis mokymo profilis palaiko Python 3.12 ir 3.13. CI taip pat tikrina
tikslią CPython 3.13.5 bazinę versiją; tai senesnis atkuriamumo tikslas, o ne
rekomendacija vengti vėlesnių saugos pataisų. Nemaišykite vietinio ir Azure
ML priklausomybių profilių.

PowerShell aplinkoje galima naudoti aplinką nekeičiant aktyvinimo strategijos:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Kitų apvalkalų atveju vadovaukitės aktyvinimo instrukcijomis, pateiktomis `INSTALLATION.md`.
Toliau pateiktose komandose daroma prielaida, kad norima aplinka yra aktyvi; kitu atveju naudokite jos
pilną interpretatoriaus kelią. Laikykite `requirements.in` tiesioginių priklausomybių
specifikacija, o `requirements.txt` išspręstu profiliu. Priklausomybių
pakeitimus išbandykite, užuot pakeitę fiksuotas versijas neribotais `latest` diegimais.

### Viktorinų programos sąranka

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

Naudokite Node.js leidimą, atitinkantį projekto `engines` lauko reikalavimus. Vite
kūrimo URL paprastai yra `http://localhost:5173`; jei prievadas užimtas, naudokite serverio parodytą adresą
.

### Docsify dokumentacijos serveris

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Vizualizavimo projektų sąranka

Vizualizavimo projektams, pavyzdžiui, meaningful-visualizations (13 pamokai):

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

13 pamokoje esamam grafiko komponentui sąmoningai naudojama Vue suderinamumo versija.
Palikite `vue` ir `@vue/compat` versijas suderintas ir atlikę priklausomybių ar komponentų pakeitimus išbandykite grafiko veikimą
.

## Kūrimo eiga

### Darbas su „Jupyter“ bloknotais

1. Paleiskite Jupyter saugyklos šakniniame kataloge: `jupyter notebook`
2. Eikite į norimos pamokos aplanką
3. Atidarykite `.ipynb` failus, kad atliktumėte pratimus
4. Vadovaukitės bloknote nurodytu darbiniu katalogu ir pagalbinių duomenų failų keliais
5. Daugumoje bloknotų naudojami pandas, numpy ir matplotlib – įsitikinkite, kad jie įdiegti

### Pamokų struktūra

Kiekvienoje pamokoje paprastai yra:

- `README.md` - Pagrindinis pamokos turinys su teorija ir pavyzdžiais
- `notebook.ipynb` - Praktinės „Jupyter“ bloknotų užduotys
- `assignment.ipynb` arba `assignment.md` - Praktinės užduotys
- `solution/` aplankas – sprendimų bloknotai ir kodas
- `images/` aplankas – pagalbinė vaizdinė medžiaga

### Viktorinų programos kūrimas

- Vue.js 3 programa su Vite tiesioginiu perkrovimu kūrimo metu
- Viktorinos saugomos aplanke `quiz-app/src/assets/translations/`
- Kiekviena kalba turi savo vertimų aplanką (en, fr, es ir kt.)
- Viktorinų numeracija prasideda nuo 0 ir tęsiasi iki 39 (Iš viso 40 viktorinų)

### Vertimų pridėjimas

- Vertimai pateikiami saugyklos šakniniame kataloge esančiame `translations/` aplanke
- Kiekvienos kalbos pamokų struktūra visiškai atitinka angliškąją
- Saugykloje esanti Co-op Translator konfigūracija yra aplanke
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, o ne aktyvioje darbo eigoje.
  Prieš iš naujo generuodami turinį, išsiaiškinkite, kokio vertimo proceso laikosi prižiūrėtojai.
- Vertimų pakeitimai yra atskira užduotis: perskaitykite tos kalbos `AGENTS.md`
  ir išsaugokite sugeneruotą struktūrą. Neįtraukite jų į vien angliškos versijos
  atnaujinimą.

## Testavimo instrukcijos

### Viktorinų programos testavimas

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

### Bloknotų testavimas

- Paleiskite `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` iš saugyklos šakninio katalogo; išvesties katalogas turi būti už saugyklos ribų
- Angliškų išteklių sąrašą laikykite `scripts/python-assets.json` atnaujintą
- Išsaugokite tyčia paliktas besimokančiųjų TODO užduotis ir tiksliai apibrėžtas mokomąsias išimtis
- Patikrinkite, ar duomenų failai pasiekiami ir išvestis generuojama tinkamai
- Patikrinkite, ar vizualizacijos atvaizduojamos tinkamai
- Paleiskite `python -m unittest discover -s scripts -p "test_*.py"` įvadiniams pavyzdžiams ir vykdymo programos apsaugos priemonėms patikrinti
- R, skaičiuoklių, naršyklės ir tiesioginius Azure procesus tikrinkite atskirai; žr. `VALIDATION.md`
- Vietinė bloknotų vykdymo programa praneša, kad atskiro profilio ištekliai yra užblokuoti, o ne
  vykdo mokamas paslaugas. Įprasta vietinės apimties sėkmė nereiškia, kad išlaikytas visas kursas. Naudokite
  tik tada, kai pasiekiami visi reikalingi profiliai. `--require-all` pasiekiami.
  pasiekiami.

### Skaičiuoklių ir duomenų bazių testavimas

Paleiskite vietinių duomenų bazės ir skaičiuoklių pagalbinių priemonių regresinius testus iš saugyklos
šakninio katalogo:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Antrajai komandai reikia LibreOffice Calc ir Poppler. Ji perskaičiuoja
laikinąsias darbaknygių kopijas ir atvaizduoja diagramas; trūkstant variklių, testas blokuojamas,
o ne laikomas išlaikytu. Angliškos darbo eigos etapo testai vykdomi viename „Linux“ profilyje ir
išsaugo jų įrodymus. „Excel“ naudotojo sąsajos peržiūra yra atskira patikra.

Cosmos patikra yra pasirenkama ir atskirta nuo vietinio Python profilio. Pagalbinė priemonė
nesukuria Azure paskyros. Pirmiausia patikrinkite pasirinktą tapatybę ir
specialų testavimo tikslą, naudokite mažiausios apimties prieigą ir aiškiai
paskirkite atsakingą asmenį už išteklių išvalymą. Nevykdykite mokamų debesijos testų ar prisijungimo prie portalo procesų
įprastose „pull request“ užduotyse.

Neprisijungus veikianti SDK užduotis įdiegia ir patikrina ML bei Cosmos profilius, tada
vykdo jų kontraktų ir izoliavimo testus be autentifikavimo. Tiesioginiam ML modelio pateikimui
naudojamas pamokos vertinimo adapteris peržiūrėtoje, versijuotoje nuotolinėje aplinkoje;
vietinis SDK profilis nėra ši modelio pateikimo vykdymo aplinka. Prieš valydami išteklius, užfiksuokite tikruosius tinkamus ir
netaisyklingus HTTP atsakymus, o ne vien kliento išimtis.

### Dokumentacijos testavimas

Saugyklos šakniniame kataloge:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Šios patikros naudoja anglišką išteklių sąrašą, išsaugo sugeneruotus vertimų blokus
ir tikrina vietinius tikslus bei inkarus. Markdown patikros taip pat apima šakninį
`AGENTS.md`. Jos neįrodo, kad pasiekiamas kiekvienas išorinis URL ar prieglobos paslauga.
Po reikšmingų išdėstymo ar turinio pakeitimų peržiūrėkite atvaizduotą besimokančiajam skirtą
dokumentą.

Naudokite `npm run test:browser` tikrajai svetainės/viktorinų eigai, o ne vien tuščiam
naršyklės puslapiui. 13 pamokoje grafiko naršyklės testai yra atskiri. Jei tinka,
naudokite `PUPPETEER_EXECUTABLE_PATH` arba
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` pasirinkti įdiegtą palaikomą naršyklę.
Palikite jos smėliadėžę įjungtą ir sustabdykite tik testo sukurtus procesus.

### „Pull request“ automatizavimas

`.github/workflows/english-curriculum-validation.yml` yra pagrindinė
kelių vykdymo aplinkų priėmimo darbo eiga. `.github/workflows/curriculum-build-validation.yml`
ir `.github/workflows/codeql.yml` papildomai atlieka kūrimo bei/saugos patikras.
Kai įmanoma, išplėskite esamas užduotis, užuot dubliavę daug išteklių reikalaujančias patikras.

- Įprastas „pull request“ patikras laikykite atkuriamas, vykdomas be privilegijų ir be
  Azure kredencialų ar mokamų išteklių parengimo.
- Trečiųjų šalių veiksmus fiksuokite pagal esamą saugyklos praktiką.
  Nevykdykite „pull request“ kodo naudodami privilegijuotą `pull_request_target`
  prieigos raktą.
- Pateikite naudingą nesėkmės diagnostiką, neatskleisdami kredencialų ar privačios sąrankos
  detalių. Praleista arba užblokuota vykdymo aplinka nėra sėkmingai patikrinta aplinka.
- Taisydami veikimą pridėkite tiesiogiai susijusius regresinius testus. Nurodykite
  faktiškai išbandytą reviziją, aplinką ir komandos rezultatą.

### Kodo kokybės patikros

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Kodo stiliaus gairės

### Python („Jupyter“ bloknotai)

- Laikykitės Python kodo PEP 8 stiliaus gairių
- Naudokite aiškius kintamųjų pavadinimus, paaiškinančius analizuojamus duomenis
- Prieš kodo langelius įterpkite aiškinamuosius Markdown langelius
- Kodo langeliuose nagrinėkite vieną sąvoką ar operaciją
- Duomenims apdoroti naudokite pandas, vizualizavimui – matplotlib
- Įprastas importavimo šablonas:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Laikykitės esamų Vue.js 3 komponentų šablonų ir geriausios praktikos
- ESLint konfigūracija aplanke `quiz-app/eslint.config.js`
- Naudokite Vue vieno failo komponentus (.vue failus)
- Išlaikykite komponentais pagrįstą architektūrą
- Prieš pateikdami pakeitimus paleiskite `npm run lint` prieš pateikdami pakeitimus

### Markdown dokumentacija

- Naudokite aiškią antraščių hierarchiją (# ## ### ir t. t.)
- Įtraukite kodo blokus su kalbos žymomis
- Pridėkite vaizdų alternatyvųjį tekstą
- Pateikite nuorodas į susijusias pamokas ir išteklius
- Siekdami skaitomumo, išlaikykite tinkamą eilučių ilgį
- Apibrėžkite naujus techninius terminus, paaiškinkite pavyzdžio svarbą ir susiekite jį
  su ankstesne sąvoka. Rinkitės aiškią ir padrąsinančią kalbą, nežadėkite
  garantuoto tikslumo ar rezultatų.
- Naujuose mokymosi vadovuose pristatykite skirsnius prieš sąrašus ar kodą. Plėtokite kodo
  pavyzdžius nuo mažo pagrindo iki vienos papildomos idėjos, o tada – iki pakartotinai naudojamos
  operacijos; paaiškinkite išvestį ir tikėtinas klaidas.
- Išsaugokite naudingus antraščių inkarus. Aiškiai pažymėkite pseudokodą ir istorinius duomenis,
  o lentelių eilutes sulygiuokite su jų stulpelių apibrėžtimis.
- Atnaujinkite `study_guide.md` ir `CHANGELOG.md` kai pakeitimas turi įtakos besimokančiojo
  keliui arba palaikomai mokymosi patirčiai.

### Failų struktūra

- Pamokų turinys numeruotuose aplankuose (01-defining-data-science ir kt.)
- Sprendimai atskiruose `solution/` poaplankiuose
- Vertimų struktūra atitinka angliškąją, jie laikomi `translations/` aplanke
- Duomenų failus laikykite aplanke `data/` arba konkrečios pamokos aplankuose

## Kūrimas ir diegimas

### Viktorinų programos diegimas

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Diegimas į Azure Static Web Apps

quiz-app galima įdiegti į Azure Static Web Apps:

1. Sukurkite Azure Static Web App išteklių
2. Prijunkite „GitHub“ saugyklą
3. Sukonfigūruokite kūrimo parametrus:
   - Programos vieta: `quiz-app`
   - Išvesties vieta: `dist`
4. Atskirai sukonfigūruokite prieglobos darbo eigą ir patikrinkite įdiegtą tiesioginę nuorodą

Patikros darbo eigos pačios gamybinės prieglobos nesukonfigūruoja.
Naudokite `public/staticwebapp.config.json`; pasenusi `routes.json` nėra palaikoma
konfigūracija. Esamas sekamas `quiz-app/dist` yra sąmoninga
išimtis iš sugeneruotos išvesties taisyklės: atkurkite jį iš galutinių šaltinio pakeitimų,
niekada nekopijuokite maišos reikšmę turinčio paketo iš kitos šakos.

### Dokumentacijos svetainė

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### „GitHub Codespaces“

- Šioje saugykloje nėra kūrimo konteinerio konfigūracijos
- Vadovaukitės `INSTALLATION.md` prieinamoje Codespaces aplinkoje
- Atidarykite saugyklą Codespace aplinkoje naudodami „GitHub“ sąsają
- Aiškiai įdiekite fiksuotas Python ir JavaScript priklausomybes

## „Pull request“ gairės

### Prieš pateikdami

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### PR pavadinimo formatas

- Naudokite aiškius, aprašomuosius pavadinimus
- Formatas: `[Component] Brief description`
- Pavyzdžiai:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Privalomos patikros

- Įsitikinkite, kad visas kodas veikia be klaidų
- Patikrinkite, ar veikia etaloniniai bloknotai ir deklaruoti pratimo sąrankos langeliai;
  išsaugokite tyčia paliktus pratimus ir tiksliai apibrėžtas mokomąsias išimtis
- Patvirtinkite, kad Vue.js programos sėkmingai kuriamos
- Patikrinkite, ar dokumentacijos nuorodos veikia
- Jei pakeitėte viktorinų programą, ją išbandykite
- Patikrinkite, ar nesusiję/sugeneruoti vertimai liko nepakeisti
- Atskirai patikrinkite susijusius R, duomenų bazės, skaičiuoklių, naršyklės ir debesijos etapus;
  dokumentuokite neatliktas patikras, užuot teigę, kad sėkmingas vietinis paleidimas
  įrodo, jog veikia visas kursas

### Dalyvavimo gairės

- Laikykitės esamo kodo stiliaus ir šablonų
- Sudėtingai logikai pridėkite aiškinamuosius komentarus
- Atnaujinkite susijusią dokumentaciją
- Jei taikoma, išbandykite pakeitimus skirtinguose pamokų moduliuose
- Peržiūrėkite CONTRIBUTING.md failą

## Papildomos pastabos

### Dažniausiai naudojamos bibliotekos

- **pandas**: Duomenų apdorojimas ir analizė
- **numpy**: Skaičiavimai su skaičiais
- **matplotlib**: Duomenų vizualizavimas ir grafikų braižymas
- **seaborn**: Statistinių duomenų vizualizavimas (kai kuriose pamokose)
- **scikit-learn**: Mašininis mokymasis (pažengusiųjų pamokose)

### Darbas su duomenų failais

- Duomenų failai, esantys `data/` aplanke arba konkrečių pamokų kataloguose
- Daugelyje užrašinių daroma prielaida, kad duomenų failai yra santykiniuose keliuose
- CSV failai yra pagrindinis duomenų formatas
- Kai kuriose pamokose JSON naudojamas kaip neryšių duomenų pavyzdys

### Daugiakalbis palaikymas

- Daugiau nei 40 kalbų vertimai, kuriems vadovautis padeda saugykloje esantis Co-op Translator
- Co-op Translator YAML failas yra šablono/nuoroda, pateikta
  `.github/PULL_REQUEST_TEMPLATE/`; jis neveikia iš to katalogo
- Vertimai, esantys `translations/` aplanke su kalbų kodais
- Viktorinų vertimai, esantys `quiz-app/src/assets/translations/`

### Kūrimo aplinkos parinktys

1. **Vietinis kūrimas**: Įdiekite Python, Jupyter ir Node.js vietoje
2. **GitHub Codespaces**: Naršyklėje veikianti kūrimo aplinka su aiškiai nurodyta kurso sąranka
3. **Pasirinktiniai konteineriai**: Pagalbininkų valdomos aplinkos; pateiktos Dev Container konfigūracijos nėra
4. **Kitos užrašinių platformos**: Pasirenkamos aplinkos, kurioms reikia atskirai patikrinti priklausomybes ir vykdymą

### Pamokų turinio gairės

- Kiekviena pamoka yra savarankiška, bet remiasi ankstesnėmis sąvokomis
- Prieš pamoką pateikiamos viktorinos skirtos ankstesnėms žinioms patikrinti
- Po pamokos pateikiamos viktorinos padeda įtvirtinti išmoktas žinias
- Užduotys suteikia praktikos
- Sketchnotes pateikia vaizdines santraukas

### Dažniausių problemų šalinimas

**Jupyter branduolio problemos:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**npm diegimo klaidos:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Importavimo klaidos užrašinėse:**

- Patikrinkite, ar įdiegtos visos reikalingos bibliotekos
- Vietiniam kurso profiliui naudokite Python 3.12 arba 3.13; Azure ML turi atskirą priklausomybių profilį
- Įsitikinkite, kad aktyvinta virtualioji aplinka

**Docsify neįsikrauna:**

- Patikrinkite, ar serverį paleidžiate iš saugyklos šakninio katalogo
- Patikrinkite, ar `index.html` egzistuoja
- Įsitikinkite, kad tinklo prieiga tinkama (3000 prievadas)

### Našumo aspektai

- Didelių duomenų rinkinių įkėlimas į užrašines gali užtrukti
- Sudėtingų grafikų atvaizdavimas gali būti lėtas
- Vue.js kūrimo serveris įgalina tiesioginį įkėlimą, kad būtų galima greitai kartoti pakeitimus
- Produkcijai skirti kūriniai yra optimizuoti ir sumažinti

### Saugos pastabos

- Negalima įkelti į saugyklą slaptų duomenų ar prisijungimo duomenų
- Pirmenybę teikite dokumentuotam „Azure“ autentifikavimo be raktų būdui. Nedėkite
  paskyrų identifikatorių, prisijungimo duomenų, privačių paketų šaltinių ar ryšio
  eilučių pavyzdžiuose, ekrano kopijose, užrašinių išvestyse ar viešose ataskaitose.
- Su „Azure“ susijusioms pamokoms gali reikėti „Azure“ paskyros prisijungimo duomenų
- Atnaujinkite priklausomybes, kad gautumėte saugos pataisas

## Vertimų teikimas

- Laikykitės prižiūrėtojų nustatyto vertimo proceso; neįjunkite ir nekeiskite
  vertimo automatizavimo, kai atnaujinamas tik turinys anglų kalba
- Rankiniai pataisymai, gerinantys vertimų tikslumą, yra laukiami
- Laikykitės esamos vertimų aplankų struktūros
- Atnaujinkite viktorinų nuorodas, įtraukdami kalbos parametrą: `?loc=fr`
- Patikrinkite, ar išverstos pamokos tinkamai atvaizduojamos

## Susiję ištekliai

- Pagrindinė mokymo programa: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Studentų centras: https://learn.microsoft.com/training/student-hub/
- Specialus „Discord“ kanalas: https://aka.ms/foundry/discord
- Kitos „Microsoft“ mokymo programos: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Projekto priežiūra

- Reguliarūs atnaujinimai, kad turinys išliktų aktualus
- Bendruomenės indėlis laukiamas
- Problemos registruojamos „GitHub“
- PR peržiūri mokymo programos prižiūrėtojai
- Kas mėnesį atliekamos turinio peržiūros ir atnaujinimai

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->