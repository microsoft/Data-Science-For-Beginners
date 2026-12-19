# Visualisaties met R

De Engelstalige R-alternatieven behandelen lessen 09–12 met dezelfde meegeleverde datasets als het Python-traject. Les 13 gebruikt het [gedeelde JavaScript-netwerkproject](../13-meaningful-visualizations/README.md), niet een afzonderlijke R-applicatie.

Bereid een momenteel ondersteunde R-installatie voor met **ggplot2 4.0 of nieuwer** en **dplyr 1.1 of nieuwer** voordat je begint. Volg het goedgekeurde CRAN-mirror/-proces van je organisatie; de analysevoorbeelden installeren nooit pakketten en downloaden geen gegevens. Voor deze voorbeelden heb je tidyverse, lubridate, colorspace, webr of waffle niet nodig.

## Een les uitvoeren

Stel de R-werkmap in op de map met de README van die les (bijvoorbeeld `3-Data-Visualization/R/09-visualization-quantities`). Voer de `r` codeblokken in volgorde uit in een nieuwe R-sessie. Gegevenspaden zoals `../../../data/birds.csv` zijn relatief aan die map. Bestaande illustratieafbeeldingen zijn verouderd; de code bepaalt de huidige labels, aggregatie en grafieksemantiek.

Je kunt controleren of de vereiste pakketten aanwezig zijn zonder iets te installeren:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## De Engelstalige voorbeelden valideren

Voer dit uit vanuit de hoofdmap van de repository, met Python en `Rscript` op PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

De runner haalt alleen de R-codeblokken uit de vier Engelstalige les-README's, voert elke reeks uit in een **nieuw** `Rscript --vanilla` proces, drukt ggplot-objecten af naar een PDF en controleert datasettotalen en aggregatie. Shell-installatieblokken of gelokaliseerde inhoud worden nooit uitgevoerd. Scripts, PDF's en logboeken worden opgeslagen onder/; bronnotebooks en illustraties worden niet overschreven. `3-Data-Visualization/artifacts/r`in de genegeerde map

Een ontbrekende R-runtime of een ontbrekend pakket betekent een **mislukte validatiecontrole**, en niet een geslaagde controle. Voer deze opdracht uit op een machine met R om je wijzigingen te controleren; Python-notebook- of JavaScript-tests valideren R niet. Zie het [validatieverslag](../../VALIDATION.md) voor het onderscheid tussen lokale beschikbaarheid van de runtime en voltooide R-CI-uitvoeringen.

## Oefeningen en verwachte resultaten

- [09: Aantallen](09-visualization-quantities/README.md): 443 records van vogelsoorten; de categorietellingen tellen op tot 443. Behoud verdachte spanwijdtewaarnemingen in de bron.
- [10: Verdelingen](10-visualization-distributions/README.md): 193 records van soorten in de subset van 1–60 g; consistente klassen en eerlijke aantallabels.
- [11: Verhoudingen](11-visualization-proportions/README.md): 8.124 paddenstoelwaarnemingen; 4.208 eetbare en 3.916 giftige. Een waffle-diagram met 1.000 tegels gebruikt expliciete afronding.
- [12: Verbanden](12-visualization-relationships/README.md)staat/jaarwaarnemingen van honing; totalen en opbrengst gewogen naar het aantal kolonies verschillen van een ongewogen gemiddelde honingprijs per staat.
- [13: Betekenisvolle visualisaties](13-meaningful-vizualizations/README.md): gedeelde grafiekoefening en opdracht.

Opdrachten blijven werk van de cursist. De Excel-activiteit is een handmatige oefening in grafiekbeoordeling; door deze controles uit te voeren, is die niet voltooid.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->