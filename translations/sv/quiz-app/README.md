# Quiz

Dessa quiz är quiz före och efter föreläsningarna i datavetenskapskursplanen på https://aka.ms/datascience-beginners
## Lägga till en översatt quizuppsättning

Lägg till en quizöversättning genom att skapa motsvarande quizstrukturer i mapparna `assets/translations`. De kanoniska quizzen finns i `assets/translations/en`. Quizzen är uppdelade i flera grupper. Se till att numreringen stämmer överens med rätt quizavsnitt. Det finns totalt 40 quiz i kursplanen, och räkningen börjar på 0.

När du har redigerat översättningarna redigerar du filen index.js i översättningsmappen för att importera alla filer enligt konventionerna i `en`.

Redigera filen `index.js` i `assets/translations` för att importera de nya översatta filerna.

Redigera sedan rullgardinsmenyn i `App.vue` i den här appen för att lägga till ditt språk. Matcha den lokaliserade förkortningen med mappnamnet för ditt språk.

Redigera slutligen alla quizlänkar i de översatta lektionerna, om sådana finns, så att de inkluderar den här lokaliseringen som en frågeparameter: till exempel `?loc=fr`.



## Projektinställningar

Använd Node.js 22.13.0+ (22.x), 24+ (24.x) eller 26+ och npm.
Kör dessa kommandon från `quiz-app`:

```sh
npm ci
```

### Kompilerar och laddar om automatiskt under utveckling

```
npm run serve
```

### Kompilerar och minifierar för produktion

```
npm run build
```

### Lintar filer

```sh
npm run lint
```

Kör `npm run lint -- --fix` för automatiska korrigeringar.

### Kör regressionstester

```sh
npm test
npm audit
```

Testerna omfattar quiznavigering, språkvalsinställningar, återkoppling på svar och slutförande.

### Anpassa konfigurationen

Appen använder Vue 3, Vue Router 4, vue-i18n 11 och Vite. Se
[referensen för Vite-konfiguration](https://vite.dev/config/). Vue CLI och Babel behövs
inte längre. Quizdata finns kvar i `src/assets/translations`; den återges
som oformaterad text och kompileras inte som meddelandemallar för vue-i18n.

Den offentliga basadressen är som standard `/`. För distribution i en underkatalog kör du
`npm run build -- --base=/quizzes/` (eller `npm run serve -- --base=/quizzes/`
för lokal utveckling). Routerhistorik och webbadresser till resurser använder samma basadress.
Konfigurera värden så att den levererar `index.html` för historikrutter som `/quiz/0`;
vid distribution i en underkatalog ska även den återgången begränsas till underkatalogen.
Befintliga `public/routes.json` och favicon kopieras oförändrade till `dist`.
Distribuera `dist`, inte källmappen. De versionshanterade filerna `dist` genereras på nytt
med `npm run build`; bygg om efter ändringar av beroenden eller källkod.

`?loc=en`, `?loc=es` och den befintliga ofullständiga översättningen `?loc=fr` förblir
stödda. Okända eller upprepade språkinställningsparametrar återgår till engelska.
Länkarna till startsidan och quizzen bevarar den valda språkinställningen.

Tack till originalversionen av den här quizappen: https://github.com/arpan45/simple-quiz-vue

## Distribuera till Azure

Här följer en stegvis guide som hjälper dig att komma igång:

1. Skapa en avgrening av ett GitHub-arkiv
Se till att koden för din statiska webbapp finns i ditt GitHub-arkiv. Skapa en avgrening av det här arkivet.

2. Skapa en statisk Azure-webbapp
- Skapa ett [Azure-konto](http://azure.microsoft.com)
- Gå till [Azure-portalen](https://portal.azure.com) 
- Klicka på ”Skapa en resurs” och sök efter ”Statisk webbapp”.
- Klicka på ”Skapa”.

3. Konfigurera den statiska webbappen
- Grunder: Prenumeration: Välj din Azure-prenumeration.
- Resursgrupp: Skapa en ny resursgrupp eller använd en befintlig.
- Namn: Ange ett namn för din statiska webbapp.
- Region: Välj den region som ligger närmast dina användare.

- #### Distributionsinformation:
- Källa: Välj ”GitHub”.
- GitHub-konto: Ge Azure behörighet att komma åt ditt GitHub-konto.
- Organisation: Välj din GitHub-organisation.
- Arkiv: Välj arkivet som innehåller din statiska webbapp.
- Gren: Välj grenen som du vill distribuera från.

- #### Bygginformation:
- Förinställningar för bygge: Välj det ramverk som appen är byggd med (t.ex. React, Angular, Vue osv.).
- Appplats: Ange mappen som innehåller appkoden (t.ex. / om den finns i roten).
- API-plats: Om du har ett API anger du dess plats (valfritt).
- Utdataplats: Ange mappen där byggutdata genereras (t.ex. build eller dist).

4. Granska och skapa
Granska inställningarna och klicka på ”Skapa”. Azure konfigurerar de resurser som behövs och skapar ett GitHub Actions-arbetsflöde i ditt arkiv.

5. GitHub Actions-arbetsflöde
Azure skapar automatiskt en GitHub Actions-arbetsflödesfil i ditt arkiv (.github/workflows/azure-static-web-apps-<name>.yml). Det här arbetsflödet hanterar bygge och distribution.

6. Övervaka distributionen
Gå till fliken ”Actions” i ditt GitHub-arkiv.
Du bör se ett arbetsflöde som körs. Arbetsflödet bygger och distribuerar din statiska webbapp till Azure.
När arbetsflödet har slutförts är appen tillgänglig på den angivna Azure-webbadressen.

### Exempel på arbetsflödesfil

Här är ett exempel på hur GitHub Actions-arbetsflödesfilen kan se ut:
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

### Ytterligare resurser
- [Dokumentation om Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentation om GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->