# Vizualizacija deležev

|![ Sketchnote avtorja [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/sl/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Vizualizacija deležev – _Sketchnote avtorja [@nitya](https://twitter.com/nitya)_ |

V tej lekciji boste vizualizirali **deleže**: število pojavitev posamezne kategorije, deljeno s skupnim številom opazovanj. Nabor podatkov o gobah Agaricus/Lepiota vsebuje 8.124 hipotetičnih vzorcev z 23 stolpci. Število vrstic ne predstavlja števila različnih vrst ali ocene njihove pogostosti v naravi.

Ti vzorci so namenjeni učenju analize podatkov, ne odločanju o tem, ali je prava goba varna za uživanje. Primerjali boste tri načine prikaza delov celote:

- Tortni diagrami 🥧
- Kolutni diagrami 🍩
- Vafelski diagrami 🧇

> 💡 S primeri ggplot2 v tej lekciji raziščite nabor podatkov o gobah. Microsoftov [repozitorij Charticulator](https://github.com/microsoft/charticulator) je arhiviran; njegovi starejši učni vodiči niso obvezna ali vzdrževana učna pot.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Spoznajte svoje gobe 🍄

Zaženite R v imeniku te lekcije z `ggplot2` in `dplyr` že nameščenim; glejte [vodnik za nastavitev in preverjanje R](../README.md). Ti hipotetični vzorci gob so namenjeni učenju analize, ne varnemu prepoznavanju ali določanju užitnosti. Uvozimo jih:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Izpiše se tabela z odličnimi podatki za analizo:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Poisonous | Convex    | Smooth      | Brown     | Bruises | Pungent | Free            | Close        | Narrow    | Black      | Enlarging   | Equal      | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Black             | Scattered  | Urban   |
| Edible    | Convex    | Smooth      | Yellow    | Bruises | Almond  | Free            | Close        | Broad     | Black      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Grasses |
| Edible    | Bell      | Smooth      | White     | Bruises | Anise   | Free            | Close        | Broad     | Brown      | Enlarging   | Club       | Smooth                   | Smooth                   | White                  | White                  | Partial   | White      | One         | Pendant   | Brown             | Numerous   | Meadows |
| Poisonous | Convex | Scaly | White | Bruises | Pungent | Free | Close | Narrow | Brown | Enlarging | Equal | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Scattered | Urban |
| Edible | Convex | Smooth | Green | No Bruises | None | Free | Crowded | Broad | Black | Tapering | Equal | Smooth | Smooth | White | White | Partial | White | One | Evanescent | Brown | Abundant | Grasses |
| Edible | Convex | Scaly | Yellow | Bruises | Almond | Free | Close | Broad | Brown | Enlarging | Club | Smooth | Smooth | White | White | Partial | White | One | Pendant | Black | Numerous | Grasses |
      
Stolpci z besedilom opisujejo kategorije. Za prikaz deležev preštejte vrstice v vsaki kategoriji; imenom kategorij ni treba pripisovati poljubnih števil. `names()` izpiše imena stolpcev, ne pa njihovih podatkovnih tipov. Privzeto `read.csv()` vezaje v imenih stolpcev zamenja s pikami, zato koda uporablja `cap.color` namesto `cap-color`:

```r
names(mushrooms)
```

Izhod je:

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

Združite vrstice po stolpcu `class` in nato uporabite `n()` za štetje vzorcev v vsaki skupini:

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Izpišite nov povzetek `grouped`; izvirne vrstice v `mushrooms` ostanejo na voljo:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Edible | 4208 |
| Poisonous| 3916 |



Če pri ustvarjanju oznak kategorij razredov upoštevate vrstni red, prikazan v tej tabeli, lahko izdelate tortni diagram. 

## Tortni diagram!

Tortni diagram **tortni diagram** razdeli krog na izseke, sorazmerne s številom pojavitev. Oba razreda skupaj predstavljata celoto z 8.124 vzorci: 51,8 % užitnih in 48,2 % strupenih. Tabelo postavite ob diagram, da bralcem ne bo treba ocenjevati vrednosti glede na kote izsekov.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Tako, tortni diagram prikazuje deleže teh podatkov glede na ta dva razreda gob. Zelo pomembno je, da so oznake v pravilnem vrstnem redu, še posebej v tem primeru, zato preverite vrstni red, v katerem je sestavljeno polje z oznakami!!

![tortni diagram](../../../../../translated_images/sl/pie1-wb.685df063673751f4.webp)

## Kolutni diagrami!

Nekoliko vizualno zanimivejša različica tortnega diagrama je kolutni diagram, ki ima na sredini luknjo. Oglejmo si podatke s to metodo.

Oglejte si različna življenjska okolja, v katerih rastejo gobe:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Izhod je:

| habitat| count |
| --------- | --------- |
| Grasses    | 2148 |
| Leaves| 832 |
| Meadows    | 292 |
| Paths| 1144 |
| Urban    | 368 |
| Waste| 192 |
| Wood| 3148 |


Podatke združujete glede na življenjsko okolje. Naštetih je 7 okolij, zato jih uporabite kot oznake za kolutni diagram:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![kolutni diagram](../../../../../translated_images/sl/donut-wb.34e6fb275da9d834.webp)

Ta koda uporablja samo ggplot2: stolpec, sestavljen iz naloženih segmentov, v polarnih koordinatah postane obroč. Oznake izvirajo iz istega stolpca z življenjskimi okolji kot števila pojavitev.

Pri sedmih kategorijah je označeni vodoravni stolpčni diagram pogosto lažje primerjati kot izseke. Tabelo s številom pojavitev po življenjskih okoljih postavite ob kateri koli diagram, da bodo vrednosti dostopne tudi brez zanašanja na barve.

Zdaj znate združiti podatke in jih prikazati kot tortni ali kolutni diagram, zato lahko raziščete še druge vrste diagramov. Poskusite vafelski diagram, ki ponuja drugačen način raziskovanja količin.

## Vafelski diagrami!

Vafelski diagram prikazuje deleže kot mrežo kvadratkov. Izdelamo ga lahko z že naloženim ggplot2, ne da bi med analizo namestili še en paket.

Izberite segment podatkov za združevanje:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Ustvarite vafelski diagram tako, da najprej ustvarite oznake, nato pa združite podatke:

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

Metoda največjih ostankov najprej uporabi cele ploščice, nato pa preostale ploščice dodeli največjim ulomkom. Vseh 1.000 ploščic skupaj predstavlja 100 %; delež posamezne kategorije se od njenega natančnega deleža razlikuje za manj kot eno ploščico. Imena barv so povezana s kategorijami, ne z domnevnim vrstnim redom razvrščanja.

![vafelski diagram](../../../../../translated_images/sl/waffle.aaa75c5337735a6e.webp)

Spoznali ste tri načine prikaza delov celote. Preden izberete enega, preverite, ali se kategorije prekrivajo in ali njihova števila pojavitev skupaj ustrezajo navedenemu skupnemu številu. Poskrbite, da bodo natančna števila na voljo; kadar so pomembnejše natančne primerjave kot prikaz delov celote, uporabite stolpčni diagram.

## 🚀 Izziv

Z ggplot2 primerjajte števila pojavitev istih kategorij v tortnem in stolpčnem diagramu. Ohranite enake oznake kategorij in barve ter pojasnite, s katerim diagramom je lažje primerjati majhne razlike.

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Ponovitev in samostojno učenje

Včasih ni jasno, kdaj uporabiti tortni, kolutni ali vafelski diagram. O tej temi si lahko preberete v naslednjih člankih:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Raziščite še druge vire, da boste izvedeli več o tej zapleteni odločitvi.

## Naloga

[Preizkusite v Excelu](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->