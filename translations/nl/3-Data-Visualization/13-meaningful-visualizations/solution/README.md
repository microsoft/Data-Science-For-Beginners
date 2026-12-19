# Datavisualisatieproject Dangerous Liaisons

Gebruik een ondersteunde Node.js-release uit het repositorybrede profiel in [INSTALLATION.md](../../../INSTALLATION.md), die ook voldoet aan de enginevereiste van deze app. npm wordt meegeleverd met Node.js. Voer de volgende opdrachten uit vanuit deze `solution` map.

## Project instellen

```shell
npm ci
```

### Compileren en hot reloads uitvoeren voor ontwikkeling

```shell
npm run serve
```

### Compileren en minificeren voor productie

```shell
npm run build
```

### Code controleren met ESLint

```shell
npm run lint
```

### Configuratie aanpassen

Zie de [referentie voor de Vite-configuratie](https://vite.dev/config/).
De ontwikkelserver luistert alleen op localhost. Productiebestanden worden geschreven naar `dist`.
De compatibiliteitsbuild van Vue zorgt ervoor dat de component `vue-d3-network` van de les blijft werken
zonder de verouderde afhankelijkheidsketen van Vue CLI te behouden.

### Valideer de grafiek

Voer `npm test` hier uit voor identiteitscontroles op beide datasets (176 letters en 15 tekens, inclusief letter 1) en afwijzing van onbekende namen. De starter `createLinks()` blijft een oefening. De D3-adapter kopieert knopen en verbindingen naar een niet-reactieve simulatiestatus, zodat de coördinaatupdates van D3 niet herhaaldelijk de invoerwatchers van Vue activeren; de tick-callback vernieuwt de weergegeven grafiek en bij het ontkoppelen wordt de simulatie gestopt.

Voor browsercontroles bereid je Playwright Chromium voor met je goedgekeurde browserinstallatieprocedure. Je kunt de waarde van `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` instellen op een bestaand Chromium-uitvoerbaar bestand in plaats van er een te downloaden. Vanuit de hoofdmap van de repository bouw je beide apps buiten de uitvoermappen van de broncode en voer je vervolgens uit:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

De test start een server die alleen op loopback luistert, blokkeert externe browserverzoeken en controleert knooppunten/koppelingen, animatie, het aanpassen van de grootte en het opruimen, en slaat schermafbeeldingen op in `3-Data-Visualization/artifacts`, en sluit de browser en server. Installeer de afhankelijkheden in beide appmappen voordat je bouwt; Playwright is uitsluitend een ontwikkelingsafhankelijkheid van de oplossing.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->