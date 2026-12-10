# Mga Pagsusulit

Ang mga pagsusulit na ito ang mga pagsusulit bago at pagkatapos ng lecture para sa kurikulum sa data science sa https://aka.ms/datascience-beginners
## Pagdaragdag ng isinaling hanay ng mga pagsusulit

Magdagdag ng salin ng mga pagsusulit sa pamamagitan ng paggawa ng magkakatugmang istruktura ng pagsusulit sa mga `assets/translations` folder. Nasa `assets/translations/en`ang mga orihinal na pagsusulit. Hinati ang mga pagsusulit sa ilang pangkat. Tiyaking itugma ang pagnunumero sa tamang seksyon ng pagsusulit. May 40 pagsusulit sa kabuuan sa kurikulum na ito, at nagsisimula sa 0 ang bilang.

Pagkatapos i-edit ang mga salin, i-edit ang index.js file sa folder ng salin upang i-import ang lahat ng file ayon sa mga kumbensyon sa `en`.

I-edit ang `index.js` file sa `assets/translations` upang i-import ang mga bagong isinaling file.

Pagkatapos, i-edit ang dropdown sa `App.vue` sa app na ito upang idagdag ang wika mo. Itugma ang pinaikling pangalan ng wika sa pangalan ng folder para sa wikang iyon.

Panghuli, i-edit ang lahat ng link ng pagsusulit sa mga isinaling aralin, kung mayroon, upang maisama ang lokalisasyong ito bilang parameter ng query: `?loc=fr` halimbawa.



## Pagse-set up ng proyekto

Gumamit ng Node.js 22.13.0+ (22.x), 24+ (24.x), o 26+ at npm.
Patakbuhin ang mga command na ito mula sa `quiz-app`:

```sh
npm ci
```

### Kinokompila at awtomatikong nire-reload para sa development

```
npm run serve
```

### Kinokompila at pinapaliit para sa production

```
npm run build
```

### Sinusuri ang mga file

```sh
npm run lint
```

Para awtomatikong ayusin ang mga ito, patakbuhin ang `npm run lint -- --fix`.

### Nagpapatakbo ng mga regression test

```sh
npm test
npm audit
```

Saklaw ng mga test ang pagruruta ng pagsusulit, pagpili ng lokalidad, feedback sa mga sagot, at pagkumpleto.

### I-customize ang configuration

Gumagamit ang app ng Vue 3, Vue Router 4, vue-i18n 11, at Vite. Tingnan ang
[sanggunian sa configuration ng Vite](https://vite.dev/config/). Hindi na kailangan ang Vue CLI at Babel
. Nananatili ang data ng pagsusulit sa `src/assets/translations`; ipinapakita ito
bilang plain text, at hindi kinokompila bilang mga template ng mensahe ng vue-i18n.

Ang default na pampublikong base ay `/`. Para sa deployment sa isang subpath, patakbuhin ang
`npm run build -- --base=/quizzes/` (o `npm run serve -- --base=/quizzes/`
para sa lokal na development). Ginagamit ng kasaysayan ng router at mga URL ng asset ang kaparehong base.
I-configure ang host upang maghatid ng `index.html` para sa mga route ng kasaysayan gaya ng `/quiz/0`;
para sa deployment sa isang subpath, limitahan din sa subpath na iyon ang fallback na ito.
Ang kasalukuyang `public/routes.json` at favicon ay kinokopya nang `dist` hindi binabago.
I-deploy `dist`, hindi ang source folder. Muling ginagawa ang mga sinusubaybayang `dist` file
gamit ang `npm run build`; buuing muli pagkatapos ng mga pagbabago sa dependency o source.

`?loc=en`, `?loc=es`, at nananatiling `?loc=fr` sinusuportahan ang kasalukuyang bahagyang salin.
Kapag hindi alam o nauulit ang mga parameter ng lokalidad, babalik sa English.
Pinananatili ng mga link sa Home at pagsusulit ang napiling lokalidad.

Mga Pasasalamat: Salamat sa orihinal na bersyon ng app ng pagsusulit na ito: https://github.com/arpan45/simple-quiz-vue

## Pag-deploy sa Azure

Narito ang sunod-sunod na gabay para makapagsimula:

1. I-fork ang isang GitHub repository
Tiyaking nasa GitHub repository mo ang code ng static web app mo. I-fork ang repository na ito.

2. Gumawa ng Azure Static Web App
- Gumawa at [Azure account](http://azure.microsoft.com)
- Pumunta sa [Azure portal](https://portal.azure.com) 
- I-click ang “Create a resource” at hanapin ang “Static Web App”.
- I-click ang “Create”.

3. I-configure ang Static Web App
- Mga pangunahing kaalaman: Subscription: Piliin ang Azure subscription mo.
- Resource Group: Gumawa ng bagong resource group o gumamit ng dati nang grupo.
- Pangalan: Magbigay ng pangalan para sa static web app mo.
- Rehiyon: Piliin ang rehiyong pinakamalapit sa mga user mo.

- #### Mga detalye ng deployment:
- Source: Piliin ang “GitHub”.
- GitHub Account: Pahintulutan ang Azure na i-access ang GitHub account mo.
- Organization: Piliin ang GitHub organization mo.
- Repository: Piliin ang repository na naglalaman ng static web app mo.
- Branch: Piliin ang branch kung saan mo gustong mag-deploy.

- #### Mga detalye ng build:
- Mga Build Preset: Piliin ang framework na ginamit sa paggawa ng app mo (hal., React, Angular, Vue, atbp.).
- Lokasyon ng app: Tukuyin ang folder na naglalaman ng code ng app mo (hal., / kung nasa root ito).
- Lokasyon ng API: Kung mayroon kang API, tukuyin ang lokasyon nito (opsyonal).
- Lokasyon ng output: Tukuyin ang folder kung saan nalilikha ang output ng build (hal., build o dist).

4. Suriin at gawin
Suriin ang mga setting mo at i-click ang “Create”. Ihahanda ng Azure ang mga kinakailangang resource at gagawa ng workflow ng GitHub Actions sa repository mo.

5. Workflow ng GitHub Actions
Awtomatikong gagawa ang Azure ng workflow file ng GitHub Actions sa repository mo (.github/workflows/azure-static-web-apps-<name>.yml). Pangangasiwaan ng workflow na ito ang proseso ng build at deployment.

6. Subaybayan ang deployment
Pumunta sa tab na “Actions” sa GitHub repository mo.
Dapat ay may workflow na tumatakbo. Bubuuin at ide-deploy ng workflow na ito ang static web app mo sa Azure.
Kapag nakumpleto na ang workflow, magiging live na ang app mo sa ibinigay na Azure URL.

### Halimbawang workflow file

Narito ang halimbawa ng maaaring hitsura ng workflow file ng GitHub Actions:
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

### Mga karagdagang mapagkukunan
- [Dokumentasyon ng Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentasyon ng GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->