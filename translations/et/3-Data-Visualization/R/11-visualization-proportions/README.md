# Proportsioonide visualiseerimine

|![ Sketšmärkme autor [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/et/11-Visualizing-Proportions.3e82f24af94d206e.webp)|
|:---:|
|Proportsioonide visualiseerimine – _Sketšmärkme autor [@nitya](https://twitter.com/nitya)_ |

Selles õppetunnis visualiseerite **proportsioone**: kategooriate arvude suhet vaatluste koguarvu. Seente Agaricus/Lepiota andmestik sisaldab 8124 hüpoteetilist näidist ja 23 veergu. Ridade arv ei näita eri liikide arvu ega hinda nende arvukust looduses.

Need näidised on mõeldud andmeanalüüsi õppimiseks, mitte selle otsustamiseks, kas päris seent on ohutu süüa. Võrdlete kolme viisi terviku osade kuvamiseks:

- Sektordiagrammid 🥧
- Rõngasdiagrammid 🍩
- Ruutdiagrammid 🧇

> 💡 Kasutage selle õppetunni ggplot2 näiteid seente andmestiku uurimiseks. Microsofti [Charticulatori hoidla](https://github.com/microsoft/charticulator) on arhiveeritud; selle ajaloolised õppematerjalid ei ole nõutav ega hooldatav õpitee.

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/20)

## Tutvume seentega 🍄

Käivitage R selles õppetunni kataloogis, kasutades `ggplot2` ja `dplyr` juba installitud; vt [R-i seadistamise ja valideerimise juhendit](../README.md). Need hüpoteetilised seenenäidised õpetavad andmeanalüüsi, mitte seente ohutut tuvastamist ega söödavust. Impordime need:

```r
mushrooms = read.csv('../../../data/mushrooms.csv')
head(mushrooms)
```

Väljastatakse tabel, milles on analüüsi jaoks palju huvitavaid andmeid:


| class     | cap-shape | cap-surface | cap-color | bruises | odor    | gill-attachment | gill-spacing | gill-size | gill-color | stalk-shape | stalk-root | stalk-surface-above-ring | stalk-surface-below-ring | stalk-color-above-ring | stalk-color-below-ring | veil-type | veil-color | ring-number | ring-type | spore-print-color | population | habitat |
| --------- | --------- | ----------- | --------- | ------- | ------- | --------------- | ------------ | --------- | ---------- | ----------- | ---------- | ------------------------ | ------------------------ | ---------------------- | ---------------------- | --------- | ---------- | ----------- | --------- | ----------------- | ---------- | ------- |
| Mürgine | Kumer    | Sile      | Pruun     | Muljutised | Terav | Vaba            | Tihe        | Kitsas    | Must      | Laienev   | Võrdne      | Sile                   | Sile                   | Valge                  | Valge                  | Osaline   | Valge      | Üks         | Rippuv   | Must             | Hajus  | Linnaline   |
| Söödav    | Kumer    | Sile      | Kollane    | Muljutised | Mandli lõhnaga  | Vaba            | Tihe        | Lai     | Must      | Laienev   | Nuiakujuline       | Sile                   | Sile                   | Valge                  | Valge                  | Osaline   | Valge      | Üks         | Rippuv   | Pruun             | Arvukas   | Kõrrelised |
| Söödav    | Kellukakujuline      | Sile      | Valge     | Muljutised | Aniisilõhnaline   | Vaba            | Tihe        | Lai     | Pruun      | Laienev   | Nuiakujuline       | Sile                   | Sile                   | Valge                  | Valge                  | Osaline   | Valge      | Üks         | Rippuv   | Pruun             | Arvukas   | Niidud |
| Mürgine | Kumer | Soomuseline | Valge | Muljutised | Terav | Vaba | Tihe | Kitsas | Pruun | Laienev | Võrdne | Sile | Sile | Valge | Valge | Osaline | Valge | Üks | Rippuv | Must | Hajus | Linnaline |
| Söödav | Kumer | Sile | Roheline | Muljutisteta | Puudub | Vaba | Tihe | Lai | Must | Ahenev | Võrdne | Sile | Sile | Valge | Valge | Osaline | Valge | Üks | Kaduv | Pruun | Arvukas | Kõrrelised |
| Söödav | Kumer | Soomuseline | Kollane | Muljutised | Mandli lõhnaga | Vaba | Tihe | Lai | Pruun | Laienev | Nuiakujuline | Sile | Sile | Valge | Valge | Osaline | Valge | Üks | Rippuv | Must | Arvukas | Kõrrelised |
      
Veergudes kirjeldatakse kategooriaid tekstina. Proportsioonide joonistamiseks loendage iga kategooria read; kategooriate nimetustele pole vaja suvalisi arve omistada. `names()` loetleb veergude nimed, mitte nende andmetüübid. Vaikimisi `read.csv()` asendab veergude nimedes sidekriipsud punktidega, mistõttu kood kasutab `cap.color` asemel `cap-color`:

```r
names(mushrooms)
```

Väljund on järgmine:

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

Rühmitage read veeru `class` järgi ja loendage seejärel igas rühmas olevad näidised käsuga `n()` :

```r
library(dplyr)
grouped=mushrooms %>%
  group_by(class) %>%
  summarise(count=n())
```


Väljastage uus kokkuvõte `grouped`; algsed read `mushrooms` jäävad alles:

```r
print(grouped)
```


| class | count |
| --------- | --------- |
| Söödav | 4208 |
| Mürgine| 3916 |



Kui järjestate klassikategooria sildid selle tabeli järjestuse järgi, saate koostada sektordiagrammi. 

## Sektordiagrammid!

Üks **sektordiagramm** jagab ringi arvudega võrdelisteks sektoriteks. Kaks klassi moodustavad kõigi 8124 näidise terviku: 51,8% on söödavad ja 48,2% mürgised. Hoidke tabel diagrammi kõrval, et lugejad ei peaks väärtusi sektorite nurkade järgi hindama.

```r
pie(grouped$count,grouped$class, main="Edible?")
```

Voilà, siin on sektordiagramm, mis näitab nende andmete proportsioone kahe seeneklassi järgi. Eriti siin on väga oluline siltide õige järjestus, seega kontrollige kindlasti, millises järjekorras siltide massiiv koostatakse!

![sektordiagramm](../../../../../translated_images/et/pie1-wb.685df063673751f4.webp)

## Rõngasdiagrammid!

Visuaalselt veidi huvitavam sektordiagramm on rõngasdiagramm, mille keskel on auk. Vaatame oma andmeid selle meetodi abil.

Vaadake erinevaid kasvukohti, kus seened kasvavad:

```r
library(dplyr)
habitat=mushrooms %>%
  group_by(habitat) %>%
  summarise(count=n())
print(habitat)
```

Väljund on järgmine:

| habitat| count |
| --------- | --------- |
| Kõrrelised    | 2148 |
| Lehed| 832 |
| Niidud    | 292 |
| Rajad| 1144 |
| Linnaline    | 368 |
| Jäätmed| 192 |
| Mets| 3148 |


Siin rühmitate andmed kasvukoha järgi. Loendis on seitse kasvukohta, seega kasutage neid oma rõngasdiagrammi siltidena:

```r
library(ggplot2)
ggplot(habitat, aes(x=2, y=count, fill=habitat)) +
  geom_col(width=1, color="white") +
  coord_polar(theta="y") + xlim(0.5, 2.5) +
  theme_void() + labs(title="Mushroom habitats", fill="Habitat")
```

![rõngasdiagramm](../../../../../translated_images/et/donut-wb.34e6fb275da9d834.webp)

See kood kasutab ainult ggplot2-teeki: virnastatud tulp muutub polaarkoordinaatides rõngaks. Sildid pärinevad samast kasvukoha veerust kui arvud.

Seitsme kategooria puhul on siltidega horisontaalset tulpdiagrammi sageli lihtsam võrrelda kui sektoreid. Hoidke kasvukohtade arvude tabel kummagi diagrammi kõrval, et väärtused oleksid kättesaadavad ka värvidele toetumata.

Nüüd, kui teate, kuidas andmeid rühmitada ja seejärel sektordiagrammi või rõngasdiagrammina kuvada, saate uurida ka teist tüüpi diagramme. Proovige ruutdiagrammi, mis on lihtsalt teistsugune viis koguste uurimiseks.

## Ruutdiagrammid!

Ruutdiagramm näitab proportsioone ruutude ruudustikuna. Saame selle koostada juba laaditud ggplot2 abil, ilma et peaksime analüüsi käigus mõnd muud paketti installima.

Valige rühmaks osa oma andmetest:

```r
library(dplyr)
cap_color=mushrooms %>%
  group_by(cap.color) %>%
  summarise(count=n())
print(cap_color)
```

Koostage ruutdiagramm, luues sildid ja rühmitades seejärel oma andmed:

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

Suurimate jääkide meetod alustab tervetest ruutudest ja jaotab seejärel ülejäänud ruudud suurimate murdosade järgi. Tuhat ruutu annab kokku 100%; iga kategooria erineb oma täpsest osakaalust vähem kui ühe ruudu võrra. Värvinimed on seotud kategooriatega, mitte eeldatava sortimisjärjestusega.

![ruutdiagramm](../../../../../translated_images/et/waffle.aaa75c5337735a6e.webp)

Olete harjutanud kolme viisi terviku osade kuvamiseks. Enne ühe valimist kontrollige, et kategooriad ei kattuks ja nende arvud annaksid kokku märgitud koguarvu. Hoidke täpsed arvud kättesaadavana ning kasutage tulpdiagrammi, kui täpsed võrdlused on olulisemad kui terviku osade kuvamine.

## 🚀 Väljakutse

Võrrelge ggplot2 abil samu kategooriate arve sektordiagrammil ja tulpdiagrammil. Hoidke kategooriasildid ja värvid ühtsed ning selgitage, kummal diagrammil on väikseid erinevusi lihtsam võrrelda.

## [Loengujärgne viktoriin](https://ff-quizzes.netlify.app/en/ds/quiz/21)

## Kordamine ja iseseisev õpe

Mõnikord pole selge, millal kasutada sektordiagrammi, rõngasdiagrammi või ruutdiagrammi. Siin on mõned selleteemalised artiklid:

https://www.beautiful.ai/blog/battle-of-the-charts-pie-chart-vs-donut-chart

https://medium.com/@hypsypops/pie-chart-vs-donut-chart-showdown-in-the-ring-5d24fd86a9ce

https://www.mit.edu/~mbarker/formula1/f1help/11-ch-c6.htm

https://medium.datadriveninvestor.com/data-visualization-done-the-right-way-with-tableau-waffle-chart-fdf2a19be402

Uurige teemat, et leida selle keerulise valiku kohta lisateavet.

## Ülesanne

[Proovige Excelis](../../11-visualization-proportions/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->