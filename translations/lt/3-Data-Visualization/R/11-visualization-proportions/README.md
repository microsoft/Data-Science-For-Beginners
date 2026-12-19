# Proporcijų vizualizavimas

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/lt/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Proporcijų vizualizavimas – _Sketchnote: [@nitya](https://twitter.com/nitya)_ |

Šioje pamokoje vizualizuosite **proporcijas**: kategorijų reikšmių skaičių, padalytą iš bendro stebėjimų skaičiaus. Agaricus/Lepiota grybų duomenų rinkinyje yra 8 124 hipotetiniai pavyzdžiai ir 23 stulpeliai. Eilučių skaičius nereiškia skirtingų rūšių skaičiaus ir nėra jų paplitimo gamtoje įvertis.

Šie pavyzdžiai skirti mokytis duomenų analizės, o ne spręsti, ar tikrą grybą saugu valgyti. Palyginsite tris būdus, kaip pavaizduoti visumos dalis:

- Skritulinės diagramos 🥧
- Žiedinės diagramos 🍩
- Vaflinės diagramos 🧇

> 💡 Naudokite šioje pamokoje pateiktus ggplot2 pavyzdžius grybų duomenų rinkiniui tyrinėti. „Microsoft“ [Charticulator saugykla](https://github.com/microsoft/charticulator) yra archyvuota; jos istorinės mokomosios medžiagos nėra privalomas ar prižiūrimas mokymosi kelias.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Susipažinkite su grybais 🍄

Šiame pamokos kataloge paleiskite R su `ggplot2` ir `dplyr` jau įdiegtais paketais; žr. [R parengimo ir patvirtinimo vadovą](../README.md). Šie hipotetiniai grybų pavyzdžiai skirti analizei mokytis, o ne saugiai atpažinti grybus ar nustatyti, ar jie valgomi. Importuokime duomenis:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Išvedama lentelė su puikiais analizei skirtais duomenimis:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Stulpeliuose kategorijos aprašomos tekstu. Norėdami nubraižyti proporcijas, suskaičiuokite kiekvienos kategorijos eilutes; kategorijų pavadinimams nereikia priskirti savavališkų skaičių. `names()` pateikiami stulpelių pavadinimai, o ne jų duomenų tipai. Pagal numatytuosius nustatymus, `read.csv()` stulpelių pavadinimuose brūkšnelius pakeičia taškais, todėl kode naudojama `cap.color` o ne `cap-color`:

```r
names(mushrooms)
```

Rezultatas:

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

Sugrupuokite eilutes pagal stulpelį `class` tada naudokite `n()` pavyzdžiams suskaičiuoti kiekvienoje grupėje:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Išveskite naują suvestinę lentelę `grouped`; pradinės eilutės `mushrooms` lieka pasiekiamos:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Jei kurdami klasių kategorijų žymas laikysitės šioje lentelėje pateiktos tvarkos, galėsite sudaryti skritulinę diagramą. 

## Skritulinės diagramos!

Skritulinė **diagrama** apskritimą padalija į skiltis, kurių dydžiai proporcingi skaičiams. Dvi klasės sudaro vieną visumą iš 8 124 pavyzdžių: 51,8 % valgomų ir 48,2 % nuodingų. Lentelę palikite šalia diagramos, kad skaitytojams nereikėtų vertinti reikšmių pagal skilčių kampus.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Štai skritulinė diagrama, kurioje pavaizduotos šių duomenų proporcijos pagal dvi grybų klases. Labai svarbu teisingai nustatyti žymų tvarką, ypač šiuo atveju, todėl būtinai patikrinkite, kokia tvarka sudaromas žymų masyvas!

![skritulinė diagrama](../../../../../translated_images/lt/pie1-wb.685df063673751f4.webp)

## Žiedinės diagramos!

Šiek tiek vizualiai įdomesnė skritulinė diagrama yra žiedinė diagrama, kurios viduryje yra skylė. Pažvelkime į duomenis šiuo būdu.

Pažvelkite į įvairias buveines, kuriose auga grybai:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Rezultatas:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Čia duomenys grupuojami pagal buveinę. Išvardytos 7 buveinės, todėl naudokite jas kaip žiedinės diagramos žymas:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![žiedinė diagrama](../../../../../translated_images/lt/donut-wb.34e6fb275da9d834.webp)

Šiame kode naudojama tik ggplot2: sudėtinė stulpelinė diagrama polinėse koordinatėse tampa žiedu. Žymos paimamos iš to paties buveinės stulpelio kaip ir skaičiai.

Kai yra septynios kategorijos, horizontali stulpelinė diagrama su žymomis dažnai leidžia jas palyginti lengviau nei skiltys. Prie bet kurios diagramos palikite buveinių skaičių lentelę, kad reikšmės būtų matomos ir nereikėtų pasikliauti spalvomis.

Dabar, kai mokate grupuoti duomenis ir pateikti juos skritulinėje arba žiedinėje diagramoje, galite išbandyti ir kitų tipų diagramas. Pabandykite vaflinę diagramą – tai dar vienas būdas tyrinėti kiekius.

## Vaflinės diagramos!

Vaflinėje diagramoje proporcijos vaizduojamos kvadratėlių tinkleliu. Ją galime sudaryti naudodami jau įkeltą ggplot2 paketą ir analizės metu neįdiegdami jokio kito paketo.

Pasirinkite duomenų segmentą, kurį norite sugrupuoti:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Sudarykite vaflinę diagramą sukurdami žymas ir sugrupuodami duomenis:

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

Didžiausios liekanos metodas pirmiausia paskirsto sveikus langelius, o likusius langelius skiria didžiausioms trupmeninėms dalims. Iš viso 1 000 langelių sudaro 100 %; kiekvienos kategorijos reikšmė nuo tikslios dalies skiriasi mažiau nei vienu langeliu. Spalvų pavadinimai susieti su kategorijomis, o ne su numanoma rikiavimo tvarka.

![vaflinė diagrama](../../../../../translated_images/lt/waffle.aaa75c5337735a6e.webp)

Išbandėte tris būdus visumos dalims atvaizduoti. Prieš pasirinkdami vieną, patikrinkite, ar kategorijos nesidubliuoja ir ar jų skaičiai sudaro nurodytą bendrą sumą. Tikslius skaičius pateikite atskirai; kai svarbiau tiksliai palyginti reikšmes, o ne parodyti dalis kaip visumą, naudokite stulpelinę diagramą.

## 🚀 Iššūkis

Naudodami ggplot2 palyginkite tų pačių kategorijų skaičius skritulinėje ir stulpelinėje diagramose. Kategorijų žymas ir spalvas išlaikykite vienodas, o paaiškinkite, kurioje diagramoje lengviau palyginti nedidelius skirtumus.

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Apžvalga ir savarankiškas mokymasis

Kartais neaišku, kada naudoti skritulinę, žiedinę ar vaflinę diagramą. Štai keli straipsniai šia tema:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Pasidomėkite ir raskite daugiau informacijos, kaip apsispręsti šiuo nelengvu klausimu.

## Užduotis

[Išbandykite programoje „Excel“](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->