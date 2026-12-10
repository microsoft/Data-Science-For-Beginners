# Maswali ya jaribio

Maswali haya ya jaribio ni yale ya kabla na baada ya mihadhara kwa mtaala wa sayansi ya data katika https://aka.ms/datascience-beginners
## Kuongeza seti ya maswali ya jaribio yaliyotafsiriwa

Ongeza tafsiri ya maswali ya jaribio kwa kuunda miundo inayolingana ya maswali ya jaribio katika folda za `assets/translations`. Maswali asilia ya jaribio yako katika `assets/translations/en`. Maswali ya jaribio yamegawanywa katika vikundi kadhaa. Hakikisha nambari zinaendana na sehemu sahihi ya maswali ya jaribio. Kuna maswali 40 ya jaribio katika jumla ya mtaala huu, na hesabu inaanza kutoka 0.

Baada ya kuhariri tafsiri, hariri faili ya index.js katika folda ya tafsiri ili kuingiza faili zote kwa kufuata kanuni katika `en`.

Hariri faili ya `index.js` katika `assets/translations` ili kuingiza faili mpya zilizotafsiriwa.

Kisha, hariri menyu kunjuzi katika `App.vue` ya programu hii ili kuongeza lugha yako. Linganisha kifupisho kilichojanibishwa na jina la folda ya lugha yako.

Mwishowe, hariri viungo vyote vya maswali ya jaribio katika masomo yaliyotafsiriwa, ikiwa vipo, ili kujumuisha ujanibishaji huu kama kigezo cha swali: `?loc=fr` kwa mfano.



## Usanidi wa mradi

Tumia Node.js 22.13.0+ (22.x), 24+ (24.x), au 26+ na npm.
Tekeleza amri hizi kutoka `quiz-app`:

```sh
npm ci
```

### Hukompile na kupakia upya moja kwa moja kwa ajili ya uundaji

```
npm run serve
```

### Hukompile na kupunguza ukubwa kwa ajili ya uzalishaji

```
npm run build
```

### Hukagua faili

```sh
npm run lint
```

Ili kufanya marekebisho kiotomatiki, endesha `npm run lint -- --fix`.

### Huendesha majaribio ya urejeshaji

```sh
npm test
npm audit
```

Majaribio huchunguza uelekezaji wa maswali ya jaribio, uteuzi wa eneo-lugha, mrejesho wa majibu, na ukamilishaji.

### Geuza usanidi upendavyo

Programu hutumia Vue 3, Vue Router 4, vue-i18n 11, na Vite. Angalia
[marejeleo ya usanidi wa Vite](https://vite.dev/config/). Vue CLI na Babel
hazihitajiki tena. Data ya maswali ya jaribio bado iko katika `src/assets/translations`; huwasilishwa
kama maandishi ya kawaida, haikompiliwi kama violezo vya ujumbe vya vue-i18n.

Msingi wa umma chaguo-msingi ni `/`. Kwa uwekaji kwenye njia ndogo, endesha
`npm run build -- --base=/quizzes/` (au `npm run serve -- --base=/quizzes/`
kwa ajili ya uundaji wa ndani). Historia ya kipanga njia na URL za vipengee hutumia msingi huo huo.
Sanidi seva pangishi ili itoe `index.html` kwa njia za historia kama vile `/quiz/0`;
kwa uwekaji kwenye njia ndogo, weka mbadala huo kwenye upeo wa njia ndogo pia.
`public/routes.json` iliyopo na favicon zinanakiliwa bila mabadiliko hadi `dist`.
Weka `dist`, si folda ya chanzo. Faili za `dist` zinazofuatiliwa hutengenezwa upya
kwa `npm run build`; jenga upya baada ya mabadiliko ya vitegemezi au chanzo.

`?loc=en`, `?loc=es`, na tafsiri iliyopo ya sehemu ya `?loc=fr` zinaendelea
kutumika. Vigezo vya eneo-lugha visivyojulikana au vinavyojirudia hurejelea Kiingereza.
Viungo vya ukurasa wa mwanzo na maswali ya jaribio huhifadhi eneo-lugha lililochaguliwa.

Shukrani: Asante kwa toleo asilia la programu hii ya maswali ya jaribio: https://github.com/arpan45/simple-quiz-vue

## Kuweka kwenye Azure

Huu hapa mwongozo wa hatua kwa hatua wa kukusaidia kuanza:

1. Nakili hazina ya GitHub
Hakikisha msimbo wa programu yako tuli ya wavuti uko kwenye hazina yako ya GitHub. Nakili hazina hii.

2. Unda Azure Static Web App
- Unda [akaunti ya Azure](http://azure.microsoft.com)
- Nenda kwenye [Azure portal](https://portal.azure.com) 
- Bofya “Create a resource” na utafute “Static Web App”.
- Bofya “Create”.

3. Sanidi Static Web App
- Misingi: Usajili: Chagua usajili wako wa Azure.
- Kikundi cha Rasilimali: Unda kikundi kipya cha rasilimali au tumia kilichopo.
- Jina: Toa jina la programu yako tuli ya wavuti.
- Eneo: Chagua eneo lililo karibu zaidi na watumiaji wako.

- #### Maelezo ya Uwekaji:
- Chanzo: Chagua “GitHub”.
- Akaunti ya GitHub: Iidhinishe Azure kufikia akaunti yako ya GitHub.
- Shirika: Chagua shirika lako la GitHub.
- Hazina: Chagua hazina iliyo na programu yako tuli ya wavuti.
- Tawi: Chagua tawi unalotaka kuweka kutoka kwalo.

- #### Maelezo ya Ujenzi:
- Mipangilio ya Awali ya Ujenzi: Chagua mfumo ambao programu yako imejengwa nao (k.m., React, Angular, Vue, n.k.).
- Eneo la Programu: Bainisha folda iliyo na msimbo wa programu yako (k.m., / ikiwa iko kwenye mzizi).
- Eneo la API: Ikiwa una API, bainisha ilipo (si lazima).
- Eneo la Matokeo: Bainisha folda ambamo matokeo ya ujenzi yanatengenezwa (k.m., build au dist).

4. Kagua na Unda
Kagua mipangilio yako na ubofye “Create”. Azure itaweka rasilimali zinazohitajika na kuunda mtiririko wa kazi wa GitHub Actions katika hazina yako.

5. Mtiririko wa Kazi wa GitHub Actions
Azure itaunda kiotomatiki faili ya mtiririko wa kazi wa GitHub Actions katika hazina yako (.github/workflows/azure-static-web-apps-<name>.yml). Mtiririko huu wa kazi utashughulikia mchakato wa ujenzi na uwekaji.

6. Fuatilia Uwekaji
Nenda kwenye kichupo cha “Actions” katika hazina yako ya GitHub.
Unapaswa kuona mtiririko wa kazi ukiendelea. Mtiririko huu wa kazi utajenga na kuweka programu yako tuli ya wavuti kwenye Azure.
Mtiririko wa kazi utakapokamilika, programu yako itapatikana kwenye URL ya Azure uliyopewa.

### Mfano wa Faili ya Mtiririko wa Kazi

Huu hapa mfano wa jinsi faili ya mtiririko wa kazi wa GitHub Actions inavyoweza kuonekana:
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

### Nyenzo Zaidi
- [Nyaraka za Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Nyaraka za GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->