# AGENTS.md

## Projekti ülevaade

Data Science for Beginners on Microsoft Azure Cloud Advocatesi loodud põhjalik 10-nädalane ja 20 õppetunnist koosnev õppekava. See hoidla on õppematerjal, mis õpetab andmeteaduse põhialuseid projektipõhiste õppetundide kaudu, sealhulgas Jupyteri märkmike, interaktiivsete viktoriinide ja praktiliste ülesannetega.

Kasutage [study_guide.md](study_guide.md) õppija teekonna jaoks,
[INSTALLATION.md](INSTALLATION.md) toetatud keskkondade kohta,
[VALIDATION.md](VALIDATION.md) vastuvõtukontrollide kohta ja
[CHANGELOG.md](CHANGELOG.md) ingliskeelse värskendamise ajaloo kohta.

**Põhitehnoloogiad:**

- **Jupyteri märkmikud**: Peamine õppemeedium, milles kasutatakse Python 3
- **Pythoni teegid**: pandas, numpy, matplotlib andmete analüüsimiseks ja visualiseerimiseks
- **Vue.js 3 ja Vite**: Viktoriinirakendus (quiz-app-kaust)
- **Docsify**: Kohalik dokumentatsiooni majutamine; CDN-i varad vajavad endiselt võrguühendust
- **Node.js/npm**: JavaScripti komponentide paketihaldus
- **Markdown**: Kogu õppetundide sisu ja dokumentatsioon
- **R ja SQL**: Eraldi R-i näited ja kohaliku relatsiooniandmete harjutused
- **Azure Machine Learning SDK v2**: Klassikaline tabelandmete masinõpe; vaja on eraldi Pythoni keskkonda ja aktiivse teenuse valideerimist

**Arhitektuur:**

- Mitmekeelne õppehoidla ulatuslike tõlgetega
- Jaotatud õppetundide mooduliteks (1-Introduction kuni 6-Data-Science-In-Wild)
- Iga õppetund sisaldab README-faili, märkmikke, ülesandeid ja viktoriine
- Eraldiseisev Vue.js-i viktoriinirakendus tunni-eelseteks/ja tunnijärgseteks hindamisteks
- GitHub Codespacesi saab kasutada pärast dokumenteeritud seadistust; hoidlasse pole lisatud Dev Containeri konfiguratsiooni

## Ulatus ja ohutus

Ingliskeelse õppekava kallal töötades muutke loodud lähtefaile, mitte genereeritud
tõlkeid. `scripts/english-manifest.json` määratleb lähtefailide loendi.
See sisaldab `quiz-app/src/assets/translations/en` selgesõnalise erandina
tõlkekataloogide väljajätmise reeglist.

- Säilitage kõik muud tõlkepuud, lokaliseeritud märkmikud ja genereeritud
  CO-OP TRANSLATORi plokid juurdokumentides.
- Säilitage 20 õppetunni järjekord, viktoriinide identifikaatorid ja tahtlikud õppija TODO-d.
  Ärge muutke harjutust lõpetatud lahenduseks selleks, et test läbida.
- Säilitage klassikaline Azure Machine Learning õppetundides 18–19. Seotud Foundry või
  generatiivse tehisintellekti õppekavad on valikulised laiendused, mitte asendusplatvormid.
- Ärge lisage commit'idesse mandaate, kontopõhist seadistust, testi loodud andmestikke,
  mudelite allalaadimisi ega käivitatud märkmike väljundeid.
- Kasutage ainult selgesõnaliselt lubatud Azure'i ressursse. Valige konto,
  tellimus, piirkond ja ressursi omanik enne aktiivset testi; ärge
  leevendage autentimist, poliitikaid ega jagatud ressursi seadeid, et test läbi läheks.

## Seadistuskäsud

### Hoidla seadistamine

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Pythoni keskkonna seadistamine

Kohalik õppeprofiil toetab Python 3.12 ja 3.13. CI kontrollib ka
täpset CPython 3.13.5 baastaset; see on vanem korratavuse siht, mitte
soovitus vältida hilisemaid turvapaiku. Ärge segage kohaliku ja Azure
ML-i sõltuvusprofiile.

PowerShellis saab keskkonda kasutada aktiveerimispoliitikat muutmata:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Teiste kestade korral järgige aktiveerimisjuhiseid failis `INSTALLATION.md`.
Allolevad käsud eeldavad, et soovitud keskkond on aktiivne; vastasel juhul kasutage selle
täielikku interpretaatori teed. Käsitlege faili `requirements.in` otseste sõltuvuste
kirjeldusena ja faili `requirements.txt` lahendatud profiilina. Testige sõltuvuste
muudatusi, selle asemel et asendada fikseeritud versioonid piiranguteta `latest` installimistega.

### Viktoriinirakenduse seadistamine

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

Kasutage Node.js-i versiooni, mis vastab projekti `engines` väljale. Vite'i
arenduse URL on tavaliselt `http://localhost:5173`; kui port on hõivatud, kasutage serveri kuvatud aadressi
.

### Docsify dokumentatsiooniserver

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Visualiseerimisprojektide seadistamine

Visualiseerimisprojektide, näiteks meaningful-visualizations (13. õppetunni):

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

jaoks kasutab 13. õppetund teadlikult olemasoleva graafikukomponendi Vue ühilduvusjärku. Hoidke
ja `vue` versioonid vastavuses ning käivitage graafiku käitumise `@vue/compat` testid pärast sõltuvuse või komponendi muudatusi.
testid pärast sõltuvuse või komponendi muudatusi.

## Arenduse töövoog

### Jupyteri märkmikega töötamine

1. Käivitage Jupyter hoidla juurkataloogis: `jupyter notebook`
2. Liikuge soovitud õppetunni kausta
3. Avage `.ipynb` failid harjutuste läbimiseks
4. Järgige märkmikus määratud töökataloogi ja täiendavate andmete radu
5. Enamik märkmikke kasutab pandas, numpy ja matplotlib teeke – veenduge, et need oleks installitud

### Õppetunni struktuur

Iga õppetund sisaldab tavaliselt järgmist:

- `README.md` - Õppetunni põhisisu koos teooria ja näidetega
- `notebook.ipynb` - Praktilised Jupyteri märkmiku harjutused
- `assignment.ipynb` või `assignment.md` - Harjutusülesanded
- `solution/` kaust – lahendusmärkmikud ja kood
- `images/` kaust – täiendavad visuaalsed materjalid

### Viktoriinirakenduse arendus

- Vue.js 3 rakendus Vite'i kuuma taaslaadimisega arendamise ajal
- Viktoriinid asuvad kaustas `quiz-app/src/assets/translations/`
- Igal keelel on oma tõlkekaust (en, fr, es jne)
- Viktoriinide nummerdus algab 0-st ja ulatub 39-ni (Kokku 40 viktoriini)

### Tõlgete lisamine

- Tõlked paigutatakse `translations/` kausta hoidla juurkataloogis
- Iga keele täielik õppetundide struktuur peegeldab ingliskeelset struktuuri
- Hoidlasse lisatud Co-op Translatori konfiguratsioon asub kataloogis
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, kuid see pole aktiivne töövoog.
  Enne sisu uuesti genereerimist selgitage välja haldajate tõlkeprotsess.
- Tõlkemuudatused on eraldi ülesanne: lugege vastava keele `AGENTS.md`
  faili ja säilitage genereeritud struktuur. Ärge lisage neid ainult ingliskeelsesse
  värskendusse.

## Testimisjuhised

### Viktoriinirakenduse testimine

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

### Märkmike testimine

- Käivitage `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` hoidla juurkataloogist; väljundkataloog peab asuma väljaspool hoidlat
- Hoidke ingliskeelsete varade loend failis `scripts/python-assets.json` ajakohasena
- Säilitage tahtlikud õppija TODO-d ja täpselt piiritletud õppe-eesmärgil tehtud erandid
- Veenduge, et andmefailid oleksid juurdepääsetavad ja väljundid genereeritaks õigesti
- Kontrollige, kas visualiseeringud renderduvad korrektselt
- Käivitage `python -m unittest discover -s scripts -p "test_*.py"` sissejuhatavate näidete ja käivituskaitsete jaoks
- Valideerige R-i, arvutustabeli, brauseri ja aktiivse Azure'i teekonnad eraldi; vt `VALIDATION.md`
- Kohalik märkmikukäivitaja märgib eraldi profiili varad blokeerituks, mitte ei
  käivita tasulisi teenuseid. Tavapärane kohaliku ulatuse õnnestumine ei tähenda
  kogu kursuse läbimist. Kasutage `--require-all` ainult siis, kui kõik nõutavad profiilid on
  saadaval.

### Arvutustabelite ja andmebaaside testimine

Käivitage kohalikud andmebaasi ja arvutustabeli abifunktsioonide regressioonitestid hoidla
juurkataloogist:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Teine käsk vajab LibreOffice Calci ja Popplerit. See arvutab ümber
ajutiste töövihikute koopiad ja renderdab diagrammid; puuduvad mootorid märgitakse blokeerituks,
mitte läbituks. Ingliskeelne töövoog käivitab selle kontrolli ühes Linuxi profiilis ja
säilitab tõendid. Exceli kasutajaliidese läbikäik on eraldi kontroll.

Cosmose valideerimine on valikuline ja kohalikust Pythoni profiilist eraldi. Selle
abitööriist ei loo Azure'i kontot. Kontrollige esmalt valitud identiteeti ja
spetsiaalset testimise sihtkohta, kasutage vähima vajaliku ulatusega juurdepääsu ning määrake selgesõnaliselt
koristamise eest vastutaja. Ärge käivitage tavapärastes tõmbetaotluste töödes tasulisi pilveteste ega
portaali sisselogimisvooge.

Võrguühenduseta SDK töö installib ja kontrollib nii ML-i kui ka Cosmose profiile ning
käivitab nende lepingu- ja isolatsioonitestid autentimiseta. ML-i aktiivne teenindamine
kasutab õppetunni hindamisadapterit ülevaadatud versiooniga kaugkeskkonnas;
kohalik SDK profiil ei ole see teeninduskeskkond. Salvestage tegelikud kehtivad ja
vigased HTTP-vastused enne puhastamist, mitte üksnes kliendipoolsed erandid.

### Dokumentatsiooni testimine

Hoidla juurkataloogist:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Need kontrollid kasutavad ingliskeelsete varade loendit, säilitavad genereeritud tõlkeplokid
ning kontrollivad kohalikke sihtkohti ja ankruid. Markdowni kontrollid katavad ka juurkausta
`AGENTS.md`. Need ei tõesta, et kõik välised URL-id või majutatud teenused oleksid
saadaval. Pärast olulisi paigutuse või sisu muudatusi kontrollige õppijale nähtavat renderdatud
dokumenti.

Kasutage `npm run test:browser` tegeliku veebisaidi/viktoriinivoo jaoks, mitte ainult tühja
brauserilehe jaoks. 13. õppetunnil on eraldi graafiku brauseritestid. Vajaduse korral
kasutage `PUPPETEER_EXECUTABLE_PATH` või
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` installitud toetatud brauseri valimiseks.
Hoidke selle liivakast lubatuna ja peatage ainult testi loodud protsessid.

### Tõmbetaotluste automatiseerimine

`.github/workflows/english-curriculum-validation.yml` on peamine
käituskeskkondadeülene vastuvõtutöövoog. `.github/workflows/curriculum-build-validation.yml`
ja `.github/workflows/codeql.yml` pakuvad täiendavaid järgu koostamise ja/turvakontrolle.
Võimalusel laiendage olemasolevaid töid, selle asemel et kulukaid kontrolle dubleerida.

- Hoidke tavapärased tõmbetaotluste kontrollid korratavad, piiratud õigustega ja ilma
  Azure'i mandaatide või tasuliste ressursside loomiseta.
- Kinnitage kolmandate osapoolte toimingute versioonid hoidla senise tava kohaselt.
  Ärge käivitage tõmbetaotluse koodi kõrgendatud õigustega `pull_request_target`
  tokeniga.
- Laadige üles kasulikud tõrke diagnostikaandmed, kuid ärge lisage mandaate ega privaatse seadistuse
  üksikasju. Vahele jäetud või blokeeritud käituskeskkond ei ole edukalt läbitud käituskeskkond.
- Käitumise parandamisel lisage otseselt seotud regressioonitestid. Esitage
  tegelikult testitud versioon, keskkond ja käsu tulemus.

### Koodikvaliteedi kontrollid

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Koodistiili juhised

### Python (Jupyteri märkmikud)

- Järgige Pythoni koodi puhul PEP 8 stiilijuhiseid
- Kasutage selgeid muutujanimesid, mis selgitavad analüüsitavaid andmeid
- Lisage koodilahtrite ette selgitavad Markdowni lahtrid
- Piirake koodilahtrid ühe kontseptsiooni või toiminguga
- Kasutage andmetöötluseks pandas't ja visualiseerimiseks matplotlibi
- Levinud importimise muster:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Järgige Vue.js 3 olemasolevaid komponendimustreid ja häid tavasid
- ESLinti konfiguratsioon failis `quiz-app/eslint.config.js`
- Kasutage Vue ühefaililisi komponente (.vue-failid)
- Säilitage komponendipõhine arhitektuur
- Käivitage `npm run lint` enne muudatuste sissekandmist

### Markdowni dokumentatsioon

- Kasutage selget pealkirjade hierarhiat (# ## ### jne.)
- Lisage koodiplokkidele keele tähised
- Lisage piltidele alternatiivtekst
- Linkige seotud õppetundide ja ressurssidega
- Hoidke read loetavuse huvides mõistliku pikkusega
- Määratlege uued tehnilised terminid, selgitage näite olulisust ja seostage see
  eelneva mõistega. Eelistage selget ja julgustavat keelt lubadustele
  garanteeritud täpsuse või tulemuste kohta.
- Uutes õppematerjalides tutvustage jaotisi enne loendeid või koodi. Arendage koodinäiteid
  väikesest alusest ühe lisatud idee ja seejärel korduvkasutatava
  toiminguni; selgitage väljundit ja tõenäolisi vigu.
- Säilitage kasulikud pealkirjade ankrud. Märgistage pseudokood ja ajalooline materjal
  selgelt ning hoidke tabeliread veerumääratlustega kooskõlas.
- Uuendage faile `study_guide.md` ja `CHANGELOG.md` kui muudatus mõjutab õppija
  teekonda või toetatud õppimiskogemust.

### Failide korraldus

- Õppetundide sisu nummerdatud kaustades (01-defining-data-science jne)
- Lahendused spetsiaalsetes `solution/` alamkaustades
- Tõlked järgivad ingliskeelset struktuuri kaustas `translations/` kaust
- Hoidke andmefaile kaustas `data/` või õppetunnipõhistes kaustades

## Järgu koostamine ja juurutamine

### Viktoriinirakenduse juurutamine

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Azure Static Web Appsi juurutamine

Rakenduse quiz-app saab juurutada Azure Static Web Appsi:

1. Looge Azure Static Web Appsi ressurss
2. Ühendage see GitHubi hoidlaga
3. Seadistage järgu koostamise sätted:
   - Rakenduse asukoht: `quiz-app`
   - Väljundi asukoht: `dist`
4. Seadistage majutuse töövoog eraldi ja kontrollige juurutatud süvalinki

Valideerimise töövood ei seadista tootmiskeskkonna majutust.
Kasutage `public/staticwebapp.config.json`; aegunud `routes.json` ei ole
toetatud konfiguratsioon. Jälgitav `quiz-app/dist` on teadlik
erand genereeritud väljundi reeglist: koostage see uuesti pärast lähtefailide lõplikke muudatusi,
ärge kunagi kopeerige räsitud komplekti teisest harust.

### Dokumentatsiooni sait

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- See hoidla ei sisalda arenduskonteineri konfiguratsiooni
- Järgige juhiseid failis `INSTALLATION.md` saadaolevas Codespacesi keskkonnas
- Avage hoidla GitHubi kasutajaliidese kaudu Codespace'is
- Installige selgesõnaliselt fikseeritud Pythoni ja JavaScripti sõltuvused

## Tõmbetaotluse juhised

### Enne esitamist

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### PR-i pealkirja vorming

- Kasutage selgeid ja kirjeldavaid pealkirju
- Vorming: `[Component] Brief description`
- Näited:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Nõutavad kontrollid

- Veenduge, et kogu kood töötaks vigadeta
- Kontrollige, et viitemärkmikud ja määratud harjutuste seadistuslahtrid käivituksid;
  säilitage tahtlikud harjutused ja täpselt piiritletud õppe-eesmärgil tehtud erandid
- Veenduge, et Vue.js-i rakendused koostuksid edukalt
- Kontrollige, et dokumentatsiooni lingid töötaksid
- Testige viktoriinirakendust, kui seda muudeti
- Veenduge, et asjassepuutumatud/genereeritud tõlked jääksid muutmata
- Kontrollige asjakohaseid R-i, andmebaasi, arvutustabeli, brauseri ja pilve kontrolle eraldi;
  dokumenteerige kättesaamatud kontrollid, selle asemel et väita, et roheline kohalik käivitus
  tõestab kogu kursuse toimivust

### Kaastöö juhised

- Järgige olemasolevat koodistiili ja mustreid
- Lisage keeruka loogika jaoks selgitavaid kommentaare
- Uuendage asjakohast dokumentatsiooni
- Võimaluse korral testige muudatusi eri õppetundide moodulites
- Vaadake läbi fail CONTRIBUTING.md

## Lisamärkused

### Levinud teegid

- **pandas**: Andmete töötlemine ja analüüs
- **numpy**: Numbriline arvutus
- **matplotlib**: Andmete visualiseerimine ja graafikute koostamine
- **seaborn**: Statistiliste andmete visualiseerimine (mõnes õppetunnis)
- **scikit-learn**: Masinõpe (edasijõudnute õppetunnid)

### Andmefailidega töötamine

- Andmefailid asuvad `data/` kaustas või õppetunnipõhistes kataloogides
- Enamikus märkmikes eeldatakse, et andmefailid asuvad suhtelistes failiteedes
- CSV-failid on peamine andmevorming
- Mõnes õppetunnis kasutatakse JSON-i mitterelatsiooniliste andmete näidete jaoks

### Mitmekeelne tugi

- Üle 40 keele tõlked koos Co-op Translatori juhistega hoidlas
- Co-op Translatori YAML on mall/viide asukohas
  `.github/PULL_REQUEST_TEMPLATE/`; see ei käivitu sellest kataloogist
- Tõlked asuvad `translations/` keelekoodidega kaustas
- Viktoriinide tõlked asuvad `quiz-app/src/assets/translations/`

### Arenduskeskkonna valikud

1. **Kohalik arendus**: Paigalda Python, Jupyter ja Node.js kohalikku keskkonda
2. **GitHub Codespaces**: Brauseris majutatav arenduskeskkond kursuse konkreetse seadistusega
3. **Kohandatud konteinerid**: Kaastööliste hallatavad keskkonnad; Dev Containeri konfiguratsiooni pole kaasas
4. **Muud märkmike majutuskeskkonnad**: Valikulised keskkonnad, mille puhul tuleb sõltuvusi ja käivitamist eraldi kontrollida

### Õppetundide sisu juhised

- Iga õppetund on iseseisev, kuid tugineb varasematele mõistetele
- Õppetundide eelsed viktoriinid kontrollivad varasemaid teadmisi
- Õppetundide järgsed viktoriinid kinnistavad õpitut
- Ülesanded pakuvad praktilist harjutamist
- Visandmärkmed annavad visuaalseid kokkuvõtteid

### Levinud probleemide tõrkeotsing

**Jupyteri kerneli probleemid:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**npm-i installimise tõrked:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Märkmike importimisvead:**

- Kontrollige, kas kõik vajalikud teegid on installitud
- Kohaliku kursuseprofiili jaoks kasutage Python 3.12 või 3.13; Azure ML-il on eraldi sõltuvuste profiil
- Veenduge, et virtuaalkeskkond oleks aktiveeritud

**Docsify ei laadi:**

- Veenduge, et käivitate serverit hoidla juurkataloogist
- Kontrollige, kas `index.html` on olemas
- Veenduge, et võrguühendus toimib (port 3000)

### Jõudlusega seotud kaalutlused

- Suurte andmestike laadimine märkmikesse võib võtta aega
- Keerukate graafikute visualiseerimine võib olla aeglane
- Vue.js-i arendusserver võimaldab kiireks arendamiseks muudatusi automaatselt uuesti laadida
- Tootmisjärgud on optimeeritud ja minimeeritud

### Turvamärkused

- Tundlikke andmeid ega mandaate ei tohi hoidlasse lisada
- Eelistage dokumenteeritud võtmeta Azure'i autentimisviisi. Ärge lisage
  kontode identiteete, mandaate, privaatseid paketiallikaid ega ühenduse
  stringe näidetesse, ekraanipiltidele, märkmike väljundisse ega avalikesse aruannetesse.
- Azure'iga seotud õppetunnid võivad nõuda Azure'i konto mandaate
- Hoidke sõltuvused turvapaikade tõttu ajakohasena

## Tõlgetesse panustamine

- Järgige hooldajate tõlkeprotsessi; ärge aktiveerige ega muutke
  tõlkeautomaatikat ainult ingliskeelse värskenduse käigus
- Käsitsi tehtud parandused tõlke täpsuse huvides on teretulnud
- Järgige olemasolevat tõlkekaustade struktuuri
- Uuendage viktoriinilinke nii, et need sisaldaksid keeleparameetrit: `?loc=fr`
- Testige tõlgitud õppetunde ja veenduge, et need kuvatakse õigesti

## Seotud ressursid

- Põhiõppekava: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Õpilaste keskus: https://learn.microsoft.com/training/student-hub/
- Eraldi Discordi kanal: https://aka.ms/foundry/discord
- Muud Microsofti õppekavad: ML algajatele, AI algajatele, veebiarendus algajatele

## Projekti hooldus

- Regulaarsed värskendused sisu ajakohasena hoidmiseks
- Kogukonna kaastöö on teretulnud
- Probleeme jälgitakse GitHubis
- Õppekava hooldajad vaatavad PR-id üle
- Igakuised sisuülevaatused ja värskendused

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->