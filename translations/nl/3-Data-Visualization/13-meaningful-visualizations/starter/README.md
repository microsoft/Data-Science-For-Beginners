# Project voor datavisualisatie Dangerous Liaisons

Gebruik een ondersteunde Node.js-release uit het repositorybrede profiel in [INSTALLATION.md](../../../INSTALLATION.md), die ook voldoet aan de enginevereiste van deze app. npm wordt meegeleverd met Node.js. Voer de volgende opdrachten uit vanuit deze `starter` map.

## Project instellen

```shell
npm ci
```

### Compileren en hot-reloaden voor ontwikkeling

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

Zie de [Vite-configuratiereferentie](https://vite.dev/config/).
De ontwikkelserver luistert alleen op localhost. Productiebestanden worden geschreven naar `dist`.
De compatibiliteitsbuild van Vue zorgt ervoor dat de component `vue-d3-network` van de les blijft werken
zonder de verouderde afhankelijkheidsketen van Vue CLI te behouden.

`createLinks()` in `src/components/Nodes.vue` is bewust onafgemaakt: de starter toont 15 geïsoleerde tekenknooppunten totdat je het implementeert. Volg het [identiteitsveilige algoritme van de les](../README.md); de referentieoplossing bevat 176 links. Zie de [instructies voor validatie van de oplossing](../solution/README.md#validate-the-graph) voor dataset- en browsercontroles die door beide apps worden gedeeld.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->