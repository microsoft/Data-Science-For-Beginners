# Visualiseringer med R

De engelske R-alternativene dekker leksjon 09–12 med de samme inkluderte datasettene som Python-sporet. Leksjon 13 bruker det [felles JavaScript-nettverksprosjektet](../13-meaningful-visualizations/README.md), ikke en separat R-applikasjon.

Forbered en R-installasjon som fortsatt støttes, med **ggplot2 4.0 eller nyere** og **dplyr 1.1 eller nyere** før du starter. Bruk organisasjonens godkjente CRAN-speil og/pakkeprosess; analyseeksemplene installerer aldri pakker eller laster ned data. Du trenger ikke tidyverse, lubridate, colorspace, webr eller waffle til disse eksemplene.

## Kjør en leksjon

Angi R-arbeidskatalogen til katalogen som inneholder README-filen for leksjonen (for eksempel `3-Data-Visualization/R/09-visualization-quantities`). Kjør `r` kodeblokkene i rekkefølge i en ny R-økt. Databaner som `../../../data/birds.csv` er relative til denne katalogen. Eksisterende illustrasjonsbilder er historiske; koden definerer gjeldende etiketter, aggregering og diagramsemantikk.

Du kan kontrollere de nødvendige pakkene uten å installere noe:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Valider de engelske eksemplene

Fra depotets rotkatalog, med Python og `Rscript` på PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Kjøreren henter ut bare R-kodegjerdene fra de fire engelske leksjons-README-filene og kjører hver sekvens i en **ny** `Rscript --vanilla` prosess, skriver ut ggplot-objekter til en PDF og kontrollerer datasettotalsummer og aggregering. Den kjører aldri shell/installasjonsblokker eller lokalisert innhold. Skript, PDF-filer og logger skrives under `3-Data-Visualization/artifacts/r`; ingen kilde-notatbok eller illustrasjon overskrives.

En manglende R-kjøretid eller pakke er en **mislykket valideringskontroll**, , ikke en bestått kontroll. Kjør denne kommandoen på en maskin med R for å kontrollere endringene dine; Python-notatbok- eller JavaScript-tester validerer ikke R. Se depotets [valideringsoversikt](../../VALIDATION.md) for å se forskjellen mellom lokal tilgjengelighet av kjøretiden og fullførte R CI-kjøringer.

## Øving og forventede resultater

- [09: Mengder](09-visualization-quantities/README.md): 443 registreringer av fuglearter; kategoritallene summerer seg til 443. Behold mistenkelige vingespennobservasjoner i kilden.
- [10: Fordelinger](10-visualization-distributions/README.md): 193 artsregistreringer i delmengden 1–60 g; felles intervaller og korrekte antallsetiketter.
- [11: Proporsjoner](11-visualization-proportions/README.md): 8 124 soppobservasjoner; 4 208 spiselige og 3 916 giftige. Et waffle-diagram med 1 000 ruter bruker eksplisitt avrunding.
- [12: Sammenhenger](12-visualization-relationships/README.md): 626 delstats/årsobservasjoner av honning; totaler og kolonivektet avkastning er noe annet enn en uvektet gjennomsnittspris per delstat.
- [13: Meningsfulle visualiseringer](13-meaningful-vizualizations/README.md): felles graføvelse og oppgave.

Oppgavene skal utføres av den lærende. Excel-aktiviteten er en manuell øvelse i gjennomgang av diagrammer; disse kontrollene gjør ikke oppgaven ferdig.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->