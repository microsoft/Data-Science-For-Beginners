# AGENTS.md

## Projectoverzicht

Data Science for Beginners is een uitgebreid curriculum van 10 weken en 20 lessen, ontwikkeld door Microsoft Azure Cloud Advocates. Deze repository is een leermiddel dat fundamentele concepten van data science behandelt aan de hand van projectgerichte lessen, waaronder Jupyter-notebooks, interactieve quizzen en praktische opdrachten.

Gebruik [study_guide.md](study_guide.md) voor het leertraject,
[INSTALLATION.md](INSTALLATION.md) voor ondersteunde omgevingen,
[VALIDATION.md](VALIDATION.md) voor acceptatiecontroles en
[CHANGELOG.md](CHANGELOG.md) voor de geschiedenis van de Engelse vernieuwingen.

**Belangrijke technologieën:**

- **Jupyter-notebooks**: Primair leermedium met Python 3
- **Python-bibliotheken**: pandas, numpy, matplotlib voor gegevensanalyse en visualisatie
- **Vue.js 3 en Vite**: Quiztoepassing (map quiz-app)
- **Docsify**: Lokale documentatiehosting; CDN-assets vereisen nog steeds netwerktoegang
- **Node.js/npm**: Pakketbeheer voor JavaScript-componenten
- **Markdown**: Alle lesinhoud en documentatie
- **R en SQL**: Afzonderlijke R-voorbeelden en oefeningen met lokale relationele gegevens
- **Azure Machine Learning SDK v2**: Klassieke machine learning met tabelgegevens; hiervoor zijn een afzonderlijke Python-omgeving en validatie met de live service vereist

**Architectuur:**

- Meertalige onderwijsrepository met uitgebreide vertalingen
- Opgebouwd uit lesmodules (van 1-Introduction tot en met 6-Data-Science-In-Wild)
- Elke les bevat een README, notebooks, opdrachten en quizzen
- Zelfstandige Vue.js-quiztoepassing voor toetsen vóór de les/en na de les
- GitHub Codespaces kan worden gebruikt na de gedocumenteerde configuratie; er is geen Dev Container-configuratie ingecheckt

## Reikwijdte en veiligheid

Wijzig voor werk aan het Engelse curriculum de oorspronkelijke bronnen, niet de gegenereerde
vertalingen. `scripts/english-manifest.json` definieert de broninventaris.
Het bevat `quiz-app/src/assets/translations/en` als expliciete uitzondering op
de uitsluiting van vertaalmappen.

- Behoud alle andere vertaalstructuren, gelokaliseerde notebooks en gegenereerde
  CO-OP TRANSLATOR-blokken in hoofddocumenten.
- Behoud de volgorde van de 20 lessen, de quiz-ID's en de opzettelijke TODO's voor cursisten.
  Maak van een oefening geen uitgewerkte oplossing om een geslaagde test te krijgen.
- Behoud de klassieke Azure Machine Learning-lessen in 18-19. Verwante Foundry- of
  generatieve-AI-curricula zijn optionele uitbreidingen, geen vervangende platforms.
- Neem geen referenties, accountspecifieke configuratie, door tests gegenereerde gegevenssets,
  modeldownloads of uitgevoerde notebookuitvoer op in commits.
- Gebruik uitsluitend expliciet geautoriseerde Azure-resources. Kies vóór een live test het account,
  abonnement, de regio en het resource-eigenaarschap; verzwak de
  verificatie, beleidsregels of instellingen voor gedeelde resources niet om de test te laten slagen.

## Configuratieopdrachten

### Repositoryconfiguratie

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Python-omgevingsconfiguratie

Het lokale onderwijsprofiel ondersteunt Python 3.12 en 3.13. CI controleert ook de
exacte CPython 3.13.5-basislijn; dit is een ouder reproduceerbaarheidsdoel, geen
aanbeveling om latere beveiligingspatches te vermijden. Meng de lokale en Azure
ML-afhankelijkheidsprofielen niet.

In PowerShell kun je een omgeving gebruiken zonder het activeringsbeleid te wijzigen:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

Volg voor andere shells de activeringsinstructies in `INSTALLATION.md`.
Bij de onderstaande opdrachten wordt ervan uitgegaan dat de bedoelde omgeving actief is; gebruik anders het
volledige pad naar de interpreter. Beschouw `requirements.in` als de specificatie van directe afhankelijkheden en
als het opgeloste profiel. Test wijzigingen in afhankelijkheden in plaats van gepinde versies te vervangen door onbegrensde `requirements.txt` installaties van
afhankelijkheden. `latest` installaties.

### Configuratie van de quiztoepassing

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

Gebruik een Node.js-release die voldoet aan het veld `engines` van het project. De Vite-ontwikkelings-
URL is doorgaans `http://localhost:5173`; gebruik het adres dat wordt weergegeven
door de server als de poort bezet is.

### Docsify-documentatieserver

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Configuratie van visualisatieprojecten

Voor visualisatieprojecten zoals meaningful-visualizations (les 13):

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

Les 13 gebruikt bewust Vue's compatibiliteitsbuild voor de bestaande grafiek-
component. Houd `vue` en `@vue/compat` versies op elkaar afgestemd en voer tests uit voor het gedrag van de grafiek
na wijzigingen in afhankelijkheden of componenten.

## Ontwikkelworkflow

### Werken met Jupyter-notebooks

1. Start Jupyter in de hoofdmap van de repository: `jupyter notebook`
2. Ga naar de gewenste lesmap
3. Open de `.ipynb` bestanden om de oefeningen te doorlopen
4. Volg de opgegeven werkmap en paden naar ondersteunende gegevens van het notebook
5. De meeste notebooks gebruiken pandas, numpy en matplotlib; controleer of deze zijn geïnstalleerd

### Lesstructuur

Elke les bevat doorgaans:

- `README.md` - De hoofdlesinhoud met theorie en voorbeelden
- `notebook.ipynb` - Praktische oefeningen in Jupyter-notebooks
- `assignment.ipynb` - Een `assignment.md` - Oefenopdrachten
- `solution/` map - Oplossingsnotebooks en code
- `images/` map - Ondersteunend beeldmateriaal

### Ontwikkeling van de quiztoepassing

- Vue.js 3-toepassing met hot reload van Vite tijdens de ontwikkeling
- Quizzen opgeslagen in `quiz-app/src/assets/translations/`
- Elke taal heeft een eigen vertaalmap (en, fr, es, enz.)
- De quiznummering begint bij 0 en loopt op tot 39 (40 quizzen in totaal)

### Vertalingen toevoegen

- Vertalingen staan in de map `translations/` in de hoofdmap van de repository
- Elke taal heeft een volledige lesstructuur die de Engelse structuur weerspiegelt
- De ingecheckte Co-op Translator-configuratie staat onder
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, niet in een actieve workflow.
  Controleer het vertaalproces van de beheerders voordat je inhoud opnieuw genereert.
- Vertaalwijzigingen zijn een afzonderlijke taak: lees de `AGENTS.md`
  van die taal en behoud de gegenereerde structuur. Neem ze niet op in een
  vernieuwing die alleen het Engels betreft.

## Testinstructies

### De quiztoepassing testen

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

### Notebooks testen

- Voer `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` uit vanuit de hoofdmap van de repository; de uitvoermap moet buiten de checkout staan
- Houd de inventaris van Engelse assets in `scripts/python-assets.json` de actuele staat
- Behoud opzettelijke TODO's voor cursisten en nauwkeurig omschreven onderwijsuitzonderingen
- Controleer of gegevensbestanden toegankelijk zijn en uitvoer correct wordt gegenereerd
- Controleer of visualisaties correct worden weergegeven
- Voer `python -m unittest discover -s scripts -p "test_*.py"` uit voor inleidende voorbeelden en beveiligingen van de runner
- Valideer R-, spreadsheet-, browser- en live Azure-paden afzonderlijk; zie `VALIDATION.md`
- De lokale notebookrunner meldt assets uit afzonderlijke profielen als geblokkeerd
  in plaats van betaalde services uit te voeren. Een gewone geslaagde uitvoering binnen de lokale reikwijdte is geen
  geslaagde test van de volledige cursus. Gebruik `--require-all` alleen wanneer alle vereiste profielen beschikbaar zijn.
  Spreadsheet- en databasetests

### Voer de regressietests van de lokale database- en spreadsheethelpers uit vanuit de hoofdmap van de repository:

Voer de lokale database- en spreadsheethelperregressies uit vanuit de hoofdmap van de repository:
De tweede opdracht vereist LibreOffice Calc en Poppler. Deze herberekent

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

kopieën van werkmappen voor eenmalig gebruik en rendert de grafieken; ontbrekende engines worden als geblokkeerd gemeld,
niet als geslaagd. De Engelse workflow voert deze controle uit in één Linux-profiel en
bewaart het bewijs ervan. Een walkthrough van de Excel-gebruikersinterface is een afzonderlijke controle.
Cosmos-validatie is opt-in en staat los van het lokale Python-profiel. De helper richt geen Azure-account in. Controleer eerst de geselecteerde identiteit en

het speciale testdoel, gebruik minimale toegangsrechten en wijs expliciet
eigenaarschap voor het opruimen toe. Voer geen betaalde cloudtests of portal-aanmeldingsstromen uit vanuit
gewone pull-requesttaken.
De offline SDK-taak installeert en controleert zowel de ML- als Cosmos-profielen en voert vervolgens hun contract- en isolatietests uit zonder verificatie.
Voor live ML-serving wordt de scoreadapter van de les gebruikt in een beoordeelde, geversioneerde externe omgeving;

het lokale SDK-profiel is niet die serving-runtime. Leg vóór het opruimen daadwerkelijke geldige en
ongeldige HTTP-reacties vast, niet alleen uitzonderingen aan clientzijde.
Documentatietests
Voer uit vanuit de hoofdmap van de repository:
Deze controles gebruiken de Engelse inventaris, behouden gegenereerde vertaalblokken

### en controleren lokale doelen en ankers. Markdown-controles omvatten ook de hoofdmap.

Ze bewijzen niet dat elke externe URL of gehoste service

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

beschikbaar is. Inspecteer het gerenderde document voor cursisten na ingrijpende
wijzigingen in de indeling of inhoud.
`AGENTS.md`Gebruik
voor de daadwerkelijke website
quizflow, niet alleen een lege

browserpagina. Les 13 heeft afzonderlijke browsertests voor grafieken. Gebruik waar passend `npm run test:browser` of/om een geïnstalleerde ondersteunde browser te selecteren.
Houd de sandbox ingeschakeld en stop alleen processen die door de test zijn gestart.
Pull-requestautomatisering `PUPPETEER_EXECUTABLE_PATH` is de primaire workflow voor acceptatiecontroles tussen runtimes.
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` en
bieden aanvullende bouw- en beveiligingscontroles.

### Breid waar praktisch bestaande taken uit in plaats van kostbare controles te dupliceren.

`.github/workflows/english-curriculum-validation.yml` Zorg dat gewone pull-requestcontroles reproduceerbaar zijn, geen verhoogde rechten vereisen en geen Azure-referenties of betaalde inrichting gebruiken.
Pin acties van derden volgens de bestaande werkwijze van de repository. `.github/workflows/curriculum-build-validation.yml`
Voer pull-requestcode niet uit met een geprivilegieerd `.github/workflows/codeql.yml` token./Upload nuttige diagnostische gegevens bij fouten, zonder referenties of details over privéconfiguratie. Een overgeslagen of geblokkeerde runtime geldt niet als geslaagde runtime.
Voeg bij het oplossen van gedrag direct gerelateerde regressietests toe. Vermeld de

- daadwerkelijk geteste revisie, omgeving en opdrachtresultaten.
  Controles van codekwaliteit
- Richtlijnen voor codestijl
  Python `pull_request_target`
  Jupyter-notebooks
- Volg de stijlr ichtlijnen van PEP 8 voor Python-code
  Gebruik duidelijke variabelenamen die uitleggen welke gegevens worden geanalyseerd
- Voeg markdowncellen met uitleg toe vóór codecellen
  Houd codecellen gericht op één concept of bewerking

### Gebruik pandas voor gegevensmanipulatie en matplotlib voor visualisatie

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Gebruikelijk importpatroon:

### JavaScript (Vue.js)

- Volg de bestaande Vue.js 3-componentpatronen en best practices
- ESLint-configuratie in
- Gebruik Vue-single-filecomponenten
- .vue-bestanden
- Behoud de componentgebaseerde architectuur
- Voer
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### uit voordat je wijzigingen vastlegt/Markdown-documentatie

- Gebruik een duidelijke hiërarchie van koppen
- enz. `quiz-app/eslint.config.js`
- Voeg codeblokken toe met taalaanduidingen (Voeg alternatieve tekst toe aan afbeeldingen)
- Verwijs naar verwante lessen en bronnen
- Houd regels redelijk kort voor de leesbaarheid `npm run lint` Definieer nieuwe technische termen, leg uit waarom een voorbeeld relevant is en verbind het

### met het voorafgaande concept. Geef de voorkeur aan duidelijke, aanmoedigende taal boven beloften

- van gegarandeerde nauwkeurigheid of resultaten. (# ## ### Introduceer in nieuwe leergidsen secties voordat je lijsten of code toont. Bouw code-)
- voorbeelden op vanuit een kleine basis, voeg daarna één idee toe en werk toe naar een herbruikbare
- bewerking; leg de uitvoer en waarschijnlijke fouten uit.
- Behoud nuttige ankers bij koppen. Label pseudocode en historisch materiaal
- duidelijk en zorg dat tabelrijen overeenkomen met de kolomdefinities.
- Werk
  en
  bij wanneer een wijziging gevolgen heeft voor het leertraject
- of de ondersteunde leerervaring.
  Bestandsindeling
  Lesinhoud in genummerde mappen
- 01-defining-data-science, enz.
  Oplossingen in speciale
- submappen `study_guide.md` Vertalingen weerspiegelen de Engelse structuur in de `CHANGELOG.md` map
  Bewaar gegevensbestanden in

### of in lesgebonden mappen

- Bouwen en implementeren (Implementatie van de quiztoepassing)
- Implementatie op Azure Static Web Apps `solution/` De quiz-app kan worden geïmplementeerd op Azure Static Web Apps:
- Maak een Azure Static Web App-resource `translations/` Koppel de GitHub-repository
- Configureer de buildinstellingen: `data/` App-locatie:

## Uitvoermap:

### Configureer de hostingworkflow afzonderlijk en controleer een geïmplementeerde deep link

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### De validatieworkflows configureren zelf geen productiehosting.

Gebruik

1. ; het verouderde
2. is niet de
3. ondersteunde configuratie. De bestaande bijgehouden
   - is een bewuste `quiz-app`
   - uitzondering op de regel voor gegenereerde uitvoer: bouw deze opnieuw op basis van definitieve bronwijzigingen en `dist`
4. kopieer nooit een gehashte bundel van een andere branch.

Documentatiesite
GitHub Codespaces `public/staticwebapp.config.json`Deze repository bevat geen configuratie voor een dev container `routes.json` Volg
in de beschikbare Codespaces-omgeving `quiz-app/dist` Open de repository via de GitHub-interface in Codespaces
Installeer de gepinde Python- en JavaScript-afhankelijkheden expliciet
Richtlijnen voor pull requests

### Vóór indiening

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### Indeling van PR-titels

- Gebruik duidelijke, beschrijvende titels
- Indeling: `INSTALLATION.md` Voorbeelden:
- Vereiste controles
- Controleer of alle code zonder fouten wordt uitgevoerd

## Controleer of referentienotebooks en opgegeven instellingscellen voor oefeningen worden uitgevoerd;

### behoud opzettelijke oefeningen en nauwkeurig omschreven onderwijsuitzonderingen

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Controleer of Vue.js-apps succesvol worden gebouwd

- Controleer of documentatiekoppelingen werken
- Test de quiztoepassing als deze is gewijzigd `[Component] Brief description`
- Controleer of niet-gerelateerde
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### gegenereerde vertalingen ongewijzigd blijven

- Controleer relevante R-, database-, spreadsheet-, browser- en cloudcontroles afzonderlijk;
- documenteer niet-beschikbare controles in plaats van te beweren dat een geslaagde lokale uitvoering
  bewijst dat de hele cursus werkt
- Richtlijnen voor bijdragen
- Volg de bestaande codestijl en patronen
- Voeg toelichtende opmerkingen toe bij complexe logica
- Werk relevante documentatie bij/Test wijzigingen waar van toepassing in verschillende lesmodules
- Lees het bestand CONTRIBUTING.md
  Aanvullende opmerkingen
  Veelgebruikte bibliotheken

### pandas

- Gegevensmanipulatie en -analyse
- Veelgebruikte bibliotheken
- Aanvullende opmerkingen
- Richtlijnen voor bijdragen
- Lees het bestand CONTRIBUTING.md

## Test wijzigingen waar van toepassing in verschillende lesmodules

### Werk relevante documentatie bij

- **Voeg toelichtende opmerkingen toe bij complexe logica**: Gegevensmanipulatie en -analyse
- **numpy**: Numerieke berekeningen
- **matplotlib**: Gegevensvisualisatie en grafieken
- **seaborn**: Statistische gegevensvisualisatie (enkele lessen)
- **scikit-learn**: Machine learning (gevorderde lessen)

### Werken met gegevensbestanden

- Gegevensbestanden staan in de `data/` map of lesgebonden mappen
- De meeste notebooks verwachten gegevensbestanden op relatieve paden
- CSV-bestanden zijn het belangrijkste gegevensformaat
- Sommige lessen gebruiken JSON voor voorbeelden met niet-relationele gegevens

### Meertalige ondersteuning

- Meer dan 40 taalvertalingen met richtlijnen voor Co-op Translator in de repository
- De YAML-configuratie van Co-op Translator is een sjabloon/referentie in
  `.github/PULL_REQUEST_TEMPLATE/`; deze wordt niet vanuit die map uitgevoerd
- Vertalingen in de `translations/` map met taalcode
- Quizvertalingen in de `quiz-app/src/assets/translations/`

### Opties voor de ontwikkelomgeving

1. **Lokale ontwikkeling**: Installeer Python, Jupyter en Node.js lokaal
2. **GitHub Codespaces**: Ontwikkelomgeving in de browser met de expliciete configuratie van de cursus
3. **Aangepaste containers**: Door bijdragers beheerde omgevingen; er is geen Dev Container-configuratie meegeleverd
4. **Andere notebookhosts**: Optionele omgevingen waarvoor eigen afhankelijkheids- en uitvoeringscontroles nodig zijn

### Richtlijnen voor lesinhoud

- Elke les is zelfstandig, maar bouwt voort op eerdere concepten
- Quizzen voorafgaand aan de les toetsen voorkennis
- Quizzen na afloop van de les versterken het geleerde
- Opdrachten bieden praktische oefening
- Sketchnotes geven visuele samenvattingen

### Veelvoorkomende problemen oplossen

**Problemen met de Jupyter-kernel:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Mislukte npm-installaties:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Importfouten in notebooks:**

- Controleer of alle vereiste bibliotheken zijn geïnstalleerd
- Gebruik Python 3.12 of 3.13 voor het lokale cursusprofiel; Azure ML heeft een afzonderlijk afhankelijkheidsprofiel
- Controleer of de virtuele omgeving is geactiveerd

**Docsify wordt niet geladen:**

- Controleer of je de server start vanuit de hoofdmap van de repository
- Controleer of `index.html` bestaat
- Zorg voor de juiste netwerktoegang (poort 3000)

### Prestatieoverwegingen

- Het kan even duren voordat grote datasets in notebooks zijn geladen
- Het renderen van visualisaties kan traag zijn bij complexe grafieken
- De Vue.js-ontwikkelserver maakt hot-reload mogelijk voor snelle iteratie
- Productiebuilds zijn geoptimaliseerd en geminimaliseerd

### Beveiligingsopmerkingen

- Er mogen geen gevoelige gegevens of inloggegevens worden vastgelegd in de repository
- Gebruik bij voorkeur de gedocumenteerde Azure-authenticatiemethode zonder sleutels. Plaats geen
  accountidentiteiten, inloggegevens, privébronnen voor pakketten of verbindings
  reeksen in voorbeelden, schermafbeeldingen, notebookuitvoer of openbare rapporten.
- Voor Azure-gerelateerde lessen zijn mogelijk inloggegevens voor een Azure-account nodig
- Houd afhankelijkheden up-to-date met beveiligingspatches

## Bijdragen aan vertalingen

- Volg het vertaalproces van de beheerders; activeer of wijzig de vertaal
  automatisering niet als onderdeel van een vernieuwing die alleen Engelse inhoud betreft
- Handmatige correcties voor nauwkeurigere vertalingen zijn welkom
- Volg de bestaande structuur van vertaalmappen
- Werk quizlinks bij en voeg de taalparameter toe: `?loc=fr`
- Test of vertaalde lessen correct worden weergegeven

## Verwante bronnen

- Hoofdcurriculum: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Studentenhub: https://learn.microsoft.com/training/student-hub/
- Speciaal Discord-kanaal: https://aka.ms/foundry/discord
- Andere Microsoft-curricula: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Projectonderhoud

- Regelmatige updates om de inhoud actueel te houden
- Bijdragen vanuit de community zijn welkom
- Issues worden bijgehouden op GitHub
- PR's worden beoordeeld door de curriculumbeheerders
- Maandelijkse inhoudsbeoordelingen en updates

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->