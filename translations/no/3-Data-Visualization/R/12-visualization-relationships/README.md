# Visualisering av sammenhenger: Alt om honning 🍯

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/no/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualisering av sammenhenger – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

Fortsett med eksemplene våre med fokus på naturen, og utforsk sammenhenger mellom honningproduksjon, antall bifolk, avkastning og pris ved hjelp av et datasett basert på [USAs landbruksdepartement](https://www.nass.usda.gov/About_NASS/index.php). Radene beskriver delstater og år, ikke honningvarianter.

Datasettet inneholder 626 observasjoner av rapporterende delstat/år fra 1998–2012. Kolonnene registrerer antall bifolk, avkastning per bifolk, totalproduksjon, lagerbeholdning, pris per pund og produksjonsverdi. Ikke alle delstater er representert hvert år.

Du kan undersøke hvordan produksjon og pris varierer innenfor en delstat, eller sammenligne avkastning per bifolk mellom delstater. Perioden overlapper med rapporter om [kolonikollapsforstyrrelse](https://npic.orst.edu/envir/ccd.html), men dette datasettet inneholder ingen direkte mål på denne forstyrrelsen, sykdom eller helsetilstanden til individuelle bier.

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Bruk `geom_point()` og `geom_line()` fra ggplot2 til å utforske [statistiske sammenhenger](https://ggplot2.tidyverse.org/). Begynn med enkeltobservasjoner, og oppsummer deretter verdiene som trengs for en årlig linje, uttrykkelig.

## Spredningsdiagrammer

Bruk et spredningsdiagram til å vise hvordan honningprisen har utviklet seg fra år til år, per delstat. ggplot2 bruker `ggplot` og `geom_point`til å gruppere delstatsdataene på en praktisk måte og vise datapunkter for både kategoriske og numeriske data. 

La oss begynne med å importere dataene:

Start R i denne leksjonskatalogen med `ggplot2` allerede installert; se [veiledningen for oppsett og validering av R](../README.md). De 626 observasjonene dekker 44 rapporterende delstater i perioden 1998–2012, med varierende dekning fra år til år. Produksjon måles i pund, avkastning i pund per bifolk og priser i nominelle amerikanske dollar per pund (ikke inflasjonsjustert). Dette historiske datasettet kan ikke fastslå årsaker til endringer i bienes helse eller beskrive dagens forhold.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Du legger merke til at honningdataene har flere interessante kolonner, blant annet år og pris per pund. La oss utforske disse dataene gruppert etter delstat i USA:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Lag et enkelt spredningsdiagram for å vise sammenhengen mellom prisen per pund honning og opprinnelsesdelstaten i USA. Gjør `y` aksen høy nok til å vise alle delstatene:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![spredningsdiagram 1](../../../../../translated_images/no/scatter1.86b8900674d88b26.webp)

La oss nå knytte år til en kontinuerlig fargeskala for å vise når hver observasjon ble registrert:

> ✅ Lær om de perseptuelt ensartede [viridis-fargeskalaene](https://ggplot2.tidyverse.org/reference/scale_viridis.html), som er laget for å fungere godt ved vanlige former for fargesynssvikt.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![spredningsdiagram 2](../../../../../translated_images/no/scatter2.4d1cbc693bad20e2.webp)

Se på de faktiske verdiene for en delstat i stedet for å stole bare på fargene. Arizonas nominelle pris er høyere mot slutten av perioden enn i begynnelsen, men den øker ikke hvert år. Behold tabellen ved siden av diagrammet som en tilgjengelig måte å finne de nøyaktige verdiene på:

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


En annen måte å kode år på er med prikkstørrelse. Større prikker representerer senere år, ikke høyere priser; den horisontale plasseringen viser fortsatt prisen. Behold størrelsesforklaringen slik at du kan skille mellom disse kodingene.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Du kan se at prikkene gradvis blir større.

![spredningsdiagram 3](../../../../../translated_images/no/scatter3.722d21e6f20b3ea2.webp)

Kan endringer i produksjonen bidra til å forklare prismønstrene? Dette er et spørsmål som bør undersøkes, ikke en konklusjon. Disse registreringene alene kan ikke skille mellom tilbud, etterspørsel, inflasjon, endringer i rapporteringen eller miljøpåvirkning. Begynn med å sammenligne årlige sammendrag.

## Linjediagrammer

Spørsmål: Har prisen på honning per pund økt tydelig fra år til år? Dette finner du enklest ut ved å lage et enkelt linjediagram:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` er det uvektede gjennomsnittet av prisene i rapporterende delstater, ikke en nasjonal pris vektet etter produksjon. `totalprod` og `numcol` er totaler for rapporterende delstater; `yieldpercol` er total produksjon delt på totalt antall bifolk. `geom_line()` kobler sammen disse eksplisitte årlige sammendragene uten glatting eller konfidensbånd. Et intervall rundt delstatsgjennomsnitt sier ikke noe om usikkerheten i en nasjonal total.

Gjennomsnittsprisen i delstatene stiger generelt gjennom hele perioden, men ikke hvert år. Den øker for eksempel fra omtrent $1.37/per pund i 2002 til $1.49/per pund i 2003, før den faller til $1.28/per pund i 2004. Antallet rapporterende delstater endres også fra 44 til 41 i 2004.

![linjediagram 1](../../../../../translated_images/no/line1.299b576fbb2a59e6.webp)

Økte eller sank honningproduksjonen i rapporterende delstater fra 2002 til 2003? Sammenlign årstotalene:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![linjediagram 2](../../../../../translated_images/no/line2.3b18fcda7176ceba.webp)

Produksjonen øker fra 171 265 000 pund i 2002 til 181 372 000 pund i 2003, med 44 rapporterende delstater begge årene. Både produksjonen og gjennomsnittsprisen i delstatene steg i dette tidsrommet; en enkel forklaring om at «mindre produksjon betyr høyere pris» beskriver ikke denne sammenligningen.

Denne sammenligningen fastslår ikke årsaken til prisendringen. Deretter kan du se på observasjonene på delstatsnivå for å undersøke hvilke mønstre som skjules av årstotalene.

## Fasettinndelte rutenett

Et **fasettinndelt rutenett** gjentar det samme diagrammet i separate paneler for grupper av observasjoner (her, ett år per panel). Bruk de samme aksevariablene og skalaene for å gjøre sammenligningen enklere. ggplot2 tegner hver/årsobservasjon for en delstat som et punkt; ikke koble sammen ulike delstater med en linje, siden de ikke har noen naturlig rekkefølge langs denne aksen.

Lag et fasettinndelt rutenett ved å bruke `facet_wrap` slik det anbefales i [dokumentasjonen for ggplot2](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

I denne visualiseringen kan du sammenligne avkastning per bifolk og antall bifolk fra år til år, side om side, med kolonnene ordnet i rader på 3:

![fasettinndelt rutenett](../../../../../translated_images/no/facet.491ad90d61c2a7cc.webp)

Se etter delstater med uvanlig høyt antall bifolk eller høy avkastning, og kontroller interessante punkter mot tabellen. Paneler som ser like ut, beviser ikke at forholdene var uendret.

## Diagrammer med to linjer

Et **linjediagram med to y-akser** bruker én felles horisontal akse, men gir hver dataserie sin egen vertikale skala. R-funksjonene `par()` og `plot()` lar deg sammenligne totalt antall bifolk med avkastning per bifolk, som har ulike måleenheter. Les hver linje mot sin egen merkede akse:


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

![overlagrede diagrammer](../../../../../translated_images/no/dual-line.fc4665f360a54018.webp)

Akser med to skalaer bruker uavhengig valgte skalaer; krysningspunktene innebærer verken like verdier eller årsakssammenheng. Prøv separate, vertikalt justerte diagrammer som et alternativ. De historiske bildene ovenfor er fra før de eksplisitte totalene og fasetterte spredningsdiagrammene: Tolk den gjeldende koden, perioden 1998–2012 og den varierende dekningen av rapporterende delstater, ikke bienes helse i dag.

Heia, bier!!

🐝❤️

## 🚀 Utfordring

I denne leksjonen lærte du litt mer om andre bruksområder for spredningsdiagrammer og linjerutenett, blant annet fasettinndelte rutenett. Utfordre deg selv til å lage et fasettinndelt rutenett med et annet datasett, kanskje et du brukte før disse leksjonene. Legg merke til hvor lang tid det tar å lage, og hvor nøye du må være med hvor mange rutenett du må tegne med disse teknikkene.

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Repetisjon og selvstudium

Linjediagrammer kan være enkle eller ganske komplekse. Les litt i [dokumentasjonen for ggplot2](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) om de ulike måtene du kan lage dem på. Prøv å forbedre linjediagrammene du laget i denne leksjonen ved hjelp av andre metoder som er oppført i dokumentasjonen.

## Oppgave

[Dykk ned i bikuben](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->