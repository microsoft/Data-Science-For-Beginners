# Visualiseerimine R-iga

Ingliskeelsed R-i alternatiivid hõlmavad õppetunde 09–12 ja kasutavad samu komplektis olevaid andmestikke nagu Pythoni õpperada. Õppetunnis 13 kasutatakse [ühist JavaScripti võrguprojekti](../13-meaningful-visualizations/README.md), mitte eraldi R-i rakendust.

Enne alustamist valmistage ette praegu toetatud R-i paigaldus, milles on **ggplot2 4.0 või uuem** ja **dplyr 1.1 või uuem** Kasutage oma organisatsiooni heakskiidetud CRAN-i peeglit/ja pakettide paigaldamise korda; analüüsinäited ei paigalda kunagi pakette ega laadi andmeid alla. Nende näidete jaoks pole vaja pakette tidyverse, lubridate, colorspace, webr ega waffle.

## Õppetunni käivitamine

Määrake R-i töökataloogiks kataloog, mis sisaldab selle õppetunni faili README (näiteks `3-Data-Visualization/R/09-visualization-quantities`). Käivitage selle `r` koodiplokid värskes R-i seansis järjekorras. Andmete teed, näiteks `../../../data/birds.csv` on selle kataloogi suhtes. Olemasolevad illustratsioonipildid on ajaloolised; kood määratleb praegused sildid, koondamise ja diagrammi semantika.

Vajalike pakettide olemasolu saab kontrollida midagi paigaldamata:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Ingliskeelsete näidete valideerimine

hoidla juurkataloogist, kui Python ja `Rscript` on PATH-is:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Käivitaja eraldab R-koodiplokid ainult nelja ingliskeelse õppetunni README-failidest ja käivitab iga koodijada **uues** `Rscript --vanilla` protsessis, väljastab ggploti objektid PDF-faili ning kontrollib andmestiku kogusummasid ja koondamist. See ei käivita kunagi shelli paigalduskoodiplokke ega lokaliseeritud sisu. Skriptid, PDF-failid ja logid kirjutatakse ignoreeritud/alla; ühtegi lähte-märkmikku ega illustratsiooni ei kirjutata üle. `3-Data-Visualization/artifacts/r`alla; ühtegi lähte-märkmikku ega illustratsiooni ei kirjutata üle.

Puuduv R-i käituskeskkond või puuduv pakett tähendab **valideerimisvärava läbikukkumist**, , mitte läbimist. Kasutage seda käsku R-iga varustatud masinas oma muudatuste kontrollimiseks; Pythoni märkmike või JavaScripti testid ei valideeri R-i. Vt hoidla [valideerimiskirjet](../../VALIDATION.md) et teha vahet kohaliku käituskeskkonna saadavusel ja lõpetatud R-i CI-käivitustel.

## Harjutamine ja eeldatavad tulemused

- [09: Kogused](09-visualization-quantities/README.md): 443 linnuliigi kirjet; kategooriate arvud annavad kokku 443. Säilitage kahtlased tiibade siruulatuse vaatlused lähteandmetes.
- [10: Jaotused](10-visualization-distributions/README.md): 193 liigi kirjet vahemikus 1–60 g; ühtsed histogrammi klassid ja ausad arvsildid.
- [11: Osakaalud](11-visualization-proportions/README.md): 8124 seenavaatlust; 4208 söödavat ja 3916 mürgist. 1000-ruuduline vahvlikujutis kasutab selgesõnalist ümardamist.
- [12: Seosed](12-visualization-relationships/README.md): 626 osariigi/osariigi-aasta meevatlust; kogusummad ja mesilasperede arvuga kaalutud saagikus erinevad kaalumata keskmisest osariigi hinnast.
- [13: Sisukad visualiseeringud](13-meaningful-vizualizations/README.md): ühine graafiharjutus ja ülesanne.

Ülesanded jäävad õppija teha. Exceli tegevus on käsitsi tehtav diagrammide ülevaatamise harjutus; nende kontrollide käivitamine ei tähenda, et see oleks tehtud.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->