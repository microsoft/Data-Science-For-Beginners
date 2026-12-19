# Quizzer

Disse quizzer er quizzerne før og efter forelæsningerne i datalogipensummet på https://aka.ms/datascience-beginners

## Tilføjelse af et oversat quizsæt

Tilføj en quizoversættelse ved at oprette tilsvarende quizstrukturer i `src/assets/translations` mapperne. De kanoniske quizzer findes i `src/assets/translations/en`. Quizzerne er opdelt i flere grupper. Sørg for, at nummereringen passer til den korrekte quizsektion. Der er i alt 40 quizzer i dette undervisningsmateriale, og optællingen starter ved 0.

Når du har redigeret oversættelserne, skal du redigere filen index.js i oversættelsesmappen, så den importerer alle filerne i overensstemmelse med konventionerne i `en`.

Rediger `index.js` filen i `src/assets/translations` for at importere de nye oversatte filer.

Rediger derefter rullemenuen i `App.vue` i denne app for at tilføje dit sprog. Sørg for, at den lokaliserede forkortelse stemmer overens med mappenavnet for dit sprog.

Til sidst skal du redigere alle quizlinks i de oversatte lektioner, hvis de findes, så de inkluderer denne lokalisering som en forespørgselsparameter: for eksempel `?loc=fr`.



## Projektopsætning

Brug Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), eller 26+ og npm.
De fælles leveringskontroller blev kørt med Node.js 22.24.0.
Kør disse kommandoer fra `quiz-app`:

```sh
npm ci
```

### Kompilerer og genindlæser automatisk under udvikling

```sh
npm run serve
```

Åbn den adresse, som Vite normalt udskriver `http://localhost:5173`.

### Kompilerer og minificerer til produktion

```sh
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

Testene validerer alle 40 engelske quiz-id'er og svarnøgler samt hvert spørgsmåls håndtering af
forkerte svar/genforsøg/fuldførelsesadfærd, gendannelse efter ugyldigt ID, valg af lokalitet,
Spørgsmålene går videre i henhold til hver quiz'
data, ikke et hardkodet antal spørgsmål. Ved fuldførelse skjules svarknapperne.

### Tilpas konfigurationen

Appen bruger Vue 3, Vue Router 4, vue-i18n 11 og Vite. Se
[referencen til Vite-konfiguration](https://vite.dev/config/). Vue CLI og Babel er
ikke længere nødvendige. Quizdataene forbliver i `src/assets/translations`; de gengives
som almindelig tekst og kompileres ikke som vue-i18n-meddelelsesskabeloner.

Standardbasen for offentlig adgang er `/`. Ved udrulning under en undermappe skal du køre
`npm run build -- --base=/quizzes/` (eller `npm run serve -- --base=/quizzes/`
til lokal udvikling). Routerhistorikken og aktivernes URL-adresser bruger den samme base.
Konfigurer værten til at servere `index.html` for historikruter såsom `/quiz/0`;
Ved udrulning under en undermappe skal dette fallback også begrænses til undermappen.
`public/staticwebapp.config.json` leverer rodudrulningens Azure Static
Web Apps-historikfallback; ressourcefiler er udeladt, så manglende filer returnerer 404.
Ved udrulning under en undermappe skal du ændre værtens fallback til `/quizzes/index.html`.
Den forældede `routes.json` konfiguration bruges ikke.
Udrul `dist`, ikke kildemappen. De versionssporede `dist` filer genereres igen
med `npm run build`; genopbyg efter ændringer af afhængigheder eller kildekode.

`?loc=en`, `?loc=es`, og den eksisterende delvise `?loc=fr` oversættelse forbliver
understøttet. Ukendte eller gentagne sprogparametre falder tilbage til engelsk.
Hjem- og quizlinks bevarer det valgte sprog.
Ugyldige quiz-id'er viser et gendannelseslink i stedet for et tomt quizkort.

Fra lagerets rodmappe, `npm run test:browser` opretter isolerede produktions
kopier til `/` og `/quizzes/`, tester direkte indlæsninger og genindlæsninger i Chromium og
kontrollerer Docsify-sidepanelet og lokale billeder. Den fjerner sine byggede kopier og
stopper sin lokale server selv ved fejl; den erstatter aldrig versionsstyrede `dist` filer.
Docsify-delen kræver adgang til de fastlåste CDN-aktiver i `index.html`.

Tak til den oprindelige version af denne quizapp: https://github.com/arpan45/simple-quiz-vue

## Udrulning til Azure

Azure-implementering er valgfri; pensum og lokale quizzer kræver ikke en
betalt cloudressource. Gennemgå den valgte plan, tilladelser og omkostninger først.

Følg den aktuelle [hurtigstartvejledning til Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
for at forbinde et repository, du har kontrol over. Brug disse buildindstillinger til denne app:

| Indstilling | Værdi |
| --- | --- |
| Appens placering | `quiz-app` |
| API-placering | Lad feltet stå tomt; denne quizapp har ingen API |
| Outputplacering | `dist` |
| Buildkommando | `npm run build` |

Gennemgå det workflow, der er genereret til din udrulning, i stedet for at kopiere en gammel
workflowskabelon. Opbevar legitimationsoplysninger til udrulning i GitHub Actions-hemmeligheder, aldrig
i kildefiler eller notebook-output. Brug den understøttede Node.js-version, der er beskrevet
ovenfor, og installér afhængigheder med `npm ci`.

Buildprocessen kopierer `public/staticwebapp.config.json` til `dist`. Se den aktuelle
[konfigurationsreference](https://learn.microsoft.com/azure/static-web-apps/configuration)
for fallback-navigation og implementeringer på under-stier. Efter implementeringen skal du åbne og
genindlæse en direkte quiz-URL, f.eks. `/quiz/0?loc=en`; bekræft, at manglende asset-URL'er
returnerer 404 i stedet for HTML-indgangspunktet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->