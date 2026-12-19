# Proporties visualiseren

|![ Schetsnotitie door [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/nl/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Proporties visualiseren - _Schetsnotitie door [@nitya](https://twitter.com/nitya)_ |

In deze les visualiseer je **proporties**: categorietellingen gedeeld door het totale aantal waarnemingen. De Agaricus/Lepiota-paddenstoelendataset bevat 8.124 hypothetische voorbeelden met 23 kolommen. Het aantal rijen is geen telling van unieke soorten en ook geen schatting van hun hoeveelheid in de natuur.

Deze voorbeelden zijn bedoeld om data-analyse te leren, niet om te bepalen of een echte paddenstoel veilig is om te eten. Je vergelijkt drie manieren om delen van een geheel weer te geven:

- Cirkeldiagrammen 🥧
- Donutdiagrammen 🍩
- Wafeldiagrammen 🧇

> 💡 Gebruik de ggplot2-voorbeelden in deze les om de paddenstoelendataset te verkennen. Microsoft's [Charticulator-repository](https://github.com/microsoft/charticulator) is gearchiveerd; de historische tutorials zijn geen vereist of onderhouden leertraject.

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Leer je paddenstoelen kennen 🍄

Start R in de map van deze les met `ggplot2` en `dplyr` al geïnstalleerd; zie de [handleiding voor R-installatie en validatie](../README.md). Deze hypothetische paddenstoelenvoorbeelden dienen om analyses te leren, niet om paddenstoelen veilig te identificeren of hun eetbaarheid vast te stellen. Laten we ze importeren:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Er wordt een tabel afgedrukt met interessante gegevens voor analyse:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
De kolommen beschrijven categorieën met tekst. Om proporties te tekenen, tel je de rijen in elke categorie; je hoeft geen willekeurige getallen aan categorienamen toe te wijzen. `names()` geeft de kolomnamen weer, niet de gegevenstypen. Standaard `read.csv()` worden koppeltekens in kolomnamen vervangen door punten. Daarom gebruikt de code `cap.color` in plaats van `cap-color`:

```r
names(mushrooms)
```

De uitvoer is:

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

Groepeer rijen op de kolom `class` en gebruik vervolgens `n()` om de voorbeelden in elke groep te tellen:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Druk de nieuwe samenvatting af `grouped`; de oorspronkelijke rijen in `mushrooms` blijven beschikbaar:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Als je de volgorde uit deze tabel aanhoudt bij het maken van categorielabels voor de klasse, kun je een cirkeldiagram maken. 

## Cirkeldiagrammen!

Een **cirkeldiagram** verdeelt een cirkel in taartpunten die evenredig zijn aan de tellingen. De twee klassen vormen samen één geheel van 8.124 voorbeelden: 51,8% eetbaar en 48,2% giftig. Houd de tabel naast de grafiek, zodat lezers de waarden niet uit de hoeken van de taartpunten hoeven te schatten.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Voilà, een cirkeldiagram dat de verhoudingen in deze gegevens voor deze twee paddenstoelklassen laat zien. Het is heel belangrijk dat de labels in de juiste volgorde staan, vooral hier. Controleer dus de volgorde waarin de labelarray wordt opgebouwd!!

![cirkeldiagram](../../../../../translated_images/nl/pie1-wb.685df063673751f4.webp)

## Donutdiagrammen!

Een donutdiagram is een visueel iets interessanter cirkeldiagram met een gat in het midden. Laten we onze gegevens met deze methode bekijken.

Bekijk de verschillende leefgebieden waar paddenstoelen groeien:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

De uitvoer is:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Hier groepeer je je gegevens op leefgebied. Er zijn er 7 vermeld, dus gebruik die als labels voor je donutdiagram:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![donutdiagram](../../../../../translated_images/nl/donut-wb.34e6fb275da9d834.webp)

Deze code gebruikt alleen ggplot2: een gestapelde kolom wordt een ring in poolcoördinaten. De labels en tellingen zijn afkomstig uit dezelfde kolom met leefgebieden.

Bij zeven categorieën is een horizontaal staafdiagram met labels vaak gemakkelijker te vergelijken dan taartpunten. Houd de tabel met tellingen per leefgebied naast een van beide grafieken, zodat de waarden beschikbaar blijven zonder op kleur te hoeven vertrouwen.

Nu je weet hoe je je gegevens groepeert en ze vervolgens als cirkel- of donutdiagram weergeeft, kun je andere soorten grafieken verkennen. Probeer een wafeldiagram: dat is gewoon een andere manier om hoeveelheden te bekijken.

## Wafeldiagrammen!

Een wafeldiagram geeft proporties weer als een raster van vierkantjes. We kunnen het maken met ggplot2, dat al is geladen, zonder tijdens de analyse nog een pakket te installeren.

Selecteer een deel van je gegevens om te groeperen:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Maak een wafeldiagram door labels te maken en vervolgens je gegevens te groeperen:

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

De methode van de grootste rest begint met hele tegels en wijst de overgebleven tegels vervolgens toe aan de grootste fracties. De 1.000 tegels vormen samen 100%; het verschil tussen elke categorie en het exacte aandeel is minder dan één tegel. Kleurnamen zijn gekoppeld aan de categorieën, niet aan een veronderstelde sorteervolgorde.

![wafeldiagram](../../../../../translated_images/nl/waffle.aaa75c5337735a6e.webp)

Je hebt drie manieren geoefend om delen van een geheel weer te geven. Controleer voordat je er een kiest of de categorieën elkaar niet overlappen en of hun tellingen samen het vermelde totaal vormen. Houd de exacte aantallen beschikbaar en gebruik een staafdiagram wanneer nauwkeurige vergelijkingen belangrijker zijn dan een weergave van delen van een geheel.

## 🚀 Uitdaging

Gebruik ggplot2 om dezelfde categorietellingen te vergelijken in een cirkeldiagram en een staafdiagram. Houd categorielabels en kleuren consistent en leg uit met welke grafiek kleine verschillen gemakkelijker te vergelijken zijn.

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Herhalen en zelfstudie

Soms is het niet duidelijk wanneer je een cirkel-, donut- of wafeldiagram moet gebruiken. Lees deze artikelen over dit onderwerp:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Doe onderzoek om meer informatie te vinden over deze lastige keuze.

## Opdracht

[Probeer het in Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->