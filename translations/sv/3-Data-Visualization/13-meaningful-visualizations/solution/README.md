# Datavisualiseringsprojektet Farliga förbindelser

Använd en Node.js-version som stöds enligt den gemensamma profilen för hela kodförrådet i [INSTALLATION.md](../../../INSTALLATION.md), som också uppfyller appens krav på körmiljö. npm ingår i Node.js. Kör följande kommandon från den här `solution` katalogen.

## Projektkonfiguration

```shell
npm ci
```

### Kompilerar och laddar om automatiskt vid utveckling

```shell
npm run serve
```

### Kompilerar och minifierar för produktion

```shell
npm run build
```

### Kontrollerar kod med ESLint

```shell
npm run lint
```

### Anpassa konfigurationen

Se [referensen för Vite-konfiguration](https://vite.dev/config/).
Utvecklingsservern lyssnar endast på localhost. Produktionsfiler skrivs till `dist`.
Vues kompatibilitetsbygge gör att lektionens `vue-d3-network`-komponent fortsätter att fungera
utan att den föråldrade beroendekedjan från Vue CLI behöver behållas.

### Validera grafen

Kör `npm test` här för identitetskontroller av båda datamängderna (176 bokstäver och 15 tecken, inklusive bokstav 1) och avvisning av okända namn. Startkodens `createLinks()` återstår som en övning. D3-adaptern kopierar noder och länkar till ett icke-reaktivt simuleringstillstånd så att D3:s koordinatuppdateringar inte upprepade gånger utlöser Vues indatabevakare; dess tick-återanrop uppdaterar den renderade grafen och avmontering stoppar simuleringen.

För webbläsartester förbereder du Playwright Chromium med din godkända process för installation av webbläsare. Du kan peka `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` mot en befintlig Chromium-exekverbar fil i stället för att ladda ned en. Från repositoryts rot bygger du båda apparna utanför källkodens utdatakataloger och kör sedan:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Testet startar en server som endast är tillgänglig via loopback, blockerar externa webbläsarförfrågningar och kontrollerar nodernas/länkar, animering, storleksändring och nedmontering samt sparar skärmbilder under `3-Data-Visualization/artifacts`, och stänger webbläsaren och servern. Installera beroenden i båda appkatalogerna före bygget; Playwright är endast ett utvecklingsberoende för lösningen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->