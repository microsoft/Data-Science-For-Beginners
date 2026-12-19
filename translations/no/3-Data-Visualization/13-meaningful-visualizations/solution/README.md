# Dangerous Liaisons-prosjekt for datavisualisering

Bruk en Node.js-versjon som støttes av profilen for hele repositoriet i [INSTALLATION.md](../../../INSTALLATION.md), som også oppfyller appens krav til kjøremiljø. npm følger med Node.js. Kjør følgende kommandoer fra denne `solution` katalogen.

## Prosjektoppsett

```shell
npm ci
```

### Kompilerer og laster inn på nytt under utvikling

```shell
npm run serve
```

### Kompilerer og minifiserer for produksjon

```shell
npm run build
```

### Kontrollerer koden med ESLint

```shell
npm run lint
```

### Tilpass konfigurasjonen

Se [referansen for Vite-konfigurasjon](https://vite.dev/config/).
Utviklingsserveren lytter bare på localhost. Produksjonsfiler skrives til `dist`.
Vues kompatibilitetsbygging sørger for at komponenten `vue-d3-network` i leksjonen fungerer
uten å beholde den utdaterte avhengighetskjeden til Vue CLI.

### Valider grafen

Kjør `npm test` her for identitetskontroller på begge datasettene (176 bokstaver og 15 tegn, inkludert bokstav 1) og avvisning av ukjente navn. Startprosjektets `createLinks()` forblir en øvelse. D3-adapteren kopierer noder og lenker til en ikke-reaktiv simuleringstilstand, slik at D3s koordinatoppdateringer ikke gjentatte ganger utløser Vues inndataovervåkere; tick-tilbakeringingen oppdaterer den gjengitte grafen, og avmontering stopper simuleringen.

For nettleserkontroller klargjør du Playwright Chromium ved hjelp av den godkjente prosessen for nettleserinstallasjon. Du kan peke `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` mot en eksisterende Chromium-kjørbar fil i stedet for å laste ned en. Fra rotkatalogen i repositoriet bygger du begge appene utenfor kildeutdatakatalogene, og kjører deretter:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Testen starter en server som bare lytter på loopback, blokkerer eksterne nettleserforespørsler og kontrollerer noder/lenker, animasjon, endring av størrelse og nedstenging, og lagrer skjermbilder under `3-Data-Visualization/artifacts`, og lukker nettleseren og serveren. Installer avhengigheter i begge appkatalogene før bygging; Playwright er bare en utviklingsavhengighet for løsningen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->