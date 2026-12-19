# Vizualizacije u R-u

Engleske alternative za R obuhvaćaju lekcije 09–12 s istim priloženim skupovima podataka kao i Pythonova staza. Lekcija 13 koristi [zajednički JavaScript mrežni projekt](../13-meaningful-visualizations/README.md), a ne zasebnu aplikaciju za R.

Pripremite trenutačno podržanu instalaciju R-a s **ggplot2 4.0 ili novijom** i **dplyr 1.1 ili novijim** prije početka. Koristite CRAN zrcalo koje je odobrila vaša organizacija/za instalaciju paketa; primjeri analize nikad ne instaliraju pakete niti preuzimaju podatke. Za ove primjere ne trebaju vam tidyverse, lubridate, colorspace, webr ni waffle.

## Pokrenite lekciju

Postavite radni direktorij R-a na direktorij koji sadrži README datoteku te lekcije (primjerice `3-Data-Visualization/R/09-visualization-quantities`). Pokrenite njezine `r` kodne blokove redom u novoj R sesiji. Putevi do podataka kao što je `../../../data/birds.csv` relativni su u odnosu na taj direktorij. Postojeće ilustracijske slike povijesne su; kod definira trenutačne oznake, agregiranje i semantiku grafikona.

Obvezne pakete možete provjeriti bez instaliranja ičega:

```r
stopifnot(requireNamespace("ggplot2", quietly=TRUE),
          requireNamespace("dplyr", quietly=TRUE))
stopifnot(packageVersion("ggplot2") >= "4.0.0",
          packageVersion("dplyr") >= "1.1.0")
sessionInfo()
```

## Provjerite engleske primjere

Iz korijena repozitorija, uz Python i `Rscript` u PATH-u:

```shell
python 3-Data-Visualization/tests/validate_r.py
```

Skripta za pokretanje izdvaja samo R blokove iz četiriju README datoteka engleskih lekcija, izvršava svaki niz u **zasebnom** `Rscript --vanilla` procesu, ispisuje ggplot objekte u PDF i provjerava ukupne vrijednosti skupova podataka i agregiranje. Nikad ne izvršava instalacijske blokove ljuske/ni lokalizirani sadržaj. Skripte, PDF-ovi i zapisnici zapisuju se u direktorij označen kao zanemaren `3-Data-Visualization/artifacts/r`; nijedna izvorna bilježnica ni ilustracija ne prepisuje se.

Nedostajući R runtime ili paket predstavlja **neuspješnu kontrolnu točku validacije**, a ne prolaz. Pokrenite ovu naredbu na računalu s instaliranim R-om da biste provjerili svoje izmjene; testovi Python bilježnica ili JavaScripta ne provjeravaju R. Pogledajte [zapis validacije](../../VALIDATION.md) u kojem se razlikuje dostupnost lokalnog runtimea od dovršenih R CI izvođenja.

## Vježbe i očekivani ishodi

- [09: Količine](09-visualization-quantities/README.md): 443 zapisa o vrstama ptica; broj kategorija zbrojem daje 443. Zadržite sumnjiva opažanja raspona krila u izvornim podacima.
- [10: Distribucije](10-visualization-distributions/README.md): 193 zapisa o vrstama u podskupu od 1–60 g; zajednički razredi i točne oznake broja.
- [11: Omjeri](11-visualization-proportions/README.md): 8.124 opažanja gljiva; 4.208 jestivih i 3.916 otrovnih. Waffle grafikon s 1.000 pločica koristi eksplicitno zaokruživanje.
- [12: Odnosi](12-visualization-relationships/README.md): 626 opažanja po saveznoj državi/i godini o proizvodnji meda; ukupni zbrojevi i prinos ponderiran brojem pčelinjih zajednica razlikuju se od neponderiranog prosjeka cijena po državama.
- [13: Smislene vizualizacije](13-meaningful-vizualizations/README.md): zajednička vježba s grafom i zadatak.

Zadaci ostaju rad polaznika. Aktivnost u Excelu ručna je vježba pregledavanja grafikona; pokretanjem ovih provjera ne dovršava se.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->