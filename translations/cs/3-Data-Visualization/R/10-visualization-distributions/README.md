# Vizualizace rozložení

|![Sketchnote shrnující rozložení a histogramy](../../../../../translated_images/cs/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Vizualizace rozložení – _sketchnote od [@nitya](https://twitter.com/nitya)_ |

V předchozí lekci jste prozkoumali podezřelé hodnoty rozpětí křídel a porovnali délky jednotlivých kategorií ptáků. Zde se podíváte na rozložení naměřených hodnot napříč uvedenými druhy. Podezřelá hodnota si zaslouží prověření; odlehlá hodnota nemusí být automaticky chybou.

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Prozkoumejte datovou sadu ptáků

Dalším způsobem, jak se ponořit do dat, je podívat se na jejich rozložení, tedy na to, jak jsou data uspořádána podél osy. Možná byste například chtěli zjistit obecné rozložení maximálního rozpětí křídel nebo maximální tělesné hmotnosti ptáků z Minnesoty v této datové sadě. 

V tomto adresáři lekce spusťte R s `ggplot2` již nainstalovaným (viz [příručka k nastavení a ověření R](../README.md)). Pro histogramy tělesné hmotnosti ponechte všechny ptáky: filtr pouze podle rozpětí křídel z lekce 09 se na hmotnost nevztahuje.

```r
library(ggplot2)

birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")

birds_filtered <- birds
head(birds_filtered)
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | kachnička černobřichá | Dendrocygna autumnalis | Kachny/Husy/Vodní ptáci | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | kachnička rezavá       | Dendrocygna bicolor    | Kachny/Husy/Vodní ptáci | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | berneška sněžní                   | Anser caerulescens     | Kachny/Husy/Vodní ptáci | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | berneška Rossova                 | Anser rossii           | Kachny/Husy/Vodní ptáci | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | husa běločelá  | Anser albifrons        | Kachny/Husy/Vodní ptáci | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Rozložení dat můžete obecně rychle zkontrolovat pomocí bodového grafu, stejně jako v předchozí lekci:

```r
ggplot(data=birds_filtered, aes(x=Order, y=MaxLength,group=1)) +
  geom_point() +
  ggtitle("Max Length per order") + coord_flip()
```

![maximální délka podle řádu](../../../../../translated_images/cs/max-length-per-order.e5b283d952c78c12.webp)

Každý bod představuje maximální délku jednoho druhu v centimetrech, rozdělenou podle biologického řádu. Chcete-li zjistit, kolik druhů spadá do jednotlivých rozsahů měřené veličiny, použijte histogram.

## Práce s histogramy

A **histogram** rozděluje číselné hodnoty do intervalů zvaných **koše**, a poté počítá pozorování v každém intervalu. Na rozdíl od sloupcového grafu pojmenovaných kategorií se jeho vodorovná osa řídí číselnou stupnicí. V ggplot2 tyto sloupce vykresluje `geom_histogram()` Zde každý řádek počítá jeden druh, nikoli jednoho jednotlivého ptáka.

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=10)+labs(x="Maximum body mass (g)", y="Number of species")
```

![rozložení v celé datové sadě](../../../../../translated_images/cs/distribution-over-the-entire-dataset.d22afd3fa96be854.webp)

Většina uvedených druhů má maximální tělesnou hmotnost nižší než 2 000 g. Zkuste místo 10 použít 30 košů a zobrazit podrobnější rozložení. Volba košů mění graf, nikoli podkladová pozorování:

```r
ggplot(data = birds_filtered, aes(x = MaxBodyMass)) +
  geom_histogram(bins=30)+labs(x="Maximum body mass (g)", y="Number of species")
```

![rozložení-30košů](../../../../../translated_images/cs/distribution-30bins.6a3921ea7a421bf7.webp)

Celé rozložení je **zešikmené doprava**: většina pozorování leží u nižších hodnot a směrem k vyšším hmotnostem se táhne dlouhý ocas. Chcete-li zkoumat menší druhy, vyberte jejich podmnožinu – filtr ale jasně popište, protože nový graf už nezobrazuje všechny druhy.

Vyfiltrujte data tak, aby zůstali pouze ptáci s maximální tělesnou hmotností větší než 1 a menší než 60 gramů, a zobrazte 40 `bins`:

```r
birds_filtered_1 <- subset(birds_filtered, MaxBodyMass > 1 & MaxBodyMass < 60)
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_histogram(bins=40)+labs(x="Maximum body mass (g)", y="Number of species")
```

![filtrovaný histogram](../../../../../translated_images/cs/filtered-histogram.6bf5d2bfd8253322.webp)

✅ Chcete-li se vrátit ke všem 443 druhům, použijte `data=birds` místo `data=birds_filtered_1`. Ponechte `aes(x=MaxBodyMass)` pro výběr stejné veličiny.

Histogram nabízí také několik pěkných vylepšení barev a popisků, která můžete vyzkoušet:

Dvourozměrný **histogram** rozděluje dvě číselné osy do obdélníkových košů. Barva každého obdélníku ukazuje počet pozorování spadajících do dané dvojice rozsahů. Porovnejte maximální tělesnou hmotnost v gramech s maximální délkou v centimetrech:

```r
ggplot(data=birds_filtered_1, aes(x=MaxBodyMass, y=MaxLength) ) +
  geom_bin2d() +scale_fill_continuous(type = "viridis")
```

Barevná stupnice udává počty druhů, nikoli sílu korelace. Prohlédněte si, kde se pozorování shlukují, a poté ověřte, zda se zdánlivý vztah udrží při různých volbách košů.

![2D graf](../../../../../translated_images/cs/2d-plot.c504786f439bd7eb.webp)

Histogramy se pro číselná data ve výchozím nastavení dobře hodí. Co když potřebujete zobrazit rozložení podle textových údajů? 

## Prozkoumejte rozložení v datové sadě pomocí textových údajů 

Tato datová sada obsahuje také užitečné informace o kategorii ptáka, jeho rodu, druhu a čeledi, stejně jako o jeho stavu z hlediska ochrany. Podívejme se podrobněji na tyto informace o ochraně. Jaké je rozložení ptáků podle jejich stavu z hlediska ochrany?

> ✅ V datové sadě se k popisu stavu z hlediska ochrany používá několik zkratek. Tyto zkratky pocházejí ze seznamu [kategorií Červeného seznamu IUCN](https://www.iucnredlist.org/), organizace, která eviduje stav druhů.
> 
> - CR: kriticky ohrožený
> - EN: ohrožený
> - EX: vyhynulý
> - LC: málo dotčený
> - NT: téměř ohrožený
> - VU: zranitelný

Seskupte minimální rozpětí křídel podle stavu z hlediska ochrany a použijte společné hranice košů. Skládaný histogram přičítá počty svisle; překryvný histogram vykresluje průhledné sloupce přes sebe, aniž by sčítal jejich výšky. Ponechte původní kódy stavů a popisky přiřazujte podle názvu, nikoli podle jejich náhodného pořadí.

```r
status_labels <- c(EX="Extinct", CR="Critically Endangered", EN="Endangered",
                   NT="Near Threatened", VU="Vulnerable", LC="Least Concern")
status_colors <- c(EX="red", CR="orange", EN="gold", NT="green", VU="blue", LC="grey")
bin_edges <- seq(min(birds_filtered_1$MinWingspan), max(birds_filtered_1$MinWingspan), length.out=21)
ggplot(data=birds_filtered_1, aes(x = MinWingspan, fill = ConservationStatus)) +
  geom_histogram(position="stack", breaks=bin_edges) +
  scale_fill_manual(name="Conservation status", values=status_colors, labels=status_labels) +
  labs(x="Minimum wingspan (cm)", y="Number of species")
```

![rozpětí křídel a stav ochrany](../../../../../translated_images/cs/wingspan-conservation-collation.4024e9aa6910866a.webp)

Podmnožina 193 druhů obsahuje LC=179, NT=10, VU=3 a EN=1. Surové počty odrážejí především skupinu LC; nedokazují, že rozpětí křídel předpovídá stav z hlediska ochrany. Historické obrázky zobrazují starší verze; použijte popisky se společnými intervaly a součty z aktuálního kódu.

## Grafy hustoty

Odhad **jaderné hustoty (KDE)** vykresluje hladký odhad číselného rozložení. Svislá osa představuje hustotu pravděpodobnosti, nikoli počet: plocha pod normalizovanou křivkou je 1. To nesouvisí s hustotou populace ptáků, pro jejíž výpočet by byly potřeba počty jednotlivých ptáků na jednotku plochy.

Pomocí `geom_density()` odhadněte rozložení minimálního rozpětí křídel:

```r
ggplot(data = birds_filtered_1, aes(x = MinWingspan)) + 
  geom_density()
```

![graf hustoty](../../../../../translated_images/cs/density-plot.675ccf865b76c690.webp)

Křivka shrnuje stejná pozorování minimálního rozpětí křídel jako histogram, ale její výška se nedá přímo porovnávat s výškou sloupce udávajícího počet. Vyhlazení může skrýt strukturu nebo přesahovat platné meze měření. Nyní odhadněte rozložení maximální tělesné hmotnosti z jejích pozorování:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density()
```

![hustota tělesné hmotnosti](../../../../../translated_images/cs/bodymass-smooth.d31ce526d82b0a1f.webp)

Šířka **pásma** řídí vyhlazení. Menší hodnota `adjust` odhalí více místních odchylek; větší hodnota vyhlazuje více. Žádné nastavení není automaticky přesnější:

```r
ggplot(data = birds_filtered_1, aes(x = MaxBodyMass)) + 
  geom_density(adjust = 1/5)
```

![méně vyhlazená tělesná hmotnost](../../../../../translated_images/cs/less-smooth-bodymass.10f4db8b683cc17d.webp)

✅ Přečtěte si o dostupných parametrech tohoto typu grafu a vyzkoušejte si je!

Porovnejte rozložení tělesné hmotnosti podle biologického řádu. Křivka každé skupiny má plochu 1, takže porovnáváte tvary, nikoli velikosti skupin. Vedle grafu uveďte tabulku počtů, aby bylo zřejmé, kolik dat každou křivku podkládá:

```r
density_groups <- split(birds_filtered_1, birds_filtered_1$Order)
density_groups <- Filter(function(group) nrow(group) >= 5 &&
                           length(unique(group$MaxBodyMass)) > 1, density_groups)
density_birds <- do.call(rbind, density_groups)
ggplot(data=density_birds,aes(x = MaxBodyMass, fill = Order)) +
  geom_density(alpha=0.5)
```

Křivka hustoty se vykreslí pouze pro skupiny s alespoň pěti různými pozorovanými hodnotami. Toto didaktické omezení zabraňuje prokládání hladké křivky jediným pozorováním; nejde o statistickou záruku. Malé skupiny raději prozkoumejte pomocí bodů.
![tělesná hmotnost podle řádu](../../../../../translated_images/cs/bodymass-per-order.9d2b065dd931b928.webp)

## 🚀 Výzva

Najděte příklady histogramů používaných v jiném oboru. Jaká veličina je vykreslena, co počítá každý koš a jak šířka košů ovlivňuje interpretaci? Složitější graf není automaticky užitečnější.

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Opakování a samostudium

Použili jste `ggplot2` k porovnání číselných rozložení. Pro další procvičení prozkoumejte `geom_density_2d()`, který vykresluje vrstevnice odhadnuté hustoty pro dvě číselné proměnné. Přečtěte si [dokumentaci](https://ggplot2.tidyverse.org/reference/geom_density_2d.html) a porovnejte vrstevnice s bodovým grafem stejných pozorování.

## Zadání

[Uplatněte své dovednosti](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->