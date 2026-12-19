# Visualisering af relationer: Alt om honning 🍯

|![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualisering af relationer – _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

Fortsæt vores naturfokuserede eksempler, og udforsk relationerne mellem honningproduktion, antal bistader, udbytte og pris ved hjælp af et datasæt baseret på data fra [USA's landbrugsministerium](https://www.nass.usda.gov/About_NASS/index.php). Rækkerne beskriver delstater og år, ikke honningtyper.

Dette historiske datasæt indeholder 626 observationer fra 44 amerikanske delstater fra 1998 til 2012, med én række pr. indberettende delstat/år. Dækningen varierer fra år til år. Priserne er nominelle USD pr. pund (ikke inflationskorrigerede); produktionen måles i pund og udbyttet i pund pr. bistade. Observationerne kan vise sammenhænge, men kan ikke fastslå, hvad der forårsagede ændringer i biernes sundhed, eller beskrive forholdene i dag.

Du kan undersøge, hvordan produktion og pris varierer inden for en delstat, eller sammenligne udbytte pr. bistade mellem delstater. Perioden overlapper med rapporter om [kolonisammenbrudssyndrom](https://npic.orst.edu/envir/ccd.html), men dette datasæt indeholder ingen direkte målinger af syndromet, sygdomme eller de enkelte biers sundhed.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/22)

I denne lektion kan du bruge Seaborn, som du har arbejdet med før, som et godt bibliotek til at visualisere relationer mellem variabler. Særligt interessant er brugen af Seaborns `relplot` funktion, der gør det muligt hurtigt at visualisere '[statistiske sammenhænge](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)' med punktdiagrammer og linjediagrammer, så dataforskeren bedre kan forstå, hvordan variabler hænger sammen.

## Punktdiagrammer

Brug et punktdiagram til at vise, hvordan honningprisen har udviklet sig år for år i hver delstat. Seaborn bruger `relplot`, som bekvemt grupperer dataene efter delstat og viser datapunkter for både kategoriske og numeriske data. 

Lad os begynde med at indlæse dataene og Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Du kan se, at honningdataene indeholder flere interessante kolonner, herunder år og pris pr. pund. Lad os udforske dataene grupperet efter amerikansk delstat:

| delstat | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Opret et grundlæggende punktdiagram, der viser sammenhængen mellem honningens pris pr. pund og den amerikanske delstat, den kommer fra. Gør `y` aksen høj nok til at vise alle delstaterne:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![punktdiagram 1](../../../../translated_images/da/scatter1.5e1aa5fd6706c5d1.webp)

Vis nu de samme data med en honningfarveskala for at vise, hvordan prisen udvikler sig over årene. Det kan du gøre ved at tilføje en parameter for 'hue' for at vise ændringen fra år til år:

> ✅ For ordnede værdier som år skal du vælge en sekventiel palet med en tydelig overgang fra lys til mørk. Se [Seaborns vejledning til farvepaletter](https://seaborn.pydata.org/tutorial/color_palettes.html). Behold en signaturforklaring og et tabelformat som alternativ; farve alene er ikke tilgængeligt for alle læsere.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![punktdiagram 2](../../../../translated_images/da/scatter2.c0041a58621ca702.webp)

Se på en delstats faktiske værdier i stedet for kun at stole på farverne. Arizonas nominelle pris er højere ved periodens slutning end ved dens begyndelse, men den stiger ikke hvert år:

| delstat | numcol | yieldpercol | totalprod | stocks  | priceperlb | prodvalue | year |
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


En anden måde at indkode år på er ved hjælp af prikstørrelse i stedet for farve. Større prikker repræsenterer senere år, ikke højere priser; den vandrette placering viser stadig prisen. En størrelsessignatur hjælper læserne med at skelne mellem de to indkodninger:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Du kan se, at prikkerne gradvist bliver større.

![punktdiagram 3](../../../../translated_images/da/scatter3.3c160a3d1dcb36b3.webp)

Kan ændringer i produktionen være med til at forklare prismønstrene? Det er et spørgsmål, der skal undersøges, ikke en konklusion. Disse registreringer alene kan ikke adskille udbud, efterspørgsel, inflation, ændringer i indberetningen eller miljøpåvirkninger. Begynd med at sammenligne årlige oversigter.

## Linjediagrammer

Spørgsmål: Er der en tydelig stigning i prisen på honning pr. pund fra år til år? Det kan du nemmest finde ud af ved at oprette et enkelt linjediagram:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Den gennemsnitlige pris i delstaterne stiger generelt over hele perioden, men ikke hvert år. For eksempel stiger den fra omkring $1.37/pr. pund i 2002 til $1.49/pr. pund i 2003 og falder derefter til $1.28/pr. pund i 2004. Antallet af indberettende delstater ændres også fra 44 til 41 i 2004.

![linjediagram 1](../../../../translated_images/da/line1.f36eb465229a3b1f.webp)

✅ Vi aggregerer eksplicit før visualisering: `mean_price` er det uvægtede gennemsnit af priserne i de indberettende delstater, ikke en produktionsvægtet national pris. `totalprod` og `numcol` er totaler for de indberettende delstater. `yieldpercol` er den samlede produktion divideret med det samlede antal bistader (et bistadevægte udbytte). `estimator=None, errorbar=None` forhindrer en ny aggregering eller et bootstrap-konfidensbånd. Et interval omkring et gennemsnit af delstater ville ikke udtrykke usikkerheden ved en national total. Se [Seaborns vejledning om relationer](https://seaborn.pydata.org/tutorial/relational.html).

Steg eller faldt honningproduktionen i de indberettende delstater fra 2002 til 2003? Sammenlign de årlige totaler:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![linjediagram 2](../../../../translated_images/da/line2.a5b3493dc01058af.webp)

Produktionen steg fra 171.265.000 pund i 2002 til 181.372.000 pund i 2003, med 44 indberettende delstater i begge år. Både produktionen og den gennemsnitlige pris i delstaterne steg i perioden; en enkel forklaring om, at »mindre produktion betyder en højere pris«, beskriver ikke denne sammenligning.

Denne sammenligning fastslår ikke årsagen til prisændringen. Undersøg derefter observationerne på delstatsniveau for at se, hvilke mønstre der skjules af de årlige totaler.

## Facetgitre

Et **facetgitter** gentager det samme diagram i separate paneler for grupper af observationer. Her viser hvert panel ét år med de samme aksevariabler og skalaer, hvilket gør sammenligninger lettere. Femten årlige paneler er allerede mange: Undgå at opdele efter både delstat og år, medmindre læserne stadig kan overskue resultatet.

Opret et facetgitter ved fortsat at bruge `relplot` som anbefalet i [Seaborns dokumentation](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Hvert punkt er en observation for en delstat/og et år. Forbind ikke forskellige delstater med en linje: De har ingen naturlig rækkefølge langs denne akse. Sammenlign udbytte og antal bistader for hvert år med tre facetter pr. række:

![facetgitter](../../../../translated_images/da/facet.6a34851dcd540050.webp)

Se efter delstater med usædvanligt mange bistader eller høje udbytter, og kontrollér interessante punkter i tabellen. Paneler, der ligner hinanden, beviser ikke, at forholdene var uændrede.

## Diagrammer med to linjer

Et **linjediagram med to y-akser** har én fælles vandret akse, men hver dataserie har sin egen lodrette skala. Matplotlibs [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) lader dig sammenligne det samlede antal bistader med udbyttet pr. bistade, som har forskellige enheder. Aflæs hver linje på dens egen akse med tydelig mærkning:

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

![overlejrede diagrammer](../../../../translated_images/da/dual-line.a4c28ce659603fab.webp)

De to akser har uafhængigt valgte skalaer: Skæringspunkter betyder ikke, at værdierne er ens, eller at der er en årsagssammenhæng. Prøv separate, lodret justerede diagrammer som et mindre tvetydigt alternativ. De historiske billeder ovenfor viser tidligere versioner; de kørbare eksempler viser nu eksplicitte totaler for indberettende delstater, vægtet udbytte og punktdiagrammer med facetter. Fortolk kun perioden 1998–2012, og kontrollér `annual['states']` for ændringer i dækningen.

Så af sted, bier!!

🐝❤️

## 🚀 Udfordring

I denne lektion har du lært lidt mere om andre anvendelser af punktdiagrammer og linjegitre, herunder facetgitre. Udfordr dig selv ved at oprette et facetgitter med et andet datasæt, måske et du brugte før disse lektioner. Læg mærke til, hvor lang tid det tager at oprette, og vær opmærksom på, hvor mange gitre du skal tegne med disse teknikker.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Gennemgang og selvstudium

Linjediagrammer kan være enkle eller ret komplekse. Læs lidt i [Seaborns dokumentation](https://seaborn.pydata.org/generated/seaborn.lineplot.html) om de forskellige måder, du kan oprette dem på. Prøv at forbedre de linjediagrammer, du lavede i denne lektion, med andre metoder, der er beskrevet i dokumentationen.

## Opgave

[Dyk ned i bistadet](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->