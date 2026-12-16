# Visualisera relationer: Allt About Honey 🍯

|![ Sketchnanteckning av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/sv/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualisera relationer – _Skissanteckning av [@nitya](https://twitter.com/nitya)_ |

Fortsätt med våra naturinriktade exempel och utforska sambanden mellan honungsproduktion, antal bisamhällen, avkastning och pris med hjälp av en datamängd som hämtats från [USA:s jordbruksdepartement](https://www.nass.usda.gov/About_NASS/index.php). Raderna beskriver delstater och år, inte honungssorter.

Datamängden innehåller 626 observationer för rapporterande delstater/och år från 1998 till 2012. Kolumnerna innehåller antal bisamhällen, avkastning per bisamhälle, total produktion, lager, pris per pund och produktionsvärde. Alla delstater förekommer inte varje år.

Du kan undersöka hur produktion och pris varierar inom en delstat eller jämföra avkastningen per bisamhälle mellan delstater. Perioden sammanfaller med rapporter om [kolonikollapsstörning](https://npic.orst.edu/envir/ccd.html), men den här datamängden innehåller inga direkta mått på störningen, sjukdomar eller enskilda bins hälsa.

## [Quiz före föreläsningen](https://ff-quizzes.netlify.app/en/ds/quiz/22)

Använd ggplot2:s `geom_point()` och `geom_line()` för att utforska [statistiska samband](https://ggplot2.tidyverse.org/). Börja med enskilda observationer och sammanfatta sedan uttryckligen de värden som behövs för en årlig linje.

## Spridningsdiagram

Använd ett spridningsdiagram för att visa hur honungspriset har utvecklats år för år i varje delstat. ggplot2, med hjälp av `ggplot` och `geom_point`, grupperar enkelt delstatsdata och visar datapunkter för både kategoriska och numeriska data. 

Börja med att importera data:

Starta R i den här lektionskatalogen med `ggplot2` redan installerat; se [guiden för R-installation och validering](../README.md). De 626 observationerna omfattar 44 rapporterande delstater under 1998–2012, med varierande täckning mellan åren. Produktion mäts i pund, avkastning i pund per bisamhälle och priser i nominella USD per pund (inte inflationsjusterade). Den här historiska datamängden kan inte fastställa orsaker till förändringar i bihälsa eller beskriva dagens förhållanden.

```r
honey=read.csv('../../../data/honey.csv')
head(honey)
```

Du ser att honungsdata innehåller flera intressanta kolumner, bland annat år och pris per pund. Utforska dessa data grupperade efter delstat i USA:

| delstat | antal samhällen | avkastning per samhälle | total produktion | lager   | pris per pund | produktionsvärde | år |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |
| FL    | 230000 | 98          |22540000   | 4508000  | 0.64       | 14426000  | 1998 |


Skapa ett enkelt spridningsdiagram som visar sambandet mellan priset per pund honung och dess ursprungsdelstat i USA. Gör `y` axeln tillräckligt hög för att visa alla delstater:

```r
library(ggplot2)
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(colour = "blue")
```

![spridningsdiagram 1](../../../../../translated_images/sv/scatter1.86b8900674d88b26.webp)

Mappa nu år till en kontinuerlig färgskala för att visa när varje observation registrerades:

> ✅ Läs mer om de perceptuellt enhetliga [viridis-färgskalorna](https://ggplot2.tidyverse.org/reference/scale_viridis.html), som är utformade för att fungera väl även vid vanliga former av färgseendedefekt.

```r
ggplot(honey, aes(x = priceperlb, y = state, color=year)) +
  geom_point()+scale_color_viridis_c(name="Year")
```

![spridningsdiagram 2](../../../../../translated_images/sv/scatter2.4d1cbc693bad20e2.webp)

Kontrollera de faktiska värdena för en delstat i stället för att enbart förlita dig på färgerna. Arizonas nominella pris är högre i slutet av perioden än i början, men det ökar inte varje år. Ha tabellen bredvid diagrammet som ett tillgängligt sätt att hitta exakta värden:

| delstat | antal samhällen | avkastning per samhälle | total produktion | lager  | pris per pund | produktionsvärde | år |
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


Ett annat sätt att koda år är med punktstorlek. Större punkter representerar senare år, inte högre priser; den horisontella positionen visar fortfarande priset. Behåll storleksförklaringen så att dessa kodningar går att skilja åt.

```r
ggplot(honey, aes(x = priceperlb, y = state)) +
  geom_point(aes(size = year),colour = "blue") +
  scale_size_continuous(range = c(0.25, 3))
```

Du kan se hur punkterna gradvis blir större.

![spridningsdiagram 3](../../../../../translated_images/sv/scatter3.722d21e6f20b3ea2.webp)

Kan förändringar i produktionen bidra till att förklara prismönster? Det här är en fråga att undersöka, inte en slutsats. Dessa uppgifter räcker inte i sig för att skilja mellan utbud, efterfrågan, inflation, förändringar i rapporteringen eller miljöpåverkan. Börja med att jämföra årliga sammanfattningar.

## Linjediagram

Fråga: Har priset på honung per pund tydligt ökat från år till år? Det enklaste sättet att ta reda på det är att skapa ett enda linjediagram:

```r
annual <- aggregate(cbind(totalprod, numcol) ~ year, honey, sum)
prices <- aggregate(priceperlb ~ year, honey, mean)
annual <- merge(annual, prices, by="year")
annual$yieldpercol <- annual$totalprod / annual$numcol
ggplot(annual, aes(year, priceperlb)) +
  geom_line() + labs(x="Year", y="Mean state price (USD/lb)")
```

`priceperlb` är det oviktade medelvärdet av priserna i de rapporterande delstaterna, inte ett viktat nationellt pris. `totalprod` och `numcol` är totalsummor för rapporterande delstater; `yieldpercol` är den totala produktionen dividerad med det totala antalet bisamhällen. `geom_line()` kopplar samman dessa uttryckliga årsvisa sammanfattningar utan utjämning eller konfidensband. Ett intervall kring delstatsmedelvärden skulle inte mäta osäkerheten kring en nationell totalsumma.

Delstaternas genomsnittspris stiger i allmänhet under hela perioden, men inte varje år. Det stiger till exempel från cirka $1.37/per pund år 2002 till $1.49/per pund år 2003 och sjunker sedan till $1.28/per pund år 2004. Antalet rapporterande delstater ändras också från 44 till 41 år 2004.

![linjediagram 1](../../../../../translated_images/sv/line1.299b576fbb2a59e6.webp)

Ökade eller minskade honungsproduktionen i de rapporterande delstaterna från 2002 till 2003? Jämför årssummorna:

```r
ggplot(annual, aes(year, totalprod)) +
  geom_line() + labs(x="Year", y="Reporting-state production (lb)")
```

![linjediagram 2](../../../../../translated_images/sv/line2.3b18fcda7176ceba.webp)

Produktionen ökar från 171 265 000 pund år 2002 till 181 372 000 pund år 2003, med 44 rapporterande delstater båda åren. Både produktionen och delstaternas genomsnittspris steg under perioden; en enkel förklaring som att ”mindre produktion innebär högre pris” beskriver inte den här jämförelsen.

Den här jämförelsen fastställer inte orsaken till prisförändringen. Granska härnäst observationerna på delstatsnivå för att se vilka mönster som döljs av årssummorna.

## Facet-rutnät

Ett **facet-rutnät** upprepar samma diagram i separata paneler för grupper av observationer (här, ett år per panel). Använd samma axelvariabler och skalor för att göra jämförelser enklare. ggplot2 ritar varje kombination av delstat och/år som en punkt; dra inte linjer mellan olika delstater, eftersom de inte har någon naturlig ordning längs den här axeln.

Skapa ett facet-rutnät med `facet_wrap` enligt rekommendationen från [ggplot2-dokumentationen](https://ggplot2.tidyverse.org/reference/facet_wrap.html). 

```r
ggplot(honey, aes(x=yieldpercol, y=numcol)) +
  geom_point() + facet_wrap(vars(year), ncol=3) +
  labs(x="Yield per colony (lb)", y="Number of colonies")
```

I den här visualiseringen kan du jämföra avkastningen per bisamhälle och antalet bisamhällen år för år, sida vid sida, med radbrytning efter 3 kolumner:

![facet-rutnät](../../../../../translated_images/sv/facet.491ad90d61c2a7cc.webp)

Leta efter delstater med ovanligt många bisamhällen eller hög avkastning och kontrollera intressanta punkter mot tabellen. Paneler som ser likadana ut bevisar inte att förhållandena var oförändrade.

## Diagram med två linjer

Ett **linjediagram med två axlar** delar en horisontell axel men ger varje serie en egen vertikal skala. R:s `par()` och `plot()` gör det möjligt att jämföra det totala antalet bisamhällen med avkastningen per bisamhälle, som har olika enheter. Läs av varje linje mot dess egen märkta axel:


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

![diagram ovanpå varandra](../../../../../translated_images/sv/dual-line.fc4665f360a54018.webp)

Dubbla axlar använder skalor som valts oberoende av varandra; där linjerna korsas innebär det varken lika värden eller orsakssamband. Prova i stället separata diagram placerade lodrätt i linje. De historiska bilderna ovan är äldre än de uttryckliga totalsummorna och spridningsdiagrammen med facet-indelning: tolka den aktuella koden, perioden 1998–2012 och den varierande täckningen av rapporterande delstater – inte dagens bihälsa.

Heja bina!!

🐝❤️

## 🚀 Utmaning

I den här lektionen har du lärt dig lite mer om andra sätt att använda spridningsdiagram och linjerutnät, bland annat facet-rutnät. Utmana dig själv genom att skapa ett facet-rutnät med en annan datamängd, kanske en som du använde före de här lektionerna. Lägg märke till hur lång tid det tar att skapa rutnätet och tänk på hur många rutnät du behöver rita med de här teknikerna.

## [Quiz efter föreläsningen](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Repetition och självstudier

Linjediagram kan vara enkla eller ganska komplexa. Läs lite i [ggplot2-dokumentationen](https://ggplot2.tidyverse.org/reference/geom_path.html#:~:text=geom_line()%20connects%20them%20in,which%20cases%20are%20connected%20together) om de olika sätten att skapa dem. Försök att förbättra linjediagrammen du skapade i den här lektionen med andra metoder som beskrivs i dokumentationen.

## Uppgift

[Dyk ner i bikupan](../../12-visualization-relationships/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->