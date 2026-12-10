# Dangerous Liaisons-datavisualiseringsprojekt

For at komme i gang skal du installere npm og Node.js **20.19+ eller 22.12+**. Installer afhængighederne (`npm ci`), og kør derefter projektet lokalt (`npm run serve`).

## Projektopsætning
```
npm ci
```

### Kompilerer og genindlæser automatisk under udvikling
```
npm run serve
```

### Kompilerer og minificerer til produktion
```
npm run build
```

### Kontrollerer koden med ESLint
```
npm run lint
```

### Tilpas konfigurationen
Se [referencen til Vite-konfiguration](https://vite.dev/config/).
Udviklingsserveren lytter kun på localhost. Produktionsfiler skrives til `dist`.
Vues kompatibilitetsbuild sørger for, at komponenten `vue-d3-network` i lektionen fungerer
uden at bevare den forældede afhængighedskæde fra Vue CLI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->