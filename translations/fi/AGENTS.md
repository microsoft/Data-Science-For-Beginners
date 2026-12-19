# AGENTS.md

## Projektin yleiskuvaus

Data Science for Beginners on Microsoft Azure Cloud Advocatesin luoma kattava 10 viikon ja 20 oppitunnin opetussuunnitelma. Tietovarasto on oppimateriaali, joka opettaa datatieteen peruskäsitteitä projektipohjaisten oppituntien, Jupyter-muistikirjojen, interaktiivisten tietovisojen ja käytännön tehtävien avulla.

Käytä tiedostoa [study_guide.md](study_guide.md) oppimispolun seuraamiseen,
[INSTALLATION.md](INSTALLATION.md) tuettujen ympäristöjen tarkistamiseen,
[VALIDATION.md](VALIDATION.md) hyväksymistarkistuksiin ja
[CHANGELOG.md](CHANGELOG.md) englanninkielisten päivitysten historian tarkasteluun.

**Keskeiset teknologiat:**

- **Jupyter Notebooks**: Ensisijainen oppimisympäristö, jossa käytetään Python 3:a
- **Python-kirjastot**: pandas, numpy ja matplotlib data-analyysiin ja visualisointiin
- **Vue.js 3 ja Vite**: Tietovisasovellus (quiz-app-kansio)
- **Docsify**: Dokumentaation paikallinen tarjoilu; CDN-resurssit tarvitsevat edelleen verkkoyhteyden
- **Node.js/npm**: JavaScript-komponenttien pakettienhallinta
- **Markdown**: Kaikki oppituntien sisältö ja dokumentaatio
- **R ja SQL**: Erilliset R-esimerkit ja paikalliset relaatiodatan harjoitukset
- **Azure Machine Learning SDK v2**: Perinteinen taulukkomuotoinen koneoppiminen; vaatii erillisen Python-ympäristön ja toimivan pilvipalvelun validoinnin

**Arkkitehtuuri:**

- Monikielinen opetustietovarasto, jossa on runsaasti käännöksiä
- Jaettu oppituntimoduuleihin (1-Introduction–6-Data-Science-In-Wild)
- Jokainen oppitunti sisältää README-tiedoston, muistikirjoja, tehtäviä ja tietovisoja
- Erillinen Vue.js-tietovisasovellus ennen oppituntia/oppitunnin jälkeen tehtäviin arviointeihin
- GitHub Codespacesia voi käyttää dokumentoitujen määritysten jälkeen; tietovarastoon ei ole tallennettu Dev Container -määritystä

## Rajaus ja turvallisuus

Kun työstät englanninkielistä opetussisältöä, muuta alkuperäisiä lähteitä, älä generoituja
käännöksiä. `scripts/english-manifest.json` määrittää lähdetiedostojen luettelon.
Se sisältää kohteen `quiz-app/src/assets/translations/en` nimenomaisena poikkeuksena
käännöshakemistojen poissulkemiseen.

- Säilytä kaikki muut käännöshakemistot, lokalisoidut muistikirjat ja generoidut
  CO-OP TRANSLATOR -lohkot juuritason dokumenteissa.
- Säilytä 20 oppitunnin järjestys, tietovisojen tunnisteet ja oppijoille tarkoitetut TODO-merkinnät.
  Älä muuta harjoitusta valmiiksi ratkaisuksi saadaksesi testin läpi.
- Säilytä perinteinen Azure Machine Learning oppitunneilla 18–19. Siihen liittyvät Foundry- tai
  generatiivisen tekoälyn opetussisällöt ovat valinnaisia laajennuksia, eivät korvaavia alustoja.
- Älä sisällytä commiteihin tunnistetietoja, tilikohtaisia määrityksiä, testin generoimia datasettejä,
  mallilatauksia tai suoritettujen muistikirjojen tulosteita.
- Käytä vain erikseen hyväksyttyjä Azure-resursseja. Valitse tili,
  tilaus, alue ja resurssien omistajuus ennen live-testiä; älä
  heikennä todennusta, käytäntöjä tai jaettujen resurssien asetuksia saadaksesi testin läpi.

## Asennuskomennot

### Tietovaraston käyttöönotto

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Python-ympäristön käyttöönotto

Paikallinen opetusprofiili tukee Python-versioita 3.12 ja 3.13. CI tarkistaa myös
täsmälleen CPython 3.13.5 -perustason; se on vanhempi toistettavuustavoite, ei
suositus välttää myöhempiä tietoturvakorjauksia. Älä sekoita paikallisen ja Azure
ML:n riippuvuusprofiileja.

PowerShellissä ympäristöä voi käyttää muuttamatta aktivointikäytäntöä:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Noudata muissa komentotulkeissa aktivointiohjeita, jotka ovat tiedostossa `INSTALLATION.md`.
Alla olevat komennot olettavat, että tarkoitettu ympäristö on aktiivinen; käytä muutoin sen
tulkin koko polkua. Käsittele tiedostoa `requirements.in` suorien riippuvuuksien
määrityksenä ja tiedostoa `requirements.txt` ratkaistuna profiilina. Testaa riippuvuusmuutokset
sen sijaan, että korvaisit kiinnitetyt versiot rajoittamattomilla `latest` asennuksilla.

### Tietovisasovelluksen käyttöönotto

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

Käytä Node.js-versiota, joka täyttää projektin kentän `engines` vaatimukset. Viten
kehitysosoite on yleensä `http://localhost:5173`; käytä palvelimen ilmoittamaa osoitetta,
jos portti on varattu.

### Docsify-dokumentaatiopalvelin

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Visualisointiprojektien käyttöönotto

Visualisointiprojekteille, kuten meaningful-visualizations (oppitunti 13):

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

Oppitunnilla 13 käytetään tarkoituksella Vuen yhteensopivuusversiota olemassa olevalle graafi-
komponentille. Pidä versiot `vue` ja `@vue/compat` yhteensopivina ja suorita graafin toimintaa koskevat
testit riippuvuus- tai komponenttimuutosten jälkeen.

## Kehitystyönkulku

### Jupyter-muistikirjojen käyttö

1. Käynnistä Jupyter tietovaraston juuressa: `jupyter notebook`
2. Siirry haluamasi oppitunnin kansioon
3. Avaa `.ipynb` -tiedostot harjoitusten tekemistä varten
4. Noudata muistikirjassa määritettyä työhakemistoa ja tukidatan polkuja
5. Useimmat muistikirjat käyttävät kirjastoja pandas, numpy ja matplotlib – varmista, että ne on asennettu

### Oppitunnin rakenne

Jokainen oppitunti sisältää yleensä:

- `README.md` – Oppitunnin pääsisältö teorioineen ja esimerkkeineen
- `notebook.ipynb` – Käytännön Jupyter-muistikirjaharjoituksia
- `assignment.ipynb` tai `assignment.md` – Harjoitustehtäviä
- `solution/` -kansio – ratkaisumuistikirjat ja koodi
- `images/` -kansio – visuaalinen tukimateriaali

### Tietovisasovelluksen kehitys

- Vue.js 3 -sovellus, jossa Vite lataa muutokset kehityksen aikana automaattisesti
- Tietovisat tallennetaan sijaintiin `quiz-app/src/assets/translations/`
- Jokaisella kielellä on oma käännöskansionsa (en, fr, es jne.)
- Tietovisojen numerointi alkaa nollasta ja päättyy numeroon 39 (yhteensä 40 tietovisaa)

### Käännösten lisääminen

- Käännökset sijoitetaan `translations/` -kansioon tietovaraston juuressa
- Jokaisella kielellä on täydellinen englanninkielistä versiota vastaava oppituntirakenne
- Tietovarastoon tallennettu Co-op Translator -määritys on sijainnissa
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, ei aktiivisessa työnkulussa.
  Varmista ylläpitäjien käännösprosessi ennen sisällön uudelleengenerointia.
- Käännösmuutokset ovat erillinen tehtävä: lue kyseisen kielen `AGENTS.md`
  ja säilytä generoitu rakenne. Älä sisällytä niitä pelkästään englanninkielisen sisällön
  päivitykseen.

## Testausohjeet

### Tietovisasovelluksen testaus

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

### Muistikirjojen testaus

- Suorita `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` tietovaraston juuressa; tuloshakemiston on oltava paikallisen tietovarastokopion ulkopuolella
- Pidä englanninkielisten aineistojen luettelo tiedostossa `scripts/python-assets.json` ajan tasalla
- Säilytä oppijoille tarkoitetut TODO-merkinnät ja tarkasti määritellyt opetukseen liittyvät poikkeukset
- Varmista, että datatiedostot ovat käytettävissä ja tulosteet muodostuvat oikein
- Tarkista, että visualisoinnit renderöityvät oikein
- Suorita `python -m unittest discover -s scripts -p "test_*.py"` johdantoesimerkkejä ja suorittimen suojatoimia varten
- Validoi R-, laskentataulukko-, selain- ja live-Azure-polut erikseen; katso `VALIDATION.md`
- Paikallinen muistikirjojen suoritin ilmoittaa erillistä profiilia vaativat aineistot estyneiksi
  sen sijaan, että käyttäisi maksullisia palveluja. Sen tavallinen paikallisen rajauksen onnistuminen ei tarkoita
  koko kurssin läpäisyä. Käytä komentoa `--require-all` vain, kun kaikki vaaditut profiilit ovat
  käytettävissä.

### Laskentataulukoiden ja tietokantojen testaus

Suorita paikalliset tietokanta- ja laskentataulukkoapureiden regressiotestit tietovaraston
juuresta:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Toinen komento vaatii LibreOffice Calcin ja Popplerin. Se laskee
kertakäyttöisten työkirjakopioiden arvot uudelleen ja renderöi kaaviot; puuttuvat moottorit merkitään estyneiksi,
ei läpäistyiksi. Englanninkielinen työnkulku suorittaa tämän tarkistuksen yhdessä Linux-profiilissa ja
säilyttää sen tulosaineiston. Excel-käyttöliittymän läpikäynti on erillinen tarkistus.

Cosmos-validointi on valinnainen ja erillinen paikallisesta Python-profiilista. Sen
apuri ei luo Azure-tiliä. Varmista ensin valittu identiteetti ja
erillinen testikohde, käytä mahdollisimman rajattuja käyttöoikeuksia ja määritä
siivoukselle selkeä vastuuhenkilö. Älä suorita maksullisia pilvitestejä tai portaaliin kirjautumisia
tavallisissa pull request -töissä.

Offline-SDK-työ asentaa ja tarkistaa sekä ML- että Cosmos-profiilit ja
suorittaa sitten niiden sopimus- ja eristystestit ilman todennusta. ML:n live-tarjoilu
käyttää oppitunnin pisteytyssovitinta tarkistetussa, versioidussa etäympäristössä;
paikallinen SDK-profiili ei ole kyseinen tarjoilun suoritusympäristö. Tallenna todelliset kelvolliset ja
virheelliset HTTP-vastaukset ennen siivousta, älä vain asiakaspuolen poikkeuksia.

### Dokumentaation testaus

Tietovaraston juuresta:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Nämä tarkistukset käyttävät englanninkielistä luetteloa, säilyttävät generoidut käännöslohkot
ja tarkistavat paikalliset kohteet ja ankkurit. Markdown-tarkistukset kattavat myös juuritason
`AGENTS.md`. Ne eivät todista, että jokainen ulkoinen URL-osoite tai ylläpidetty palvelu on
käytettävissä. Tarkista oppijalle näkyvä renderöity dokumentti merkittävien
asettelu- tai sisältömuutosten jälkeen.

Käytä komentoa `npm run test:browser` varsinaisen verkkosivuston/tietovisapolun testaamiseen, ei vain tyhjän
selainsivun tarkistamiseen. Oppitunnilla 13 on erilliset graafin selaintestit. Käytä tarvittaessa
valitsinta `PUPPETEER_EXECUTABLE_PATH` tai
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` asennetun tuetun selaimen valitsemiseen.
Pidä sen hiekkalaatikko käytössä ja pysäytä vain testin luomat prosessit.

### Pull request -automaatio

`.github/workflows/english-curriculum-validation.yml` on ensisijainen
eri suoritusympäristöjen hyväksyntätyönkulku. `.github/workflows/curriculum-build-validation.yml`
ja `.github/workflows/codeql.yml` tarjoavat täydentäviä koonti-/tietoturvatarkistuksia.
Laajenna olemassa olevia töitä mahdollisuuksien mukaan sen sijaan, että toistaisit raskaita tarkistuksia.

- Pidä tavalliset pull request -tarkistukset toistettavina, ilman erityisoikeuksia ja
  Azure-tunnistetietoja tai maksullisten resurssien luontia.
- Kiinnitä kolmannen osapuolen actionien versiot tietovaraston nykyisen käytännön mukaisesti.
  Älä suorita pull requestin koodia erityisoikeudet antavalla `pull_request_target`
  tokenilla.
- Tallenna hyödylliset virhediagnostiikkatiedot ilman tunnistetietoja tai yksityisiä määritys-
  tietoja. Ohitettu tai estynyt suoritusympäristö ei ole hyväksytysti testattu suoritusympäristö.
- Lisää toiminnan korjaamisen yhteydessä siihen suoraan liittyvät regressiotestit. Ilmoita
  todellinen testattu revisio, ympäristö ja komennon tulos.

### Koodin laatutarkistukset

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Koodin tyyliohjeet

### Python (Jupyter-muistikirjat)

- Noudata Python-koodissa PEP 8 -tyyliohjeita
- Käytä selkeitä muuttujien nimiä, jotka kuvaavat analysoitavaa dataa
- Lisää ennen koodisoluja selittäviä Markdown-soluja
- Pidä koodisolut rajattuina yhteen käsitteeseen tai toimintoon
- Käytä pandas-kirjastoa datan käsittelyyn ja matplotlib-kirjastoa visualisointiin
- Yleinen tuontimalli:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Noudata olemassa olevia Vue.js 3 -komponenttimalleja ja parhaita käytäntöjä
- ESLint-määritys sijaitsee tiedostossa `quiz-app/eslint.config.js`
- Käytä Vuen yhden tiedoston komponentteja (.vue-tiedostot)
- Säilytä komponenttipohjainen arkkitehtuuri
- Suorita `npm run lint` ennen muutosten commitoimista

### Markdown-dokumentaatio

- Käytä selkeää otsikkohierarkiaa (# ## ### jne.)
- Lisää koodilohkoihin kielimääritykset
- Lisää kuville vaihtoehtoiset tekstit
- Linkitä aiheeseen liittyviin oppitunteihin ja resursseihin
- Pidä rivien pituudet luettavuuden kannalta kohtuullisina
- Määrittele uudet tekniset termit, selitä esimerkin merkitys ja yhdistä se
  edeltävään käsitteeseen. Suosi selkeää ja kannustavaa kieltä lupausten sijaan,
  jotka takaavat tarkkuuden tai tulokset.
- Johdattele uusien oppaiden osiot ennen luetteloita tai koodia. Kehitä koodi-
  esimerkkejä pienestä perustasta lisäämällä ensin yksi ajatus ja sitten uudelleenkäytettävä
  toiminto; selitä tuloste ja todennäköiset virheet.
- Säilytä hyödylliset otsikkoankkurit. Merkitse pseudokoodi ja historiallinen aineisto
  selkeästi ja pidä taulukoiden rivit sarakemäärittelyjen mukaisina.
- Päivitä `study_guide.md` ja `CHANGELOG.md` kun muutos vaikuttaa oppijan
  polkuun tai tuettuun oppimiskokemukseen.

### Tiedostojen järjestely

- Oppituntien sisältö numeroiduissa kansioissa (01-defining-data-science jne.)
- Ratkaisut erillisissä `solution/` -alikansioissa
- Käännökset noudattavat englanninkielistä rakennetta `translations/` -kansiossa
- Säilytä datatiedostot `data/` -kansiossa tai oppituntikohtaisissa kansioissa

## Koonti ja käyttöönotto

### Tietovisasovelluksen käyttöönotto

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Käyttöönotto Azure Static Web Appsissa

quiz-app voidaan ottaa käyttöön Azure Static Web Appsissa:

1. Luo Azure Static Web App -resurssi
2. Yhdistä GitHub-tietovarastoon
3. Määritä koontiasetukset:
   - Sovelluksen sijainti: `quiz-app`
   - Tulosteen sijainti: `dist`
4. Määritä ylläpidon työnkulku erikseen ja varmista käyttöön otettu syvälinkki

Validointityönkulut eivät itsessään määritä tuotantoylläpitoa.
Käytä asetusta `public/staticwebapp.config.json`; käytöstä poistumassa oleva `routes.json` ei ole
tuettu määritys. Nykyinen versionhallinnassa oleva `quiz-app/dist` on tarkoituksellinen
poikkeus generoituja tulosteita koskevaan sääntöön: koosta se lopullisista lähdemuutoksista,
älä koskaan kopioi hash-tunnisteella varustettua pakettia toisesta haarasta.

### Dokumentaatiosivusto

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Tämä tietovarasto ei sisällä kehityssäiliön määritystä
- Noudata ohjeita `INSTALLATION.md` käytettävissä olevassa Codespaces-ympäristössä
- Avaa tietovarasto Codespacessa GitHubin käyttöliittymän kautta
- Asenna kiinnitetyt Python- ja JavaScript-riippuvuudet erikseen

## Pull request -ohjeet

### Ennen lähettämistä

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### PR-otsikon muoto

- Käytä selkeitä ja kuvaavia otsikoita
- Muoto: `[Component] Brief description`
- Esimerkkejä:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Vaaditut tarkistukset

- Varmista, että kaikki koodi suoritetaan virheittä
- Varmista, että vertailumuistikirjat ja määritetyt harjoitusten valmistelusolut suoritetaan;
  säilytä tarkoitukselliset harjoitukset ja tarkasti määritellyt opetukseen liittyvät poikkeukset
- Varmista, että Vue.js-sovellukset koostuvat onnistuneesti
- Tarkista, että dokumentaation linkit toimivat
- Testaa tietovisasovellus, jos sitä on muutettu
- Varmista, että muut asiaan liittymättömät/generoidut käännökset pysyvät muuttumattomina
- Tarkista asiaankuuluvat R-, tietokanta-, laskentataulukko-, selain- ja pilvitestit erikseen;
  dokumentoi tarkistukset, joita ei voitu suorittaa, sen sijaan että väittäisit onnistuneen paikallisen ajon
  todistavan koko kurssin toimivuuden

### Osallistumisohjeet

- Noudata olemassa olevaa koodityyliä ja käytäntöjä
- Lisää monimutkaiseen logiikkaan selittäviä kommentteja
- Päivitä asiaankuuluva dokumentaatio
- Testaa muutokset tarvittaessa eri oppituntimoduuleissa
- Tutustu CONTRIBUTING.md-tiedostoon

## Lisähuomautukset

### Yleisesti käytetyt kirjastot

- **pandas**: Datan käsittely ja analysointi
- **numpy**: Numeerinen laskenta
- **matplotlib**: Datan visualisointi ja kuvaajien piirtäminen
- **seaborn**: Tilastollinen datan visualisointi (joillakin oppitunneilla)
- **scikit-learn**: Koneoppiminen (edistyneillä oppitunneilla)

### Datatiedostojen käsittely

- Datatiedostot sijaitsevat kansiossa `data/` tai oppituntikohtaisissa hakemistoissa
- Useimmat muistikirjat olettavat, että datatiedostot ovat suhteellisissa poluissa
- CSV-tiedostot ovat ensisijainen datamuoto
- Joillakin oppitunneilla käytetään JSON-muotoa ei-relationaalisen datan esimerkeissä

### Monikielinen tuki

- Yli 40 kielikäännöstä; Co-op Translatorin käyttöohjeet löytyvät repositoriosta
- Co-op Translatorin YAML-tiedosto on mallipohja/viite kohteessa
  `.github/PULL_REQUEST_TEMPLATE/`; se ei toimi kyseisestä hakemistosta
- Käännökset kansiossa `translations/` kielikoodeilla
- Tietovisan käännökset kansiossa `quiz-app/src/assets/translations/`

### Kehitysympäristön vaihtoehdot

1. **Paikallinen kehitys**: Asenna Python, Jupyter ja Node.js paikallisesti
2. **GitHub Codespaces**: Selaimessa toimiva kehitysympäristö, jossa käytetään kurssin nimenomaista asennusta
3. **Mukautetut säilöt**: Avustajien hallinnoimat ympäristöt; valmista Dev Container -määritystä ei ole
4. **Muut muistikirjapalvelut**: Valinnaisia ympäristöjä, jotka edellyttävät omia riippuvuus- ja suorituskykytarkistuksia

### Oppituntien sisältöä koskevat ohjeet

- Jokainen oppitunti on itsenäinen, mutta rakentuu aiemmin opittujen käsitteiden varaan
- Oppituntia edeltävät tietovisat testaavat aiempaa osaamista
- Oppitunnin jälkeiset tietovisat vahvistavat oppimista
- Tehtävät tarjoavat käytännön harjoittelua
- Sketchnotes-muistiinpanot tarjoavat visuaalisia yhteenvetoja

### Yleisten ongelmien vianmääritys

**Jupyter-ytimen ongelmat:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**npm-asennuksen virheet:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Tuontivirheet muistikirjoissa:**

- Varmista, että kaikki tarvittavat kirjastot on asennettu
- Käytä paikallisessa kurssiprofiilissa Python 3.12:ta tai 3.13:a; Azure ML:llä on erillinen riippuvuusprofiili
- Varmista, että virtuaaliympäristö on aktivoitu

**Docsify ei lataudu:**

- Varmista, että palvelin käynnistetään repositorion juuresta
- Tarkista, että `index.html` on olemassa
- Varmista, että verkkoyhteys toimii oikein (portti 3000)

### Suorituskykyä koskevia huomioita

- Suurten tietojoukkojen latautuminen muistikirjoihin voi kestää
- Visualisointien renderöinti voi olla hidasta monimutkaisille kuvaajille
- Vue.js-kehityspalvelin mahdollistaa kuuman uudelleenlatauksen nopeaa kehitystä varten
- Tuotantokoosteet on optimoitu ja pienennetty

### Tietoturvahuomautuksia

- Älä lisää arkaluonteisia tietoja tai tunnistetietoja versionhallintaan
- Suosi dokumentoitua Azure-todennustapaa, joka ei vaadi avainta. Älä lisää
  tilien tunnistetietoja, kirjautumistietoja, yksityisiä pakettivarastoja tai yhteys
  merkkijonoja esimerkkeihin, kuvakaappauksiin, muistikirjojen tulosteisiin tai julkisiin raportteihin.
- Azure-aiheiset oppitunnit saattavat edellyttää Azure-tilin tunnistetietoja
- Pidä riippuvuudet ajan tasalla tietoturvapäivityksiä varten

## Käännösten tekeminen

- Noudata ylläpitäjien käännösprosessia; älä ota käyttöön tai muuta
  käännösautomaatiota vain englanninkielisen päivityksen yhteydessä
- Manuaaliset korjaukset käännösten tarkkuuden parantamiseksi ovat tervetulleita
- Noudata olemassa olevaa käännöskansioiden rakennetta
- Päivitä tietovisalinkit sisältämään kieliparametri: `?loc=fr`
- Testaa käännetyt oppitunnit varmistaaksesi, että ne näkyvät oikein

## Aiheeseen liittyviä resursseja

- Opetussuunnitelma: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Opiskelijakeskus: https://learn.microsoft.com/training/student-hub/
- Oma Discord-kanava: https://aka.ms/foundry/discord
- Muut Microsoftin opetussuunnitelmat: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Projektin ylläpito

- Säännölliset päivitykset sisällön pitämiseksi ajantasaisena
- Yhteisön osallistuminen on tervetullutta
- Ongelmat seurataan GitHubissa
- Opetussuunnitelman ylläpitäjät tarkastavat PR:t
- Sisältö tarkistetaan ja päivitetään kuukausittain

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->