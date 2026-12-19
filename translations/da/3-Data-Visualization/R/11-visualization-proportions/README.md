# Visualisering af proportioner

|![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/da/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualisering af proportioner – _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

I denne lektion skal du visualisere **proportioner**: kategoritællinger divideret med det samlede antal observationer. Svampedatasættet Agaricus/Lepiota indeholder 8.124 hypotetiske prøver med 23 kolonner. Antallet af rækker er ikke et antal forskellige arter eller et estimat af deres forekomst i naturen.

Disse prøver er til læring af dataanalyse, ikke til at afgøre, om en rigtig svamp er sikker at spise. Du skal sammenligne tre måder at vise dele af en helhed på:

- Cirkeldiagrammer 🥧
- Ringdiagrammer 🍩
- Vaffeldiagrammer 🧇

> 💡 Brug ggplot2-eksemplerne i denne lektion til at udforske svampedatasættet. Microsofts [Charticulator-repository](https://github.com/microsoft/charticulator) er arkiveret; dets historiske vejledninger er ikke en påkrævet eller vedligeholdt læringssti.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Lær dine svampe at kende 🍄

Start R i denne lektionsmappe med `ggplot2` og `dplyr` allerede installeret; se [vejledningen til opsætning og validering af R](../README.md). Disse hypotetiske svampeprøver lærer dig analyse, ikke sikker identifikation eller spiselighed. Lad os importere dem:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Der udskrives en tabel med nogle gode data til analyse:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Kolonnerne beskriver kategorier med tekst. Hvis du vil afbilde proportioner, skal du tælle rækkerne i hver kategori; du behøver ikke tildele kategorinavnene vilkårlige tal. `names()` viser kolonnenavnene, ikke deres datatyper. Som standard `read.csv()` erstatter bindestreger i kolonnenavne med punktummer, og derfor bruger koden `cap.color` i stedet for `cap-color`:

```r
names(mushrooms)
```

Resultatet er:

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

Gruppér rækker efter kolonnen `class` og brug derefter `n()` til at tælle prøverne i hver gruppe:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Udskriv det nye resumé `grouped`; de oprindelige rækker i `mushrooms` er stadig tilgængelige:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Hvis du følger rækkefølgen i denne tabel, når du opretter dine klasseetiketter, kan du lave et cirkeldiagram. 

## Cirkeldiagrammer!

Et **cirkeldiagram** opdeler en cirkel i udsnit, der er proportionale med antallene. De to klasser udgør tilsammen alle 8.124 prøver: 51,8 % spiselige og 48,2 % giftige. Placer tabellen ved siden af diagrammet, så læserne ikke behøver at anslå værdier ud fra udsnittenes vinkler.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Voilà, et cirkeldiagram, der viser proportionerne i disse data fordelt på de to svampeklasser. Det er meget vigtigt at angive etiketterne i den rigtige rækkefølge, især her, så sørg for at kontrollere den rækkefølge, som etiketlisten oprettes i!

![cirkeldiagram](../../../../../translated_images/da/pie1-wb.685df063673751f4.webp)

## Ringdiagrammer!

Et lidt mere visuelt interessant cirkeldiagram er et ringdiagram, som er et cirkeldiagram med et hul i midten. Lad os se på vores data med denne metode.

Se på de forskellige levesteder, hvor svampe vokser:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Resultatet er:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Her grupperer du dine data efter levested. Der er syv angivet, så brug dem som etiketter til dit ringdiagram:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![ringdiagram](../../../../../translated_images/da/donut-wb.34e6fb275da9d834.webp)

Denne kode bruger kun ggplot2: En stablet søjle bliver til en ring i polære koordinater. Etiketterne kommer fra den samme kolonne for levested som antallene.

For syv kategorier er et mærket vandret søjlediagram ofte lettere at sammenligne end udsnit. Behold tabellen med antallene for levesteder ved siden af et af diagrammerne, så værdierne fortsat er tilgængelige uden at skulle støtte sig til farverne.

Nu hvor du ved, hvordan du grupperer dine data og viser dem som et cirkel- eller ringdiagram, kan du udforske andre diagramtyper. Prøv et vaffeldiagram, som blot er en anden måde at udforske mængder på.

## Vaffeldiagrammer!

Et vaffeldiagram viser proportioner som et gitter af firkanter. Vi kan lave det med ggplot2, som allerede er indlæst, uden at installere en anden pakke under analysen.

Vælg et udsnit af dine data, som du vil gruppere:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Lav et vaffeldiagram ved at oprette etiketter og derefter gruppere dine data:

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

Metoden med største rest starter med hele felter og fordeler derefter de resterende felter til de største brøkdele. De 1.000 felter udgør tilsammen 100 %; hver kategori afviger fra sin præcise andel med mindre end ét felt. Farvenavnene er knyttet til kategorierne, ikke til en antaget sorteringsrækkefølge.

![vaffeldiagram](../../../../../translated_images/da/waffle.aaa75c5337735a6e.webp)

Du har øvet dig i tre måder at vise dele af en helhed på. Før du vælger en af dem, skal du kontrollere, at kategorierne ikke overlapper, og at deres antal summerer til det angivne totalantal. Sørg for, at de nøjagtige antal er tilgængelige, og brug et søjlediagram, når præcise sammenligninger er vigtigere end at vise dele af en helhed.

## 🚀 Udfordring

Brug ggplot2 til at sammenligne antallene for de samme kategorier i et cirkeldiagram og et søjlediagram. Sørg for, at kategorietiketter og farver er ens, og forklar, hvilket diagram der gør små forskelle lettere at sammenligne.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Gennemgang og selvstudium

Det er ikke altid oplagt, hvornår man skal bruge et cirkel-, ring- eller vaffeldiagram. Her er nogle artikler om emnet:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Undersøg emnet for at finde flere oplysninger om denne vanskelige beslutning.

## Opgave

[Prøv det i Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->