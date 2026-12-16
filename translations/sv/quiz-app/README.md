# Quiz

Dessa quiz är quiz före och efter föreläsningarna i datavetenskapskursplanen på https://aka.ms/datascience-beginners

## Lägga till en översatt quizuppsättning

Lägg till en översättning av frågesporten genom att skapa motsvarande frågestrukturer i `src/assets/translations` mapparna. De ursprungliga frågesporterna finns i `src/assets/translations/en`. Frågesporterna är indelade i flera grupper. Se till att numreringen stämmer överens med rätt frågesportsavsnitt. Det finns totalt 40 frågesporter i den här läroplanen, och räkningen börjar på 0.

När du har redigerat översättningarna redigerar du filen index.js i översättningsmappen för att importera alla filer enligt konventionerna i `en`.

Redigera `index.js` filen i `src/assets/translations` för att importera de nya översatta filerna.

Redigera sedan rullgardinsmenyn i `App.vue` i den här appen för att lägga till ditt språk. Matcha den lokaliserade förkortningen med mappnamnet för ditt språk.

Redigera slutligen alla quizlänkar i de översatta lektionerna, om sådana finns, så att de inkluderar den här lokaliseringen som en frågeparameter: till exempel `?loc=fr`.



## Projektinställningar

Använd Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), eller 26+ och npm.
De gemensamma leveranskontrollerna kördes med Node.js 22.24.0.
Kör dessa kommandon från `quiz-app`:

```sh
npm ci
```

### Kompilerar och laddar om automatiskt under utveckling

```sh
npm run serve
```

Öppna adressen som Vite skriver ut, vanligtvis `http://localhost:5173`.

### Kompilerar och minifierar för produktion

```sh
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

Testerna verifierar alla 40 engelska fråge-ID:n och facit samt varje frågas
fel svar/omförsök/slutförandebeteende, återhämtning från ogiltiga ID:n, språkval,
Frågorna går vidare enligt varje frågesports data, inte enligt ett hårdkodat antal frågor.
När frågesporten slutförs döljs svarsknapparna.

### Anpassa konfigurationen

Appen använder Vue 3, Vue Router 4, vue-i18n 11 och Vite. Se
[referensen för Vite-konfiguration](https://vite.dev/config/). Vue CLI och Babel behövs
inte längre. Quizdata finns kvar i `src/assets/translations`; den återges
som oformaterad text och kompileras inte som meddelandemallar för vue-i18n.

Standardvärdet för publiceringsbasen är `/`. För en distribution i en underkatalog kör du
`npm run build -- --base=/quizzes/` (eller `npm run serve -- --base=/quizzes/`
för lokal utveckling). Routerhistoriken och tillgångs-URL:erna använder samma bas.
Konfigurera värden så att den serverar `index.html` för historikrutter som `/quiz/0`;
Vid en distribution i en underkatalog ska även den reservregeln begränsas till underkatalogen.
`public/staticwebapp.config.json` tillhandahåller reservregeln för historikrutter i Azure Static
Web Apps för rotdistributionen; tillgångar undantas så att saknade filer returnerar 404.
Vid en distribution i en underkatalog ändrar du värdens reservregel till `/quizzes/index.html`.
Den föråldrade `routes.json` konfigurationen används inte.
Distribuera `dist`, inte källmappen. De spårade `dist` filerna återskapas
med `npm run build`; bygg om efter ändringar i beroenden eller källkod.

`?loc=en`, `?loc=es`, och den befintliga partiella `?loc=fr` översättningen
stöds fortfarande. Okända eller upprepade språkparametrar faller tillbaka på engelska.
Hem- och quizlänkarna behåller det valda språket.
Ogiltiga quiz-ID:n visar en länk för att komma vidare i stället för ett tomt quizkort.

Från kodförrådets rot, `npm run test:browser` bygger isolerade produktions
kopior för `/` och `/quizzes/`, testar direkta inläsningar och omladdningar i Chromium, och
kontrollerar Docsify-sidofältet och lokala bilder. Det tar bort sina byggkopior och
stoppar sin lokala server även vid fel; det ersätter aldrig versionshanterade `dist` filer.
Docsify-delen kräver åtkomst till de versionslåsta CDN-resurserna i `index.html`.

Tack till originalversionen av den här quizappen: https://github.com/arpan45/simple-quiz-vue

## Distribuera till Azure

Azure-distribution är valfri; kursplanen och lokala quiz behöver inte en
betald molnresurs. Granska den valda planen, behörigheterna och kostnaderna först.

Följ den aktuella [snabbstarten för Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
för att ansluta en lagringsplats som du har kontroll över. Använd följande bygginställningar för den här appen:

| Inställning | Värde |
| --- | --- |
| Appens plats | `quiz-app` |
| API-plats | Lämna tomt; den här frågesportsappen har inget API |
| Utdata-plats | `dist` |
| Byggkommando | `npm run build` |

Granska arbetsflödet som skapats för din driftsättning i stället för att kopiera en gammal
arbetsflödesmall. Förvara autentiseringsuppgifter för driftsättningen i GitHub Actions-hemligheter, aldrig
i källfiler eller notebook-utdata. Använd den Node.js-version som stöds och beskrivs
ovan och installera beroenden med `npm ci`.

Bygget kopierar `public/staticwebapp.config.json` till `dist`. Se den aktuella
[konfigurationsreferensen](https://learn.microsoft.com/azure/static-web-apps/configuration)
för reservlösning vid navigering och driftsättning under en underkatalog. Efter driftsättningen öppnar du och
läser in en direkt URL till ett quiz på nytt, till exempel `/quiz/0?loc=en`; bekräfta att URL:er till saknade resurser
returnerar 404 i stället för HTML-ingångspunkten.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->