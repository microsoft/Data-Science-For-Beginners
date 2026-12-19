# Visualisering af mængder

|![Sketchnote, der opsummerer måder at visualisere mængder på](../../../../../translated_images/da/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualisering af mængder – _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

I denne lektion bruger du R til at sammenligne målinger og tælle kategorier i et datasæt over fuglearter i Minnesota. Hver af de 443 rækker beskriver en art, ikke en enkelt fugl eller en populationsundersøgelse. Du undersøger også mistænkelige målinger i stedet for at gå ud fra, at et klargjort datasæt er fejlfrit.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Observer vingefang med ggplot2

Et fremragende bibliotek til at oprette både enkle og avancerede plots og diagrammer af forskellige slags er [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Generelt omfatter processen med at plotte data ved hjælp af disse biblioteker, at du identificerer de dele af dit dataframe, du vil undersøge, udfører de nødvendige transformationer af dataene, tildeler værdier til x- og y-akserne, beslutter, hvilken type plot der skal vises, og derefter viser plottet.

`ggplot2` følger [grafikkens grammatik](https://en.wikipedia.org/wiki/Ggplot2): en måde at beskrive et diagram på som data, visuelle tilknytninger og lag. En **æstetisk tilknytning** forbinder en kolonne med en visuel egenskab, f.eks. vandret position eller farve. En **geometri** angiver de tegn, der skal tegnes, f.eks. punkter, linjer eller søjler.

> ✅ Plot = data + æstetik + geometri
>
> - Data henviser til datasættet
> - Æstetik angiver de variabler, der skal undersøges (x- og y-variabler)
> - Geometri henviser til plottets type (linjeplot, søjlediagram osv.)

Vælg den bedst egnede geometri (type plot) ud fra dine data og den historie, du vil fortælle med plottet. 

> - Til analyse af tendenser over tid: linje
> - Til sammenligning af kategoriværdier: søjle eller kolonne
> - Til visning af, hvordan dele forholder sig til helheden: cirkel
> - Til visning af en numerisk fordeling: histogram eller boksplot
> - Til visning af sammenhænge mellem to målinger: punktdiagram

✅ Du kan også kigge på dette beskrivende [snydeark](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) til ggplot2.

## Byg et linjeplot over fuglenes vingefang

Åbn R-konsollen med denne lektions mappe som arbejdsmappe, og importer datasættet. Før du går i gang, skal du klargøre R med `ggplot2` og `dplyr` ved hjælp af din institutions godkendte pakkekilde. Ingen eksempler installerer pakker; se [R-valideringsvejledningen](../README.md).
> Bemærk: Datasættet ligger i roden af dette repo i mappen `/data` mappe.

Lad os importere datasættet og se på de første rækker. R's `head()` viser som standard seks rækker; tabellen nedenfor er et uddrag på fem rækker.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

De første rækker af dataene indeholder en blanding af tekst og tal:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Lad os plotte værdierne for det maksimale vingefang. Længder og vingefang angives i centimeter (cm), og kropsmasse i gram (g), og mistænkelige værdier undersøges nedenfor.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Her indlæser du den allerede installerede `ggplot2` pakke med `library("ggplot2")`. `ggplot()` angiver datasættet og aksevariablerne; `geom_line()` tilføjer en linje. Fuglenes navne er ikke en tidsserie, så denne første linje er en udforskning af værdierne, ikke et bevis på en tendens.

![MaxWingspan-lineplot](../../../../../translated_images/da/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Hvad lægger du straks mærke til? Der ser ud til at være mindst én afvigende værdi – det er godt nok et stort vingefang! Et vingefang på over 2.000 centimeter svarer til mere end 20 meter – strejfer pterodaktyler rundt i Minnesota? Lad os undersøge det.

Du kunne sortere målingerne i Excel for at finde disse usædvanlige værdier. Fortsæt her med at undersøge dem direkte i plottet; ret dem ikke uden at kontrollere kilden og enhederne.

Tilføj etiketter på x-aksen for at vise, hvilke slags fugle der er tale om:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Vi angiver vinklen i `theme` og angiver etiketterne for x- og y-akserne i `xlab()` og `ylab()` henholdsvis. Funktionen `ggtitle()` giver grafen et navn/plot.

![MaxWingspan-lineplot-improved](../../../../../translated_images/da/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Selv med etiketterne roteret 45 grader er der for mange til, at de kan læses. Lad os prøve en anden strategi: Sæt kun etiketter på de afvigende værdier, og placer etiketterne inde i diagrammet. Du kan bruge et punktdiagram for at skabe mere plads til etiketterne:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Hvad foregår der her? Du brugte funktionen `geom_point()` til at plotte punkter. Med den tilføjede du etiketter for de fugle, der havde deres `MaxWingspan > 500` og skjulte også etiketterne på x-aksen for at gøre plottet mere overskueligt. 

Hvad finder du ud af?

![MaxWingspan-scatterplot](../../../../../translated_images/da/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filtrer dine data

Havørnen og præriefalken har usædvanligt store registrerede vingefang. En **afvigende værdi** er en værdi, der ligger langt fra de fleste andre værdier; den kan skyldes en uoverensstemmelse i enhederne, en registreringsfejl eller en reel observation. Diagrammet alene kan ikke fortælle os hvilken. Opret et separat dataframe med vingefang under 500 cm for at sammenligne de resterende værdier:

```r
birds_filtered <- subset(birds, MaxWingspan < 500)

ggplot(data=birds_filtered, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  ylab("Wingspan (CM)") +
  xlab("Birds") +
  ggtitle("Max Wingspan in Centimeters") + 
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) +
  theme(axis.text.x=element_blank(), axis.ticks.x=element_blank())
```

Vi oprettede et separat dataframe `birds_filtered` til denne illustration af vingefang. Behold de oprindelige `birds` data til optællinger og andre målinger: et mistænkeligt vingefang gør ikke fuglens kategori eller masse ugyldig. Undersøg enhederne i forhold til kilden, før du retter eller fjerner en observation.

![MaxWingspan-scatterplot-improved](../../../../../translated_images/da/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Nu hvor de resterende vingefang er nemmere at sammenligne, kan du vende tilbage til hele datasættet for at undersøge andre spørgsmål.

Selvom linje- og punktdiagrammer kan vise oplysninger om dataværdier og deres fordelinger, vil vi fokusere på de værdier, der er iboende i dette datasæt. Du kan oprette visualiseringer for at besvare følgende spørgsmål om mængder:

> - Hvor mange registrerede arter tilhører hver fuglekategori?
> - Hvor mange registrerede arter har hver registreret bevaringsstatus?
> - Hvor mange registrerede arter tilhører hver slægt eller orden (biologiske klassifikationsgrupper)?

## Udforsk søjlediagrammer

Søjlediagrammer er nyttige, når du skal vise grupperinger af data. Lad os udforske fuglekategorierne i dette datasæt for at se, hvilken der er mest almindelig målt på antal.
Lad os tælle arterne i det oprindelige datasæt. Læg ikke længder, masser og vingefang sammen: De forskellige enheder kan ikke lægges meningsfuldt sammen.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Funktionen [dplyr `count()` funktion](https://dplyr.tidyverse.org/reference/count.html) returnerer én række pr. kategori. `geom_col()` bruger disse optællinger som søjlehøjder. De summerer til alle 443 arter.

Kategorinavnene fylder meget på den vandrette akse. Vi kan gøre dem lettere at læse uden at ændre optællingerne.

Da der er mange kategorier, kan du placere deres etiketter på den lodrette akse og bruge vandrette søjler:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` tæller rækker for hver kategori, og `sort = TRUE` sorterer optællingerne fra størst til mindst. Ved at angive faktorniveauerne bevares denne kategorirækkefølge i diagrammet. `coord_flip()` bytter om på akserne, så der vises vandrette søjler.

![category-length](../../../../../translated_images/da/category-length.7e34c296690e85d6.webp)

Kategorien Ducks/Geese/Waterfowl har flest registrerede arter: 45. Det betyder ikke, at den omfatter flest individuelle fugle i Minnesota; datasættet måler ikke forekomsten. Medtag `birds_count` som en tabel ved siden af diagrammet, så læserne kan finde de præcise værdier uden at være afhængige af billedet.

✅ Prøv at lave andre optællinger i dette datasæt. Er der noget, der overrasker dig?

## Sammenligning af data

Du kan prøve forskellige sammenligninger af grupperede data ved at oprette nye akser. Prøv at sammenligne en fugls MaxLength ud fra dens kategori:

```r
birds_grouped <- birds %>%
  group_by(Category) %>%
  summarise(
  MaxLength = max(MaxLength, na.rm = T),
  MinLength = min(MinLength, na.rm = TRUE),
  .groups = "drop"
           ) %>%
  arrange(Category)
  
ggplot(birds_grouped,aes(Category,MaxLength))+geom_bar(stat="identity")+coord_flip()
```

Vi opsummerer de oprindelige `birds` data efter `Category`: den største maksimale længde og den mindste minimale længde i hver kategori, målt i centimeter. Disse to yderpunkter kan tilhøre forskellige arter; de udgør ikke én enkelt fugls interval.

![sammenligning af data](../../../../../translated_images/da/comparingdata.f486a450d61c7ca5.webp)

Sammenlign værdierne med det, du forventer om disse fugle, men kontrollér tabellen, før du accepterer resultatet. Et diagram, der ser plausibelt ud, er ikke bevis på, at de underliggende målinger er korrekte.

Du kan lave mere interessante visualiseringer med søjlediagrammer ved at lægge data oven på hinanden. Lad os vise minimums- og maksimumslængden for en given fuglekategori oven på hinanden:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![overlejrede værdier](../../../../../translated_images/da/superimposed-values.5363f0705a1da416.webp)

Den blå søjle viser kategoriens største registrerede maksimallængde; orange viser dens mindste registrerede minimallængde. De er lagt oven på hinanden, ikke lagt sammen. Angiv disse værdier i en tabel, og forklar farverne, så læserne ikke skal gætte på, hvad de to søjler betyder.

## 🚀 Udfordring

Dette fugledatasæt rummer et væld af oplysninger om forskellige fugletyper i et bestemt økosystem. Søg på internettet, og se, om du kan finde andre fuglerelaterede datasæt. Øv dig i at bygge diagrammer og grafer over disse fugle for at opdage fakta, du ikke kendte.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Gennemgang og selvstudium

Du har brugt `ggplot2` til at visualisere mængder. Hvis du vil øve dig mere, kan du udforske et andet visualiseringsbibliotek, f.eks. [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) eller [Plotly](https://github.com/plotly/plotly.R#readme), og sammenligne, hvordan det viser de samme data.

## Opgave

[Linjer, punkter og søjler](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->