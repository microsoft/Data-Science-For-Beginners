# AGENTS.md

## Projektoversigt

Data Science for Beginners er et omfattende pensum på 10 uger med 20 lektioner, udarbejdet af Microsoft Azure Cloud Advocates. Repositoryet er en læringsressource, der underviser i grundlæggende datavidenskabelige begreber gennem projektbaserede lektioner, herunder Jupyter-notesbøger, interaktive quizzer og praktiske opgaver.

Brug [study_guide.md](study_guide.md) til læringsforløbet,
[INSTALLATION.md](INSTALLATION.md) til understøttede miljøer,
[VALIDATION.md](VALIDATION.md) til acceptkontroller og
[CHANGELOG.md](CHANGELOG.md) til historikken over opdateringer af den engelske version.

**Nøgleteknologier:**

- **Jupyter-notesbøger**: Primært læringsmedie med Python 3
- **Python-biblioteker**: pandas, numpy, matplotlib til dataanalyse og visualisering
- **Vue.js 3 og Vite**: Quizapplikation (quiz-app-mappe)
- **Docsify**: Lokal dokumentationshosting; CDN-aktiver kræver stadig netværksadgang
- **Node.js/npm**: Pakkehåndtering til JavaScript-komponenter
- **Markdown**: Alt lektionsindhold og al dokumentation
- **R og SQL**: Separate R-eksempler og lokale øvelser med relationelle data
- **Azure Machine Learning SDK v2**: Klassisk maskinlæring med tabeldata; et separat Python-miljø og validering af live-tjenester er påkrævet

**Arkitektur:**

- Uddannelsesrepository med flere sprog og omfattende oversættelser
- Opdelt i lektionsmoduler (1-Introduction til 6-Data-Science-In-Wild)
- Hver lektion indeholder en README, notesbøger, opgaver og quizzer
- Selvstændig Vue.js-quizapplikation til vurderinger før/og efter lektionen
- GitHub Codespaces kan bruges efter den dokumenterede opsætning; der er ingen Dev Container-konfiguration indtjekket i repositoryet

## Omfang og sikkerhed

Når du arbejder med det engelske pensum, skal du ændre de originale kilder, ikke de genererede
oversættelser. `scripts/english-manifest.json` definerer kildeoversigten.
Den omfatter `quiz-app/src/assets/translations/en` som en udtrykkelig undtagelse fra
udelukkelsen af oversættelsesmappen.

- Bevar alle andre oversættelsestræer, lokaliserede notesbøger og genererede
  CO-OP TRANSLATOR-blokke i roddokumenter.
- Bevar rækkefølgen med 20 lektioner, quizidentifikatorer og tilsigtede TODO-opgaver for eleverne.
  Lav ikke en øvelse om til en færdig løsning for at få en test til at bestå.
- Bevar klassisk Azure Machine Learning i lektion 18-19. Relaterede Foundry- eller
  generative AI-pensummer er valgfrie udvidelser, ikke erstatningsplatforme.
- Undlad at inkludere legitimationsoplysninger, kontospecifik opsætning, datasæt genereret af en test,
  modeldownloads og kørte output fra notesbøger i commits.
- Brug kun Azure-ressourcer, der er udtrykkeligt godkendt. Vælg konto,
  abonnement, region og ressourceejerskab før en live-test; undlad at
  svække godkendelse, politikker eller delte ressourceindstillinger for at få testen til at bestå.

## Opsætningskommandoer

### Opsætning af repository

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Opsætning af Python-miljø

Den lokale undervisningsprofil understøtter Python 3.12 og 3.13. CI kontrollerer også
det præcise CPython 3.13.5-grundlag; det er et ældre mål for reproducerbarhed, ikke en
anbefaling om at undgå nyere sikkerhedsrettelser. Bland ikke de lokale og Azure
ML-afhængighedsprofiler.

I PowerShell kan et miljø bruges uden at ændre aktiveringspolitikken:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Følg instruktionerne for aktivering `INSTALLATION.md`.
i andre skaller. Kommandoerne nedenfor forudsætter, at det tilsigtede miljø er aktivt; ellers skal du bruge dets
fulde interpretersti. Betragt `requirements.in` som specifikationen for direkte afhængigheder og
som den løste profil. Test ændringer i afhængigheder `requirements.txt` i stedet for at erstatte fastlåste versioner med ubegrænsede
installationer. `latest` installationer.

### Opsætning af quizapplikationen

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

Brug en Node.js-version, der opfylder projektets `engines` felt. Vites
udviklingsadresse er normalt `http://localhost:5173`; brug den adresse, som serveren udskriver,
hvis porten er optaget.

### Docsify-dokumentationsserver

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Opsætning af visualiseringsprojekter

For visualiseringsprojekter som meaningful-visualizations (lektion 13):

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

bruger lektion 13 bevidst Vues kompatibilitetsbuild til den eksisterende graf
komponent. Sørg for, at `vue` og `@vue/compat` versionerne stemmer overens, og kør tests af grafens funktionalitet
efter ændringer af afhængigheder eller komponenter.

## Udviklingsarbejdsgang

### Arbejde med Jupyter-notesbøger

1. Start Jupyter fra repositoryets rod: `jupyter notebook`
2. Gå til den ønskede lektionsmappe
3. Åbn `.ipynb` filer for at arbejde med øvelserne
4. Følg notesbogens angivne arbejdsmappe og stier til understøttende data
5. De fleste notesbøger bruger pandas, numpy og matplotlib – sørg for, at de er installeret

### Lektionsstruktur

Hver lektion indeholder typisk:

- `README.md` - Lektionens hovedindhold med teori og eksempler
- `notebook.ipynb` - Praktiske øvelser i Jupyter-notesbøger
- `assignment.ipynb` eller `assignment.md` - Øvelsesopgaver
- `solution/` mappe – løsningsnotesbøger og kode
- `images/` mappe – understøttende visuelt materiale

### Udvikling af quizapplikationen

- Vue.js 3-applikation med Vites hot reload under udvikling
- Quizzer gemt i `quiz-app/src/assets/translations/`
- Hvert sprog har sin egen oversættelsesmappe (en, fr, es osv.)
- Quiznummereringen starter ved 0 og går op til 39 (40 quizzer i alt)

### Tilføjelse af oversættelser

- Oversættelser placeres i `translations/` mappen i repositoryets rod
- Hvert sprog har en komplet lektionsstruktur, der afspejler den engelske
- Den indtjekkede Co-op Translator-konfiguration findes under
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, og er ikke en aktiv arbejdsgang.
  Bekræft vedligeholdernes oversættelsesproces, før du genererer indhold igen.
- Oversættelsesændringer er en separat opgave: læs sprogets `AGENTS.md`
  og bevar den genererede struktur. Medtag dem ikke i en opdatering, der kun gælder
  den engelske version.

## Testinstruktioner

### Test af quizapplikationen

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

### Test af notesbøger

- Kør `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` fra repositoryets rod; outputmappen skal ligge uden for checkouten
- Hold oversigten over engelske aktiver i `scripts/python-assets.json` den aktuelle tilstand
- Bevar tilsigtede TODO-opgaver for eleverne og snævert afgrænsede undervisningsundtagelser
- Kontrollér, at datafiler er tilgængelige, og at output genereres korrekt
- Kontrollér, at visualiseringer gengives korrekt
- Kør `python -m unittest discover -s scripts -p "test_*.py"` for introduktionseksempler og sikkerhedsforanstaltninger i runneren
- Validér R-, regnearks-, browser- og live-Azure-forløb separat; se `VALIDATION.md`
- Den lokale notesbogsrunner angiver aktiver fra separate profiler som blokerede i stedet for
  at køre betalte tjenester. En almindelig succes inden for det lokale omfang er ikke en
  bestået test af hele kurset. Brug `--require-all` kun, når alle krævede profiler er
  tilgængelige.

### Test af regneark og databaser

Kør de lokale regressionstests for database- og regnearkshjælpeværktøjer fra repositoryets
rod:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Den anden kommando kræver LibreOffice Calc og Poppler. Den genberegner
midlertidige kopier af projektmapper og gengiver diagrammerne; manglende motorer blokerer testen,
de tæller ikke som bestået. Den engelske arbejdsgang kører denne kontrol i én Linux-profil og
gemmer dokumentationen for resultatet. En gennemgang i Excels brugergrænseflade er en separat kontrol.

Cosmos-validering er valgfri og adskilt fra den lokale Python-profil. Hjælpeværktøjet
opretter ikke en Azure-konto. Bekræft først den valgte identitet og
det dedikerede testmål, brug mindst mulige afgrænsede adgangsrettigheder, og angiv tydeligt,
hvem der er ansvarlig for oprydning. Kør ikke betalte cloud-tests eller portalens loginforløb fra
almindelige pull request-jobs.

Det offline SDK-job installerer og kontrollerer både ML- og Cosmos-profilerne og
kører derefter deres kontrakt- og isolationstests uden godkendelse. Live ML-serving
bruger lektionens scoringsadapter i et gennemgået, versionsstyret fjernmiljø;
den lokale SDK-profil er ikke det serving-runtime-miljø. Registrer faktiske gyldige og
fejlformaterede HTTP-svar før oprydning, ikke kun undtagelser på klientsiden.

### Test af dokumentation

Fra repositoryets rod:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Disse kontroller bruger den engelske oversigt, bevarer genererede oversættelsesblokke
og kontrollerer lokale mål og ankre. Markdown-kontrollerne omfatter også roden
`AGENTS.md`. De beviser ikke, at alle eksterne URL'er eller hostede tjenester er
tilgængelige. Gennemgå det gengivne dokument, som eleverne ser, efter væsentlige
ændringer af layout eller indhold.

Brug `npm run test:browser` til det faktiske websteds/quizforløb, ikke blot en tom
browserside. Lektion 13 har separate browsertests af grafen. Brug, hvor det er relevant,
eller `PUPPETEER_EXECUTABLE_PATH` til at vælge en installeret understøttet browser.
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` til at vælge en installeret understøttet browser.
Lad sandkassen være aktiveret, og stop kun processer, som testen selv har startet.

### Automatisering af pull requests

`.github/workflows/english-curriculum-validation.yml` er den primære
acceptarbejdsgang på tværs af runtimes. `.github/workflows/curriculum-build-validation.yml`
og `.github/workflows/codeql.yml` supplerer med build- og/sikkerhedskontroller.
Udvid eksisterende jobs, hvor det er praktisk, i stedet for at duplikere omkostningstunge kontroller.

- Sørg for, at almindelige pull request-kontroller er reproducerbare, kører uden særlige rettigheder og ikke kræver
  Azure-legitimationsoplysninger eller betalt klargøring.
- Fastlås tredjepartshandlinger i overensstemmelse med repositoryets eksisterende praksis.
  Kør ikke pull request-kode med et privilegeret `pull_request_target`
  token.
- Upload nyttige fejldiagnostiske oplysninger uden legitimationsoplysninger eller private opsætnings
  oplysninger. Et runtime-miljø, der springes over eller blokeres, er ikke et bestået runtime-miljø.
- Tilføj direkte relaterede regressionstests, når du retter funktionalitet. Angiv den
  faktisk testede revision, det faktiske miljø og resultatet af kommandoen.

### Kontrol af kodekvalitet

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Retningslinjer for kodestil

### Python (Jupyter-notesbøger)

- Følg PEP 8-retningslinjerne for Python-kode
- Brug tydelige variabelnavne, der forklarer de data, der analyseres
- Medtag Markdown-celler med forklaringer før kodeceller
- Begræns kodeceller til enkelte begreber eller handlinger
- Brug pandas til datamanipulation og matplotlib til visualisering
- Almindeligt importmønster:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Følg de eksisterende mønstre og bedste praksis for Vue.js 3-komponenter
- ESLint-konfiguration i `quiz-app/eslint.config.js`
- Brug Vue-komponenter i enkeltfiler (.vue-filer)
- Bevar den komponentbaserede arkitektur
- Kør `npm run lint` før du committer ændringer

### Markdown-dokumentation

- Brug et tydeligt hierarki af overskrifter (# ## ### osv.)
- Medtag kodeblokke med angivelse af sprog
- Tilføj alternativ tekst til billeder
- Link til relaterede lektioner og ressourcer
- Hold linjelængderne rimelige, så teksten er let at læse
- Definér nye tekniske begreber, forklar, hvorfor et eksempel er relevant, og forbind det
  med det foregående begreb. Foretræk et klart og opmuntrende sprog frem for løfter
  om garanteret nøjagtighed eller bestemte resultater.
- Introducér afsnit, før du bruger lister eller kode i nye læringsvejledninger. Udbyg kode
  eksempler fra et enkelt grundlag til én ny idé og derefter en genanvendelig
  handling; forklar outputtet og sandsynlige fejl.
- Bevar nyttige overskriftsankre. Mærk pseudokode og historisk materiale
  tydeligt, og sørg for, at tabelrækkerne stemmer overens med deres kolonnedefinitioner.
- Opdatér `study_guide.md` og `CHANGELOG.md` hvis en ændring påvirker elevens
  forløb eller den understøttede læringsoplevelse.

### Filorganisering

- Lektionsindhold i nummererede mapper (01-defining-data-science osv.)
- Løsninger i dedikerede `solution/` undermapper
- Oversættelser afspejler den engelske struktur i `translations/` mappen
- Opbevar datafiler i `data/` eller lektionsspecifikke mapper

## Build og udrulning

### Udrulning af quizapplikationen

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Udrulning med Azure Static Web Apps

quiz-app kan udrulles til Azure Static Web Apps:

1. Opret en Azure Static Web App-ressource
2. Opret forbindelse til GitHub-repositoryet
3. Konfigurér buildindstillinger:
   - Appplacering: `quiz-app`
   - Outputplacering: `dist`
4. Konfigurér hostingarbejdsgangen separat, og verificér et udrullet dybt link

Valideringsarbejdsgangene konfigurerer ikke i sig selv produktionshosting.
Brug `public/staticwebapp.config.json`; forældet `routes.json` er ikke den
understøttede konfiguration. Den eksisterende sporede `quiz-app/dist` er en bevidst
undtagelse fra reglen om genereret output: genopbyg den ud fra de endelige kildeændringer,
og kopiér aldrig en hashet pakke fra en anden gren.

### Dokumentationswebsted

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Dette repository indeholder ikke en konfiguration af udviklingscontaineren
- Følg `INSTALLATION.md` i det tilgængelige Codespaces-miljø
- Åbn repositoryet i et Codespace via GitHubs brugergrænseflade
- Installér de fastlåste Python- og JavaScript-afhængigheder eksplicit

## Retningslinjer for pull requests

### Før indsendelse

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Format for PR-titel

- Brug tydelige, beskrivende titler
- Format: `[Component] Brief description`
- Eksempler:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Påkrævede kontroller

- Sørg for, at al kode kører uden fejl
- Kontrollér, at referencenotesbøger og de angivne opsætningsceller til øvelser kan køres;
  bevar tilsigtede øvelser og snævert afgrænsede undervisningsundtagelser
- Bekræft, at Vue.js-apps bygges korrekt
- Kontrollér, at dokumentationslinks virker
- Test quizapplikationen, hvis den er ændret
- Kontrollér, at uvedkommende/genererede oversættelser forbliver uændrede
- Kontrollér relevante R-, database-, regnearks-, browser- og cloud-gates separat;
  dokumentér utilgængelige kontroller i stedet for at hævde, at en grøn lokal kørsel
  beviser, at hele kurset fungerer

### Bidragsretningslinjer

- Følg eksisterende kodestil og mønstre
- Tilføj forklarende kommentarer til kompleks logik
- Opdatér relevant dokumentation
- Test ændringer på tværs af forskellige lektionsmoduler, hvis det er relevant
- Gennemgå filen CONTRIBUTING.md

## Yderligere bemærkninger

### Almindeligt anvendte biblioteker

- **pandas**: Datamanipulation og -analyse
- **numpy**: Numerisk beregning
- **matplotlib**: Datavisualisering og plotning
- **seaborn**: Statistisk datavisualisering (nogle lektioner)
- **scikit-learn**: Maskinlæring (avancerede lektioner)

### Arbejde med datafiler

- Datafiler findes i `data/` mappen eller i lektionsspecifikke mapper
- De fleste notesbøger forventer datafiler i relative stier
- CSV-filer er det primære dataformat
- Nogle lektioner bruger JSON til eksempler på ikke-relationelle data

### Flersproget understøttelse

- Oversættelser til mere end 40 sprog med vejledning til Co-op Translator i repositoriet
- Co-op Translator-YAML-filen er en skabelon/reference under
  `.github/PULL_REQUEST_TEMPLATE/`; den køres ikke fra den mappe
- Oversættelser i `translations/` mappen med sprogkoder
- Quizoversættelser i `quiz-app/src/assets/translations/`

### Muligheder for udviklingsmiljø

1. **Lokal udvikling**: Installer Python, Jupyter og Node.js lokalt
2. **GitHub Codespaces**: Browserbaseret udvikling med det specifikke kursusopsætning
3. **Brugerdefinerede containere**: Miljøer, der administreres af bidragydere; der findes ingen medfølgende Dev Container-konfiguration
4. **Andre notesbogsværter**: Valgfrie miljøer, der kræver deres egne kontroller af afhængigheder og afvikling

### Retningslinjer for lektionsindhold

- Hver lektion kan stå alene, men bygger videre på tidligere begreber
- Quizzer før lektionen tester forhåndsviden
- Quizzer efter lektionen styrker læringen
- Opgaver giver praktisk øvelse
- Sketchnotes giver visuelle opsummeringer

### Fejlfinding af almindelige problemer

**Problemer med Jupyter-kernen:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Fejl ved npm-installation:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Importfejl i notesbøger:**

- Kontrollér, at alle påkrævede biblioteker er installeret
- Brug Python 3.12 eller 3.13 til den lokale kursusprofil; Azure ML har en separat afhængighedsprofil
- Sørg for, at det virtuelle miljø er aktiveret

**Docsify indlæses ikke:**

- Kontrollér, at du serverer fra roden af repositoriet
- Kontrollér, at `index.html` findes
- Sørg for korrekt netværksadgang (port 3000)

### Overvejelser om ydeevne

- Det kan tage tid at indlæse store datasæt i notesbøger
- Det kan være langsomt at gengive visualiseringer med komplekse diagrammer
- Vue.js-udviklingsserveren muliggør hot-reload, så du hurtigt kan gentage ændringer
- Produktionsbuilds er optimerede og minificerede

### Sikkerhedsnoter

- Følsomme data eller legitimationsoplysninger må ikke indsendes
- Brug helst den dokumenterede nøgleløse Azure-godkendelsesmetode. Anbring ikke
  kontoidentiteter, legitimationsoplysninger, private pakkekilder eller forbindelses
  strenge i eksempler, skærmbilleder, output fra notesbøger eller offentlige rapporter.
- Azure-relaterede lektioner kan kræve legitimationsoplysninger til en Azure-konto
- Hold afhængighederne opdaterede for at få sikkerhedsrettelser

## Bidrag til oversættelser

- Følg vedligeholdernes oversættelsesproces; aktivér eller ændr ikke
  automatisering af oversættelser som led i en opdatering, der kun omfatter engelsk
- Manuelle rettelser af oversættelsernes nøjagtighed er velkomne
- Følg den eksisterende mappestruktur for oversættelser
- Opdatér quizlinks, så de indeholder en sprogparameter: `?loc=fr`
- Test oversatte lektioner for at sikre korrekt gengivelse

## Relaterede ressourcer

- Hovedpensum: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Studenterhub: https://learn.microsoft.com/training/student-hub/
- Særlig Discord-kanal: https://aka.ms/foundry/discord
- Andre Microsoft-pensumforløb: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Vedligeholdelse af projektet

- Regelmæssige opdateringer holder indholdet aktuelt
- Bidrag fra fællesskabet er velkomne
- Problemer spores på GitHub
- PR'er gennemgås af pensumforløbenes vedligeholdere
- Månedlige indholdsgennemgange og opdateringer

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->