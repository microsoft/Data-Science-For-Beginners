# Datavisualiseringsprojektet Dangerous Liaisons

Använd en Node.js-version som stöds enligt den repoövergripande profilen i [INSTALLATION.md](../../../INSTALLATION.md), som också uppfyller appens versionskrav. npm ingår i Node.js. Kör följande kommandon från den `starter` här katalogen.

## Projektkonfiguration

```shell
npm ci
```

### Kompilerar och laddar om automatiskt under utveckling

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
Vues kompatibilitetsbygge gör att lektionens `vue-d3-network`-komponent fungerar
utan att behålla den föråldrade beroendekedjan för Vue CLI.

`createLinks()` in `src/components/Nodes.vue` är avsiktligt ofärdig: startversionen visar 15 fristående teckennoder tills du implementerar den. Följ [lektionens identitetssäkra algoritm](../README.md); referenslösningen har 176 länkar. Se [instruktionerna för validering av lösningen](../solution/README.md#validate-the-graph) för kontroller av datauppsättningen och webbläsaren som delas av båda apparna.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->