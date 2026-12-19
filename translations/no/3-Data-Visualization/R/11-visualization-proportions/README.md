# Visualisering av proporsjoner

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/no/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Visualisering av proporsjoner – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

I denne leksjonen skal du visualisere **proporsjoner**: antall observasjoner i hver kategori delt på det totale antallet observasjoner. Soppdatasettet Agaricus/Lepiota inneholder 8 124 hypotetiske prøver med 23 kolonner. Antall rader er ikke et mål på antall distinkte arter eller et estimat på hvor tallrike de er i naturen.

Disse prøvene er til læring i dataanalyse, ikke til å avgjøre om en ekte sopp er trygg å spise. Du skal sammenligne tre måter å vise deler av en helhet på:

- Sektordiagrammer 🥧
- Smultringdiagrammer 🍩
- Vaffeldiagrammer 🧇

> 💡 Bruk ggplot2-eksemplene i denne leksjonen til å utforske soppdatasettet. Microsofts [Charticulator-repositorium](https://github.com/microsoft/charticulator) er arkivert. De historiske veiledningene er ikke en påkrevd eller vedlikeholdt læringssti.

## [Quiz før leksjonen](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Bli kjent med soppene dine 🍄

Start R i leksjonsmappen med `ggplot2` og `dplyr` allerede installert; se [veiledningen for oppsett og validering av R](../README.md). Disse hypotetiske soppprøvene brukes til å lære analyse, ikke trygg identifisering eller spiselighet. La oss importere dem:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Det skrives ut en tabell med noen flotte data å analysere:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Kolonnene beskriver kategorier med tekst. For å plotte proporsjoner teller du radene i hver kategori; du trenger ikke tilordne vilkårlige tall til kategorinavnene. `names()` viser kolonnenavnene, ikke datatypene deres. Som standard `read.csv()` endrer bindestreker i kolonnenavn til punktum, og derfor bruker koden `cap.color` i stedet for `cap-color`:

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

Grupper rader etter kolonnen `class` og bruk deretter `n()` til å telle prøvene i hver gruppe:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Skriv ut det nye sammendraget `grouped`; de opprinnelige radene i `mushrooms` er fortsatt tilgjengelige:

```r
print(grouped)
```


| klasse | antall |
| --------- | --------- |
| Spiselig | 4208 |
| Giftig| 3916 |



Hvis du følger rekkefølgen i denne tabellen når du oppretter klasseetikettene, kan du lage et sektordiagram. 

## Sektordiagram!

Et **sektordiagram** deler en sirkel inn i sektorer som er proporsjonale med antallene. De to klassene utgjør til sammen 8 124 prøver: 51,8 % spiselige og 48,2 % giftige. Ha tabellen ved siden av diagrammet, slik at leserne slipper å anslå verdiene ut fra sektorvinklene.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Voilà, et sektordiagram som viser proporsjonene i disse dataene for de to soppklassene. Det er svært viktig at etikettene kommer i riktig rekkefølge, særlig her, så pass på å kontrollere rekkefølgen som etikettlisten bygges opp i!

![sektordiagram](../../../../../translated_images/no/pie1-wb.685df063673751f4.webp)

## Smultringdiagrammer!

Et noe mer visuelt interessant sektordiagram er et smultringdiagram, som er et sektordiagram med et hull i midten. La oss se på dataene våre med denne metoden.

Ta en titt på de ulike habitatene der sopp vokser:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Resultatet er:

| habitat| antall |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Her grupperer du dataene etter habitat. Det er oppført 7, så bruk dem som etiketter i smultringdiagrammet:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![smultringdiagram](../../../../../translated_images/no/donut-wb.34e6fb275da9d834.webp)

Denne koden bruker bare ggplot2: en stablet kolonne blir en ring i polare koordinater. Etikettene hentes fra den samme habitatkolonnen som antallene.

For sju kategorier er et vannrett stolpediagram med etiketter ofte enklere å sammenligne enn sektorer. Ha habitatantallene i en tabell ved siden av begge diagrammene, slik at verdiene fortsatt er tilgjengelige uten at man må støtte seg på farger.

Nå som du vet hvordan du grupperer dataene og viser dem som et sektor- eller smultringdiagram, kan du utforske andre diagramtyper. Prøv et vaffeldiagram, som er en annen måte å utforske mengder på.

## Vaffeldiagrammer!

Et vaffeldiagram viser proporsjoner som et rutenett av firkanter. Vi kan lage det med ggplot2, som allerede er lastet inn, uten å installere en annen pakke under analysen.

Velg et segment av dataene dine som skal grupperes:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Lag et vaffeldiagram ved å opprette etiketter og deretter gruppere dataene:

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

Metoden med største rest starter med hele ruter og fordeler deretter de resterende rutene til de største brøkdelene. De 1 000 rutene utgjør til sammen 100 %; hver kategori avviker fra sin nøyaktige andel med mindre enn én rute. Fargenavnene er knyttet til kategoriene, ikke til en antatt sorteringsrekkefølge.

![vaffeldiagram](../../../../../translated_images/no/waffle.aaa75c5337735a6e.webp)

Du har øvd på tre måter å vise deler av en helhet på. Før du velger én, må du kontrollere at kategoriene ikke overlapper, og at antallene deres summerer seg til den oppgitte totalen. Sørg for at de nøyaktige antallene er tilgjengelige, og bruk et stolpediagram når presise sammenligninger er viktigere enn å vise deler av en helhet.

## 🚀 Utfordring

Bruk ggplot2 til å sammenligne antallene i de samme kategoriene i et sektordiagram og et stolpediagram. Bruk konsekvente kategorietiketter og farger, og forklar hvilket diagram som gjør små forskjeller enklere å sammenligne.

## [Quiz etter leksjonen](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Repetisjon og selvstudium

Det er ikke alltid opplagt når man bør bruke sektor-, smultring- eller vaffeldiagram. Her er noen artikler du kan lese om emnet:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Undersøk saken nærmere for å finne mer informasjon om dette vanskelige valget.

## Oppgave

[Prøv det i Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->