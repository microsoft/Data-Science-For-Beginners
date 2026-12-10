# Quizzer

Disse quizzer er quizzerne før og efter forelæsningerne i datalogipensummet på https://aka.ms/datascience-beginners
## Tilføjelse af et oversat quizsæt

Tilføj en oversættelse af quizzerne ved at oprette tilsvarende quizstrukturer i mapperne `assets/translations`. De kanoniske quizzer findes i `assets/translations/en`. Quizzerne er opdelt i flere grupper. Sørg for, at nummereringen passer til det relevante quizafsnit. Der er i alt 40 quizzer i dette pensum, og tællingen starter ved 0.

Når du har redigeret oversættelserne, skal du redigere filen index.js i oversættelsesmappen, så den importerer alle filerne i overensstemmelse med konventionerne i `en`.

Rediger filen `index.js` i `assets/translations` for at importere de nye oversatte filer.

Rediger derefter rullemenuen i `App.vue` i denne app for at tilføje dit sprog. Sørg for, at den lokaliserede forkortelse stemmer overens med mappenavnet for dit sprog.

Til sidst skal du redigere alle quizlinks i de oversatte lektioner, hvis de findes, så de inkluderer denne lokalisering som en forespørgselsparameter: for eksempel `?loc=fr`.



## Projektopsætning

Brug Node.js 22.13.0+ (22.x), 24+ (24.x) eller 26+ samt npm.
Kør disse kommandoer fra `quiz-app`:

```sh
npm ci
```

### Kompilerer og genindlæser automatisk under udvikling

```
npm run serve
```

### Kompilerer og minificerer til produktion

```
npm run build
```

### Kontrollerer filer med linter

```sh
npm run lint
```

Kør `npm run lint -- --fix` for automatiske rettelser.

### Kører regressionstests

```sh
npm test
npm audit
```

Testene dækker quizrouting, valg af lokalitet, feedback på svar og gennemførelse.

### Tilpas konfigurationen

Appen bruger Vue 3, Vue Router 4, vue-i18n 11 og Vite. Se
[referencen til Vite-konfiguration](https://vite.dev/config/). Vue CLI og Babel er
ikke længere nødvendige. Quizdataene forbliver i `src/assets/translations`; de gengives
som almindelig tekst og kompileres ikke som vue-i18n-meddelelsesskabeloner.

Den offentlige basissti er som standard `/`. Ved en udrulning til en understi skal du køre
`npm run build -- --base=/quizzes/` (eller `npm run serve -- --base=/quizzes/`
til lokal udvikling). Routerens historik og aktivernes URL'er bruger den samme basissti.
Konfigurer værten til at levere `index.html` for historikruter som `/quiz/0`;
ved en udrulning til en understi skal denne reserve også begrænses til understien.
Den eksisterende `public/routes.json` og faviconet kopieres uændret til `dist`.
Udrul `dist`, ikke kildemappen. De versionsstyrede `dist`-filer gendannes
med `npm run build`; genopbyg efter ændringer af afhængigheder eller kildekode.

`?loc=en`, `?loc=es` og den eksisterende delvise oversættelse af `?loc=fr` understøttes stadig.
Ukendte eller gentagne lokalitetsparametre falder tilbage til engelsk.
Links til startsiden og quizzer bevarer den valgte lokalitet.

Tak til den oprindelige version af denne quizapp: https://github.com/arpan45/simple-quiz-vue

## Udrulning til Azure

Her er en trinvis vejledning, der hjælper dig i gang:

1. Opret en fork af et GitHub-arkiv
Sørg for, at koden til din statiske webapp findes i dit GitHub-arkiv. Opret en fork af dette arkiv.

2. Opret en Azure Static Web App
- Opret en [Azure-konto](http://azure.microsoft.com)
- Gå til [Azure-portalen](https://portal.azure.com) 
- Klik på “Opret en ressource”, og søg efter “Static Web App”.
- Klik på “Opret”.

3. Konfigurer Static Web App
- Grundlæggende: Abonnement: Vælg dit Azure-abonnement.
- Ressourcegruppe: Opret en ny ressourcegruppe, eller brug en eksisterende.
- Navn: Angiv et navn til din statiske webapp.
- Område: Vælg det område, der er nærmest dine brugere.

- #### Udrulningsoplysninger:
- Kilde: Vælg “GitHub”.
- GitHub-konto: Giv Azure tilladelse til at få adgang til din GitHub-konto.
- Organisation: Vælg din GitHub-organisation.
- Arkiv: Vælg det arkiv, der indeholder din statiske webapp.
- Gren: Vælg den gren, du vil udrulle fra.

- #### Buildoplysninger:
- Buildforudindstillinger: Vælg det framework, din app er bygget med (f.eks. React, Angular, Vue osv.).
- Appplacering: Angiv den mappe, der indeholder din appkode (f.eks. /, hvis den ligger i roden).
- API-placering: Hvis du har et API, skal du angive dets placering (valgfrit).
- Outputplacering: Angiv den mappe, hvor buildoutputtet genereres (f.eks. build eller dist).

4. Gennemse og opret
Gennemse dine indstillinger, og klik på “Opret”. Azure konfigurerer de nødvendige ressourcer og opretter et GitHub Actions-workflow i dit arkiv.

5. GitHub Actions-workflow
Azure opretter automatisk en GitHub Actions-workflowfil i dit arkiv (.github/workflows/azure-static-web-apps-<name>.yml). Dette workflow håndterer build- og udrulningsprocessen.

6. Overvåg udrulningen
Gå til fanen “Actions” i dit GitHub-arkiv.
Du bør kunne se et workflow, der kører. Dette workflow bygger og udruller din statiske webapp til Azure.
Når workflowet er fuldført, vil din app være tilgængelig på den angivne Azure-URL.

### Eksempel på workflowfil

Her er et eksempel på, hvordan GitHub Actions-workflowfilen kan se ud:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "quiz-app" # App source code path
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### Yderligere ressourcer
- [Dokumentation om Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentation om GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->