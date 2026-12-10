# Quizzen

Deze quizzen zijn de quizzen vóór en na de colleges voor het curriculum data science van https://aka.ms/datascience-beginners
## Een vertaalde quizset toevoegen

Voeg een vertaling van de quiz toe door overeenkomende quizstructuren aan te maken in de `assets/translations` mappen. De canonieke quizzen staan in `assets/translations/en`. De quizzen zijn opgesplitst in verschillende groepen. Zorg dat de nummering overeenkomt met de juiste quizsectie. Er zijn in totaal 40 quizzen in dit curriculum, waarbij de telling begint bij 0.

Bewerk na het aanpassen van de vertalingen het bestand index.js in de vertaalmap om alle bestanden te importeren volgens de conventies in `en`.

Bewerk het `index.js` bestand in `assets/translations` om de nieuwe vertaalde bestanden te importeren.

Bewerk vervolgens de vervolgkeuzelijst in `App.vue` in deze app om je taal toe te voegen. Laat de gelokaliseerde afkorting overeenkomen met de mapnaam voor je taal.

Bewerk ten slotte alle quizlinks in de vertaalde lessen, als die er zijn, zodat deze lokalisatie als queryparameter is opgenomen: `?loc=fr` bijvoorbeeld.



## Project instellen

Gebruik Node.js 22.13.0+ (22.x), 24+ (24.x), of 26+ en npm.
Voer deze opdrachten uit vanuit `quiz-app`:

```sh
npm ci
```

### Compileert en voert hot-reload uit voor ontwikkeling

```
npm run serve
```

### Compileert en verkleint voor productie

```
npm run build
```

### Controleert bestanden op lintfouten

```sh
npm run lint
```

Voer voor automatische oplossingen uit `npm run lint -- --fix`.

### Voert regressietests uit

```sh
npm test
npm audit
```

Tests omvatten quizroutering, taalkeuze, feedback op antwoorden en voltooiing.

### Configuratie aanpassen

De app gebruikt Vue 3, Vue Router 4, vue-i18n 11 en Vite. Zie de
[Vite-configuratiereferentie](https://vite.dev/config/). Vue CLI en Babel zijn
niet langer vereist. Quizgegevens blijven in `src/assets/translations`; deze worden weergegeven
als platte tekst en niet gecompileerd als vue-i18n-berichttemplates.

De standaard openbare basis is `/`. Voer voor implementatie onder een subpad uit
`npm run build -- --base=/quizzes/` (of `npm run serve -- --base=/quizzes/`
voor lokale ontwikkeling). Routergeschiedenis en asset-URL's gebruiken dezelfde basis.
Configureer de host om `index.html` te serveren voor geschiedenisroutes zoals `/quiz/0`;
scope die fallback bij implementatie onder een subpad ook tot dat subpad.
De bestaande `public/routes.json` en favicon worden ongewijzigd gekopieerd naar `dist` ongewijzigd.
Implementeer `dist`, niet de bronmap. De bijgehouden `dist` bestanden worden opnieuw gegenereerd
met `npm run build`; bouw opnieuw na wijzigingen in afhankelijkheden of broncode.

`?loc=en`, `?loc=es`, en de bestaande gedeeltelijke `?loc=fr` vertaling blijven ondersteund. Onbekende of herhaalde taalparameters vallen terug op Engels.
Home- en quizlinks behouden de geselecteerde taal.
Met dank aan de oorspronkelijke versie van deze quizapp:

Credits: Dank aan de oorspronkelijke versie van deze quizapp: https://github.com/arpan45/simple-quiz-vue

## Implementeren op Azure

Hier volgt een stapsgewijze handleiding om aan de slag te gaan:

1. Fork een GitHub-repository
Zorg ervoor dat de code van je statische webapp in je GitHub-repository staat. Fork deze repository.

2. Een Azure Static Web App maken
- Maak een Azure-account aan en [Azure-account](http://azure.microsoft.com)
- Ga naar de [Azure-portal](https://portal.azure.com) 
- Klik op “Een resource maken” en zoek naar “Static Web App”.
- Klik op “Maken”.

3. De Static Web App configureren
- Basis: Abonnement: Selecteer je Azure-abonnement.
- Resourcegroep: Maak een nieuwe resourcegroep of gebruik een bestaande.
- Naam: Geef je statische webapp een naam.
- Regio: Kies de regio die het dichtst bij je gebruikers ligt.

- #### Implementatiedetails:
- Bron: Selecteer “GitHub”.
- GitHub-account: Autoriseer Azure om toegang te krijgen tot je GitHub-account.
- Organisatie: Selecteer je GitHub-organisatie.
- Repository: Kies de repository met je statische webapp.
- Branch: Selecteer de branch van waaruit je wilt implementeren.

- #### Buildgegevens:
- Buildvoorinstellingen: Kies het framework waarmee je app is gebouwd (bijv. React, Angular, Vue, enz.).
- App-locatie: Geef de map op met je app-code (bijv. / als deze zich in de hoofdmap bevindt).
- API-locatie: Geef de locatie op als je een API hebt (optioneel).
- Uitvoermap: Geef de map op waarin de builduitvoer wordt gegenereerd (bijv. build of dist).

4. Controleren en maken
Controleer je instellingen en klik op “Maken”. Azure stelt de benodigde resources in en maakt een GitHub Actions-workflow in je repository.

5. GitHub Actions-workflow
Azure maakt automatisch een GitHub Actions-workflowbestand in je repository aan (.github/workflows/azure-static-web-apps-<name>.yml). Deze workflow verzorgt het build- en implementatieproces.

6. De implementatie controleren
Ga naar het tabblad “Actions” in je GitHub-repository.
Je zou een workflow moeten zien die wordt uitgevoerd. Deze workflow bouwt je statische webapp en implementeert deze op Azure.
Zodra de workflow is voltooid, is je app beschikbaar via de opgegeven Azure-URL.

### Voorbeeld van een workflowbestand

Hier volgt een voorbeeld van hoe het GitHub Actions-workflowbestand eruit kan zien:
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

### Aanvullende bronnen
- [Documentatie over Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Documentatie over GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->