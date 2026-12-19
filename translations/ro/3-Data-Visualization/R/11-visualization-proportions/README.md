# Vizualizarea proporțiilor

|![ Schiță explicativă de [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/ro/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Vizualizarea proporțiilor - _Schiță explicativă de [@nitya](https://twitter.com/nitya)_ |

În această lecție, vei vizualiza **proporțiile**: numărul de categorii împărțit la numărul total de observații. Setul de date despre ciupercile Agaricus/Lepiota conține 8.124 de eșantioane ipotetice, cu 23 de coloane. Numărul de rânduri nu reprezintă numărul speciilor distincte și nici o estimare a abundenței lor în natură.

Aceste eșantioane sunt destinate învățării analizei datelor, nu stabilirii faptului că o ciupercă reală poate fi consumată în siguranță. Vei compara trei moduri de a afișa părțile unui întreg:

- Diagrame circulare 🥧
- Diagrame inelare 🍩
- Diagrame waffle 🧇

> 💡 Folosește exemplele ggplot2 din această lecție pentru a explora setul de date despre ciuperci. Depozitul [Charticulator](https://github.com/microsoft/charticulator) arhivat de Microsoft; tutorialele sale istorice nu reprezintă un parcurs de învățare obligatoriu sau întreținut.

## [Test înainte de lecție](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Să facem cunoștință cu ciupercile 🍄

Pornește R în directorul acestei lecții cu `ggplot2` și `dplyr` deja instalat; consultă [ghidul de configurare și validare R](../README.md). Aceste eșantioane ipotetice de ciuperci te ajută să înveți analiza, nu identificarea sigură sau comestibilitatea. Să le importăm:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Se afișează un tabel cu date foarte utile pentru analiză:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Coloanele descriu categorii folosind text. Pentru a reprezenta proporțiile într-un grafic, numără rândurile din fiecare categorie; nu este nevoie să atribui numere arbitrare denumirilor categoriilor. `names()` enumeră numele coloanelor, nu tipurile lor de date. În mod implicit, `read.csv()` înlocuiește cratimele din numele coloanelor cu puncte, motiv pentru care codul folosește `cap.color` în loc de `cap-color`:

```r
names(mushrooms)
```

Rezultatul este:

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

Grupează rândurile după coloana `class` apoi folosește `n()` pentru a număra eșantioanele din fiecare grup:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Afișează noul rezumat `grouped`; rândurile originale din `mushrooms` rămân disponibile:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Dacă urmezi ordinea din acest tabel pentru a crea etichetele categoriilor clasei, poți construi o diagramă circulară. 

## Diagrama circulară!

O **diagramă circulară** împarte un cerc în felii proporționale cu numărul de elemente. Cele două clase alcătuiesc un întreg de 8.124 de eșantioane: 51,8% comestibile și 48,2% otrăvitoare. Păstrează tabelul lângă diagramă, ca cititorii să nu fie nevoiți să estimeze valorile după unghiurile feliilor.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Iată o diagramă circulară care arată proporțiile acestor date pentru cele două clase de ciuperci. Este foarte important să păstrezi ordinea corectă a etichetelor, mai ales aici, așa că verifică ordinea în care este construită matricea de etichete!

![diagramă circulară](../../../../../translated_images/ro/pie1-wb.685df063673751f4.webp)

## Diagrame inelare!

O diagramă circulară ceva mai interesantă vizual este diagrama inelară, adică o diagramă circulară cu o gaură în centru. Să analizăm datele folosind această metodă.

Privește diversele habitate în care cresc ciupercile:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Rezultatul este:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Aici, grupezi datele după habitat. Sunt enumerate 7 habitate, așa că folosește-le drept etichete pentru diagrama inelară:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![diagramă inelară](../../../../../translated_images/ro/donut-wb.34e6fb275da9d834.webp)

Acest cod folosește doar ggplot2: o coloană stivuită devine un inel în coordonate polare. Etichetele provin din aceeași coloană habitat ca și valorile numărate.

Pentru șapte categorii, o diagramă cu bare orizontale etichetate este adesea mai ușor de comparat decât feliile. Păstrează tabelul cu numărul de observații pentru fiecare habitat lângă oricare dintre diagrame, astfel încât valorile să fie disponibile fără a te baza pe culori.

Acum că știi cum să-ți grupezi datele și să le reprezinți printr-o diagramă circulară sau inelară, poți explora și alte tipuri de grafice. Încearcă o diagramă waffle, un alt mod de a explora cantitățile.

## Diagrame waffle!

O diagramă waffle reprezintă proporțiile sub forma unei grile de pătrate. O putem construi cu ggplot2, care este deja încărcat, fără a instala alt pachet în timpul analizei.

Selectează un segment al datelor pe care să-l grupezi:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Creează o diagramă waffle generând etichete și apoi grupând datele:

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

Metoda restului celui mai mare pornește de la dale întregi, apoi alocă dalele rămase fracțiilor cele mai mari. Cele 1.000 de dale însumează 100%; fiecare categorie diferă de ponderea sa exactă cu mai puțin de o dală. Numele culorilor sunt asociate categoriilor, nu unei ordini de sortare presupuse.

![diagramă waffle](../../../../../translated_images/ro/waffle.aaa75c5337735a6e.webp)

Ai exersat trei moduri de a reprezenta părțile unui întreg. Înainte de a alege unul, verifică dacă categoriile nu se suprapun și dacă numărul lor total corespunde totalului specificat. Păstrează la îndemână valorile exacte și folosește o diagramă cu bare atunci când comparațiile precise sunt mai importante decât reprezentarea părților unui întreg.

## 🚀 Provocare

Folosește ggplot2 pentru a compara aceleași numărători ale categoriilor într-o diagramă circulară și într-o diagramă cu bare. Păstrează consecvente etichetele și culorile categoriilor și explică în care diagramă se compară mai ușor diferențele mici.

## [Test după lecție](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Recapitulare și studiu individual

Uneori nu este evident când să folosești o diagramă circulară, inelară sau waffle. Iată câteva articole despre acest subiect:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Caută mai multe informații despre această alegere dificilă.

## Temă

[Încearcă în Excel](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->