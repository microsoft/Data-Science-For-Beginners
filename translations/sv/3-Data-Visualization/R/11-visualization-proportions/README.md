# Visualisering av proportioner

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/sv/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualisering av proportioner – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

I den här lektionen får du visualisera **proportioner**: kategoriernas antal dividerat med det totala antalet observationer. Svampdatasetet Agaricus/Lepiota innehåller 8 124 hypotetiska prover med 23 kolumner. Antalet rader är inte ett antal unika arter eller en uppskattning av hur vanliga de är i naturen.

Dessa prover är till för att lära sig dataanalys, inte för att avgöra om en riktig svamp är säker att äta. Du får jämföra tre sätt att visa delar av en helhet:

- Cirkeldiagram 🥧
- Ringdiagram 🍩
- Våffeldiagram 🧇

> 💡 Använd ggplot2-exemplen i den här lektionen för att utforska svampdatasetet. Microsofts [Charticulator-repository](https://github.com/microsoft/charticulator) är arkiverat; de historiska handledningarna ingår inte i någon obligatorisk eller underhållen lärstig.

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Lär känna dina svampar 🍄

Starta R i den här lektionskatalogen med `ggplot2` och `dplyr` redan installerat; se [guiden för R-installation och validering](../README.md). De här hypotetiska svampproverna lär ut analys, inte säker identifiering eller ätlighet. Nu importerar vi dem:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

En tabell skrivs ut med några riktigt bra data att analysera:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Kolumnerna beskriver kategorier med text. Om du vill rita proportioner räknar du raderna i varje kategori; du behöver inte tilldela kategorinamnen godtyckliga tal. `names()` listar kolumnnamnen, inte deras datatyper. Som standard `read.csv()` ändrar bindestreck i kolumnnamn till punkter, vilket är anledningen till att koden använder `cap.color` i stället för `cap-color`:

```r
names(mushrooms)
```

Resultatet är:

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

Gruppera rader efter kolumnen `class` och använd sedan `n()` för att räkna proverna i varje grupp:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Skriv ut den nya sammanfattningen `grouped`; de ursprungliga raderna i `mushrooms` finns fortfarande kvar:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Om du följer ordningen i den här tabellen när du skapar kategorietiketterna för klassen kan du skapa ett cirkeldiagram. 

## Cirkeldiagram!

Ett **cirkeldiagram** delar en cirkel i tårtbitar som är proportionerliga mot antalen. De två klasserna utgör tillsammans en helhet på 8 124 prover: 51,8 % ätliga och 48,2 % giftiga. Ha tabellen bredvid diagrammet så att läsarna slipper uppskatta värden utifrån tårtbitarnas vinklar.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Voilà, ett cirkeldiagram som visar proportionerna i dessa data för de två svampklasserna. Det är särskilt viktigt att etiketterna kommer i rätt ordning, så kontrollera i vilken ordning etikettvektorn skapas!

![cirkeldiagram](../../../../../translated_images/sv/pie1-wb.685df063673751f4.webp)

## Ringdiagram!

Ett något mer visuellt intressant cirkeldiagram är ett ringdiagram, som är ett cirkeldiagram med ett hål i mitten. Vi tittar på våra data med den här metoden.

Ta en titt på de olika livsmiljöerna där svampar växer:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Resultatet är:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Här grupperar du data efter livsmiljö. Det finns 7 angivna, så använd dem som etiketter i ringdiagrammet:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![ringdiagram](../../../../../translated_images/sv/donut-wb.34e6fb275da9d834.webp)

Den här koden använder bara ggplot2: ett staplat kolumndiagram blir en ring i polära koordinater. Etiketterna hämtas från samma habitatkolumn som antalen.

För sju kategorier är ett vågrätt stapeldiagram med etiketter ofta lättare att jämföra än tårtbitar. Ha tabellen med antal per livsmiljö bredvid något av diagrammen så att värdena finns tillgängliga utan att man behöver förlita sig på färger.

Nu när du vet hur du grupperar data och sedan visar dem som ett cirkel- eller ringdiagram kan du utforska andra diagramtyper. Prova ett våffeldiagram, som är ett annat sätt att undersöka mängder.

## Våffeldiagram!

Ett våffeldiagram visar proportioner som ett rutnät av kvadrater. Vi kan skapa det med ggplot2, som redan har lästs in, utan att installera ytterligare ett paket under analysen.

Välj ett segment av data att gruppera:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Skapa ett våffeldiagram genom att skapa etiketter och sedan gruppera data:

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

Metoden med största rest börjar med hela rutor och fördelar sedan de återstående rutorna till de största decimalresterna. De 1 000 rutorna blir tillsammans 100 %; varje kategori avviker från sin exakta andel med mindre än en ruta. Färgnamnen är kopplade till kategorierna, inte till en antagen sorteringsordning.

![våffeldiagram](../../../../../translated_images/sv/waffle.aaa75c5337735a6e.webp)

Du har övat på tre sätt att visa delar av en helhet. Kontrollera att kategorierna inte överlappar och att deras antal summerar till det angivna totalantalet innan du väljer ett diagram. Se till att de exakta antalen finns tillgängliga och använd ett stapeldiagram när precisa jämförelser är viktigare än att visa delar av en helhet.

## 🚀 Utmaning

Använd ggplot2 för att jämföra samma kategorivärden i ett cirkeldiagram och ett stapeldiagram. Använd konsekventa kategorietiketter och färger och förklara vilket diagram som gör det lättare att jämföra små skillnader.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Repetition och självstudier

Ibland är det inte självklart när man ska använda ett cirkel-, ring- eller våffeldiagram. Här är några artiklar att läsa om ämnet:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Gör lite efterforskningar för att hitta mer information om det här svåra valet.

## Uppgift

[Prova i Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->