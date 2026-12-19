# Datavisualiseringsprosjektet Dangerous Liaisons

Bruk en støttet Node.js-versjon fra profilen for hele repositoriet i [INSTALLATION.md](../../../INSTALLATION.md), som også oppfyller appens krav til kjøremiljø. npm følger med Node.js. Kjør følgende kommandoer fra denne `starter` -katalogen.

## Prosjektoppsett

```shell
npm ci
```

### Kompilerer og oppdaterer automatisk under utvikling

```shell
npm run serve
```

### Kompilerer og minimerer for produksjon

```shell
npm run build
```

### Kontrollerer koden med ESLint

```shell
npm run lint
```

### Tilpass konfigurasjonen

Se [referansen for Vite-konfigurasjon](https://vite.dev/config/).
Utviklingsserveren lytter bare på localhost. Produksjonsfilene skrives til `dist`.
Vues kompatibilitetsbygg holder leksjonens `vue-d3-network`-komponent i gang
uten å beholde den utdaterte avhengighetskjeden til Vue CLI.

`createLinks()` in `src/components/Nodes.vue` er bevisst uferdig: startprosjektet viser 15 isolerte tegnnoder til du implementerer det. Følg [leksjonens identitetssikre algoritme](../README.md); referanseløsningen har 176 lenker. Se [valideringsinstruksjonene for løsningen](../solution/README.md#validate-the-graph) for datasett- og nettleserkontroller som deles av begge appene.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->