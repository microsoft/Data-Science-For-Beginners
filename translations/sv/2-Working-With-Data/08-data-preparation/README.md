# Arbeta med data: Dataförberedelseion

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sv/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Dataförberedelse – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Beroende på källan kan rådata innehålla vissa inkonsekvenser som skapar utmaningar vid analys och modellering. Med andra ord kan data klassificeras som ”smutsig” och behöva rensas. Den här lektionen fokuserar på tekniker för att rensa och omvandla data så att problem med saknade, felaktiga eller ofullständiga data hanteras. Ämnena i lektionen använder Python och Pandas-biblioteket och kommer att [demonstreras i anteckningsboken](notebook.ipynb) i den här katalogen.

Använd Python-kraven i roten och kör från den här lektionskatalogen. Anteckningsboken utlöser avsiktligt ett `TypeError` när en array som innehåller `None`summeras; läs förklaringen och fortsätt sedan med nästa cell. Den här enskilda cellen är märkt `raises-exception` för avgränsad validering. Övningsceller som bara innehåller kommentarer och det sista TODO-objektet ska eleverna själva arbeta med, de är inte färdiga lösningar.

Tilldela ifyllda kolumner uttryckligen, till exempel `df['age'] = df['age'].fillna(df['age'].median())`. Använd inte `df['age'].fillna(..., inplace=True)`: ändringar i en vald Series uppdaterar inte alltid den överordnade Series på ett tillförlitligt sätt, särskilt inte med pandas Copy-on-Write. Framåt-/och bakåtfyllning använder `.ffill()` och `.bfill()`; använd dem endast när radordningen har ett meningsfullt samband.

För nästan identiska värden `.str.strip()` tar bara bort blanksteg i början och slutet; `.str.replace(r'\s+', ' ', regex=True).str.strip()` tar också bort upprepade blanksteg inuti texten. Namn som matchar är kandidater för granskning, **inte unika person-ID:n**. Anteckningsboken markerar kandidater och bevarar olika ID:n och köpposter i stället för att tyst ta bort personer.

## Lärandemål och förkunskaper

Efter lektion 07 ska du kunna granska saknade värden, välja och motivera en rensningsstrategi samt skilja en dubblettpost från ett möjligt namn som delas av flera personer. Python-miljön i roten innehåller biblioteken; inget tjänstkonto behövs. Bevara ursprungliga värden och förklara varje omvandling så att någon annan kan granska dina beslut.

## Vikten av att rensa data

- **Enkel användning och återanvändning**: När data är ordentligt organiserade och normaliserade blir de enklare att söka i, använda och dela med andra.

- **Konsekvens**: Datavetenskap kräver ofta att man arbetar med mer än en datamängd, där datamängder från olika källor behöver sammanfogas. Om varje enskild datamängd följer en gemensam standard förblir data användbara när de slås samman till en enda datamängd.

- **Modellkvalitet**: Lämplig rensning kan förbättra modellkvaliteten, men omotiverad imputering eller borttagning kan också införa bias. Anpassa inlärd förbehandling endast på träningsdata och utvärdera dess effekt i stället för att utgå från att varje rensningssteg hjälper.

## Vanliga mål och strategier för datarensning

- **Utforska en datamängd**: Datautforskning, som behandlas i en [senare lektion](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) kan hjälpa dig att upptäcka data som behöver rensas. Genom att visuellt granska värden i en datamängd kan du bilda dig en uppfattning om hur resten ser ut eller få en idé om vilka problem som kan lösas. Utforskning kan omfatta grundläggande frågor, visualiseringar och urval.

-  **Formatering**: Beroende på källan kan data presenteras på olika sätt. Det kan skapa problem när man söker efter och återger värden, eftersom värdena finns i datamängden men inte återges korrekt i visualiseringar eller frågeresultat. Vanliga formateringsproblem gäller blanksteg, datum och datatyper. Det är vanligtvis de som använder data som ansvarar för att lösa formateringsproblem. Standarder för hur datum och tal presenteras kan till exempel skilja sig mellan länder. 

- **Dubbletter**: Upprepade rader kan bero på en oavsiktligt upprepad import, en legitim upprepad händelse eller en en-till-många-sammanfogning. Fastställ vad en post representerar innan du tar bort något. Kontrollera identifierare och summor för att skilja dubblettposter från upprepade värden.

- **Saknade data**: Saknade data kan leda till felaktigheter och svaga eller snedvridna resultat. Ibland kan problemet lösas genom att läsa in data på nytt, fylla i saknade värden med beräkningar och kod, till exempel Python, eller helt enkelt ta bort värdet och tillhörande data. Det finns många anledningar till att data kan saknas, och hur de saknade värdena hanteras kan bero på hur och varför de saknades från början. 

## Utforska information om DataFrame
>
> **Lärandemål:** När du har slutfört det här avsnittet bör du känna dig bekväm med att hitta allmän information om data som lagras i pandas-DataFrame-objekt.

När du har läst in data i pandas ligger de med största sannolikhet i en DataFrame(se föregående [lektion](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) för en detaljerad översikt). Men om datamängden i din DataFrame har 60 000 rader och 400 kolumner, hur börjar du ens bilda dig en uppfattning om vad du arbetar med? Som tur är [pandas](https://pandas.pydata.org/) innehåller praktiska verktyg som snabbt visar övergripande information om en DataFrame, utöver de första och sista raderna.

För att utforska den här funktionen importerar vi Python-biblioteket scikit-learn och använder en välkänd datamängd: **Iris-datamängden**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |foderbladets längd (cm)|foderbladets bredd (cm)|blombladets längd (cm)|blombladets bredd (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Till att börja med används `info()` metoden för att skriva ut en sammanfattning av innehållet i en `DataFrame`. Låt oss titta på den här datamängden och se vad den innehåller:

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

Utifrån detta vet vi att *Iris-* datamängden har 150 poster i fyra kolumner utan null-värden. Alla data lagras som 64-bitars flyttal.

- **DataFrame.head()**: Därefter använder vi metoden `DataFrame`för att kontrollera det faktiska innehållet i `head()` . Låt oss se hur de första raderna i vår `iris_df` ser ut:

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

- **DataFrame.tail()**: Omvänt använder vi metoden `DataFrame`för att kontrollera de sista raderna i `tail()` :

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

> **Sammanfattning:** Bara genom att titta på metadata om informationen i en DataFrame eller på de första och sista värdena kan du genast få en uppfattning om storleken, formen och innehållet i data du arbetar med.

## Hantera saknade data
>
> **Lärandemål:** När du har slutfört det här avsnittet bör du veta hur null-värden kan ersättas eller tas bort från DataFrame-objekt.

Många datamängder innehåller saknade värden. Hur du hanterar dem kan påverka både analysen och besluten som fattas utifrån den.

En markör du redan har sett är `NaN`, eller Not a Number (inte ett tal). Det är ett särskilt flyttalsvärde som pandas ofta använder för att representera en saknad numerisk observation.

Markören för saknade värden beror på datatypen: kolumner med flyttal använder vanligtvis `NaN`, datum- och tidskolumner använder `NaT`, och pandas-typer som tillåter null-värden kan använda `pd.NA`. Python-värdet `None` kan också förekomma i objektkolumner eller omvandlas till kolumnens markör för saknade värden. Använd `isna()`/`notna()` i stället för att jämföra värden direkt med dessa markörer, och kontrollera datatypen innan du väljer en åtgärd.

Utforska `NaN` och `None` i lektionens [anteckningsbok](notebook.ipynb). Det avsiktliga `TypeError` visar en NumPy-objektarray, inte hur varje pandas-reduktion fungerar.

- **Identifiera null-värden**: I `pandas`är metoderna `isnull()` och `notnull()` de främsta metoderna för att identifiera null-data. Båda returnerar booleska masker över dina data. Vi använder `numpy` för `NaN` värden:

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

Titta noga på resultatet. Noll är ett giltigt tal, inte ett saknat värde. Den tomma strängen `''` behandlas också som ett befintligt värde här. Om källan använder en tom sträng för att betyda ”okänt” bör du dokumentera den konventionen och uttryckligen omvandla den till en markör för saknat värde före analysen.

Nu vänder vi på det och använder de här metoderna på ett sätt som mer liknar hur du kommer att använda dem i praktiken. Du kan använda booleska masker direkt som ett ``Series`` eller ``DataFrame`` index, vilket kan vara användbart när du försöker arbeta med enskilda saknade (eller befintliga) värden.

> **Sammanfattning**: Både metoderna `isnull()` och `notnull()` ger liknande resultat när du använder dem i `DataFrame`s: de visar resultaten och resultatens index, vilket hjälper dig mycket när du arbetar dig igenom dina data.

- **Ta bort null-värden**: pandas kan ta bort saknade poster från en `Series` eller rader och kolumner från en `DataFrame`. Datamängdens storlek i sig är inte ett skäl att ta bort data: fundera först på varför värden saknas och om borttagning skulle snedvrida resultaten. Gå tillbaka till `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Innan du tilldelar resultatet tillbaka `example1.dropna()` väljer samma värden som `example1[example1.notnull()]`. Om du tilldelar resultatet ersätter du variabeln med den filtrerade Series; de indexetiketter som återstår är fortfarande 0 och 2.

Eftersom `DataFrame`har två dimensioner finns det fler alternativ för att ta bort data.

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

(Lade du märke till att pandas ändrade datatypen för två av kolumnerna till flyttal för att hantera `NaN`s?)

Du kan inte ta bort ett enskilt värde från en `DataFrame`, så du måste ta bort hela rader eller kolumner. Beroende på vad du gör kan du vilja göra det ena eller det andra, och därför erbjuder pandas alternativ för båda. Inom datavetenskap representerar kolumner i allmänhet variabler och rader observationer, så det är mer sannolikt att du tar bort rader. Standardinställningen för `dropna()` är att ta bort alla rader som innehåller något null-värde:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Om det behövs kan du ta bort NA-värden från kolumner. Använd `axis=1` för att göra det:

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Lägg märke till att detta kan ta bort mycket data som du kanske vill behålla, särskilt i mindre datamängder. Vad gör du om du bara vill ta bort rader eller kolumner som innehåller flera eller till och med enbart null-värden? Ange inställningarna i `dropna` med parametrarna `how` och `thresh` .

Som standard `how='any'`. Använd `help(example2.dropna)` för att granska de tillgängliga alternativen. Om du anger `how='all'` tas bara rader eller kolumner där alla värden saknas bort. Lägg till en helt saknad kolumn i vårt exempel:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Parametern `thresh` ger dig mer exakt kontroll: du anger antalet *icke-null-* värden som en rad eller kolumn måste ha för att behållas:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Här har den första och sista raden tagits bort eftersom de bara innehåller två icke-null-värden.

- **Fylla i saknade värden**: Beroende på din datauppsättning kan det ibland vara mer meningsfullt att fylla saknade värden med giltiga värden i stället för att ta bort dem. Du kan använda `isnull` för att göra detta på plats, men det kan vara omständligt, särskilt om du har många värden att fylla i. Eftersom detta är en så vanlig uppgift inom datavetenskap tillhandahåller pandas `fillna`, som returnerar en kopia av `Series` eller `DataFrame` med de saknade värdena ersatta med ett värde som du väljer. Vi skapar ytterligare ett exempel `Series` för att se hur detta fungerar i praktiken.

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

Du kan fylla alla saknade poster med ett enda värde, till exempel `0`:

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

Du kan **framåtfylla** saknade värden, det vill säga använda det senast giltiga värdet för att fylla i ett saknat värde:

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

Du kan också **bakåtfylla** för att föra nästa giltiga värde bakåt och fylla i ett saknat värde:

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

För en `DataFrame`kan du ange en `axis` längs vilken saknade värden ska fyllas i. Vi använder `example2` igen:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Lägg märke till att när ett tidigare värde saknas vid framåtfyllning, förblir det saknade värdet oförändrat.

Det här är en mekanisk demonstration, inte en rekommendation att kopiera värden mellan orelaterade kolumner. Det vore meningslöst att fylla i en saknad temperatur med ett värde från en intilliggande kolumn med befolkningstal. Använd endast framåtfyllning när observationernas ordning och innebörd motiverar det.

> **Viktig slutsats:** Det finns flera sätt att hantera saknade värden i dina datauppsättningar. Vilken strategi du väljer (att ta bort dem, ersätta dem eller till och med hur du ersätter dem) bör avgöras av de specifika egenskaperna hos dessa data. Ju mer du arbetar med och utforskar datauppsättningar, desto bättre blir du på att hantera saknade värden.

## Ta bort dubbletter

> **Lärandemål:** När du har gått igenom det här avsnittet bör du känna dig trygg med att identifiera och ta bort dubbletter i DataFrames.

Utöver saknade data kommer du ofta att stöta på duplicerade data i verkliga datauppsättningar. Som tur är `pandas` ett enkelt sätt att upptäcka och ta bort duplicerade poster.

- **Identifiera dubbletter: `duplicated`**: Du kan enkelt hitta duplicerade värden med `duplicated` metoden i pandas, som returnerar en boolesk mask som anger om en post i en `DataFrame` är en dubblett av en tidigare post. Vi skapar ytterligare ett exempel `DataFrame` för att se hur det fungerar.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |bokstäver|tal|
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

- **Ta bort dubbletter: `drop_duplicates`:** returnerar helt enkelt en kopia av data där alla `duplicated` värden är `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Både `duplicated` och `drop_duplicates` utgår som standard från att alla kolumner ska beaktas, men du kan ange att de endast ska granska en delmängd av kolumner i din `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Viktig slutsats:** Undersök duplicerade poster innan du tar bort dem. Upprepade transaktioner, mätningar eller namn kan vara legitima. Fastställ postens nyckel och kontrollera effekten på summorna; dokumentera eventuella rader som tas bort.


## 🚀 Utmaning

Allt material som diskuterats finns tillgängligt som en [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Dessutom finns det övningar efter varje avsnitt. Prova gärna dem!

## [Kunskapskontroll efter föreläsningen](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Repetition och självstudier

Det finns många sätt att upptäcka och förbereda data för analys och modellering, och datarensning är ett viktigt praktiskt moment. Prova de här utmaningarna från Kaggle för att utforska tekniker som inte togs upp i lektionen.

- [Utmaning i datarensning: tolka datum](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Utmaning i datarensning: skala och normalisera data](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Uppgift

[Utvärdering av data från ett formulär](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->