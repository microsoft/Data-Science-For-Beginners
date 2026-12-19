# Visualisatie van verdelingen

|![ Schetsnotitie van [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/10-Visualizing-Distributions.8097fd8abd7221a1.webp)|
|:---:|
| Visualisatie van verdelingen - _Schetsnotitie van [@nitya](https://twitter.com/nitya)_ |

In de vorige les onderzocht je verdachte waarden voor de spanwijdte en vergeleek je vogelcategorieën op basis van lengte. Hier verken je hoe metingen zijn verdeeld over de vermelde soorten. Een verdachte waarde verdient nader onderzoek; een uitschieter is niet automatisch een fout.

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ds/quiz/18)

## Verken de vogeldataset

Een andere manier om gegevens te doorgronden is door naar de verdeling ervan te kijken, ofwel hoe de gegevens langs een as zijn geordend. Misschien wil je bijvoorbeeld weten hoe de maximale spanwijdte of maximale lichaamsmassa van de vogels in Minnesota in deze dataset is verdeeld. 

Laten we enkele feiten ontdekken over de verdelingen van gegevens in deze dataset. Importeer in het bestand _notebook.ipynb_ in de hoofdmap van deze lesmap Pandas, Matplotlib en je gegevens:

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

|      | Name                         | ScientificName         | Category              | Order        | Family   | Genus       | ConservationStatus | MinLength | MaxLength | MinBodyMass | MaxBodyMass | MinWingspan | MaxWingspan |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Black-bellied whistling-duck | Dendrocygna autumnalis | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Fulvous whistling-duck       | Dendrocygna bicolor    | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Snow goose                   | Anser caerulescens     | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross's goose                 | Anser rossii           | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Greater white-fronted goose  | Anser albifrons        | Ducks/Geese/Waterfowl | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |


Over het algemeen kun je snel bekijken hoe gegevens zijn verdeeld met behulp van een spreidingsdiagram, zoals we in de vorige les deden:

```python
birds.plot(kind='scatter',x='MaxLength',y='Order',figsize=(12,8))

plt.title('Max Length per Order')
plt.ylabel('Order')
plt.xlabel('Max Length')

plt.show()
```

![maximale lengte per orde](../../../../translated_images/nl/scatter-wb.9d98b0ed7f0388af.webp)

Elk punt staat voor de maximale lengte in centimeters van één soort, gegroepeerd per biologische orde. Gebruik een histogram om te zien hoeveel soorten binnen elk meetbereik vallen.

## Werken met histogrammen

Een **histogram** verdeelt numerieke waarden in intervallen die **klassen**, worden genoemd, en telt vervolgens de waarnemingen in elk interval. Anders dan bij een staafdiagram met benoemde categorieën gebruikt de horizontale as een numerieke schaal. Hier maakt `kind='hist'` een histogram van de maximale lichaamsmassa; elke rij telt één soort, niet één individuele vogel.

```python
birds['MaxBodyMass'].plot(kind='hist', bins=10, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![verdeling over de volledige dataset](../../../../translated_images/nl/dist1-wb.0d0cac82e2974fbb.webp)

De maximale lichaamsmassa van de meeste vermelde soorten is minder dan 2.000 g. Probeer 30 klassen in plaats van 10 voor meer detail. De keuze van de klassen verandert de weergave, niet de onderliggende waarnemingen:

```python
birds['MaxBodyMass'].plot(kind='hist', bins=30, figsize=(12,12),
                          xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()
```

![verdeling over de volledige dataset met grotere bin-parameter](../../../../translated_images/nl/dist2-wb.2c0a7a3499b2fbf5.webp)

De volledige verdeling is **rechts-scheef**: de meeste waarnemingen liggen aan de lage kant, met een lange staart richting grotere massa's. Selecteer een deelverzameling om kleinere soorten te bestuderen, maar beschrijf het filter duidelijk, omdat de nieuwe grafiek niet langer alle soorten weergeeft.

Selecteer soorten met een maximale lichaamsmassa van meer dan 1 g en minder dan 60 g, en gebruik 40 klassen:

```python
filteredBirds = birds[(birds['MaxBodyMass'] > 1) & (birds['MaxBodyMass'] < 60)]      
filteredBirds['MaxBodyMass'].plot(kind='hist', bins=40, figsize=(12,12),
                                  xlabel='Maximum body mass (g)', ylabel='Number of species')
plt.show()     
```

![gefilterd histogram](../../../../translated_images/nl/dist3-wb.64b88db7f9780200.webp)

✅ Om terug te keren naar de volledige verdeling, teken je `birds['MaxBodyMass']` in plaats van `filteredBirds['MaxBodyMass']`. Een kolom selecteren en rijen filteren zijn verschillende bewerkingen.

Je kunt het histogram ook uitbreiden met enkele fraaie kleuren en labels:

Een **2D-histogram** verdeelt twee numerieke assen in rechthoekige klassen. De kleur van elke rechthoek geeft aan hoeveel waarnemingen binnen dat paar bereiken vallen. Vergelijk de maximale lichaamsmassa in gram met de maximale lengte in centimeter:

```python
x = filteredBirds['MaxBodyMass']
y = filteredBirds['MaxLength']

fig, ax = plt.subplots(tight_layout=True)
hist = ax.hist2d(x, y)
ax.set(xlabel='Maximum body mass (g)', ylabel='Maximum length (cm)')
fig.colorbar(hist[3], ax=ax, label='Number of species')
```

De kleurenbalk geeft aantallen soorten weer, niet de sterkte van een correlatie. Bekijk waar waarnemingen zich concentreren en controleer vervolgens of een ogenschijnlijk verband blijft bestaan bij andere keuzes voor de klassen.

![2D-grafiek](../../../../translated_images/nl/2D-wb.ae22fdd33936507a.webp)

Histogrammen werken standaard goed voor numerieke gegevens. Wat als je verdelingen op basis van tekstgegevens wilt bekijken? 

## Verken de verdelingen van tekstgegevens in de dataset 

Deze dataset bevat ook goede informatie over de vogelcategorie en het geslacht, de soort en de familie, evenals over de beschermingsstatus. Laten we deze informatie over de beschermingsstatus nader bekijken. Hoe zijn de vogels verdeeld volgens hun beschermingsstatus?

> ✅ In de dataset worden verschillende afkortingen gebruikt om de beschermingsstatus aan te geven. Deze afkortingen zijn afkomstig van de [IUCN-rode lijst-categorieën](https://www.iucnredlist.org/), een organisatie die de status van soorten catalogiseert.
> 
> - CR: Kritiek bedreigd
> - EN: Bedreigd
> - EX: Uitgestorven
> - LC: Niet bedreigd
> - NT: Bijna bedreigd
> - VU: Kwetsbaar

Groepeer de numerieke minimale spanwijdten op basis van beschermingsstatus. Gebruik voor elke groep dezelfde klassengrenzen, zodat de aantallen vergelijkbaar zijn. Hier **stapelen we** de aantallen: de totale hoogte geeft het aantal soorten in die klasse weer. Een **overlay**, tekent daarentegen transparante staven over elkaar heen, zonder de hoogten bij elkaar op te tellen. De y-as geeft een aantal weer, geen spanwijdte of massa.

```python
import numpy as np
statuses = {'EX': 'Extinct', 'CR': 'Critically Endangered', 'EN': 'Endangered',
            'NT': 'Near Threatened', 'VU': 'Vulnerable', 'LC': 'Least Concern'}
wingspans = [filteredBirds.loc[filteredBirds.ConservationStatus == code, 'MinWingspan'].dropna()
             for code in statuses]
bins = np.linspace(filteredBirds.MinWingspan.min(), filteredBirds.MinWingspan.max(), 21)
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(wingspans, bins=bins, stacked=True, label=list(statuses.values()))
ax.set(title='Conservation status', xlabel='Minimum wingspan (cm)', ylabel='Number of species')
ax.legend()
plt.show()
```

![combinatie van spanwijdte en beschermingsstatus](../../../../translated_images/nl/histogram-conservation-wb.3c40450eb072c14d.webp)

De gefilterde steekproef bevat 179 LC-, 10 NT-, 3 VU- en 1 EN-soort; voor EX en CR zijn er geen waarnemingen. De ruwe aantallen weerspiegelen dus vooral de LC-groep, en zijn geen bewijs dat spanwijdte de beschermingsstatus voorspelt. Vergelijk verhoudingen of gebruik andere filters voordat je een conclusie trekt. De historische illustratie hierboven dateert van vóór de versie met gedeelde klassen en gestapelde staven; je huidige grafiek moet de labels en aantallen uit de code bevatten.

## Dichtheidsdiagrammen

Een **kernel-dichtheidsschatting (KDE)** tekent een vloeiende schatting van een numerieke verdeling. De verticale as is de kansdichtheid, geen aantal: de oppervlakte onder een genormaliseerde curve is 1. Dit staat los van de populatiedichtheid van vogels, waarvoor het aantal individuele vogels per oppervlakte-eenheid nodig zou zijn.

Maak jezelf vertrouwd met een nieuwe plotbibliotheek om met dichtheidsdiagrammen te werken: [Seaborn](https://seaborn.pydata.org/generated/seaborn.kdeplot.html). 

Laad Seaborn en probeer een eenvoudig dichtheidsdiagram:

```python
import seaborn as sns
import matplotlib.pyplot as plt
sns.kdeplot(filteredBirds['MinWingspan'])
plt.show()
```

![Dichtheidsdiagram](../../../../translated_images/nl/density1.8801043bd4af2567.webp)

De curve geeft dezelfde waarden voor de minimale spanwijdte weer als het histogram, maar de hoogte ervan is niet rechtstreeks vergelijkbaar met een staaf die een aantal aangeeft. Zoals de [Seaborn-documentatie](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) uitlegt, kan afvlakken structuur verhullen of buiten geldige grenzen doorlopen. Ongewone waarnemingen zijn reden om de gegevens te onderzoeken, niet om ze automatisch te verwijderen.

Schat nu de verdeling van de maximale lichaamsmassa. Dit schat de dichtheid op basis van de oorspronkelijke waarnemingen; het vlakt niet de hoogten van een bestaand histogram af:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'])
plt.show()
```

![gladdere lijn voor lichaamsmassa](../../../../translated_images/nl/density2.8e7647257060ff54.webp)

De **bandbreedte** bepaalt de mate van afvlakking. Een kleinere `bw_adjust` laat meer lokale variatie zien; een grotere waarde vlakt sterker af. Geen van beide instellingen is automatisch nauwkeuriger:

```python
sns.kdeplot(filteredBirds['MaxBodyMass'], bw_adjust=.2)
plt.show()
```

![minder gladde lijn voor lichaamsmassa](../../../../translated_images/nl/density3.84ae27da82f31e6b.webp)

✅ Lees meer over de beschikbare parameters voor dit type diagram en experimenteer ermee!

Vergelijk de verdelingen van lichaamsmassa per biologische orde. Met `common_norm=False`heeft de curve van elke groep een oppervlakte van 1, zodat je vormen vergelijkt in plaats van groepsgrootten. Houd naast de grafiek een tabel met aantallen bij, zodat je ziet hoeveel gegevens elke curve ondersteunen:

```python
sns.kdeplot(
   data=filteredBirds.groupby('Order').filter(
       lambda group: len(group) >= 5 and group.MaxBodyMass.nunique() > 1),
   x="MaxBodyMass", hue="Order",
   fill=True, common_norm=False, palette="crest",
   alpha=.5, linewidth=0,
)
```

![lichaamsmassa per orde](../../../../translated_images/nl/density4.e9d6c033f15c500f.webp)

Je kunt ook twee variabelen vergelijken. Een kernel-dichtheidsschatting (KDE) heeft voldoende variërende waarnemingen nodig. Toon alle soorten als punten, maar schat de dichtheid alleen voor groepen met minstens vijf waarnemingen en niet-singuliere covariantie (variatie in beide richtingen). Deze voorzorgsmaatregel voor het lesmateriaal garandeert geen statistische betrouwbaarheid.

```python
pairs = filteredBirds.dropna(subset=['MinLength', 'MaxLength'])
kde_birds = pairs.groupby('ConservationStatus').filter(
    lambda group: len(group) >= 5 and
    np.linalg.matrix_rank(group[['MinLength', 'MaxLength']].cov()) == 2)
fig, ax = plt.subplots()
sns.scatterplot(data=pairs, x='MinLength', y='MaxLength', hue='ConservationStatus', ax=ax)
sns.kdeplot(data=kde_birds, x='MinLength', y='MaxLength', hue='ConservationStatus',
            common_norm=False, legend=False, ax=ax)
ax.set(xlabel='Minimum length (cm)', ylabel='Maximum length (cm)')
plt.show()
```

![meerdere dichtheden over elkaar heen](../../../../translated_images/nl/multi.56548caa9eae8d0f.webp)

De drie waarnemingen met de status Kwetsbaar en de ene waarneming met de status Bedreigd blijven zichtbaar als punten, niet als onbetrouwbare dichtheidscontouren. Onderzoek of een grotere steekproef de ogenschijnlijke groepering zou ondersteunen voordat je die interpreteert.

## 🚀 Uitdaging

Zoek voorbeelden van histogrammen die in een ander vakgebied worden gebruikt. Welke meting wordt weergegeven, wat telt elke klasse en hoe beïnvloedt de klassebreedte het verhaal? Een complexere grafiek is niet automatisch nuttiger.

## [Quiz na afloop van de les](https://ff-quizzes.netlify.app/en/ds/quiz/19)

## Herhaling en zelfstudie

In deze les heb je Matplotlib gebruikt en ben je begonnen met Seaborn om geavanceerdere grafieken te maken. Zoek informatie op over `kdeplot` in Seaborn, een 'continue kansdichtheidscurve in een of meer dimensies'. Lees [de documentatie](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) om te begrijpen hoe dit werkt.

## Opdracht

[Pas je vaardigheden toe](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->