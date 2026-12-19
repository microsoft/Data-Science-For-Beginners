# Datavisualiseringsprojektet Farlige forbindelser

Brug en understøttet Node.js-version fra profilen for hele repository'et i [INSTALLATION.md](../../../INSTALLATION.md), som også opfylder denne apps engine-krav. npm følger med Node.js. Kør følgende kommandoer fra denne `starter` mappe.

## Projektopsætning

```shell
npm ci
```

### Kompilerer og genindlæser automatisk under udvikling

```shell
npm run serve
```

### Kompilerer og minimerer til produktion

```shell
npm run build
```

### Kontrollerer kode med ESLint

```shell
npm run lint
```

### Tilpas konfigurationen

Se [Vites konfigurationsreference](https://vite.dev/config/).
Udviklingsserveren lytter kun på localhost. Produktionsfiler skrives til `dist`.
Vues kompatibilitetsbuild sørger for, at lektionens komponent `vue-d3-network` fungerer
uden at fastholde den forældede afhængighedskæde fra Vue CLI.

`createLinks()` in `src/components/Nodes.vue` er bevidst ufærdig: startprojektet viser 15 isolerede tegnnoder, indtil du implementerer det. Følg den [identitetssikre algoritme](../README.md); referenceløsningen har 176 links. Se [valideringsinstruktionerne til løsningen](../solution/README.md#validate-the-graph) for datasæt- og browsertjek, der deles af begge apps.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->