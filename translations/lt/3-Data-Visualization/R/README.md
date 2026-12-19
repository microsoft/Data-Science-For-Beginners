# Vizualizacijos naudojant R

Angliškos R alternatyvos apima 09–12 pamokas ir naudoja tuos pačius su Python kursu pateikiamus duomenų rinkinius. 13-oje pamokoje naudojamas [bendras JavaScript tinklo projektas](../13-meaningful-visualizations/README.md), o ne atskira R programa.

Prieš pradėdami pasiruoškite šiuo metu palaikomą R diegimo versiją su **ggplot2 4.0 arba naujesne versija** ir **dplyr 1.1 arba naujesne versija** Prieš pradėdami naudokite jūsų organizacijos patvirtintą CRAN veidrodinio serverio/paketų diegimo procesą; analizės pavyzdžiuose paketai nediegiami ir duomenys neatsisiunčiami. Šiems pavyzdžiams nereikia tidyverse, lubridate, colorspace, webr ar waffle.

## Pamokos vykdymas

Nustatykite R darbinį katalogą į katalogą, kuriame yra tos pamokos README failas (pavyzdžiui `3-Data-Visualization/R/09-visualization-quantities`). Vykdykite jos `r` kodo blokus iš eilės naujoje R sesijoje. Duomenų keliai, tokie kaip `../../../data/birds.csv` , yra santykiniai šio katalogo atžvilgiu. Esamos iliustracijos yra istorinės; kodas apibrėžia dabartines etiketes, agregavimą ir diagramų semantiką.

Reikiamus paketus galima patikrinti nieko neįdiegiant:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Angliškų pavyzdžių tikrinimas

Iš saugyklos šakninio katalogo, kai Python ir `Rscript` yra PATH kintamajame:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Vykdyklė ištraukia R kodo blokus tik iš keturių angliškų pamokų README failų ir vykdo kiekvieną seką atskirame **naujame** `Rscript --vanilla` procese, išveda ggplot objektus į PDF ir patikrina duomenų rinkinių sumas bei agregavimą. Ji niekada nevykdo apvalkalo diegimo blokų ar lokalizuoto turinio. Scenarijai, PDF failai ir žurnalai įrašomi ignoruojamame kataloge/; šaltinio užrašinė ar iliustracija neperrašoma. `3-Data-Visualization/artifacts/r`; šaltinio užrašinė ar iliustracija neperrašoma.

Trūkstama R vykdymo aplinka arba paketas reiškia **nepraeitą validavimo patikrą**, o ne sėkmingą patikrinimą. Vykdykite šią komandą kompiuteryje, kuriame įdiegta R, kad patikrintumėte pakeitimus; Python užrašinių ar JavaScript testai R nepatikrina. Žr. saugyklos [validavimo įrašą](../../VALIDATION.md) kuriame paaiškinamas skirtumas tarp vietinio vykdymo aplinkos prieinamumo ir užbaigtų R CI paleidimų.

## Praktika ir laukiami rezultatai

- [09: Kiekiai](09-visualization-quantities/README.md): 443 paukščių rūšių įrašai; kategorijų skaičių suma yra 443. Šaltinyje išsaugokite įtartinus sparnų ilgio duomenis.
- [10: Pasiskirstymai](10-visualization-distributions/README.md): 193 rūšių įrašai 1–60 g poaibyje; vienodi intervalai ir tiksliai nurodyti skaičiai.
- [11: Proporcijos](11-visualization-proportions/README.md): 8 124 grybų stebėjimai; 4 208 valgomi ir 3 916 nuodingi. 1 000 langelių waffle diagramoje naudojamas aiškiai nurodytas apvalinimas.
- [12: Sąryšiai](12-visualization-relationships/README.md): 626 valstijų/metų medaus stebėjimai; bendras kiekis ir pagal bičių šeimų skaičių svertinis derlius skiriasi nuo nesvertinės vidutinės valstijos kainos.
- [13: Prasmingos vizualizacijos](13-meaningful-vizualizations/README.md): bendra grafiko užduotis ir namų darbas.

Užduotis atlieka patys mokiniai. Excel veikla yra rankinis diagramų peržiūros pratimas; atlikus šias patikras ji neatliekama.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->