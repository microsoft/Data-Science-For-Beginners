# Quizer

Disse quizene er quizene før og etter forelesningene i læreplanen for datavitenskap på https://aka.ms/datascience-beginners
## Legge til et oversatt quizsett

Legg til en oversettelse av quizene ved å opprette tilsvarende quizstrukturer i mappene `assets/translations`. De kanoniske quizene ligger i `assets/translations/en`. Quizene er delt inn i flere grupper. Sørg for at nummereringen stemmer overens med riktig quizdel. Det er totalt 40 quizer i denne læreplanen, og tellingen starter på 0.

Når du har redigert oversettelsene, redigerer du index.js-filen i oversettelsesmappen for å importere alle filene i henhold til konvensjonene i `en`.

Rediger filen `index.js` i `assets/translations` for å importere de nye oversatte filene.

Deretter redigerer du rullegardinmenyen i `App.vue` i denne appen for å legge til språket ditt. Bruk samme lokaliserte forkortelse som mappenavnet for språket ditt.

Til slutt redigerer du alle quizlenkene i de oversatte leksjonene, hvis de finnes, slik at de inkluderer denne lokaliseringen som en spørringsparameter, for eksempel: `?loc=fr`.



## Prosjektoppsett

Bruk Node.js 22.13.0+ (22.x), 24+ (24.x) eller 26+ og npm.
Kjør disse kommandoene fra `quiz-app`:

```sh
npm ci
```

### Kompilerer og laster inn på nytt ved utvikling

```
npm run serve
```

### Kompilerer og minimerer for produksjon

```
npm run build
```

### Kontrollerer filer

```sh
npm run lint
```

Kjør `npm run lint -- --fix` for automatiske rettelser.

### Kjører regresjonstester

```sh
npm test
npm audit
```

Testene dekker ruting for quizer, valg av språk, tilbakemelding på svar og fullføring.

### Tilpass konfigurasjonen

Appen bruker Vue 3, Vue Router 4, vue-i18n 11 og Vite. Se
[referansen for Vite-konfigurasjon](https://vite.dev/config/). Vue CLI og Babel er
ikke lenger nødvendig. Quizdataene ligger fortsatt i `src/assets/translations`; de vises
som ren tekst og kompileres ikke som vue-i18n-meldingsmaler.

Standard offentlig base er `/`. For distribusjon under en underbane kjører du
`npm run build -- --base=/quizzes/` (eller `npm run serve -- --base=/quizzes/`
for lokal utvikling). Ruterhistorikken og URL-ene til ressurser bruker den samme basen.
Konfigurer verten til å levere `index.html` for historikkruter som `/quiz/0`;
for distribusjon under en underbane må reservefallet også begrenses til underbanen.
Den eksisterende `public/routes.json` og favicon-filen kopieres uendret til `dist`.
Distribuer `dist`, ikke kildemappen. De sporede `dist`-filene genereres på nytt
med `npm run build`; bygg på nytt etter endringer i avhengigheter eller kildekode.

`?loc=en`, `?loc=es` og den eksisterende delvise oversettelsen `?loc=fr` er fortsatt
støttet. Ukjente eller gjentatte språkparametere faller tilbake til engelsk.
Hjem- og quizlenker beholder det valgte språket.

Takk: Takk til den opprinnelige versjonen av denne quizappen: https://github.com/arpan45/simple-quiz-vue

## Distribusjon til Azure

Her er en trinnvis veiledning som hjelper deg med å komme i gang:

1. Fork et GitHub-repositorium
Sørg for at koden til den statiske webappen ligger i GitHub-repositoriet ditt. Fork dette repositoriet.

2. Opprett en Azure Static Web App
- Opprett en [Azure-konto](http://azure.microsoft.com)
- Gå til [Azure-portalen](https://portal.azure.com) 
- Klikk på «Create a resource», og søk etter «Static Web App».
- Klikk på «Create».

3. Konfigurer Static Web App
- Grunnleggende: Abonnement: Velg Azure-abonnementet ditt.
- Ressursgruppe: Opprett en ny ressursgruppe eller bruk en eksisterende.
- Navn: Oppgi et navn på den statiske webappen.
- Region: Velg regionen som ligger nærmest brukerne dine.

- #### Distribusjonsdetaljer:
- Kilde: Velg «GitHub».
- GitHub-konto: Autoriser Azure til å få tilgang til GitHub-kontoen din.
- Organisasjon: Velg GitHub-organisasjonen din.
- Repository: Velg repositoriet som inneholder den statiske webappen din.
- Gren: Velg grenen du vil distribuere fra.

- #### Byggdetaljer:
- Forhåndsinnstillinger for bygging: Velg rammeverket appen din er bygget med (f.eks. React, Angular, Vue osv.).
- Appplassering: Angi mappen som inneholder appkoden din (f.eks. / hvis den ligger i rotmappen).
- API-plassering: Hvis du har et API, angir du plasseringen (valgfritt).
- Utdataplassering: Angi mappen der byggutdataene genereres (f.eks. build eller dist).

4. Gjennomgå og opprett
Gjennomgå innstillingene dine og klikk på «Create». Azure konfigurerer de nødvendige ressursene og oppretter en GitHub Actions-arbeidsflyt i repositoriet ditt.

5. GitHub Actions-arbeidsflyt
Azure oppretter automatisk en GitHub Actions-arbeidsflytfil i repositoriet ditt (.github/workflows/azure-static-web-apps-<name>.yml). Denne arbeidsflyten håndterer byggingen og distribusjonen.

6. Følg med på distribusjonen
Gå til fanen «Actions» i GitHub-repositoriet ditt.
Du skal se en arbeidsflyt som kjører. Denne arbeidsflyten bygger og distribuerer den statiske webappen din til Azure.
Når arbeidsflyten er fullført, blir appen din tilgjengelig på den angitte Azure-URL-en.

### Eksempelfil for arbeidsflyt

Her er et eksempel på hvordan GitHub Actions-arbeidsflytfilen kan se ut:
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

### Flere ressurser
- [Dokumentasjon for Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentasjon for GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->