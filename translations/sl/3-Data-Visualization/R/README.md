# Vizualizacije z R

Angleške alternative v R pokrivajo lekcije 09–12 z enakimi priloženimi nabori podatkov kot pot Python. Lekcija 13 uporablja [skupni projekt omrežij v JavaScriptu](../13-meaningful-visualizations/README.md), ne pa ločene aplikacije R.

Pred začetkom pripravite trenutno podprto namestitev R z **ggplot2 4.0 ali novejšo različico** in **dplyr 1.1 ali novejšo različico** Uporabite postopek nameščanja paketov prek zrcalnega strežnika CRAN, ki ga je odobrila vaša organizacija/; primeri za analizo nikoli ne nameščajo paketov ali prenašajo podatkov. Za te primere ne potrebujete paketov tidyverse, lubridate, colorspace, webr ali waffle.

## Zagon lekcije

Nastavite delovni imenik R na imenik, ki vsebuje datoteko README te lekcije (na primer `3-Data-Visualization/R/09-visualization-quantities`). Zaženite njene `r` kodne bloke po vrsti v sveži seji R. Poti do podatkov, kot je `../../../data/birds.csv` so relativne glede na ta imenik. Obstoječe ilustracijske slike so zgodovinske; koda določa aktualne oznake, združevanje in semantiko grafov.

Zahtevane pakete lahko preverite, ne da bi karkoli namestili:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Preverjanje angleških primerov

Iz korena repozitorija, pri čemer sta Python in `Rscript` na PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Izvajalnik izlušči samo bloke R iz štirih angleških datotek README za lekcije, izvede vsako zaporedje v **svežem** `Rscript --vanilla` procesu, izpiše objekte ggplot v PDF in preveri vsote naborov podatkov ter združevanje. Nikoli ne izvaja namestitvenih blokov lupine ali lokalizirane vsebine. Skripti, PDF-ji in dnevniki se zapisujejo v prezrti imenik/; noben izvorni zvezek ali ilustracija ni prepisan. `3-Data-Visualization/artifacts/r`; noben izvorni zvezek ali ilustracija ni prepisan.

Manjkajoče izvajalno okolje R ali manjkajoči paket pomeni **neuspešno kontrolno točko preverjanja**, in ne uspeha. Ta ukaz zaženite na računalniku z nameščenim R, da preverite svoje spremembe; preizkusi zvezkov Python ali JavaScript ne preverjajo R. Glejte [zapis o preverjanju](../../VALIDATION.md) za razlikovanje med lokalno razpoložljivostjo izvajalnega okolja in opravljenimi zagoni CI za R.

## Vaje in pričakovani rezultati

- [09: Količine](09-visualization-quantities/README.md): 443 zapisov o vrstah ptic; število zapisov po kategorijah je skupaj 443. Sumljive meritve razpona kril ohranite v izvornih podatkih.
- [10: Porazdelitve](10-visualization-distributions/README.md): 193 zapisov o vrstah v podmnožici od 1 do 60 g; enaki razredi in pošteno označena števila.
- [11: Deleži](11-visualization-proportions/README.md): 8.124 opazovanj gob; 4.208 užitnih in 3.916 strupenih. Vafelj z 1.000 ploščicami uporablja izrecno zaokroževanje.
- [12: Povezave](12-visualization-relationships/README.md): 626 zveznih držav/letnih opazovanj o medu; skupni seštevki in donos, tehtan glede na število čebeljih družin, se razlikujejo od netehtanega povprečja cen po zveznih državah.
- [13: Pomenljive vizualizacije](13-meaningful-vizualizations/README.md): skupna vaja in naloga z grafom.

Naloge ostajajo delo učečih se. Dejavnost v Excelu je ročna vaja pregledovanja grafov; zagon teh preverjanj je ne opravi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->