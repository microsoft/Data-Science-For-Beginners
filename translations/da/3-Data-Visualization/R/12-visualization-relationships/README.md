# Visualisering af relationer: Alt om honning 🍯

|![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/da/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualisering af relationer – _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

Fortsæt vores eksempler med fokus på naturen, og udforsk relationerne mellem honningproduktion, antal bifamilier, udbytte og pris ved hjælp af et datasæt baseret på [USA's landbrugsministerium](https://www.nass.usda.gov/About_NASS/index.php). Rækkerne beskriver stater og år, ikke honningvarianter.

Datasættet indeholder 626 observationer fra indberettende stat/år fra 1998–2012. Kolonnerne registrerer antal bifamilier, udbytte pr. bifamilie, samlet produktion, lagre, pris pr. pund og produktionsværdi. Ikke alle stater indgår hvert år.

Du kan undersøge, hvordan produktion og pris varierer inden for en stat, eller sammenligne udbyttet pr. bifamilie mellem stater. Perioden overlapper med rapporter om [kolonikollapsforstyrrelse](https://npic.orst.edu/envir/ccd.html), men dette datasæt indeholder ingen direkte mål for denne forstyrrelse, sygdom eller de enkelte biers sundhed.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Brug ggplot2's `geom_point()` og `geom_line()` til at udforske [statistiske sammenhænge](https://ggplot2.tidyverse.org/). Begynd med de enkelte observationer, og opsummér derefter eksplicit de værdier, der skal bruges til en linje over årene.

## Spredningsdiagrammer

Brug et spredningsdiagram til at vise, hvordan honningprisen har udviklet sig år for år i hver stat. ggplot2 grupperer med `ggplot` og `geom_point`praktisk nok dataene efter stat og viser datapunkter for både kategoriske og numeriske data. 

Lad os begynde med at importere dataene:

Start R i denne lektionsmappe med `ggplot2` allerede installeret; se [vejledningen til opsætning og validering af R](../README.md). De 626 observationer dækker 44 indberettende stater i perioden 1998–2012, med varierende dækning fra år til år. Produktionen måles i pund, udbyttet i pund pr. bifamilie og priserne i nominelle USD pr. pund (ikke inflationskorrigeret). Dette historiske datasæt kan hverken fastslå årsager til ændringer i biernes sundhed eller beskrive de aktuelle forhold.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Du bemærker, at honningdataene har flere interessante kolonner, herunder år og pris pr. pund. Lad os udforske disse data grupperet efter amerikansk stat:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Lav et grundlæggende spredningsdiagram, der viser sammenhængen mellem prisen pr. pund honning og den amerikanske stat, den kommer fra. Gør `y` aksen høj nok til at vise alle staterne:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![spredningsdiagram 1](../../../../../translated_images/da/scatter1.86b8900674d88b26.webp)

Brug nu år som en kontinuerlig farveskala for at vise, hvornår hver observation blev registreret:

> ✅ Lær om de perceptuelt ensartede [viridis-farveskalaer](https://ggplot2.tidyverse.org/reference/scale_viridis.html), der er udviklet til fortsat at være brugbare ved almindelige former for farvesynsmangel.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![spredningsdiagram 2](../../../../../translated_images/da/scatter2.4d1cbc693bad20e2.webp)

Undersøg de faktiske værdier for en stat i stedet for kun at støtte dig til farverne. Arizonas nominelle pris er højere ved periodens slutning end ved dens begyndelse, men den stiger ikke hvert år. Behold tabellen ved siden af diagrammet som en tilgængelig måde at finde de præcise værdier på:

| state | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| AZ    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| AZ    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| AZ    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| AZ    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| AZ    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| AZ    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| AZ    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| AZ    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| AZ    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| AZ    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| AZ    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| AZ    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| AZ    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| AZ    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| AZ    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


En anden måde at vise år på er med prikstørrelse. Større prikker repræsenterer senere år, ikke højere priser; den vandrette position viser stadig prisen. Behold størrelsesforklaringen, så man kan skelne mellem disse visuelle kodninger.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Du kan se, at prikkerne gradvist bliver større.

![spredningsdiagram 3](../../../../../translated_images/da/scatter3.722d21e6f20b3ea2.webp)

Kan ændringer i produktionen være med til at forklare prismønstrene? Det er et spørgsmål, der bør undersøges, ikke en konklusion. Disse registreringer kan ikke i sig selv adskille udbud, efterspørgsel, inflation, ændringer i indberetninger eller miljøpåvirkninger. Begynd med at sammenligne årlige opsummeringer.

## Linjediagrammer

Spørgsmål: Er der en tydelig årlig stigning i prisen på honning pr. pund? Det finder du lettest ud af ved at lave ét enkelt linjediagram:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` er det uvægtede gennemsnit af priser indberettet af staterne, ikke en vægtet national pris. `totalprod` og `numcol` er samlede værdier indberettet af staterne; `yieldpercol` er den samlede produktion divideret med det samlede antal bifamilier. `geom_line()` forbinder disse eksplicitte årlige opsummeringer uden udjævning eller konfidensbånd. Et interval omkring statsgennemsnit ville ikke måle usikkerheden omkring en national total.

Den gennemsnitlige pris på tværs af stater stiger generelt over hele perioden, men ikke hvert år. For eksempel stiger den fra cirka $1.37/lb i 2002 til $1.49/lb i 2003 og falder derefter til $1.28/lb i 2004. Antallet af indberettende stater ændres også fra 44 til 41 i 2004.

![linjediagram 1](../../../../../translated_images/da/line1.299b576fbb2a59e6.webp)

Steg eller faldt honningproduktionen i de indberettende stater fra 2002 til 2003? Sammenlign årstotalerne:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![linjediagram 2](../../../../../translated_images/da/line2.3b18fcda7176ceba.webp)

Produktionen steg fra 171.265.000 lb i 2002 til 181.372.000 lb i 2003, med 44 indberettende stater begge år. Både produktionen og den gennemsnitlige pris på tværs af stater steg i perioden; en simpel forklaring om, at »mindre produktion betyder højere pris«, beskriver ikke denne sammenligning.

Denne sammenligning fastslår ikke årsagen til prisændringen. Undersøg derefter observationerne på statsniveau for at se, hvilke mønstre årstotalerne skjuler.

## Facetterede diagrammer

Et **facetgitter** gentager det samme diagram i separate paneler for grupper af observationer (her ét år pr. panel). Brug de samme aksevariabler og skalaer for at gøre sammenligninger lettere. ggplot2 viser hver stats/års observation som et punkt; forbind ikke forskellige stater med en linje, da der ikke er nogen naturlig rækkefølge mellem dem på denne akse.

Opret et facetgitter ved at bruge `facet_wrap` som anbefalet i [ggplot2-dokumentationen](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

I denne visualisering kan du sammenligne udbyttet pr. bifamilie og antallet af bifamilier år for år, side om side, med kolonnerne ombrudt efter 3:

![facetgitter](../../../../../translated_images/da/facet.491ad90d61c2a7cc.webp)

Se efter stater med usædvanligt mange bifamilier eller højt udbytte, og kontrollér interessante punkter i tabellen. Paneler, der ligner hinanden, beviser ikke, at forholdene var uændrede.

## Diagrammer med to linjer

Et **linjediagram med to akser** har en fælles vandret akse, men giver hver dataserie sin egen lodrette skala. R's `par()` og `plot()` lader dig sammenligne det samlede antal bifamilier med udbyttet pr. bifamilie, som har forskellige måleenheder. Aflæs hver linje på dens egen mærkede akse:


```r
old_par <- par(mar=c(5, 4, 4, 4) + 0.3)
plot(annual$year, annual$numcol, col="blue", type="l",
     xlab="Year", ylab="Reporting-state colonies")
par(new=TRUE)
plot(annual$year, annual$yieldpercol, col="red", type="l",
     axes=FALSE, xlab="", ylab="")
axis(side=4, at=pretty(range(annual$yieldpercol)))
mtext("Colony-weighted yield (lb)", side=4, line=3)
legend("topright", c("Total colonies", "Weighted yield"), col=c("blue", "red"), lty=1)
par(old_par)
```

![overlejrede diagrammer](../../../../../translated_images/da/dual-line.fc4665f360a54018.webp)

To akser bruger uafhængigt valgte skalaer; deres skæringspunkter betyder hverken ens værdier eller årsagssammenhæng. Prøv i stedet separate, lodret justerede diagrammer. De historiske billeder ovenfor stammer fra tiden før de eksplicitte totaler og facetterede spredningsdiagrammer: Fortolk den aktuelle kode, perioden 1998–2012 og den skiftende dækning af indberettende stater – ikke biernes sundhed i dag.

Kom så, bier!!

🐝❤️

## 🚀 Udfordring

I denne lektion har du lært lidt mere om andre anvendelser af spredningsdiagrammer og linjegitre, herunder facetgitre. Udfordr dig selv ved at oprette et facetgitter med et andet datasæt, måske et, du brugte før disse lektioner. Læg mærke til, hvor lang tid det tager at lave, og vær opmærksom på, hvor mange gitre du skal tegne med disse teknikker.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Gennemgang og selvstudium

Linjediagrammer kan være enkle eller ret komplekse. Læs lidt i [ggplot2-dokumentationen](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) om de forskellige måder, du kan opbygge dem på. Prøv at forbedre de linjediagrammer, du lavede i denne lektion, med andre metoder, der er nævnt i dokumentationen.

## Opgave

[Dyk ned i bistadet](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->