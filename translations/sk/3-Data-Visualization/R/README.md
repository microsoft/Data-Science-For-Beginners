# Vizualizácie v R

Anglické alternatívy v R pokrývajú lekcie 09–12 s rovnakými pribalenými súbormi údajov ako kurz v Pythone. Lekcia 13 využíva [zdieľaný projekt siete v JavaScripte](../13-meaningful-visualizations/README.md), nie samostatnú aplikáciu v R.

Pred začatím si pripravte aktuálne podporovanú inštaláciu R s **ggplot2 verzie 4.0 alebo novšej** a **dplyr verzie 1.1 alebo novšej** postupom inštalácie balíkov zo zrkadla CRAN schváleného vašou organizáciou/; príklady analýz nikdy neinštalujú balíky ani nesťahujú údaje. Na tieto príklady nepotrebujete tidyverse, lubridate, colorspace, webr ani waffle.

## Spustenie lekcie

Nastavte pracovný adresár R na adresár obsahujúci súbor README danej lekcie (napríklad `3-Data-Visualization/R/09-visualization-quantities`). Spustite jej `r` bloky kódu v poradí v novej relácii R. Cesty k údajom, napríklad `../../../data/birds.csv` sú relatívne k danému adresáru. Existujúce ilustračné obrázky sú historické; kód definuje aktuálne označenia, agregáciu a sémantiku grafov.

Požadované balíky možno skontrolovať bez toho, aby ste čokoľvek inštalovali:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Overenie anglických príkladov

Z koreňového adresára repozitára, keď sú Python a `Rscript` v PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Spúšťač extrahuje iba bloky R zo štyroch anglických súborov README lekcií a vykoná každú sekvenciu v **novej** `Rscript --vanilla` procese, vykreslí objekty ggplot do PDF a skontroluje súčty súborov údajov a agregáciu. Nikdy nespúšťa shellové/inštalačné bloky ani lokalizovaný obsah. Skripty, PDF a protokoly sa ukladajú do ignorovaného `3-Data-Visualization/artifacts/r`; žiadny zdrojový notebook ani ilustrácia sa neprepíše.

Chýbajúce prostredie R alebo chýbajúci balík znamená **neúspešnú validačnú bránu**, , nie úspešné overenie. Spustite tento príkaz na počítači s R, aby ste skontrolovali svoje zmeny; testy notebookov v Pythone ani testy JavaScriptu neoverujú R. Pozrite si [záznam o validácii](../../VALIDATION.md) pre vysvetlenie rozdielu medzi dostupnosťou prostredia na lokálnom počítači a dokončenými behmi CI pre R.

## Precvičenie a očakávané výsledky

- [09: Množstvá](09-visualization-quantities/README.md): 443 záznamov o druhoch vtákov; počty kategórií dávajú spolu 443. Podozrivé pozorovania rozpätia krídel ponechajte v zdrojových údajoch.
- [10: Rozdelenia](10-visualization-distributions/README.md): 193 záznamov o druhoch v podmnožine 1–60 g; jednotné intervaly a pravdivé označenia počtov.
- [11: Podiely](11-visualization-proportions/README.md): 8 124 pozorovaní húb; 4 208 jedlých a 3 916 jedovatých. Waffle graf s 1 000 dlaždicami používa explicitné zaokrúhľovanie.
- [12: Vzťahy](12-visualization-relationships/README.md): 626 pozorovaní produkcie medu podľa štátu/a roka; celkové množstvo a výnos vážený počtom včelstiev sa líšia od neváženého priemerného štátneho výnosu.
- [13: Zmysluplné vizualizácie](13-meaningful-vizualizations/README.md): spoločné cvičenie s grafom a zadanie.

Zadania zostávajú prácou študujúcich. Aktivita v Exceli je manuálne cvičenie na kontrolu grafu; spustením týchto kontrol ju nedokončíte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->