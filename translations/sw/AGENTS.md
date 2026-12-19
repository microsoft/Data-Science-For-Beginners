# AGENTS.md

## Muhtasari wa Mradi

Sayansi ya Data kwa Wanaoanza ni mtaala kamili wa wiki 10, wenye masomo 20, ulioundwa na Watetezi wa Wingu la Microsoft Azure. Hifadhi hii ni nyenzo ya kujifunzia inayofundisha dhana za msingi za sayansi ya data kupitia masomo yanayotegemea miradi, yakiwemo daftari za Jupyter, maswali shirikishi na kazi za vitendo.

Tumia [study_guide.md](study_guide.md) kwa safari ya mwanafunzi,
[INSTALLATION.md](INSTALLATION.md) kwa mazingira yanayotumika,
[VALIDATION.md](VALIDATION.md) kwa ukaguzi wa kukubali, na
[CHANGELOG.md](CHANGELOG.md) kwa historia ya masasisho ya Kiingereza.

**Teknolojia Muhimu:**

- **Daftari za Jupyter**: Njia kuu ya kujifunzia inayotumia Python 3
- **Maktaba za Python**: pandas, numpy, matplotlib kwa uchanganuzi na uwasilishaji wa data
- **Vue.js 3 na Vite**: Programu ya maswali (folda ya quiz-app)
- **Docsify**: Upangishaji wa nyaraka wa ndani; vipengee vya CDN bado vinahitaji ufikiaji wa mtandao
- **Node.js/npm**: Usimamizi wa vifurushi vya vipengele vya JavaScript
- **Markdown**: Maudhui yote ya masomo na nyaraka
- **R na SQL**: Mifano tofauti ya R na mazoezi ya data za uhusiano za ndani
- **Azure Machine Learning SDK v2**: Mafunzo ya mashine ya kawaida ya data ya jedwali; mazingira tofauti ya Python na uthibitishaji wa huduma ya moja kwa moja vinahitajika

**Muundo wa Mfumo:**

- Hifadhi ya elimu ya lugha nyingi yenye tafsiri nyingi
- Imepangwa katika moduli za masomo (1-Introduction hadi 6-Data-Science-In-Wild)
- Kila somo lina README, daftari, kazi na maswali
- Programu ya maswali ya Vue.js inayojitegemea kwa tathmini za kabla ya/na baada ya somo
- GitHub Codespaces inaweza kutumiwa baada ya usanidi ulioelezwa; hakuna usanidi wa Dev Container uliohifadhiwa kwenye hifadhi

## Wigo na Usalama

Kwa kazi ya mtaala wa Kiingereza, badilisha vyanzo vilivyoandikwa, si tafsiri zilizozalishwa
. `scripts/english-manifest.json` inafafanua orodha ya vyanzo.
Inajumuisha `quiz-app/src/assets/translations/en` kama tofauti iliyo wazi na
kutengwa kwa saraka za tafsiri.

- Hifadhi miti mingine yote ya tafsiri, daftari zilizotafsiriwa na zilizozalishwa
  za CO-OP TRANSLATOR katika nyaraka za mzizi.
- Hifadhi mpangilio wa masomo 20, vitambulishi vya maswali na TODO za mwanafunzi zilizokusudiwa.
  Usibadilishe zoezi kuwa suluhisho lililokamilika ili kupata jaribio linalofaulu.
- Hifadhi Azure Machine Learning ya kawaida katika masomo 18-19. Mifumo husika ya Foundry au
  mitaala ya AI zalishi ni nyongeza za hiari, si majukwaa mbadala.
- Usiweke vitambulisho vya kuingia, usanidi maalum wa akaunti, seti za data zilizozalishwa na jaribio,
  upakuaji wa miundo wala matokeo ya daftari zilizotekelezwa kwenye commits.
- Tumia tu rasilimali za Azure zilizoidhinishwa waziwazi. Chagua akaunti,
  usajili, eneo na umiliki wa rasilimali kabla ya jaribio la moja kwa moja; usidhoofishe
  uthibitishaji, sera au mipangilio ya rasilimali zinazoshirikiwa ili jaribio lifaulu.

## Amri za Usanidi

### Usanidi wa Hifadhi

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Usanidi wa Mazingira ya Python

Wasifu wa kufundishia wa ndani unaunga mkono Python 3.12 na 3.13. CI pia hukagua
msingi halisi wa CPython 3.13.5; ni lengo la zamani la kurudia matokeo, si
pendekezo la kuepuka viraka vipya vya usalama. Usichanganye wasifu wa vitegemezi vya ndani na vya Azure
ML.

Kwa PowerShell, mazingira yanaweza kutumiwa bila kubadilisha sera ya uanzishaji:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Kwa makasha mengine, fuata maagizo ya uanzishaji katika `INSTALLATION.md`.
Amri zilizo hapa chini zinadhania kuwa mazingira yaliyokusudiwa yamewashwa; la sivyo tumia njia kamili ya
mkalimani wake. Chukulia `requirements.in` kuwa ni vipimo vya vitegemezi vya moja kwa moja na
kuwa `requirements.txt` wasifu uliotatuliwa. Jaribu mabadiliko ya vitegemezi badala ya kubadilisha matoleo yaliyofungwa kwa
usakinishaji usio na mipaka wa `latest` .

### Usanidi wa Programu ya Maswali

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

Tumia toleo la Node.js linalokidhi sehemu ya `engines` ya mradi. URL ya uendelezaji ya Vite
kwa kawaida ni `http://localhost:5173`; tumia anwani itakayoonyeshwa
na seva ikiwa bandari tayari inatumika.

### Seva ya Nyaraka ya Docsify

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Usanidi wa Miradi ya Uwasilishaji

Kwa miradi ya uwasilishaji kama meaningful-visualizations (somo la 13):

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

Somo la 13 linatumia kwa makusudi muundo wa uoanifu wa Vue kwa kipengele chake cha grafu kilichopo.
Hakikisha `vue` na `@vue/compat` matoleo yanaoana na ujaribu tabia ya grafu
baada ya mabadiliko ya vitegemezi au vipengele.

## Mtiririko wa Uendelezaji

### Kufanya Kazi na Daftari za Jupyter

1. Anzisha Jupyter katika mzizi wa hifadhi: `jupyter notebook`
2. Nenda kwenye folda ya somo unalotaka
3. Fungua `.ipynb` faili ili kufanya mazoezi
4. Fuata saraka ya kazi iliyotajwa na daftari pamoja na njia za data zinazounga mkono
5. Daftari nyingi hutumia pandas, numpy na matplotlib - hakikisha vimesakinishwa

### Muundo wa Somo

Kwa kawaida kila somo lina:

- `README.md` - Maudhui makuu ya somo yenye nadharia na mifano
- `notebook.ipynb` - Mazoezi ya daftari za Jupyter ya vitendo
- `assignment.ipynb` au `assignment.md` - Kazi za mazoezi
- `solution/` folda - Daftari za suluhisho na msimbo
- `images/` folda - Nyenzo za kuona zinazounga mkono

### Uendelezaji wa Programu ya Maswali

- Programu ya Vue.js 3 yenye upakiaji upya wa Vite wakati wa uendelezaji
- Maswali yaliyohifadhiwa katika `quiz-app/src/assets/translations/`
- Kila lugha ina folda yake ya tafsiri (en, fr, es, n.k.)
- Nambari za maswali huanzia 0 na kuendelea hadi 39 (jumla ya maswali 40)

### Kuongeza Tafsiri

- Tafsiri huwekwa katika folda ya `translations/` iliyo kwenye mzizi wa hifadhi
- Kila lugha ina muundo kamili wa masomo unaoakisi ule wa Kiingereza
- Usanidi wa Co-op Translator uliohifadhiwa uko chini ya
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, si mtiririko wa kazi unaotumika.
  Thibitisha utaratibu wa watafsiri wa wasimamizi kabla ya kuzalisha upya maudhui.
- Mabadiliko ya tafsiri ni kazi tofauti: soma `AGENTS.md`
  ya lugha hiyo na uhifadhi muundo uliozalishwa. Usiyajumuishe katika masasisho ya
  Kiingereza pekee.

## Maelekezo ya Majaribio

### Majaribio ya Programu ya Maswali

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

### Majaribio ya Daftari

- Tekeleza `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` kutoka kwenye mzizi wa hifadhi; saraka ya matokeo lazima iwe nje ya nakala ya hifadhi
- Hifadhi orodha ya vipengee vya Kiingereza katika `scripts/python-assets.json` hali ya sasa
- Hifadhi TODO za mwanafunzi zilizokusudiwa na tofauti za ufundishaji zilizotajwa kwa upeo finyu
- Thibitisha kuwa faili za data zinaweza kufikiwa na matokeo yanazalishwa kwa usahihi
- Hakikisha taswira zinaonyeshwa ipasavyo
- Tekeleza `python -m unittest discover -s scripts -p "test_*.py"` kwa mifano ya utangulizi na ulinzi wa zana ya uendeshaji
- Thibitisha njia za R, lahajedwali, kivinjari na Azure ya moja kwa moja kando; tazama `VALIDATION.md`
- Kitekelezaji daftari cha ndani huripoti vipengee vya wasifu tofauti kuwa vimezuiwa badala
  ya kutekeleza huduma zinazolipiwa. Mafanikio ya kawaida ya upeo wa ndani si
  mafanikio ya kozi nzima. Tumia `--require-all` tu wakati wasifu wote unaohitajika
  unapatikana.

### Majaribio ya Lahajedwali na Hifadhidata

Tekeleza majaribio ya urejeshaji wa visaidizi vya hifadhidata na lahajedwali vya ndani kutoka
kwenye mzizi wa hifadhi:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Amri ya pili inahitaji LibreOffice Calc na Poppler. Hukokotoa upya
nakala za vitabu vya kazi zinazoweza kutupwa na kuunda picha za chati; injini zisizopatikana huzuiwa,
hazihesabiwi kuwa zimefaulu. Mtiririko wa kazi wa Kiingereza huendesha hatua hii katika wasifu mmoja wa Linux na
huhifadhi ushahidi wake. Mwongozo wa kutumia kiolesura cha Excel ni ukaguzi tofauti.

Uthibitishaji wa Cosmos ni wa hiari na tofauti na wasifu wa Python wa ndani. Kisaidizi chake
hakitoi akaunti ya Azure. Thibitisha kwanza utambulisho uliochaguliwa na
lengo maalum la jaribio, tumia ruhusa zenye upeo wa chini kabisa, na gawa
jukumu la wazi la usafishaji. Usiendeshe majaribio ya wingu yanayolipiwa au mtiririko wa kuingia kwenye portal kutoka
kwenye kazi za kawaida za ombi la kuvuta.

Kazi ya SDK isiyotumia mtandao husakinisha na kukagua wasifu wa ML na Cosmos, kisha
huendesha majaribio yao ya mikataba na utengaji bila uthibitishaji. Utoaji wa huduma ya ML ya moja kwa moja
hutumia adapta ya upimaji ya somo katika mazingira ya mbali yaliyopitiwa na kuwekewa toleo;
wasifu wa SDK wa ndani si mazingira hayo ya utoaji huduma. Rekodi majibu halisi halali na
yasiyo sahihi ya HTTP kabla ya usafishaji, si makosa ya upande wa mteja pekee.

### Majaribio ya Nyaraka

Kutoka kwenye mzizi wa hifadhi:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Ukaguzi huu hutumia orodha ya Kiingereza, huhifadhi vizuizi vya tafsiri vilivyozalishwa
na hukagua malengo na viambatisho vya ndani. Ukaguzi wa Markdown pia hufunika mzizi
`AGENTS.md`. Hauthibitishi kuwa kila URL ya nje au huduma iliyopangishwa
inapatikana. Kagua hati inayoonekana kwa mwanafunzi baada ya mabadiliko makubwa ya
mpangilio au maudhui.

Tumia `npm run test:browser` kwa tovuti halisi/ya maswali, si ukurasa tupu wa
kivinjari tu. Somo la 13 lina majaribio tofauti ya grafu kwenye kivinjari. Inapofaa,
tumia `PUPPETEER_EXECUTABLE_PATH` au
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` kuchagua kivinjari kinachotumika ambacho kimesakinishwa.
Weka sandbox yake ikiwa imewashwa na usimamishe tu michakato iliyoanzishwa na jaribio.

### Uendeshaji Otomatiki wa Ombi la Kuvuta

`.github/workflows/english-curriculum-validation.yml` ndiyo mtiririko mkuu wa kazi wa
kukubali unaohusisha mazingira mbalimbali ya utekelezaji. `.github/workflows/curriculum-build-validation.yml`
na `.github/workflows/codeql.yml` hutoa ukaguzi wa ziada wa ujenzi/na usalama.
Panua kazi zilizopo inapowezekana badala ya kurudia ukaguzi ghali.

- Hakikisha ukaguzi wa kawaida wa ombi la kuvuta unaweza kurudiwa, hauna ruhusa za ziada na hauna
  vitambulisho vya Azure wala utoaji wa rasilimali unaolipiwa.
- Funga matoleo ya vitendo vya wahusika wengine kulingana na utaratibu uliopo wa hifadhi.
  Usiendeshe msimbo wa ombi la kuvuta kwa kutumia tokeni yenye `pull_request_target`
  ruhusa za juu.
- Pakia taarifa muhimu za uchunguzi wa hitilafu bila vitambulisho au maelezo ya usanidi wa faragha
  . Mazingira ya utekelezaji yaliyorukwa au kuzuiwa hayahesabiwi kuwa yamefaulu.
- Ongeza majaribio ya urejeshaji yanayohusiana moja kwa moja unaporekebisha tabia. Ripoti
  toleo lililojaribiwa, mazingira na matokeo halisi ya amri.

### Ukaguzi wa Ubora wa Msimbo

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Miongozo ya Mtindo wa Msimbo

### Python (Daftari za Jupyter)

- Fuata miongozo ya mtindo wa PEP 8 kwa msimbo wa Python
- Tumia majina wazi ya vigeu yanayoeleza data inayochanganuliwa
- Jumuisha visanduku vya Markdown vyenye maelezo kabla ya visanduku vya msimbo
- Fanya kila kisanduku cha msimbo kijikite kwenye dhana au operesheni moja
- Tumia pandas kwa udhibiti wa data, matplotlib kwa uwasilishaji
- Muundo wa kawaida wa uingizaji:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Fuata mifumo na mbinu bora zilizopo za vipengele vya Vue.js 3
- Usanidi wa ESLint katika `quiz-app/eslint.config.js`
- Tumia vipengele vya Vue vya faili moja (.vue files)
- Dumisha usanifu unaotegemea vipengele
- Tekeleza `npm run lint` kabla ya kuweka mabadiliko kwenye commit

### Nyaraka za Markdown

- Tumia ngazi za vichwa zilizo wazi (# ## ### n.k.)
- Jumuisha vizuizi vya msimbo vyenye vibainishi vya lugha
- Ongeza maandishi mbadala ya picha
- Unganisha na masomo na nyenzo zinazohusiana
- Weka urefu wa mistari katika kiwango kinachorahisisha usomaji
- Fafanua istilahi mpya za kiufundi, eleza umuhimu wa mfano na uunganishe
  na dhana iliyotangulia. Pendelea lugha iliyo wazi na yenye kutia moyo badala ya ahadi
  za usahihi au matokeo yaliyohakikishwa.
- Katika miongozo mipya ya kujifunzia, tanguliza sehemu kabla ya orodha au msimbo. Panua
  mifano ya msimbo kutoka msingi mdogo hadi wazo moja la ziada kisha operesheni
  inayoweza kutumiwa tena; eleza matokeo na makosa yanayoweza kutokea.
- Hifadhi viambatisho muhimu vya vichwa. Weka lebo wazi kwa msimbo bandia na nyenzo za kihistoria
  na hakikisha safu za jedwali zinaendana na ufafanuzi wa safu zake.
- Sasisha `study_guide.md` na `CHANGELOG.md` wakati mabadiliko yanaathiri njia ya mwanafunzi
  au uzoefu wa kujifunzia unaotumika.

### Mpangilio wa Faili

- Maudhui ya masomo katika folda zenye nambari (01-defining-data-science, n.k.)
- Suluhisho katika folda `solution/` ndogo zilizotengwa
- Tafsiri huakisi muundo wa Kiingereza katika folda ya `translations/` tafsiri
- Weka faili za data katika `data/` au folda maalum za somo

## Ujenzi na Utoaji

### Utoaji wa Programu ya Maswali

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Utoaji kwa Azure Static Web Apps

quiz-app inaweza kutolewa kwa Azure Static Web Apps:

1. Unda rasilimali ya Azure Static Web App
2. Unganisha hifadhi ya GitHub
3. Sanidi mipangilio ya ujenzi:
   - Mahali pa programu: `quiz-app`
   - Mahali pa matokeo: `dist`
4. Sanidi mtiririko wa upangishaji kando na uthibitishe kiungo cha ndani cha tovuti kilichotolewa

Mtiririko wa kazi wa uthibitishaji hausanyi usanidi wa upangishaji wa uzalishaji wenyewe.
Tumia `public/staticwebapp.config.json`; `routes.json` iliyoacha kutumika
si usanidi unaotumika. Faili iliyopo inayofuatiliwa ya `quiz-app/dist` ni tofauti iliyokusudiwa
na kanuni ya matokeo yaliyotengenezwa: ijenge upya kutokana na mabadiliko ya mwisho ya chanzo,
usiwahi kunakili kifurushi chenye hash kutoka tawi jingine.

### Tovuti ya Nyaraka

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Hifadhi hii haina usanidi wa kontena la uendelezaji
- Fuata `INSTALLATION.md` katika mazingira ya Codespaces yanayopatikana
- Fungua hifadhi katika Codespace kupitia kiolesura cha GitHub
- Sakinisha waziwazi vitegemezi vya Python na JavaScript vilivyofungwa kwa matoleo

## Miongozo ya Ombi la Kuvuta

### Kabla ya Kuwasilisha

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Muundo wa Kichwa cha PR

- Tumia vichwa vilivyo wazi na vinavyoeleza
- Muundo: `[Component] Brief description`
- Mifano:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Ukaguzi Unaohitajika

- Hakikisha msimbo wote unaendeshwa bila hitilafu
- Thibitisha kuwa daftari za marejeo na visanduku vya usanidi wa mazoezi vilivyotajwa vinaendeshwa;
  hifadhi mazoezi yaliyokusudiwa na tofauti za ufundishaji zilizotajwa kwa upeo finyu
- Thibitisha kuwa programu za Vue.js zinajengwa kwa mafanikio
- Hakikisha viungo vya nyaraka vinafanya kazi
- Jaribu programu ya maswali ikiwa imebadilishwa
- Thibitisha kuwa tafsiri zisizohusiana zilizozalishwa/hazijabadilika
- Kagua hatua husika za R, hifadhidata, lahajedwali, kivinjari na wingu kando;
  andika ukaguzi usiopatikana badala ya kudai kuwa jaribio la ndani lililofaulu
  linathibitisha kuwa kozi nzima inafanya kazi

### Miongozo ya Kuchangia

- Fuata mtindo na mifumo ya msimbo iliyopo
- Ongeza maoni yanayoeleza mantiki changamano
- Sasisha nyaraka zinazohusika
- Jaribu mabadiliko katika moduli mbalimbali za masomo inapohitajika
- Kagua faili la CONTRIBUTING.md

## Maelezo ya Ziada

### Maktaba Zinazotumika Mara kwa Mara

- **pandas**: Udhibiti na uchanganuzi wa data
- **numpy**: Kompyuta ya nambari
- **matplotlib**: Taswira na uchoraji wa data
- **seaborn**: Taswira ya takwimu za data (baadhi ya masomo)
- **scikit-learn**: Kujifunza kwa mashine (masomo ya kina)

### Kufanya Kazi na Faili za Data

- Faili za data zilizopo katika `data/` folda au saraka maalum za somo
- Daftari nyingi hutegemea faili za data katika njia za kulingana
- Faili za CSV ndizo umbizo kuu la data
- Baadhi ya masomo hutumia JSON kwa mifano ya data isiyo ya uhusiano

### Usaidizi wa Lugha Nyingi

- Tafsiri katika lugha zaidi ya 40 kwa mwongozo wa Co-op Translator kwenye hazina
- YAML ya Co-op Translator ni kiolezo/marejeleo chini ya
  `.github/PULL_REQUEST_TEMPLATE/`; haiendeshwi kutoka kwenye saraka hiyo
- Tafsiri katika `translations/` folda yenye misimbo ya lugha
- Tafsiri za maswali katika `quiz-app/src/assets/translations/`

### Chaguo za Mazingira ya Uendelezaji

1. **Uendelezaji wa Ndani**: Sakinisha Python, Jupyter na Node.js kwenye kompyuta yako
2. **GitHub Codespaces**: Uendelezaji unaopangishwa kwenye kivinjari kwa usanidi mahususi wa kozi
3. **Kontena maalum**: Mazingira yanayosimamiwa na wachangiaji; hakuna usanidi wa Dev Container uliotolewa
4. **Wapangishaji wengine wa daftari**: Mazingira ya hiari yanayohitaji ukaguzi wake wa utegemezi na utekelezaji

### Mwongozo wa Maudhui ya Somo

- Kila somo linaweza kujifunzwa kivyake lakini hujenga juu ya dhana zilizotangulia
- Maswali ya kabla ya somo hupima maarifa ya awali
- Maswali ya baada ya somo huimarisha ujifunzaji
- Kazi hutoa mazoezi ya vitendo
- Sketchnotes hutoa muhtasari wa kuona

### Kutatua Matatizo ya Kawaida

**Matatizo ya Jupyter Kernel:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Hitilafu za Usakinishaji wa npm:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Hitilafu za Uingizaji katika Daftari:**

- Thibitisha kuwa maktaba zote zinazohitajika zimesakinishwa
- Tumia Python 3.12 au 3.13 kwa wasifu wa kozi ya ndani; Azure ML ina wasifu tofauti wa vitegemezi
- Hakikisha mazingira ya mtandaoni yamewashwa

**Docsify Haipakii:**

- Thibitisha kuwa unatoa huduma kutoka kwenye mzizi wa hazina
- Hakikisha kwamba `index.html` ipo
- Hakikisha ufikiaji sahihi wa mtandao (bandari 3000)

### Mazingatio ya Utendaji

- Seti kubwa za data zinaweza kuchukua muda kupakiwa kwenye daftari
- Uchoraji wa taswira unaweza kuwa wa polepole kwa michoro changamano
- Seva ya uendelezaji ya Vue.js huwasha upakiaji upya wa papo hapo kwa ajili ya marudio ya haraka
- Miundo ya uzalishaji imeboreshwa na kupunguzwa ukubwa

### Vidokezo vya Usalama

- Data nyeti au vitambulisho vya kuingia havipaswi kuwekwa kwenye hazina
- Pendelea njia ya uthibitishaji ya Azure isiyotumia funguo iliyoandikwa kwenye nyaraka. Usiweke
  vitambulisho vya akaunti, taarifa za kuingia, vyanzo vya vifurushi vya faragha au mifuatano ya
  muunganisho katika mifano, picha za skrini, matokeo ya daftari au ripoti za umma.
- Masomo yanayohusiana na Azure yanaweza kuhitaji taarifa za kuingia za akaunti ya Azure
- Sasisha vitegemezi ili kupata viraka vya usalama

## Kuchangia Tafsiri

- Fuata mchakato wa tafsiri wa wasimamizi; usiwashie au kubadilisha
  otomatiki ya tafsiri kama sehemu ya usasishaji wa Kiingereza pekee
- Marekebisho ya mikono yanakaribishwa ili kuboresha usahihi wa tafsiri
- Fuata muundo uliopo wa folda za tafsiri
- Sasisha viungo vya maswali ili vijumuishe kigezo cha lugha: `?loc=fr`
- Jaribu masomo yaliyotafsiriwa ili kuhakikisha yanaonyeshwa ipasavyo

## Nyenzo Zinazohusiana

- Mtaala mkuu: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Kituo cha Wanafunzi: https://learn.microsoft.com/training/student-hub/
- Chaneli maalum ya Discord: https://aka.ms/foundry/discord
- Mitaala mingine ya Microsoft: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Utunzaji wa Mradi

- Masasisho ya mara kwa mara ili maudhui yaendelee kuwa ya sasa
- Michango kutoka kwa jumuiya inakaribishwa
- Masuala hufuatiliwa kwenye GitHub
- PR hukaguliwa na wasimamizi wa mtaala
- Ukaguzi na masasisho ya maudhui ya kila mwezi

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->