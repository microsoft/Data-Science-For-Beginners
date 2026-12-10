# Datavisualiseringsprosjektet Dangerous Liaisons

For å komme i gang installerer du npm og Node.js **20.19+ or 22.12+**. Installer avhengighetene (`npm ci`), og kjør deretter prosjektet lokalt (`npm run serve`).

## Prosjektoppsett
```
npm ci
```

### Kompilerer og oppdaterer automatisk under utvikling
```
npm run serve
```

### Kompilerer og minimerer for produksjon
```
npm run build
```

### Kontrollerer koden med ESLint
```
npm run lint
```

### Tilpass konfigurasjonen
Se [referansen for Vite-konfigurasjon](https://vite.dev/config/).
Utviklingsserveren lytter bare på localhost. Produksjonsfilene skrives til `dist`.
Vues kompatibilitetsbygg holder leksjonens `vue-d3-network`-komponent i gang
uten å beholde den utdaterte avhengighetskjeden til Vue CLI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->