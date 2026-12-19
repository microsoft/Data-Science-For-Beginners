# AGENTS.md

## Pregled projekta

Data Science for Beginners je obsežen učni načrt za 10 tednov in 20 lekcij, ki so ga pripravili Microsoft Azure Cloud Advocates. Repozitorij je učni vir, ki s projektnimi lekcijami poučuje temeljne koncepte podatkovne znanosti, vključno z zvezki Jupyter, interaktivnimi kvizi in praktičnimi nalogami.

Za [study_guide.md](study_guide.md) za pot učenca,
[INSTALLATION.md](INSTALLATION.md) za podprta okolja,
[VALIDATION.md](VALIDATION.md) za preverjanja sprejemljivosti in
[CHANGELOG.md](CHANGELOG.md) za zgodovino osvežitev angleške različice.

**Ključne tehnologije:**

- **Zvezki Jupyter**: Glavni učni medij, ki uporablja Python 3
- **Knjižnice Python**: pandas, numpy, matplotlib za analizo in vizualizacijo podatkov
- **Vue.js 3 in Vite**: Aplikacija za kvize (mapa quiz-app)
- **Docsify**: Lokalno gostovanje dokumentacije; sredstva CDN še vedno zahtevajo dostop do omrežja
- **Node.js/npm**: Upravljanje paketov za komponente JavaScript
- **Markdown**: Vsa vsebina lekcij in dokumentacija
- **R in SQL**: Ločeni primeri R in vaje z relacijskimi podatki
- **Azure Machine Learning SDK v2**: Klasično strojno učenje s tabelaričnimi podatki; potrebna sta ločeno okolje Python in preverjanje storitve v živo

**Arhitektura:**

- Večjezični izobraževalni repozitorij z obsežnimi prevodi
- Strukturirano v module lekcij (od 1-Introduction do 6-Data-Science-In-Wild)
- Vsaka lekcija vključuje README, zvezke, naloge in kvize
- Samostojna aplikacija za kvize Vue.js za preverjanja pred/lekcijo in po njej
- GitHub Codespaces lahko uporabite po dokumentirani nastavitvi; konfiguracija Dev Container ni vključena v repozitorij

## Obseg in varnost

Pri delu z angleškim učnim načrtom spreminjajte avtorsko izvorno vsebino, ne ustvarjenih
prevodov. `scripts/english-manifest.json` določa popis izvornih datotek.
Vključuje `quiz-app/src/assets/translations/en` kot izrecno izjemo od
izključitve imenika s prevodi.

- Ohranite vsa druga drevesa prevodov, lokalizirane zvezke in ustvarjene bloke
  CO-OP TRANSLATOR v korenskih dokumentih.
- Ohranite vrstni red 20 lekcij, identifikatorje kvizov in namerne TODO-je za učence.
  Vaje ne spreminjajte v dokončano rešitev zgolj zato, da bi bili testi uspešni.
- Ohranite klasično Azure Machine Learning v lekcijah 18–19. Povezani učni načrti Foundry ali
  generativne umetne inteligence so neobvezne razširitve, ne nadomestne platforme.
- V poverilnice, nastavitve, vezane na račun, nabore podatkov, ustvarjene s testom,
  prenose modelov in izhode izvedenih zvezkov ne vključujte v objave.
- Uporabljajte samo izrecno odobrene vire Azure. Pred preskusom v živo izberite račun,
  naročnino, regijo in lastništvo virov; za uspešno izvedbo ne
  oslabite preverjanja pristnosti, pravilnikov ali nastavitev virov v skupni rabi.

## Ukazi za nastavitev

### Nastavitev repozitorija

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Nastavitev okolja Python

Lokalni učni profil podpira Python 3.12 in 3.13. CI preverja tudi
točno osnovno različico CPython 3.13.5; to je starejši cilj ponovljivosti, ne
priporočilo, naj se izogibate poznejšim varnostnim popravkom. Ne mešajte lokalnega in Azure
profilov odvisnosti ML.

V lupini PowerShell lahko uporabljate okolje, ne da bi spreminjali pravilnik aktivacije:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Za druge lupine upoštevajte navodila za aktivacijo v `INSTALLATION.md`.
Spodnji ukazi predpostavljajo, da je predvideno okolje aktivno; sicer uporabite njegovo
polno pot do tolmača. Obravnavajte `requirements.in` kot specifikacijo neposrednih odvisnosti,
in `requirements.txt` kot razrešeni profil. Spremembe odvisnosti
preizkusite, namesto da bi pripete različice zamenjali z neomejenimi `latest` namestitvami.

### Nastavitev aplikacije za kvize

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

Uporabite izdajo Node.js, ki ustreza polju `engines` projekta. Vitejev
razvojni URL je običajno `http://localhost:5173`; če so vrata zasedena, uporabite naslov, ki ga izpiše
strežnik.

### Strežnik dokumentacije Docsify

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Nastavitev projektov za vizualizacijo

Za projekte vizualizacije, kot je meaningful-visualizations, (lekcija 13):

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

Lekcija 13 zaradi obstoječe komponente grafov namenoma uporablja združljivostno gradnjo Vue. Ohranite
in `vue` različici usklajeni ter po spremembah odvisnosti ali komponent zaženite `@vue/compat` preizkuse delovanja grafov.
Preizkusi

## Potek dela pri razvoju

### Delo z zvezki Jupyter

1. Zaženite Jupyter v korenu repozitorija: `jupyter notebook`
2. Pomaknite se do želene mape lekcije
3. Odprite `.ipynb` datoteke za reševanje vaj
4. Upoštevajte deklarirani delovni imenik zvezka in poti do podpornih podatkov
5. Večina zvezkov uporablja pandas, numpy in matplotlib – poskrbite, da so nameščeni

### Struktura lekcije

Vsaka lekcija običajno vsebuje:

- `README.md` - Glavno vsebino lekcije s teorijo in primeri
- `notebook.ipynb` - Praktične vaje v zvezku Jupyter
- `assignment.ipynb` ali `assignment.md` - Vaje za utrjevanje
- `solution/` mapa – zvezki z rešitvami in koda
- `images/` mapa – podporno vizualno gradivo

### Razvoj aplikacije za kvize

- Aplikacija Vue.js 3 z vročim ponovnim nalaganjem Vite med razvojem
- Kvizi so shranjeni v `quiz-app/src/assets/translations/`
- Vsak jezik ima svojo mapo za prevode (en, fr, es itd.)
- Številčenje kvizov se začne z 0 in sega do 39 (Skupaj 40 kvizov)

### Dodajanje prevodov

- Prevodi spadajo v mapo `translations/` v korenu repozitorija
- Struktura vsakega jezika v celoti odraža strukturo angleških lekcij
- Konfiguracija Co-op Translator, vključena v repozitorij, je v mapi
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, ne gre za aktiven potek dela.
  Pred ponovnim ustvarjanjem vsebine se pozanimajte o postopku prevajanja pri vzdrževalcih.
- Spremembe prevodov so ločena naloga: preberite datoteko `AGENTS.md`
  za ta jezik in ohranite ustvarjeno strukturo. Ne vključujte jih v osvežitev
  samo angleške vsebine.

## Navodila za testiranje

### Testiranje aplikacije za kvize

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

### Testiranje zvezkov

- Zaženite `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` iz korena repozitorija; izhodni imenik mora biti zunaj delovne kopije
- Angleški popis sredstev ohranite v `scripts/python-assets.json` aktualnem stanju
- Ohranite namerne TODO-je za učence in ozko opredeljene učne izjeme
- Preverite, ali so podatkovne datoteke dostopne in se izhodi pravilno ustvarijo
- Preverite, ali se vizualizacije pravilno izrišejo
- Zaženite `python -m unittest discover -s scripts -p "test_*.py"` za uvodne primere in zaščitne mehanizme zaganjalnika
- Poti R, preglednic, brskalnika in Azure v živo preverite ločeno; glejte `VALIDATION.md`
- Lokalni zaganjalnik zvezkov sredstva ločenih profilov označi kot blokirana, namesto da bi izvajal
  plačljive storitve. Običajen uspeh v lokalnem obsegu ne pomeni, da je uspešen celoten tečaj. Uporabite
  samo `--require-all` če so na voljo vsi zahtevani profili
  .

### Testiranje preglednic in zbirk podatkov

Lokalne regresijske teste za pomočnike pri delu z zbirkami podatkov in preglednicami zaženite iz
korena repozitorija:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Drugi ukaz zahteva LibreOffice Calc in Poppler. Ponovno izračuna
začasne kopije delovnih zvezkov in izriše grafikone; če mehanizmi manjkajo, so preverjanja blokirana,
ne uspešna. Angleški potek dela ta vrata preverja v enem profilu Linux in
shrani dokaze o preverjanju. Postopek v uporabniškem vmesniku Excela je ločeno preverjanje.

Preverjanje Cosmos je neobvezno in ločeno od lokalnega profila Python. Njegov
pomožni program ne ustvari računa Azure. Najprej preverite izbrano identiteto in
namenski cilj testiranja, uporabite najmanjši potreben obseg dostopa ter določite izrecnega
skrbnika za čiščenje. Plačljivih preskusov v oblaku ali postopkov prijave na portal ne izvajajte
v običajnih opravilih zahtev za združitev.

Opravilo SDK brez povezave namesti in preveri profila ML in Cosmos, nato pa
brez preverjanja pristnosti izvede teste pogodb in izolacije. Streženje ML v živo
uporablja prilagojevalnik točkovanja lekcije v pregledanem oddaljenem okolju z določeno različico;
lokalni profil SDK ni takšno okolje za streženje. Pred čiščenjem zabeležite dejanske veljavne in
nepravilno oblikovane odgovore HTTP, ne zgolj izjem na strani odjemalca.

### Testiranje dokumentacije

Iz korena repozitorija:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Ta preverjanja uporabljajo angleški popis, ohranijo ustvarjene bloke prevodov
ter preverijo lokalne cilje in sidra. Preverjanja Markdown zajemajo tudi korensko
`AGENTS.md`datoteko. Ne dokazujejo, da so na voljo vsi zunanji URL-ji ali gostovane storitve
. Po večjih spremembah postavitve ali vsebine preglejte upodobljeni dokument
za učence.

Uporabite `npm run test:browser` za dejansko spletno mesto in/potek kviza, ne le prazne
strani brskalnika. Lekcija 13 ima ločene brskalniške teste grafov. Po potrebi
uporabite `PUPPETEER_EXECUTABLE_PATH` ali
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` za izbiro nameščenega podprtega brskalnika.
Peskovnik naj ostane omogočen; ustavite samo procese, ki jih je ustvaril test.

### Avtomatizacija zahtev za združitev

`.github/workflows/english-curriculum-validation.yml` je glavni
potek dela za preverjanje sprejemljivosti v različnih izvajalnih okoljih. `.github/workflows/curriculum-build-validation.yml`
in `.github/workflows/codeql.yml` zagotavljata dopolnilna preverjanja gradnje in/varnosti.
Kjer je praktično, razširite obstoječa opravila, namesto da podvajate draga preverjanja.

- Običajna preverjanja zahtev za združitev naj bodo ponovljiva, brez povišanih pravic in brez
  poverilnic Azure ali plačljivega zagotavljanja virov.
- Dejanja drugih ponudnikov pripnite skladno z obstoječo prakso repozitorija.
  Ne izvajajte kode iz zahteve za združitev z žetonom s povišanimi `pull_request_target`
  pravicami.
- Naložite uporabne diagnostične podatke o napakah, vendar brez poverilnic ali zasebnih podrobnosti
  nastavitve. Preskočeno ali blokirano izvajalno okolje ne šteje kot uspešno.
- Pri odpravljanju napak dodajte neposredno povezane regresijske teste. Navedite
  dejansko preizkušeno revizijo, okolje in rezultat ukaza.

### Preverjanja kakovosti kode

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Smernice za slog kode

### Python (Zvezki Jupyter)

- Pri pisanju kode Python upoštevajte smernice sloga PEP 8
- Uporabljajte jasna imena spremenljivk, ki pojasnjujejo analizirane podatke
- Pred celicami s kodo dodajte celice Markdown z razlagami
- Celice s kodo naj se osredotočajo na posamezne koncepte ali operacije
- Za obdelavo podatkov uporabljajte pandas, za vizualizacijo pa matplotlib
- Pogost vzorec uvoza:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Upoštevajte obstoječe vzorce komponent Vue.js 3 in dobre prakse
- Konfiguracija ESLint v `quiz-app/eslint.config.js`
- Uporabljajte enodatotečne komponente Vue (.vue datoteke)
- Ohranite arhitekturo, ki temelji na komponentah
- Pred oddajo sprememb zaženite `npm run lint` spremembe

### Dokumentacija Markdown

- Uporabljajte jasno hierarhijo naslovov (# ## ### itd.)
- Kodnim blokom dodajte označbe jezika
- Slikam dodajte nadomestno besedilo
- Povezujte sorodne lekcije in vire
- Zaradi berljivosti naj bodo vrstice primerno kratke
- Opredelite nove tehnične izraze, pojasnite, zakaj je primer pomemben, in ga povežite
  s predhodnim konceptom. Namesto obljub o zagotovljeni natančnosti ali rezultatih
  raje uporabite jasen in spodbuden jezik.
- V novih učnih vodnikih naj bodo razdelki predstavljeni pred seznami ali kodo. Primeri kode naj
  rastejo od majhnega temelja do ene dodane zamisli in nato do ponovno uporabne
  operacije; pojasnite izhod in verjetne napake.
- Ohranite uporabna sidra naslovov. Psevdokodo in zgodovinsko gradivo
  jasno označite, vrstice tabel pa poravnajte z definicijami stolpcev.
- Posodobite `study_guide.md` in `CHANGELOG.md` kadar sprememba vpliva na pot učenca
  ali podprto učno izkušnjo.

### Organizacija datotek

- Vsebina lekcij v oštevilčenih mapah (01-defining-data-science itd.)
- Rešitve v namenskih `solution/` podmapah
- Prevodi zrcalijo angleško strukturo v `translations/` mapi
- Podatkovne datoteke hranite v `data/` ali mapah, specifičnih za posamezno lekcijo

## Gradnja in uvajanje

### Uvajanje aplikacije za kvize

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Uvajanje v Azure Static Web Apps

Aplikacijo quiz-app je mogoče uvesti v Azure Static Web Apps:

1. Ustvarite vir Azure Static Web App
2. Povežite repozitorij GitHub
3. Nastavite gradbene nastavitve:
   - Mesto aplikacije: `quiz-app`
   - Mesto izhoda: `dist`
4. Potek gostovanja nastavite ločeno in preverite globoko povezavo do uvedene vsebine

Poteki preverjanja sami ne nastavljajo gostovanja za produkcijo.
Uporabite `public/staticwebapp.config.json`; zastareli `routes.json` ni
podprta konfiguracija. Obstoječa sledena datoteka `quiz-app/dist` je namerna
izjema od pravila o ustvarjenih izhodih: ponovno jo zgradite iz končnih sprememb izvorne kode,
nikoli pa ne kopirajte zbirke z zgoščenimi imeni iz druge veje.

### Spletno mesto dokumentacije

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Ta repozitorij ne vključuje konfiguracije razvojnega vsebnika
- Upoštevajte `INSTALLATION.md` v razpoložljivem okolju Codespaces
- Odprite repozitorij v Codespace prek uporabniškega vmesnika GitHub
- Izrecno namestite pripete odvisnosti Python in JavaScript

## Smernice za zahteve za združitev

### Pred oddajo

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Oblika naslova PR

- Uporabljajte jasne, opisne naslove
- Oblika: `[Component] Brief description`
- Primeri:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Obvezna preverjanja

- Zagotovite, da se vsa koda izvaja brez napak
- Preverite, ali se referenčni zvezki in deklarirane celice za nastavitev vaj izvajajo;
  ohranite namerne vaje in ozko opredeljene učne izjeme
- Potrdite, da se aplikacije Vue.js uspešno zgradijo
- Preverite, ali povezave v dokumentaciji delujejo
- Če ste spremenili aplikacijo za kvize, jo preizkusite
- Preverite, ali so nepovezani/ustvarjeni prevodi ostali nespremenjeni
- Ločeno preverite ustrezna vrata za R, zbirke podatkov, preglednice, brskalnik in oblak;
  nedostopna preverjanja dokumentirajte, namesto da bi trdili, da uspešen lokalni zagon
  dokazuje delovanje celotnega tečaja

### Smernice za prispevke

- Upoštevajte obstoječi slog in vzorce kode
- Za zapleteno logiko dodajte pojasnjevalne komentarje
- Posodobite ustrezno dokumentacijo
- Če je primerno, spremembe preizkusite v različnih modulih lekcij
- Preglejte datoteko CONTRIBUTING.md

## Dodatne opombe

### Pogosto uporabljene knjižnice

- **pandas**: Obdelava in analiza podatkov
- **numpy**: Numerično računanje
- **matplotlib**: Vizualizacija podatkov in risanje grafov
- **seaborn**: Statistična vizualizacija podatkov (nekaterih lekcij)
- **scikit-learn**: Strojno učenje (naprednih lekcij)

### Delo s podatkovnimi datotekami

- Podatkovne datoteke so v `data/` mapi ali imenikih posameznih lekcij
- Večina zvezkov pričakuje podatkovne datoteke na relativnih poteh
- Glavna oblika podatkovnih datotek je CSV
- Nekatere lekcije uporabljajo JSON za primere podatkov, ki niso relacijski

### Večjezična podpora

- Več kot 40 jezikovnih prevodov z navodili za Co-op Translator v repozitoriju
- YAML za Co-op Translator je predloga za/referenco v
  `.github/PULL_REQUEST_TEMPLATE/`; ne izvaja se iz tega imenika
- Prevodi v `translations/` mapi z jezikovnimi kodami
- Prevodi kvizov v `quiz-app/src/assets/translations/`

### Možnosti razvojnega okolja

1. **Lokalni razvoj**: Lokalno namestite Python, Jupyter in Node.js
2. **GitHub Codespaces**: Razvoj v brskalniku z izrecno nastavitvijo tečaja
3. **Prilagojeni vsebniki**: Okolja, ki jih upravljajo sodelavci; konfiguracija Dev Container ni na voljo
4. **Druga okolja za gostovanje zvezkov**: Izbirna okolja, ki zahtevajo lastno preverjanje odvisnosti in izvajanja

### Smernice za vsebino lekcij

- Vsaka lekcija je samostojna, vendar nadgrajuje prejšnje koncepte
- Kvizi pred lekcijo preverjajo predznanje
- Kvizi po lekciji utrjujejo znanje
- Naloge omogočajo praktično vadbo
- Sketchnotes ponujajo vizualne povzetke

### Odpravljanje pogostih težav

**Težave z jedrom Jupyter:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Neuspešna namestitev npm:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Napake pri uvažanju v zvezkih:**

- Preverite, ali so nameščene vse zahtevane knjižnice
- Za lokalni profil tečaja uporabite Python 3.12 ali 3.13; Azure ML ima ločen profil odvisnosti
- Prepričajte se, da je navidezno okolje aktivirano

**Docsify se ne naloži:**

- Preverite, ali strežete iz korenske mape repozitorija
- Preverite, ali `index.html` obstaja
- Prepričajte se, da imate ustrezen dostop do omrežja (vrata 3000)

### Upoštevanje zmogljivosti

- Nalaganje velikih naborov podatkov v zvezke lahko traja nekaj časa
- Izrisovanje zahtevnih vizualizacij je lahko počasno
- Razvojni strežnik Vue.js omogoča sprotno osveževanje za hitrejše delo
- Produkcijske gradnje so optimizirane in pomanjšane

### Varnostne opombe

- V repozitorij ne objavljajte občutljivih podatkov ali poverilnic
- Raje uporabite dokumentirano pot preverjanja pristnosti Azure brez ključa. Ne vnašajte
  identitet računov, poverilnic, zasebnih virov paketov ali nizov
  povezav v primere, posnetke zaslona, izhode zvezkov ali javna poročila.
- Lekcije, povezane z Azure, lahko zahtevajo poverilnice računa Azure
- Za varnostne popravke posodabljajte odvisnosti

## Prispevanje k prevodom

- Upoštevajte postopek prevajanja vzdrževalcev; ne aktivirajte ali spreminjajte
  avtomatizacije prevajanja v okviru osveževanja, ki zajema samo angleščino
- Ročni popravki za večjo natančnost prevodov so dobrodošli
- Upoštevajte obstoječo strukturo map za prevode
- Posodobite povezave do kvizov tako, da vključujejo jezikovni parameter: `?loc=fr`
- Preverite, ali so prevedene lekcije pravilno prikazane

## Sorodni viri

- Glavni učni načrt: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Središče za študente: https://learn.microsoft.com/training/student-hub/
- Namenski kanal Discord: https://aka.ms/foundry/discord
- Drugi učni načrti Microsofta: ML za začetnike, AI za začetnike, spletni razvoj za začetnike

## Vzdrževanje projekta

- Redne posodobitve za ohranjanje aktualnosti vsebine
- Prispevki skupnosti so dobrodošli
- Težave se spremljajo na GitHubu
- Zahteve za združitev pregledajo vzdrževalci učnega načrta
- Mesečni pregledi in posodobitve vsebine

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->