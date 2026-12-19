# Visualisera samband: All About Honey 🍯

|![ Sketchnnteckning av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sv/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualisera samband – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

Fortsätt med våra naturinriktade exempel och utforska samband mellan honungsproduktion, antal bisamhällen, avkastning och pris med hjälp av en datamängd som hämtats från [USA:s jordbruksdepartement](https://www.nass.usda.gov/About_NASS/index.php). Raderna beskriver delstater och år, inte honungssorter.

Den här historiska datamängden innehåller 626 observationer från 44 amerikanska delstater under 1998–2012, med en rad per rapporterande delstat/och år. Täckningen varierar mellan åren. Priserna anges i nominella USD per pund (och är inte inflationsjusterade); produktionen mäts i pund och avkastningen i pund per bisamhälle. Observationerna kan visa samband, men kan inte fastställa vad som orsakade förändringar i binas hälsa eller beskriva dagens förhållanden.

Du kan undersöka hur produktion och pris varierar inom en delstat eller jämföra avkastningen per bisamhälle mellan delstater. Perioden överlappar med rapporter om [kolonikollapsstörning](https://npic.orst.edu/envir/ccd.html), men den här datamängden innehåller inga direkta mått på den störningen, sjukdomar eller enskilda bins hälsa.

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/22)

I den här lektionen kan du använda Seaborn, som du har använt tidigare, som ett bra bibliotek för att visualisera samband mellan variabler. Särskilt intressant är användningen av Seaborns `relplot` funktion som snabbt visualiserar ”[statistiska samband](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)” med hjälp av punktdiagram och linjediagram, så att dataanalytikern lättare kan förstå hur variablerna förhåller sig till varandra.

## Punktdiagram

Använd ett punktdiagram för att visa hur honungspriset har förändrats från år till år i varje delstat. Seaborn grupperar delstatsdata praktiskt med hjälp av `relplot`och visar datapunkter för både kategoriska och numeriska data. 

Vi börjar med att importera data och Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Du ser att honungsdata innehåller flera intressanta kolumner, däribland år och pris per pund. Låt oss utforska dessa data grupperade efter delstat i USA:

| delstat | antal bisamhällen | avkastning per bisamhälle | total produktion | lager   | pris per pund | produktionsvärde | år |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| Alabama    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| Arizona    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| Arkansas    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| Kalifornien    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| Colorado    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Skapa ett enkelt punktdiagram som visar sambandet mellan honungens pris per pund och den amerikanska delstat där den producerats. Gör `y` axeln tillräckligt hög för att visa alla delstater:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![punktdiagram 1](../../../../translated_images/sv/scatter1.5e1aa5fd6706c5d1.webp)

Visa nu samma data med en honungsfärgad palett för att visa hur priset förändras över åren. Lägg till parametern ”hue” för att visa förändringen från år till år:

> ✅ För ordnade värden som årtal väljer du en sekventiell palett med en tydlig övergång från ljust till mörkt. Se [Seaborns guide till färgpaletter](https://seaborn.pydata.org/tutorial/color_palettes.html). Behåll en teckenförklaring och ett tabellalternativ; färg är inte tillgängligt för alla läsare.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![punktdiagram 2](../../../../translated_images/sv/scatter2.c0041a58621ca702.webp)

Kontrollera en delstats faktiska värden i stället för att enbart förlita dig på färgerna. Arizonas nominella pris är högre i slutet av perioden än i början, men det ökar inte varje år:

| delstat | antal bisamhällen | avkastning per bisamhälle | total produktion | lager  | pris per pund | produktionsvärde | år |
| ----- | ------ | ----------- | --------- | ------- | ---------- | --------- | ---- |
| Arizona    | 55000  | 60          | 3300000   | 1485000 | 0.64       | 2112000   | 1998 |
| Arizona    | 52000  | 62          | 3224000   | 1548000 | 0.62       | 1999000   | 1999 |
| Arizona    | 40000  | 59          | 2360000   | 1322000 | 0.73       | 1723000   | 2000 |
| Arizona    | 43000  | 59          | 2537000   | 1142000 | 0.72       | 1827000   | 2001 |
| Arizona    | 38000  | 63          | 2394000   | 1197000 | 1.08       | 2586000   | 2002 |
| Arizona    | 35000  | 72          | 2520000   | 983000  | 1.34       | 3377000   | 2003 |
| Arizona    | 32000  | 55          | 1760000   | 774000  | 1.11       | 1954000   | 2004 |
| Arizona    | 36000  | 50          | 1800000   | 720000  | 1.04       | 1872000   | 2005 |
| Arizona    | 30000  | 65          | 1950000   | 839000  | 0.91       | 1775000   | 2006 |
| Arizona    | 30000  | 64          | 1920000   | 902000  | 1.26       | 2419000   | 2007 |
| Arizona    | 25000  | 64          | 1600000   | 336000  | 1.26       | 2016000   | 2008 |
| Arizona    | 20000  | 52          | 1040000   | 562000  | 1.45       | 1508000   | 2009 |
| Arizona    | 24000  | 77          | 1848000   | 665000  | 1.52       | 2809000   | 2010 |
| Arizona    | 23000  | 53          | 1219000   | 427000  | 1.55       | 1889000   | 2011 |
| Arizona    | 22000  | 46          | 1012000   | 253000  | 1.79       | 1811000   | 2012 |


Ett annat sätt att koda årtal är med punktstorlek i stället för färg. Större punkter representerar senare år, inte högre priser; den horisontella positionen visar fortfarande priset. En storleksförklaring hjälper läsarna att skilja mellan de två kodningarna:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Du kan se att punkterna gradvis blir större.

![punktdiagram 3](../../../../translated_images/sv/scatter3.3c160a3d1dcb36b3.webp)

Kan förändringar i produktionen bidra till att förklara prismönstren? Det här är en fråga att undersöka, inte en slutsats. Enbart dessa uppgifter kan inte skilja mellan utbud, efterfrågan, inflation, ändringar i rapporteringen eller miljöeffekter. Börja med att jämföra årsvisa sammanställningar.

## Linjediagram

Fråga: Stiger honungens pris per pund tydligt från år till år? Det enklaste sättet att ta reda på det är att skapa ett enda linjediagram:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Det genomsnittliga priset per delstat stiger i allmänhet under hela perioden, men inte varje år. Exempelvis stiger det från ungefär $1.37/per pund år 2002 till $1.49/per pund år 2003 och sjunker sedan till $1.28/per pund år 2004. Antalet rapporterande delstater ändras också från 44 till 41 år 2004.

![linjediagram 1](../../../../translated_images/sv/line1.f36eb465229a3b1f.webp)

✅ Vi beräknar uttryckligen sammanställningar före visualiseringen: `mean_price` är det oviktade medelvärdet av priserna i de rapporterande delstaterna, inte ett produktionsviktat nationellt pris. `totalprod` och `numcol` är summor för de rapporterande delstaterna. `yieldpercol` är den totala produktionen dividerad med det totala antalet bisamhällen (en avkastning viktad efter antal bisamhällen). `estimator=None, errorbar=None` förhindrar en andra aggregering eller ett konfidensband baserat på bootstrap. Ett intervall kring ett genomsnitt för delstaterna uttrycker inte osäkerhet kring en nationell totalsumma. Se [Seaborns relationsguide](https://seaborn.pydata.org/tutorial/relational.html).

Ökade eller minskade honungsproduktionen i de rapporterande delstaterna från 2002 till 2003? Jämför årssummorna:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![linjediagram 2](../../../../translated_images/sv/line2.a5b3493dc01058af.webp)

Produktionen ökar från 171 265 000 lb år 2002 till 181 372 000 lb år 2003, med 44 rapporterande delstater båda åren. Både produktionen och det genomsnittliga priset per delstat steg under den perioden; en enkel förklaring som ”mindre produktion innebär högre pris” beskriver inte den här jämförelsen.

Den här jämförelsen fastställer inte orsaken till prisförändringen. Titta härnäst på observationerna per delstat för att se vilka mönster som döljs av årssummorna.

## Facetdiagram

Ett **facetdiagram** upprepar samma diagram i separata paneler för olika grupper av observationer. Här visar varje panel ett år med samma axelvariabler och skalor, vilket gör jämförelser enklare. Femton årsvisa paneler är redan många: undvik att dela upp både efter delstat och år om läsarna då får svårt att följa resultatet.

Skapa ett facetdiagram genom att fortsätta använda `relplot` enligt rekommendationen i [Seaborns dokumentation](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Varje punkt är en observation för en delstat/och ett år. Dra inte linjer mellan olika delstater: de har ingen naturlig ordningsföljd längs den här axeln. Jämför avkastning och antal bisamhällen för varje år, med tre paneler per rad:

![facetdiagram](../../../../translated_images/sv/facet.6a34851dcd540050.webp)

Leta efter delstater med ovanligt många bisamhällen eller hög avkastning, och kontrollera intressanta punkter mot tabellen. Paneler som ser likartade ut bevisar inte att förhållandena var oförändrade.

## Diagram med två linjer

Ett **linjediagram med två y-axlar** har en gemensam horisontell axel men en separat vertikal skala för varje dataserie. Matplotlibs [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) låter dig jämföra det totala antalet bisamhällen med avkastningen per bisamhälle, som har olika enheter. Läs av varje linje mot dess egen märkta axel:

```python
fig, ax = plt.subplots(figsize=(12,6))
sns.lineplot(data=annual, x='year', y='numcol', ax=ax, estimator=None, errorbar=None,
             label='Reporting-state colonies', legend=False)
ax.set(xlabel='Year', ylabel='Total colonies', title='Honey production, 1998–2012')

ax2 = ax.twinx()
sns.lineplot(data=annual, x='year', y='yieldpercol', ax=ax2, color='r',
             estimator=None, errorbar=None, label='Colony-weighted yield', legend=False)
ax2.set_ylabel('Yield per colony (lb)')
ax.figure.legend();
```

![överlagrade diagram](../../../../translated_images/sv/dual-line.a4c28ce659603fab.webp)

Y-axlarna har oberoende skalor: skärningspunkter innebär varken lika värden eller orsakssamband. Prova separata, vertikalt justerade diagram som ett mindre tvetydigt alternativ. De historiska bilderna ovan visar tidigare versioner; de körbara exemplen visar nu uttryckligen rapporterade totalsummor, viktad avkastning och punktdiagram med facetter. Tolkningen gäller endast perioden 1998–2012; kontrollera `annual['states']` om täckningen förändras.

Heja bina!!

🐝❤️

## 🚀 Utmaning

I den här lektionen har du lärt dig lite mer om andra användningsområden för punktdiagram och linjediagram, däribland facetdiagram. Utmana dig själv genom att skapa ett facetdiagram med en annan datamängd, kanske en som du använde före de här lektionerna. Lägg märke till hur lång tid det tar att skapa diagrammet och tänk på hur noga du behöver välja hur många paneler du ska rita med de här teknikerna.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Repetition och självstudier

Linjediagram kan vara enkla eller ganska komplexa. Läs lite i [Seaborns dokumentation](https://seaborn.pydata.org/generated/seaborn.lineplot.html) om de olika sätten att skapa dem. Försök att förbättra linjediagrammen från den här lektionen med andra metoder som beskrivs i dokumentationen.

## Uppgift

[Dyk ner i bikupan](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->