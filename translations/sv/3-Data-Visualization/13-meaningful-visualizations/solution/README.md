# Datavisualiseringsprojektet Farliga förbindelser

För att komma igång installerar du npm och Node.js **20.19+ or 22.12+**. Installera beroendena (`npm ci`) och kör sedan projektet lokalt (`npm run serve`).

## Projektkonfiguration
```
npm ci
```

### Kompilerar och laddar om automatiskt vid utveckling
```
npm run serve
```

### Kompilerar och minifierar för produktion
```
npm run build
```

### Kontrollerar kod med ESLint
```
npm run lint
```

### Anpassa konfigurationen
Se [referensen för Vite-konfiguration](https://vite.dev/config/).
Utvecklingsservern lyssnar endast på localhost. Produktionsfiler skrivs till `dist`.
Vues kompatibilitetsbygge gör att lektionens `vue-d3-network`-komponent fortsätter att fungera
utan att den föråldrade beroendekedjan från Vue CLI behöver behållas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->