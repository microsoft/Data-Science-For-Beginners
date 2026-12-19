# Arbejde med data: Dataforberedelse

|![ Sketchnote af [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/da/08-DataPreparation.e3b185c37958e964.webp)|
|:---:|
|Dataforberedelse – _Sketchnote af [@nitya](https://twitter.com/nitya)_ |

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ds/quiz/14)



Afhængigt af kilden kan rådata indeholde uoverensstemmelser, som giver udfordringer med analyse og modellering. Med andre ord kan dataene kategoriseres som »beskidte« og skal renses. Denne lektion fokuserer på teknikker til rensning og transformation af data, så udfordringer med manglende, unøjagtige eller ufuldstændige data håndteres. Emnerne i denne lektion bruger Python og Pandas-biblioteket og bliver [demonstreret i notebooken](notebook.ipynb) i denne mappe.

Brug Python-afhængighederne fra roden, og kør fra denne lektionsmappe. Notebooken udløser bevidst en `TypeError` ved summering af et array, der indeholder `None`; læs forklaringen, og fortsæt derefter med den næste celle. Denne ene celle er mærket `raises-exception` til afgrænset validering. Øvelsesceller, der kun indeholder kommentarer, og den afsluttende TODO er stadig elevens arbejde, ikke færdige løsninger.

Tildel udfyldte kolonner eksplicit, f.eks. `df['age'] = df['age'].fillna(df['age'].median())`. Brug ikke `df['age'].fillna(..., inplace=True)`: ændringer af en valgt Series opdaterer ikke pålideligt den overordnede struktur, især når pandas Copy-on-Write er aktiveret. Fremadrettet/bagudrettet udfyldning bruger `.ffill()` og `.bfill()`; brug det kun, når rækkefølgen af rækkerne har en meningsfuld sammenhæng.

Ved næsten-identiske værdier `.str.strip()` fjerner kun mellemrum i enderne; `.str.replace(r'\s+', ' ', regex=True).str.strip()` fjerner også gentagne mellemrum internt. Navne, der matcher, er kandidater til gennemgang, **ikke entydige person-id'er**. Notebooken markerer kandidater og bevarer forskellige id'er og købsposter i stedet for stiltiende at slette personer.

## Læringsmål og forudsætninger

Efter lektion 07 kan du undersøge manglende værdier, vælge og begrunde en rensningsstrategi samt skelne mellem en dubletpost og et muligt navnefællesskab. Python-miljøet i roden indeholder bibliotekerne; der kræves ingen tjenestekonto. Bevar de oprindelige værdier, og forklar hver transformation, så en anden kan gennemgå dine valg.

## Vigtigheden af datarensning

- **Brugervenlighed og genbrug**: Når data er organiseret og normaliseret korrekt, er det nemmere at søge i dem, bruge dem og dele dem med andre.

- **Konsistens**: Datavidenskab kræver ofte, at man arbejder med mere end ét datasæt, hvor datasæt fra forskellige kilder skal sammenføjes. Hvis man sikrer, at hvert datasæt er standardiseret på samme måde, forbliver dataene brugbare, når de samles i ét datasæt.

- **Modelkvalitet**: Passende rensning kan forbedre modelkvaliteten; uberettiget imputering eller sletning kan også indføre bias. Tilpas kun indlært forbehandling på træningsdata, og vurder dens effekt i stedet for at antage, at hvert rensningstrin hjælper.

## Almindelige mål og strategier for datarensning

- **Udforskning af et datasæt**: Dataudforskning, som gennemgås i en [senere lektion](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/4-Data-Science-Lifecycle/15-analyzing) kan hjælpe dig med at finde data, der skal renses. Ved at undersøge værdierne i et datasæt visuelt kan du danne dig en forventning om, hvordan resten ser ud, eller få en idé om, hvilke problemer der kan løses. Udforskning kan omfatte grundlæggende forespørgsler, visualiseringer og stikprøver.

-  **Formatering**: Afhængigt af kilden kan der være uoverensstemmelser i, hvordan data præsenteres. Det kan give problemer med at søge efter og repræsentere værdier, som findes i datasættet, men ikke gengives korrekt i visualiseringer eller forespørgselsresultater. Almindelige formateringsproblemer omfatter håndtering af mellemrum, datoer og datatyper. Det er typisk op til dem, der bruger dataene, at løse formateringsproblemer. Standarder for præsentation af datoer og tal kan for eksempel variere fra land til land. 

- **Dubletter**: Gentagne rækker kan skyldes en utilsigtet gentagen import, en legitim gentagen hændelse eller en en-til-mange-sammenføjning. Fastlæg, hvad én post repræsenterer, før du fjerner noget. Undersøg identifikatorer og totaler for at skelne mellem dubletposter og gentagne værdier.

- **Manglende data**: Manglende data kan medføre unøjagtigheder samt svage eller skæve resultater. Nogle gange kan problemet løses ved at »genindlæse« dataene, udfylde de manglende værdier med beregninger og kode som Python eller ganske enkelt fjerne værdien og de tilhørende data. Der kan være mange årsager til, at data mangler, og de handlinger, der udføres for at håndtere de manglende værdier, kan afhænge af, hvordan og hvorfor de oprindeligt gik tabt. 

## Undersøgelse af DataFrame-oplysninger
>
> **Læringsmål:** Når du er færdig med dette afsnit, bør du være fortrolig med at finde generelle oplysninger om dataene i pandas-DataFrames.

Når du har indlæst dine data i pandas, vil de højst sandsynligt være i en DataFrame(se den foregående [lektion](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/2-Working-With-Data/07-python#dataframe) for en detaljeret oversigt). Men hvis datasættet i din DataFrame har 60.000 rækker og 400 kolonner, hvordan får du så overhovedet et overblik over, hvad du arbejder med? Heldigvis [pandas](https://pandas.pydata.org/) har nogle praktiske værktøjer, der hurtigt viser overordnede oplysninger om en DataFrame ud over de første og sidste rækker.

For at udforske denne funktionalitet importerer vi Python-biblioteket scikit-learn og bruger et ikonisk datasæt: **Iris-datasættet**.

```python
import pandas as pd
from sklearn.datasets import load_iris

iris = load_iris()
iris_df = pd.DataFrame(data=iris['data'], columns=iris['feature_names'])
```

|                                        |bægerbladslængde (cm)|bægerbladsbredde (cm)|kronbladslængde (cm)|kronbladsbredde (cm)|
|----------------------------------------|-----------------|----------------|-----------------|----------------|
|0                                       |5.1              |3.5             |1.4              |0.2             |
|1                                       |4.9              |3.0             |1.4              |0.2             |
|2                                       |4.7              |3.2             |1.3              |0.2             |
|3                                       |4.6              |3.1             |1.5              |0.2             |
|4                                       |5.0              |3.6             |1.4              |0.2             |

- **DataFrame.info**: Til at begynde med bruges metoden `info()` til at udskrive en oversigt over indholdet i en `DataFrame`. Lad os se på dette datasæt for at finde ud af, hvad det indeholder:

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

Ud fra dette ved vi, at *Iris-* datasættet har 150 poster i fire kolonner uden manglende værdier. Alle data er lagret som 64-bit flydende kommatal.

- **DataFrame.head()**: Dernæst bruger vi metoden `DataFrame`til at kontrollere det faktiske indhold af `head()` . Lad os se, hvordan de første rækker i vores `iris_df` ser ud:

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

- **DataFrame.tail()**: Omvendt bruger vi metoden `DataFrame`til at kontrollere de sidste rækker i `tail()` :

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

> **Hovedpointe:** Selv ved blot at se på metadataene om oplysningerne i en DataFrame eller på de første og sidste værdier i den kan du straks få en idé om størrelsen, formen og indholdet af de data, du arbejder med.

## Håndtering af manglende data
>
> **Læringsmål:** Når du er færdig med dette afsnit, bør du vide, hvordan du erstatter eller fjerner null-værdier fra DataFrames.

Mange datasæt indeholder manglende værdier. Den måde, du håndterer dem på, kan påvirke både din analyse og de beslutninger, der træffes på baggrund af den.

En markør, du allerede har set, er `NaN`, eller Not a Number. Det er en særlig flydende kommatalværdi, som pandas almindeligvis bruger til at repræsentere en manglende numerisk observation.

Markøren for manglende værdier afhænger af dtype: kolonner med flydende kommatal bruger typisk `NaN`, datokolonner bruger `NaT`, og nullable-typer i pandas kan bruge `pd.NA`. Python-værdien `None` kan også forekomme i objektkolonner eller blive konverteret til kolonnens markør for manglende værdier. Brug `isna()`/`notna()` i stedet for at sammenligne værdier direkte med disse markører, og undersøg dtype, før du vælger en handling.

Undersøg `NaN` og `None` i denne lektions [notebook](notebook.ipynb). Den tilsigtede `TypeError` demonstrerer et NumPy-objektarray, ikke adfærden for alle pandas-reduktioner.

- **Registrering af null-værdier**: I `pandas`er metoderne `isnull()` og `notnull()` de primære metoder til at registrere manglende data. Begge returnerer booleske masker for dine data. Vi bruger `numpy` til at finde `NaN` værdier:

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

Se nøje på resultatet. Nul er et gyldigt tal, ikke en manglende værdi. Den tomme streng `''` behandles også her som en tilstedeværende værdi. Hvis din datakilde bruger en tom streng til at betyde »ukendt«, skal du dokumentere denne konvention og udtrykkeligt konvertere den til en markør for manglende værdier før analysen.

Lad os nu vende det om og bruge disse metoder på en måde, der minder mere om, hvordan du vil bruge dem i praksis. Du kan bruge booleske masker direkte som et ``Series`` eller ``DataFrame`` indeks, hvilket kan være nyttigt, når du arbejder med isolerede manglende (eller tilstedeværende) værdier.

> **Hovedpointe**: Både metoderne `isnull()` og `notnull()` giver lignende resultater, når du bruger dem i `DataFrame`s: De viser resultaterne og deres indeks, hvilket vil være til stor hjælp, når du arbejder med dine data.

- **Fjernelse af null-værdier**: pandas kan fjerne manglende værdier fra en `Series` eller rækker og kolonner fra en `DataFrame`. Datasættets størrelse alene er ikke grund nok til at slette data: Overvej først, hvorfor værdierne mangler, og om fjernelse vil skævvride resultaterne. Se handlingen ved at gå tilbage til `example1`:

```python
example1 = example1.dropna()
example1
```

```text
0    0
2     
dtype: object
```

Før du tildeler resultatet igen, `example1.dropna()` vælger de samme værdier som `example1[example1.notnull()]`. Når du tildeler resultatet, erstattes variablen med den filtrerede Series; de tilbageværende indeksmærkater er stadig 0 og 2.

Da `DataFrame`har to dimensioner, giver de flere muligheder for at fjerne data.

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

(Lagde du mærke til, at pandas konverterede to af kolonnerne til flydende kommatal for at rumme `NaN`-værdierne?)

Du kan ikke fjerne en enkelt værdi fra en `DataFrame`, så du skal fjerne hele rækker eller kolonner. Afhængigt af hvad du laver, vil du måske fjerne det ene eller det andet, så pandas giver dig mulighed for begge dele. I datavidenskab repræsenterer kolonner generelt variabler, mens rækker repræsenterer observationer, så du vil oftere fjerne rækker med data; standardindstillingen for `dropna()` er at fjerne alle rækker, der indeholder null-værdier:

```python
example2.dropna()
```

```text
	0	1	2
1	2.0	5.0	8
```

Hvis det er nødvendigt, kan du fjerne NA-værdier fra kolonner. Brug `axis=1` til det:

```python
example2.dropna(axis='columns')
```

```text
	2
0	7
1	8
2	9
```

Bemærk, at dette kan fjerne mange data, som du måske gerne vil beholde, især i mindre datasæt. Hvad hvis du kun vil fjerne rækker eller kolonner, der indeholder flere eller måske ligefrem kun null-værdier? Du angiver disse indstillinger i `dropna` med parametrene `how` og `thresh` .

Som standard `how='any'`. Brug `help(example2.dropna)` for at undersøge de tilgængelige indstillinger. Hvis du angiver `how='all'` , fjernes kun rækker eller kolonner, hvor alle værdier mangler. Lad os føje en helt manglende kolonne til vores eksempel:

```python
example2[3] = np.nan
example2
```

|      |0  |1  |2  |3  |
|------|---|---|---|---|
|0     |1.0|NaN|7  |NaN|
|1     |2.0|5.0|8  |NaN|
|2     |NaN|6.0|9  |NaN|

Parameteren `thresh` giver dig mere præcis kontrol: Du angiver det antal *ikke-manglende* værdier, som en række eller kolonne skal have for at blive bevaret:

```python
example2.dropna(axis='rows', thresh=3)
```

```text
	0	1	2	3
1	2.0	5.0	8	NaN
```

Her er den første og sidste række blevet fjernet, fordi de kun indeholder to ikke-manglende værdier.

- **Udfyldning af null-værdier**: Afhængigt af dit datasæt kan det nogle gange give mere mening at udfylde null-værdier med gyldige værdier i stedet for at fjerne dem. Du kan bruge `isnull` til at gøre dette på stedet, men det kan være besværligt, især hvis der er mange værdier, der skal udfyldes. Da dette er en meget almindelig opgave inden for datavidenskab, indeholder pandas `fillna`, som returnerer en kopi af `Series` eller `DataFrame` med de manglende værdier erstattet af en værdi efter eget valg. Lad os oprette endnu et eksempel `Series` for at se, hvordan det fungerer i praksis.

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

Du kan udfylde alle null-poster med én enkelt værdi, f.eks. `0`:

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

Du kan **udfylde fremad** null-værdier, dvs. bruge den seneste gyldige værdi til at udfylde en null-værdi:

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

Du kan også **udfylde bagud** for at føre den næste gyldige værdi baglæns og udfylde en null-værdi:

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

For en `DataFrame`kan du angive en `axis` at udfylde manglende værdier langs. Brug `example2` igen:

```python
example2.ffill(axis=1)
```

```text
	0	1	2	3
0	1.0	1.0	7.0	7.0
1	2.0	5.0	8.0	8.0
2	NaN	6.0	9.0	9.0
```

Bemærk, at når der ikke er en tidligere værdi til rådighed til fremadrettet udfyldning, forbliver null-værdien uændret.

Dette er en mekanisk demonstration, ikke en anbefaling om at kopiere værdier på tværs af uvedkommende kolonner. Det ville være meningsløst at udfylde en manglende temperaturværdi med en værdi fra en nærliggende kolonne med befolkningstal. Brug kun fremadrettet udfyldning, når observationernes rækkefølge og betydning gør det relevant.

> **Konklusion:** Der er flere måder at håndtere manglende værdier i dine datasæt på. Den specifikke strategi, du vælger (at fjerne dem, erstatte dem eller endda måden, du erstatter dem på) bør afhænge af det pågældende datas særpræg. Jo mere du arbejder med og undersøger datasæt, desto bedre bliver du til at håndtere manglende værdier.

## Fjernelse af dublerede data

> **Læringsmål:** Når du er færdig med dette underafsnit, bør du være fortrolig med at identificere og fjerne dublerede værdier fra DataFrames.

Ud over manglende data vil du ofte støde på dublerede data i datasæt fra den virkelige verden. Heldigvis `pandas` giver en enkel måde at registrere og fjerne dublerede poster på.

- **Identificering af dubletter: `duplicated`**: Du kan nemt finde dublerede værdier ved hjælp af `duplicated` metoden i pandas, som returnerer en boolesk maske, der angiver, om en post i en `DataFrame` er en dublet af en tidligere post. Lad os oprette endnu et eksempel `DataFrame` for at se det i praksis.

```python
example4 = pd.DataFrame({'letters': ['A','B'] * 2 + ['B'],
                         'numbers': [1, 2, 1, 3, 3]})
example4
```

|      |bogstaver|tal|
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

- **Fjernelse af dubletter: `drop_duplicates`:** returnerer ganske enkelt en kopi af dataene, hvor alle `duplicated` værdier er `False`:

```python
example4.drop_duplicates()
```

```text
	letters	numbers
0	A	1
1	B	2
3	B	3
```

Både `duplicated` og `drop_duplicates` medtager som standard alle kolonner, men du kan angive, at de kun skal undersøge et undersæt af kolonner i din `DataFrame`:

```python
example4.drop_duplicates(['letters'])
```

```text
letters	numbers
0	A	1
1	B	2
```

> **Konklusion:** Undersøg dublerede poster, før du fjerner dem. Gentagne transaktioner, målinger eller ens navne kan være legitime. Definér postens nøgle, og kontrollér effekten på totalerne. Dokumentér alle rækker, der fjernes.


## 🚀 Udfordring

Alt det gennemgåede materiale findes som en [Jupyter Notebook](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/2-Working-With-Data/08-data-preparation/notebook.ipynb). Derudover er der øvelser efter hvert afsnit; prøv dem!

## [Quiz efter forelæsningen](https://ff-quizzes.netlify.app/en/ds/quiz/15)



## Gennemgang og selvstudium

Der er mange måder at udforske og gå til forberedelsen af dine data til analyse og modellering på, og datarensning er et vigtigt trin, der kræver praktisk arbejde. Prøv disse udfordringer fra Kaggle for at udforske teknikker, som denne lektion ikke dækkede.

- [Udfordring i datarensning: Analyse af datoer](https://www.kaggle.com/rtatman/data-cleaning-challenge-parsing-dates/)

- [Udfordring i datarensning: Skalering og normalisering af data](https://www.kaggle.com/rtatman/data-cleaning-challenge-scale-and-normalize-data)


## Opgave

[Evaluering af data fra en formular](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->