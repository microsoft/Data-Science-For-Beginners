# Kwizi

Na kwizi wey dem dey do before and afta lecture for data science curriculum wey dey https://aka.ms/datascience-beginners
## How to add translated quiz set

Add translation for quiz by creating matching quiz structures for inside di `assets/translations` folders. Di canonical kwizi dey for `assets/translations/en`. Dem divide di kwizi into some groups. Make sure say di numbering match di correct quiz section. Dis curriculum get 40 kwizi altogether, and di counting start from 0.

Afta you don edit di translations, edit di index.js file for di translation folder to import all di files according to di conventions for `en`.

Edit di `index.js` file for `assets/translations` to import di new translated files.

Den, edit di dropdown for `App.vue` for dis app to add your language. Make di localized abbreviation match di folder name for your language.

Finally, edit all di quiz links for di translated lessons, if dem dey, make dem include dis localization as query parameter: for example, `?loc=fr`.



## Project setup

Use Node.js 22.13.0+ (22.x), 24+ (24.x), or 26+ and npm.
Run dese commands from `quiz-app`:

```sh
npm ci
```

### Compile and hot-reload am for development

```
npm run serve
```

### Compile and minify am for production

```
npm run build
```

### Check files for lint errors

```sh
npm run lint
```

To fix errors automatically, run `npm run lint -- --fix`.

### Run regression tests

```sh
npm test
npm audit
```

Tests dey check quiz routing, locale selection, answer feedback, and completion.

### Customize configuration

Di app dey use Vue 3, Vue Router 4, vue-i18n 11, and Vite. See di
[Vite configuration reference](https://vite.dev/config/). Vue CLI and Babel no
need again. Quiz data still dey for `src/assets/translations`; dem dey show
as plain text, no be say dem compile am as vue-i18n message templates.

Di default public base na `/`. For deployment to subpath, run
`npm run build -- --base=/quizzes/` (or `npm run serve -- --base=/quizzes/`
for local development). Router history and asset URLs dey use dat same base.
Set up di host to serve `index.html` for history routes like `/quiz/0`;
for deployment to subpath, make dat fallback cover di subpath too.
Di existing `public/routes.json` and favicon dey copy go `dist` without change.
Deploy `dist`, no be di source folder. Dem dey regenerate di tracked `dist` files
with `npm run build`; build am again afta dependency or source changes.

Dem still dey support `?loc=en`, `?loc=es`, and di existing partial `?loc=fr` translation
. If locale parameters no sabi or dem repeat, dem go use English.
Home and quiz links dey keep di locale wey you select.

Credits: Tank you to di original version of dis quiz app: https://github.com/arpan45/simple-quiz-vue

## How to deploy am to Azure

Na step-by-step guide be dis to help you start:

1. Fork di a GitHub Repository
Make sure say your static web app code dey for your GitHub repository. Fork dis repository.

2. Create Azure Static Web App
- Create [Azure account](http://azure.microsoft.com)
- Go to di [Azure portal](https://portal.azure.com) 
- Click “Create a resource” and search for “Static Web App”.
- Click “Create”.

3. Set up di Static Web App
- Basics: Subscription: Select your Azure subscription.
- Resource Group: Create new resource group or use one wey dey already.
- Name: Give your static web app name.
- Region: Choose di region wey dey near your users pass.

- #### Deployment Details:
- Source: Select “GitHub”.
- GitHub Account: Authorize Azure make e fit access your GitHub account.
- Organization: Select your GitHub organization.
- Repository: Choose di repository wey get your static web app.
- Branch: Select di branch wey you wan deploy from.

- #### Build Details:
- Build Presets: Choose di framework wey you build your app with (e.g., React, Angular, Vue, etc.).
- App Location: Show di folder wey get your app code (e.g., / if e dey for root).
- API Location: If you get API, show where e dey (optional).
- Output Location: Show di folder wey get di build output (e.g., build or dist).

4. Check am and Create
Check your settings and click “Create”. Azure go set up di resources wey you need and create GitHub Actions workflow for your repository.

5. GitHub Actions Workflow
Azure go automatically create GitHub Actions workflow file for your repository (.github/workflows/azure-static-web-apps-<name>.yml). Dis workflow go handle di build and deployment process.

6. Monitor di Deployment
Go to di “Actions” tab for your GitHub repository.
You suppose see workflow wey dey run. Dis workflow go build and deploy your static web app to Azure.
Once di workflow don finish, your app go dey live for di Azure URL wey dem provide.

### Example Workflow File

Dis na example of how di GitHub Actions workflow file fit look:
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

### Extra Resources
- [Azure Static Web Apps Documentation](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions Documentation](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->