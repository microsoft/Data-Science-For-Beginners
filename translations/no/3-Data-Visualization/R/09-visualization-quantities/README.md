# Visualisering av mengder

|![Skissenotat som oppsummerer måter å visualisere mengder på](../../../../../translated_images/no/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Visualisering av mengder - _Skissenotat av [@nitya](https://twitter.com/nitya)_ |

I denne leksjonen skal du bruke R til å sammenligne målinger og telle kategorier i et datasett over fuglearter i Minnesota. Hver av de 443 radene beskriver en art, ikke en enkelt fugl eller en bestandsundersøkelse. Du skal også undersøke mistenkelige målinger i stedet for å anta at et tilrettelagt datasett er feilfritt.

## [Quiz før leksjonen](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Undersøk vingespenn med ggplot2

Et utmerket bibliotek for å lage både enkle og avanserte plott og diagrammer av ulike slag er [ggplot2](https://cran.r-project.org/web/packages/ggplot2/index.html). Generelt innebærer prosessen med å plotte data ved hjelp av slike biblioteker å identifisere delene av datarammen du vil bruke, utføre nødvendige transformasjoner av dataene, tilordne verdier til x- og y-aksene, bestemme hvilken type plott som skal vises, og deretter vise plottet.

`ggplot2` følger [Grammar of Graphics](https://en.wikipedia.org/wiki/Ggplot2): en måte å beskrive et diagram på ved hjelp av data, visuelle tilordninger og lag. En **estetisk tilordning** knytter en kolonne til en visuell egenskap, for eksempel vannrett posisjon eller farge. En **geometri** angir hvilke merker som skal tegnes, for eksempel punkter, linjer eller søyler.

> ✅ Plott = data + estetikk + geometri
>
> - Data viser til datasettet
> - Estetikk angir variablene som skal undersøkes (x- og y-variabler)
> - Geometri viser til typen plott (linjediagram, stolpediagram osv.)

Velg den beste geometrien (typen plott) ut fra dataene dine og historien du vil fortelle med plottet. 

> - For å analysere trender over tid: linje
> - For å sammenligne kategoriverdier: liggende eller stående stolper
> - For å vise hvordan deler forholder seg til en helhet: sektordiagram
> - For å vise en numerisk fordeling: histogram eller boksplott
> - For å vise sammenhenger mellom to målinger: spredningsplott

✅ Du kan også ta en titt på dette beskrivende [juksearket](https://nyu-cdsc.github.io/learningr/assets/data-visualization-2.1.pdf) for ggplot2.

## Lag et linjediagram over fuglenes vingespenn

Åpne R-konsollen med denne leksjonens mappe som arbeidsmappe, og importer datasettet. Før du begynner, klargjør R med `ggplot2` og `dplyr` ved hjelp av institusjonens godkjente pakkekilde. Ingen av eksemplene installerer pakker; se [instruksjonene for validering av R](../README.md).
> Merk: Datasettet er lagret i roten av dette repoet i mappen `/data` .

La oss importere datasettet og undersøke de første radene. R-funksjonen `head()` viser seks rader som standard; tabellen nedenfor er et utdrag på fem rader.

```r
birds <- read.csv("../../../data/birds.csv",fileEncoding="UTF-8-BOM")
head(birds)
```

De første radene i dataene inneholder både tekst og tall:

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Svartbukplystreand | Dendrocygna autumnalis | Ender/Gjess/Vannfugler | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Brunplystreand       | Dendrocygna bicolor    | Ender/Gjess/Vannfugler | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snøgås                   | Anser caerulescens     | Ender/Gjess/Vannfugler | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Rossgås                 | Anser rossii           | Ender/Gjess/Vannfugler | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Tundragås  | Anser albifrons        | Ender/Gjess/Vannfugler | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

La oss plotte verdiene for maksimalt vingespenn. Lengder og vingespenn behandles som centimeter (cm), og kroppsmasse som gram (g), mens mistenkelige verdier undersøkes nedenfor.

```r
library("ggplot2")
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() 
```

Her laster du den allerede installerte pakken `ggplot2` med `library("ggplot2")`. `ggplot()` angir datasettet og aksevariablene; `geom_line()` legger til en linje. Fuglenavn er ikke en tidsserie, så denne første linjen er en utforskning av verdier, ikke et bevis på en trend.

![Linjediagram for MaxWingspan](../../../../../translated_images/no/MaxWingspan-lineplot.b12169f99d26fdd2.webp)

Hva legger du umiddelbart merke til? Det ser ut til å være minst én uteligger – det er litt av et vingespenn! Et vingespenn på over 2000 centimeter tilsvarer mer enn 20 meter – finnes det flygeøgler i Minnesota? La oss undersøke saken.

Du kan sortere målingene i Excel for å finne disse uvanlige verdiene. Fortsett her med å undersøke dem direkte i plottet; ikke korriger dem uten å sjekke kilden og enhetene.

Legg til etiketter på x-aksen for å vise hva slags fugler det gjelder:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_line() +
  theme(axis.text.x = element_text(angle = 45, hjust=1))+
  xlab("Birds") +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Vi angir vinkelen i `theme` og etikettene for x- og y-aksen i henholdsvis `xlab()` og `ylab()` . `ggtitle()` gir navn til grafen/plottet.

![Forbedret linjediagram for MaxWingspan](../../../../../translated_images/no/MaxWingspan-lineplot-improved.04b73b4d5a59552a.webp)

Selv med etikettene rotert 45 grader er det for mange til å kunne lese dem. La oss prøve en annen strategi: Merk bare uteliggerne, og plasser etikettene inne i diagrammet. Du kan bruke et spredningsplott for å gi mer plass til etikettene:

```r
ggplot(data=birds, aes(x=Name, y=MaxWingspan,group=1)) +
  geom_point() +
  geom_text(aes(label=ifelse(MaxWingspan>500,as.character(Name),'')),hjust=0,vjust=0) + 
  theme(axis.title.x=element_blank(), axis.text.x=element_blank(), axis.ticks.x=element_blank()) +
  ylab("Wingspan (CM)") +
  ggtitle("Max Wingspan in Centimeters")
```

Hva skjer her? Du brukte funksjonen `geom_point()` til å plotte punkter. Med denne la du til etiketter for fugler som hadde `MaxWingspan > 500` og skjulte også etikettene på x-aksen for å gjøre plottet mer oversiktlig. 

Hva oppdager du?

![Spredningsplott for MaxWingspan](../../../../../translated_images/no/MaxWingspan-scatterplot.60dc9e0e19d32700.webp)

## Filtrer dataene

Hvithodehavørn og præriefalk har uvanlig store registrerte vingespenn. En **uteligger** er en verdi som ligger langt fra de fleste andre verdiene. Den kan skyldes feil enhet, en registreringsfeil eller en faktisk observasjon. Diagrammet alene kan ikke fortelle oss hva som er tilfellet. Lag en separat dataramme med vingespenn under 500 cm for å sammenligne de øvrige verdiene:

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

Vi laget en separat dataramme `birds_filtered` for denne illustrasjonen av vingespenn. Behold de opprinnelige dataene i `birds` for opptellinger og andre målinger: Et mistenkelig vingespenn gjør ikke fuglens kategori eller masse ugyldig. Undersøk enhetene mot kilden før du korrigerer eller fjerner en observasjon.

![Forbedret spredningsplott for MaxWingspan](../../../../../translated_images/no/MaxWingspan-scatterplot-improved.7d0af81658c65f3e.webp)

Nå som de gjenværende vingespennene er enklere å sammenligne, kan du gå tilbake til det fullstendige datasettet for å undersøke andre spørsmål.

Selv om linje- og spredningsplott kan vise informasjon om dataverdier og fordelingene deres, vil vi også tenke på verdiene som ligger i dette datasettet. Du kan lage visualiseringer for å svare på følgende spørsmål om antall:

> - Hvor mange av de oppførte artene tilhører hver fuglekategori?
> - Hvor mange av de oppførte artene har hver av de registrerte bevaringsstatusene?
> - Hvor mange av de oppførte artene tilhører hver slekt eller orden (biologiske klassifiseringsgrupper)?

## Utforsk stolpediagrammer

Stolpediagrammer er praktiske når du skal vise grupperinger av data. La oss undersøke fuglekategoriene i dette datasettet for å se hvilken som har flest arter.
La oss telle arter i det opprinnelige datasettet. Ikke stable lengder, masser og vingespenn sammen: De ulike enhetene kan ikke summeres på en meningsfull måte.

```r
library(dplyr)
birds_count <- count(birds, Category, sort = TRUE)
ggplot(birds_count, aes(Category, n)) +
  geom_col() + labs(y = "Number of species", title = "Birds of Minnesota")
```

Funksjonen [dplyr `count()` i](https://dplyr.tidyverse.org/reference/count.html) returnerer én rad per kategori. `geom_col()` bruker disse antallene som stolpehøyder. Til sammen utgjør de alle de 443 artene.

Kategorinavnene står tett på den vannrette aksen. Vi kan gjøre dem enklere å lese uten å endre antallene.

Siden det er mange kategorier, kan du plassere etikettene på den loddrette aksen og bruke liggende stolper:

```r
birds_count<-dplyr::count(birds, Category, sort = TRUE)
birds_count$Category <- factor(birds_count$Category, levels = birds_count$Category)
ggplot(birds_count,aes(Category,n))+geom_col()+coord_flip()+ylab("Number of species")
```

`count()` teller rader for hver kategori, og `sort = TRUE` sorterer antallene fra størst til minst. Ved å angi faktornivåene bevares denne kategorirekkefølgen i diagrammet. `coord_flip()` bytter om aksene slik at stolpene blir vannrette.

![Kategorilengde](../../../../../translated_images/no/category-length.7e34c296690e85d6.webp)

Kategorien ender/gjess/vannfugler har flest oppførte arter: 45. Det betyr ikke at den inneholder flest enkeltfugler i Minnesota; datasettet måler ikke bestandsstørrelse. Ta med `birds_count` som en tabell ved siden av diagrammet, slik at leserne kan finne nøyaktige verdier uten å være avhengige av bildet.

✅ Prøv å telle andre ting i dette datasettet. Er det noe som overrasker deg?

## Sammenligning av data

Du kan prøve ulike sammenligninger av grupperte data ved å lage nye akser. Prøv å sammenligne en fugls MaxLength basert på kategorien:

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

Vi oppsummerer de opprinnelige dataene i `birds` etter `Category`: den lengste maksimumslengden og den korteste minimumslengden i hver kategori, i centimeter. Disse to ytterpunktene kan tilhøre ulike arter; de er ikke lengdeintervallet til én enkelt fugl.

![Sammenligning av data](../../../../../translated_images/no/comparingdata.f486a450d61c7ca5.webp)

Sammenlign verdiene med det du forventer om disse fuglene, men sjekk tabellen før du godtar resultatet. Et diagram som ser plausibelt ut, er ikke et bevis på at de underliggende målingene er riktige.

Du kan lage mer interessante stolpediagrammer ved å legge data oppå hverandre. La oss legge minimums- og maksimumslengde oppå hverandre for en gitt fuglekategori:

```r
ggplot(data=birds_grouped, aes(x=Category)) +
  geom_bar(aes(y=MaxLength), stat="identity", position ="identity",  fill='blue') +
  geom_bar(aes(y=MinLength), stat="identity", position="identity", fill='orange')+
  coord_flip()
```

![Overlagrede verdier](../../../../../translated_images/no/superimposed-values.5363f0705a1da416.webp)

Den blå stolpen viser kategoriens lengste registrerte maksimumslengde; oransje viser dens korteste minimumslengde. De er lagt oppå hverandre, ikke summert. Oppgi disse verdiene i en tabell og forklar fargene, slik at leserne slipper å gjette hva de to stolpene betyr.

## 🚀 Utfordring

Dette fugledatasettet inneholder mye informasjon om ulike fugletyper innenfor et bestemt økosystem. Søk på internett og se om du kan finne andre datasett om fugler. Øv deg på å lage diagrammer og grafer om disse fuglene for å oppdage fakta du ikke kjente til.

## [Quiz etter leksjonen](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Repetisjon og selvstudium

Du har brukt `ggplot2` til å visualisere mengder. Som valgfri øvelse kan du utforske et annet visualiseringsbibliotek, for eksempel [Lattice](https://stat.ethz.ch/R-manual/R-devel/library/lattice/html/Lattice.html) eller [Plotly](https://github.com/plotly/plotly.R#readme), og sammenligne hvordan det presenterer de samme dataene.

## Oppgave

[Linjer, spredningsplott og stolper](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->