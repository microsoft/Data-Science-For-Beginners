# AGENTS.md

## Pangkalahatang-ideya ng Proyekto

Ang Data Science for Beginners ay isang komprehensibong kurikulum na may habang 10 linggo at 20 aralin, na ginawa ng Microsoft Azure Cloud Advocates. Mapagkukunan ito sa pag-aaral na nagtuturo ng mga batayang konsepto ng data science sa pamamagitan ng mga araling nakabatay sa proyekto, kabilang ang mga Jupyter notebook, interactive na pagsusulit, at mga gawaing praktikal.

Gamitin ang [study_guide.md](study_guide.md) para sa paglalakbay ng mag-aaral,
[INSTALLATION.md](INSTALLATION.md) para sa mga sinusuportahang kapaligiran,
[VALIDATION.md](VALIDATION.md) para sa mga pagsusuri sa pagtanggap, at
[CHANGELOG.md](CHANGELOG.md) para sa kasaysayan ng mga update sa English.

**Mahahalagang Teknolohiya:**

- **Mga Jupyter Notebook**: Pangunahing midyum sa pag-aaral gamit ang Python 3
- **Mga Library ng Python**: pandas, numpy, matplotlib para sa pagsusuri at pagguniguni ng datos
- **Vue.js 3 at Vite**: App ng pagsusulit (folder na quiz-app)
- **Docsify**: Pagho-host ng dokumentasyon nang lokal; kailangan pa rin ng access sa network para sa mga asset ng CDN
- **Node.js/npm**: Pamamahala ng package para sa mga bahagi ng JavaScript
- **Markdown**: Lahat ng nilalaman ng aralin at dokumentasyon
- **R at SQL**: Hiwalay na mga halimbawa ng R at mga pagsasanay sa lokal na relational na datos
- **Azure Machine Learning SDK v2**: Klasikal na machine learning para sa datos na nasa tabular na anyo; kailangan ng hiwalay na kapaligiran ng Python at pagpapatunay sa live na serbisyo

**Arkitektura:**

- Pang-edukasyong repositoryong maraming wika at may malawak na mga salin
- Nakaayos sa mga module ng aralin (mula 1-Introduction hanggang 6-Data-Science-In-Wild)
- May README, mga notebook, takdang-aralin, at pagsusulit ang bawat aralin
- Nakabukod na Vue.js na app ng pagsusulit para sa mga pagtatasa bago/at pagkatapos ng aralin
- Maaaring gamitin ang GitHub Codespaces pagkatapos ng naka-dokumentong setup; walang naka-check-in na configuration ng Dev Container

## Saklaw at Kaligtasan

Para sa paggawa sa kurikulum sa English, baguhin ang mga pinagmulang file na isinulat, hindi ang mga nabuong
salin. `scripts/english-manifest.json` nagtatakda ng imbentaryo ng mga pinagmulang file.
Kabilang dito ang `quiz-app/src/assets/translations/en` bilang tahasang eksepsiyon sa
pagbubukod sa direktoryo ng mga salin.

- Panatilihin ang lahat ng iba pang puno ng salin, mga naka-localize na notebook, at mga nabuong
  CO-OP TRANSLATOR block sa mga dokumento sa ugat ng repositoryo.
- Panatilihin ang pagkakasunod-sunod ng 20 aralin, mga identifier ng pagsusulit, at mga sinadyang TODO para sa mag-aaral.
  Huwag gawing kumpletong solusyon ang isang pagsasanay para lamang pumasa ang pagsusuri.
- Panatilihin ang klasikal na Azure Machine Learning sa mga aralin 18-19. Ang mga kaugnay na kurikulum ng Foundry o
  generative AI ay mga opsyonal na karagdagan, hindi kapalit na mga platform.
- Huwag isama sa mga commit ang mga kredensyal, setup na nakabatay sa account, mga dataset na ginawa ng pagsusuri,
  mga pag-download ng modelo, o mga output ng notebook na naisagawa na.
- Gumamit lamang ng mga Azure resource na tahasang pinahintulutan. Piliin ang account,
  subscription, rehiyon, at may-ari ng resource bago magsagawa ng live na pagsusuri; huwag
  pahinain ang pagpapatotoo, mga patakaran, o mga setting ng resource na pinagsasaluhan para lamang makapasa ito.

## Mga Utos sa Setup

### Setup ng Repositoryo

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Pag-setup ng Kapaligiran ng Python

Sinusuportahan ng lokal na profile sa pagtuturo ang Python 3.12 at 3.13. Sinusuri rin ng CI ang
eksaktong batayang CPython 3.13.5; mas luma itong target para sa muling paggawa, hindi
rekomendasyong iwasan ang mga susunod na patch sa seguridad. Huwag paghaluin ang mga dependency profile ng lokal at Azure
ML.

Sa PowerShell, maaaring gumamit ng kapaligiran nang hindi binabago ang patakaran sa pag-activate:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Para sa ibang shell, sundin ang mga tagubilin sa pag-activate sa `INSTALLATION.md`.
Ipinapalagay ng mga utos sa ibaba na aktibo ang nilalayong kapaligiran; kung hindi, gamitin ang
buong path ng interpreter nito. Ituring ang `requirements.in` bilang espesipikasyon ng mga direktang dependency at ang
bilang nalutas na profile. Subukan ang mga pagbabago sa dependency `requirements.txt` sa halip na palitan ang mga naka-pin na bersyon ng mga walang limitasyong
pag-install. `latest` Pag-setup ng App ng Pagsusulit

### Gumamit ng release ng Node.js na tumutugon sa field na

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

ng proyekto. Karaniwan, ang URL ng `engines` development ng Vite ay
; gamitin ang address na ipinakita `http://localhost:5173`ng server kung ginagamit na ang port.
Server ng Dokumentasyon ng Docsify

### Pag-setup ng mga Proyektong Pagguhit ng Biswalisasyon

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Para sa mga proyektong pagguhit ng biswalisasyon gaya ng meaningful-visualizations

aralin 13 (Sadyang gumagamit ang Aralin 13 ng compatibility build ng Vue para sa kasalukuyang graph):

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

component nito. Panatilihing magkatugma ang mga bersyon ng
at `vue` at magsagawa ng mga pagsusuri sa gawi ng graph `@vue/compat` pagkatapos ng mga pagbabago sa dependency o component.
Daloy ng Pagbuo

## Paggamit sa mga Jupyter Notebook

### Simulan ang Jupyter mula sa ugat ng repositoryo:

1. Pumunta sa nais na folder ng aralin `jupyter notebook`
2. Buksan ang mga
3. file para gawin ang mga pagsasanay `.ipynb` Sundin ang nakasaad na working directory ng notebook at ang mga path ng sumusuportang datos
4. Karamihan sa mga notebook ay gumagamit ng pandas, numpy, at matplotlib — tiyaking naka-install ang mga ito
5. Istruktura ng Aralin

### Karaniwang naglalaman ang bawat aralin ng:

Pangunahing nilalaman ng aralin na may teorya at mga halimbawa

- `README.md` - Mga pagsasanay sa Jupyter notebook na praktikal
- `notebook.ipynb` - Mga takdang-araling pagsasanay
- `assignment.ipynb` o `assignment.md` - Mga notebook at code ng solusyon
- `solution/` folder - Mga notebook at code ng solusyon
- `images/` folder - Mga sumusuportang biswal na materyal

### Pagbuo ng App ng Pagsusulit

- App na Vue.js 3 na may Vite hot-reload habang ginagawa
- Nakaimbak ang mga pagsusulit sa `quiz-app/src/assets/translations/`
- May sariling folder ng salin ang bawat wika (en, fr, es, atbp.)
- Nagsisimula sa 0 ang pagnunumero ng pagsusulit at umaabot hanggang 39 (40 pagsusulit sa kabuuan)

### Pagdaragdag ng mga Salin

- Ilagay ang mga salin sa folder na `translations/` sa ugat ng repositoryo
- Nakasalamin ang buong istruktura ng mga aralin sa English sa bawat wika
- Nasa ilalim ng
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`ang naka-check-in na configuration ng Co-op Translator, hindi ito aktibong workflow.
  Kumpirmahin muna ang proseso ng mga tagapanatili para sa pagsasalin bago muling bumuo ng nilalaman.
- Hiwalay na gawain ang mga pagbabago sa salin: basahin ang `AGENTS.md`
  ng wikang iyon at panatilihin ang nabuong istruktura. Huwag isama ang mga ito sa pag-update
  na English lamang.

## Mga Tagubilin sa Pagsubok

### Pagsubok sa App ng Pagsusulit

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

### Pagsubok sa Notebook

- Patakbuhin ang `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` mula sa ugat ng repositoryo; dapat nasa labas ng checkout ang direktoryo ng output
- Panatilihing napapanahon ang imbentaryo ng asset sa English sa `scripts/python-assets.json` Panatilihin ang mga sinadyang TODO para sa mag-aaral at ang mga eksepsiyon sa pagtuturo na makitid ang saklaw
- Tiyaking naa-access ang mga file ng datos at nagagawa nang tama ang mga output
- Tiyaking naiguguhit nang wasto ang mga biswalisasyon
- Patakbuhin ang
- para sa mga panimulang halimbawa at pananggalang ng runner `python -m unittest discover -s scripts -p "test_*.py"` Patunayan nang magkakahiwalay ang mga daloy ng R, spreadsheet, browser, at live na Azure; tingnan ang
- Iniuulat ng lokal na notebook runner na naka-block ang mga asset ng hiwalay na profile sa halip na magsagawa ng mga bayad na serbisyo. Ang karaniwang tagumpay sa lokal na saklaw ay hindi `VALIDATION.md`
- katumbas ng pagpasa sa buong kurso. Gamitin lamang ang
  kapag available ang lahat ng kinakailangang profile.
  Pagsubok sa Spreadsheet at Database `--require-all` Patakbuhin mula sa ugat ng repositoryo ang mga regression test ng lokal na database at helper ng spreadsheet:
  Nangangailangan ang ikalawang utos ng LibreOffice Calc at Poppler. Kinakalkula nitong muli ang

### mga pansamantalang kopya ng workbook at nirender ang mga chart; kapag wala ang mga engine, naka-block ang pagsusuri,

hindi pasado. Isinasagawa ng workflow sa English ang pagsusuring ito sa iisang Linux profile at
pinananatili ang ebidensiya nito. Hiwalay na pagsusuri ang pagsunod sa mga hakbang sa Excel UI.

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Opsyonal at hiwalay sa lokal na Python profile ang pagpapatunay ng Cosmos. Hindi naglalaan ng Azure account ang helper nito. Tiyakin muna ang napiling pagkakakilanlan at
nakalaang target ng pagsusuri, gumamit ng pinakamababang kinakailangang saklaw ng access, at magtalaga ng tahasang
responsibilidad sa paglilinis. Huwag magpatakbo ng mga bayad na cloud test o daloy ng pag-sign in sa portal mula sa
karaniwang mga trabaho ng pull request.

Ini-install at sinusuri ng offline SDK job ang mga profile ng ML at Cosmos, saka
pinapatakbo ang mga contract at isolation test ng mga ito nang walang pagpapatotoo. Gumagamit ang live na paghahatid ng ML
ng scoring adapter ng aralin sa nirepaso at naka-bersyong remote na kapaligiran;
hindi iyon ang runtime ng lokal na SDK profile. Itala ang aktuwal na wasto at
maling mga tugon ng HTTP bago maglinis, hindi lamang ang mga eksepsiyon sa panig ng client.

Pagsubok sa Dokumentasyon
Mula sa ugat ng repositoryo:
Ginagamit ng mga pagsusuring ito ang imbentaryo sa English, pinananatili ang mga nabuong bloke ng salin,
at sinusuri ang mga lokal na target at anchor. Sinusuri rin ng mga Markdown check ang ugat
ng repositoryo. Hindi nito pinatutunayang available ang bawat panlabas na URL o naka-host na serbisyo.

### Siyasatin ang nirender na dokumentong nakikita ng mag-aaral pagkatapos ng malalaking pagbabago sa

layout o nilalaman.

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Gamitin ang
para sa aktuwal na daloy ng pagsusulit sa website
`AGENTS.md`hindi lamang sa isang blangkong pahina ng browser. May hiwalay na mga browser test ang Aralin 13 para sa graph. Kung naaangkop,
gamitin ang
o

para pumili ng naka-install at sinusuportahang browser. `npm run test:browser` Panatilihing pinagana ang sandbox nito at ihinto lamang ang mga prosesong ginawa ng pagsusuri./Awtomasyon ng Pull Request
ang pangunahing
workflow sa pagtanggap na sumasaklaw sa iba’t ibang runtime. `PUPPETEER_EXECUTABLE_PATH` at
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` ay nagbibigay ng mga pantulong na pagsusuri sa build
at seguridad.

### Kung praktikal, palawigin ang mga kasalukuyang trabaho sa halip na doblehin ang magastos na mga pagsusuri.

`.github/workflows/english-curriculum-validation.yml` Panatilihing maaaring ulitin, walang pribilehiyo, at walang Azure credential o bayad na paglalaan ang mga karaniwang pagsusuri sa pull request.
I-pin ang mga third-party na action ayon sa kasalukuyang gawain ng repositoryo. `.github/workflows/curriculum-build-validation.yml`
Huwag magsagawa ng code mula sa pull request gamit ang may pribilehiyong `.github/workflows/codeql.yml` token./Mag-upload ng kapaki-pakinabang na diagnostiko ng pagkabigo nang walang kredensyal o pribadong detalye ng setup. Hindi nangangahulugang pasado ang runtime kapag nilaktawan o hinarang ito.
Magdagdag ng mga regression test na tuwirang nauugnay kapag nag-aayos ng gawi. Iulat ang

- aktuwal na sinubok na revision, kapaligiran, at resulta ng utos.
  Mga Pagsusuri sa Kalidad ng Code
- Mga Alituntunin sa Estilo ng Code
  Python `pull_request_target`
  Mga Jupyter Notebook
- Sundin ang mga alituntunin sa estilo ng PEP 8 para sa code ng Python
  Gumamit ng malinaw na pangalan ng variable na nagpapaliwanag sa sinusuring datos
- Magsama ng mga Markdown cell na may paliwanag bago ang mga code cell
  Ituon ang bawat code cell sa iisang konsepto o operasyon

### Gumamit ng pandas para sa manipulasyon ng datos at matplotlib para sa biswalisasyon

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Karaniwang pattern ng import:

### JavaScript (Vue.js)

- Sundin ang mga umiiral na pattern at pinakamahuhusay na gawain para sa Vue.js 3 component
- Configuration ng ESLint sa
- Gumamit ng mga Vue single-file component
- .vue files
- Panatilihin ang arkitekturang nakabatay sa component
- Patakbuhin ang
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### bago mag-commit ng mga pagbabago/Dokumentasyon sa Markdown

- Gumamit ng malinaw na herarkiya ng mga heading
- atbp. `quiz-app/eslint.config.js`
- Magsama ng mga bloke ng code na may pantukoy ng wika (Magdagdag ng alt text sa mga larawan)
- Maglagay ng mga link sa mga kaugnay na aralin at mapagkukunan
- Panatilihing makatwiran ang haba ng mga linya para madaling basahin `npm run lint` Tukuyin ang mga bagong teknikal na termino, ipaliwanag kung bakit mahalaga ang halimbawa, at iugnay ito

### sa naunang konsepto. Piliin ang malinaw at nakahihikayat na pananalita sa halip na mangako

- ng garantisadong katumpakan o resulta. (# ## ### Sa mga bagong gabay sa pag-aaral, ipakilala ang mga seksiyon bago ang mga listahan o code. Palawakin ang mga halimbawa ng code)
- mula sa maliit na pundasyon, magdagdag ng isang ideya, at pagkatapos ay magpakita ng operasyong magagamit muli; ipaliwanag ang output at mga posibleng pagkakamali.
- Panatilihin ang mga kapaki-pakinabang na anchor ng heading. Malinaw na lagyan ng label ang pseudocode at makasaysayang materyal,
- at tiyaking nakaayon ang mga hilera ng talahanayan sa mga kahulugan ng mga kolum.
- I-update ang
- at
  kapag naaapektuhan ng pagbabago ang ruta ng mag-aaral
  o ang sinusuportahang karanasan sa pag-aaral.
- Pagkakaayos ng mga File
  Nilalaman ng aralin sa mga folder na may numero
  01-defining-data-science, atbp.
- Mga solusyon sa mga nakalaang
  subfolder
- Sinasalamin ng mga salin ang istrukturang English sa `study_guide.md` folder `CHANGELOG.md` Panatilihin ang mga file ng datos sa
  o sa mga folder na partikular sa aralin

### Build at Deployment

- Deployment ng App ng Pagsusulit (Deployment ng Azure Static Web Apps)
- Maaaring i-deploy ang quiz-app sa Azure Static Web Apps: `solution/` Gumawa ng resource ng Azure Static Web App
- Ikonekta sa GitHub repositoryo `translations/` I-configure ang mga setting ng build:
- Lokasyon ng app: `data/` Lokasyon ng output:

## I-configure nang hiwalay ang hosting workflow at tiyakin ang gumaganang deep link sa deployment

### Hindi kinokonpigura ng mga workflow ng pagpapatunay ang production hosting.

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Gamitin ang

; hindi na ginagamit ang

1. at hindi ito ang sinusuportahang configuration. Sadyang
2. eksepsiyon sa tuntunin tungkol sa nabuong output ang kasalukuyang sinusubaybayang
3. ; buuing muli ito mula sa mga huling pagbabago sa pinagmulan,
   - huwag kailanman kopyahin ang hashed bundle mula sa ibang branch. `quiz-app`
   - Site ng Dokumentasyon `dist`
4. GitHub Codespaces

Walang kasamang configuration ng dev container ang repositoryong ito
Sundin ang `public/staticwebapp.config.json`sa available na kapaligiran ng Codespaces `routes.json` Buksan ang repositoryo sa Codespace gamit ang GitHub UI
Tahasan na i-install ang mga naka-pin na dependency ng Python at JavaScript `quiz-app/dist` Mga Alituntunin sa Pull Request
Bago Isumite
Format ng Pamagat ng PR

### Gumamit ng malinaw at mapaglarawang mga pamagat

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### Format:

- Mga halimbawa:
- Mga Kinakailangang Pagsusuri `INSTALLATION.md` Tiyaking tumatakbo ang lahat ng code nang walang error
- Tiyaking naisasagawa ang mga reference notebook at idineklarang setup cell ng mga pagsasanay;
- panatilihin ang mga sinadyang pagsasanay at mga eksepsiyon sa pagtuturo na makitid ang saklaw

## Tiyaking matagumpay ang build ng mga Vue.js app

### Tiyaking gumagana ang mga link sa dokumentasyon

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Subukan ang app ng pagsusulit kung binago ito

- Tiyaking hindi nagbabago ang mga hindi kaugnay na
- nabuong salin `[Component] Brief description`
- Hiwalay na suriin ang mga kaugnay na gate ng R, database, spreadsheet, browser, at cloud;
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### idokumento ang mga pagsusuring hindi magagamit sa halip na sabihing pinatutunayan ng matagumpay na lokal na run

- na gumagana ang buong kurso
- Mga Alituntunin sa Pag-aambag
  Sundin ang kasalukuyang estilo at mga pattern ng code
- Magdagdag ng mga komentong nagpapaliwanag para sa masalimuot na lohika
- I-update ang kaugnay na dokumentasyon
- Subukan ang mga pagbabago sa iba’t ibang module ng aralin kung naaangkop
- Suriin ang file na CONTRIBUTING.md/Mga Karagdagang Tala
- Mga Karaniwang Ginagamit na Library
  pandas
  Manipulasyon at pagsusuri ng datos

### Codex

- Sundin ang kasalukuyang estilo at mga pattern ng code
- Magdagdag ng mga komentong nagpapaliwanag para sa masalimuot na lohika
- I-update ang kaugnay na dokumentasyon
- Subukan ang mga pagbabago sa iba’t ibang module ng aralin kung naaangkop
- Suriin ang file na CONTRIBUTING.md

## Mga Karagdagang Tala

### Mga Karaniwang Ginagamit na Library

- **pandas**: Manipulasyon at pagsusuri ng datos
- **numpy**: Numerical na pag-compute
- **matplotlib**: Pagpapakita at pag-plot ng datos
- **seaborn**: Pagpapakita ng estadistikal na datos (ilang aralin)
- **scikit-learn**: Machine learning (mga advanced na aralin)

### Paggawa gamit ang mga File ng Datos

- Mga file ng datos na matatagpuan sa `data/` folder o mga direktoryong partikular sa aralin
- Inaasahan ng karamihan sa mga notebook na nasa mga relative path ang mga file ng datos
- Pangunahing format ng datos ang mga CSV file
- Gumagamit ang ilang aralin ng JSON para sa mga halimbawa ng datos na hindi relational

### Suporta sa Maramihang Wika

- 40+ salin sa iba't ibang wika, na may gabay ng Co-op Translator sa repository
- Template ang YAML ng Co-op Translator/sanggunian sa ilalim ng
  `.github/PULL_REQUEST_TEMPLATE/`; hindi ito tumatakbo mula sa direktoryong iyon
- Mga salin sa `translations/` folder na may mga code ng wika
- Mga salin ng pagsusulit sa `quiz-app/src/assets/translations/`

### Mga Opsyon sa Kapaligiran ng Development

1. **Lokal na Development**: I-install nang lokal ang Python, Jupyter, at Node.js
2. **GitHub Codespaces**: Development na naka-host sa browser, gamit ang tahasang setup ng kurso
3. **Mga custom na container**: Mga kapaligirang pinamamahalaan ng mga contributor; walang ibinigay na configuration ng Dev Container
4. **Iba pang host ng notebook**: Mga opsyonal na kapaligirang nangangailangan ng sarili nilang pagsusuri ng mga dependency at pagpapatakbo

### Mga Alituntunin sa Nilalaman ng Aralin

- Nakatayo nang mag-isa ang bawat aralin ngunit binubuo nito ang mga naunang konsepto
- Sinusuri ng mga pagsusulit bago ang aralin ang dating kaalaman
- Pinatitibay ng mga pagsusulit pagkatapos ng aralin ang natutuhan
- Nagbibigay ang mga takdang-aralin ng praktikal na pagsasanay
- Nagbibigay ang mga sketchnote ng mga biswal na buod

### Pag-troubleshoot ng mga Karaniwang Isyu

**Mga Isyu sa Jupyter Kernel:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Mga Pagpalya sa Pag-install ng npm:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Mga Error sa Import sa mga Notebook:**

- Tiyaking naka-install ang lahat ng kinakailangang library
- Gumamit ng Python 3.12 o 3.13 para sa lokal na profile ng kurso; may hiwalay na profile ng dependency ang Azure ML
- Tiyaking aktibo ang virtual environment

**Hindi Naglo-load ang Docsify:**

- Tiyaking mula sa root ng repository ka naghahatid ng site
- Tingnan kung `index.html` umiiral
- Tiyaking may wastong access sa network (port 3000)

### Mga Pagsasaalang-alang sa Performance

- Maaaring matagalan ang pag-load ng malalaking dataset sa mga notebook
- Maaaring mabagal ang pag-render ng mga visualization para sa mga kumplikadong plot
- Nagbibigay-daan ang Vue.js dev server sa hot-reload para sa mabilis na pag-ulit
- Ino-optimize at pinapaliit ang mga production build

### Mga Tala sa Seguridad

- Hindi dapat i-commit ang sensitibong datos o mga kredensyal
- Mas piliin ang dokumentadong paraan ng Azure authentication na walang key. Huwag ilagay ang
  mga pagkakakilanlan ng account, kredensyal, pribadong source ng package o mga connection
  string sa mga halimbawa, screenshot, output ng notebook o pampublikong ulat.
- Maaaring mangailangan ng mga kredensyal ng Azure account ang mga araling may kaugnayan sa Azure
- Panatilihing napapanahon ang mga dependency para sa mga patch ng seguridad

## Pag-aambag sa mga Salin

- Sundin ang proseso ng pagsasalin ng mga maintainer; huwag paganahin o baguhin ang
  automation ng pagsasalin bilang bahagi ng pag-update ng English-only na bersyon
- Malugod na tinatanggap ang mga manu-manong pagwawasto para sa katumpakan ng salin
- Sundin ang umiiral na istruktura ng folder ng mga salin
- I-update ang mga link ng pagsusulit upang maisama ang parameter ng wika: `?loc=fr`
- Subukan ang mga isinaling aralin upang matiyak na maayos ang pag-render

## Mga Kaugnay na Mapagkukunan

- Pangunahing kurikulum: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Student Hub: https://learn.microsoft.com/training/student-hub/
- Nakatalagang channel sa Discord: https://aka.ms/foundry/discord
- Iba pang kurikulum ng Microsoft: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Pagpapanatili ng Proyekto

- Mga regular na update upang mapanatiling napapanahon ang nilalaman
- Malugod na tinatanggap ang mga ambag ng komunidad
- Sinusubaybayan ang mga isyu sa GitHub
- Sinusuri ng mga maintainer ng kurikulum ang mga PR
- Buwanang pagsusuri at pag-update ng nilalaman

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->