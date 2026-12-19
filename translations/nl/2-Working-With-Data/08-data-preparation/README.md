# Werken met gegevens: gegevens voorbereiden

|![ Schetsnotitie van [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Gegevens voorbereiden - _Schetsnotitie van [@nitya](https://twitter.com/nitya)_ |

## [Kennistoets voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Afhankelijk van de herkomst kunnen ruwe gegevens inconsistenties bevatten die problemen veroorzaken bij analyse en modellering. Met andere woorden: deze gegevens kunnen als ‘vuil’ worden aangemerkt en moeten worden opgeschoond. Deze les richt zich op technieken voor het opschonen en transformeren van gegevens om problemen met ontbrekende, onjuiste of onvolledige gegevens aan te pakken. De onderwerpen in deze les maken gebruik van Python en de Pandas-bibliotheek en worden [gedemonstreerd in het notebook](notebook.ipynb) in deze map.

Gebruik de Python-vereisten uit de hoofdmap en voer de code uit vanuit de map van deze les. Het notebook veroorzaakt bewust een fout `TypeError` bij het optellen van een array met `None`; lees de uitleg en ga daarna verder met de volgende cel. Deze ene cel is gemarkeerd als `raises-exception` voor begrensde validatie. Oefencellen met alleen opmerkingen en de laatste TODO zijn werk voor de student, geen uitgewerkte oplossingen.

Wijs gevulde kolommen expliciet toe, bijvoorbeeld `df['age'] = df['age'].fillna(df['age'].median())`. Gebruik niet `df['age'].fillna(..., inplace=True)`: het aanpassen van een geselecteerde Series werkt niet betrouwbaar door in de bovenliggende gegevens, met name bij pandas Copy-on-Write. Voorwaarts en/achterwaarts vullen gebruikt `.ffill()` en `.bfill()`; gebruik dit alleen als de rijvolgorde een betekenisvolle samenhang heeft.

Voor bijna-duplicaten `.str.strip()` verwijdert alleen de spaties aan de uiteinden; `.str.replace(r'\s+', ' ', regex=True).str.strip()` verwijdert ook meerdere interne spaties. Overeenkomende namen zijn kandidaten voor controle, **geen unieke persoons-ID's**. Het notebook markeert kandidaten en behoudt verschillende ID's en aankoopregistraties, in plaats van personen stilzwijgend te verwijderen.

## Leerdoelen en vereisten

Na les 07 kun je ontbrekende waarden inspecteren, een opschoningsstrategie kiezen en onderbouwen, en onderscheid maken tussen een dubbele registratie en een mogelijk gedeelde naam. De Python-omgeving in de hoofdmap bevat de benodigde bibliotheken; er is geen serviceaccount nodig. Behoud de oorspronkelijke waarden en licht elke transformatie toe, zodat iemand anders je keuzes kan beoordelen.

## Het belang van gegevens opschonen

- **Gebruiksgemak en hergebruik**: Wanneer gegevens goed zijn geordend en genormaliseerd, zijn ze gemakkelijker te doorzoeken, te gebruiken en met anderen te delen.

- **Consistentie**: Bij datawetenschap moet je vaak met meerdere datasets werken, die uit verschillende bronnen afkomstig kunnen zijn en met elkaar moeten worden samengevoegd. Door ervoor te zorgen dat elke afzonderlijke dataset op dezelfde manier is gestandaardiseerd, blijven de gegevens bruikbaar wanneer ze worden samengevoegd tot één dataset.

- **Modelkwaliteit**: Passende opschoning kan de modelkwaliteit verbeteren; ongefundeerde imputatie of verwijdering kan ook vertekening veroorzaken. Pas aangeleerde voorbewerking alleen toe op trainingsgegevens en beoordeel het effect ervan, in plaats van aan te nemen dat elke opschoningsstap helpt.

## Veelvoorkomende doelen en strategieën voor opschoning

- **Een dataset verkennen**: Gegevensverkenning, die aan bod komt in een [latere les](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) kan je helpen gegevens te ontdekken die moeten worden opgeschoond. Door waarden in een dataset visueel te bekijken, kun je verwachtingen vormen over hoe de rest eruitziet of problemen ontdekken die kunnen worden opgelost. Verkennen kan bestaan uit eenvoudige query's, visualisaties en steekproeven.

-  **Opmaak**: Afhankelijk van de bron kunnen gegevens inconsistenties vertonen in de manier waarop ze worden weergegeven. Dit kan problemen veroorzaken bij het zoeken naar en weergeven van waarden: ze zijn wel in de dataset aanwezig, maar worden niet goed weergegeven in visualisaties of queryresultaten. Veelvoorkomende opmaakproblemen hebben te maken met witruimte, datums en gegevenstypen. Het oplossen van opmaakproblemen is doorgaans aan degenen die de gegevens gebruiken. Zo kunnen de standaarden voor de weergave van datums en getallen per land verschillen. 

- **Duplicaten**: Dubbele rijen kunnen het gevolg zijn van een onbedoelde herhaalde import, een legitieme herhaalde gebeurtenis of een één-op-veel-join. Bepaal wat één registratie voorstelt voordat je iets verwijdert. Controleer identificatoren en totalen om dubbele registraties te onderscheiden van herhaalde waarden.

- **Ontbrekende gegevens**: Ontbrekende gegevens kunnen onnauwkeurigheden en zwakke of vertekende resultaten veroorzaken. Soms kun je dit oplossen door de gegevens opnieuw te laden, ontbrekende waarden aan te vullen met berekeningen en code zoals Python, of door de waarde en bijbehorende gegevens simpelweg te verwijderen. Er zijn allerlei redenen waarom gegevens kunnen ontbreken, en de stappen om die ontbrekende waarden aan te pakken hangen mogelijk af van hoe en waarom ze in eerste instantie ontbraken. 

## Informatie over een DataFrame verkennen
>
> **Leerdoel:** Aan het einde van deze subsectie kun je algemene informatie vinden over de gegevens in pandas-DataFrames.

Zodra je gegevens in pandas hebt geladen, staan ze vrijwel zeker in een DataFrame(raadpleeg de vorige [les](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) voor een gedetailleerd overzicht). Maar als de dataset in je DataFrame 60.000 rijen en 400 kolommen heeft, hoe krijg je dan een idee van waar je mee werkt? Gelukkig [biedt pandas](https://pandas.pydata.org/) handige hulpmiddelen om snel algemene informatie over een DataFrame te bekijken, naast de eerste en laatste paar rijen.

Om deze functionaliteit te verkennen, importeren we de Python-bibliotheek scikit-learn en gebruiken we een iconische dataset: de **Iris-dataset**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |kelkbladlengte (cm)|kelkbladbreedte (cm)|kroonbladlengte (cm)|kroonbladbreedte (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Om te beginnen wordt de `info()` methode gebruikt om een samenvatting af te drukken van de inhoud van een `DataFrame`. Laten we deze dataset bekijken om te zien wat erin staat:

```python
iris_df.info()
```

```text
RangeIndex: 150 entries, 0 to 149
Data columns (total 4 columns):
 #   Column             Non-Null Count  Dtype  
---  ------             --------------  -----  
 0   sepal length (cm)  150 non-null    float64
 1   sepal width (cm)   150 non-null    float64
 2   petal length (cm)  150 non-null    float64
 3   petal width (cm)   150 non-null    float64
dtypes: float64(4)
memory usage: 4.8 KB
```

Hieruit weten we dat de *Iris-* dataset 150 gegevenspunten in vier kolommen bevat, zonder null-waarden. Alle gegevens zijn opgeslagen als 64-bits getallen met drijvende komma.

- **DataFrame.head()**: Vervolgens gebruiken we de `DataFrame`om de daadwerkelijke inhoud van de `head()` methode te bekijken. Laten we eens kijken hoe de eerste paar rijen van onze `iris_df` eruitzien:

```python
iris_df.head()
```

```text
   sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
0                5.1               3.5                1.4               0.2
1                4.9               3.0                1.4               0.2
2                4.7               3.2                1.3               0.2
3                4.6               3.1                1.5               0.2
4                5.0               3.6                1.4               0.2
```

- **DataFrame.tail()**: Omgekeerd gebruiken we de `DataFrame`om de laatste paar rijen van de `tail()` methode te bekijken:

```python
iris_df.tail()
```

```text
     sepal length (cm)  sepal width (cm)  petal length (cm)  petal width (cm)
145                6.7               3.0                5.2               2.3
146                6.3               2.5                5.0               1.9
147                6.5               3.0                5.2               2.0
148                6.2               3.4                5.4               2.3
149                5.9               3.0                5.1               1.8
```

> **Kort samengevat:** Zelfs door alleen de metadata over de informatie in een DataFrame of de eerste en laatste paar waarden ervan te bekijken, krijg je meteen een idee van de omvang, vorm en inhoud van de gegevens waarmee je werkt.

## Omgaan met ontbrekende gegevens
>
> **Leerdoel:** Aan het einde van deze subsectie weet je hoe je null-waarden in DataFrames kunt vervangen of verwijderen.

Veel datasets bevatten ontbrekende waarden. De manier waarop je daarmee omgaat, kan zowel je analyse als de daarop gebaseerde beslissingen beïnvloeden.

Een markering die je al hebt gezien, is `NaN`, oftewel Not a Number (geen getal). Dit is een speciale waarde met drijvende komma die pandas vaak gebruikt om een ontbrekende numerieke waarneming aan te geven.

De markering voor ontbrekende waarden hangt af van het dtype: kolommen met getallen met drijvende komma gebruiken vaak `NaN`, datum- en tijdkolommen gebruiken `NaT`, en nullable pandas-typen kunnen `pd.NA`gebruiken. Python `None` kan ook voorkomen in objectkolommen of worden omgezet naar de ontbrekende-waardenmarkering van de kolom. Gebruik `isna()`/`notna()` in plaats van waarden rechtstreeks met deze markeringen te vergelijken, en controleer het dtype voordat je een bewerking kiest.

Verken `NaN` en `None` in het [notebook](notebook.ipynb)van deze les. De opzettelijke `TypeError` demonstreert een NumPy-objectarray, niet het gedrag van elke pandas-reductie.

- **Null-waarden detecteren**: In `pandas`zijn de methoden `isnull()` en `notnull()` je belangrijkste methoden om null-gegevens te detecteren. Beide geven Booleaanse maskers voor je gegevens terug. We gebruiken `numpy` voor `NaN` waarden:

```python
import numpy as np

example1 = pd.Series([0, np.nan, '', None])
example1.isnull()
```

```text
0    False
1     True
2    False
3     True
dtype: bool
```

Bekijk de uitvoer goed. Nul is een geldige waarde, geen ontbrekende waarde. De lege tekenreeks `''` wordt hier ook als een aanwezige waarde behandeld. Als je gegevensbron een lege tekenreeks gebruikt voor ‘onbekend’, leg die afspraak dan vast en zet deze expliciet om in een markering voor ontbrekende waarden voordat je de gegevens analyseert.

Laten we dit nu omdraaien en deze methoden gebruiken op een manier die meer lijkt op het praktische gebruik ervan. Je kunt Booleaanse maskers rechtstreeks gebruiken als ``Series`` of ``DataFrame`` index, wat handig kan zijn wanneer je met afzonderlijke ontbrekende (of aanwezige) waarden wilt werken.

> **Kort samengevat**: Zowel de `isnull()` als de `notnull()` methoden geven vergelijkbare resultaten wanneer je ze gebruikt in `DataFrame`s: ze tonen de resultaten en de index ervan, wat je enorm helpt bij het verwerken van je gegevens.

- **Null-waarden verwijderen**: pandas kan ontbrekende waarden uit een `Series` verwijderen, of rijen en kolommen uit een `DataFrame`. De omvang van een dataset is op zichzelf geen reden om gegevens te verwijderen: denk eerst na over waarom waarden ontbreken en of verwijdering je resultaten zou vertekenen. Ga terug naar om de bewerking te bekijken `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Voordat je het resultaat opnieuw toewijst, `example1.dropna()` selecteert dezelfde waarden als `example1[example1.notnull()]`. Door het resultaat toe te wijzen, vervang je onze variabele door de gefilterde Series; de resterende indexlabels zijn nog steeds 0 en 2.

Omdat `DataFrame`s twee dimensies hebben, bieden ze meer mogelijkheden voor het verwijderen van gegevens.

```python
example2 = pd.DataFrame([[1,      np.nan, 7], 
                         [2,      5,      8], 
                         [np.nan, 6,      9]])
example2
```

|      | 0 | 1 | 2 |
|------|---|---|---|
|0     |1.0|NaN|7  |
|1     |2.0|5.0|8  |
|2     |NaN|6.0|9  |

(Is het je opgevallen dat pandas twee kolommen heeft omgezet naar floats om de `NaN`s te kunnen bevatten?)

Je kunt geen afzonderlijke waarde uit een `DataFrame`verwijderen; je moet dus volledige rijen of kolommen verwijderen. Afhankelijk van wat je doet, wil je misschien het een of het ander verwijderen. Daarom biedt pandas opties voor beide. Omdat kolommen in datawetenschap doorgaans variabelen voorstellen en rijen waarnemingen, verwijder je waarschijnlijk eerder rijen met gegevens; de standaardinstelling van `dropna()` is om alle rijen te verwijderen die null-waarden bevatten:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Zo nodig kun je NA-waarden uit kolommen verwijderen. Gebruik `axis=1` hiervoor:

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Houd er rekening mee dat hierdoor veel gegevens kunnen worden verwijderd die je misschien wilt behouden, vooral in kleinere datasets. Wat als je alleen rijen of kolommen wilt verwijderen die meerdere of zelfs uitsluitend null-waarden bevatten? Je geeft die instellingen op in `dropna` met de parameters `how` en `thresh` .

Standaard `how='any'`. Gebruik `help(example2.dropna)` om de beschikbare opties te bekijken. Met `how='all'` verwijder je alleen rijen of kolommen waarvan alle waarden ontbreken. Laten we een volledig ontbrekende kolom toevoegen aan ons voorbeeld:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

De `thresh` parameter biedt meer gedetailleerde controle: je stelt in hoeveel *niet-null* waarden een rij of kolom moet bevatten om behouden te blijven:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Hier zijn de eerste en laatste rij verwijderd, omdat ze slechts twee niet-null-waarden bevatten.

- **Nullwaarden invullen**: Afhankelijk van je dataset kan het soms zinvoller zijn om nullwaarden in te vullen met geldige waarden dan om ze te verwijderen. Je kunt `isnull` gebruiken om dit ter plekke te doen, maar dat kan omslachtig zijn, vooral als je veel waarden moet invullen. Omdat dit een veelvoorkomende taak in datawetenschap is, biedt pandas `fillna`, waarmee een kopie wordt teruggegeven van de `Series` of `DataFrame` waarin de ontbrekende waarden zijn vervangen door een waarde naar keuze. Laten we nog een voorbeeld maken `Series` om te zien hoe dit in de praktijk werkt.

```python
example3 = pd.Series([1, np.nan, 2, None, 3], index=list('abcde'))
example3
```

```text
a    1.0
b    NaN
c    2.0
d    NaN
e    3.0
dtype: float64
```

Je kunt alle nullwaarden invullen met één waarde, zoals `0`:

```python
example3.fillna(0)
```

```text
a    1.0
b    0.0
c    2.0
d    0.0
e    3.0
dtype: float64
```

Je kunt **voorwaarts invullen** nullwaarden, waarbij de laatst geldige waarde wordt gebruikt om een nullwaarde in te vullen:

```python
example3.ffill()
```

```text
a    1.0
b    1.0
c    2.0
d    2.0
e    3.0
dtype: float64
```

Je kunt ook **achterwaarts invullen** om de volgende geldige waarde achterwaarts door te geven en zo een nullwaarde in te vullen:

```python
example3.bfill()
```

```text
a    1.0
b    2.0
c    2.0
d    3.0
e    3.0
dtype: float64
```

Voor een `DataFrame`kun je een `axis` opgeven waarlangs ontbrekende waarden moeten worden ingevuld. Gebruik `example2` opnieuw:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Merk op dat wanneer er geen eerdere waarde beschikbaar is om voorwaarts in te vullen, de nullwaarde behouden blijft.

Dit is een mechanische demonstratie, geen aanbeveling om waarden tussen niet-gerelateerde kolommen over te nemen. Een ontbrekende temperatuur invullen met een aangrenzende bevolkingskolom zou betekenisloos zijn. Vul alleen voorwaarts in als de volgorde en betekenis van de waarnemingen dat rechtvaardigen.

> **Belangrijkste punt:** Er zijn meerdere manieren om met ontbrekende waarden in je datasets om te gaan. De specifieke strategie die je gebruikt (of je ze verwijdert, vervangt of zelfs hoe je ze vervangt) moet worden bepaald door de specifieke kenmerken van die gegevens. Hoe meer je met datasets werkt en ermee omgaat, hoe beter je leert hoe je ontbrekende waarden kunt aanpakken.

## Dubbele gegevens verwijderen

> **Leerdoel:** Aan het einde van deze subsectie kun je dubbele waarden in DataFrames herkennen en verwijderen.

Naast ontbrekende gegevens kom je in datasets uit de echte wereld vaak ook dubbele gegevens tegen. Gelukkig `pandas` biedt pandas een eenvoudige manier om dubbele vermeldingen te detecteren en te verwijderen.

- **Dubbele waarden herkennen: `duplicated`**: Je kunt dubbele waarden eenvoudig opsporen met de `duplicated` methode in pandas, die een Booleaanse maskering teruggeeft die aangeeft of een item in een `DataFrame` een duplicaat is van een eerder item. Laten we nog een voorbeeld maken `DataFrame` om dit in actie te zien.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |letters|getallen|
|------|-------|-------|
|0     |A      |1      |
|1     |B      |2      |
|2     |A      |1      |
|3     |B      |3      |
|4     |B      |3      |

```python
example4.duplicated()
```

```text
0    False
1    False
2     True
3    False
4     True
dtype: bool
```

- **Duplicaten verwijderen: `drop_duplicates`:** geeft simpelweg een kopie terug van de gegevens waarin alle `duplicated` waarden `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Zowel `duplicated` als `drop_duplicates` gaan standaard uit van alle kolommen, maar je kunt opgeven dat ze slechts een subset van de kolommen in je `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Belangrijkste punt:** Onderzoek dubbele records voordat je ze verwijdert. Herhaalde transacties, metingen of gedeelde namen kunnen legitiem zijn. Bepaal de sleutel van het record en controleer het effect op totalen; documenteer alle verwijderde rijen.


## 🚀 Uitdaging

Al het besproken materiaal is beschikbaar als een [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Daarnaast staan er oefeningen na elke sectie. Probeer ze eens!

## [Quiz na het college](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Herhaling en zelfstudie

Er zijn veel manieren om je gegevens te verkennen en voor te bereiden op analyse en modellering. Het opschonen van gegevens is een belangrijke stap die je vooral leert door zelf aan de slag te gaan. Probeer deze uitdagingen van Kaggle om technieken te verkennen die in deze les niet aan bod kwamen.

- [Uitdaging gegevens opschonen: datums parseren](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Uitdaging gegevens opschonen: gegevens schalen en normaliseren](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Opdracht

[Gegevens uit een formulier evalueren](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->