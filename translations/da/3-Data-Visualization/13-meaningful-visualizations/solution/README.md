# Dangerous Liaisons-datavisualiseringsprojekt

Brug en understøttet Node.js-version fra repositoryets fælles profil i [INSTALLATION.md](../../../INSTALLATION.md), som også opfylder denne apps engine-krav. npm følger med Node.js. Kør følgende kommandoer fra denne `solution` mappe.

## Projektopsætning

```shell
npm ci
```

### Kompilerer og genindlæser automatisk under udvikling

```shell
npm run serve
```

### Kompilerer og minificerer til produktion

```shell
npm run build
```

### Kontrollerer koden med ESLint

```shell
npm run lint
```

### Tilpas konfigurationen

Se [referencen til Vite-konfiguration](https://vite.dev/config/).
Udviklingsserveren lytter kun på localhost. Produktionsfiler skrives til `dist`.
Vues kompatibilitetsbuild sørger for, at komponenten `vue-d3-network` i lektionen fungerer
uden at bevare den forældede afhængighedskæde fra Vue CLI.

### Validér grafen

Kør `npm test` her for identitetskontroller på begge datasæt (176 bogstaver og 15 tegn, inklusive bogstav 1) og afvisning af ukendte navne. Startprojektets `createLinks()` forbliver en øvelse. D3-adapteren kopierer noder og links til ikke-reaktiv simuleringstilstand, så D3's koordinatopdateringer ikke gentagne gange udløser Vues input-watchere; dens tick-callback opdaterer den renderede graf, og ved afmontering stoppes simuleringen.

Til browsertjek skal du klargøre Playwright Chromium ved hjælp af din godkendte proces til browserinstallation. Du kan indstille `PLAYWRIGHT_CHROMIUM_EXECUTABLE_PATH` til at pege på en eksisterende Chromium-eksekverbar fil i stedet for at downloade en. Fra repositoryets rod skal du bygge begge apps uden for mapperne til kildeoutput og derefter køre:

```shell
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/starter run build -- --outDir ../../artifacts/starter-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run build -- --outDir ../../artifacts/solution-dist
npm --prefix 3-Data-Visualization/13-meaningful-visualizations/solution run test:browser
```

Testen starter en server, der kun lytter på loopback, blokerer eksterne browseranmodninger og kontrollerer noder/forbindelser, animation, ændring af størrelse og nedlukning, gemmer skærmbilleder i `3-Data-Visualization/artifacts`, og lukker browseren og serveren. Installer afhængighederne i begge app-mapper, før du bygger; Playwright er kun en udviklingsafhængighed for løsningen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->