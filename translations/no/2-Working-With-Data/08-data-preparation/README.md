# Arbeid med data: klargjøring av data

|![ Sketchnote av [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/no/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Klargjøring av data – _Sketchnote av [@nitya](https://twitter.com/nitya)_ |

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Avhengig av kilden kan rådata inneholde inkonsekvenser som skaper utfordringer ved analyse og modellering. Med andre ord kan dataene klassifiseres som «skitne» og må renses. Denne leksjonen fokuserer på teknikker for å rense og transformere dataene slik at utfordringer knyttet til manglende, unøyaktige eller ufullstendige data håndteres. Temaene i denne leksjonen tar i bruk Python og Pandas-biblioteket, og blir [demonstrert i notatblokken](notebook.ipynb) i denne katalogen.

Bruk Python-avhengighetene i rotkatalogen, og kjør fra katalogen for denne leksjonen. Notatblokken utløser med hensikt en `TypeError` når en matrise som inneholder `None`summeres; les forklaringen, og fortsett deretter med neste celle. Denne ene cellen er merket `raises-exception` for avgrenset validering. Øvelsesceller som bare inneholder kommentarer, og den siste TODO-en, er fortsatt studentarbeid, ikke ferdige løsninger.

Tilordne utfylte kolonner eksplisitt, for eksempel `df['age'] = df['age'].fillna(df['age'].median())`. Ikke bruk `df['age'].fillna(..., inplace=True)`: endring av en valgt Series oppdaterer ikke alltid den overordnede Series-en, særlig med pandas Copy-on-Write. Fremover- og/bakoverfylling bruker `.ffill()` og `.bfill()`; bruk dette bare når radrekkefølgen har en meningsfull sammenheng.

For nesten-duplikater `.str.strip()` fjerner bare mellomrom i endene; `.str.replace(r'\s+', ' ', regex=True).str.strip()` fjerner også gjentatte mellomrom internt. Navn som samsvarer, er kandidater for gjennomgang, **ikke unike person-ID-er**. Notatblokken flagger kandidater og beholder forskjellige ID-er og kjøpsoppføringer i stedet for å slette personer uten videre.

## Læringsmål og forkunnskaper

Etter leksjon 07 skal du undersøke manglende verdier, velge og begrunne en rensestrategi og skille mellom en duplisert oppføring og et mulig delt navn. Python-miljøet i rotkatalogen inneholder bibliotekene; det er ikke nødvendig med en tjenestekonto. Behold de opprinnelige verdiene, og forklar hver transformasjon slik at andre kan gjennomgå valgene dine.

## Hvorfor datarensing er viktig

- **Enkel bruk og gjenbruk**: Når data er organisert og normalisert på riktig måte, er det enklere å søke i dem, bruke dem og dele dem med andre.

- **Konsistens**: Datavitenskap krever ofte at man arbeider med mer enn ett datasett, der datasett fra ulike kilder må kobles sammen. Ved å sørge for at hvert datasett følger samme standard, sikrer man at dataene fortsatt er nyttige når de slås sammen til ett datasett.

- **Modellkvalitet**: Riktig rensing kan forbedre modellkvaliteten, men ubegrunnet imputering eller sletting kan også føre til skjevheter. Tilpass innlært forbehandling bare til treningsdataene, og evaluer effekten i stedet for å anta at hvert rensetrinn er nyttig.

## Vanlige mål og strategier for datarensing

- **Utforsking av et datasett**: Datautforsking, som omtales i en [senere leksjon](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) kan hjelpe deg med å oppdage data som må renses. Når du observerer verdiene i et datasett visuelt, kan du danne deg forventninger til hvordan resten ser ut, eller få en idé om hvilke problemer som kan løses. Utforsking kan omfatte grunnleggende spørringer, visualiseringer og utvalg.

-  **Formatering**: Data kan være presentert på inkonsekvente måter, avhengig av kilden. Dette kan skape problemer når man søker etter og representerer verdier: Verdien finnes i datasettet, men vises ikke riktig i visualiseringer eller spørreresultater. Vanlige formateringsproblemer handler om mellomrom, datoer og datatyper. Det er vanligvis de som bruker dataene, som må løse formateringsproblemer. Standarder for hvordan datoer og tall presenteres, kan for eksempel variere fra land til land. 

- **Duplisering**: Gjentatte rader kan skyldes utilsiktet gjentatt import, en legitim gjentatt hendelse eller en én-til-mange-kobling. Definer hva én oppføring representerer før du fjerner noe. Kontroller identifikatorer og summer for å skille dupliserte oppføringer fra gjentatte verdier.

- **Manglende data**: Manglende data kan føre til unøyaktigheter og svake eller skjeve resultater. Noen ganger kan dette løses ved å «laste inn» dataene på nytt, fylle inn manglende verdier ved hjelp av beregninger og kode, for eksempel Python, eller ganske enkelt fjerne verdien og tilhørende data. Det kan være mange grunner til at data mangler, og hvilke tiltak som brukes for å håndtere manglende verdier, kan avhenge av hvordan og hvorfor de manglet i utgangspunktet. 

## Utforsking av DataFrame-informasjon
>
> **Læringsmål:** Når du er ferdig med denne delen, bør du kunne finne generell informasjon om dataene som er lagret i pandas DataFrame-objekter.

Når du har lastet dataene inn i pandas, vil de som regel være i en DataFrame(se den forrige [leksjonen](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) for en detaljert oversikt). Men hvis datasettet i DataFrame-en din har 60 000 rader og 400 kolonner, hvordan får du i det hele tatt oversikt over hva du arbeider med? Heldigvis tilbyr [pandas](https://pandas.pydata.org/) praktiske verktøy som raskt gir oversikt over en DataFrame, i tillegg til å vise de første og siste radene.

For å utforske denne funksjonaliteten importerer vi Python-biblioteket scikit-learn og bruker et ikonisk datasett: **Iris-datasettet**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |begerbladlengde (cm)|begerbladbredde (cm)|kronbladlengde (cm)|kronbladbredde (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Til å begynne med brukes `info()` -metoden til å skrive ut et sammendrag av innholdet i en `DataFrame`. La oss se på dette datasettet for å finne ut hva det inneholder:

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

Ut fra dette vet vi at *Iris* -datasettet har 150 oppføringer i fire kolonner uten manglende verdier. Alle dataene er lagret som 64-biters flyttall.

- **DataFrame.head()**: Deretter bruker vi `DataFrame`-metoden for å undersøke det faktiske innholdet i `head()` . La oss se hvordan de første radene i `iris_df` ser ut:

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

- **DataFrame.tail()**: Omvendt bruker vi `DataFrame`-metoden for å undersøke de siste radene i `tail()` :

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

> **Hovedpoeng:** Selv ved bare å se på metadataene for informasjonen i en DataFrame, eller på de første og siste verdiene, kan du raskt få en idé om størrelsen, formen og innholdet i dataene du arbeider med.

## Håndtering av manglende data
>
> **Læringsmål:** Når du er ferdig med denne delen, bør du vite hvordan du erstatter eller fjerner nullverdier fra DataFrame-objekter.

Mange datasett inneholder manglende verdier. Hvordan du håndterer dem, kan påvirke både analysen din og beslutningene som tas på grunnlag av den.

En markør du allerede har sett, er `NaN`, eller Not a Number. Dette er en spesiell flyttallsverdi som pandas ofte bruker til å representere en manglende numerisk observasjon.

Markøren for manglende verdier avhenger av dtype: Flyttallskolonner bruker ofte `NaN`, datokolonner bruker `NaT`, og nullable pandas-typer kan bruke `pd.NA`. Python-verdien `None` kan også forekomme i object-kolonner eller konverteres til kolonnens markør for manglende verdier. Bruk `isna()`/`notna()` i stedet for å sammenligne verdier direkte med disse markørene, og undersøk dtype før du velger en operasjon.

Utforsk `NaN` og `None` i leksjonens [notatblokk](notebook.ipynb). Den tilsiktede `TypeError` viser en NumPy object-matrise, ikke hvordan alle pandas-aggregeringer oppfører seg.

- **Oppdaging av nullverdier**: I `pandas`er `isnull()` og `notnull()` de viktigste metodene dine for å oppdage manglende data. Begge returnerer boolske masker for dataene. Vi bruker `numpy` for `NaN` verdier:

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

Se nøye på resultatet. Null er et gyldig tall, ikke en manglende verdi. Den tomme strengen `''` behandles også som en tilstedeværende verdi her. Hvis kilden bruker en tom streng for å bety «ukjent», må du dokumentere denne konvensjonen og uttrykkelig konvertere den til en markør for manglende verdi før analyse.

La oss nå snu på dette og bruke disse metodene på en måte som ligner mer på hvordan du kommer til å bruke dem i praksis. Du kan bruke boolske masker direkte som en ``Series`` eller ``DataFrame`` indeks, noe som kan være nyttig når du arbeider med isolerte manglende (eller tilstedeværende) verdier.

> **Hovedpoeng**: Både `isnull()` og `notnull()` -metodene gir lignende resultater når du bruker dem på `DataFrame`-er: De viser resultatene og indeksene til disse resultatene, noe som er svært nyttig når du arbeider med dataene.

- **Fjerning av nullverdier**: pandas kan fjerne manglende oppføringer fra en `Series` eller rader og kolonner fra en `DataFrame`. Datasettets størrelse alene er ikke grunn nok til å slette data: Vurder først hvorfor verdiene mangler, og om fjerning vil gjøre resultatene dine skjeve. Gå tilbake til for å se operasjonen `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Før du tilordner resultatet tilbake, `example1.dropna()` velger de samme verdiene som `example1[example1.notnull()]`. Når resultatet tilordnes, erstattes variabelen vår med den filtrerte Series-en; de gjenværende indeksverdiene er fortsatt 0 og 2.

Fordi `DataFrame`-er har to dimensjoner, gir de flere alternativer for fjerning av data.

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

(La du merke til at pandas konverterte to av kolonnene til flyttall for å få plass til `NaN`-ene?)

Du kan ikke fjerne én enkelt verdi fra en `DataFrame`, så du må fjerne hele rader eller kolonner. Avhengig av hva du gjør, vil du kanskje fjerne det ene eller det andre, og derfor gir pandas deg alternativer for begge deler. I datavitenskap representerer kolonner som regel variabler og rader observasjoner, så det er mer sannsynlig at du fjerner rader med data. Standardinnstillingen for `dropna()` er å fjerne alle rader som inneholder nullverdier:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Om nødvendig kan du fjerne NA-verdier fra kolonner. Bruk `axis=1` for å gjøre det:

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Legg merke til at dette kan fjerne mye data du kanskje vil beholde, særlig i mindre datasett. Hva om du bare vil fjerne rader eller kolonner som inneholder flere, eller til og med bare alle, nullverdier? Du angir disse innstillingene i `dropna` med parameterne `how` og `thresh` .

Som standard `how='any'`. Bruk `help(example2.dropna)` for å undersøke de tilgjengelige alternativene. Når du angir `how='all'` , fjernes bare rader eller kolonner der alle verdiene mangler. La oss legge til en kolonne som bare inneholder manglende verdier, i eksempelet vårt:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Parameteren `thresh` gir deg mer detaljert kontroll: Du angir hvor mange *ikke-manglende* verdier en rad eller kolonne må ha for å beholdes:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Her er den første og siste raden fjernet fordi de bare inneholder to ikke-manglende verdier.

- **Fylle nullverdier**: Avhengig av datasettet ditt kan det noen ganger være mer hensiktsmessig å fylle nullverdier med gyldige verdier i stedet for å fjerne dem. Du kan bruke `isnull` for å gjøre dette på stedet, men det kan være arbeidskrevende, særlig hvis du har mange verdier å fylle. Siden dette er en så vanlig oppgave innen datavitenskap, tilbyr pandas `fillna`, som returnerer en kopi av `Series` eller `DataFrame` med de manglende verdiene erstattet med en verdi du velger. La oss lage et nytt eksempel `Series` for å se hvordan dette fungerer i praksis.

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

Du kan fylle alle nulloppføringene med én enkelt verdi, for eksempel `0`:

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

Du kan **fylle fremover** nullverdier, det vil si å bruke den siste gyldige verdien til å fylle en null:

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

Du kan også **fylle bakover** for å videreføre den neste gyldige verdien bakover og fylle en null:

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

For en `DataFrame`, kan du angi en `axis` som manglende verdier skal fylles langs. Bruker `example2` igjen:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Legg merke til at når det ikke finnes en tidligere verdi å fylle fremover med, forblir nullverdien uendret.

Dette er en mekanisk demonstrasjon, ikke en anbefaling om å kopiere verdier mellom kolonner som ikke har noen sammenheng. Det ville være meningsløst å fylle inn en manglende temperatur fra en tilstøtende kolonne med befolkningstall. Fyll bare fremover når observasjonenes rekkefølge og betydning tilsier det.

> **Hovedpoeng:** Det finnes flere måter å håndtere manglende verdier i datasettene dine på. Hvilken strategi du velger å bruke (om du fjerner dem, erstatter dem eller til og med hvordan du erstatter dem) bør avgjøres ut fra de spesifikke egenskapene ved dataene. Jo mer du arbeider med og utforsker datasett, desto bedre blir du til å håndtere manglende verdier.

## Fjerne dupliserte data

> **Læringsmål:** Når du er ferdig med denne underdelen, bør du kunne identifisere og fjerne dupliserte verdier fra DataFrames.

I tillegg til manglende data vil du ofte støte på dupliserte data i datasett fra den virkelige verden. Heldigvis `pandas` gir en enkel måte å oppdage og fjerne dupliserte oppføringer på.

- **Identifisere duplikater: `duplicated`**: Du kan enkelt finne dupliserte verdier ved hjelp av `duplicated` metoden i pandas, som returnerer en boolsk maske som angir om en oppføring i en `DataFrame` er en duplikat av en tidligere oppføring. La oss lage et nytt eksempel `DataFrame` for å se dette i praksis.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |bokstaver|tall|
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

- **Fjerne duplikater: `drop_duplicates`:** returnerer ganske enkelt en kopi av dataene der alle `duplicated` verdiene er unike `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Både `duplicated` og `drop_duplicates` tar som standard hensyn til alle kolonnene, men du kan angi at de bare skal undersøke et delsett av kolonnene i `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Hovedpoeng:** Undersøk dupliserte poster før du fjerner dem. Gjentatte transaksjoner, målinger eller like navn kan være legitime. Definer nøkkelen for posten og kontroller hvordan dette påvirker totalene. Dokumenter eventuelle rader som fjernes.


## 🚀 Utfordring

Alt materialet som er omtalt, finnes i en [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). I tillegg finnes det øvelser etter hver del – prøv dem!

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Repetisjon og selvstudium

Det finnes mange måter å oppdage og gå frem på når du forbereder data for analyse og modellering, og datarensing er et viktig praktisk trinn. Prøv disse utfordringene fra Kaggle for å utforske teknikker som ikke ble dekket i denne leksjonen.

- [Utfordring i datarensing: Tolke datoer](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Utfordring i datarensing: Skalere og normalisere data](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Oppgave

[Evaluere data fra et skjema](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->