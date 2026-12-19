# AGENTS.md

## Prosjektoversikt

Data Science for Beginners er et omfattende pensum på 10 uker og 20 leksjoner, laget av Microsoft Azure Cloud Advocates. Dette repositoriet er en læringsressurs som lærer bort grunnleggende datavitenskapsbegreper gjennom prosjektbaserte leksjoner, inkludert Jupyter-notatbøker, interaktive quizer og praktiske oppgaver.

Bruk [study_guide.md](study_guide.md) for læringsløpet,
[INSTALLATION.md](INSTALLATION.md) for støttede miljøer,
[VALIDATION.md](VALIDATION.md) for godkjenningskontroller og
[CHANGELOG.md](CHANGELOG.md) for historikken over oppdateringer av den engelske versjonen.

**Viktige teknologier:**

- **Jupyter-notatbøker**: Primært læringsmedium med Python 3
- **Python-biblioteker**: pandas, numpy, matplotlib for dataanalyse og visualisering
- **Vue.js 3 og Vite**: Quizprogram (quiz-app-mappe)
- **Docsify**: Lokal dokumentasjonshosting; CDN-ressurser krever fortsatt nettverkstilgang
- **Node.js/npm**: Pakkehåndtering for JavaScript-komponenter
- **Markdown**: Alt leksjonsinnhold og all dokumentasjon
- **R og SQL**: Separate R-eksempler og lokale øvelser med relasjonsdata
- **Azure Machine Learning SDK v2**: Klassisk maskinlæring med tabelldata; krever et separat Python-miljø og validering mot en aktiv tjeneste

**Arkitektur:**

- Utdanningsrepo med flere språk og omfattende oversettelser
- Organisert i leksjonsmoduler (fra 1-Introduction til 6-Data-Science-In-Wild)
- Hver leksjon inneholder README, notatbøker, oppgaver og quizer
- Frittstående Vue.js-quizprogram for vurderinger før/og etter leksjonen
- GitHub Codespaces kan brukes etter det dokumenterte oppsettet; det finnes ingen innsjekket Dev Container-konfigurasjon

## Omfang og sikkerhet

For arbeid med det engelske pensumet må du endre de redigerbare kildene, ikke genererte
oversettelser. `scripts/english-manifest.json` definerer kildeoversikten.
Den inkluderer `quiz-app/src/assets/translations/en` som et uttrykkelig unntak fra
unntaket for oversettelseskataloger.

- Bevar alle andre oversettelsestrær, lokaliserte notatbøker og genererte
  CO-OP TRANSLATOR-blokker i rotdokumenter.
- Bevar rekkefølgen på de 20 leksjonene, quizidentifikatorene og tilsiktede TODO-er for elever.
  Ikke gjør en øvelse om til en ferdig løsning for å få en test til å bestå.
- Behold klassisk Azure Machine Learning i leksjon 18–19. Relaterte Foundry- eller
  pensum om generativ KI er valgfrie utvidelser, ikke erstatningsplattformer.
- Ikke ta med legitimasjon, kontospesifikt oppsett, datasett generert av en test,
  modellnedlastinger eller kjørte utdata fra notatbøker i innsjekkinger.
- Bruk bare uttrykkelig autoriserte Azure-ressurser. Velg konto,
  abonnement, region og eierskap til ressurser før en aktiv test; ikke
  svekk autentisering, retningslinjer eller innstillinger for delte ressurser for å få testen til å bestå.

## Oppsettskommandoer

### Oppsett av repositoriet

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Oppsett av Python-miljø

Den lokale undervisningsprofilen støtter Python 3.12 og 3.13. CI kontrollerer også
den nøyaktige CPython 3.13.5-baselinjen; dette er et eldre mål for reproduserbarhet, ikke en
anbefaling om å unngå senere sikkerhetsoppdateringer. Ikke bland avhengighetsprofilene for lokal bruk og Azure
ML.

I PowerShell kan et miljø brukes uten å endre aktiveringspolicyen:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

For andre skall følger du aktiveringsinstruksjonene i `INSTALLATION.md`.
Kommandoene nedenfor forutsetter at det tiltenkte miljøet er aktivt; ellers bruker du den fullstendige interpreterbanen. Behandle
som spesifikasjonen for direkte avhengigheter og `requirements.in` som spesifikasjonen for direkte avhengigheter, mens
er den løste profilen. Test avhengighets `requirements.txt` endringer i stedet for å erstatte låste versjoner med ubegrensede
installasjoner. `latest` installasjoner.

### Oppsett av quizprogrammet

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

Bruk en Node.js-utgivelse som oppfyller prosjektets `engines` felt. Vites
utviklingsadresse er vanligvis `http://localhost:5173`; bruk adressen som skrives ut
av serveren hvis porten er opptatt.

### Docsify-dokumentasjonsserver

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Oppsett av visualiseringsprosjekter

For visualiseringsprosjekter som meaningful-visualizations (leksjon 13):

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

Leksjon 13 bruker bevisst Vues kompatibilitetsbygg for den eksisterende graf
komponenten. Hold `vue` og `@vue/compat` versjonene synkronisert, og kjør tester av grafatferden
etter endringer i avhengigheter eller komponenter.

## Arbeidsflyt for utvikling

### Arbeid med Jupyter-notatbøker

1. Start Jupyter fra roten av repositoriet: `jupyter notebook`
2. Gå til ønsket leksjonsmappe
3. Åpne `.ipynb` filer for å arbeide med øvelsene
4. Følg arbeidskatalogen og banene til støttedata som er angitt i notatboken
5. De fleste notatbøker bruker pandas, numpy og matplotlib – sørg for at disse er installert

### Leksjonsstruktur

Hver leksjon inneholder vanligvis:

- `README.md` - Hovedinnhold med teori og eksempler
- `notebook.ipynb` - Praktiske øvelser i Jupyter-notatbøker
- `assignment.ipynb` eller `assignment.md` - Øvingsoppgaver
- `solution/` mappe – løsningsnotatbøker og kode
- `images/` mappe – støttende visuelt materiell

### Utvikling av quizprogrammet

- Vue.js 3-program med Vites hot reload under utvikling
- Quizer lagret i `quiz-app/src/assets/translations/`
- Hvert språk har sin egen oversettelsesmappe (en, fr, es osv.)
- Quiznummereringen starter på 0 og går opp til 39 (40 quizer totalt)

### Legge til oversettelser

- Oversettelser legges i `translations/` mappen i repositoriets rot
- Hvert språk har en fullstendig leksjonsstruktur som speiler den engelske
- Den innsjekkede Co-op Translator-konfigurasjonen ligger under
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, og er ikke en aktiv arbeidsflyt.
  Bekreft oversettelsesprosessen med vedlikeholderne før du genererer innhold på nytt.
- Oversettelsesendringer er en separat oppgave: les språkets `AGENTS.md`
  og bevar den genererte strukturen. Ikke ta dem med i en oppdatering som bare gjelder engelsk.
  oppdatering.

## Instruksjoner for testing

### Testing av quizprogrammet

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

### Testing av notatbøker

- Kjør `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` fra repositoriets rot; utdatakatalogen må ligge utenfor arbeidskopien
- Hold oversikten over engelske ressurser i `scripts/python-assets.json` oppdatert
- Bevar tilsiktede TODO-er for elever og snevert definerte undervisningsunntak
- Kontroller at datafiler er tilgjengelige og at utdata genereres riktig
- Kontroller at visualiseringer gjengis riktig
- Kjør `python -m unittest discover -s scripts -p "test_*.py"` for introduksjonseksempler og sikkerhetstiltak i kjøreprogrammet
- Valider R-, regneark-, nettleser- og aktive Azure-baner separat; se `VALIDATION.md`
- Den lokale kjøreren for notatbøker rapporterer ressurser for separate profiler som blokkert i stedet for
  å kjøre betalte tjenester. En vellykket kjøring innenfor vanlig lokalt omfang er ikke en
  bestått test av hele kurset. Bruk `--require-all` bare når alle nødvendige profiler er
  tilgjengelige.

### Testing av regneark og databaser

Kjør regresjonstestene for lokale database- og regnearkhjelpeverktøy fra
repositoriets rot:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Den andre kommandoen krever LibreOffice Calc og Poppler. Den beregner på nytt
kopier av arbeidsbøker som kan slettes, og gjengir diagrammene; manglende motorer regnes som blokkert,
ikke bestått. Den engelske arbeidsflyten kjører denne kontrollen i én Linux-profil og
tar vare på dokumentasjonen. En gjennomgang i Excel-grensesnittet er en separat kontroll.

Cosmos-validering er frivillig og separat fra den lokale Python-profilen. Hjelpeverktøyet
oppretter ikke en Azure-konto. Kontroller først valgt identitet og
dedikert testmål, bruk minst mulig tilgangsomfang og tildel uttrykkelig
ansvar for opprydding. Ikke kjør betalte skytjenestetester eller portalpålogging fra
vanlige pull request-jobber.

Den frakoblede SDK-jobben installerer og kontrollerer både ML- og Cosmos-profilene, og
kjører kontrakt- og isolasjonstestene uten autentisering. Aktiv ML-servering
bruker leksjonens skåringsadapter i et gjennomgått, versjonert eksternt miljø;
den lokale SDK-profilen er ikke kjøremiljøet for denne serveringen. Registrer faktiske gyldige og
ugyldige HTTP-svar før opprydding, ikke bare unntak på klientsiden.

### Dokumentasjonstesting

Fra repositoriets rot:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Disse kontrollene bruker den engelske oversikten, bevarer genererte oversettelsesblokker
og kontrollerer lokale mål og ankerlenker. Markdown-kontrollene omfatter også rotens
`AGENTS.md`. De beviser ikke at alle eksterne URL-er eller driftede tjenester er
tilgjengelige. Kontroller det gjengitte dokumentet for elever etter større endringer i
oppsett eller innhold.

Bruk `npm run test:browser` for den faktiske nettsiden/quizflyten, ikke bare en tom
nettleserside. Leksjon 13 har egne nettlesertester for grafer. Bruk
der det passer, `PUPPETEER_EXECUTABLE_PATH` eller
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` for å velge en installert, støttet nettleser.
La sandkassefunksjonen være aktivert, og stopp bare prosesser som testen har opprettet.

### Automatisering av pull requests

`.github/workflows/english-curriculum-validation.yml` er den primære
akseptarbeidsflyten på tvers av kjøremiljøer. `.github/workflows/curriculum-build-validation.yml`
og `.github/workflows/codeql.yml` gir supplerende bygg- og/sikkerhetskontroller.
Utvid eksisterende jobber der det er praktisk, i stedet for å duplisere kostbare kontroller.

- Sørg for at vanlige pull request-kontroller er reproduserbare, uten privilegier og uten
  Azure-legitimasjon eller betalt klargjøring.
- Lås tredjepartshandlinger i tråd med repositoriets eksisterende praksis.
  Ikke kjør pull request-kode med et privilegert `pull_request_target`
  token.
- Last opp nyttig feildiagnostikk uten legitimasjon eller private oppsettdetaljer
  . Et kjøremiljø som er hoppet over eller blokkert, er ikke et bestått kjøremiljø.
- Legg til direkte relaterte regresjonstester når du retter atferd. Oppgi
  faktisk testet revisjon, miljø og kommandoresultat.

### Kontroller av kodekvalitet

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Retningslinjer for kodestil

### Python (Jupyter-notatbøker)

- Følg PEP 8-retningslinjene for Python-kode
- Bruk tydelige variabelnavn som forklarer dataene som analyseres
- Ta med Markdown-celler med forklaringer før kodeceller
- Begrens kodeceller til ett enkelt konsept eller én operasjon
- Bruk pandas til databehandling og matplotlib til visualisering
- Vanlig importmønster:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Følg eksisterende Vue.js 3-komponentmønstre og anbefalte fremgangsmåter
- ESLint-konfigurasjon i `quiz-app/eslint.config.js`
- Bruk Vue-komponenter i enkeltfilformat (.vue-filer)
- Oppretthold en komponentbasert arkitektur
- Kjør `npm run lint` før du sjekker inn endringer

### Markdown-dokumentasjon

- Bruk et tydelig hierarki av overskrifter (# ## ### osv.)
- Ta med kodeblokker med språkspecifikatorer
- Legg til alternativ tekst for bilder
- Lenk til relaterte leksjoner og ressurser
- Hold linjelengdene rimelige for lesbarhetens skyld
- Definer nye faguttrykk, forklar hvorfor et eksempel er relevant, og knytt det
  til det foregående konseptet. Foretrekk tydelig og oppmuntrende språk fremfor løfter
  om garantert nøyaktighet eller bestemte resultater.
- I nye læringsveiledninger bør du introdusere seksjoner før lister eller kode. Bygg kode
  eksempler fra et enkelt grunnlag, legg deretter til én idé og vis så en gjenbrukbar
  operasjon; forklar resultatet og sannsynlige feil.
- Bevar nyttige overskriftsankere. Merk pseudokode og historisk materiale
  tydelig, og sørg for at tabellradene samsvarer med kolonnedefinisjonene.
- Oppdater `study_guide.md` og `CHANGELOG.md` når en endring påvirker elevens
  løp eller den støttede læringsopplevelsen.

### Filorganisering

- Leksjonsinnhold i nummererte mapper (01-defining-data-science osv.)
- Løsninger i egne `solution/` undermapper
- Oversettelser speiler den engelske strukturen i `translations/` mappen
- Oppbevar datafiler i `data/` eller leksjonsspesifikke mapper

## Bygging og utrulling

### Utrulling av quizprogrammet

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Utrulling med Azure Static Web Apps

quiz-app kan distribueres til Azure Static Web Apps:

1. Opprett en Azure Static Web App-ressurs
2. Koble til GitHub-repositoriet
3. Konfigurer byggeinnstillinger:
   - App-plassering: `quiz-app`
   - Utdataplassering: `dist`
4. Konfigurer hostingarbeidsflyten separat, og verifiser en distribuert dyplenke

Valideringsarbeidsflytene konfigurerer ikke produksjonshosting i seg selv.
Bruk `public/staticwebapp.config.json`; foreldet `routes.json` er ikke den
støttede konfigurasjonen. Den eksisterende innsjekkede `quiz-app/dist` er et bevisst
unntak fra regelen om genererte utdata: bygg den på nytt fra de endelige kildeendringene,
og kopier aldri en hash-merket pakke fra en annen gren.

### Dokumentasjonsnettsted

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Dette repositoriet inkluderer ikke en dev container-konfigurasjon
- Følg `INSTALLATION.md` i det tilgjengelige Codespaces-miljøet
- Åpne repositoriet i Codespace via GitHub-grensesnittet
- Installer de låste Python- og JavaScript-avhengighetene uttrykkelig

## Retningslinjer for pull requests

### Før innsending

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Format for PR-tittel

- Bruk tydelige, beskrivende titler
- Format: `[Component] Brief description`
- Eksempler:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Obligatoriske kontroller

- Sørg for at all kode kjører uten feil
- Kontroller at referansenotatbøker og deklarerte oppsettceller for øvelser kan kjøres;
  bevar tilsiktede øvelser og snevert definerte undervisningsunntak
- Bekreft at Vue.js-apper bygges uten feil
- Kontroller at dokumentasjonslenker fungerer
- Test quizprogrammet hvis det er endret
- Kontroller at uvedkommende/genererte oversettelser forblir uendret
- Kontroller relevante R-, database-, regneark-, nettleser- og skytjenestekontroller separat;
  dokumenter kontroller som ikke er tilgjengelige, i stedet for å hevde at en vellykket lokal kjøring
  beviser at hele kurset fungerer

### Retningslinjer for bidrag

- Følg eksisterende kodestil og mønstre
- Legg til forklarende kommentarer for komplisert logikk
- Oppdater relevant dokumentasjon
- Test endringer på tvers av ulike leksjonsmoduler der det er relevant
- Les filen CONTRIBUTING.md

## Ytterligere merknader

### Vanlige biblioteker

- **pandas**: Databehandling og analyse
- **numpy**: Numerisk databehandling
- **matplotlib**: Datavisualisering og plotting
- **seaborn**: Statistisk datavisualisering (noen leksjoner)
- **scikit-learn**: Maskinlæring (avanserte leksjoner)

### Arbeide med datafiler

- Datafiler som ligger i `data/` mappen eller leksjonsspesifikke kataloger
- De fleste notatbøker forventer datafiler i relative filbaner
- CSV-filer er det primære dataformatet
- Noen leksjoner bruker JSON til eksempler på ikke-relasjonelle data

### Flerspråklig støtte

- Oversettelser til over 40 språk med veiledning for Co-op Translator i repositoriet
- Co-op Translator YAML-filen er en mal/referanse i
  `.github/PULL_REQUEST_TEMPLATE/`; den kjøres ikke fra den katalogen
- Oversettelser i `translations/` mappen med språkkoder
- Quizoversettelser i `quiz-app/src/assets/translations/`

### Alternativer for utviklingsmiljø

1. **Lokal utvikling**: Installer Python, Jupyter og Node.js lokalt
2. **GitHub Codespaces**: Nettleserbasert utvikling med det spesifikke kursoppsettet
3. **Egendefinerte containere**: Miljøer som administreres av bidragsytere; det finnes ingen medfølgende Dev Container-konfigurasjon
4. **Andre notatboktjenester**: Valgfrie miljøer som krever egne kontroller av avhengigheter og kjøring

### Retningslinjer for leksjonsinnhold

- Hver leksjon er frittstående, men bygger videre på tidligere konsepter
- Quizzer før leksjonen tester forkunnskaper
- Quizzer etter leksjonen forsterker læringen
- Oppgaver gir praktisk øvelse
- Sketchnotes gir visuelle oppsummeringer

### Feilsøking av vanlige problemer

**Problemer med Jupyter-kjernen:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Problemer med npm-installasjon:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Importfeil i notatbøker:**

- Kontroller at alle nødvendige biblioteker er installert
- Bruk Python 3.12 eller 3.13 for den lokale kursprofilen; Azure ML har en separat avhengighetsprofil
- Kontroller at det virtuelle miljøet er aktivert

**Docsify lastes ikke inn:**

- Kontroller at du kjører serveren fra roten av repositoriet
- Kontroller at `index.html` finnes
- Kontroller at du har riktig nettverkstilgang (port 3000)

### Ytelseshensyn

- Det kan ta tid å laste inn store datasett i notatbøker
- Gjengivelse av visualiseringer kan gå sakte for komplekse diagrammer
- Vue.js-utviklingsserveren muliggjør direkte omlasting for rask iterering
- Produksjonsbygg er optimalisert og minifisert

### Sikkerhetsmerknader

- Ingen sensitive data eller legitimasjonsopplysninger skal legges inn i repositoriet
- Bruk helst den dokumenterte, nøkkelløse Azure-autentiseringsmetoden. Ikke legg inn
  kontoidentiteter, legitimasjonsopplysninger, private pakkekilder eller tilkoblings
  strenger i eksempler, skjermbilder, utdata fra notatbøker eller offentlige rapporter.
- Azure-relaterte leksjoner kan kreve legitimasjonsopplysninger for en Azure-konto
- Hold avhengighetene oppdatert for å få sikkerhetsoppdateringer

## Bidra til oversettelser

- Følg vedlikeholdernes oversettelsesprosess; ikke aktiver eller endre
  oversettelsesautomatisering som del av en oppdatering som bare gjelder engelsk
- Manuelle rettelser for å forbedre oversettelseskvaliteten er velkomne
- Følg den eksisterende strukturen for oversettelsesmappene
- Oppdater quizlenker slik at de inkluderer språkparameteren: `?loc=fr`
- Test oversatte leksjoner for å kontrollere at de gjengis riktig

## Relaterte ressurser

- Hovedpensum: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Studenthub: https://learn.microsoft.com/training/student-hub/
- Egen Discord-kanal: https://aka.ms/foundry/discord
- Andre Microsoft-pensum: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Prosjektvedlikehold

- Jevnlige oppdateringer for å holde innholdet aktuelt
- Bidrag fra fellesskapet er velkomne
- Saker spores på GitHub
- PR-er gjennomgås av pensumvedlikeholderne
- Månedlige gjennomganger og oppdateringer av innholdet

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->