# Viktoriinid

Need viktoriinid on andmeteaduse õppekava loengueelsed ja -järgsed viktoriinid, mis on mõeldud https://aka.ms/datascience-beginners
## Tõlgitud viktoriinikomplekti lisamine

Lisa viktoriini tõlge, luues kaustades `assets/translations` vastavad viktoriinistruktuurid. Algupärased viktoriinid asuvad kaustas `assets/translations/en`. Viktoriinid on jagatud mitmeks rühmaks. Jälgi, et numeratsioon vastaks õigele viktoriini jaotisele. Õppekavas on kokku 40 viktoriini ja loendamine algab nullist.

Pärast tõlgete muutmist muuda tõlkekaustas faili index.js, et importida kõik failid, järgides `en`.

Muuda faili `index.js` asukohas `assets/translations` , et importida uued tõlgitud failid.

Seejärel muuda selles rakenduses rippmenüüd `App.vue` , et lisada oma keel. Vii lokaliseeritud lühend vastavusse oma keele kausta nimega.

Lõpuks lisa tõlgitud õppetundides kõigile viktoriinilinkidele, kui neid leidub, päringuparameetrina selle lokaliseerimiskood: `?loc=fr` näiteks.



## Projekti seadistamine

Kasuta Node.js-i versiooni 22.13.0+ (22.x), 24+ (24.x), või versiooni 26+ ja npm-i.
Käivita need käsud asukohast `quiz-app`:

```sh
npm ci
```

### Kompileerib ja laeb arenduseks kuumalt uuesti

```
npm run serve
```

### Kompileerib ja minimeerib tootmiskeskkonna jaoks

```
npm run build
```

### Kontrollib failide lintimist

```sh
npm run lint
```

Automaatsete paranduste tegemiseks käivita `npm run lint -- --fix`.

### Käivitab regressioonitestid

```sh
npm test
npm audit
```

Testid hõlmavad viktoriinide suunamist, lokaadi valimist, vastuse tagasisidet ja lõpetamist.

### Kohanda konfiguratsiooni

Rakendus kasutab Vue 3, Vue Router 4, vue-i18n 11 ja Vite'i. Vaata
[Vite'i konfiguratsiooni juhendit](https://vite.dev/config/). Vue CLI-d ja Babelit
pole enam vaja. Viktoriiniandmed asuvad endiselt failis `src/assets/translations`; see kuvatakse
lihttekstina, mitte ei kompileerita vue-i18n-i sõnumimallidena.

Avalik vaikebaas on `/`. Alamtee juurutamiseks käivita
`npm run build -- --base=/quizzes/` (või `npm run serve -- --base=/quizzes/`
kohalikuks arenduseks). Ruuteri ajalugu ja varade URL-id kasutavad sama baasi.
Seadista host teenindama `index.html` ajaloo marsruutide (nt `/quiz/0`;
alamtee juurutamisel piira see varuvariant samuti alamteega.
Olemasolevad `public/routes.json` ja veebisaidi ikoon kopeeritakse asukohta `dist` muutmata.
Juuruta `dist`, mitte lähtekausta. Jälgitavad `dist` failid luuakse uuesti
käsuga `npm run build`; sõltuvuste või lähtekoodi muutmise järel loo uus järk.

`?loc=en`, `?loc=es`ning olemasolev osaline `?loc=fr` tõlge on endiselt
toetatud. Tundmatute või korduvate lokaadiparameetrite korral kasutatakse inglise keelt.
Avalehe- ja viktoriinilingid säilitavad valitud lokaadi.

Tänusõnad: täname selle viktoriinirakenduse algversiooni autoreid: https://github.com/arpan45/simple-quiz-vue

## Azure'i juurutamine

Siin on samm-sammuline juhend alustamiseks:

1. Tee GitHubi hoidlast fork
Veendu, et sinu staatilise veebirakenduse kood asub sinu GitHubi hoidlas. Tee sellest hoidlast fork.

2. Azure'i staatilise veebirakenduse loomine
- Loo ja [Azure'i konto](http://azure.microsoft.com)
- Ava [Azure'i portaal](https://portal.azure.com) 
- Klõpsa „Loo ressurss” ja otsi „Static Web App”.
- Klõpsa „Loo”.

3. Staatilise veebirakenduse seadistamine
- Põhiseaded: tellimus: vali oma Azure'i tellimus.
- Ressursirühm: loo uus ressursirühm või kasuta olemasolevat.
- Nimi: sisesta oma staatilise veebirakenduse nimi.
- Piirkond: vali kasutajatele lähim piirkond.

- #### Juurutuse üksikasjad:
- Allikas: vali „GitHub”.
- GitHubi konto: anna Azure'ile luba oma GitHubi kontole juurde pääseda.
- Organisatsioon: vali oma GitHubi organisatsioon.
- Hoidla: vali staatilist veebirakendust sisaldav hoidla.
- Haru: vali haru, kust soovid juurutada.

- #### Järgu üksikasjad:
- Järgu eelseadistused: vali raamistik, millega su rakendus on loodud (nt React, Angular, Vue jne.).
- Rakenduse asukoht: määra rakenduse koodi sisaldav kaust (nt / kui see asub juurkaustas).
- API asukoht: kui sul on API, määra selle asukoht (valikuline).
- Väljundi asukoht: määra kaust, kuhu järgu väljund luuakse (nt build või dist).

4. Vaata üle ja loo
Vaata seaded üle ja klõpsa „Loo”. Azure seadistab vajalikud ressursid ja loob sinu hoidlasse GitHub Actionsi töövoo.

5. GitHub Actionsi töövoog
Azure loob automaatselt sinu hoidlasse GitHub Actionsi töövoofaili (.github/workflows/azure-static-web-apps-<name>.yml). See töövoog haldab järgu loomist ja juurutamist.

6. Juurutuse jälgimine
Ava oma GitHubi hoidlas vahekaart „Actions”.
Seal peaks töötama töövoog. See töövoog loob sinu staatilisest veebirakendusest järgu ja juurutab selle Azure'i.
Kui töövoog on lõpetanud, on sinu rakendus antud Azure'i URL-il kättesaadav.

### Töövoofaili näide

Siin on näide sellest, milline GitHub Actionsi töövoofail võiks välja näha:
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

### Lisamaterjalid
- [Azure'i staatiliste veebirakenduste dokumentatsioon](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actionsi dokumentatsioon](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->