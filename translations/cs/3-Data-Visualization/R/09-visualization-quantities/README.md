# Vizualizace množství

|![Obrázkové poznámky shrnující způsoby vizualizace množství](../../../../../translated_images/cs/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Vizualizace množství – _Obrázkové poznámky: [@nitya](https://twitter.com/nitya)_ |

V této lekci použijete R k porovnání měření a spočítání kategorií v datové sadě druhů ptáků z Minnesoty. Každý ze 443 řádků popisuje druh, nikoli jednotlivého ptáka nebo průzkum populace. Prozkoumáte také podezřelá měření, místo abyste předpokládali, že připravená datová sada neobsahuje chyby.

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Prozkoumejte rozpětí křídel pomocí ggplot2

Vynikající knihovnou pro vytváření jednoduchých i propracovaných grafů a diagramů různých druhů je [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Obecně tvorba grafů pomocí těchto knihoven zahrnuje výběr částí datového rámce, na které se chcete zaměřit, provedení potřebných transformací dat, přiřazení hodnot osám x a y, rozhodnutí o typu grafu a jeho následné zobrazení.

`ggplot2` se řídí principy [Grammar of Graphics](https://en.wikipedia.org/wiki/Ggplot2): způsobu, jak popsat graf pomocí dat, vizuálních mapování a vrstev. **Estetické mapování** propojuje sloupec s vizuální vlastností, například vodorovnou polohou nebo barvou. **Geometrie** určuje prvky, které se mají vykreslit, například body, čáry nebo sloupce.

> ✅ Graf = data + estetika + geometrie
>
> - Data označují datovou sadu
> - Estetika určuje proměnné, které se mají zkoumat (proměnné x a y)
> - Geometrie označuje typ grafu (čárový graf, sloupcový graf atd.)

Vyberte nejvhodnější geometrii (typ grafu) podle svých dat a příběhu, který chcete grafem vyprávět. 

> - Pro analýzu trendů v čase: čárový graf
> - Pro porovnání hodnot kategorií: pruhový nebo sloupcový graf
> - Pro zobrazení vztahu částí k celku: koláčový graf
> - Pro zobrazení rozdělení číselných hodnot: histogram nebo krabicový graf
> - Pro zobrazení vztahů mezi dvěma měřeními: bodový graf

✅ Můžete se také podívat na tento názorný [tahák](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) pro ggplot2.

## Vytvořte čárový graf hodnot rozpětí ptačích křídel

Otevřete konzoli R, nastavte adresář této lekce jako pracovní adresář a importujte datovou sadu. Než začnete, připravte prostředí R s balíčky `ggplot2` a `dplyr` ze zdroje balíčků schváleného vaší institucí. Žádný z příkladů balíčky neinstaluje; viz [pokyny k ověření prostředí R](../README.md).
> Poznámka: Datová sada je uložena v kořenovém adresáři tohoto repozitáře ve složce `/data` .

Importujme datovou sadu a prohlédněme si její první řádky. Funkce R `head()` standardně zobrazuje šest řádků; následující tabulka je pětiřádkový výňatek.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

Na začátku dat se nachází kombinace textu a čísel:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Husička podzimní | Dendrocygna autumnalis | Kachny/Husy/Vodní ptáci | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Husička plavá       | Dendrocygna bicolor    | Kachny/Husy/Vodní ptáci | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Husa sněžní                   | Anser caerulescens     | Kachny/Husy/Vodní ptáci | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Husa Rossova                 | Anser rossii           | Kachny/Husy/Vodní ptáci | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Husa běločelá  | Anser albifrons        | Kachny/Husy/Vodní ptáci | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Vykresleme maximální hodnoty rozpětí křídel. Délky a rozpětí křídel jsou považovány za hodnoty v centimetrech (cm), tělesná hmotnost za hodnoty v gramech (g); podezřelé hodnoty prozkoumáme níže.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Zde načtete již nainstalovaný balíček `ggplot2` pomocí `library("ggplot2")`. `ggplot()` určuje datovou sadu a proměnné na osách; `geom_line()` přidává čáru. Názvy ptáků netvoří časovou řadu, takže tato první čára slouží k průzkumu hodnot, nikoli jako důkaz trendu.

![MaxWingspan-lineplot](../../../../../translated_images/cs/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Čeho si okamžitě všimnete? Zdá se, že existuje alespoň jedna odlehlá hodnota – to je tedy rozpětí křídel! Rozpětí křídel přes 2000 centimetrů odpovídá více než 20 metrům – potulují se snad po Minnesotě pterodaktylové? Pojďme to prozkoumat.

Tato neobvyklá měření byste mohli vyhledat seřazením v Excelu. Zde je dále prozkoumejte přímo v grafu; neopravujte je bez ověření zdroje a jednotek.

Přidejte na osu x popisky, které ukážou, o jaké ptáky jde:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Úhel určíme v `theme` a popisky os x a y určíme pomocí `xlab()` a `ylab()` . Pomocí `ggtitle()` pojmenujeme graf/diagram.

![MaxWingspan-lineplot-improved](../../../../../translated_images/cs/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

I když jsou popisky otočeny o 45 stupňů, je jich příliš mnoho na to, aby se daly číst. Zkusme jinou strategii: označíme pouze odlehlé hodnoty a umístíme popisky přímo do grafu. K vytvoření většího prostoru pro popisky můžete použít bodový graf:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Co se tu děje? Použili jste funkci `geom_point()` k vykreslení bodů. Díky tomu jste přidali popisky ptáků, jejichž `MaxWingspan > 500` , a také jste skryli popisky na ose x, aby byl graf přehlednější. 

Co jste zjistili?

![MaxWingspan-scatterplot](../../../../../translated_images/cs/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filtrujte data

Orel bělohlavý a raroh prériový mají zaznamenána neobvykle velká rozpětí křídel. **Odlehlá hodnota** je hodnota vzdálená od většiny ostatních hodnot; může odrážet nesoulad jednotek, chybu při záznamu nebo skutečné pozorování. Samotný graf nám neřekne, o kterou možnost jde. Vytvořte samostatný datový rámec s rozpětími křídel menšími než 500 cm, abyste mohli porovnat zbývající hodnoty:

```r
birds_filtered <- subset(birds, MaxWingspan < 500)

ggplot(data=birds_filtered, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  ylab("Wingspan (CM)") +
  xlab("Birds") +
  ggtitle("Max Wingspan in Centimeters") + 
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) +
  theme(axis.text.x=element_blank(), axis.ticks.x=element_blank())
```

Pro tuto ilustraci rozpětí křídel jsme vytvořili samostatný datový rámec `birds_filtered` . Původní data `birds` zachovejte pro počítání a další měření: podezřelé rozpětí křídel nezneplatňuje kategorii ani hmotnost ptáka. Před opravou nebo odstraněním pozorování ověřte jednotky ve zdroji.

![MaxWingspan-scatterplot-improved](../../../../../translated_images/cs/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Nyní, když lze zbývající rozpětí křídel snadněji porovnat, se vraťte k úplné datové sadě a prozkoumejte další otázky.

Čárové a bodové grafy sice mohou zobrazovat informace o hodnotách dat a jejich rozdělení, chceme se však zamyslet nad hodnotami obsaženými v této datové sadě. Mohli byste vytvořit vizualizace, které odpovědí na následující otázky týkající se počtů:

> - Kolik uvedených druhů patří do jednotlivých kategorií ptáků?
> - Kolik uvedených druhů má jednotlivé zaznamenané stupně ohrožení?
> - Kolik uvedených druhů patří do jednotlivých rodů nebo řádů (skupin biologické klasifikace)?

## Prozkoumejte sloupcové grafy

Sloupcové grafy jsou praktické, když potřebujete zobrazit skupiny dat. Prozkoumejme kategorie ptáků v této datové sadě a zjistěme, která obsahuje nejvíce druhů.
Spočítejme druhy v původní datové sadě. Neskládejte délky, hmotnosti a rozpětí křídel na sebe: jejich různé jednotky nelze smysluplně sčítat.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Pomocí [funkce balíčku dplyr `count()` lze](https://dplyr.tidyverse.org/reference/count.html) získat jeden řádek pro každou kategorii. `geom_col()` používá tyto počty jako výšky sloupců. Jejich součet odpovídá všem 443 druhům.

Názvy kategorií se na vodorovné ose tísní. Můžeme je učinit čitelnějšími, aniž bychom změnili počty.

Protože je kategorií mnoho, umístěte jejich popisky na svislou osu a použijte vodorovné pruhy:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` počítá řádky pro každou kategorii a `sort = TRUE` řadí počty od největšího po nejmenší. Nastavení úrovní faktoru zachová toto pořadí kategorií v grafu. `coord_flip()` prohodí osy a vytvoří vodorovné pruhy.

![category-length](../../../../../translated_images/cs/category-length.7e34c296690e85d6.webp)

Kategorie Kachny/Husy/Vodní ptáci má nejvíce uvedených druhů: 45. To neznamená, že obsahuje nejvíce jednotlivých ptáků v Minnesotě; datová sada početnost neměří. Vedle grafu uveďte `birds_count` jako tabulku, aby čtenáři mohli zjistit přesné hodnoty, aniž by se museli spoléhat na obrázek.

✅ Vyzkoušejte v této datové sadě i další počty. Překvapilo vás něco?

## Porovnávání dat

Vytvořením nových os můžete vyzkoušet různá porovnání seskupených dat. Zkuste porovnat hodnotu MaxLength ptáků podle kategorií:

```r
birds_grouped <- birds %>%
  group_by(Category) %>%
  summarise(
  MaxLength = max(MaxLength, na.rm = T),
  MinLength = min(MinLength, na.rm = TRUE),
  .groups = "drop"
           ) %>%
  arrange(Category)
  
ggplot(birds_grouped,aes(Category,MaxLength))+geom_bar(stat="identity")+coord_flip()
```

Shrneme původní data `birds` podle `Category`: největší maximální a nejmenší minimální délku v každé kategorii v centimetrech. Tyto dva extrémy mohou patřit různým druhům; nejde o rozsah délky jednoho ptáka.

![porovnávání dat](../../../../../translated_images/cs/comparingdata.f486a450d61c7ca5.webp)

Porovnejte hodnoty s tím, co o těchto ptácích očekáváte, ale než výsledek přijmete, zkontrolujte tabulku. Graf, který vypadá věrohodně, není důkazem správnosti podkladových měření.

Zajímavější sloupcové vizualizace můžete vytvořit překrytím dat. Překryjme minimální a maximální délku v dané kategorii ptáků:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![překryté hodnoty](../../../../../translated_images/cs/superimposed-values.5363f0705a1da416.webp)

Modrý pruh ukazuje největší zaznamenanou maximální délku v kategorii; oranžový ukazuje nejmenší minimální délku. Pruhy se překrývají, nesčítají se. Uveďte tyto hodnoty v tabulce a vysvětlete barvy, aby čtenáři nemuseli význam obou pruhů odhadovat.

## 🚀 Výzva

Tato datová sada ptáků nabízí množství informací o různých typech ptáků v určitém ekosystému. Prohledejte internet a zjistěte, zda najdete další datové sady zaměřené na ptáky. Procvičte si tvorbu grafů o těchto ptácích a objevte skutečnosti, které jste dosud neznali.

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Opakování a samostudium

Použili jste `ggplot2` k vizualizaci množství. Pro dobrovolné procvičení prozkoumejte jinou vizualizační knihovnu, například [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) nebo [Plotly](https://github.com/plotly/plotly.R#readme), a porovnejte, jak zobrazuje stejná data.

## Zadání

[Čárové, bodové a sloupcové grafy](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->