# Visualiseringer med R

De engelske R-alternativer dækker lektion 09–12 med de samme medfølgende datasæt som Python-sporet. Lektion 13 bruger det [fælles JavaScript-netværksprojekt](../13-meaningful-visualizations/README.md), ikke en separat R-applikation.

Forbered en aktuelt understøttet R-installation med **ggplot2 4.0 eller nyere** og **dplyr 1.1 eller nyere** inden du går i gang. Følg din organisations godkendte CRAN-spejl-/pakkeproces; analyseeksemplerne installerer aldrig pakker eller downloader data. Du behøver ikke tidyverse, lubridate, colorspace, webr eller waffle til disse eksempler.

## Kør en lektion

Angiv R-arbejdsbiblioteket til det bibliotek, der indeholder lektionens README (for eksempel `3-Data-Visualization/R/09-visualization-quantities`). Kør dens `r` kodeblokke i rækkefølge i en ny R-session. Datastier som `../../../data/birds.csv` er relative til dette bibliotek. Eksisterende illustrationsbilleder er historiske; koden definerer aktuelle etiketter, aggregering og diagramsemantik.

De nødvendige pakker kan kontrolleres uden at installere noget:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Validér de engelske eksempler

Fra lagerets rodmappe med Python og `Rscript` på PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Kørselsscriptet udtrækker kun R-kodehegnene fra de fire engelske lektions-README'er, kører hver sekvens i en **ny** `Rscript --vanilla` proces, udskriver ggplot-objekter til en PDF og kontrollerer datasættotaler og aggregering. Det kører aldrig shell-installationskodehegn eller lokaliseret indhold. Scripts, PDF'er og logfiler skrives under den ignorerede/installationskodehegn eller lokaliseret indhold. Scripts, PDF'er og logfiler skrives under den ignorerede `3-Data-Visualization/artifacts/r`; ingen kilde-notesbog eller illustration overskrives.

En manglende R-runtime eller pakke er en **mislykket valideringskontrol**, , ikke en bestået kontrol. Kør denne kommando på en maskine med R for at kontrollere dine ændringer; Python-notesbogs- eller JavaScript-tests validerer ikke R. Se lagerets [valideringsregistrering](../../VALIDATION.md) for forskellen mellem lokal tilgængelighed af runtime og gennemførte R-CI-kørsler.

## Øvelser og forventede resultater

- [09: Mængder](09-visualization-quantities/README.md): 443 registreringer af fuglearter; kategoritællingerne summerer til 443. Bevar mistænkelige vingefangsobservationer i kilden.
- [10: Fordelinger](10-visualization-distributions/README.md): 193 artsregistreringer i delmængden 1–60 g; fælles intervaller og retvisende antalsetiketter.
- [11: Proportioner](11-visualization-proportions/README.md): 8.124 observationer af svampe; 4.208 spiselige og 3.916 giftige. Et vaffeldiagram med 1.000 felter bruger eksplicit afrunding.
- [12: Sammenhænge](12-visualization-relationships/README.md)delstat-/års honningobservationer; totaler og udbytte vægtet efter kolonier adskiller sig fra en uvægtet gennemsnitspris pr. delstat.
- [13: Meningsfulde visualiseringer](13-meaningful-vizualizations/README.md): fælles graføvelse og opgave.

Opgaverne er fortsat den lærendes eget arbejde. Excel-aktiviteten er en manuel øvelse i diagramgennemgang; ved at køre disse kontroller bliver den ikke gennemført.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->