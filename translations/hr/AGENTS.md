# AGENTS.md

## Pregled projekta

Data Science for Beginners sveobuhvatan je kurikulum od 10 tjedana i 20 lekcija koji su izradili Microsoft Azure Cloud Advocates. Repozitorij je obrazovni resurs koji poučava temeljne koncepte znanosti o podacima kroz lekcije temeljene na projektima, uključujući Jupyterove bilježnice, interaktivne kvizove i praktične zadatke.

Upotrijebite [study_guide.md](study_guide.md) za put učenja,
[INSTALLATION.md](INSTALLATION.md) za podržana okruženja,
[VALIDATION.md](VALIDATION.md) za provjere prihvaćanja i
[CHANGELOG.md](CHANGELOG.md) za povijest osvježavanja engleske verzije.

**Ključne tehnologije:**

- **Jupyterove bilježnice**: Glavni medij za učenje s pomoću Pythona 3
- **Pythonove biblioteke**: pandas, numpy, matplotlib za analizu i vizualizaciju podataka
- **Vue.js 3 i Vite**: Aplikacija za kvizove (mapa quiz-app)
- **Docsify**: Lokalno posluživanje dokumentacije; resursi CDN-a i dalje zahtijevaju pristup mreži
- **Node.js/npm**: Upravljanje paketima za JavaScript komponente
- **Markdown**: Sav sadržaj lekcija i dokumentacija
- **R i SQL**: Zasebni primjeri u R-u i lokalne vježbe s relacijskim podacima
- **Azure Machine Learning SDK v2**: Klasično strojno učenje s tabličnim podacima; potreban je zaseban Pythonov okoliš i provjera aktivne usluge

**Arhitektura:**

- Višejezični obrazovni repozitorij s opsežnim prijevodima
- Organizirano u module lekcija (od 1-Introduction do 6-Data-Science-In-Wild)
- Svaka lekcija sadrži README, bilježnice, zadatke i kvizove
- Samostalna aplikacija za kvizove Vue.js prije/i nakon lekcije
- GitHub Codespaces može se upotrebljavati nakon dokumentiranog postavljanja; konfiguracija Dev Containera nije uključena u repozitorij

## Opseg i sigurnost

Za rad na engleskom kurikulumu mijenjajte izvorne materijale, a ne generirane
prijevode. `scripts/english-manifest.json` određuje popis izvora.
Uključuje `quiz-app/src/assets/translations/en` kao izričitu iznimku od
isključivanja direktorija prijevoda.

- Sačuvajte sva ostala stabla prijevoda, lokalizirane bilježnice i generirane
  blokove CO-OP TRANSLATOR-a u dokumentima u korijenu.
- Zadržite redoslijed svih 20 lekcija, identifikatore kvizova i namjerne TODO stavke za polaznike.
  Nemojte pretvarati vježbu u dovršeno rješenje kako biste dobili uspješan test.
- Zadržite klasični Azure Machine Learning u lekcijama 18–19. Povezani Foundry ili
  kurikulumi generativne umjetne inteligencije neobavezna su proširenja, a ne zamjenske platforme.
- Nemojte uključivati vjerodajnice, postavljanje specifično za račun, skupove podataka koje generira test,
  preuzimanja modela ni izlaze izvršenih bilježnica u predaje.
- Upotrebljavajte samo izričito ovlaštene resurse Azurea. Prije aktivnog testa odaberite račun,
  pretplatu, regiju i vlasništvo nad resursima; nemojte
  oslabiti autentifikaciju, pravila ni postavke zajedničkih resursa da bi test prošao.

## Naredbe za postavljanje

### Postavljanje repozitorija

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Postavljanje Pythonova okruženja

Lokalni nastavni profil podržava Python 3.12 i 3.13. CI provjerava i
točnu osnovnu verziju CPython 3.13.5; to je stariji cilj ponovljivosti, a ne
preporuka da se izbjegavaju novije sigurnosne zakrpe. Nemojte miješati lokalne profile i profile ovisnosti za Azure
ML-a.

U PowerShellu se okruženje može upotrebljavati bez promjene pravila aktivacije:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Za druge ljuske slijedite upute za aktivaciju u `INSTALLATION.md`.
Naredbe u nastavku pretpostavljaju da je željeno okruženje aktivno; u suprotnom upotrijebite njegovu
punu putanju do interpretera. Tretirajte `requirements.in` kao specifikaciju izravnih ovisnosti, a
kao `requirements.txt` razriješeni profil. Testirajte promjene ovisnosti umjesto da zamijenite fiksirane verzije neograničenim
instalacijama. `latest` instalacijama.

### Postavljanje aplikacije za kvizove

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

Upotrijebite izdanje Node.js koje zadovoljava polje `engines` u projektu. Viteova
razvojna adresa obično je `http://localhost:5173`; ako je priključak zauzet, upotrijebite adresu koju ispiše
poslužitelj.

### Poslužitelj dokumentacije Docsify

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Postavljanje projekata vizualizacije

Za projekte vizualizacije kao što je meaningful-visualizations (lekcija 13):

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

Lekcija 13 namjerno upotrebljava Vueovu međuverziju kompatibilnosti za postojeću komponentu
grafa. Zadržite `vue` i `@vue/compat` verzije usklađenima te testirajte ponašanje grafa
nakon promjena ovisnosti ili komponenti.

## Tijek rada za razvoj

### Rad s Jupyterovim bilježnicama

1. Pokrenite Jupyter iz korijena repozitorija: `jupyter notebook`
2. Dođite do željene mape lekcije
3. Otvorite `.ipynb` datoteke kako biste radili na vježbama
4. Slijedite deklarirani radni direktorij bilježnice i putanje do pratećih podataka
5. Većina bilježnica upotrebljava pandas, numpy i matplotlib — provjerite jesu li instalirani

### Struktura lekcija

Svaka lekcija obično sadrži:

- `README.md` - Glavni sadržaj lekcije s teorijom i primjerima
- `notebook.ipynb` - Praktične vježbe u Jupyterovim bilježnicama
- `assignment.ipynb` ili `assignment.md` - Vježbe za samostalan rad
- `solution/` mapa — bilježnice s rješenjima i kod
- `images/` mapa — popratni vizualni materijali

### Razvoj aplikacije za kvizove

- Aplikacija Vue.js 3 s ponovnim učitavanjem tijekom razvoja koje omogućuje Vite
- Kvizovi pohranjeni u `quiz-app/src/assets/translations/`
- Svaki jezik ima vlastitu mapu prijevoda (en, fr, es itd.)
- Numeriranje kvizova počinje od 0 i ide do 39 (ukupno 40 kvizova)

### Dodavanje prijevoda

- Prijevodi se nalaze u mapi `translations/` u korijenu repozitorija
- Svaki jezik ima potpunu strukturu lekcija preslikanu iz engleske verzije
- Konfiguracija Co-op Translatora uključena u repozitorij nalazi se u
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, a ne predstavlja aktivni tijek rada.
  Prije ponovnog generiranja sadržaja provjerite postupak prevođenja kod održavatelja.
- Promjene prijevoda zaseban su zadatak: pročitajte datoteku `AGENTS.md`
  za taj jezik i sačuvajte generiranu strukturu. Nemojte ih uključivati u osvježavanje
  samo engleske verzije.

## Upute za testiranje

### Testiranje aplikacije za kvizove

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

### Testiranje bilježnica

- Pokrenite `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` iz korijena repozitorija; izlazni direktorij mora biti izvan radnog stabla
- Popis resursa engleske verzije držite `scripts/python-assets.json` ažurnim
- Sačuvajte namjerne TODO stavke za polaznike i usko definirane nastavne iznimke
- Provjerite jesu li podatkovne datoteke dostupne i jesu li izlazi ispravno generirani
- Provjerite prikazuju li se vizualizacije ispravno
- Pokrenite `python -m unittest discover -s scripts -p "test_*.py"` za uvodne primjere i zaštitne mjere pokretača
- Zasebno provjerite tijekove rada za R, proračunske tablice, preglednik i aktivni Azure; pogledajte `VALIDATION.md`
- Lokalni pokretač bilježnica označava resurse zasebnih profila kao blokirane
  umjesto da izvršava plaćene usluge. Uspjeh u uobičajenom lokalnom opsegu nije
  uspjeh za cijeli tečaj. Upotrijebite `--require-all` samo kada su dostupni svi potrebni profili
  .

### Testiranje proračunskih tablica i baza podataka

Pokrenite lokalne regresijske testove pomoćnih alata za bazu podataka i proračunske tablice iz
korijena repozitorija:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Druga naredba zahtijeva LibreOffice Calc i Poppler. Ponovno izračunava
privremene kopije radnih knjiga i prikazuje grafikone; nedostajući mehanizmi označavaju se kao blokirani,
a ne kao uspješni. Engleski tijek rada pokreće ovaj prolaz u jednom Linux profilu i
čuva njegove dokaze. Prolazak kroz Excelovo korisničko sučelje zasebna je provjera.

Provjera Cosmosa nije obavezna i odvojena je od lokalnog Pythonova profila. Pomoćni alat
ne dodjeljuje Azure račun. Najprije provjerite odabrani identitet i
namjensko testno odredište, upotrijebite najmanje potrebne ovlasti i izričito
odredite tko je odgovoran za čišćenje. Nemojte pokretati plaćene testove u oblaku ni tijekove prijave na portal iz
uobičajenih poslova za zahtjeve za povlačenje.

Izvanmrežni posao SDK-a instalira i provjerava profile ML-a i Cosmosa, a zatim
pokreće njihove testove ugovora i izolacije bez autentifikacije. Posluživanje ML-a uživo
upotrebljava prilagodnik bodovanja iz lekcije u pregledanom udaljenom okruženju s verzijama;
lokalni profil SDK-a nije to okruženje za posluživanje. Zabilježite stvarne valjane i
neispravne HTTP odgovore prije čišćenja, a ne samo iznimke na strani klijenta.

### Testiranje dokumentacije

Iz korijena repozitorija:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Ove provjere upotrebljavaju engleski popis izvora, čuvaju generirane blokove prijevoda
te provjeravaju lokalna odredišta i sidra. Provjere Markdowna obuhvaćaju i korijenski
`AGENTS.md`. One ne potvrđuju dostupnost svakog vanjskog URL-a ni hostane usluge.
Nakon značajnijih promjena izgleda ili sadržaja pregledajte prikazani dokument
namijenjen polaznicima.

Upotrijebite `npm run test:browser` za stvarnu web-stranicu/i tijek kviza, a ne samo praznu
stranicu preglednika. Lekcija 13 ima zasebne testove grafa u pregledniku. Kada je prikladno,
upotrijebite `PUPPETEER_EXECUTABLE_PATH` ili
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` za odabir instaliranog podržanog preglednika.
Ostavite njegovu izolaciju uključenu i zaustavite samo procese koje je pokrenuo test.

### Automatizacija zahtjeva za povlačenje

`.github/workflows/english-curriculum-validation.yml` primarni je tijek rada za
provjeru prihvaćanja u više izvođenja. `.github/workflows/curriculum-build-validation.yml`
i `.github/workflows/codeql.yml` pružaju dopunske provjere izgradnje/i sigurnosti.
Kad je izvedivo, proširite postojeće poslove umjesto da duplicirate skupe provjere.

- Uobičajene provjere zahtjeva za povlačenje neka budu ponovljive, bez povlastica i bez
  Azureovih vjerodajnica ili plaćenog dodjeljivanja resursa.
- Fiksirajte verzije akcija trećih strana prema postojećoj praksi repozitorija.
  Nemojte izvršavati kod zahtjeva za povlačenje s ovlaštenim `pull_request_target`
  tokenom.
- Prenesite korisne dijagnostičke podatke o pogreškama bez vjerodajnica i pojedinosti privatnog postavljanja
  . Preskočeno ili blokirano izvođenje nije uspješno izvođenje.
- Pri ispravljanju ponašanja dodajte izravno povezane regresijske testove. Navedite
  stvarnu testiranu reviziju, okruženje i rezultat naredbe.

### Provjere kvalitete koda

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Smjernice za stil koda

### Python (Jupyterove bilježnice)

- Slijedite smjernice za stil PEP 8 u Pythonovu kodu
- Upotrebljavajte jasne nazive varijabli koji objašnjavaju podatke koji se analiziraju
- Uključite Markdown ćelije s objašnjenjima prije ćelija s kodom
- Neka se ćelije s kodom usredotoče na pojedine koncepte ili operacije
- Za obradu podataka upotrebljavajte pandas, a za vizualizaciju matplotlib
- Uobičajeni obrazac uvoza:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Slijedite postojeće obrasce komponenti Vue.js 3 i najbolje prakse
- Konfiguracija ESLinta u `quiz-app/eslint.config.js`
- Upotrebljavajte Vueove jedinstvene datoteke komponenti (.vue datoteke)
- Održavajte arhitekturu temeljenu na komponentama
- Pokrenite `npm run lint` prije predaje promjena

### Dokumentacija u Markdownu

- Upotrebljavajte jasnu hijerarhiju naslova (# ## ### itd.)
- Uključite blokove koda s oznakama jezika
- Dodajte alternativni tekst slikama
- Povezujte povezane lekcije i resurse
- Radi čitljivosti održavajte razumnu duljinu redaka
- Definirajte nove tehničke pojmove, objasnite važnost primjera i povežite ga
  s prethodnim konceptom. Dajte prednost jasnom i ohrabrujućem jeziku pred obećanjima
  zajamčene točnosti ili rezultata.
- U novim vodičima za učenje uvedite odjeljke prije popisa ili koda. Razvijajte primjere
  koda od jednostavnih temelja prema jednoj dodanoj ideji, a zatim do operacije
  koja se može ponovno upotrijebiti; objasnite izlaz i vjerojatne pogreške.
- Sačuvajte korisna sidra naslova. Jasno označite pseudokod i povijesni sadržaj
  te poravnajte retke tablica s definicijama njihovih stupaca.
- Ažurirajte `study_guide.md` i `CHANGELOG.md` ako promjena utječe na put polaznika
  ili podržano iskustvo učenja.

### Organizacija datoteka

- Sadržaj lekcija u numeriranim mapama (01-defining-data-science itd.)
- Rješenja u namjenskim `solution/` podmapama
- Prijevodi preslikavaju englesku strukturu u `translations/` mapu
- Podatkovne datoteke smjestite u `data/` ili mape specifične za lekciju

## Izgradnja i implementacija

### Implementacija aplikacije za kvizove

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Implementacija na Azure Static Web Apps

Aplikaciju quiz-app moguće je implementirati na Azure Static Web Apps:

1. Stvorite resurs Azure Static Web App
2. Povežite ga s GitHub repozitorijem
3. Konfigurirajte postavke izgradnje:
   - Lokacija aplikacije: `quiz-app`
   - Lokacija izlaza: `dist`
4. Zasebno konfigurirajte tijek rada za hosting i provjerite dubinsku poveznicu nakon implementacije

Tijekovi rada za provjeru valjanosti sami po sebi ne konfiguriraju produkcijski hosting.
Upotrijebite `public/staticwebapp.config.json`; zastarjeli `routes.json` nije podržana
konfiguracija. Postojeći praćeni `quiz-app/dist` namjerna je
iznimka od pravila za generirani izlaz: ponovno ga izradite iz konačnih izvornih promjena,
nikada nemojte kopirati raspršeni paket iz druge grane.

### Web-mjesto dokumentacije

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Ovaj repozitorij ne sadrži konfiguraciju dev containera
- Slijedite `INSTALLATION.md` u dostupnom okruženju Codespaces
- Otvorite repozitorij u Codespaceu putem korisničkog sučelja GitHuba
- Izričito instalirajte fiksirane ovisnosti za Python i JavaScript

## Smjernice za zahtjeve za povlačenje

### Prije slanja

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Format naslova PR-a

- Upotrebljavajte jasne i opisne naslove
- Format: `[Component] Brief description`
- Primjeri:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Obavezne provjere

- Provjerite radi li sav kod bez pogrešaka
- Provjerite mogu li se izvršiti referentne bilježnice i deklarirane ćelije za postavljanje vježbi;
  sačuvajte namjerne vježbe i usko definirane nastavne iznimke
- Potvrdite da se aplikacije Vue.js uspješno izgrađuju
- Provjerite rade li poveznice u dokumentaciji
- Testirajte aplikaciju za kvizove ako je mijenjana
- Provjerite da nepovezani/generirani prijevodi ostanu nepromijenjeni
- Zasebno provjerite relevantne prolaze za R, baze podataka, proračunske tablice, preglednik i oblak;
  dokumentirajte nedostupne provjere umjesto da tvrdite kako uspješno lokalno izvođenje
  dokazuje da cijeli tečaj radi

### Smjernice za doprinos

- Slijedite postojeći stil i obrasce koda
- Dodajte objašnjavajuće komentare za složenu logiku
- Ažurirajte relevantnu dokumentaciju
- Ako je primjenjivo, testirajte promjene u različitim modulima lekcija
- Pregledajte datoteku CONTRIBUTING.md

## Dodatne napomene

### Uobičajene biblioteke

- **pandas**: Manipulacija podacima i analiza
- **numpy**: Numeričko računanje
- **matplotlib**: Vizualizacija i prikaz podataka
- **seaborn**: Statistička vizualizacija podataka (nekim lekcijama)
- **scikit-learn**: Strojno učenje (naprednim lekcijama)

### Rad s podatkovnim datotekama

- Podatkovne datoteke nalaze se u `data/` mapi ili direktorijima specifičnima za lekciju
- Većina bilježnica očekuje podatkovne datoteke na relativnim putovima
- CSV datoteke primarni su format podataka
- Neke lekcije koriste JSON za primjere podataka koji nisu relacijski

### Višejezična podrška

- Više od 40 jezičnih prijevoda uz upute za Co-op Translator u repozitoriju
- YAML datoteka Co-op Translatora predložak je/referenca u
  `.github/PULL_REQUEST_TEMPLATE/`; ne pokreće se iz tog direktorija
- Prijevodi u `translations/` mapi s jezičnim kodovima
- Prijevodi kvizova u `quiz-app/src/assets/translations/`

### Mogućnosti razvojnih okruženja

1. **Lokalni razvoj**: Lokalno instalirajte Python, Jupyter i Node.js
2. **GitHub Codespaces**: Razvoj u pregledniku s izričitim postavljanjem tečaja
3. **Prilagođeni spremnici**: Okruženja kojima upravljaju suradnici; nije isporučena konfiguracija Dev Containera
4. **Druga okruženja za bilježnice**: Neobavezna okruženja koja zahtijevaju vlastite provjere ovisnosti i izvođenja

### Smjernice za sadržaj lekcija

- Svaka je lekcija samostalna, ali se nadovezuje na prethodne koncepte
- Kvizovi prije lekcije provjeravaju predznanje
- Kvizovi nakon lekcije učvršćuju naučeno
- Zadaci pružaju praktičnu vježbu
- Sketchnotes pružaju vizualne sažetke

### Rješavanje čestih problema

**Problemi s jezgrom Jupytera:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Neuspjela instalacija npm paketa:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Pogreške pri uvozu u bilježnicama:**

- Provjerite jesu li instalirane sve potrebne biblioteke
- Za lokalni profil tečaja koristite Python 3.12 ili 3.13; Azure ML ima zaseban profil ovisnosti
- Provjerite je li virtualno okruženje aktivirano

**Docsify se ne učitava:**

- Provjerite poslužujete li sadržaj iz korijena repozitorija
- Provjerite postoji li `index.html` postoji
- Provjerite imate li odgovarajući mrežni pristup (priključak 3000)

### Razmatranja o performansama

- Učitavanje velikih skupova podataka u bilježnicama može potrajati
- Prikaz složenih vizualizacija može biti spor
- Razvojni poslužitelj Vue.js omogućuje ponovno učitavanje radi brze iteracije
- Međugradnje za produkciju optimizirane su i minimizirane

### Sigurnosne napomene

- U repozitorij ne bi trebalo pohranjivati osjetljive podatke ni vjerodajnice
- Dajte prednost dokumentiranom Azureovu načinu autentifikacije bez ključa. Nemojte unositi
  identitete računa, vjerodajnice, privatne izvore paketa ni nizove za povezivanje
  u primjere, snimke zaslona, izlaze bilježnica ni javna izvješća.
- Za lekcije povezane s Azureom mogu biti potrebne vjerodajnice Azure računa
- Redovito ažurirajte ovisnosti radi sigurnosnih zakrpa

## Doprinos prijevodima

- Slijedite postupak prevođenja koji koriste održavatelji; nemojte aktivirati ni mijenjati
  automatizaciju prijevoda u sklopu osvježavanja koje obuhvaća samo engleski jezik
- Ručni ispravci radi točnosti prijevoda dobrodošli su
- Slijedite postojeću strukturu mapa za prijevode
- Ažurirajte poveznice na kvizove tako da uključuju parametar jezika: `?loc=fr`
- Testirajte prikazuju li se prevedene lekcije ispravno

## Povezani resursi

- Glavni kurikulum: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Studentsko središte: https://learn.microsoft.com/training/student-hub/
- Namjenski kanal na Discordu: https://aka.ms/foundry/discord
- Ostali Microsoftovi kurikulumi: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Održavanje projekta

- Redovita ažuriranja radi održavanja aktualnosti sadržaja
- Doprinosi zajednice dobrodošli su
- Problemi se prate na GitHubu
- Održavatelji kurikuluma pregledavaju zahtjeve za povlačenje (PR-ove)
- Mjesečni pregledi i ažuriranja sadržaja

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->