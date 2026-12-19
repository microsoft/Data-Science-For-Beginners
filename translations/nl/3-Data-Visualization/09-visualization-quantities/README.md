# Hoeveelheden visualiseren

|![ Sketchnote door [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/09-Visualizing-Quantities.5c846edd805a5238.webp)|
|:---:|
| Hoeveelheden visualiseren - _Sketchnote door [@nitya](https://twitter.com/nitya)_ |

In deze les gebruik je Python om metingen te vergelijken en categorieën te tellen in een dataset met vogelsoorten uit Minnesota. Elk van de 443 rijen beschrijft een soort, niet een individuele vogel of een populatieonderzoek. Je onderzoekt ook verdachte metingen in plaats van ervan uit te gaan dat een voorbereide dataset foutloos is.

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ds/quiz/16)

## Vleugelspanwijdte bekijken met Matplotlib

Een uitstekende bibliotheek voor het maken van zowel eenvoudige als geavanceerde plots en grafieken van allerlei soorten is [Matplotlib](https://matplotlib.org/stable/index.html). In grote lijnen bestaat het proces van gegevens plotten met deze bibliotheken uit het bepalen van de onderdelen van je dataframe waarop je je wilt richten, het uitvoeren van eventuele benodigde transformaties op die gegevens, het toewijzen van waarden aan de x- en y-as, het kiezen van het soort plot dat je wilt weergeven en vervolgens het weergeven van de plot. Matplotlib biedt een grote verscheidenheid aan visualisaties, maar laten we ons in deze les richten op de visualisaties die het meest geschikt zijn om hoeveelheden weer te geven: lijndiagrammen, spreidingsdiagrammen en staafdiagrammen.

> ✅ Kies de grafiek die het beste past bij de structuur van je gegevens en het verhaal dat je wilt vertellen. 
>
> - Trends in de tijd analyseren: lijn
> - Categoriewaarden vergelijken: staaf- of kolomdiagram
> - Laten zien hoe delen zich tot een geheel verhouden: cirkeldiagram
> - Een numerieke verdeling weergeven: histogram of boxplot
> - Verbanden tussen twee metingen weergeven: spreidingsdiagram

Als je een dataset hebt en wilt achterhalen hoeveel van een bepaald item erin voorkomt, is een van de eerste dingen die je kunt doen de waarden ervan inspecteren. 

✅ Er zijn heel goede 'spiekbriefjes' beschikbaar voor Matplotlib [hier](https://matplotlib.org/cheatsheets/cheatsheets.pdf).

## Maak een lijndiagram van de vleugelspanwijdten van vogels

Open het `notebook.ipynb` bestand in de hoofdmap van deze lesmap en voeg een cel toe.

> Opmerking: de gegevens staan in de hoofdmap van deze repo, in de `/data` map.

```python
import pandas as pd
import matplotlib.pyplot as plt
birds = pd.read_csv('../../data/birds.csv')
birds.head()
```

Deze gegevens bestaan uit een combinatie van tekst en getallen:


|      | Naam                         | Wetenschappelijke naam         | Categorie              | Orde        | Familie   | Geslacht       | Beschermingsstatus | Minimale lengte | Maximale lengte | Minimale lichaamsmassa | Maximale lichaamsmassa | Minimale vleugelspanwijdte | Maximale vleugelspanwijdte |
| ---: | :--------------------------- | :--------------------- | :-------------------- | :----------- | :------- | :---------- | :----------------- | --------: | --------: | ----------: | ----------: | ----------: | ----------: |
|    0 | Zwartbuikfluiteend | Dendrocygna autumnalis | Eenden/Ganzen/Watervogels | Anseriformes | Anatidae | Dendrocygna | LC                 |        47 |        56 |         652 |        1020 |          76 |          94 |
|    1 | Roodbruine fluiteend       | Dendrocygna bicolor    | Eenden/Ganzen/Watervogels | Anseriformes | Anatidae | Dendrocygna | LC                 |        45 |        53 |         712 |        1050 |          85 |          93 |
|    2 | Sneeuwgans                   | Anser caerulescens     | Eenden/Ganzen/Watervogels | Anseriformes | Anatidae | Anser       | LC                 |        64 |        79 |        2050 |        4050 |         135 |         165 |
|    3 | Ross' gans                 | Anser rossii           | Eenden/Ganzen/Watervogels | Anseriformes | Anatidae | Anser       | LC                 |      57.3 |        64 |        1066 |        1567 |         113 |         116 |
|    4 | Taigarietgans  | Anser albifrons        | Eenden/Ganzen/Watervogels | Anseriformes | Anatidae | Anser       | LC                 |        64 |        81 |        1930 |        3310 |         130 |         165 |

Laten we de maximale vleugelspanwijdten plotten. Deze eerste lijn verbindt de rijen in de volgorde waarin ze in de dataset staan, niet in tijdsvolgorde: de verbindingssegmenten zijn een demonstratie van het plotten en vormen geen bewijs voor een trend. Lengtes en vleugelspanwijdten worden behandeld als centimeters (cm), en lichaamsmassa als grammen (g), waarbij verdachte waarden hieronder worden onderzocht.

```python
wingspan = birds['MaxWingspan'] 
wingspan.plot()
```

![Maximale vleugelspanwijdte](../../../../translated_images/nl/max-wingspan-02.e79fd847b2640b89.webp)

Wat valt je meteen op? Er lijkt minstens één uitschieter te zijn: dat is een flinke vleugelspanwijdte! Een vleugelspanwijdte van 2300 centimeter is 23 meter — vliegen er pterodactyli rond in Minnesota? Laten we dit onderzoeken.

Je zou de metingen in Excel kunnen sorteren om deze ongebruikelijke waarden te vinden. Onderzoek ze hier verder rechtstreeks in de plot; corrigeer ze niet zonder de bron en eenheden te controleren.

Voeg labels toe aan de x-as om aan te geven om wat voor vogels het gaat:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.xticks(rotation=45)
x = birds['Name'] 
y = birds['MaxWingspan']

plt.plot(x, y)

plt.show()
```

![vleugelspanwijdte met labels](../../../../translated_images/nl/max-wingspan-labels-02.aa90e826ca49a9d1.webp)

Zelfs als de labels 45 graden gedraaid zijn, zijn het er te veel om te lezen. Laten we een andere aanpak proberen: label alleen de uitschieters en plaats de labels in de grafiek. Met een spreidingsdiagram kun je meer ruimte creëren voor de labels:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)

for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    plt.plot(x, y, 'bo')
    if birds['MaxWingspan'][i] > 500:
        plt.text(x, y * (1 - 0.05), birds['Name'][i], fontsize=12)
    
plt.show()
```

Wat gebeurt hier? Je hebt `tick_params` gebruikt om de labels onderaan te verbergen en vervolgens een lus gemaakt over je vogeldataset. Door de grafiek te plotten met kleine ronde blauwe stippen met behulp van `bo`, controleerde je of een vogel een maximale vleugelspanwijdte van meer dan 500 had en gaf je in dat geval het label naast de stip weer. Je verschoof de labels een beetje langs de y-as (`y * (1 - 0.05)`) en gebruikte de vogelnaam als label.

Wat heb je ontdekt?

![uitschieters](../../../../translated_images/nl/labeled-wingspan-02.6110e2d2401cd523.webp)

## Filter je gegevens

Bij de Amerikaanse zeearend en de prairievalk zijn ongewoon grote vleugelspanwijdten geregistreerd. Een **uitschieter** is een waarde die sterk afwijkt van de meeste andere waarden; dit kan wijzen op een verkeerde eenheid, een registratiefout of een echte waarneming. De grafiek alleen kan ons niet vertellen welke verklaring klopt. Maak ter vergelijking een plot waarin deze twee soorten tijdelijk worden weggelaten:

```python
plt.title('Max Wingspan in Centimeters')
plt.ylabel('Wingspan (CM)')
plt.xlabel('Birds')
plt.tick_params(axis='both',which='both',labelbottom=False,bottom=False)
for i in range(len(birds)):
    x = birds['Name'][i]
    y = birds['MaxWingspan'][i]
    if birds['Name'][i] not in ['Bald eagle', 'Prairie falcon']:
        plt.plot(x, y, 'bo')
plt.show()
```

Deze plot sluit tijdelijk twee verdachte vleugelspanwijdten uit; de `birds`wordt hierdoor niet gewijzigd. Controleer de eenheden aan de hand van de bron voordat je metingen corrigeert. Neem alle vogels mee voor tellingen en lengtes, die niet afhankelijk zijn van deze vleugelspanwijdten.

![spreidingsdiagram van vleugelspanwijdten](../../../../translated_images/nl/scatterplot-wingspan-02.1c33790094ce36a7.webp)

Nu de resterende vleugelspanwijdten gemakkelijker te vergelijken zijn, keren we terug naar de volledige dataset om andere vragen te onderzoeken.

Lijn- en spreidingsdiagrammen kunnen informatie over gegevenswaarden en hun verdelingen weergeven, maar we willen nadenken over de waarden die inherent zijn aan deze dataset. Je kunt visualisaties maken om de volgende vragen over hoeveelheden te beantwoorden:

> - Hoeveel vermelde soorten vallen onder elke vogelcategorie?
> - Hoeveel vermelde soorten hebben elke geregistreerde beschermingsstatus?
> - Hoeveel vermelde soorten vallen onder elk geslacht of elke orde (biologische classificatiegroepen)?

## Staafdiagrammen verkennen

Staafdiagrammen zijn handig wanneer je gegevensgroepen wilt weergeven. Laten we de vogelcategorieën in deze dataset bekijken om te zien welke op basis van het aantal soorten het meest voorkomt.

Maak in het notebookbestand een eenvoudig staafdiagram.

✅ Gebruik alle 443 soortrecords om de aantallen per categorie te tellen. Een verdachte vleugelspanwijdte maakt de categorie van een soort niet ongeldig.

Kies een hoeveelheid met één duidelijke eenheid. Tel de soorten in elke categorie in plaats van lengtes en massa's op te stapelen, want die kun je niet zinvol bij elkaar optellen:

```python
category_count = birds['Category'].value_counts()
category_count.plot.bar(title='Birds of Minnesota', ylabel='Number of species')

```

Er staan zoveel categorienamen op de horizontale as dat ze elkaar verdringen. Draai de staven horizontaal zodat de labels gemakkelijker te lezen zijn, zonder de aantallen te veranderen.

✅ Merk op dat je Pandas gebruikt om de gegevens te beheren en Matplotlib vervolgens de grafiek laat maken.

Omdat er veel categorieën zijn, plaats je de labels op de verticale as en gebruik je horizontale staven:

```python
category_count = birds['Category'].value_counts()
plt.rcParams['figure.figsize'] = [6, 12]
category_count.plot.barh(xlabel='Number of species', ylabel='Category')
```

![categorie en lengte](../../../../translated_images/nl/category-counts-02.0b9a0a4de42275ae.webp)

De categorie eenden/ganzen/watervogels heeft de meeste vermelde soorten: 45. Dit betekent niet dat deze categorie de meeste individuele vogels in Minnesota bevat; de dataset meet geen aantallen. Neem de aantallen per categorie ook op in een tabel naast de grafiek, zodat lezers de exacte waarden kunnen achterhalen zonder op de afbeelding te hoeven vertrouwen.

✅ Probeer ook andere tellingen op deze dataset uit. Is er iets dat je verrast?

## Gegevens vergelijken

Je kunt verschillende vergelijkingen van gegroepeerde gegevens uitproberen door nieuwe assen te maken. Probeer de maximale lengte van een vogel te vergelijken op basis van de categorie:

```python
lengths = birds.groupby('Category').agg(MinLength=('MinLength', 'min'),
                                       MaxLength=('MaxLength', 'max'))
plt.barh(y=lengths.index, width=lengths['MaxLength'])
plt.xlabel('Maximum length (cm)')
plt.rcParams['figure.figsize'] = [6, 12]
plt.show()
```

![gegevens vergelijken](../../../../translated_images/nl/category-length-02.7304bf519375c980.webp)

Vergelijk de waarden met wat je van deze vogels verwacht, maar controleer de tabel voordat je het resultaat accepteert. Een geloofwaardig ogende grafiek bewijst niet dat de onderliggende metingen kloppen.

Je kunt interessantere staafdiagrammen maken door gegevens over elkaar heen te leggen. Leg de minimale en maximale lengte voor een bepaalde vogelcategorie over elkaar heen:

```python
minLength = lengths['MinLength']
maxLength = lengths['MaxLength']
category = lengths.index

plt.barh(category, maxLength, label='Longest maximum')
plt.barh(category, minLength, label='Shortest minimum')
plt.xlabel('Length (cm)')
plt.legend()

plt.show()
```

Elke categorie heeft één staaf voor de hoogste maximumwaarde en een andere voor de laagste minimumwaarde. Deze uitersten kunnen van verschillende soorten afkomstig zijn, dus het verschil is niet het groeibereik van één individuele vogel. Historische afbeeldingen tonen eerdere versies; gebruik de expliciete aggregatie en legenda in de huidige code.

![over elkaar gelegde waarden](../../../../translated_images/nl/superimposed-02.f03058536baeb2ed.webp)

## 🚀 Uitdaging

Deze vogeldataset bevat een schat aan informatie over verschillende soorten vogels binnen een bepaald ecosysteem. Zoek op internet naar andere datasets over vogels. Oefen met het maken van diagrammen en grafieken over deze vogels om feiten te ontdekken die je nog niet kende.

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ds/quiz/17)

## Herhaling en zelfstudie

In deze eerste les heb je informatie gekregen over het gebruik van Matplotlib om hoeveelheden te visualiseren. Doe onderzoek naar andere manieren om met datasets te werken voor visualisaties. [Plotly](https://github.com/plotly/plotly.py) is een bibliotheek die we in deze lessen niet behandelen, dus kijk eens wat je ermee kunt doen.

## Opdracht

[Lijnen, spreidingsdiagrammen en staven](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->