# Werken met Gegevens: Python en de Pandas Bibliotheek

| ![ Sketchnote van [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/07-WorkWithPython.8bf4a5013718bef9.webp) |
| :-------------------------------------------------------------------------------------------------------: |
|                 Werken met Python - _Sketchnote door [@nitya](https://twitter.com/nitya)_                 |

[![Intro Video](../../../../translated_images/nl/video-ds-python.245247dc811db8e4.webp)](https://youtu.be/dZjWOGbsN4Y)

Hoewel databases zeer efficiënte manieren bieden om data op te slaan en te bevragen met querytalen, is de meest flexibele manier van dataverwerking het schrijven van je eigen programma om data te manipuleren. In veel gevallen zou een database-query effectiever zijn. Echter, in sommige gevallen wanneer meer complexe dataverwerking nodig is, kan dit niet gemakkelijk met SQL worden gedaan. 
Dataverwerking kan geprogrammeerd worden in elke programmeertaal, maar er zijn bepaalde talen die hoger niveau zijn met betrekking tot werken met data. Datascientists geven meestal de voorkeur aan een van de volgende talen:

* **[Python](https://www.python.org/)**, een programmeertaal voor algemeen gebruik, die vaak wordt beschouwd als een van de beste opties voor beginners vanwege de eenvoud. Python heeft veel aanvullende bibliotheken waarmee je allerlei praktische problemen kunt oplossen, zoals het extraheren van gegevens uit een ZIP-archief of het omzetten van een afbeelding naar grijstinten. Naast datawetenschap wordt Python ook vaak gebruikt voor webontwikkeling. 
* **[R](https://www.r-project.org/)** is een programmeertaal en -omgeving voor statistische berekeningen en grafische toepassingen. De pakketrepository CRAN biedt veel hulpmiddelen voor analyse.
* **[Julia](https://julialang.org/)** is een programmeertaal voor algemeen gebruik, ontworpen voor numerieke berekeningen met hoge prestaties. De prestaties zijn afhankelijk van de implementatie en de werklast, niet alleen van de programmeertaal.

In deze les richten we ons op het gebruiken van Python voor eenvoudige dataverwerking. We gaan uit van basiskennis van de taal. Als je een diepere introductie in Python wilt, kun je een van de volgende bronnen raadplegen:

* [Learn Python in a Fun Way with Turtle Graphics and Fractals](https://github.com/shwars/pycourse) - GitHub-gebaseerde korte introductiecursus in Python programmeren
* [Take your First Steps with Python](https://docs.microsoft.com/en-us/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Leerpad op [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

Data kan in vele vormen voorkomen. In deze les behandelen we drie vormen van data - **tabelgegevens**, **tekst** en **afbeeldingen**.

We richten ons op een paar voorbeelden van dataverwerking, in plaats van een volledig overzicht te geven van alle gerelateerde bibliotheken. Dit stelt je in staat de hoofdlijn te begrijpen van wat mogelijk is, en geeft je inzicht in waar je oplossingen kunt vinden als je ze nodig hebt.

> **Meest nuttige advies**. Wanneer je een bepaalde bewerking op data wilt uitvoeren die je niet weet hoe je moet doen, probeer ernaar te zoeken op internet. [Stackoverflow](https://stackoverflow.com/) bevat meestal veel nuttige Python codevoorbeelden voor veel voorkomende taken. 



## [Voor-lezing quiz](https://ff-quizzes.netlify.app/en/ds/quiz/12)

## Leerdoelen en vereiste voorkennis

Je lijnt Series uit op index, filtert en groepeert DataFrames, verwerkt tijdgeïndexeerde tellingen en haalt eenvoudige co-occurrences van termen eruit. Basiskennis van Python en de vereisten op hoofdniveau zijn vereist. Voer notebooks uit vanuit deze lesdirectory; gebruik de lokale historische/synthetische invoer voordat je optionele externe gegevens probeert.

## Tabelgegevens en Dataframes

Je hebt al tabelgegevens ontmoet toen we het hadden over relationele databases. Wanneer je veel data hebt, opgesplitst over verschillende gekoppelde tabellen, is het zeker zinvol SQL te gebruiken om ermee te werken. Er zijn echter veel gevallen waarin we een tabel met data hebben en we wat **inzicht** of **begrip** over deze data willen krijgen, zoals de verdeling, correlatie tussen waarden, etc. In datawetenschap zijn er veel gevallen waarin we transformaties van de originele data moeten uitvoeren, gevolgd door visualisatie. Beide stappen kunnen eenvoudig met Python worden gedaan.

Er zijn twee meest nuttige bibliotheken in Python die je kunnen helpen met tabeldata:

* **[Pandas](https://pandas.pydata.org/)** laat je zogenaamde **Dataframes** manipuleren, die analoog zijn aan relationele tabellen. Je kunt benoemde kolommen hebben en verschillende operaties uitvoeren op rijen, kolommen en Dataframes in het algemeen. 
* **[Numpy](https://numpy.org/)** is een bibliotheek voor het werken met **tensors**, dat wil zeggen multi-dimensionale **arrays**. Arrays bevatten waarden van hetzelfde onderliggende type, en zijn eenvoudiger dan Dataframes, maar bieden meer wiskundige operaties en creëren minder overhead.

Er zijn ook een paar andere bibliotheken die je moet kennen:

* **[Matplotlib](https://matplotlib.org/)** is een bibliotheek die wordt gebruikt voor datavisualisatie en het plotten van grafieken
* **[SciPy](https://www.scipy.org/)** is een bibliotheek met enkele aanvullende wetenschappelijke functies. We zijn deze bibliotheek al tegengekomen bij het bespreken van waarschijnlijkheid en statistiek

Hier is een stuk code dat je typisch gebruikt om deze bibliotheken te importeren aan het begin van je Python-programma:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
``` 

Pandas is gericht op een paar basisconcepten.

### Series 

**Series** is een reeks waarden, vergelijkbaar met een lijst of numpy array. Het belangrijkste verschil is dat een series ook een **index** heeft, en wanneer we operaties op series uitvoeren (bijvoorbeeld optellen), wordt de index in aanmerking genomen. De index kan zo simpel zijn als een geheel getal rij-nummer (dit is de standaard index bij het maken van een series uit een lijst of array), of het kan een complexe structuur hebben, zoals een datuminterval.

> **Opmerking**: Er is enige introductiecode voor Pandas in het bijbehorende notebook [`notebook.ipynb`](notebook.ipynb). We behandelen hier slechts enkele voorbeelden en je bent zeker welkom om het volledige notebook te bekijken.

Overweeg een voorbeeld: we willen de verkoop van onze ijswinkel analyseren. Laten we een series maken van verkopen (aantal verkochte items per dag) over een bepaalde periode:

```python
start_date = "Jan 1, 2020"
end_date = "Mar 31, 2020"
idx = pd.date_range(start_date,end_date)
print(f"Length of index is {len(idx)}")
items_sold = pd.Series(np.random.randint(25,50,size=len(idx)),index=idx)
items_sold.plot()
```

![Tijdseries Grafiek](../../../../translated_images/nl/timeseries-1.80de678ab1cf727e.webp)

Stel nu dat we elke week een feestje organiseren voor vrienden, en we nemen extra 10 pakken ijs mee voor het feest. We kunnen een andere series maken, geïndexeerd op week, om dat te demonstreren:

```python
additional_items = pd.Series(10,index=pd.date_range(start_date,end_date,freq="W"))
```

Wanneer we twee series optellen, krijgen we het totaal aantal:

```python
total_items = items_sold.add(additional_items,fill_value=0)
total_items.plot()
```

![Tijdseries Grafiek](../../../../translated_images/nl/timeseries-2.aae51d575c55181c.webp)

> **Let op** dat `items_sold + additional_items` zou opleveren `NaN` (*Geen getal*) op datums die ontbreken in `additional_items`. pandas stemt de twee Series af op basis van hun datumlabels. Hier `fill_value=0` is geschikt omdat het ontbreken van een wekelijkse invoer betekent dat er nul extra pakken zijn, niet dat het aantal verkopen onbekend is.

Met tijdseries kunnen we ook de series **resamplen** met verschillende tijdsintervallen. Bijvoorbeeld, stel dat we het gemiddelde maandelijkse verkoopvolume willen berekenen. We kunnen de volgende code gebruiken:

```python
monthly = total_items.resample("1ME").mean()
ax = monthly.plot(kind='bar')
```

![Maandelijkse Tijdseries Gemiddelden](../../../../translated_images/nl/timeseries-3.f3147cbc8c624881.webp)

### DataFrame

Een DataFrame is in essentie een verzameling van series met dezelfde index. We kunnen verschillende series samenvoegen in een DataFrame:

```python
a = pd.Series(range(1,10))
b = pd.Series(["I","like","to","use","Python","and","Pandas","very","much"],index=range(0,9))
df = pd.DataFrame([a,b])
```

Dit maakt een horizontale tabel zoals deze:

|     | 0   | 1    | 2   | 3   | 4      | 5   | 6      | 7    | 8    |
| --- | --- | ---- | --- | --- | ------ | --- | ------ | ---- | ---- |
| 0   | 1   | 2    | 3   | 4   | 5      | 6   | 7      | 8    | 9    |
| 1   | I   | like | to  | use | Python | and | Pandas | very | much |

We kunnen ook Series als kolommen gebruiken, en kolomnamen specificeren via een dictionary:

```python
df = pd.DataFrame({ 'A' : a, 'B' : b })
```

Dit geeft ons een tabel zoals deze:

|     | A   | B      |
| --- | --- | ------ |
| 0   | 1   | I      |
| 1   | 2   | like   |
| 2   | 3   | to     |
| 3   | 4   | use    |
| 4   | 5   | Python |
| 5   | 6   | and    |
| 6   | 7   | Pandas |
| 7   | 8   | very   |
| 8   | 9   | much   |

**Let op** dat we deze tabelindeling ook kunnen krijgen door de vorige tabel te transponeren, bijvoorbeeld door te schrijven 

```python
df = pd.DataFrame([a,b]).T.rename(columns={ 0 : 'A', 1 : 'B' })
```

Hier betekent `.T` de bewerking van het transponeren van de DataFrame, dat wil zeggen rijen en kolommen verwisselen, en de `rename` bewerking stelt ons in staat de kolommen opnieuw te benoemen om het vorige voorbeeld te laten kloppen.

Hier zijn een paar van de belangrijkste bewerkingen die we op DataFrames kunnen uitvoeren:

**Kolomselectie**. We kunnen individuele kolommen selecteren door te schrijven `df['A']` - deze bewerking geeft een Series terug. We kunnen ook een subset van kolommen selecteren naar een ander DataFrame door te schrijven `df[['B','A']]` - dit geeft een ander DataFrame terug.

**Filteren** van alleen bepaalde rijen op basis van criteria. Bijvoorbeeld, om alleen rijen met kolom `A` groter dan 5 te behouden, kunnen we schrijven `df[df['A']>5]`.

> **Let op**: De manier waarop filteren werkt is als volgt. De expressie `df['A']<5` geeft een booleaanse series terug, die aanduidt of de expressie `True` of `False` is voor elk element van de originele series `df['A']`. Wanneer een booleaanse series wordt gebruikt als index, retourneert het een subset van de rijen in de DataFrame. Daarom is het niet mogelijk een willekeurige Python booleaanse expressie te gebruiken, bijvoorbeeld schrijven `df[df['A']>5 and df['A']<7]` zou fout zijn. In plaats daarvan moet je de speciale `&` operatie voor booleaanse series gebruiken, en schrijven `df[(df['A']>5) & (df['A']<7)]` (*haakjes zijn hier belangrijk*).

**Nieuwe berekenbare kolommen maken**. We kunnen eenvoudig nieuwe berekenbare kolommen toevoegen aan onze DataFrame met een intuïtieve expressie zoals deze:

```python
df['DivA'] = df['A']-df['A'].mean() 
``` 

Dit voorbeeld berekent de afwijking van A ten opzichte van zijn gemiddelde waarde. Wat er eigenlijk gebeurt is dat we een series berekenen, en deze series toewijzen aan de linkerkant, waardoor een nieuwe kolom ontstaat. Daarom kunnen we geen bewerkingen gebruiken die niet compatibel zijn met series, bijvoorbeeld de volgende code is fout:

```python
# Verkeerde code -> df['ADescr'] = "Low" als df['A'] < 5 anders "Hi"
df['LenB'] = len(df['B']) # <- Verkeerd resultaat
``` 

Het laatste voorbeeld, hoewel syntactisch correct, geeft een fout resultaat, omdat het de lengte van de series `B` toewijst aan alle waarden in de kolom, en niet de lengte van de individuele elementen zoals bedoeld.

Wanneer we complexe expressies moeten berekenen zoals deze, kunnen we de `apply` functie gebruiken. Het laatste voorbeeld kan als volgt worden geschreven:

```python
df['LenB'] = df['B'].apply(lambda x : len(x))
# of
df['LenB'] = df['B'].apply(len)
```

Na bovenstaande bewerkingen hebben we de volgende DataFrame:

|     | A   | B      | DivA | LenB |
| --- | --- | ------ | ---- | ---- |
| 0   | 1   | I      | -4.0 | 1    |
| 1   | 2   | like   | -3.0 | 4    |
| 2   | 3   | to     | -2.0 | 2    |
| 3   | 4   | use    | -1.0 | 3    |
| 4   | 5   | Python | 0.0  | 6    |
| 5   | 6   | and    | 1.0  | 3    |
| 6   | 7   | Pandas | 2.0  | 6    |
| 7   | 8   | very   | 3.0  | 4    |
| 8   | 9   | much   | 4.0  | 4    |

**Rijen selecteren op basis van nummer** kan gedaan worden met de constructie `iloc`. Bijvoorbeeld, om de eerste 5 rijen van de DataFrame te selecteren:

```python
df.iloc[:5]
```

**Groepeerbewerking** wordt vaak gebruikt om een resultaat te krijgen vergelijkbaar met *draaitabellen* in Excel. Stel dat we het gemiddelde van kolom `A` willen berekenen voor elk gegeven aantal `LenB`. Dan kunnen we onze DataFrame groeperen op `LenB` en `mean` aanroepen:

```python
df.groupby(by='LenB')[['A','DivA']].mean()
```

Als we het gemiddelde en het aantal elementen in de groep tegelijk willen berekenen, kunnen we de meer gecompliceerde `aggregate` functie gebruiken:

```python
df.groupby(by='LenB') \
 .aggregate({ 'DivA' : len, 'A' : lambda x: x.mean() }) \
 .rename(columns={ 'DivA' : 'Count', 'A' : 'Mean'})
```

Dit geeft ons de volgende tabel:

| LenB | Aantal | Gemiddelde |
| ---- | ------ | ---------- |
| 1    | 1      | 1.000000   |
| 2    | 1      | 3.000000   |
| 3    | 2      | 5.000000   |
| 4    | 3      | 6.333333   |
| 6    | 2      | 6.000000   |

### Gegevens verkrijgen

We hebben gezien hoe we Series en DataFrames kunnen maken op basis van Python-objecten. Gegevens kunnen ook afkomstig zijn uit een CSV-bestand. Laad de meegeleverde dataset met honing vanuit de map van deze les als volgt:

```python
df = pd.read_csv('../../data/honey.csv')
```

We zullen meer voorbeelden zien van het laden van data, inclusief het ophalen ervan van externe websites, in de sectie "Uitdaging"


### Printen en Plotten

Een Data Scientist moet vaak de data verkennen, dus het is belangrijk om deze te visualiseren. Wanneer een DataFrame groot is, willen we vaak gewoon zeker weten dat we alles correct doen door de eerste paar rijen af te drukken. Dit kan gedaan worden door `df.head()` aan te roepen. Als je het uitvoert vanuit Jupyter Notebook, zal het de DataFrame in een mooie tabelvorm afdrukken.

We hebben ook het gebruik van de `plot`-functie gezien om enkele kolommen te visualiseren. Hoewel `plot` erg handig is voor veel taken en vele verschillende grafiektype ondersteunt via de `kind=` parameter, kun je altijd de ruwe `matplotlib` bibliotheek gebruiken om iets complexers te plotten. We zullen data visualisatie in detail behandelen in aparte lesonderdelen.

Dit overzicht behandelt de belangrijkste concepten van Pandas, maar de bibliotheek is erg rijk, en er is geen limiet aan wat je ermee kunt doen! Laten we deze kennis nu toepassen om een specifiek probleem op te lossen.

## 🚀 Uitdaging 1: Analyse van de COVID-verspreiding

Bekijk eerst **historisch gerapporteerde COVID-19-gevallen**, met behulp van de meegeleverde Johns Hopkins CSSE-snapshot voor de periode **22 januari–15 juni 2020**. De [upstream-repository](https://github.com/CSSEGISandData/COVID-19) stopte op 10 maart 2023 met dagelijkse updates. Dit zijn gerapporteerde aantallen, niet alle infecties of actuele surveillance. Het notebook toont het datumbereik en leest de lokale bevolkingstabel, zodat de standaardanalyse offline werkt.

Omdat we willen aantonen hoe je met data omgaat, nodigen we je uit om [`notebook-covidspread.ipynb`](notebook-covidspread.ipynb) te openen en van boven naar beneden te lezen. Je kunt ook cellen uitvoeren en enkele uitdagingen doen die we voor je aan het eind hebben achtergelaten.

![COVID-verspreiding](../../../../translated_images/nl/covidspread.f3d131c4f1d260ab.webp)

> Als je niet weet hoe je code in Jupyter Notebook moet uitvoeren, kijk dan naar [dit artikel](https://soshnikov.com/education/how-to-execute-notebooks-from-github/).

## Werken met Ongestructureerde Data

Hoewel data vaak in tabelvorm komt, moeten we in sommige gevallen omgaan met minder gestructureerde data, bijvoorbeeld tekst of afbeeldingen. Om in dat geval de hierboven getoonde dataverwerkingstechnieken toe te passen, moeten we op de een of andere manier gestructureerde data **extraheren**. Hier zijn een paar voorbeelden:

* Trefwoorden uit tekst halen en bekijken hoe vaak die trefwoorden voorkomen
* Neurale netwerken gebruiken om informatie te halen uit objecten op de afbeelding
* Afmetingen van afbeeldingen of objectlabels ophalen, en daarbij machtigingen en onzekerheid controleren

## 🚀 Uitdaging 2: Analyse van COVID-artikelen

Oefen tekstverwerking met acht **fictieve samenvattingen** die in het notebook zijn opgenomen. Deze kleine testset met repositorylicentie maakt de standaardoefening reproduceerbaar zonder een grote download. Het is geen echte biomedische corpus en kan geen behandelingsaanbevelingen ondersteunen.

Het optionele pad met echte data maakt gebruik van het historische [CORD-19 dataset](https://github.com/allenai/cord19). De laatste release was **2 juni 2022**, met volgens de beheerders meer dan één miljoen geïndexeerde artikelen. Haal `metadata.csv` op via de officiële release-instructies of Kaggle (registratie kan nodig zijn), bekijk de dataset en de licenties van afzonderlijke artikelen, en stel `CORD19_METADATA` in op een lokaal CSV-pad. Leg de bron-URL, releasedatum, bestandsgrootte in bytes en SHA-256-digest vast. Het laatste volledige archief staat vermeld als **18,7 GB**; vermijd het downloaden van volledige teksten alleen om metadata te verkrijgen. Er vindt niet automatisch een externe download plaats.

Beide paden vereisen `abstract` en `publish_time` kolommen. Ontbrekende samenvattingen worden lege tekst; niet-parseerbare datums worden gerapporteerd en weggelaten uit analyses op datum, maar niet uit alle termtellingen. Het notebook telt vermeldingen van volledige woorden en genereert een **niet-negatieve co-occurrencematrix van 11 × 7**. Co-vermelding is geen bewijs dat een geneesmiddel een aandoening behandelt; ontkenningen, publicatiebias en veranderende publicatievolumes zijn van belang. Januari-tellingen worden niet gewist om grafieken vloeiender te maken.

Open [`notebook-papers.ipynb`](notebook-papers.ipynb) en lees het van boven naar beneden. Je kunt ook cellen uitvoeren en enkele uitdagingen doen die we voor je aan het eind hebben achtergelaten.

![COVID Medische Behandeling](../../../../translated_images/nl/covidtreat.b2ba59f57ca45fbc.webp)

## Verwerken van Beelddata

Onlangs zijn er zeer krachtige AI-modellen ontwikkeld die ons in staat stellen afbeeldingen te begrijpen. Er zijn veel taken die kunnen worden opgelost met behulp van voorgetrainde neurale netwerken of clouddiensten. Enkele voorbeelden zijn:

* **Beeldclassificatie** wijst een afbeelding toe aan een vooraf gedefinieerde categorie.
* **Objectdetectie** lokaliseert objecten en voorspelt hun categorieën.
* **Gezichtsdetectie** lokaliseert gezichten; dit is iets anders dan een persoon identificeren en stelt niets vast over diens emotie, genderidentiteit of leeftijd.

Dit zijn optionele concepten, geen vereiste om een clouddienst in te richten. De [lessen over computervisie van AI voor Beginners](https://github.com/microsoft/AI-For-Beginners/tree/main/lessons/4-ComputerVision) bieden een aanvullend conceptueel leertraject. Deze cursus behoudt klassieke datawetenschap en Azure Machine Learning voor de latere cloudopdrachten.

**Servicenotitie (beoordeeld in december 2026):** Face API- [documentatie over kenmerken](https://learn.microsoft.com/en-us/azure/ai-services/face/concept-face-detection) vermeldt dat mogelijkheden voor emotie en geslacht zijn beëindigd en mogelijkheden met betrekking tot leeftijd beperkt zijn. Volg geen oudere workshops die onbeperkte gevolgtrekkingen beloven. Raadpleeg het [huidige overzicht](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity) en [beleid voor beperkte toegang](https://learn.microsoft.com/en-us/legal/cognitive-services/computer-vision/limited-access-identity) voordat u een biometrische dienst overweegt. Herkenningsfuncties zijn onderworpen aan geschiktheids- en goedkeuringsvereisten. Verkrijg passende toestemming, beperk de bewaartermijn en leid geen innerlijke toestanden van mensen af op basis van hun uiterlijk.

## Conclusie

Of je nu gestructureerde of ongestructureerde data hebt, met Python kun je alle stappen uitvoeren die met dataverwerking en -begrip te maken hebben. Het is waarschijnlijk de meest flexibele manier van dataverwerking, en daarom gebruiken de meeste data scientists Python als hun primaire hulpmiddel. Het is waarschijnlijk een goed idee om Python grondig te leren als je het serieus meent met je data science-reis!

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ds/quiz/13)

## Review & Zelfstudie

**Boeken**

* [Wes McKinney. Python for Data Analysis: Data Wrangling with Pandas, NumPy, and IPython](https://www.amazon.com/gp/product/1491957662)

**Online Bronnen**

* Officieel [10 minuten met Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html) tutorial
* [Documentatie over visualisatie met Pandas](https://pandas.pydata.org/pandas-docs/stable/user_guide/visualization.html)
* [Machine learning voor beginners: gegevens voorbereiden voor regressie](https://github.com/microsoft/ML-For-Beginners/tree/main/2-Regression) verbindt deze tabellen en grafieken met klassieke voorspelling; dit is aanvullend materiaal, geen vervanging voor deze les.

### Installatie en referentieresultaten

Gebruik de root [installatiehandleiding](../../INSTALLATION.md) en de vereisten; voer daarna Python-notebooks vanuit deze lesmap uit. Geen enkel notebook installeert pakketten. In het basisgroeperingsvoorbeeld worden numerieke `A` en `DivA` kolommen expliciet geselecteerd; de groepsaantallen tellen op tot negen. `ME` is de resamplingfrequentie voor het maandeinde. De COVID- en synthetic-papers-paden vereisen geen netwerk.

De optionele [R-notebook](R/notebook.ipynb) gebruikt een R-kernel en de `dplyr`, `ggplot2`, `lubridate`, `xts`, `stringr`, en `repr` pakketten. Voer het uit vanuit `R`; het gebruikt gegenereerde gegevens en is niet gevalideerd met een Python-run. Installeer de R-afhankelijkheden buiten het notebook volgens de instructies voor uw R-omgeving.

Met `Rscript` en die zes pakketten al beschikbaar, voer je de installatievrije validatiepoort uit vanuit de hoofdmap van de repository:

```shell
python 2-Working-With-Data/tests/validate_r.py
```

De runner gebruikt alleen de standaardbibliotheek van Python om elke R-codecel ongewijzigd uit te pakken en roept vervolgens `Rscript --vanilla` met de map van dit notitieblok `R` map als werkmap. Het controleert schrikkeldatums, 52 toevoegingen van zondagen, verwerking van ontbrekende waarden, maandgemiddelden, groepsgemiddelden/aantallen en vijf PDF-plots van één pagina. Zichtbare ggplot-expressies worden expliciet afgedrukt, overeenkomstig het weergavegedrag van het notitieblok. Het vult nooit oefeningen in, installeert geen pakketten en wijzigt het notitieblok niet.

Artefacten worden opgeslagen in een unieke map onder `2-Working-With-Data/tests/artifacts`; gebruik `--output-dir <directory>` om een andere hoofdmap voor artefacten te kiezen. Als R of pakketten ontbreken, wordt **BLOCKED** gemeld met een niet-nulstatus, niet als geslaagd. De uitvoering heeft een time-out van 180 seconden. De structurele tests kunnen zonder R worden uitgevoerd met `python -m unittest discover -s 2-Working-With-Data/tests -p test_r_runner.py -v`, maar ze tonen **niet** aan dat de R-voorbeelden worden uitgevoerd.

**Python Leren**

* [Leer Python op een leuke manier met Turtle Graphics en Fractals](https://github.com/shwars/pycourse)
* [Zet je eerste stappen met Python](https://docs.microsoft.com/learn/paths/python-first-steps/?WT.mc_id=academic-77958-bethanycheum) Leerpad op [Microsoft Learn](http://learn.microsoft.com/?WT.mc_id=academic-77958-bethanycheum)

## Opdracht

[Voer een meer gedetailleerde data-analyse uit voor de bovenstaande uitdagingen](assignment.md)

## Credits

Deze les is met ♥️ geschreven door [Dmitry Soshnikov](http://soshnikov.com)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->