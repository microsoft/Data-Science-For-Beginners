# Quizer

Disse quizene er quizene før og etter forelesningene i læreplanen for datavitenskap på https://aka.ms/datascience-beginners

## Legge til et oversatt quizsett

Legg til en oversettelse av quizen ved å opprette tilsvarende quizstrukturer i `src/assets/translations` mappene. De kanoniske quizene ligger i `src/assets/translations/en`. Quizene er delt inn i flere grupper. Sørg for at nummereringen samsvarer med riktig quizdel. Det er totalt 40 quizer i dette pensumet, og tellingen starter på 0.

Når du har redigert oversettelsene, redigerer du index.js-filen i oversettelsesmappen for å importere alle filene i henhold til konvensjonene i `en`.

Rediger `index.js` filen i `src/assets/translations` for å importere de nye oversatte filene.

Deretter redigerer du rullegardinmenyen i `App.vue` i denne appen for å legge til språket ditt. Bruk samme lokaliserte forkortelse som mappenavnet for språket ditt.

Til slutt redigerer du alle quizlenkene i de oversatte leksjonene, hvis de finnes, slik at de inkluderer denne lokaliseringen som en spørringsparameter, for eksempel: `?loc=fr`.



## Prosjektoppsett

Bruk Node.js 22.22.2+ (22.x), 24.15.0+ (24.x), eller 26+ og npm.
De delte leveringskontrollene ble kjørt med Node.js 22.24.0.
Kjør disse kommandoene fra `quiz-app`:

```sh
npm ci
```

### Kompilerer og laster inn på nytt ved utvikling

```sh
npm run serve
```

Åpne adressen som Vite skriver ut, vanligvis `http://localhost:5173`.

### Kompilerer og minimerer for produksjon

```sh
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

Tester bekrefter alle 40 engelske quiz-ID-er og svarnøkler, samt hvordan hvert spørsmål håndterer
feil svar/nye forsøk/og fullføring, gjenoppretting etter ugyldig ID, språkvalg,
Spørsmålene går videre i henhold til dataene for hver quiz, ikke et hardkodet antall spørsmål.
Svarknappene skjules når quizen er fullført.

### Tilpass konfigurasjonen

Appen bruker Vue 3, Vue Router 4, vue-i18n 11 og Vite. Se
[referansen for Vite-konfigurasjon](https://vite.dev/config/). Vue CLI og Babel er
ikke lenger nødvendig. Quizdataene ligger fortsatt i `src/assets/translations`; de vises
som ren tekst og kompileres ikke som vue-i18n-meldingsmaler.

Standardverdien for offentlig base er `/`.
`npm run build -- --base=/quizzes/` (eller `npm run serve -- --base=/quizzes/`
for lokal utvikling). Historikken for ruteren og URL-ene for ressurser bruker samme base.
Konfigurer verten til å levere `index.html` for historikkruter som `/quiz/0`;
Ved utrulling til en underbane må du også avgrense denne reservevisningen til underbanen.
`public/staticwebapp.config.json` gir rotutrullingens Azure Static
Web Apps-reservevisning for historikk; ressurser utelates, slik at manglende filer gir 404.
Ved utrulling til en underbane endrer du vertens reservevisning til `/quizzes/index.html`.
Den foreldede `routes.json` konfigurasjonen brukes ikke.
Distribuer `dist`, ikke kildemappen. De versjonssporte `dist` filene genereres på nytt
med `npm run build`; bygg på nytt etter endringer i avhengigheter eller kildekode.

`?loc=en`, `?loc=es`, og den eksisterende delvise `?loc=fr` oversettelsen fortsatt er
støttet. Ukjente eller gjentatte språkparametere faller tilbake til engelsk.
Startside- og quizlenker bevarer det valgte språket.
Ugyldige quiz-ID-er viser en gjenopprettingslenke i stedet for et tomt quizkort.

Fra roten av repositoriet, `npm run test:browser` bygger isolerte produksjons
kopier for `/` og `/quizzes/`, tester direkte innlasting og omlasting i Chromium, og
kontrollerer Docsify-sidepanelet og lokale bilder. Den fjerner byggekopiene sine og
stopper den lokale serveren sin selv ved feil; den erstatter aldri sporede `dist` filer.
Docsify-delen krever tilgang til de fastlåste CDN-ressursene i `index.html`.

Takk: Takk til den opprinnelige versjonen av denne quizappen: https://github.com/arpan45/simple-quiz-vue

## Distribusjon til Azure

Azure-distribusjon er valgfritt; pensumet og lokale quizer krever ikke en
betalt skyressurs. Gå først gjennom den valgte planen, tillatelsene og kostnadene.

Følg den gjeldende [hurtigstarten for Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
for å koble til et repositorium du kontrollerer. Bruk disse byggeinnstillingene for denne appen:

| Innstilling | Verdi |
| --- | --- |
| App-plassering | `quiz-app` |
| API-plassering | La stå tomt; denne quizappen har ikke noe API |
| Utdata-plassering | `dist` |
| Byggekommando | `npm run build` |

Gjennomgå arbeidsflyten som er generert for distribusjonen din, i stedet for å kopiere en gammel
arbeidsflytmal. Oppbevar påloggingsinformasjonen for distribusjonen i GitHub Actions-hemmeligheter, aldri
i kildefiler eller notatbokutdata. Bruk den støttede Node.js-versjonen som er beskrevet
ovenfor, og installer avhengighetene med `npm ci`.

Bygget kopierer `public/staticwebapp.config.json` til `dist`. Se gjeldende
[konfigurasjonsreferanse](https://learn.microsoft.com/azure/static-web-apps/configuration)
for navigasjonsfallback og distribusjon i underbaner. Etter distribusjonen åpner du og
laster inn en direkte quiz-URL på nytt, for eksempel `/quiz/0?loc=en`; bekreft at manglende ressurs-URL-er
returnerer 404 i stedet for HTML-inngangspunktet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->