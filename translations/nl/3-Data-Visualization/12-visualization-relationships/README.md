# Relaties visualiseren: alles over honing 🍯

|![ Schetsnotitie van [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/12-Visualizing-Relationships.4466f9bd260f03dd.webp)|
|:---:|
|Relaties visualiseren - _Schetsnotitie van [@nitya](https://twitter.com/nitya)_ |

In het verlengde van onze voorbeelden over de natuur verkennen we relaties tussen honingproductie, het aantal kolonies, de opbrengst en de prijs met een gegevensset die is afgeleid van het [United States Department of Agriculture](https://www.nass.usda.gov/About_NASS/index.php). De rijen beschrijven staten en jaren, geen honingvariëteiten.

Deze historische gegevensset bevat 626 waarnemingen uit 44 Amerikaanse staten van 1998 tot en met 2012, met één rij per staat en/jaar waarin gegevens zijn gerapporteerd. De dekking verschilt per jaar. De prijzen zijn nominale Amerikaanse dollars per pond (niet gecorrigeerd voor inflatie); de productie wordt gemeten in ponden en de opbrengst in ponden per kolonie. Deze waarnemingen kunnen verbanden laten zien, maar bewijzen niet waardoor veranderingen in de bijengezondheid zijn veroorzaakt en beschrijven niet de huidige situatie.

Je kunt nagaan hoe productie en prijs binnen een staat variëren, of de opbrengst per kolonie tussen staten vergelijken. De periode valt samen met meldingen van [kolonie-instortingssyndroom](https://npic.orst.edu/envir/ccd.html), maar deze gegevensset bevat geen directe metingen van dit syndroom, ziekten of de gezondheid van afzonderlijke bijen.

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ds/quiz/22)

In deze les kun je Seaborn gebruiken, een bibliotheek waarmee je al eerder hebt gewerkt, om relaties tussen variabelen te visualiseren. Vooral interessant is het gebruik van Seaborns `relplot` functie waarmee spreidingsdiagrammen en lijndiagrammen snel ‘[statistische verbanden](https://seaborn.pydata.org/tutorial/relational.html?highlight=relationships)’ zichtbaar maken, zodat datawetenschappers beter kunnen begrijpen hoe variabelen zich tot elkaar verhouden.

## Spreidingsdiagrammen

Gebruik een spreidingsdiagram om te laten zien hoe de honingprijs zich per staat van jaar tot jaar heeft ontwikkeld. Seaborn groepeert met `relplot`de gegevens per staat en geeft handig datapunten weer voor zowel categorische als numerieke gegevens. 

Laten we beginnen met het importeren van de gegevens en Seaborn:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
honey = pd.read_csv('../../data/honey.csv')
honey.head()
```

Je ziet dat de honinggegevens verschillende interessante kolommen bevatten, waaronder het jaar en de prijs per pond. Laten we deze gegevens per Amerikaanse staat groeperen:

| state | numcol | yieldpercol | totalprod | stocks   | priceperlb | prodvalue | year |
| ----- | ------ | ----------- | --------- | -------- | ---------- | --------- | ---- |
| AL    | 16000  | 71          | 1136000   | 159000   | 0.72       | 818000    | 1998 |
| AZ    | 55000  | 60          | 3300000   | 1485000  | 0.64       | 2112000   | 1998 |
| AR    | 53000  | 65          | 3445000   | 1688000  | 0.59       | 2033000   | 1998 |
| CA    | 450000 | 83          | 37350000  | 12326000 | 0.62       | 23157000  | 1998 |
| CO    | 27000  | 72          | 1944000   | 1594000  | 0.7        | 1361000   | 1998 |


Maak een eenvoudig spreidingsdiagram om de relatie te tonen tussen de prijs per pond honing en de Amerikaanse staat van herkomst. Maak de `y` as hoog genoeg om alle staten weer te geven:

```python
sns.relplot(x="priceperlb", y="state", data=honey, height=15, aspect=.5);
```

![spreidingsdiagram 1](../../../../translated_images/nl/scatter1.5e1aa5fd6706c5d1.webp)

Geef nu dezelfde gegevens weer met een honingkleurenschema om te laten zien hoe de prijs zich door de jaren heen ontwikkelt. Dit doe je door een parameter ‘hue’ toe te voegen om de verandering van jaar tot jaar te laten zien:

> ✅ Kies voor geordende waarden, zoals jaren, een sequentieel palet met een duidelijk verloop van licht naar donker. Zie [de kleurenpaletgids van Seaborn](https://seaborn.pydata.org/tutorial/color_palettes.html). Behoud een legenda en een alternatief in tabelvorm; kleur alleen is niet voor iedere lezer toegankelijk.

```python
sns.relplot(x="priceperlb", y="state", hue="year", palette="YlOrBr", data=honey, height=15, aspect=.5);
```

![spreidingsdiagram 2](../../../../translated_images/nl/scatter2.c0041a58621ca702.webp)

Controleer de werkelijke waarden van een staat in plaats van alleen op de kleuren af te gaan. De nominale prijs in Arizona is aan het einde van de periode hoger dan aan het begin, maar stijgt niet elk jaar:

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


Een andere manier om het jaar weer te geven is met de grootte van de stippen in plaats van met kleur. Grotere stippen staan voor latere jaren, niet voor hogere prijzen; de horizontale positie geeft nog steeds de prijs weer. Een legenda voor de grootte helpt lezers de twee coderingen uit elkaar te houden:

```python
sns.relplot(x="priceperlb", y="state", size="year", data=honey, height=15, aspect=.5);
```

Je ziet dat de stippen geleidelijk groter worden.

![spreidingsdiagram 3](../../../../translated_images/nl/scatter3.3c160a3d1dcb36b3.webp)

Zouden veranderingen in de productie de prijspatronen kunnen helpen verklaren? Dit is een vraag om te onderzoeken, geen conclusie. Op basis van alleen deze gegevens kun je geen onderscheid maken tussen aanbod, vraag, inflatie, veranderingen in de rapportage of milieueffecten. Begin met het vergelijken van jaarsamenvattingen.

## Lijndiagrammen

Vraag: Is er een duidelijke jaarlijkse stijging van de honingprijs per pond? Dat ontdek je het eenvoudigst door één lijndiagram te maken:

```python
annual = honey.groupby('year', as_index=False).agg(
    mean_price=('priceperlb', 'mean'), totalprod=('totalprod', 'sum'),
    numcol=('numcol', 'sum'), states=('state', 'nunique'))
annual['yieldpercol'] = annual['totalprod'] / annual['numcol']
sns.relplot(x='year', y='mean_price', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Mean state price (USD/lb)')
```

De gemiddelde prijs per staat stijgt over de hele periode doorgaans, maar niet elk jaar. Zo stijgt de prijs van ongeveer $1.37/pond in 2002 naar $1.49/pond in 2003, en daalt daarna naar $1.28/pond in 2004. Ook verandert het aantal staten dat gegevens rapporteert in 2004 van 44 naar 41.

![lijndiagram 1](../../../../translated_images/nl/line1.f36eb465229a3b1f.webp)

✅ We aggregeren de gegevens expliciet voordat we de grafiek maken: `mean_price` is het ongewogen gemiddelde van de prijzen in de rapporterende staten, geen productiegewogen nationale prijs. `totalprod` en `numcol` zijn totalen over de rapporterende staten. `yieldpercol` is de totale productie gedeeld door het totale aantal kolonies (een naar koloniegrootte gewogen opbrengst). `estimator=None, errorbar=None` voorkomt een tweede aggregatie of een bootstrap-betrouwbaarheidsband. Een interval rond het gemiddelde van staten geeft geen onzekerheid over een nationaal totaal weer. Zie [de relationele tutorial van Seaborn](https://seaborn.pydata.org/tutorial/relational.html).

Is de honingproductie in de rapporterende staten van 2002 tot 2003 toe- of afgenomen? Vergelijk de jaartotalen:

```python
sns.relplot(x='year', y='totalprod', kind='line', data=annual,
            estimator=None, errorbar=None).set_axis_labels('Year', 'Reporting-state production (lb)')
```

![lijndiagram 2](../../../../translated_images/nl/line2.a5b3493dc01058af.webp)

De productie stijgt van 171.265.000 pond in 2002 naar 181.372.000 pond in 2003, terwijl in beide jaren 44 staten gegevens rapporteerden. Zowel de productie als de gemiddelde prijs per staat steeg in die periode; een eenvoudige verklaring als ‘minder productie betekent een hogere prijs’ beschrijft deze vergelijking niet.

Deze vergelijking stelt de oorzaak van de prijsverandering niet vast. Bekijk vervolgens de waarnemingen per staat om te zien welke patronen verborgen blijven in de jaartotalen.

## Facetdiagrammen

Een **facetdiagram** toont dezelfde grafiek opnieuw in afzonderlijke panelen voor verschillende groepen waarnemingen. Elk paneel toont hier één jaar met dezelfde variabelen op de assen en dezelfde schaal, zodat vergelijken eenvoudiger wordt. Vijftien jaarpanelen zijn al heel wat: splits niet uit naar zowel staat als jaar, tenzij lezers het resultaat nog goed kunnen volgen.

Maak een facetdiagram door verder gebruik te maken van `relplot` zoals aanbevolen in [de documentatie van Seaborn](https://seaborn.pydata.org/generated/seaborn.FacetGrid.html?highlight=facetgrid#seaborn.FacetGrid). 

```python
sns.relplot(
    data=honey, 
    x="yieldpercol", y="numcol",
    col="year", 
    col_wrap=3,
    kind="scatter"
    ).set_axis_labels('Yield per colony (lb)', 'Number of colonies')
```

Elk punt is een waarneming van een staat/en jaar. Verbind verschillende staten niet met een lijn: langs deze as hebben ze geen natuurlijke volgorde. Vergelijk de opbrengst en het aantal kolonies voor elk jaar, met drie facetten per rij:

![facetdiagram](../../../../translated_images/nl/facet.6a34851dcd540050.webp)

Zoek naar staten met ongebruikelijk hoge aantallen kolonies of opbrengsten en controleer opvallende punten aan de hand van de tabel. Panelen die er vergelijkbaar uitzien, bewijzen niet dat de omstandigheden onveranderd zijn.

## Grafieken met twee lijnen

Een **lijndiagram met twee y-assen** gebruikt één horizontale as, maar geeft elke reeks een eigen verticale schaal. Met Matplotlibs [`ax.twinx()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.axes.Axes.twinx.html) kun je het totale aantal kolonies vergelijken met de opbrengst per kolonie, die verschillende eenheden hebben. Lees elke lijn af op de bijbehorende as met label:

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

![over elkaar geplaatste grafieken](../../../../translated_images/nl/dual-line.a4c28ce659603fab.webp)

De schalen van dubbele assen worden onafhankelijk gekozen: kruisingen betekenen niet dat de waarden gelijk zijn of dat er een oorzakelijk verband is. Probeer als minder dubbelzinnig alternatief afzonderlijke, verticaal uitgelijnde grafieken. De afbeeldingen hierboven tonen eerdere versies; de uitvoerbare voorbeelden laten nu expliciet totalen van de rapporterende staten, gewogen opbrengst en spreidingsdiagrammen in facetten zien. Trek alleen conclusies over de periode 1998–2012 en controleer `annual['states']` op veranderingen in de dekking.

Vooruit, bijen, vooruit!

🐝❤️

## 🚀 Uitdaging

In deze les heb je meer geleerd over andere toepassingen van spreidingsdiagrammen en lijnrasters, waaronder facetdiagrammen. Daag jezelf uit om een facetdiagram te maken met een andere gegevensset, misschien een die je vóór deze lessen hebt gebruikt. Let op hoelang het duurt om de grafieken te maken en bedenk goed hoeveel rasters je met deze technieken moet tekenen.

## [Quiz na afloop van de les](https://ff-quizzes.netlify.app/en/ds/quiz/23)

## Herhaling en zelfstudie

Lijndiagrammen kunnen eenvoudig of behoorlijk complex zijn. Lees wat meer in de [documentatie van Seaborn](https://seaborn.pydata.org/generated/seaborn.lineplot.html) over de verschillende manieren waarop je ze kunt maken. Probeer de lijndiagrammen uit deze les uit te breiden met andere methoden die in de documentatie staan.

## Opdracht

[Duik in de bijenkorf](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->