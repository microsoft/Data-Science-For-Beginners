# Vizualizacija udjela

|![ Sketchnote autora [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/hr/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Vizualizacija udjela – _Sketchnote autora [@nitya](https://twitter.com/nitya)_ |

U ovoj ćete lekciji vizualizirati **udjele**: broj kategorija podijeljen s ukupnim brojem opažanja. Skup podataka o gljivama Agaricus/Lepiota sadrži 8.124 hipotetska uzorka s 23 stupca. Broj redaka ne predstavlja broj različitih vrsta ni procjenu njihove zastupljenosti u prirodi.

Ovi su uzorci namijenjeni učenju analize podataka, a ne odlučivanju o tome je li neka stvarna gljiva sigurna za jelo. Usporedit ćete tri načina prikazivanja dijelova cjeline:

- Kružni dijagrami 🥧
- Prstenasti dijagrami 🍩
- Vaflasti dijagrami 🧇

> 💡 Istražite skup podataka o gljivama pomoću primjera za ggplot2 iz ove lekcije. Microsoftov [repozitorij Charticulator](https://github.com/microsoft/charticulator) arhiviran je; njegovi povijesni vodiči nisu obvezan ni održavan put učenja.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Upoznajmo vaše gljive 🍄

Pokrenite R u direktoriju ove lekcije pomoću `ggplot2` i `dplyr` već instaliranog; pogledajte [vodič za postavljanje i provjeru R-a](../README.md). Ovi hipotetski uzorci gljiva služe za učenje analize, a ne za sigurnu identifikaciju ili utvrđivanje jestivosti. Uvezimo ih:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Ispisuje se tablica s izvrsnim podacima za analizu:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Stupci opisuju kategorije tekstom. Da biste prikazali udjele, prebrojite retke u svakoj kategoriji; nazivima kategorija ne trebate dodjeljivati proizvoljne brojeve. `names()` navodi nazive stupaca, a ne njihove vrste podataka. Prema zadanim postavkama, `read.csv()` zamjenjuje crtice u nazivima stupaca točkama, pa se u kodu upotrebljava `cap.color` umjesto `cap-color`:

```r
names(mushrooms)
```

Rezultat je:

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

Grupirajte retke prema stupcu `class` , a zatim upotrijebite `n()` za prebrojavanje uzoraka u svakoj grupi:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Ispišite novi sažetak `grouped`; izvorni retci u `mushrooms` i dalje su dostupni:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Ako prilikom izrade oznaka kategorija klase slijedite redoslijed prikazan u ovoj tablici, možete izraditi kružni dijagram. 

## Kružni dijagram!

Kružni **dijagram** dijeli krug na isječke razmjerne broju elemenata. Dvije klase čine cjelinu od 8.124 uzorka: 51,8 % jestivih i 48,2 % otrovnih. Tablicu držite uz dijagram kako čitatelji ne bi morali procjenjivati vrijednosti prema kutovima isječaka.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Evo kružnog dijagrama koji prikazuje udjele ovih podataka prema dvjema klasama gljiva. Vrlo je važno ispravno odrediti redoslijed oznaka, osobito ovdje, stoga svakako provjerite redoslijed kojim se sastavlja niz oznaka!

![kružni dijagram](../../../../../translated_images/hr/pie1-wb.685df063673751f4.webp)

## Prstenasti dijagrami!

Nešto vizualno zanimljiviji kružni dijagram jest prstenasti dijagram, odnosno kružni dijagram s rupom u sredini. Pogledajmo naše podatke ovom metodom.

Pogledajte različita staništa u kojima rastu gljive:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Rezultat je:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Ovdje grupirate podatke prema staništu. Navedeno ih je 7, pa ih upotrijebite kao oznake prstenastog dijagrama:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![prstenasti dijagram](../../../../../translated_images/hr/donut-wb.34e6fb275da9d834.webp)

Ovaj kod upotrebljava samo ggplot2: stupac složenih segmenata postaje prsten u polarnim koordinatama. Oznake i brojanja preuzeti su iz istog stupca sa staništima.

Za sedam kategorija označeni vodoravni stupčasti dijagram često je lakši za usporedbu od isječaka. Tablicu s brojem uzoraka po staništu držite uz bilo koji od dijagrama kako bi vrijednosti ostale dostupne bez oslanjanja na boje.

Sada kada znate grupirati podatke i prikazati ih kružnim ili prstenastim dijagramom, možete istražiti i druge vrste dijagrama. Isprobajte vaflasti dijagram, drukčiji način prikazivanja količina.

## Vaflasti dijagrami!

Vaflasti dijagram prikazuje udjele kao mrežu kvadratića. Možemo ga izraditi već učitanim paketom ggplot2, bez instaliranja drugog paketa tijekom analize.

Odaberite dio podataka za grupiranje:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Izradite vaflasti dijagram tako da izradite oznake, a zatim grupirate podatke:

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

Metoda najvećeg ostatka najprije popunjava cijele pločice, a zatim preostale pločice dodjeljuje najvećim razlomcima. Ukupno 1.000 pločica predstavlja 100 %; udio svake kategorije razlikuje se od njezina točnog udjela za manje od jedne pločice. Nazivi boja povezani su s kategorijama, a ne s pretpostavljenim redoslijedom sortiranja.

![vaflasti dijagram](../../../../../translated_images/hr/waffle.aaa75c5337735a6e.webp)

Uvježbali ste tri načina prikazivanja dijelova cjeline. Prije nego što odaberete jedan, provjerite preklapaju li se kategorije i zbrajaju li se njihovi brojevi do navedenog ukupnog iznosa. Neka točni brojevi budu dostupni, a za preciznije usporedbe upotrijebite stupčasti dijagram umjesto prikaza dijelova cjeline.

## 🚀 Izazov

Pomoću ggplot2 usporedite broj elemenata u istim kategorijama na kružnom i stupčastom dijagramu. Oznake kategorija i boje neka budu dosljedne, a zatim objasnite na kojem je dijagramu lakše usporediti male razlike.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Ponavljanje i samostalno učenje

Ponekad nije jasno kada upotrijebiti kružni, prstenasti ili vaflasti dijagram. Pročitajte ove članke o toj temi:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Istražite i pronađite dodatne informacije o ovoj nezgodnoj odluci.

## Zadatak

[Isprobajte u Excelu](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->