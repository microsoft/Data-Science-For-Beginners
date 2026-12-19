# Vizualizace podílů

|![ Sketchnote vytvořil/a [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/cs/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Vizualizace podílů – _Sketchnote vytvořil/a [@nitya](https://twitter.com/nitya)_ |

V této lekci si znázorníte **podíly**: počty kategorií vydělené celkovým počtem pozorování. Dataset hub Agaricus/Lepiota obsahuje 8 124 hypotetických vzorků s 23 sloupci. Počet řádků nepředstavuje počet různých druhů ani odhad jejich četnosti v přírodě.

Tyto vzorky slouží k výuce analýzy dat, nikoli k rozhodování o tom, zda je skutečná houba bezpečná k jídlu. Porovnáte tři způsoby znázornění částí celku:

- Výsečové grafy 🥧
- Prstencové grafy 🍩
- Waffle grafy 🧇

> 💡 Pomocí příkladů v ggplot2 v této lekci prozkoumejte dataset hub. Repository Microsoftu [Charticulator](https://github.com/microsoft/charticulator) je archivováno; jeho starší výukové materiály nejsou povinnou ani udržovanou součástí výuky.

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Poznejte své houby 🍄

Spusťte R v adresáři této lekce pomocí `ggplot2` a `dplyr` již nainstalovaným; viz [průvodce nastavením a ověřením R](../README.md). Tyto hypotetické vzorky hub slouží k výuce analýzy, nikoli k bezpečné identifikaci hub nebo posouzení jejich jedlosti. Naimportujme je:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Vytiskne se tabulka s užitečnými daty k analýze:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Jedovatá | Vypouklý    | Hladký      | Hnědý     | S otlačeninami | Štiplavý | Volné            | Těsné        | Úzké    | Černý      | Rozšiřující se   | Stejný      | Hladký                   | Hladký                   | Bílý                  | Bílý                  | Částečný   | Bílý      | Jeden         | Převislý   | Černý             | Rozptýlená  | Městské prostředí   |
| Jedlá    | Vypouklý    | Hladký      | Žlutý    | S otlačeninami | Mandlový  | Volné            | Těsné        | Široké     | Černý      | Rozšiřující se   | Kyjovitý       | Hladký                   | Hladký                   | Bílý                  | Bílý                  | Částečný   | Bílý      | Jeden         | Převislý   | Hnědý             | Početné   | Trávy |
| Jedlá    | Zvonkovitý      | Hladký      | Bílý     | S otlačeninami | Anýzový   | Volné            | Těsné        | Široké     | Hnědý      | Rozšiřující se   | Kyjovitý       | Hladký                   | Hladký                   | Bílý                  | Bílý                  | Částečný   | Bílý      | Jeden         | Převislý   | Hnědý             | Početné   | Louky |
| Jedovatá | Vypouklý | Šupinatý | Bílý | S otlačeninami | Štiplavý | Volné | Těsné | Úzké | Hnědý | Rozšiřující se | Stejný | Hladký | Hladký | Bílý | Bílý | Částečný | Bílý | Jeden | Převislý | Černý | Rozptýlená | Městské prostředí |
| Jedlá | Vypouklý | Hladký | Zelený | Bez otlačenin | Žádný | Volné | Nahusto | Široké | Černý | Zužující se | Stejný | Hladký | Hladký | Bílý | Bílý | Částečný | Bílý | Jeden | Pomíjivý | Hnědý | Hojná | Trávy |
| Jedlá | Vypouklý | Šupinatý | Žlutý | S otlačeninami | Mandlový | Volné | Těsné | Široké | Hnědý | Rozšiřující se | Kyjovitý | Hladký | Hladký | Bílý | Bílý | Částečný | Bílý | Jeden | Převislý | Černý | Početné | Trávy |
      
Sloupce popisují kategorie pomocí textu. Chcete-li znázornit podíly, spočítejte řádky v každé kategorii; názvům kategorií nemusíte přiřazovat libovolná čísla. `names()` uvádí názvy sloupců, nikoli jejich datové typy. Ve výchozím nastavení `read.csv()` nahrazuje pomlčky v názvech sloupců tečkami, proto kód používá `cap.color` místo `cap-color`:

```r
names(mushrooms)
```

Výstup:

```output
[1] "class"                    "cap.shape"               
 [3] "cap.surface"              "cap.color"               
 [5] "bruises"                  "odor"                    
 [7] "gill.attachment"          "gill.spacing"            
 [9] "gill.size"                "gill.color"              
[11] "stalk.shape"              "stalk.root"              
[13] "stalk.surface.above.ring" "stalk.surface.below.ring"
[15] "stalk.color.above.ring"   "stalk.color.below.ring"  
[17] "veil.type"                "veil.color"              
[19] "ring.number"              "ring.type"               
[21] "spore.print.color"        "population"              
[23] "habitat"            
```

Seskupte řádky podle sloupce `class` a potom pomocí `n()` spočítejte vzorky v každé skupině:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Vytiskněte nový souhrn `grouped`; původní řádky v `mushrooms` zůstávají k dispozici:

```r
print(grouped)
```


| class | počet |
| --------- | --------- |
| Jedlé | 4208 |
| Jedovaté| 3916 |



Pokud při vytváření popisků kategorií pro třídu dodržíte pořadí uvedené v této tabulce, můžete vytvořit výsečový graf. 

## Výsečové grafy!

Výsečový **graf** rozděluje kruh na výseče úměrné počtům. Obě třídy tvoří jeden celek o 8 124 vzorcích: 51,8 % jedlých a 48,2 % jedovatých. Tabulku ponechte vedle grafu, aby čtenáři nemuseli hodnoty odhadovat podle úhlů výsečí.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Voilà, výsečový graf znázorňující podíly těchto dat podle dvou tříd hub. Je velmi důležité správně určit pořadí popisků, obzvlášť v tomto případě, proto ověřte, v jakém pořadí se vytváří pole popisků!

![výsečový graf](../../../../../translated_images/cs/pie1-wb.685df063673751f4.webp)

## Prstencové grafy!

Vizuálně o něco zajímavější variantou výsečového grafu je prstencový graf, tedy výsečový graf s otvorem uprostřed. Podívejme se na naše data tímto způsobem.

Podívejte se na různá prostředí, kde houby rostou:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Výstup:

| habitat| počet |
| --------- | --------- |
| Trávy    | 2148 |
| Listí| 832 |
| Louky    | 292 |
| Cesty| 1144 |
| Městské prostředí    | 368 |
| Odpad| 192 |
| Les| 3148 |


Zde seskupujete data podle prostředí. Je uvedeno 7 kategorií, proto je použijte jako popisky prstencového grafu:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![prstencový graf](../../../../../translated_images/cs/donut-wb.34e6fb275da9d834.webp)

Tento kód používá pouze ggplot2: skládaný sloupcový graf se v polárních souřadnicích změní na prstenec. Popisky i počty vycházejí ze stejného sloupce habitat.

U sedmi kategorií se počty často snáze porovnávají pomocí vodorovného pruhového grafu s popisky než pomocí výsečí. Tabulku počtů podle prostředí ponechte vedle kteréhokoli grafu, aby hodnoty zůstaly dostupné i bez spoléhání na barvy.

Teď už víte, jak data seskupit a znázornit pomocí výsečového nebo prstencového grafu. Můžete prozkoumat i jiné typy grafů. Vyzkoušejte waffle graf, což je jen jiný způsob znázornění množství.

## Waffle grafy!

Waffle graf znázorňuje podíly jako mřížku čtverců. Můžeme ho vytvořit pomocí již načteného ggplot2, aniž bychom během analýzy instalovali další balíček.

Vyberte část dat, podle které je seskupíte:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Vytvořte waffle graf tak, že vytvoříte popisky a poté seskupíte data:

```r
quotas <- cap_color$count / sum(cap_color$count) * 1000
tile_counts <- floor(quotas)
remaining <- 1000 - sum(tile_counts)
if (remaining > 0) {
  largest <- order(quotas - tile_counts, decreasing=TRUE)[seq_len(remaining)]
  tile_counts[largest] <- tile_counts[largest] + 1
}
tiles <- data.frame(
  x=rep(seq_len(50), 20), y=rep(seq_len(20), each=50),
  color=rep(cap_color$cap.color, tile_counts))
palette <- c(Brown="brown", Buff="tan", Cinnamon="maroon", Green="green",
             Pink="pink", Purple="purple", Red="red", White="whitesmoke", Yellow="yellow")
ggplot(tiles, aes(x, y, fill=color)) +
  geom_tile(color="white") + coord_equal() + theme_void() +
  scale_fill_manual(values=palette) +
  labs(title="Mushroom cap colors — each tile is approximately 0.1%", fill="Cap color")
```

Metoda největších zbytků nejprve rozdělí celé dlaždice a zbývající dlaždice pak přiděluje největším zlomkovým částem. Celkem 1 000 dlaždic představuje 100 %; podíl každé kategorie se od její přesné hodnoty liší o méně než jednu dlaždici. Názvy barev jsou přiřazeny ke kategoriím, nikoli k předpokládanému pořadí.

![waffle graf](../../../../../translated_images/cs/waffle.aaa75c5337735a6e.webp)

Procvičili jste si tři způsoby znázornění částí celku. Než si jeden vyberete, ověřte, že se kategorie nepřekrývají a že jejich počty dávají dohromady uvedený součet. Mějte k dispozici přesné počty a pokud jsou důležitější přesná porovnání než pohled na části celku, použijte pruhový graf.

## 🚀 Výzva

Pomocí ggplot2 porovnejte stejné počty kategorií ve výsečovém a pruhovém grafu. Zachovejte jednotné popisky i barvy kategorií a vysvětlete, ve kterém grafu se snáze porovnávají malé rozdíly.

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Opakování a samostudium

Někdy není zřejmé, kdy použít výsečový, prstencový nebo waffle graf. Přečtěte si k tomuto tématu následující články:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Proveďte další průzkum a zjistěte více o tomto obtížném rozhodování.

## Úkol

[Vyzkoušejte to v Excelu](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->