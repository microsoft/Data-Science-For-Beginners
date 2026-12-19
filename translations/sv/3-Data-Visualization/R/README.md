# Visualiseringar med R

De engelskspråkiga R-alternativen omfattar lektionerna 09–12 med samma medföljande datauppsättningar som Python-spåret. Lektion 13 använder [det gemensamma JavaScript-nätverksprojektet](../13-meaningful-visualizations/README.md), inte ett separat R-program.

Förbered en R-installation som fortfarande stöds, med **ggplot2 4.0 eller senare** och **dplyr 1.1 eller senare** innan du börjar. Använd organisationens godkända CRAN-spegel/och pakethanteringsprocess; analysexemplen installerar aldrig paket eller laddar ned data. Du behöver inte tidyverse, lubridate, colorspace, webr eller waffle för dessa exempel.

## Kör en lektion

Ange R-arbetskatalogen till katalogen som innehåller lektionens README (till exempel `3-Data-Visualization/R/09-visualization-quantities`). Kör dess `r` kodblock i ordning i en ny R-session. Sökvägar till data, till exempel `../../../data/birds.csv` är relativa till den katalogen. Befintliga illustrationsbilder är historiska; koden definierar aktuella etiketter, aggregering och diagramsemantik.

Du kan kontrollera de obligatoriska paketen utan att installera något:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Validera de engelskspråkiga exemplen

Från lagringsplatsens rot, med Python och `Rscript` i PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Körskriptet extraherar endast R-kodblocken från de fyra engelskspråkiga lektionsfilerna README, kör varje sekvens i en **ny** `Rscript --vanilla` process, skriver ut ggplot-objekt till en PDF och kontrollerar datauppsättningarnas totaler och aggregering. Det kör aldrig skalkodblock för/installation eller lokaliserat innehåll. Skript, PDF-filer och loggar skrivs i den ignorerade `3-Data-Visualization/artifacts/r`; ingen källanteckningsbok eller illustrationsbild skrivs över.

En saknad R-körmiljö eller ett saknat paket innebär att **valideringsgrinden misslyckas**, – det räknas inte som godkänt. Kör det här kommandot på en dator med R för att kontrollera dina ändringar; Python-tester för anteckningsböcker eller JavaScript validerar inte R. Se lagringsplatsens [valideringsprotokoll](../../VALIDATION.md) för skillnaden mellan lokal tillgänglighet till körmiljö och slutförda R CI-körningar.

## Övningar och förväntade resultat

- [09: Mängder](09-visualization-quantities/README.md): 443 poster om fågelarter; kategoriernas antal summerar till 443. Bevara misstänkta vingbreddsobservationer i källan.
- [10: Fördelningar](10-visualization-distributions/README.md): 193 artposter i delmängden 1–60 g; gemensamma intervall och korrekta antalsetiketter.
- [11: Proportioner](11-visualization-proportions/README.md): 8 124 svampobservationer; 4 208 ätliga och 3 916 giftiga. Ett våffeldiagram med 1 000 rutor använder uttrycklig avrundning.
- [12: Samband](12-visualization-relationships/README.md): 626 observationer av honung per delstat/år; totaler och koloniviktad avkastning skiljer sig från ett oviktat genomsnitt av delstaternas priser.
- [13: Meningsfulla visualiseringar](13-meaningful-vizualizations/README.md): gemensam nätverksövning och uppgift.

Uppgifterna ska utföras av deltagarna. Excel-aktiviteten är en manuell övning i diagramgranskning; dessa kontroller slutför den inte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->