# Visualisering av sammenhenger: Alt om honning 🍯

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/no/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Visualisering av sammenhenger – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

Som en fortsettelse av eksemplene våre med naturtema kan du utforske sammenhengene mellom honningproduksjon, antall bikolonier, avkastning og pris ved hjelp av et datasett basert på [USAs landbruksdepartement](https://www.nass.usda.gov/About_NASS/index.php). Radene beskriver delstater og år, ikke honningvarianter.

Dette historiske datasettet har 626 observasjoner fra 44 amerikanske delstater i perioden 1998–2012, med én rad per rapporterende delstat/år. Dekningen varierer fra år til år. Prisene er nominelle amerikanske dollar per pund (ikke inflasjonsjustert); produksjonen måles i pund og avkastningen i pund per koloni. Disse observasjonene kan vise sammenhenger, men kan ikke fastslå hva som forårsaket endringer i bienes helse eller beskrive forholdene i dag.

Du kan undersøke hvordan produksjon og pris varierer innenfor en delstat, eller sammenligne avkastningen per koloni mellom delstater. Perioden overlapper med rapporter om [kolonikollapslidelse](https://npic.orst.edu/envir/ccd.html), men dette datasettet inneholder ingen direkte målinger av denne lidelsen, sykdom eller helsen til enkeltbier.

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/22)

I denne leksjonen kan du bruke Seaborn, som du har brukt før, som et godt bibliotek for å visualisere sammenhenger mellom variabler. Særlig interessant er bruken av Seaborns `relplot` funksjon, som gjør det mulig å visualisere «[statistiske sammenhenger](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)» raskt med punktdiagrammer og linjediagrammer, slik at dataforskere lettere kan forstå hvordan variabler henger sammen.

## Punktdiagrammer

Bruk et punktdiagram for å vise hvordan prisen på honning har utviklet seg fra år til år i hver delstat. Seaborn bruker `relplot`, som praktisk grupperer delstatsdataene og viser datapunkter for både kategoriske og numeriske data. 

La oss begynne med å importere dataene og Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Du ser at honningdataene har flere interessante kolonner, blant annet år og pris per pund. La oss utforske disse dataene gruppert etter delstat i USA:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Lag et enkelt punktdiagram for å vise sammenhengen mellom prisen per pund honning og hvilken delstat i USA den kommer fra. Sørg for at `y` aksen er høy nok til å vise alle delstatene:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![punktdiagram 1](../../../../translated_images/no/scatter1.5e1aa5fd6706c5d1.webp)

Vis nå de samme dataene med et fargeskjema i honningtoner for å vise hvordan prisen utvikler seg over årene. Du kan gjøre dette ved å legge til en «hue»-parameter for å vise endringen fra år til år:

> ✅ For ordnede verdier som år bør du velge en sekvensiell palett med en tydelig overgang fra lyst til mørkt. Se [Seaborns veiledning for fargepaletter](https://seaborn.pydata.org/tutorial/color_palettes.html). Behold en tegnforklaring og et tabellalternativ; farge alene er ikke tilgjengelig for alle lesere.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![punktdiagram 2](../../../../translated_images/no/scatter2.c0041a58621ca702.webp)

Sjekk de faktiske verdiene for en delstat i stedet for å stole bare på fargene. Den nominelle prisen i Arizona er høyere ved slutten av perioden enn ved begynnelsen, men den øker ikke hvert år:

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


En annen måte å kode år på er å bruke prikkstørrelse i stedet for farge. Større prikker representerer senere år, ikke høyere priser; den horisontale plasseringen viser fortsatt prisen. En tegnforklaring for størrelsen hjelper leserne med å skille mellom de to kodingene:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Du kan se at prikkene gradvis blir større.

![punktdiagram 3](../../../../translated_images/no/scatter3.3c160a3d1dcb36b3.webp)

Kan endringer i produksjonen bidra til å forklare prismønstrene? Dette er et spørsmål som bør undersøkes, ikke en konklusjon. Disse registreringene alene kan ikke skille mellom tilbud, etterspørsel, inflasjon, endringer i rapporteringen eller miljøpåvirkning. Begynn med å sammenligne årsoppsummeringer.

## Linjediagrammer

Spørsmål: Har prisen på honning per pund økt tydelig fra år til år? Det enkleste er å finne ut av dette ved å lage ett enkelt linjediagram:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

Gjennomsnittsprisen per delstat stiger generelt i løpet av hele perioden, men ikke hvert år. For eksempel stiger den fra omtrent $1.37/lb i 2002 til $1.49/lb i 2003, før den faller til $1.28/lb i 2004. Antallet rapporterende delstater endres også fra 44 til 41 i 2004.

![linjediagram 1](../../../../translated_images/no/line1.f36eb465229a3b1f.webp)

✅ Vi beregner aggregater eksplisitt før plotting: `mean_price` er det uvektede gjennomsnittet av prisene i rapporterende delstater, ikke en produksjonsvektet nasjonal pris. `totalprod` og `numcol` er totaler for de rapporterende delstatene. `yieldpercol` er total produksjon delt på totalt antall kolonier (en kolonivektet avkastning). `estimator=None, errorbar=None` hindrer en ny aggregering eller et bootstrap-konfidensbånd. Et intervall rundt et gjennomsnitt for delstatene uttrykker ikke usikkerheten rundt en nasjonal total. Se [Seaborns veiledning om relasjonsdiagrammer](https://seaborn.pydata.org/tutorial/relational.html).

Økte eller sank honningproduksjonen i rapporterende delstater fra 2002 til 2003? Sammenlign årstotalene:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![linjediagram 2](../../../../translated_images/no/line2.a5b3493dc01058af.webp)

Produksjonen øker fra 171 265 000 lb i 2002 til 181 372 000 lb i 2003, med 44 rapporterende delstater begge årene. Både produksjonen og gjennomsnittsprisen per delstat steg i denne perioden; en enkel forklaring om at «lavere produksjon gir høyere pris» beskriver ikke denne sammenligningen.

Denne sammenligningen fastslår ikke årsaken til prisendringen. Deretter kan du undersøke observasjonene på delstatsnivå for å se hvilke mønstre som skjules av årstotalene.

## Fasettinndelinger

En **fasettinndeling** gjentar det samme diagrammet i separate paneler for ulike grupper av observasjoner. Her viser hvert panel ett år med de samme aksevariablene og skalaene, noe som gjør sammenligninger enklere. Femten årspaneler er allerede mange: Unngå å dele inn etter både delstat og år med mindre leserne fortsatt kan forstå resultatet.

Lag en fasettinndeling ved å fortsette å bruke `relplot` som anbefalt i [Seaborns dokumentasjon](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Hvert punkt er en delstats/årsobservasjon. Ikke forbind ulike delstater med en linje: De har ingen naturlig rekkefølge langs denne aksen. Sammenlign avkastning og kolonitall for hvert år, med tre fasetter per rad:

![fasettinndeling](../../../../translated_images/no/facet.6a34851dcd540050.webp)

Se etter delstater med uvanlig høye kolonitall eller høy avkastning, og kontroller alle interessante punkter mot tabellen. Paneler som ligner på hverandre, beviser ikke at forholdene var uendret.

## Diagrammer med to linjer

Et **linjediagram med to y-akser** har én felles x-akse, men en egen y-akse for hver serie. Matplotlibs [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) lar deg sammenligne totalt antall kolonier med avkastning per koloni, som har ulike måleenheter. Les hver linje mot sin egen merkede akse:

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

![overlagrede diagrammer](../../../../translated_images/no/dual-line.a4c28ce659603fab.webp)

To y-akser har uavhengig valgte skalaer: Kryssinger betyr ikke at verdiene er like eller at det finnes en årsakssammenheng. Prøv heller separate, vertikalt justerte diagrammer for å unngå tvetydighet. De historiske bildene ovenfor viser tidligere versjoner; de kjørbare eksemplene viser nå eksplisitte totaler for rapporterende delstater, vektet avkastning og punktdiagrammer med fasetter. Tolk bare perioden 1998–2012, og kontroller `annual['states']` for endringer i datadekningen.

Heia, bier!!

🐝❤️

## 🚀 Utfordring

I denne leksjonen har du lært litt mer om andre bruksområder for punktdiagrammer og linjerutenett, blant annet fasettinndelinger. Utfordre deg selv til å lage en fasettinndeling med et annet datasett, kanskje et du brukte før disse leksjonene. Legg merke til hvor lang tid det tar å lage den, og husk å tenke nøye gjennom hvor mange rutenett du trenger å tegne med disse teknikkene.

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Repetisjon og selvstudium

Linjediagrammer kan være enkle eller ganske komplekse. Les litt i [Seaborns dokumentasjon](https://seaborn.pydata.org/generated/seaborn.lineplot.html) om de ulike måtene du kan lage dem på. Prøv å forbedre linjediagrammene du laget i denne leksjonen, ved hjelp av andre metodene som er oppført i dokumentasjonen.

## Oppgave

[Ta en tur inn i bikuben](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->