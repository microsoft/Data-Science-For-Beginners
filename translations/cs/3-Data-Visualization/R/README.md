# Vizualizace v R

Anglické alternativy v R pokrývají lekce 09–12 a používají stejné přibalené datové sady jako výuková větev v Pythonu. Lekce 13 využívá [sdílený síťový projekt v JavaScriptu](../13-meaningful-visualizations/README.md), nikoli samostatnou aplikaci v R.

Před začátkem si připravte aktuálně podporovanou instalaci R s **ggplot2 4.0 nebo novějším** a **dplyr 1.1 nebo novějším** Podle schváleného postupu vaší organizace použijte schválené zrcadlo CRAN pro instalaci/balíčků; příklady analýz nikdy neinstalují balíčky ani nestahují data. Pro tyto příklady nepotřebujete tidyverse, lubridate, colorspace, webr ani waffle.

## Spuštění lekce

Nastavte pracovní adresář R na adresář obsahující README dané lekce (například `3-Data-Visualization/R/09-visualization-quantities`). Spouštějte její `r` bloky kódu postupně v nové relaci R. Cesty k datům, například `../../../data/birds.csv` jsou relativní vůči tomuto adresáři. Stávající ilustrační obrázky jsou historické; kód definuje aktuální popisky, agregaci a význam grafů.

Požadované balíčky lze zkontrolovat, aniž by se cokoli instalovalo:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Ověření anglických příkladů

Z kořenového adresáře repozitáře, pokud jsou Python a `Rscript` v PATH:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Nástroj spouští pouze bloky R z anglických README čtyř lekcí, provede každou sekvenci v **novém** `Rscript --vanilla` procesu, vytiskne objekty ggplot do PDF a zkontroluje součty datových sad i agregaci. Nikdy nespouští shellové bloky pro/instalaci ani lokalizovaný obsah. Skripty, PDF a protokoly se zapisují do ignorovaného adresáře `3-Data-Visualization/artifacts/r`; žádný zdrojový notebook ani ilustrace se nepřepisují.

Chybějící běhové prostředí R nebo balíček znamená **neúspěšnou ověřovací bránu**, nikoli úspěšné ověření. Spusťte tento příkaz na počítači s R, abyste zkontrolovali své změny; testy notebooků v Pythonu ani testy JavaScriptu R neověřují. Viz [záznam o ověření](../../VALIDATION.md) v repozitáři, kde je vysvětlen rozdíl mezi místní dostupností běhového prostředí a dokončenými běhy CI pro R.

## Procvičování a očekávané výsledky

- [09: Množství](09-visualization-quantities/README.md): 443 záznamů o druzích ptáků; součet počtů v kategoriích je 443. Podezřelé údaje o rozpětí křídel ponechte ve zdrojových datech.
- [10: Rozdělení](10-visualization-distributions/README.md): 193 záznamů o druzích v podmnožině 1–60 g; jednotné intervaly a pravdivé popisky počtů.
- [11: Podíly](11-visualization-proportions/README.md): 8 124 pozorování hub; 4 208 jedlých a 3 916 jedovatých. Waffle graf s 1 000 dlaždicemi používá explicitní zaokrouhlování.
- [12: Vztahy](12-visualization-relationships/README.md): 626 pozorování medu podle státu/a roku; součty a výnos vážený počtem včelstev se liší od neváženého průměru ceny ve státech.
- [13: Smysluplné vizualizace](13-meaningful-vizualizations/README.md): společné cvičení s grafem a zadání.

Zadání jsou prací studentů. Aktivita v Excelu je cvičení na ruční kontrolu grafů; spuštěním těchto kontrol ji nedokončíte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->