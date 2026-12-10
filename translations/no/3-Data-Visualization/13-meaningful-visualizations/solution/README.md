# Dangerous Liaisons-prosjekt for datavisualisering

For å komme i gang installerer du npm og Node.js **20.19+ eller 22.12+**. Installer avhengighetene (`npm ci`), og kjør deretter prosjektet lokalt (`npm run serve`).

## Prosjektoppsett
```
npm ci
```

### Kompilerer og laster inn på nytt under utvikling
```
npm run serve
```

### Kompilerer og minifiserer for produksjon
```
npm run build
```

### Kontrollerer koden med ESLint
```
npm run lint
```

### Tilpass konfigurasjonen
Se [referansen for Vite-konfigurasjon](https://vite.dev/config/).
Utviklingsserveren lytter bare på localhost. Produksjonsfiler skrives til `dist`.
Vues kompatibilitetsbygging sørger for at komponenten `vue-d3-network` i leksjonen fungerer
uten å beholde den utdaterte avhengighetskjeden til Vue CLI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->