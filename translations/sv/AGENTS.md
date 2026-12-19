# AGENTS.md

## Projektöversikt

Data Science for Beginners är en omfattande läroplan på 10 veckor med 20 lektioner, skapad av Microsoft Azure Cloud Advocates. Arkivet är en lärresurs som lär ut grundläggande datavetenskapliga begrepp genom projektbaserade lektioner, inklusive Jupyter-notebookar, interaktiva frågesporter och praktiska uppgifter.

Använd [study_guide.md](study_guide.md) för elevens läranderesa,
[INSTALLATION.md](INSTALLATION.md) för miljöer som stöds,
[VALIDATION.md](VALIDATION.md) för godkännandekontroller och
[CHANGELOG.md](CHANGELOG.md) för historiken över uppdateringar av den engelska versionen.

**Viktig teknik:**

- **Jupyter-notebookar**: Det huvudsakliga läromedlet använder Python 3
- **Python-bibliotek**: pandas, numpy och matplotlib för dataanalys och visualisering
- **Vue.js 3 och Vite**: Frågesportsapplikation (mappen quiz-app)
- **Docsify**: Lokal dokumentationshosting; CDN-tillgångar kräver fortfarande nätverksåtkomst
- **Node.js/npm**: Pakethantering för JavaScript-komponenter
- **Markdown**: Allt lektionsinnehåll och all dokumentation
- **R och SQL**: Separata R-exempel och lokala övningar med relationsdata
- **Azure Machine Learning SDK v2**: Klassisk maskininlärning med tabelldata; en separat Python-miljö och validering mot en aktiv tjänst krävs

**Arkitektur:**

- Flerspråkigt utbildningsarkiv med omfattande översättningar
- Strukturerat i lektionsmoduler (från 1-Introduction till 6-Data-Science-In-Wild)
- Varje lektion innehåller en README, notebookar, uppgifter och frågesporter
- Fristående Vue.js-frågesportsapplikation för bedömningar före/och efter lektionen
- GitHub Codespaces kan användas efter den dokumenterade konfigurationen; det finns ingen incheckad Dev Container-konfiguration

## Omfattning och säkerhet

För arbete med den engelska läroplanen ska du ändra källfilerna, inte genererade
översättningar. `scripts/english-manifest.json` definierar källinventeringen.
Den omfattar `quiz-app/src/assets/translations/en` som ett uttryckligt undantag från
undantaget för översättningskatalogen.

- Bevara alla övriga översättningsträd, lokaliserade notebookar och genererade
  CO-OP TRANSLATOR-block i rotdokument.
- Bevara ordningen på de 20 lektionerna, frågesporternas identifierare och avsiktliga TODO-uppgifter för elever.
  Gör inte om en övning till en färdig lösning bara för att få ett godkänt test.
- Behåll klassisk Azure Machine Learning i lektionerna 18–19. Närliggande Foundry- eller
  generativ AI-läroplaner är valfria tillägg, inte ersättningsplattformar.
- Lägg inte in autentiseringsuppgifter, kontospecifik konfiguration, datauppsättningar som genererats av ett test,
  modellhämtningar eller körda notebookutdata i incheckningar.
- Använd endast uttryckligen auktoriserade Azure-resurser. Välj konto,
  prenumeration, region och resursägare innan ett aktivt test; försvaga inte
  autentisering, policyer eller delade resursinställningar för att få testet att godkännas.

## Konfigurationskommandon

### Konfiguration av arkivet

```bash
# Clone the repository (if not already cloned)
git clone https://github.com/microsoft/Data-Science-For-Beginners.git
cd Data-Science-For-Beginners
```

### Konfiguration av Python-miljö

Den lokala undervisningsprofilen stöder Python 3.12 och 3.13. CI kontrollerar även
den exakta CPython 3.13.5-baslinjen; det är ett äldre reproducerbarhetsmål, inte en
rekommendation att undvika senare säkerhetsuppdateringar. Blanda inte de lokala profilerna och Azure
ML-beroendeprofilerna.

I PowerShell kan du använda en miljö utan att ändra aktiveringsprincipen:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pip check
```

För andra skal följer du aktiveringsanvisningarna i `INSTALLATION.md`.
Kommandona nedan förutsätter att den avsedda miljön är aktiv; annars använder du dess
fullständiga sökväg till tolken. Betrakta `requirements.in` som specifikationen för direkta beroenden och
som `requirements.txt` den låsta beroendeprofilen. Testa beroende
ändringar i stället för att ersätta låsta versioner med obundna `latest` installationer.

### Konfiguration av frågesportsapplikationen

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

Använd en Node.js-version som uppfyller projektets `engines` fält. Vites
utvecklingsadress är vanligtvis `http://localhost:5173`; använd adressen som skrivs ut
av servern om porten är upptagen.

### Docsify-dokumentationsserver

```bash
# Install Docsify globally
npm install -g docsify-cli

# Serve documentation locally
docsify serve

# Documentation will be available at localhost:3000
```

### Konfiguration av visualiseringsprojekt

För visualiseringsprojekt som meaningful-visualizations (lektion 13):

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

I lektion 13 används avsiktligt Vues kompatibilitetsversion för den befintliga grafkomponenten. Behåll
och `vue` versionerna synkroniserade och kör tester av grafens beteende `@vue/compat` efter ändringar av beroenden eller komponenter.
tester efter ändringar av beroenden eller komponenter.

## Arbetsflöde för utveckling

### Arbeta med Jupyter-notebookar

1. Starta Jupyter i arkivets rotkatalog: `jupyter notebook`
2. Gå till önskad lektionsmapp
3. Öppna `.ipynb` filer för att arbeta med övningarna
4. Följ notebookens angivna arbetskatalog och sökvägar till stödfiler
5. De flesta notebookar använder pandas, numpy och matplotlib – se till att dessa är installerade

### Lektionsstruktur

Varje lektion innehåller vanligtvis:

- `README.md` - Huvudinnehåll med teori och exempel
- `notebook.ipynb` - Praktiska övningar i Jupyter-notebookar
- `assignment.ipynb` eller `assignment.md` - Övningsuppgifter
- `solution/` mapp – lösningsnotebookar och kod
- `images/` mapp – kompletterande visuellt material

### Utveckling av frågesportsapplikationen

- Vue.js 3-applikation med Vites hot reload under utveckling
- Frågesporter lagras i `quiz-app/src/assets/translations/`
- Varje språk har en egen översättningsmapp (en, fr, es osv.)
- Frågesporterna numreras från 0 till 39 (totalt 40 frågesporter)

### Lägga till översättningar

- Översättningar läggs i mappen `translations/` i arkivets rotkatalog
- Varje språk har en fullständig lektionsstruktur som speglar den engelska
- Den incheckade Co-op Translator-konfigurationen finns under
  `.github/PULL_REQUEST_TEMPLATE/co-op-translator.yml`, inte i ett aktivt arbetsflöde.
  Bekräfta översättningsprocessen med ansvariga innan du genererar innehåll på nytt.
- Ändringar i översättningar är en separat uppgift: läs språkets `AGENTS.md`
  och bevara den genererade strukturen. Ta inte med dem i en uppdatering som endast gäller engelska.
  uppdatering.

## Testinstruktioner

### Testning av frågesportsapplikationen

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

### Testning av notebookar

- Kör `python scripts\validate_notebooks.py --execute --output-dir <absolute-artifact-directory>` från arkivets rotkatalog; utdatakatalogen måste ligga utanför utcheckningen
- Behåll den engelska tillgångsinventeringen i `scripts/python-assets.json` aktuell
- Bevara avsiktliga TODO-uppgifter för elever och noggrant avgränsade undervisningsundantag
- Kontrollera att datafilerna är åtkomliga och att utdata genereras korrekt
- Kontrollera att visualiseringar återges korrekt
- Kör `python -m unittest discover -s scripts -p "test_*.py"` för introduktionsexempel och skyddsåtgärder i testköraren
- Validera R-, kalkylblads-, webbläsar- och Azure-liveflöden separat; se `VALIDATION.md`
- Den lokala notebook-köraren rapporterar tillgångar för separata profiler som blockerade i stället
  för att köra betaltjänster. Ett godkänt resultat inom det vanliga lokala omfånget är inte ett
  godkänt resultat för hela kursen. Använd `--require-all` endast när alla nödvändiga profiler är
  tillgängliga.

### Testning av kalkylblad och databaser

Kör de lokala regressionstesterna för databas- och kalkylbladshjälpare från arkivets
rotkatalog:

```console
python -m unittest discover -s 2-Working-With-Data/tests -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

Det andra kommandot kräver LibreOffice Calc och Poppler. Det räknar om
tillfälliga kopior av arbetsböcker och återger diagrammen; saknade motorer innebär att körningen blockeras,
inte att den godkänns. Det engelska arbetsflödet kör denna kontroll i en Linux-profil och
sparar tillhörande underlag. En genomgång i Excels användargränssnitt är en separat kontroll.

Cosmos-validering är valfri och fristående från den lokala Python-profilen. Hjälpfunktionen
skapar inget Azure-konto. Verifiera först den valda identiteten och
det avsedda testmålet, använd minsta möjliga behörighet och utse en tydlig
ansvarig för rensning. Kör inte betalda molntester eller inloggningsflöden i portalen från
vanliga jobb för pull-begäranden.

Det offlinebaserade SDK-jobbet installerar och kontrollerar både ML- och Cosmos-profilerna och kör sedan
deras kontrakts- och isoleringstester utan autentisering. Aktiv ML-leverans
använder lektionens poängsättningsadapter i en granskad fjärrmiljö med versionshantering;
den lokala SDK-profilen är inte den körmiljön. Registrera faktiska giltiga och
felaktiga HTTP-svar före rensningen, inte bara undantag på klientsidan.

### Dokumentationstestning

Från arkivets rotkatalog:

```console
npm ci
npm run test:english
npm run validate:english
npm run test:markdown
npm run validate:markdown
npm run test:pdf
```

Dessa kontroller använder den engelska inventeringen, bevarar genererade översättningsblock
och kontrollerar lokala mål och ankare. Markdown-kontroller omfattar även roten
`AGENTS.md`. De bevisar inte att alla externa URL:er eller värdtjänster är
tillgängliga. Granska det återgivna dokumentet som eleverna möter efter större
layout- eller innehållsändringar.

Använd `npm run test:browser` för den faktiska webbplatsens/frågesportsflöde, inte bara en tom
webbläsarsida. Lektion 13 har separata webbläsartester för grafer. Använd vid behov
antingen `PUPPETEER_EXECUTABLE_PATH` eller
`PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` för att välja en installerad webbläsare som stöds.
Låt sandlådan vara aktiverad och stoppa endast processer som testet har startat.

### Automatisering av pull-begäranden

`.github/workflows/english-curriculum-validation.yml` är det huvudsakliga
godkännandearbetsflödet för flera körmiljöer. `.github/workflows/curriculum-build-validation.yml`
och `.github/workflows/codeql.yml` ger kompletterande bygg- och/säkerhetskontroller.
Utöka befintliga jobb när det är praktiskt möjligt i stället för att duplicera kostsamma kontroller.

- Se till att vanliga kontroller för pull-begäranden går att återskapa, saknar förhöjda behörigheter och inte använder
  Azure-autentiseringsuppgifter eller betald resursprovisionering.
- Lås fast versionerna för åtgärder från tredje part enligt arkivets befintliga praxis.
  Kör inte kod från pull-begäranden med en privilegierad `pull_request_target`
  token.
- Ladda upp användbar diagnostik vid fel utan autentiseringsuppgifter eller privata konfigurationsuppgifter
  . En överhoppad eller blockerad körmiljö är inte en godkänd körmiljö.
- Lägg till relevanta regressionstester när du åtgärdar beteenden. Rapportera den
  faktiskt testade revisionen, miljön och kommandots resultat.

### Kodkvalitetskontroller

```bash
# Vue.js projects (quiz-app and visualization projects)
cd quiz-app  # or visualization project folder
npm run lint

# Python notebooks use the fresh-kernel runner and targeted assertions above.
# Imports or syntax checks alone are not execution evidence.
```

## Riktlinjer för kodstil

### Python (Jupyter-notebookar)

- Följ PEP 8:s stilriktlinjer för Python-kod
- Använd tydliga variabelnamn som förklarar vilka data som analyseras
- Lägg till Markdown-celler med förklaringar före kodceller
- Begränsa kodceller till enskilda begrepp eller åtgärder
- Använd pandas för databearbetning och matplotlib för visualisering
- Vanligt importmönster:
  ```python
  import pandas as pd
  import numpy as np
  import matplotlib.pyplot as plt
  ```

### JavaScript/Vue.js

- Följ befintliga Vue.js 3-mönster och bästa praxis för komponenter
- ESLint-konfiguration i `quiz-app/eslint.config.js`
- Använd Vue-komponenter i enskilda filer (.vue-filer)
- Behåll en komponentbaserad arkitektur
- Kör `npm run lint` innan du checkar in ändringar

### Markdown-dokumentation

- Använd en tydlig hierarki för rubriker (# ## ### osv.)
- Inkludera kodblock med språkspecifikationer
- Lägg till alternativtext för bilder
- Länka till relaterade lektioner och resurser
- Håll raderna lagom korta så att texten är lättläst
- Definiera nya tekniska termer, förklara varför ett exempel är relevant och koppla det
  till det föregående begreppet. Föredra ett tydligt och uppmuntrande språk framför löften
  om garanterad korrekthet eller resultat.
- I nya studieguider ska avsnitt introduceras före listor eller kod. Bygg ut kod
  från en liten grund till en enda tillagd idé och därefter en återanvändbar
  åtgärd; förklara resultatet och sannolika misstag.
- Bevara användbara rubrikankare. Märk pseudokod och historiskt material
  tydligt och se till att tabellraderna stämmer överens med kolumndefinitionerna.
- Uppdatera `study_guide.md` och `CHANGELOG.md` när en ändring påverkar elevens
  väg genom materialet eller den lärandeupplevelse som stöds.

### Filorganisation

- Lektionsinnehåll i numrerade mappar (01-defining-data-science osv.)
- Lösningar i särskilda `solution/` undermappar
- Översättningar speglar den engelska strukturen i `translations/` mappen
- Förvara datafiler i `data/` eller i lektionsspecifika mappar

## Bygg och driftsättning

### Driftsättning av frågesportsapplikationen

```bash
cd quiz-app

# Build production version
npm run build

# Output is in dist/ folder
# Deploy dist/ folder to static hosting (Azure Static Web Apps, Netlify, etc.)
```

### Driftsättning med Azure Static Web Apps

quiz-app kan driftsättas med Azure Static Web Apps:

1. Skapa en Azure Static Web Apps-resurs
2. Anslut till GitHub-arkivet
3. Konfigurera bygginställningar:
   - Appens plats: `quiz-app`
   - Utdataplats: `dist`
4. Konfigurera värdarbetsflödet separat och verifiera en direktlänk till en undersida efter driftsättningen

Valideringsarbetsflödena konfigurerar inte själva värdskapet för produktion.
Använd `public/staticwebapp.config.json`; den utfasade `routes.json` är inte den
konfiguration som stöds. Den befintliga spårade `quiz-app/dist` är ett avsiktligt
undantag från regeln för genererade utdata: bygg om den från de slutliga källändringarna,
kopiera aldrig en hashad paketering från en annan gren.

### Dokumentationswebbplats

```bash
# Build PDF from Docsify (optional)
npm run convert

# Docsify documentation is served directly from markdown files
# No build step required for deployment
# Deploy repository to static hosting with Docsify
```

### GitHub Codespaces

- Det här arkivet innehåller ingen konfiguration för utvecklingscontainrar
- Följ `INSTALLATION.md` i den tillgängliga Codespaces-miljön
- Öppna arkivet i Codespaces via GitHubs användargränssnitt
- Installera de låsta Python- och JavaScript-beroendena uttryckligen

## Riktlinjer för pull-begäranden

### Innan du skickar in

```bash
# For Vue.js changes in quiz-app
cd quiz-app
npm run lint
npm run build

# Test changes locally
npm run serve
```

### Format för PR-titlar

- Använd tydliga och beskrivande titlar
- Format: `[Component] Brief description`
- Exempel:
  - `[Lesson 7] Fix Python notebook import error`
  - `[Quiz App] Add German translation`
  - `[Docs] Update README with new prerequisites`

### Obligatoriska kontroller

- Se till att all kod körs utan fel
- Verifiera att referensnotebookar och deklarerade konfigurationsceller för övningar kan köras;
  bevara avsiktliga övningar och noggrant avgränsade undervisningsundantag
- Bekräfta att Vue.js-appar byggs utan problem
- Kontrollera att dokumentationslänkar fungerar
- Testa frågesportsapplikationen om den har ändrats
- Kontrollera att orelaterade/genererade översättningar förblir oförändrade
- Kör relevanta kontroller för R, databaser, kalkylblad, webbläsare och moln separat;
  dokumentera kontroller som inte kunnat köras i stället för att hävda att en grön lokal körning
  bevisar att hela kursen fungerar

### Riktlinjer för bidrag

- Följ befintlig kodstil och befintliga mönster
- Lägg till förklarande kommentarer för komplex logik
- Uppdatera relevant dokumentation
- Testa ändringar i olika lektionsmoduler när det är tillämpligt
- Läs filen CONTRIBUTING.md

## Ytterligare information

### Vanliga bibliotek

- **pandas**: Databearbetning och analys
- **numpy**: Numeriska beräkningar
- **matplotlib**: Datavisualisering och diagram
- **seaborn**: Statistisk datavisualisering (vissa lektioner)
- **scikit-learn**: Maskininlärning (avancerade lektioner)

### Arbeta med datafiler

- Datafiler finns i `data/` mappen eller i lektionsspecifika kataloger
- De flesta notebook-filer förutsätter att datafiler finns på relativa sökvägar
- CSV-filer är det huvudsakliga dataformatet
- Vissa lektioner använder JSON för exempel med icke-relationella data

### Flerspråkigt stöd

- Över 40 språkversioner med vägledning från Co-op Translator i lagringsplatsen
- Co-op Translator YAML-filen är en mall/referens i
  `.github/PULL_REQUEST_TEMPLATE/`; den körs inte från den katalogen
- Översättningar i `translations/` mappen med språkkoder
- Översättningar av quiz i `quiz-app/src/assets/translations/`

### Alternativ för utvecklingsmiljö

1. **Lokal utveckling**: Installera Python, Jupyter och Node.js lokalt
2. **GitHub Codespaces**: Webbläsarbaserad utveckling med den uttryckliga kurskonfigurationen
3. **Anpassade containrar**: Miljöer som hanteras av bidragsgivare; det finns ingen medföljande Dev Container-konfiguration
4. **Andra notebook-värdar**: Valfria miljöer som kräver egna beroende- och körningskontroller

### Riktlinjer för lektionsinnehåll

- Varje lektion är fristående men bygger vidare på tidigare begrepp
- Quiz före lektionen testar förkunskaper
- Quiz efter lektionen befäster kunskaperna
- Uppgifter ger praktisk övning
- Skissanteckningar ger visuella sammanfattningar

### Felsökning av vanliga problem

**Problem med Jupyter-kärnan:**

```bash
# Ensure correct kernel is installed
python -m ipykernel install --user --name=datascience
```

**Problem med npm-installationen:**

```bash
# Verify the cache and restore the checked-in dependency versions
npm cache verify
npm ci
```

**Importfel i notebook-filer:**

- Kontrollera att alla nödvändiga bibliotek är installerade
- Använd Python 3.12 eller 3.13 för kursprofilen på den lokala datorn; Azure ML har en separat beroendeprofil
- Kontrollera att den virtuella miljön är aktiverad

**Docsify läses inte in:**

- Kontrollera att du kör webbservern från lagringsplatsens rotkatalog
- Kontrollera att `index.html` finns
- Kontrollera att nätverksåtkomsten fungerar (port 3000)

### Prestandaöverväganden

- Stora datauppsättningar kan ta tid att läsa in i notebook-filer
- Det kan gå långsamt att återge komplexa visualiseringar
- Vue.js-utvecklingsservern möjliggör direkt omladdning för snabbare iteration
- Produktionsbyggen är optimerade och minifierade

### Säkerhetsinformation

- Inga känsliga data eller autentiseringsuppgifter får checkas in
- Föredra den dokumenterade lösenordsfria autentiseringsvägen för Azure. Lägg inte in
  kontots identiteter, autentiseringsuppgifter, privata paketkällor eller anslutnings
  strängar i exempel, skärmbilder, notebook-utdata eller offentliga rapporter.
- Azure-relaterade lektioner kan kräva autentiseringsuppgifter för ett Azure-konto
- Håll beroenden uppdaterade för att få säkerhetskorrigeringar

## Bidra till översättningar

- Följ underhållarnas översättningsprocess; aktivera eller ändra inte
  automatiseringen av översättningar som en del av en uppdatering som endast gäller engelska
- Manuella korrigeringar som förbättrar översättningarnas korrekthet välkomnas
- Följ den befintliga strukturen för översättningsmappar
- Uppdatera quizlänkar så att de innehåller språkparametern: `?loc=fr`
- Testa att översatta lektioner återges korrekt

## Relaterade resurser

- Huvudkursplan: https://aka.ms/datascience-beginners
- Microsoft Learn: https://learn.microsoft.com/training/
- Studenthubben: https://learn.microsoft.com/training/student-hub/
- Särskild Discord-kanal: https://aka.ms/foundry/discord
- Andra Microsoft-kursplaner: ML for Beginners, AI for Beginners, Web Dev for Beginners

## Projektunderhåll

- Regelbundna uppdateringar håller innehållet aktuellt
- Bidrag från gemenskapen välkomnas
- Problem följs upp på GitHub
- PR:er granskas av kursplanens underhållare
- Månatliga innehållsgranskningar och uppdateringar

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->